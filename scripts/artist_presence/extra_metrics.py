"""Extended Artist Presence metrics: CLIP, LPIPS, region, hue, edge, composition."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any

import cv2
import numpy as np
import torch
from PIL import Image
from scipy.optimize import linear_sum_assignment
from scipy.stats import wasserstein_distance


def _device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")


def luminance(rgb: np.ndarray) -> np.ndarray:
    return 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]


def _norm01(x: np.ndarray) -> np.ndarray:
    lo, hi = float(x.min()), float(x.max())
    if hi - lo < 1e-8:
        return np.zeros_like(x)
    return (x - lo) / (hi - lo)


def rgb_to_hsv(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    diff = mx - mn
    s = np.where(mx == 0, 0.0, diff / np.maximum(mx, 1e-8))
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


def foreground_mask(rgb: np.ndarray) -> np.ndarray:
    """Center-weighted chroma + edge saliency; top ~45% as figure."""
    h, w = rgb.shape[:2]
    gray = luminance(rgb)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    edges = np.sqrt(gx * gx + gy * gy)
    chroma = rgb.max(axis=2) - rgb.min(axis=2)
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt(((yy - h / 2) / (h / 2)) ** 2 + ((xx - w / 2) / (w / 2)) ** 2)
    center = np.clip(1.0 - dist, 0.0, 1.0)
    score = (
        0.40 * _norm01(chroma)
        + 0.35 * _norm01(edges)
        + 0.25 * center
    )
    score = cv2.GaussianBlur(score.astype(np.float32), (0, 0), 3)
    thr = float(np.quantile(score, 0.55))
    mask = score >= thr
    # clean small holes / speckles
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    mask_u8 = mask.astype(np.uint8) * 255
    mask_u8 = cv2.morphologyEx(mask_u8, cv2.MORPH_CLOSE, k)
    mask_u8 = cv2.morphologyEx(mask_u8, cv2.MORPH_OPEN, k)
    return mask_u8 > 0


def masked_mad(a: np.ndarray, b: np.ndarray, mask: np.ndarray) -> float:
    if mask.sum() < 64:
        return float(np.mean(np.abs(a - b)))
    return float(np.mean(np.abs(a[mask] - b[mask])))


def masked_ssim(a: np.ndarray, b: np.ndarray, mask: np.ndarray) -> float:
    la = luminance(a)
    lb = luminance(b)
    if mask.sum() < 64:
        ma = la.ravel()
        mb = lb.ravel()
    else:
        ma = la[mask]
        mb = lb[mask]
    c1 = 0.01**2
    c2 = 0.03**2
    mu_a = float(ma.mean())
    mu_b = float(mb.mean())
    var_a = float(ma.var())
    var_b = float(mb.var())
    cov = float(((ma - mu_a) * (mb - mu_b)).mean())
    num = (2 * mu_a * mu_b + c1) * (2 * cov + c2)
    den = (mu_a**2 + mu_b**2 + c1) * (var_a + var_b + c2)
    return float(num / den)


def region_metrics(baseline: np.ndarray, image: np.ndarray) -> dict[str, float]:
    m0 = foreground_mask(baseline)
    m1 = foreground_mask(image)
    fg = m0 | m1
    bg = ~fg
    mad_fg = masked_mad(baseline, image, fg)
    mad_bg = masked_mad(baseline, image, bg)
    inv_fg = 1.0 - masked_ssim(baseline, image, fg)
    inv_bg = 1.0 - masked_ssim(baseline, image, bg)
    return {
        "mad_fg": round(mad_fg, 6),
        "mad_bg": round(mad_bg, 6),
        "mad_fg_bg_ratio": round(mad_fg / max(mad_bg, 1e-6), 4),
        "inv_ssim_fg": round(float(np.clip(inv_fg, 0, 2)), 6),
        "inv_ssim_bg": round(float(np.clip(inv_bg, 0, 2)), 6),
        "fg_frac_base": round(float(m0.mean()), 4),
        "fg_frac_name": round(float(m1.mean()), 4),
    }


def _hue_hist(rgb: np.ndarray, bins: int = 36) -> tuple[np.ndarray, np.ndarray]:
    h, s, v = rgb_to_hsv(rgb)
    # weight by saturation * value so gray doesn't dominate
    w = (s * v).ravel()
    hv = (h.ravel() * bins).astype(np.int32) % bins
    hist = np.bincount(hv, weights=w, minlength=bins).astype(np.float64)
    if hist.sum() > 0:
        hist /= hist.sum()
    centers = (np.arange(bins) + 0.5) / bins
    return centers, hist


def hue_emd(a: np.ndarray, b: np.ndarray) -> float:
    """1D Wasserstein on sat-weighted hue histograms (circular via 2-period min)."""
    c, ha = _hue_hist(a)
    _, hb = _hue_hist(b)
    # linear EMD on [0,1]
    d0 = wasserstein_distance(c, c, ha, hb)
    # shift one histogram by +0.5 modulo for circular approx, take min of a few shifts
    best = d0
    for shift in (0.25, 0.5, 0.75):
        c2 = (c + shift) % 1.0
        order = np.argsort(c2)
        d = wasserstein_distance(c, c2[order], ha, hb[order])
        best = min(best, d)
    return float(best)


def _palette(rgb: np.ndarray, k: int = 5) -> np.ndarray:
    q = (np.clip(rgb * 255, 0, 255).astype(np.int32) // 51) * 51
    flat = q.reshape(-1, 3)
    # count unique
    uniq, counts = np.unique(flat, axis=0, return_counts=True)
    order = np.argsort(-counts)[:k]
    return uniq[order].astype(np.float64)


def palette_distance(a: np.ndarray, b: np.ndarray) -> float:
    pa = _palette(a)
    pb = _palette(b)
    # pad to equal length
    n = max(len(pa), len(pb))
    if len(pa) < n:
        pa = np.vstack([pa, np.repeat(pa[:1], n - len(pa), axis=0)])
    if len(pb) < n:
        pb = np.vstack([pb, np.repeat(pb[:1], n - len(pb), axis=0)])
    cost = np.linalg.norm(pa[:, None, :] - pb[None, :, :], axis=2)
    r, c = linear_sum_assignment(cost)
    return float(cost[r, c].mean() / (255.0 * np.sqrt(3.0)))


def color_distance_metrics(baseline: np.ndarray, image: np.ndarray) -> dict[str, float]:
    return {
        "hue_emd": round(hue_emd(baseline, image), 6),
        "palette_dist": round(palette_distance(baseline, image), 6),
    }


def edge_map(rgb: np.ndarray) -> np.ndarray:
    gray = luminance(rgb).astype(np.float32)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    return np.sqrt(gx * gx + gy * gy)


def edge_metrics(baseline: np.ndarray, image: np.ndarray) -> dict[str, float]:
    ea = edge_map(baseline)
    eb = edge_map(image)
    thr = float(np.quantile(np.concatenate([ea.ravel(), eb.ravel()]), 0.75))
    dens_a = float((ea > thr).mean())
    dens_b = float((eb > thr).mean())
    return {
        "edge_density_base": round(dens_a, 6),
        "edge_density_name": round(dens_b, 6),
        "edge_density_delta": round(dens_b - dens_a, 6),
        "edge_energy_delta": round(float(eb.mean() - ea.mean()), 6),
        "edge_map_mad": round(float(np.mean(np.abs(ea - eb))), 6),
    }


def _mass_stats(mask: np.ndarray) -> tuple[float, float, float]:
    h, w = mask.shape
    if mask.sum() < 16:
        return 0.5, 0.5, float(mask.mean())
    ys, xs = np.where(mask)
    return float(xs.mean() / w), float(ys.mean() / h), float(mask.mean())


def composition_metrics(baseline: np.ndarray, image: np.ndarray) -> dict[str, float]:
    m0 = foreground_mask(baseline)
    m1 = foreground_mask(image)
    x0, y0, a0 = _mass_stats(m0)
    x1, y1, a1 = _mass_stats(m1)
    shift = float(np.hypot(x1 - x0, y1 - y0))
    # bbox scale from mask extents
    def bbox_scale(m: np.ndarray) -> float:
        if m.sum() < 16:
            return 0.0
        ys, xs = np.where(m)
        return float(((xs.max() - xs.min()) / m.shape[1]) * ((ys.max() - ys.min()) / m.shape[0]))

    s0, s1 = bbox_scale(m0), bbox_scale(m1)
    return {
        "centroid_shift": round(shift, 6),
        "fg_area_delta": round(a1 - a0, 6),
        "bbox_scale_base": round(s0, 6),
        "bbox_scale_name": round(s1, 6),
        "bbox_scale_delta": round(s1 - s0, 6),
    }


@dataclass
class TorchMetricModels:
    device: torch.device
    clip_model: Any
    clip_processor: Any
    lpips_fn: Any
    _text_cache: dict
    _image_cache: dict

    @classmethod
    def load(cls) -> "TorchMetricModels":
        from transformers import CLIPModel, CLIPProcessor
        import lpips

        device = _device()
        print(f"Loading CLIP + LPIPS on {device}…", flush=True)
        clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
        clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
        clip_model = clip_model.to(device).eval()
        lpips_fn = lpips.LPIPS(net="alex").to(device).eval()
        return cls(
            device=device,
            clip_model=clip_model,
            clip_processor=clip_processor,
            lpips_fn=lpips_fn,
            _text_cache={},
            _image_cache={},
        )

    def _pil(self, rgb: np.ndarray) -> Image.Image:
        arr = np.clip(rgb * 255, 0, 255).astype(np.uint8)
        return Image.fromarray(arr)

    @torch.inference_mode()
    def image_embed(self, rgb: np.ndarray, key: str | None = None) -> torch.Tensor:
        if key and key in self._image_cache:
            return self._image_cache[key]
        inputs = self.clip_processor(images=self._pil(rgb), return_tensors="pt")
        pixel_values = inputs["pixel_values"].to(self.device)
        # Some transformers builds return vision pooling output from
        # get_image_features; project explicitly for a stable 512-d embed.
        raw = self.clip_model.get_image_features(pixel_values=pixel_values)
        if torch.is_tensor(raw):
            feat = raw
        else:
            # Newer transformers may return a pooling object; prefer an
            # already-projected 512-d vector when present.
            pooled = raw.pooler_output
            if pooled.shape[-1] == self.clip_model.visual_projection.out_features:
                feat = pooled
            else:
                feat = self.clip_model.visual_projection(pooled)
        feat = feat / feat.norm(dim=-1, keepdim=True)
        if key:
            self._image_cache[key] = feat
        return feat

    @torch.inference_mode()
    def text_embed(self, text: str) -> torch.Tensor:
        if text in self._text_cache:
            return self._text_cache[text]
        inputs = self.clip_processor(
            text=[text], return_tensors="pt", padding=True, truncation=True
        )
        input_ids = inputs["input_ids"].to(self.device)
        kwargs = {"input_ids": input_ids}
        if "attention_mask" in inputs:
            kwargs["attention_mask"] = inputs["attention_mask"].to(self.device)
        raw = self.clip_model.get_text_features(**kwargs)
        if torch.is_tensor(raw):
            feat = raw
        else:
            pooled = raw.pooler_output
            if pooled.shape[-1] == self.clip_model.text_projection.out_features:
                feat = pooled
            else:
                feat = self.clip_model.text_projection(pooled)
        feat = feat / feat.norm(dim=-1, keepdim=True)
        self._text_cache[text] = feat
        return feat

    @torch.inference_mode()
    def clip_pair_metrics(
        self,
        baseline: np.ndarray,
        image: np.ndarray,
        artist: str,
        *,
        base_key: str | None = None,
        image_key: str | None = None,
    ) -> dict[str, float]:
        eb = self.image_embed(baseline, base_key)
        ei = self.image_embed(image, image_key)
        cos_img = float((eb * ei).sum().clamp(-1, 1).item())
        clip_dist = 1.0 - cos_img
        # artist pull: does name-on move closer to the artist text concept?
        ta = self.text_embed(artist)
        sim_base = float((eb * ta).sum().clamp(-1, 1).item())
        sim_name = float((ei * ta).sum().clamp(-1, 1).item())
        # also "painting by {artist}" which often aligns better with CLIP
        ta2 = self.text_embed(f"painting by {artist}")
        sim_base2 = float((eb * ta2).sum().clamp(-1, 1).item())
        sim_name2 = float((ei * ta2).sum().clamp(-1, 1).item())
        return {
            "clip_dist": round(clip_dist, 6),
            "clip_cos": round(cos_img, 6),
            "clip_artist_sim_base": round(sim_base2, 6),
            "clip_artist_sim_name": round(sim_name2, 6),
            "clip_artist_pull": round(sim_name2 - sim_base2, 6),
            "clip_artist_pull_rawname": round(sim_name - sim_base, 6),
        }

    @torch.inference_mode()
    def lpips_distance(self, baseline: np.ndarray, image: np.ndarray) -> float:
        def to_t(rgb: np.ndarray) -> torch.Tensor:
            # LPIPS expects [-1,1] NCHW
            t = torch.from_numpy(rgb).permute(2, 0, 1).float()
            t = t * 2.0 - 1.0
            return t.unsqueeze(0).to(self.device)

        # downsample for speed / memory
        a = cv2.resize(baseline, (256, 144), interpolation=cv2.INTER_AREA)
        b = cv2.resize(image, (256, 144), interpolation=cv2.INTER_AREA)
        d = self.lpips_fn(to_t(a), to_t(b))
        return float(d.item())


def score_extended(
    baseline: np.ndarray,
    image: np.ndarray,
    artist: str,
    models: TorchMetricModels | None,
    *,
    base_key: str | None = None,
    image_key: str | None = None,
) -> dict[str, float]:
    out: dict[str, float] = {}
    out.update(region_metrics(baseline, image))
    out.update(color_distance_metrics(baseline, image))
    out.update(edge_metrics(baseline, image))
    out.update(composition_metrics(baseline, image))
    if models is not None:
        out.update(
            models.clip_pair_metrics(
                baseline, image, artist, base_key=base_key, image_key=image_key
            )
        )
        out["lpips"] = round(models.lpips_distance(baseline, image), 6)
    return out
