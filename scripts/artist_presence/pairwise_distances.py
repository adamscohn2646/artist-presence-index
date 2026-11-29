#!/usr/bin/env python3
"""Pairwise image distances within each Style (artists + baseline).

Writes exports/ArtistPresenceIndex/pairwise_network.json for the network HTML.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    artist_filename,
    baseline_filename,
    load_settings,
    project_path,
    slugify_artist,
    style_dir,
    style_short,
    write_json,
)
from extra_metrics import TorchMetricModels


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0


def resolve_batch(settings: dict, style: dict) -> Path:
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


def find_artist_image(batch_dir: Path, index: int, artist: str) -> Path:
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
    raise FileNotFoundError(f"{artist} in {batch_dir}")


def rel_from_reports(path: Path) -> str:
    root = project_path()
    return "../" + path.resolve().relative_to(root.resolve()).as_posix()


def mad(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.mean(np.abs(a - b)))


def matrix_from_embeds(embeds: np.ndarray) -> list[list[float]]:
    # embeds: (n, d) L2-normalized → cosine distance
    sim = embeds @ embeds.T
    dist = np.clip(1.0 - sim, 0.0, 2.0)
    np.fill_diagonal(dist, 0.0)
    return [[round(float(v), 6) for v in row] for row in dist]


def compute_style(
    settings: dict,
    style: dict,
    models: TorchMetricModels,
) -> dict:
    batch = resolve_batch(settings, style)
    artists = settings["artists"]
    nodes = ["Baseline"] + artists
    paths: list[Path] = [find_baseline(batch, style["name"])]
    for i, artist in enumerate(artists, start=1):
        paths.append(find_artist_image(batch, i, artist))

    rgbs = [load_rgb(p) for p in paths]
    keys = [str(p.resolve()) for p in paths]

    embeds = []
    for rgb, key in zip(rgbs, keys):
        e = models.image_embed(rgb, key).detach().cpu().numpy().reshape(-1)
        embeds.append(e)
    embeds_arr = np.stack(embeds, axis=0)

    n = len(nodes)
    clip = matrix_from_embeds(embeds_arr)
    lpips_m = [[0.0] * n for _ in range(n)]
    mad_m = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1, n):
            # LPIPS on downsampled pair
            a = cv2.resize(rgbs[i], (256, 144), interpolation=cv2.INTER_AREA)
            b = cv2.resize(rgbs[j], (256, 144), interpolation=cv2.INTER_AREA)
            d_lp = models.lpips_distance(a, b)
            d_mad = mad(rgbs[i], rgbs[j])
            lpips_m[i][j] = lpips_m[j][i] = round(d_lp, 6)
            mad_m[i][j] = mad_m[j][i] = round(d_mad, 6)

    return {
        "slug": style["slug"],
        "short": style_short(style),
        "full": style["name"],
        "nodes": nodes,
        "images": [rel_from_reports(p) for p in paths],
        "metrics": {
            "clip": clip,
            "lpips": lpips_m,
            "mad": mad_m,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--style", action="append", dest="styles")
    args = parser.parse_args()
    settings = load_settings()
    styles = settings["styles"]
    if args.styles:
        wanted = set(args.styles)
        styles = [s for s in styles if s["slug"] in wanted]

    models = TorchMetricModels.load()
    payload = {
        "nodes": ["Baseline"] + settings["artists"],
        "artists": settings["artists"],
        "styles": [],
        "note": (
            "Pairwise distances within each Style among Baseline + name-on images. "
            "clip = 1-cos CLIP image embeds; lpips = Alex LPIPS; mad = mean abs RGB."
        ),
    }
    for style in styles:
        print(f"PAIRWISE {style['slug']}…", flush=True)
        block = compute_style(settings, style, models)
        payload["styles"].append(block)
        # quick sanity: mean off-diagonal CLIP
        m = np.array(block["metrics"]["clip"], dtype=np.float64)
        iu = np.triu_indices(len(m), k=1)
        print(
            f"  mean clip={m[iu].mean():.3f} lpips={np.array(block['metrics']['lpips'])[iu].mean():.3f}",
            flush=True,
        )

    out = project_path(settings["exports_root"], "pairwise_network.json")
    write_json(out, payload)
    print("Wrote", out)


if __name__ == "__main__":
    main()
