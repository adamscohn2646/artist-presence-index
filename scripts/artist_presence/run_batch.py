#!/usr/bin/env python3
"""Generate Artist Presence Index batches.

Default backend: Draw Things in-app HTTP API (mirrors the GUI generate path).
Legacy: --backend cli uses draw-things-cli (NOT app-parity; do not use for index).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    artist_filename,
    baseline_filename,
    config_json,
    load_settings,
    project_path,
    prompt_for,
    style_dir,
    write_json,
)
from dt_http import DrawThingsAPIError, DrawThingsHTTP


def find_cli(settings: dict) -> str:
    configured = settings.get("cli", "draw-things-cli")
    path = shutil.which(configured)
    if path:
        return path
    home = Path.home() / ".local/bin/draw-things-cli"
    if home.exists():
        return str(home)
    raise SystemExit(f"draw-things-cli not found ({configured})")


def build_cli_cmd(
    cli: str,
    settings: dict,
    prompt: str,
    output: Path,
) -> list[str]:
    return [
        cli,
        "generate",
        "--local",
        "--model",
        settings["model"],
        "--prompt",
        prompt,
        "--seed",
        str(settings["seed_u32"]),
        "--cfg",
        str(settings["cfg"]),
        "--steps",
        str(settings["steps"]),
        "--width",
        str(settings["width"]),
        "--height",
        str(settings["height"]),
        "--config-json",
        config_json(settings),
        "--output",
        str(output),
    ]


def generate_one_cli(
    cli: str,
    settings: dict,
    prompt: str,
    output: Path,
    *,
    skip_existing: bool,
) -> dict:
    output.parent.mkdir(parents=True, exist_ok=True)
    if skip_existing and output.exists() and output.stat().st_size > 1000:
        return {
            "prompt": prompt,
            "output": str(output.relative_to(project_path())),
            "status": "skipped",
            "elapsed_sec": 0.0,
            "backend": "cli",
        }

    cmd = build_cli_cmd(cli, settings, prompt, output)
    print(">", " ".join(cmd), flush=True)
    t0 = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = time.time() - t0
    if proc.returncode != 0:
        print(proc.stdout, file=sys.stderr)
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(f"generate failed ({proc.returncode}) for: {prompt}")

    if not output.exists() or output.stat().st_size < 1000:
        candidates = list(output.parent.glob(output.stem + ".*"))
        if not candidates:
            raise SystemExit(f"no output written for: {prompt}")
        src = max(candidates, key=lambda p: p.stat().st_mtime)
        if src != output:
            src.rename(output)

    return {
        "prompt": prompt,
        "output": str(output.relative_to(project_path())),
        "status": "generated",
        "elapsed_sec": round(elapsed, 3),
        "backend": "cli",
        "stdout_tail": (proc.stdout or "")[-500:],
    }


def generate_one_http(
    api: DrawThingsHTTP,
    settings: dict,
    prompt: str,
    output: Path,
    *,
    skip_existing: bool,
    mirrored_options_snapshot: dict | None,
) -> dict:
    output.parent.mkdir(parents=True, exist_ok=True)
    if skip_existing and output.exists() and output.stat().st_size > 1000:
        return {
            "prompt": prompt,
            "output": str(output.relative_to(project_path())),
            "status": "skipped",
            "elapsed_sec": 0.0,
            "backend": "http",
        }

    # Optional explicit overrides only if those keys exist in live options
    overrides = {
        "width": settings["width"],
        "height": settings["height"],
        "steps": settings["steps"],
        "cfg_scale": settings["cfg"],
        "guidance_scale": settings["cfg"],
        "shift": settings["shift"],
        "batch_count": 1,
        "batch_size": 1,
        "batchCount": 1,
        "batchSize": 1,
    }
    body = api.build_txt2img_body(
        prompt=prompt,
        seed=int(settings["seed_u32"]),
        overrides=overrides,
        mirror_options=True,
    )
    print(f"> HTTP txt2img prompt={prompt!r} seed={settings['seed_u32']}", flush=True)
    print(f"  request_keys={sorted(body.keys())}", flush=True)
    t0 = time.time()
    png = api.txt2img(body)
    elapsed = time.time() - t0
    output.write_bytes(png)
    return {
        "prompt": prompt,
        "output": str(output.relative_to(project_path())),
        "status": "generated",
        "elapsed_sec": round(elapsed, 3),
        "backend": "http",
        "request_keys": sorted(body.keys()),
        "mirrored_from_options": True,
        "options_model": (mirrored_options_snapshot or {}).get("model")
        or (mirrored_options_snapshot or {}).get("sd_model_checkpoint"),
    }


def jobs_for_style(settings: dict, style: dict) -> list[tuple[str, Path]]:
    out_dir = style_dir(settings, style["slug"])
    jobs: list[tuple[str, Path]] = []
    jobs.append(
        (
            prompt_for(None, style["name"]),
            out_dir / baseline_filename(style["name"]),
        )
    )
    for i, artist in enumerate(settings["artists"], start=1):
        jobs.append(
            (
                prompt_for(artist, style["name"]),
                out_dir / artist_filename(i, artist),
            )
        )
    return jobs


def run_styles(
    style_slugs: list[str] | None,
    *,
    smoke: bool,
    skip_existing: bool,
    backend: str,
) -> None:
    settings = load_settings()
    styles = settings["styles"]
    if style_slugs:
        wanted = set(style_slugs)
        styles = [s for s in styles if s["slug"] in wanted]
    styles = [s for s in styles if s.get("generate", True)]
    if not styles:
        raise SystemExit("no generateable styles selected")

    api: DrawThingsHTTP | None = None
    cli: str | None = None
    options_snapshot: dict = {}

    if backend == "http":
        api = DrawThingsHTTP(settings.get("api_base_url", "http://127.0.0.1:7860"))
        try:
            options_snapshot = api.ping()
        except DrawThingsAPIError as e:
            raise SystemExit(str(e)) from e
        print("API_OK keys=", sorted(options_snapshot.keys())[:40], flush=True)
        # Save a snapshot so we know what the app had locked
        snap_path = project_path(settings["exports_root"], "_app_options_snapshot.json")
        write_json(snap_path, options_snapshot)
        print("Wrote", snap_path, flush=True)
    elif backend == "cli":
        print(
            "WARNING: --backend cli does NOT match Draw Things app output. "
            "Use only for experiments.",
            file=sys.stderr,
        )
        cli = find_cli(settings)
    else:
        raise SystemExit(f"unknown backend: {backend}")

    def gen(prompt: str, path: Path) -> dict:
        if backend == "http":
            assert api is not None
            return generate_one_http(
                api,
                settings,
                prompt,
                path,
                skip_existing=skip_existing,
                mirrored_options_snapshot=options_snapshot,
            )
        assert cli is not None
        return generate_one_cli(
            cli, settings, prompt, path, skip_existing=skip_existing
        )

    if smoke:
        style = styles[0]
        out = style_dir(settings, style["slug"]) / "_smoke_http.png"
        result = gen(prompt_for(None, style["name"]), out)
        write_json(out.with_suffix(".json"), result)
        print("SMOKE_OK", result)
        return

    for style in styles:
        out_dir = style_dir(settings, style["slug"])
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest = {
            "style": style["name"],
            "slug": style["slug"],
            "backend": backend,
            "settings": {
                "seed_u32": settings["seed_u32"],
                "api_base_url": settings.get("api_base_url"),
                "mirrored_app_options": backend == "http",
                "intended_cfg": settings["cfg"],
                "intended_shift": settings["shift"],
                "intended_steps": settings["steps"],
                "intended_width": settings["width"],
                "intended_height": settings["height"],
            },
            "app_options_subset": {
                k: options_snapshot.get(k)
                for k in (
                    "model",
                    "sd_model_checkpoint",
                    "sampler",
                    "sampler_name",
                    "seed_mode",
                    "seedMode",
                    "steps",
                    "cfg_scale",
                    "guidance_scale",
                    "guidanceScale",
                    "shift",
                    "loras",
                    "width",
                    "height",
                )
                if k in options_snapshot
            },
            "items": [],
        }
        for prompt, path in jobs_for_style(settings, style):
            item = gen(prompt, path)
            manifest["items"].append(item)
            write_json(out_dir / "manifest.json", manifest)
            print(item["status"], item["output"], f'{item["elapsed_sec"]}s')
        print(f"DONE style={style['slug']} n={len(manifest['items'])}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--backend",
        choices=("http", "cli"),
        default="http",
        help="http = Draw Things app API (default). cli = legacy standalone (not app-parity).",
    )
    parser.add_argument(
        "--style",
        action="append",
        dest="styles",
        help="Style slug to run (repeatable). Default: all generateable.",
    )
    parser.add_argument(
        "--smoke",
        action="store_true",
        help="Generate one baseline image only for the first selected style.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Regenerate even if output files already exist.",
    )
    args = parser.parse_args()
    run_styles(
        args.styles,
        smoke=args.smoke,
        skip_existing=not args.force,
        backend=args.backend,
    )


if __name__ == "__main__":
    main()
