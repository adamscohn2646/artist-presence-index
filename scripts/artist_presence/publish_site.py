#!/usr/bin/env python3
"""Build a static docs/ folder for GitHub Pages (and Cloudflare/Netlify/surge).

Copies reports + the export trees referenced by the HTML (relative paths preserved).
GitHub Pages branch deploys only support / or /docs — we use docs/.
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


def export_refs_from_html(html: str) -> set[str]:
    # ../exports/... paths used by the explorers
    return set(re.findall(r"\.\./(exports/[^\"'\s)]+)", html))


def main() -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "reports").mkdir(parents=True)
    (SITE / "exports").mkdir(parents=True)

    needed: set[Path] = set()
    for name in REPORTS:
        src = ROOT / "reports" / name
        html = src.read_text()
        (SITE / "reports" / name).write_text(html)
        for rel in export_refs_from_html(html):
            needed.add(ROOT / rel)

    # Also include index JSON + annotations for reproducibility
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

    # Hub page
    (SITE / "index.html").write_text(
        """<!DOCTYPE html>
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
    )
    (SITE / ".nojekyll").write_text("")
    manifest = {
        "files": sum(1 for _ in SITE.rglob("*") if _.is_file()),
        "reports": REPORTS,
    }
    print(json.dumps(manifest, indent=2))
    print("Built", SITE)
    print("GitHub Pages: Settings → Pages → Branch main → /docs")
    print("Or: Cloudflare/Netlify publish directory `docs` · npx --yes surge docs")


if __name__ == "__main__":
    main()
