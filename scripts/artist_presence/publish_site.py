#!/usr/bin/env python3
"""Build / sync the static docs/ folder for GitHub Pages.

GitHub Pages branch deploys only support / or /docs — we use docs/.

Call ``publish()`` after any HTML rebuild so docs/ cannot lag reports/.
Use ``html_only=True`` for fast HTML shell/DATA sync; full mode also
mirrors export images referenced by the explorers.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import project_path

ROOT = project_path()
SITE = ROOT / "docs"
REPORTS = [
    "ArtistPresenceExplorer.html",
    "ArtistPresenceNetwork.html",
]

HUB_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Artist Presence Index</title>
  <style>
    body { font: 16px/1.5 system-ui, sans-serif; max-width: 40rem; margin: 3rem auto; padding: 0 1rem; color: #e8eaed; background: #0f1115; }
    a { color: #e07a3a; }
    h1 { font-size: 1.4rem; }
    p { color: #9aa3b2; }
  </style>
</head>
<body>
  <h1>Artist Presence Index</h1>
  <p>How much an artist <em>name</em> changes a Style render under a locked stack.</p>
  <ul>
    <li><a href="reports/ArtistPresenceExplorer.html">Explorer</a> — rankings, heatmaps, filters</li>
    <li><a href="reports/ArtistPresenceNetwork.html">Style Network</a> — CLIP / LPIPS / MAD graphs</li>
  </ul>
</body>
</html>
"""


def export_refs_from_html(html: str) -> set[str]:
    # ../exports/... paths used by the explorers
    return set(re.findall(r"\.\./(exports/[^\"'\s)]+)", html))


def _write_hub() -> None:
    (SITE / "reports").mkdir(parents=True, exist_ok=True)
    (SITE / "index.html").write_text(HUB_HTML)
    (SITE / ".nojekyll").write_text("")


def _sync_report_html() -> list[Path]:
    """Copy reports/*.html → docs/reports/. Returns source paths read."""
    (SITE / "reports").mkdir(parents=True, exist_ok=True)
    sources: list[Path] = []
    for name in REPORTS:
        src = ROOT / "reports" / name
        if not src.exists():
            print("WARN missing", src)
            continue
        (SITE / "reports" / name).write_text(src.read_text())
        sources.append(src)
    return sources


def publish(*, html_only: bool = False, quiet: bool = False) -> Path:
    """Sync docs/ from reports/ (+ exports on full publish).

    ``html_only`` copies explorer/network HTML and the hub page without
    wiping docs/ or re-copying images. Full mode rebuilds the whole tree.
    """
    if html_only and SITE.exists() and (SITE / "reports").is_dir():
        sources = _sync_report_html()
        _write_hub()
        if not quiet:
            print(f"Synced HTML → {SITE / 'reports'} ({len(sources)} files)")
        return SITE

    # Full publish: rebuild docs/ so images cannot drift either.
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "reports").mkdir(parents=True)
    (SITE / "exports").mkdir(parents=True)

    needed: set[Path] = set()
    for src in _sync_report_html():
        for rel in export_refs_from_html(src.read_text()):
            needed.add(ROOT / rel)

    for extra in (
        "exports/ArtistPresenceIndex/pairwise_network.json",
        "exports/ArtistPresenceIndex/annotations.json",
        "exports/ArtistPresenceIndex/score_summary.json",
    ):
        p = ROOT / extra
        if p.exists():
            needed.add(p)

    for src in sorted(needed):
        if not src.exists():
            print("WARN missing", src)
            continue
        dest = SITE / src.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)

    _write_hub()
    if not quiet:
        manifest = {
            "files": sum(1 for _ in SITE.rglob("*") if _.is_file()),
            "reports": REPORTS,
            "mode": "full",
        }
        print(json.dumps(manifest, indent=2))
        print("Built", SITE)
        print("GitHub Pages: Settings → Pages → Branch main → /docs")
    return SITE


def main() -> None:
    html_only = "--html-only" in sys.argv
    publish(html_only=html_only, quiet=False)
    if not html_only:
        print("Or: Cloudflare/Netlify publish directory `docs` · npx --yes surge docs")


if __name__ == "__main__":
    main()
