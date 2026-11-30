#!/usr/bin/env python3
"""Rebuild reports/ArtistPresenceExplorer.html embedded DATA from scores + annotations."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    STYLE_COLORS,
    find_artist_image,
    find_baseline,
    load_settings,
    project_path,
    rel_from_reports,
    replace_json_assignment,
    resolve_batch_dir,
    style_dir,
    style_short,
)
from extra_metrics import rgb_to_hsv
from publish_site import publish

ROOT = project_path()
HTML = ROOT / "reports" / "ArtistPresenceExplorer.html"
ANN_PATH = ROOT / "exports" / "ArtistPresenceIndex" / "annotations.json"

COLOR_STYLES = {
    "SF color",
    "Fantasy",
    "Pulp",
    "Dark",
    "High",
    "Fairytale",
    "Fairy",
    "Dragon",
    "Heroic",
    "Medieval",
    "Mythic",
    "Abstract",
    "Figure",
    "Still Life",
    "Color",
    "Technical",
    "Squash",
    "Character",
    "Pastoral",
}

EXTENDED_KEYS = [
    "lpips",
    "clip_dist",
    "clip_cos",
    "clip_artist_pull",
    "clip_artist_sim_base",
    "clip_artist_sim_name",
    "mad_fg",
    "mad_bg",
    "mad_fg_bg_ratio",
    "inv_ssim_fg",
    "inv_ssim_bg",
    "hue_emd",
    "palette_dist",
    "edge_density_delta",
    "edge_energy_delta",
    "edge_map_mad",
    "centroid_shift",
    "fg_area_delta",
    "bbox_scale_delta",
]

_PALETTE_LEVELS = np.arange(6, dtype=np.int32) * 51
_PALETTE_GRID = np.stack(
    np.meshgrid(_PALETTE_LEVELS, _PALETTE_LEVELS, _PALETTE_LEVELS, indexing="ij"),
    axis=-1,
).reshape(216, 3)


def last_name(artist: str) -> str:
    return artist.split()[-1]


def record_id(slug: str, artist: str) -> str:
    return f"{slug}__{artist.replace(' ', '_')}"


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0


def color_metrics(path: Path) -> dict:
    rgb = load_rgb(path)
    step = max(1, min(rgb.shape[0], rgb.shape[1]) // 256)
    small = rgb[::step, ::step]
    h, s, v = rgb_to_hsv(small)
    warm_center = 0.05
    dh = np.minimum(np.abs(h - warm_center), 1 - np.abs(h - warm_center))
    warmth = float((np.clip(1 - dh / 0.5, 0, 1) * s * v).mean())
    ang = 2 * np.pi * h
    sin_m = float(np.sin(ang).mean())
    cos_m = float(np.cos(ang).mean())
    hue_mean = float((np.arctan2(sin_m, cos_m) / (2 * np.pi)) % 1)
    hue_spread = float(np.sqrt(max(0.0, 1.0 - (sin_m**2 + cos_m**2))) * 2)

    q = np.clip((small * 255.0).astype(np.int32) // 51, 0, 5)
    bins = q[:, :, 0] * 36 + q[:, :, 1] * 6 + q[:, :, 2]
    counts = np.bincount(bins.ravel(), minlength=216)
    total = int(counts.sum()) or 1
    nz = np.flatnonzero(counts)
    top_idx = nz[np.argsort(-counts[nz], kind="stable")[:5]]
    palette = [
        {"rgb": _PALETTE_GRID[idx].tolist(), "frac": float(counts[idx]) / total}
        for idx in top_idx
    ]
    return {
        "meanSaturation": round(float(s.mean()), 4),
        "meanValue": round(float(v.mean()), 4),
        "satP90": round(float(np.quantile(s, 0.9)), 4),
        "warmth": round(warmth, 4),
        "hueMean": round(hue_mean, 4),
        "hueSpread": round(hue_spread, 4),
        "chromaMass": round(float((s > 0.12).mean()), 4),
        "palette": palette,
    }


def palette_summary(color: dict, base_color: dict | None) -> dict:
    vivid = 10 * (0.55 * color["satP90"] + 0.45 * color["chromaMass"])
    vivid = 0.7 * vivid + 0.3 * (
        10 * (0.5 * color["meanSaturation"] + 0.5 * color["chromaMass"])
    )
    vivid = float(np.clip(round(vivid, 1), 0, 10))
    temp = "warm" if color["warmth"] >= 0.12 else "cool"
    band = (
        "vivid"
        if color["satP90"] >= 0.55
        else ("mid" if color["satP90"] >= 0.35 else "muted")
    )
    out = {
        "vividness": vivid,
        "temperature": temp,
        "saturationBand": band,
        "label": f"{band}/{temp}",
    }
    if base_color:
        out["deltaSatVsBaseline"] = round(
            color["meanSaturation"] - base_color["meanSaturation"], 3
        )
        out["deltaWarmVsBaseline"] = round(color["warmth"] - base_color["warmth"], 3)
    else:
        out["deltaSatVsBaseline"] = 0.0
        out["deltaWarmVsBaseline"] = 0.0
    return out


def camel(key: str) -> str:
    parts = key.split("_")
    return parts[0] + "".join(p.title() for p in parts[1:])


def build_data() -> dict:
    settings = load_settings()
    ann = (
        json.loads(ANN_PATH.read_text())
        if ANN_PATH.exists()
        else {"baselines": {}, "records": {}}
    )
    has_annotations = bool(ann.get("records"))

    baselines_meta: dict = {}
    scores_cache: dict[str, dict] = {}
    for style in settings["styles"]:
        slug = style["slug"]
        short = style_short(style)
        batch = resolve_batch_dir(settings, style)
        base_path = find_baseline(batch, style["name"])
        scores_cache[slug] = json.loads(
            (style_dir(settings, slug) / "scores.json").read_text()
        )
        if short in COLOR_STYLES:
            if short in ann.get("baselines", {}) and ann["baselines"][short].get("color"):
                color = ann["baselines"][short]["color"]
            else:
                color = color_metrics(base_path)
            baselines_meta[short] = {
                "color": color,
                "image": rel_from_reports(base_path),
            }
        else:
            baselines_meta[short] = ann.get("baselines", {}).get(short, {})

    medians: dict = {}
    medians_inv: dict = {}
    medians_mad: dict = {}
    medians_ext: dict[str, dict] = {k: {} for k in EXTENDED_KEYS}

    for style in settings["styles"]:
        short = style_short(style)
        scores = scores_cache[style["slug"]]
        medians[short] = float(np.median([r["delta"] for r in scores["rows"]]))
        medians_inv[short] = float(np.median([r["inv_ssim"] for r in scores["rows"]]))
        medians_mad[short] = float(np.median([r["mad"] for r in scores["rows"]]))
        for k in EXTENDED_KEYS:
            vals = [r[k] for r in scores["rows"] if k in r and r[k] is not None]
            if vals:
                medians_ext[k][short] = float(np.median(vals))

    artist_index = {a: idx for idx, a in enumerate(settings["artists"], start=1)}
    artist_out = {a: [] for a in settings["artists"]}
    records = []
    for style in settings["styles"]:
        slug = style["slug"]
        short = style_short(style)
        full = style["name"]
        scores = scores_cache[slug]
        batch = resolve_batch_dir(settings, style)
        base_path = find_baseline(batch, full)
        base_rel = rel_from_reports(base_path)
        base_color = baselines_meta.get(short, {}).get("color")
        for r in scores["rows"]:
            artist = r["artist"]
            i = artist_index[artist]
            img = find_artist_image(batch, i, artist)
            if img is None:
                raise FileNotFoundError(f"{artist} in {batch}")
            rid = record_id(slug, artist)
            delta_from = r["delta"] - medians[short]
            artist_out[artist].append(abs(delta_from))
            ann_r = ann.get("records", {}).get(rid, {})
            rec = {
                "id": rid,
                "artist": artist,
                "last": last_name(artist),
                "styleSlug": slug,
                "styleShort": short,
                "styleFull": full,
                "rank": r["rank"],
                "delta": r["delta"],
                "invSsim": r["inv_ssim"],
                "mad": r["mad"],
                "deltaFromMed": round(delta_from, 6),
                "invSsimFromMed": round(r["inv_ssim"] - medians_inv[short], 6),
                "madFromMed": round(r["mad"] - medians_mad[short], 6),
                "baseline": base_rel,
                "image": rel_from_reports(img),
                "mainSubjectType": ann_r.get("mainSubjectType", "—"),
                "mainSubjectCardinality": ann_r.get("mainSubjectCardinality", "—"),
                "subjectCount": ann_r.get("subjectCount"),
                "mainSubjectChanged": ann_r.get("mainSubjectChanged", False),
                "subjectCountChanged": ann_r.get("subjectCountChanged", False),
                "subjectCountDelta": ann_r.get("subjectCountDelta", 0),
                "subjectNotes": ann_r.get("subjectNotes", ""),
            }
            for k in EXTENDED_KEYS:
                if k in r:
                    rec[camel(k)] = r[k]
                    med = medians_ext[k].get(short)
                    if med is not None:
                        rec[camel(k) + "FromMed"] = round(r[k] - med, 6)
            if short in COLOR_STYLES:
                color = ann_r.get("color") or color_metrics(img)
                rec["color"] = color
                if ann_r.get("palette"):
                    pal = dict(ann_r["palette"])
                    if base_color:
                        pal["deltaSatVsBaseline"] = round(
                            color["meanSaturation"] - base_color["meanSaturation"], 3
                        )
                        pal["deltaWarmVsBaseline"] = round(
                            color["warmth"] - base_color["warmth"], 3
                        )
                    rec["palette"] = pal
                else:
                    rec["palette"] = palette_summary(color, base_color)
            records.append(rec)

    return {
        "styles": [
            {"slug": s["slug"], "short": style_short(s), "full": s["name"]}
            for s in settings["styles"]
        ],
        "artists": settings["artists"],
        "artistsByOutlier": sorted(
            settings["artists"],
            key=lambda a: -float(np.mean(artist_out[a])) if artist_out[a] else 0,
        ),
        "records": records,
        "medians": medians,
        "mediansInvSsim": medians_inv,
        "mediansMad": medians_mad,
        "mediansExt": {camel(k): v for k, v in medians_ext.items()},
        "baselinesMeta": baselines_meta,
        "colorStyles": sorted(COLOR_STYLES),
        "hasAnnotations": has_annotations,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--no-publish",
        action="store_true",
        help="Skip automatic docs/reports/ HTML sync.",
    )
    args = parser.parse_args()
    data = build_data()
    html = HTML.read_text()
    html = replace_json_assignment(html, "const DATA = ", data)
    html = replace_json_assignment(html, "const STYLE_COLOR = ", STYLE_COLORS)
    HTML.write_text(html)
    print(f"Wrote DATA styles={len(data['styles'])} records={len(data['records'])}")
    if not args.no_publish:
        publish(html_only=True, quiet=False)


if __name__ == "__main__":
    main()
