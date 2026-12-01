# Artist Presence Index — locked methodology

**Checkpoint date:** 2026-11-29  
**Protocol version:** `2.0.0`

This document freezes the measurement stack used for the checked-in image set and HTML explorers. Changing any locked control creates a **new** protocol version.

**v1.0.0** (git tag `v1.0.0`, archive `exports/ArtistPresenceIndex/_archive_v1_name_first/`) used name-first prompts `{Artist} {Style}`. Protocol **2.0.0** switches name-on to `{Style} by {Artist}` to reduce name-as-subject / portrait collapse; Style-only baselines are unchanged.

## Question

Under a fixed diffusion stack and **one shared seed**, how much does attributing a Style render to an artist change the image?

- **Baseline prompt:** `{Style}`
- **Name-on prompt:** `{Style} by {Artist}`
- Exact strings. Title Case. No trailing period.

## Locked generation stack

| Control | Locked value |
|---|---|
| App | [Draw Things](https://drawthings.ai/) (macOS) |
| API | App **HTTP** server `http://127.0.0.1:7860` (not gRPC, not CLI) |
| Model file | `krea_2_turbo_i8x.ckpt` (Krea 2 Turbo) |
| LoRA file | `krea2_textfusion_refusal_reduction_lora_f16.ckpt` |
| LoRA weight | `1.56` (156% in UI) |
| CFG | `1.0` |
| Shift | `3.0` |
| Steps | `8` |
| Sampler | Euler A Trailing (set in UI; mirrored via `/options`) |
| Seed mode | Scale Alike |
| Seed (UInt32) | `3007895901` |
| Size | `1024 × 576` |
| Batch | `1` per request |

Authoritative machine-readable copy: `scripts/artist_presence/settings.json`.

Generation script: `scripts/artist_presence/run_batch.py` — reads live `GET /sdapi/v1/options`, keeps curated keys, overrides **prompt** + **seed**, `POST /sdapi/v1/txt2img`.

## Roster (v2.0.0)

**Artists (20):** Larry Elmore, Keith Parkinson, Jeff Easley, Clyde Caldwell, David Deitrick, Chris Foss, David Trampier, Frank Frazetta, Richard Powers, Paul Lehr, Frank Kelly Freas, Ed Emshwiller, John Schoenherr, Barbara Remington, Jack Gaughan, Greg Hildebrandt, Rick Guidice, Don Davis, Gino D'Achille, John Berkeley.

**Styles:** see `settings.json` (illustration cuts plus studio probes: Abstract Painting, Figure Drawing, Still Life, Color Study, Technical Drawing, Squash and Stretch Animation, Character Study, Pastoral Scene). All Style batches live under `exports/ArtistPresenceIndex/{slug}/`.

## Scoring (vs Style baseline)

Primary presence score:

```
Δ = 0.5 * (1 − SSIM) + 0.5 * clip(MAD / 0.25, 0, 1)
```

Extended metrics (same pairs): LPIPS (Alex), CLIP image distance, CLIP artist-pull, figure/ground MAD, hue EMD, palette distance, edge density/MAD, centroid shift, bbox scale Δ.

**Pairwise network** (Baseline + all artists within a Style): CLIP = `1 − cos` of CLIP image embeds; LPIPS; MAD (mean abs RGB). Distances are **unsigned** (0 = identical). Explorer heatmaps may show **signed** `score − Style median` for ranking direction only.

## Software versions (scoring environment)

Recorded on the machine that produced this checkpoint:

| Package | Version |
|---|---|
| Python | 3.x (`python3`) |
| torch | 2.14.0 |
| torchvision | 0.29.2 |
| lpips | 0.1.4 |
| transformers | 5.9.0 |
| opencv-python | 4.13.0.92 |
| Pillow | 12.3.0 |
| numpy | 2.4.2 |

Install from `requirements.txt`. CLIP / LPIPS weights download from their upstream hubs on first run.

## Artifacts

| Path | Role |
|---|---|
| `exports/ArtistPresenceIndex/{slug}/` | Baseline + name-on PNGs + `scores.json` (v2 live) |
| `exports/ArtistPresenceIndex/_archive_v1_name_first/` | Frozen v1.0.0 name-on set (gitignored) |
| `exports/TurboArtistTest/` | Historical SF color JPEG set (pre-index) |
| `exports/ArtistPresenceIndex/pairwise_network.json` | Network matrices |
| `reports/ArtistPresenceExplorer.html` | Rankings / heatmaps / filters |
| `reports/ArtistPresenceNetwork.html` | Three-metric style network |
| `docs/` | Static publish tree for GitHub Pages (Explorer + Network + images) |

## Privacy / public readiness

- No absolute home-directory paths in tracked scripts or reports.
- API base URL is localhost only.
- Do not commit personal reference photo folders (`research/**/refs` gitignored).
- Archived alternate runs (`_archive_*`) are gitignored (manifests contained absolute paths).
