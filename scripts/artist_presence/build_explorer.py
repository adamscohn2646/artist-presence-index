#!/usr/bin/env python3
"""Rebuild reports/ArtistPresenceExplorer.html embedded DATA from scores + annotations."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import load_settings, project_path, style_dir, style_short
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

STYLE_COLORS = {
    "SF color": "var(--accent)",
    "Fantasy": "var(--blue)",
    "Fantasy B&W": "var(--purple)",
    "SF B&W": "var(--green)",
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


def last_name(artist: str) -> str:
    return artist.split()[-1]


def record_id(slug: str, artist: str) -> str:
    return f"{slug}__{artist.replace(' ', '_')}"


def load_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0


def rgb_to_hsv(rgb: np.ndarray):
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    diff = mx - mn
    s = np.where(mx == 0, 0, diff / np.maximum(mx, 1e-8))
    v = mx
    h = np.zeros_like(mx)
    mask = diff > 1e-8
    idx = (mx == r) & mask
    h[idx] = ((g[idx] - b[idx]) / diff[idx]) % 6
    idx = (mx == g) & mask
    h[idx] = (b[idx] - r[idx]) / diff[idx] + 2
    idx = (mx == b) & mask
    h[idx] = (r[idx] - g[idx]) / diff[idx] + 4
    return h / 6.0, s, v


def color_metrics(path: Path) -> dict:
    rgb = load_rgb(path)
    step = max(1, min(rgb.shape[0], rgb.shape[1]) // 256)
    small = rgb[::step, ::step]
    h, s, v = rgb_to_hsv(small)
    warm_center = 0.05
    dh = np.minimum(np.abs(h - warm_center), 1 - np.abs(h - warm_center))
    warmth = float((np.clip(1 - dh / 0.5, 0, 1) * s * v).mean())
    ang = 2 * np.pi * h
    hue_mean = float((np.arctan2(np.sin(ang).mean(), np.cos(ang).mean()) / (2 * np.pi)) % 1)
    hue_spread = float(np.sqrt(max(0, 1 - (np.sin(ang).mean() ** 2 + np.cos(ang).mean() ** 2))) * 2)
    q = (np.clip(small * 255, 0, 255).astype(np.int32) // 51) * 51
    counts = Counter(map(tuple, q.reshape(-1, 3).tolist()))
    total = sum(counts.values())
    palette = [{"rgb": list(t), "frac": c / total} for t, c in counts.most_common(5)]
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


def resolve_batch(style: dict) -> Path:
    if style.get("existing_export"):
        return ROOT / style["existing_export"]
    return style_dir(load_settings(), style["slug"])


def rel_from_reports(path: Path) -> str:
    """HTML lives in reports/; image srcs must be ../exports/..."""
    rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
    return f"../{rel}"


def find_baseline(batch: Path, style_name: str) -> Path:
    token = re.sub(r"[^A-Za-z0-9]+", "", style_name)
    preferred = batch / f"00_baseline__{token}.png"
    if preferred.exists():
        return preferred
    for name in (
        "02_baselineA__ScienceFictionIllustration.jpg",
        "00_baseline.jpg",
        "00_baseline.png",
    ):
        p = batch / name
        if p.exists():
            return p
    matches = [
        p
        for p in sorted(batch.glob("*baseline*.*"))
        if p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    ]
    if matches:
        return matches[0]
    raise FileNotFoundError(batch)


def find_artist(batch: Path, i: int, artist: str) -> Path:
    slug = re.sub(r"[^A-Za-z0-9]+", "", artist)
    direct = batch / f"{i:02d}_{slug}__name_on.png"
    if direct.exists():
        return direct
    for pat in [f"*_{slug}__name_on.png", f"*_{slug}__name_on.jpg"]:
        m = sorted(batch.glob(pat))
        if m:
            return m[0]
    for pat in [f"{i:02d}_{slug}*.jpg", f"*{slug}*.jpg"]:
        m = [p for p in sorted(batch.glob(pat)) if "baseline" not in p.name.lower()]
        if m:
            return m[0]
    raise FileNotFoundError(f"{artist} in {batch}")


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

    baselines_meta: dict = {}
    for style in settings["styles"]:
        short = style_short(style)
        batch = resolve_batch(style)
        base_path = find_baseline(batch, style["name"])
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
        scores = json.loads((style_dir(settings, style["slug"]) / "scores.json").read_text())
        medians[short] = float(np.median([r["delta"] for r in scores["rows"]]))
        medians_inv[short] = float(np.median([r["inv_ssim"] for r in scores["rows"]]))
        medians_mad[short] = float(np.median([r["mad"] for r in scores["rows"]]))
        for k in EXTENDED_KEYS:
            vals = [r[k] for r in scores["rows"] if k in r and r[k] is not None]
            if vals:
                medians_ext[k][short] = float(np.median(vals))

    artist_out = {a: [] for a in settings["artists"]}
    records = []
    for style in settings["styles"]:
        slug = style["slug"]
        short = style_short(style)
        full = style["name"]
        scores = json.loads((style_dir(settings, slug) / "scores.json").read_text())
        batch = resolve_batch(style)
        base_path = find_baseline(batch, full)
        base_rel = rel_from_reports(base_path)
        base_color = baselines_meta.get(short, {}).get("color")
        for r in scores["rows"]:
            artist = r["artist"]
            i = settings["artists"].index(artist) + 1
            img = find_artist(batch, i, artist)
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
    }


def replace_data(html: str, data: dict) -> str:
    start = html.index("const DATA = ") + len("const DATA = ")
    depth = 0
    end = None
    for j, c in enumerate(html[start:]):
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                end = start + j + 1
                break
    if end is None:
        raise RuntimeError("DATA block not found")
    return html[:start] + json.dumps(data, separators=(",", ":")) + html[end:]


def replace_style_color(html: str) -> str:
    sc_start = html.index("const STYLE_COLOR = {")
    sc_end = html.index("};", sc_start) + 2
    lines = ["const STYLE_COLOR = {"]
    for k, v in STYLE_COLORS.items():
        lines.append(f"  {json.dumps(k)}: {json.dumps(v)},")
    lines.append("};")
    return html[:sc_start] + "\n".join(lines) + html[sc_end:]


def main() -> None:
    data = build_data()
    html = HTML.read_text()
    html = replace_data(html, data)
    html = replace_style_color(html)
    HTML.write_text(html)
    print(f"Wrote DATA styles={len(data['styles'])} records={len(data['records'])}")
    # Keep GitHub Pages tree in lockstep with reports/ (HTML/DATA only).
    publish(html_only=True, quiet=False)


if __name__ == "__main__":
    main()

