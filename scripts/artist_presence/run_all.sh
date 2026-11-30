#!/usr/bin/env bash
# Full Artist Presence Index pipeline (generate if enabled -> score + pairwise -> rebuild HTML -> publish).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
PY="${PYTHON:-python3}"

GEN_COUNT="$("$PY" -c 'import json; s=json.load(open("scripts/artist_presence/settings.json")); print(sum(1 for x in s["styles"] if x.get("generate", False)))')"

if [ "$GEN_COUNT" -gt 0 ]; then
  echo "== smoke (Draw Things HTTP API) =="
  "$PY" scripts/artist_presence/run_batch.py --backend http --smoke

  echo "== generate Style batches ($GEN_COUNT style(s) with generate:true) =="
  "$PY" scripts/artist_presence/run_batch.py --backend http --force
else
  echo "== generate skipped (0 styles have generate:true in settings.json) =="
fi

echo "== score + pairwise network metrics (single Torch session) =="
"$PY" scripts/artist_presence/score_batch.py --with-pairwise

echo "== rebuild HTML explorers =="
"$PY" scripts/artist_presence/build_explorer.py --no-publish
"$PY" scripts/artist_presence/build_network.py --no-publish

echo "== notes + local canvas =="
"$PY" scripts/artist_presence/report_batch.py

echo "== static docs/ for GitHub Pages (WebP incremental) =="
"$PY" scripts/artist_presence/publish_site.py

echo "ALL_DONE"
echo "Open: reports/ArtistPresenceExplorer.html"
echo "Open: reports/ArtistPresenceNetwork.html"
echo "Host: GitHub Pages from /docs (see README)"
