#!/usr/bin/env python3
"""Embed pairwise_network.json into reports/ArtistPresenceNetwork.html."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import load_settings, project_path
from publish_site import publish

HTML = project_path("reports", "ArtistPresenceNetwork.html")
JSON_PATH = project_path("exports", "ArtistPresenceIndex", "pairwise_network.json")



def inject_data(html: str, data: dict) -> str:
    marker = "const DATA = "
    start = html.index(marker) + len(marker)
    # DATA is one JSON object ending at the first `;\n` after balanced braces
    if html[start] != "{":
        raise ValueError("expected JSON object after const DATA =")
    depth = 0
    end = None
    for i in range(start, len(html)):
        ch = html[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    if end is None:
        raise ValueError("could not find end of DATA object")
    return html[:start] + json.dumps(data, separators=(",", ":")) + html[end:]


def main() -> None:
    settings = load_settings()
    json_path = project_path(settings["exports_root"], "pairwise_network.json")
    if not json_path.exists():
        raise SystemExit(f"Missing {json_path}. Run pairwise_distances.py first.")
    data = json.loads(json_path.read_text())
    html = HTML.read_text()
    HTML.write_text(inject_data(html, data))
    print("Wrote", HTML)
    # Keep GitHub Pages tree in lockstep with reports/ (HTML/DATA only).
    publish(html_only=True, quiet=False)


if __name__ == "__main__":
    main()

