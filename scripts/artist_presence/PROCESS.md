# Artist Presence Index — process

Measure how much an artist **name** changes a Style render under fixed controls.

Canonical lock: [`../../METHODOLOGY.md`](../../METHODOLOGY.md) · roster: `settings.json`.

## 1. Prompts

- Baseline: `{Style}`
- Name-on: `{Style} by {Artist}` (protocol **v2.0.0**; v1 was `{Artist} {Style}`)
- Exact strings. Title Case. No trailing period.
- Artists + Styles: `settings.json`

## 2. Same seed, fixed stack

One seed for every image. Lock in Draw Things UI, then generate via **HTTP API** (not CLI).

| Control | Value |
|---|---|
| Model | Krea 2 Turbo |
| LoRA | TextFusion Refusal Reduction @ 1.56 |
| CFG / Shift / Steps | 1.0 / 3.0 / 8 |
| Size | 1024×576 |
| Seed | `3007895901` |
| Seed Mode | Scale Alike |
| API | `http://127.0.0.1:7860` Protocol **HTTP** (not gRPC) |

Script: `run_batch.py` — copies curated `/options` keys, overrides prompt + seed, `POST /txt2img`.

## 3. Gather images

Per Style: 1 baseline + 1 name-on per artist.

- Exports: `exports/ArtistPresenceIndex/{style_slug}/`
- Baselines are Style-only and reusable across protocol prompt bumps; name-on images must be regenerated when the name-on form changes.

## 4. Score

`score_batch.py` vs Style baseline:

```
Δ = 0.5*(1−SSIM)+0.5*clip(MAD/0.25, 0, 1)
```

Extended metrics: LPIPS, CLIP distance / artist-pull, region MAD, hue/palette, edges, composition.

## 5. Display

```bash
python3 scripts/artist_presence/pairwise_distances.py
python3 scripts/artist_presence/build_explorer.py   # also syncs docs/reports HTML
python3 scripts/artist_presence/build_network.py    # also syncs docs/reports HTML
python3 scripts/artist_presence/publish_site.py     # full docs/ rebuild (images + HTML)
```

`build_explorer` / `build_network` always copy their HTML into `docs/reports/` so Pages cannot lag. After regenerating images (or hand-editing HTML), run full `publish_site.py` (or `run_all.sh`) so `docs/exports/` matches too. Hand HTML edits: `python3 scripts/artist_presence/publish_site.py --html-only`.

- `reports/ArtistPresenceExplorer.html`
- `reports/ArtistPresenceNetwork.html` (sidebar image pairs; sort by the metric graph you click)
- Live: https://adamscohn2646.github.io/artist-presence-index/

## 6. Add artist or Style

See root [`README.md`](../../README.md) sections **Add a new artist** / **Add a new Style**. After editing `settings.json`, generate only what you need, then rebuild HTML with the four commands above.
