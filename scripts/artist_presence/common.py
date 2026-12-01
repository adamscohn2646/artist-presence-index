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


def resolve_batch_dir(settings: dict[str, Any], style: dict[str, Any]) -> Path:
    if style.get("existing_export"):
        return project_path(style["existing_export"])
    return style_dir(settings, style["slug"])


def find_baseline(batch_dir: Path, style_name: str) -> Path:
    preferred = batch_dir / baseline_filename(style_name)
    if preferred.exists():
        return preferred
    for name in (
        "02_baselineA__ScienceFictionIllustration.jpg",
        "00_baseline.jpg",
        "00_baseline.png",
    ):
        p = batch_dir / name
        if p.exists():
            return p
    matches = [
        p
        for p in sorted(batch_dir.glob("*baseline*.*"))
        if p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    ]
    if matches:
        return matches[0]
    raise FileNotFoundError(f"no baseline in {batch_dir}")


def find_artist_image(batch_dir: Path, index: int, artist: str) -> Path | None:
    direct = batch_dir / artist_filename(index, artist)
    if direct.exists():
        return direct
    slug = slugify_artist(artist)
    for pattern in (
        f"*_{slug}__name_on.png",
        f"*_{slug}__name_on.jpg",
        f"*{slug}*name_on*.png",
        f"*{slug}*name_on*.jpg",
    ):
        matches = sorted(batch_dir.glob(pattern))
        if matches:
            return matches[0]
    for pattern in (f"{index:02d}_{slug}*.jpg", f"*{slug}*.jpg"):
        matches = [
            p for p in sorted(batch_dir.glob(pattern)) if "baseline" not in p.name.lower()
        ]
        if matches:
            return matches[0]
    return None


def rel_from_reports(path: Path) -> str:
    """HTML lives in reports/; image srcs must be ../exports/..."""
    rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
    return f"../{rel}"


def replace_json_assignment(html: str, marker: str, data: Any) -> str:
    """Safely replace a JSON object/array literal after `marker` using stdlib JSONDecoder."""
    start = html.index(marker) + len(marker)
    decoder = json.JSONDecoder()
    _, end = decoder.raw_decode(html, start)
    return html[:start] + json.dumps(data, separators=(",", ":")) + html[end:]


# Shared color palettes for Explorer and Network HTML views.
STYLE_COLORS: dict[str, str] = {
    "SF color": "#e07a3a",
    "Fantasy": "#5b8def",
    "Fantasy B&W": "#9b7bdb",
    "SF B&W": "#3dbf8f",
    "Pulp": "#d4a017",
    "Dark": "#8b6b9e",
    "High": "#4ecdc4",
    "Fairytale": "#ff8fab",
    "Fairy": "#c3f584",
    "Dragon": "#e76f51",
    "Heroic": "#f4a261",
    "Medieval": "#a98467",
    "Mythic": "#c77dff",
    "Abstract": "#ff6b6b",
    "Figure": "#4d96ff",
    "Still Life": "#6bcb77",
    "Color": "#ffd93d",
    "Technical": "#95a5a6",
    "Squash": "#ff9f1c",
    "Character": "#2ec4b6",
    "Pastoral": "#7cb518",
}

ARTIST_COLORS: dict[str, str] = {
    "Baseline": "#9aa3b2",
    "Larry Elmore": "#e07a3a",
    "Keith Parkinson": "#5b8def",
    "Jeff Easley": "#3dbf8f",
    "Clyde Caldwell": "#d4a017",
    "David Deitrick": "#9b7bdb",
    "Chris Foss": "#e25c5c",
    "David Trampier": "#4ecdc4",
    "Frank Frazetta": "#f0c14b",
    "Richard Powers": "#ff6b6b",
    "Paul Lehr": "#7cb518",
    "Frank Kelly Freas": "#ff9f1c",
    "Ed Emshwiller": "#c77dff",
    "John Schoenherr": "#a98467",
    "Barbara Remington": "#ff8fab",
    "Jack Gaughan": "#2ec4b6",
    "Greg Hildebrandt": "#6bcb77",
    "Rick Guidice": "#ff7f50",
    "Don Davis": "#20b2aa",
    "Gino D'Achille": "#da70d6",
    "John Berkeley": "#cd853f",
}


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
