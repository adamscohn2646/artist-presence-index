# Artist Presence Index

Measure how much an artist **name** changes a Style render under a **locked** Krea Turbo stack (same seed, Draw Things HTTP API). Protocol **v2.0.0** uses `{Style} by {Artist}` (v1 name-first is archived / tagged `v1.0.0`).

**Live site (rendered HTML):** [Hub](https://adamscohn2646.github.io/artist-presence-index/) · [Explorer](https://adamscohn2646.github.io/artist-presence-index/reports/ArtistPresenceExplorer.html) · [Style network](https://adamscohn2646.github.io/artist-presence-index/reports/ArtistPresenceNetwork.html)

Repo docs (open as files, not a live page): [`METHODOLOGY.md`](METHODOLOGY.md) · [`scripts/artist_presence/PROCESS.md`](scripts/artist_presence/PROCESS.md) · local HTML under [`reports/`](reports/)

## Quick start (reproduce scores & HTML)

1. Install Python deps: `pip install -r requirements.txt`
2. Open Draw Things → API Server **On**, protocol **HTTP**, port **7860**
3. Lock model / LoRA / CFG / Shift / sampler / Seed Mode in the UI (see Methodology)
4. Rebuild reports from the checked-in images (no generation needed):

```bash
python3 scripts/artist_presence/score_batch.py
python3 scripts/artist_presence/pairwise_distances.py
python3 scripts/artist_presence/build_explorer.py   # syncs docs/reports
python3 scripts/artist_presence/build_network.py    # syncs docs/reports
python3 scripts/artist_presence/publish_site.py     # full docs/ (needed after new images)
```

`build_*` keeps `docs/reports/` aligned with `reports/`. Full `publish_site.py` also mirrors images into `docs/exports/` for Pages. Open the live hub or local `reports/` HTML.

## Add a new artist

1. Append the display name to `artists` in [`scripts/artist_presence/settings.json`](scripts/artist_presence/settings.json) (Title Case).
2. For each Style you want updated, set `"generate": true` (or run only those slugs).
3. Generate → score → rebuild HTML:

```bash
# Generate missing/forced images for styles with generate:true
python3 scripts/artist_presence/run_batch.py --force

python3 scripts/artist_presence/score_batch.py
python3 scripts/artist_presence/pairwise_distances.py
python3 scripts/artist_presence/build_explorer.py
python3 scripts/artist_presence/build_network.py
python3 scripts/artist_presence/publish_site.py   # full docs/ image mirror for Pages
```

Artist image filenames are `{index:02d}_{ArtistSlug}__name_on.png` under each Style folder. Indices follow the order in `settings.json`.

## Add a new Style

1. Add an object to `styles` in `settings.json`:

```json
{
  "name": "Sword and Sorcery Illustration",
  "slug": "sword_and_sorcery_illustration",
  "short": "S&S",
  "generate": true
}
```

2. Keep prompts exact: baseline = `name`, name-on = `{name} by {Artist}` (protocol v2).
3. Run the same generate → score → pairwise → `build_explorer` → `build_network` commands as above.
4. Set `"generate": false` after images are on disk so later `--force` runs do not regenerate everything.

Full end-to-end (smoke + generate + rebuild): `scripts/artist_presence/run_all.sh`.

## Host a public link (free)

Rebuild the static tree anytime:

```bash
python3 scripts/artist_presence/publish_site.py
```

That writes **`docs/`** (GitHub Pages only allows `/` or `/docs` for branch deploys).

**GitHub Pages (public repo):** Settings → Pages → Deploy from branch → `main` / **`/docs`**.  
Hub: `https://adamscohn2646.github.io/artist-presence-index/`

Alternatives: Cloudflare/Netlify publish directory `docs`, or `npx --yes surge docs`.

## Privacy

Tracked files intentionally avoid machine-specific paths and personal identifiers. See Methodology § Privacy. Do not commit API tokens, `.env` files, or personal reference photo dumps.

## License

Code and methodology docs: MIT (see [`LICENSE`](LICENSE)).  
Generated images: research / fair-use documentation of model behavior; artist names are prompts, not endorsements. Respect upstream model and LoRA licenses when redistributing weights (weights are **not** in this repo).
