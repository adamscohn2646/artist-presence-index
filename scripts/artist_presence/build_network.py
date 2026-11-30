#!/usr/bin/env python3
"""Embed pairwise_network.json and full color maps into reports/ArtistPresenceNetwork.html."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    ARTIST_COLORS,
    STYLE_COLORS,
    load_settings,
    project_path,
    replace_json_assignment,
)
from publish_site import publish

HTML = project_path("reports", "ArtistPresenceNetwork.html")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--no-publish",
        action="store_true",
        help="Skip automatic docs/reports/ HTML sync.",
    )
    args = parser.parse_args()
    settings = load_settings()
    json_path = project_path(settings["exports_root"], "pairwise_network.json")
    if not json_path.exists():
        raise SystemExit(f"Missing {json_path}. Run pairwise_distances.py first.")
    data = json.loads(json_path.read_text())
    html = HTML.read_text()
    html = replace_json_assignment(html, "const DATA = ", data)
    html = replace_json_assignment(html, "const STYLE_COLOR = ", STYLE_COLORS)
    html = replace_json_assignment(html, "const NODE_COLOR = ", ARTIST_COLORS)
    HTML.write_text(html)
    print("Wrote", HTML)
    if not args.no_publish:
        publish(html_only=True, quiet=False)


if __name__ == "__main__":
    main()
