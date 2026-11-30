#!/usr/bin/env python3
"""Pairwise image distances within each Style (artists + baseline).

Writes exports/ArtistPresenceIndex/pairwise_network.json for the network HTML.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    find_artist_image,
    find_baseline,
    load_settings,
    project_path,
    rel_from_reports,
    resolve_batch_dir,
    style_short,
    write_json,
)
from extra_metrics import TorchMetricModels


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0


def mad(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.mean(np.abs(a - b)))


def matrix_from_embeds(embeds: np.ndarray) -> list[list[float]]:
    # embeds: (n, d) L2-normalized -> cosine distance
    sim = embeds @ embeds.T
    dist = np.clip(1.0 - sim, 0.0, 2.0)
    np.fill_diagonal(dist, 0.0)
    return [[round(float(v), 6) for v in row] for row in dist]


def compute_style(
    settings: dict,
    style: dict,
    models: TorchMetricModels,
    *,
    preloaded_rgbs: dict[str, np.ndarray] | None = None,
) -> dict:
    batch = resolve_batch_dir(settings, style)
    artists = settings["artists"]
    nodes = ["Baseline"] + artists
    paths: list[Path] = [find_baseline(batch, style["name"])]
    for i, artist in enumerate(artists, start=1):
        img_path = find_artist_image(batch, i, artist)
        if img_path is None:
            raise FileNotFoundError(f"{artist} in {batch}")
        paths.append(img_path)

    keys = [str(p.resolve()) for p in paths]
    rgbs = [
        preloaded_rgbs[k] if preloaded_rgbs and k in preloaded_rgbs else load_rgb(p)
        for p, k in zip(paths, keys)
    ]

    embeds = [
        models.image_embed(rgb, key).detach().cpu().numpy().reshape(-1)
        for rgb, key in zip(rgbs, keys)
    ]
    embeds_arr = np.stack(embeds, axis=0)

    # Pre-resize and cache LPIPS tensors once per image (no double-resize).
    lpips_tensors = [models.lpips_tensor(rgb, key) for rgb, key in zip(rgbs, keys)]

    n = len(nodes)
    clip = matrix_from_embeds(embeds_arr)
    lpips_m = [[0.0] * n for _ in range(n)]
    mad_m = [[0.0] * n for _ in range(n)]

    pair_idx: list[tuple[int, int]] = []
    batch_a = []
    batch_b = []
    for i in range(n):
        for j in range(i + 1, n):
            pair_idx.append((i, j))
            batch_a.append(lpips_tensors[i])
            batch_b.append(lpips_tensors[j])
            d_mad = round(mad(rgbs[i], rgbs[j]), 6)
            mad_m[i][j] = mad_m[j][i] = d_mad

    lpips_vals = models.lpips_batch(batch_a, batch_b)
    for (i, j), d_lp in zip(pair_idx, lpips_vals):
        v = round(d_lp, 6)
        lpips_m[i][j] = lpips_m[j][i] = v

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


def run_pairwise(
    settings: dict,
    styles: list[dict],
    models: TorchMetricModels,
    *,
    partial: bool = False,
    preloaded_by_slug: dict[str, dict[str, np.ndarray]] | None = None,
) -> Path:
    out = project_path(settings["exports_root"], "pairwise_network.json")
    existing_by_slug: dict[str, dict] = {}
    if partial and out.exists():
        try:
            existing = json.loads(out.read_text())
            for blk in existing.get("styles", []):
                if isinstance(blk, dict) and blk.get("slug"):
                    existing_by_slug[str(blk["slug"])] = blk
        except json.JSONDecodeError:
            existing_by_slug = {}

    for style in styles:
        slug = style["slug"]
        print(f"PAIRWISE {slug}…", flush=True)
        preloaded = preloaded_by_slug.get(slug) if preloaded_by_slug else None
        block = compute_style(settings, style, models, preloaded_rgbs=preloaded)
        existing_by_slug[slug] = block
        m = np.array(block["metrics"]["clip"], dtype=np.float64)
        iu = np.triu_indices(len(m), k=1)
        print(
            f"  mean clip={m[iu].mean():.3f} lpips={np.array(block['metrics']['lpips'])[iu].mean():.3f}",
            flush=True,
        )

    ordered_styles: list[dict] = []
    seen: set[str] = set()
    for style in settings["styles"]:
        slug = style["slug"]
        if slug in existing_by_slug:
            ordered_styles.append(existing_by_slug[slug])
            seen.add(slug)
    for slug, blk in existing_by_slug.items():
        if slug not in seen:
            ordered_styles.append(blk)

    payload = {
        "nodes": ["Baseline"] + settings["artists"],
        "artists": settings["artists"],
        "styles": ordered_styles,
        "note": (
            "Pairwise distances within each Style among Baseline + name-on images. "
            "clip = 1-cos CLIP image embeds; lpips = Alex LPIPS; mad = mean abs RGB."
        ),
    }
    write_json(out, payload)
    print("Wrote", out)
    return out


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
    run_pairwise(settings, styles, models, partial=bool(args.styles))


if __name__ == "__main__":
    main()
