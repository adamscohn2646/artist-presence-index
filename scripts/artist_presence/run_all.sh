#!/usr/bin/env bash
# Full Artist Presence Index pipeline (generate → score → rebuild HTML).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
PY="${PYTHON:-python3}"

echo "== smoke (Draw Things HTTP API) =="
"$PY" scripts/artist_presence/run_batch.py --backend http --smoke

echo "== generate Style batches (respects generate flags in settings.json) =="
"$PY" scripts/artist_presence/run_batch.py --backend http --force

echo "== score =="
"$PY" scripts/artist_presence/score_batch.py

echo "== pairwise network metrics =="
"$PY" scripts/artist_presence/pairwise_distances.py

echo "== rebuild HTML explorers =="
"$PY" scripts/artist_presence/build_explorer.py
"$PY" scripts/artist_presence/build_network.py

echo "== optional notes =="
"$PY" scripts/artist_presence/report_batch.py || true

echo "== static docs/ for GitHub Pages =="
"$PY" scripts/artist_presence/publish_site.py

echo "ALL_DONE"
echo "Open: reports/ArtistPresenceExplorer.html"
echo "Open: reports/ArtistPresenceNetwork.html"
echo "Host: GitHub Pages from /docs (see README)"
