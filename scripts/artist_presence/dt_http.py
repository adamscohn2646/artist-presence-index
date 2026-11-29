"""Draw Things in-app HTTP API client (mirrors GUI generate path)."""

from __future__ import annotations

import base64
import json
import urllib.error
import urllib.request
from typing import Any


class DrawThingsAPIError(RuntimeError):
    pass


# Keys safe to copy from /options into /txt2img. Blind-copying all options
# fails with 422 (e.g. original_width=0, tea_cache_end=-1).
_TXT2IMG_MIRROR_KEYS: tuple[str, ...] = (
    "batch_count",
    "batch_size",
    "guidance_scale",
    "height",
    "hires_fix",
    "loras",
    "model",
    "negative_prompt",
    "prompt",
    "resolution_dependent_shift",
    "sampler",
    "seed",
    "seed_mode",
    "sharpness",
    "shift",
    "steps",
    "tiled_decoding",
    "tiled_diffusion",
    "width",
)


class DrawThingsHTTP:
    """Talk to the Draw Things app API Server (HTTP), not draw-things-cli."""

    def __init__(self, base_url: str = "http://127.0.0.1:7860", timeout_sec: float = 600.0):
        self.base_url = base_url.rstrip("/")
        self.timeout_sec = timeout_sec
        self._options: dict[str, Any] | None = None

    def _request(self, method: str, path: str, body: dict | None = None) -> Any:
        url = f"{self.base_url}{path}"
        data = None
        headers = {"Accept": "application/json"}
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
                raw = resp.read()
                if not raw:
                    return None
                return json.loads(raw.decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")
            raise DrawThingsAPIError(f"HTTP {e.code} {path}: {detail}") from e
        except urllib.error.URLError as e:
            raise DrawThingsAPIError(
                f"Cannot reach Draw Things API at {url} ({e.reason}). "
                "Enable API Server in Draw Things: Advanced → API Server → On, "
                "Protocol HTTP, Port 7860, localhost."
            ) from e

    def ping(self) -> dict[str, Any]:
        options = self.options(refresh=True)
        return options

    def options(self, *, refresh: bool = False) -> dict[str, Any]:
        if self._options is None or refresh:
            payload = self._request("GET", "/sdapi/v1/options")
            if not isinstance(payload, dict):
                # Some builds return the same payload from /
                payload = self._request("GET", "/")
            if not isinstance(payload, dict):
                raise DrawThingsAPIError("options response was not a JSON object")
            self._options = payload
        return self._options

    def allowed_keys(self) -> set[str]:
        return set(self.options().keys())

    def build_txt2img_body(
        self,
        *,
        prompt: str,
        seed: int,
        overrides: dict[str, Any] | None = None,
        mirror_options: bool = True,
    ) -> dict[str, Any]:
        """
        Build a request that mirrors the app.

        Default: copy a curated subset of live /options (model, LoRA, sampler,
        CFG, shift, seed mode, etc.), then override prompt + seed (+ any
        explicit overrides that exist as option keys).
        """
        options = self.options(refresh=True)
        allowed = set(options.keys())
        body: dict[str, Any] = {}

        if mirror_options:
            for key in _TXT2IMG_MIRROR_KEYS:
                if key in options:
                    body[key] = options[key]

        body["prompt"] = prompt
        body["seed"] = int(seed)
        if "negative_prompt" in allowed and "negative_prompt" not in body:
            body["negative_prompt"] = ""

        if overrides:
            for key, value in overrides.items():
                if allowed and key not in allowed:
                    continue
                body[key] = value

        # Keep only keys the live options schema knows about
        if allowed:
            body = {k: v for k, v in body.items() if k in allowed}
            body["prompt"] = prompt
            body["seed"] = int(seed)

        return body

    def txt2img(self, body: dict[str, Any]) -> bytes:
        resp = self._request("POST", "/sdapi/v1/txt2img", body)
        if not isinstance(resp, dict) or "images" not in resp or not resp["images"]:
            raise DrawThingsAPIError(f"unexpected txt2img response: {str(resp)[:400]}")
        image0 = resp["images"][0]
        if isinstance(image0, str):
            # May be raw base64 or data-URL
            if "," in image0[:64] and image0.startswith("data:"):
                image0 = image0.split(",", 1)[1]
            return base64.b64decode(image0)
        if isinstance(image0, (bytes, bytearray)):
            return bytes(image0)
        raise DrawThingsAPIError("images[0] was not base64 string")
