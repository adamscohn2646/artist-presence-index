"""Extended Artist Presence metrics: CLIP, LPIPS, region, hue, edge, composition."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import cv2
import numpy as np
import torch
from PIL import Image
from scipy.optimize import linear_sum_assignment

_PALETTE_LEVELS = np.arange(6, dtype=np.float64) * 51.0
_PALETTE_GRID = np.stack(
    np.meshgrid(_PALETTE_LEVELS, _PALETTE_LEVELS, _PALETTE_LEVELS, indexing="ij"),
    axis=-1,
).reshape(216, 3)


def _device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")


def luminance(rgb: np.ndarray) -> np.ndarray:
    return (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]).astype(
        np.float32, copy=False
    )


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


def edge_map(rgb: np.ndarray, gray: np.ndarray | None = None) -> np.ndarray:
    if gray is None:
        gray = luminance(rgb)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    return np.sqrt(gx * gx + gy * gy)


def foreground_mask(
    rgb: np.ndarray,
    *,
    gray: np.ndarray | None = None,
    edges: np.ndarray | None = None,
) -> np.ndarray:
    """Center-weighted chroma + edge saliency; top ~45% as figure."""
    h, w = rgb.shape[:2]
    if edges is None:
        edges = edge_map(rgb, gray=gray)
    chroma = rgb.max(axis=2) - rgb.min(axis=2)
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt(((yy - h / 2) / (h / 2)) ** 2 + ((xx - w / 2) / (w / 2)) ** 2)
    center = np.clip(1.0 - dist, 0.0, 1.0)
    score = 0.40 * _norm01(chroma) + 0.35 * _norm01(edges) + 0.25 * center
    score = cv2.GaussianBlur(score.astype(np.float32), (0, 0), 3)
    thr = float(np.quantile(score, 0.55))
    mask = score >= thr
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    mask_u8 = mask.astype(np.uint8) * 255
    mask_u8 = cv2.morphologyEx(mask_u8, cv2.MORPH_CLOSE, k)
    mask_u8 = cv2.morphologyEx(mask_u8, cv2.MORPH_OPEN, k)
    return mask_u8 > 0


def _hue_hist(rgb: np.ndarray, bins: int = 36) -> np.ndarray:
    h, s, v = rgb_to_hsv(rgb)
    w = (s * v).ravel()
    hv = (h.ravel() * bins).astype(np.int32) % bins
    hist = np.bincount(hv, weights=w, minlength=bins).astype(np.float64)
    total = hist.sum()
    if total > 0:
        hist /= total
    return hist


def hue_emd_from_hists(ha: np.ndarray, hb: np.ndarray) -> float:
    """Exact circular 1D Earth Mover's Distance on uniform [0, 1) hue bins."""
    if ha.sum() <= 0 or hb.sum() <= 0:
        return 0.0
    diff_cdf = np.cumsum(ha - hb)
    return float(np.mean(np.abs(diff_cdf - np.median(diff_cdf))))


def hue_emd(a: np.ndarray, b: np.ndarray) -> float:
    """Exact circular 1D Wasserstein-1 on saturation*value-weighted hue histograms."""
    return hue_emd_from_hists(_hue_hist(a), _hue_hist(b))


def _palette(rgb: np.ndarray, k: int = 5) -> np.ndarray:
    """Top-k quantized RGB palette colors via O(N) 216-bin histogram."""
    q = np.clip((rgb * 255.0).astype(np.int32) // 51, 0, 5)
    bins = q[:, :, 0] * 36 + q[:, :, 1] * 6 + q[:, :, 2]
    counts = np.bincount(bins.ravel(), minlength=216)
    nz = np.flatnonzero(counts)
    if len(nz) == 0:
        return np.zeros((1, 3), dtype=np.float64)
    order = nz[np.argsort(-counts[nz], kind="stable")[:k]]
    return _PALETTE_GRID[order]


def palette_distance_from_palettes(pa: np.ndarray, pb: np.ndarray) -> float:
    n = max(len(pa), len(pb))
    if len(pa) < n:
        pa = np.vstack([pa, np.repeat(pa[:1], n - len(pa), axis=0)])
    if len(pb) < n:
        pb = np.vstack([pb, np.repeat(pb[:1], n - len(pb), axis=0)])
    cost = np.linalg.norm(pa[:, None, :] - pb[None, :, :], axis=2)
    r, c = linear_sum_assignment(cost)
    return float(cost[r, c].mean() / (255.0 * np.sqrt(3.0)))


def palette_distance(a: np.ndarray, b: np.ndarray) -> float:
    return palette_distance_from_palettes(_palette(a), _palette(b))


def _mass_stats(mask: np.ndarray) -> tuple[float, float, float, float]:
    h, w = mask.shape
    if mask.sum() < 16:
        return 0.5, 0.5, float(mask.mean()), 0.0
    ys, xs = np.where(mask)
    bbox = float(((xs.max() - xs.min()) / w) * ((ys.max() - ys.min()) / h))
    return float(xs.mean() / w), float(ys.mean() / h), float(mask.mean()), bbox


@dataclass
class ImageFeatures:
    """Cached per-image classical features so baselines/artists are analyzed once."""

    gray: np.ndarray
    edges: np.ndarray
    mask: np.ndarray
    hue_hist: np.ndarray
    palette: np.ndarray
    cx: float
    cy: float
    fg_area: float
    bbox_scale: float

    @classmethod
    def compute(cls, rgb: np.ndarray) -> "ImageFeatures":
        gray = luminance(rgb)
        edges = edge_map(rgb, gray=gray)
        mask = foreground_mask(rgb, gray=gray, edges=edges)
        cx, cy, fg_area, bbox = _mass_stats(mask)
        return cls(
            gray=gray,
            edges=edges,
            mask=mask,
            hue_hist=_hue_hist(rgb),
            palette=_palette(rgb),
            cx=cx,
            cy=cy,
            fg_area=fg_area,
            bbox_scale=bbox,
        )


def masked_mad(a: np.ndarray, b: np.ndarray, mask: np.ndarray) -> float:
    if mask.sum() < 64:
        return float(np.mean(np.abs(a - b)))
    return float(np.mean(np.abs(a[mask] - b[mask])))


def masked_ssim_gray(la: np.ndarray, lb: np.ndarray, mask: np.ndarray) -> float:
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


def masked_ssim(a: np.ndarray, b: np.ndarray, mask: np.ndarray) -> float:
    return masked_ssim_gray(luminance(a), luminance(b), mask)


def region_metrics(
    baseline: np.ndarray,
    image: np.ndarray,
    *,
    feat_base: ImageFeatures | None = None,
    feat_img: ImageFeatures | None = None,
) -> dict[str, float]:
    m0 = feat_base.mask if feat_base is not None else foreground_mask(baseline)
    m1 = feat_img.mask if feat_img is not None else foreground_mask(image)
    la = feat_base.gray if feat_base is not None else luminance(baseline)
    lb = feat_img.gray if feat_img is not None else luminance(image)
    fg = m0 | m1
    bg = ~fg
    mad_fg = masked_mad(baseline, image, fg)
    mad_bg = masked_mad(baseline, image, bg)
    inv_fg = 1.0 - masked_ssim_gray(la, lb, fg)
    inv_bg = 1.0 - masked_ssim_gray(la, lb, bg)
    return {
        "mad_fg": round(mad_fg, 6),
        "mad_bg": round(mad_bg, 6),
        "mad_fg_bg_ratio": round(mad_fg / max(mad_bg, 1e-6), 4),
        "inv_ssim_fg": round(float(np.clip(inv_fg, 0, 2)), 6),
        "inv_ssim_bg": round(float(np.clip(inv_bg, 0, 2)), 6),
        "fg_frac_base": round(float(m0.mean()), 4),
        "fg_frac_name": round(float(m1.mean()), 4),
    }


def color_distance_metrics(
    baseline: np.ndarray,
    image: np.ndarray,
    *,
    feat_base: ImageFeatures | None = None,
    feat_img: ImageFeatures | None = None,
) -> dict[str, float]:
    ha = feat_base.hue_hist if feat_base is not None else _hue_hist(baseline)
    hb = feat_img.hue_hist if feat_img is not None else _hue_hist(image)
    pa = feat_base.palette if feat_base is not None else _palette(baseline)
    pb = feat_img.palette if feat_img is not None else _palette(image)
    return {
        "hue_emd": round(hue_emd_from_hists(ha, hb), 6),
        "palette_dist": round(palette_distance_from_palettes(pa, pb), 6),
    }


def edge_metrics(
    baseline: np.ndarray,
    image: np.ndarray,
    *,
    feat_base: ImageFeatures | None = None,
    feat_img: ImageFeatures | None = None,
) -> dict[str, float]:
    ea = feat_base.edges if feat_base is not None else edge_map(baseline)
    eb = feat_img.edges if feat_img is not None else edge_map(image)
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


def composition_metrics(
    baseline: np.ndarray,
    image: np.ndarray,
    *,
    feat_base: ImageFeatures | None = None,
    feat_img: ImageFeatures | None = None,
) -> dict[str, float]:
    if feat_base is not None:
        x0, y0, a0, s0 = feat_base.cx, feat_base.cy, feat_base.fg_area, feat_base.bbox_scale
    else:
        x0, y0, a0, s0 = _mass_stats(foreground_mask(baseline))
    if feat_img is not None:
        x1, y1, a1, s1 = feat_img.cx, feat_img.cy, feat_img.fg_area, feat_img.bbox_scale
    else:
        x1, y1, a1, s1 = _mass_stats(foreground_mask(image))
    shift = float(np.hypot(x1 - x0, y1 - y0))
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
    _text_cache: dict[str, torch.Tensor] = field(default_factory=dict)
    _image_cache: dict[str, torch.Tensor] = field(default_factory=dict)
    _lpips_cache: dict[str, torch.Tensor] = field(default_factory=dict)

    @classmethod
    def load(cls) -> "TorchMetricModels":
        # Deferred optional heavy ML imports so --no-torch runs do not require them.
        from transformers import CLIPModel, CLIPProcessor
        import lpips

        device = _device()
        print(f"Loading CLIP + LPIPS on {device}…", flush=True)
        model_id = "openai/clip-vit-base-patch32"
        try:
            clip_model = CLIPModel.from_pretrained(model_id, local_files_only=True)
            clip_processor = CLIPProcessor.from_pretrained(model_id, local_files_only=True)
        except OSError:
            clip_model = CLIPModel.from_pretrained(model_id)
            clip_processor = CLIPProcessor.from_pretrained(model_id)
        clip_model = clip_model.to(device).eval()
        lpips_fn = lpips.LPIPS(net="alex").to(device).eval()
        return cls(
            device=device,
            clip_model=clip_model,
            clip_processor=clip_processor,
            lpips_fn=lpips_fn,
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
        raw = self.clip_model.get_image_features(pixel_values=pixel_values)
        if torch.is_tensor(raw):
            feat = raw
        else:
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
        ta = self.text_embed(artist)
        sim_base = float((eb * ta).sum().clamp(-1, 1).item())
        sim_name = float((ei * ta).sum().clamp(-1, 1).item())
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

    def lpips_tensor(self, rgb: np.ndarray, key: str | None = None) -> torch.Tensor:
        """Prepare & cache a single 256×144 [-1, 1] CHW tensor on device."""
        if key and key in self._lpips_cache:
            return self._lpips_cache[key]
        if rgb.shape[0] != 144 or rgb.shape[1] != 256:
            small = cv2.resize(rgb, (256, 144), interpolation=cv2.INTER_AREA)
        else:
            small = rgb
        t = torch.from_numpy(small).permute(2, 0, 1).float() * 2.0 - 1.0
        t = t.to(self.device)
        if key:
            self._lpips_cache[key] = t
        return t

    @torch.inference_mode()
    def lpips_distance(
        self,
        baseline: np.ndarray,
        image: np.ndarray,
        *,
        base_key: str | None = None,
        image_key: str | None = None,
    ) -> float:
        ta = self.lpips_tensor(baseline, base_key).unsqueeze(0)
        tb = self.lpips_tensor(image, image_key).unsqueeze(0)
        return float(self.lpips_fn(ta, tb).item())

    @torch.inference_mode()
    def lpips_batch(
        self,
        tensors_a: list[torch.Tensor],
        tensors_b: list[torch.Tensor],
        *,
        batch_size: int = 32,
    ) -> list[float]:
        """Compute LPIPS over a list of (CHW, CHW) tensor pairs in GPU batches."""
        out: list[float] = []
        n = len(tensors_a)
        for start in range(0, n, batch_size):
            ba = torch.stack(tensors_a[start : start + batch_size], dim=0)
            bb = torch.stack(tensors_b[start : start + batch_size], dim=0)
            vals = self.lpips_fn(ba, bb).reshape(-1).detach().cpu().tolist()
            out.extend(float(v) for v in vals)
        return out


def score_extended(
    baseline: np.ndarray,
    image: np.ndarray,
    artist: str,
    models: TorchMetricModels | None,
    *,
    base_key: str | None = None,
    image_key: str | None = None,
    feat_base: ImageFeatures | None = None,
    feat_img: ImageFeatures | None = None,
) -> dict[str, float]:
    if feat_base is None:
        feat_base = ImageFeatures.compute(baseline)
    if feat_img is None:
        feat_img = ImageFeatures.compute(image)
    out: dict[str, float] = {}
    out.update(region_metrics(baseline, image, feat_base=feat_base, feat_img=feat_img))
    out.update(color_distance_metrics(baseline, image, feat_base=feat_base, feat_img=feat_img))
    out.update(edge_metrics(baseline, image, feat_base=feat_base, feat_img=feat_img))
    out.update(composition_metrics(baseline, image, feat_base=feat_base, feat_img=feat_img))
    if models is not None:
        out.update(
            models.clip_pair_metrics(
                baseline, image, artist, base_key=base_key, image_key=image_key
            )
        )
        out["lpips"] = round(
            models.lpips_distance(baseline, image, base_key=base_key, image_key=image_key),
            6,
        )
    return out
