#!/usr/bin/env python3
"""Build / sync the static docs/ folder for GitHub Pages.

GitHub Pages branch deploys only support / or /docs — we use docs/.

Call ``publish()`` after any HTML rebuild so docs/ cannot lag reports/.
Use ``html_only=True`` for fast HTML shell/DATA sync; full mode incrementally
syncs export images as compressed WebP (~11x smaller than lossless PNG) and
prunes stale files from docs/exports/.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import project_path

ROOT = project_path()
SITE = ROOT / "docs"
REPORTS = [
    "ArtistPresenceExplorer.html",
    "ArtistPresenceNetwork.html",
]
IMAGE_EXTS = {".png", ".jpg", ".jpeg"}
EXPORT_IMG_RE = re.compile(r"(\.\./exports/[^\"'\s)]+?)\.(?:png|jpe?g)", re.IGNORECASE)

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


def rewrite_export_images_to_webp(text: str) -> str:
    return EXPORT_IMG_RE.sub(r"\1.webp", text)


def _write_hub() -> None:
    (SITE / "reports").mkdir(parents=True, exist_ok=True)
    (SITE / "index.html").write_text(HUB_HTML)
    (SITE / ".nojekyll").write_text("")


def _sync_report_html(*, webp: bool = True) -> list[tuple[Path, str]]:
    """Copy reports/*.html -> docs/reports/ (rewriting image refs to .webp if enabled)."""
    (SITE / "reports").mkdir(parents=True, exist_ok=True)
    sources: list[tuple[Path, str]] = []
    for name in REPORTS:
        src = ROOT / "reports" / name
        if not src.exists():
            print("WARN missing", src)
            continue
        raw = src.read_text()
        out_html = rewrite_export_images_to_webp(raw) if webp else raw
        (SITE / "reports" / name).write_text(out_html)
        sources.append((src, raw))
    return sources


def _encode_webp_if_stale(src: Path, dest: Path, *, quality: int = 85) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
        return False
    with Image.open(src) as im:
        im.convert("RGB").save(dest, "WEBP", quality=quality, method=4)
    return True


def _copy_if_stale(src: Path, dest: Path) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
        return False
    shutil.copy2(src, dest)
    return True


def publish(
    *,
    html_only: bool = False,
    quiet: bool = False,
    webp: bool = True,
    quality: int = 85,
) -> Path:
    """Sync docs/ from reports/ (+ exports on full publish).

    ``html_only`` copies explorer/network HTML and the hub page without
    touching docs/exports/. Full mode incrementally encodes referenced
    images as WebP (or copies originals if ``webp=False``) and prunes
    stale files from docs/exports/.
    """
    if html_only and SITE.exists() and (SITE / "reports").is_dir():
        sources = _sync_report_html(webp=webp)
        _write_hub()
        if not quiet:
            print(f"Synced HTML -> {SITE / 'reports'} ({len(sources)} files)")
        return SITE

    (SITE / "reports").mkdir(parents=True, exist_ok=True)
    (SITE / "exports").mkdir(parents=True, exist_ok=True)

    needed_sources: set[Path] = set()
    for _, raw_html in _sync_report_html(webp=webp):
        for rel in export_refs_from_html(raw_html):
            needed_sources.add(ROOT / rel)

    for extra in (
        "exports/ArtistPresenceIndex/pairwise_network.json",
        "exports/ArtistPresenceIndex/annotations.json",
        "exports/ArtistPresenceIndex/score_summary.json",
    ):
        p = ROOT / extra
        if p.exists():
            needed_sources.add(p)

    expected_dests: set[Path] = set()
    encoded = 0
    copied = 0
    skipped = 0

    for src in sorted(needed_sources):
        if not src.exists():
            print("WARN missing", src)
            continue
        rel = src.relative_to(ROOT)
        if webp and src.suffix.lower() in IMAGE_EXTS:
            dest = (SITE / rel).with_suffix(".webp")
            expected_dests.add(dest.resolve())
            if _encode_webp_if_stale(src, dest, quality=quality):
                encoded += 1
            else:
                skipped += 1
        elif webp and src.name == "pairwise_network.json":
            dest = SITE / rel
            expected_dests.add(dest.resolve())
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(rewrite_export_images_to_webp(src.read_text()))
            copied += 1
        else:
            dest = SITE / rel
            expected_dests.add(dest.resolve())
            if _copy_if_stale(src, dest):
                copied += 1
            else:
                skipped += 1

    # Prune stale files (including old duplicate PNGs) from docs/exports/
    pruned = 0
    exports_site = SITE / "exports"
    if exports_site.exists():
        for existing in sorted(exports_site.rglob("*")):
            if existing.is_file() and existing.resolve() not in expected_dests:
                existing.unlink()
                pruned += 1
        for existing in sorted(exports_site.rglob("*"), reverse=True):
            if existing.is_dir() and not any(existing.iterdir()):
                existing.rmdir()

    _write_hub()
    if not quiet:
        total_bytes = sum(f.stat().st_size for f in SITE.rglob("*") if f.is_file())
        manifest = {
            "files": sum(1 for f in SITE.rglob("*") if f.is_file()),
            "size_mb": round(total_bytes / 1e6, 2),
            "format": "webp" if webp else "original",
            "encoded": encoded,
            "copied": copied,
            "unchanged": skipped,
            "pruned": pruned,
            "reports": REPORTS,
            "mode": "full",
        }
        print(json.dumps(manifest, indent=2))
        print("Built", SITE)
        print("GitHub Pages: Settings -> Pages -> Branch main -> /docs")
    return SITE


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--html-only",
        action="store_true",
        help="Sync HTML reports and hub only without touching docs/exports/.",
    )
    parser.add_argument(
        "--format",
        choices=("webp", "original"),
        default="webp",
        help="Image format in docs/exports/ (default: webp).",
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=85,
        help="WebP encoding quality 1-100 (default: 85).",
    )
    args = parser.parse_args()
    publish(
        html_only=args.html_only,
        quiet=False,
        webp=(args.format == "webp"),
        quality=args.quality,
    )
    if not args.html_only:
        print("Or: Cloudflare/Netlify publish directory `docs` · npx --yes surge docs")


if __name__ == "__main__":
    main()
