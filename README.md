# Artist Presence Index

Measure how much an artist **name** changes a Style render under a **locked** Krea Turbo stack (same seed, Draw Things HTTP API).

- **Explorer:** [`reports/ArtistPresenceExplorer.html`](reports/ArtistPresenceExplorer.html)
- **Style network (CLIP / LPIPS / MAD):** [`reports/ArtistPresenceNetwork.html`](reports/ArtistPresenceNetwork.html)
- **Methodology lock:** [`METHODOLOGY.md`](METHODOLOGY.md)
- **Process notes:** [`scripts/artist_presence/PROCESS.md`](scripts/artist_presence/PROCESS.md)

## Quick start (reproduce scores & HTML)

1. Install Python deps: `pip install -r requirements.txt`
2. Open Draw Things → API Server **On**, protocol **HTTP**, port **7860**
3. Lock model / LoRA / CFG / Shift / sampler / Seed Mode in the UI (see Methodology)
4. Rebuild reports from the checked-in images (no generation needed):

```bash
python3 scripts/artist_presence/score_batch.py
python3 scripts/artist_presence/pairwise_distances.py
python3 scripts/artist_presence/build_explorer.py
python3 scripts/artist_presence/build_network.py
```

Open the two HTML files under `reports/` in a browser (file:// or a local static server).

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
python3 scripts/artist_presence/publish_site.py   # optional, for hosting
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

2. Keep prompts exact: baseline = `name`, name-on = `{Artist} {name}`.
3. Run the same generate → score → pairwise → `build_explorer` → `build_network` commands as above.
4. Set `"generate": false` after images are on disk so later `--force` runs do not regenerate everything.

Full end-to-end (smoke + generate + rebuild): `scripts/artist_presence/run_all.sh`.

## Host a public link (free)

The repo is **private** by default. GitHub Pages on a private repo needs a paid plan for a public URL, so use a free static host on the `site/` folder:

```bash
python3 scripts/artist_presence/publish_site.py
```

Then deploy **`site/`** (not the whole repo) with any of:

| Host | How |
|---|---|
| [Cloudflare Pages](https://pages.cloudflare.com/) | Connect repo or direct upload · build command empty · output directory `site` |
| [Netlify](https://www.netlify.com/) | Drag-and-drop `site/` or connect repo · publish directory `site` |
| [surge.sh](https://surge.sh/) | `npx --yes surge site` |

When you make the GitHub repo **public**, you can also enable **GitHub Pages** from the `site/` folder (Settings → Pages → Deploy from branch → `/site`) or keep Cloudflare/Netlify.

Hub URL will look like: `https://<your-host>/` → links to Explorer and Network.

## Privacy

Tracked files intentionally avoid machine-specific paths and personal identifiers. See Methodology § Privacy. Do not commit API tokens, `.env` files, or personal reference photo dumps.

## License

Code and methodology docs: MIT (see [`LICENSE`](LICENSE)).  
Generated images: research / fair-use documentation of model behavior; artist names are prompts, not endorsements. Respect upstream model and LoRA licenses when redistributing weights (weights are **not** in this repo).
