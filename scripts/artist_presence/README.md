# Artist Presence automation (Draw Things app API)

Uses the **Draw Things in-app HTTP API**, not `draw-things-cli`.

Full project docs: [`../../README.md`](../../README.md) · lock: [`../../METHODOLOGY.md`](../../METHODOLOGY.md).

## One-time setup

1. Open **Draw Things**
2. Enable **API Server**: Advanced → API Server → **On**
3. Protocol **HTTP** (not gRPC), port **7860**
4. In the UI, lock the index controls once (model, LoRA @ 156%, CFG 1, Shift 3, Steps 8, Euler A Trailing, Seed Mode Scale Alike, 1024×576)

## Commands

```bash
# Smoke: one image through the app
python3 scripts/artist_presence/run_batch.py --smoke

# Generate (styles with generate:true)
python3 scripts/artist_presence/run_batch.py --force

# Score + pairwise + HTML
python3 scripts/artist_presence/score_batch.py
python3 scripts/artist_presence/pairwise_distances.py
python3 scripts/artist_presence/build_explorer.py
python3 scripts/artist_presence/build_network.py

# Static hosting tree
python3 scripts/artist_presence/publish_site.py
```

Or: `./scripts/artist_presence/run_all.sh`
