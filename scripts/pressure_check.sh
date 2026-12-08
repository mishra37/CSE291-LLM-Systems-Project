#!/usr/bin/env bash
# Phase 2 step 1: find a host-RAM cache budget where agent contexts get evicted.
# 40 three-step agents with ~3k-token contexts (Phase 1 context_2500 workload), batch arrival,
# K=4 on 4 slots x 4096 tokens, both FIFOs, RAM cache 0 / 1 / 2 / 8 GiB, one repeat (~40-60 min).
# Each run starts a fresh server. Runs already on disk are skipped, so it can be re-run.
#   tmux new -s pressure
#   bash scripts/pressure_check.sh
# Result table: results/pressure_check/summary.csv
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-$HOME/llmsys/venv/bin/python}"
CACHES="${CACHES:-0 1024 2048 8192}"
WORKLOAD=workloads/generated/phase1_context_2500.jsonl

[ -f "$WORKLOAD" ] || "$PY" -m workloads.build_phase1_sweeps

for C in $CACHES; do
  PREFIX="pressure_ctx2500_cache$C"
  if ls -d results/raw/${PREFIX}_* >/dev/null 2>&1; then echo "== skip $PREFIX (exists)"; continue; fi
  echo "== $PREFIX"
  "$PY" -m scripts.phase1_fifo --workload "$WORKLOAD" --prefix "$PREFIX" \
      --k 4 --repeats 1 --np 4 --ctx 16384 --cache-ram "$C"
done

"$PY" -m analysis.cache_pressure results/raw/pressure_ctx2500_* --out results/pressure_check/summary.csv
