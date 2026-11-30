"""Shared helpers for Artist Presence Index batches."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SETTINGS_PATH = Path(__file__).resolve().parent / "settings.json"


def load_settings() -> dict[str, Any]:
    return json.loads(SETTINGS_PATH.read_text())


def project_path(*parts: str) -> Path:
    return ROOT.joinpath(*parts)


def style_dir(settings: dict[str, Any], slug: str) -> Path:
    return project_path(settings["exports_root"], slug)


def slugify_artist(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "", name)


def style_slug_token(style_name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "", style_name)


def prompt_for(artist: str | None, style: str) -> str:
    if artist is None:
        return style
    return f"{style} by {artist}"


def baseline_filename(style_name: str) -> str:
    return f"00_baseline__{style_slug_token(style_name)}.png"


def artist_filename(index: int, artist: str) -> str:
    return f"{index:02d}_{slugify_artist(artist)}__name_on.png"


def config_json(settings: dict[str, Any]) -> str:
    payload = {
        "shift": settings["shift"],
        "loras": [
            {
                "file": settings["lora_file"],
                "weight": settings["lora_weight"],
                "version": settings["lora_version"],
            }
        ],
    }
    return json.dumps(payload, separators=(",", ":"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


# Optional short labels for explorers (override via style["short"] in settings.json).
DEFAULT_SHORT = {
    "science_fiction_illustration": "SF color",
    "fantasy_illustration": "Fantasy",
    "fantasy_illustration_bw_line_art": "Fantasy B&W",
    "science_fiction_illustration_bw_line_art": "SF B&W",
    "pulp_fantasy_illustration": "Pulp",
    "dark_fantasy_illustration": "Dark",
    "high_fantasy_illustration": "High",
    "fairytale_fantasy_illustration": "Fairytale",
    "fairy_fantasy_illustration": "Fairy",
    "dragon_fantasy_illustration": "Dragon",
    "heroic_fantasy_illustration": "Heroic",
    "medieval_fantasy_illustration": "Medieval",
    "mythic_fantasy_illustration": "Mythic",
    "abstract_painting": "Abstract",
    "figure_drawing": "Figure",
    "still_life": "Still Life",
    "color_study": "Color",
    "technical_drawing": "Technical",
    "squash_and_stretch_animation": "Squash",
    "character_study": "Character",
    "pastoral_scene": "Pastoral",
}


def style_short(style: dict[str, Any]) -> str:
    if style.get("short"):
        return str(style["short"])
    slug = style.get("slug", "")
    if slug in DEFAULT_SHORT:
        return DEFAULT_SHORT[slug]
    # Fallback: first word of the Style name
    name = str(style.get("name") or slug)
    return name.split(",")[0].split()[0][:16]
