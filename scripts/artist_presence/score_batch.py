#!/usr/bin/env python3
"""Score Artist Presence batches: core Δ plus extended presence metrics."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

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
    write_json,
)
from extra_metrics import TorchMetricModels, score_extended


def load_rgb(path: Path) -> np.ndarray:
    img = Image.open(path).convert("RGB")
    return np.asarray(img, dtype=np.float32) / 255.0


def ssim_gray(a: np.ndarray, b: np.ndarray) -> float:
    """Structural similarity on luminance (numpy-only)."""
    la = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]
    lb = 0.299 * b[:, :, 0] + 0.587 * b[:, :, 1] + 0.114 * b[:, :, 2]
    c1 = (0.01) ** 2
    c2 = (0.03) ** 2
    mu_a = float(la.mean())
    mu_b = float(lb.mean())
    var_a = float(la.var())
    var_b = float(lb.var())
    cov = float(((la - mu_a) * (lb - mu_b)).mean())
    num = (2 * mu_a * mu_b + c1) * (2 * cov + c2)
    den = (mu_a**2 + mu_b**2 + c1) * (var_a + var_b + c2)
    return float(num / den)


def presence_delta(inv_ssim: float, mad: float) -> float:
    structural = min(max(inv_ssim, 0.0), 1.0)
    return 0.5 * structural + 0.5 * min(mad / 0.25, 1.0)


def score_pair(
    baseline: np.ndarray,
    image: np.ndarray,
    artist: str,
    models: TorchMetricModels | None,
    *,
    base_key: str | None = None,
    image_key: str | None = None,
) -> dict:
    ssim = ssim_gray(baseline, image)
    mad = float(np.mean(np.abs(image - baseline)))
    inv = 1.0 - ssim
    out = {
        "ssim": round(ssim, 6),
        "inv_ssim": round(inv, 6),
        "mad": round(mad, 6),
        "delta": round(presence_delta(inv, mad), 6),
    }
    out.update(
        score_extended(
            baseline,
            image,
            artist,
            models,
            base_key=base_key,
            image_key=image_key,
        )
    )
    return out


def resolve_batch_dir(settings: dict, style: dict) -> Path:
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
    matches = sorted(batch_dir.glob("*baseline*.*"))
    matches = [p for p in matches if p.suffix.lower() in {".jpg", ".jpeg", ".png"}]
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
    return None


CSV_FIELDS = [
    "rank",
    "artist",
    "delta",
    "inv_ssim",
    "mad",
    "ssim",
    "lpips",
    "clip_dist",
    "clip_artist_pull",
    "mad_fg",
    "mad_bg",
    "mad_fg_bg_ratio",
    "inv_ssim_fg",
    "inv_ssim_bg",
    "hue_emd",
    "palette_dist",
    "edge_density_delta",
    "edge_map_mad",
    "centroid_shift",
    "fg_area_delta",
    "bbox_scale_delta",
    "file",
]


def score_style(
    settings: dict,
    style: dict,
    models: TorchMetricModels | None,
) -> dict:
    batch_dir = resolve_batch_dir(settings, style)
    if not batch_dir.exists():
        raise FileNotFoundError(batch_dir)
    baseline_path = find_baseline(batch_dir, style["name"])
    baseline = load_rgb(baseline_path)
    base_key = str(baseline_path.resolve())
    rows = []
    for i, artist in enumerate(settings["artists"], start=1):
        path = find_artist_image(batch_dir, i, artist)
        if path is None:
            rows.append(
                {
                    "rank": None,
                    "artist": artist,
                    "file": None,
                    "missing": True,
                }
            )
            continue
        metrics = score_pair(
            baseline,
            load_rgb(path),
            artist,
            models,
            base_key=base_key,
            image_key=str(path.resolve()),
        )
        rows.append(
            {
                "artist": artist,
                "file": path.name,
                "missing": False,
                **metrics,
            }
        )

    ranked = sorted(
        [r for r in rows if not r.get("missing")],
        key=lambda r: (r["delta"], r.get("lpips", 0), r["inv_ssim"], r["mad"]),
        reverse=True,
    )
    for i, r in enumerate(ranked, start=1):
        r["rank"] = i

    payload = {
        "style": style["name"],
        "slug": style["slug"],
        "batch_dir": str(batch_dir.relative_to(project_path())),
        "baseline": baseline_path.name,
        "formula": "delta = 0.5*(1-SSIM) + 0.5*clip(MAD/0.25,0,1)",
        "extended": [
            "lpips",
            "clip_dist",
            "clip_artist_pull",
            "mad_fg/mad_bg",
            "hue_emd",
            "palette_dist",
            "edge_*",
            "centroid_shift",
            "bbox_scale_delta",
        ],
        "rows": ranked,
    }

    out_dir = style_dir(settings, style["slug"])
    out_dir.mkdir(parents=True, exist_ok=True)
    write_json(out_dir / "scores.json", payload)

    csv_path = out_dir / "scores.csv"
    with csv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for r in ranked:
            writer.writerow({k: r.get(k) for k in CSV_FIELDS})
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--style",
        action="append",
        dest="styles",
        help="Style slug to score (repeatable). Default: all styles in settings.",
    )
    parser.add_argument(
        "--no-torch",
        action="store_true",
        help="Skip CLIP/LPIPS (classical metrics only).",
    )
    args = parser.parse_args()
    settings = load_settings()
    styles = settings["styles"]
    if args.styles:
        wanted = set(args.styles)
        styles = [s for s in styles if s["slug"] in wanted]

    models = None if args.no_torch else TorchMetricModels.load()

    summary_path = project_path(settings["exports_root"], "score_summary.json")
    # Partial --style runs merge into the existing summary so other Styles stay listed.
    by_slug: dict[str, dict] = {}
    if args.styles and summary_path.exists():
        try:
            for row in json.loads(summary_path.read_text()):
                if isinstance(row, dict) and row.get("slug"):
                    by_slug[str(row["slug"])] = row
        except json.JSONDecodeError:
            by_slug = {}

    for style in styles:
        payload = score_style(settings, style, models)
        top = payload["rows"][0] if payload["rows"] else None
        by_slug[style["slug"]] = {
            "slug": style["slug"],
            "top": top["artist"] if top else None,
            "n": len(payload["rows"]),
            "top_clip_pull": top.get("clip_artist_pull") if top else None,
            "top_lpips": top.get("lpips") if top else None,
        }
        extra = ""
        if top and "lpips" in top:
            extra = (
                f" · LPIPS={top['lpips']:.3f} · "
                f"CLIPdist={top['clip_dist']:.3f} · "
                f"pull={top['clip_artist_pull']:+.3f}"
            )
        print(
            f"SCORED {style['slug']}: "
            + ", ".join(
                f"{r['rank']}.{r['artist']} Δ={r['delta']:.3f}"
                for r in payload["rows"][:3]
            )
            + extra
        )

    # Stable order = settings roster; append any orphan summary rows last.
    summary = []
    seen: set[str] = set()
    for style in settings["styles"]:
        slug = style["slug"]
        if slug in by_slug:
            summary.append(by_slug[slug])
            seen.add(slug)
    for slug, row in by_slug.items():
        if slug not in seen:
            summary.append(row)
    write_json(summary_path, summary)


if __name__ == "__main__":
    main()
