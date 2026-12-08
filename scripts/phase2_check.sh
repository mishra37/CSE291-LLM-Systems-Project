#!/usr/bin/env bash
# Phase 2 first check: memory-aware admission vs fixed caps, at the RAM-cache budgets where
# request FIFO thrashed (pressure_check.sh). Same workload/server as pressure_check; its FIFO
# runs are the baselines. 8 runs, ~25 min on DataHub. Existing runs are skipped.
#   tmux new -s p2 ; bash scripts/phase2_check.sh
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-$HOME/llmsys/venv/bin/python}"
CACHES="${CACHES:-1024 2048}"
CAPS="${CAPS:-6 10 16}"
WORKLOAD=workloads/generated/phase1_context_2500.jsonl
[ -f "$WORKLOAD" ] || "$PY" -m workloads.build_phase1_sweeps

go() {  # go <prefix> <cache> [extra args]
  local prefix=$1 cache=$2; shift 2
  if ls -d results/raw/${prefix}_* >/dev/null 2>&1; then echo "== skip $prefix (exists)"; return; fi
  echo "== $prefix"
  "$PY" -m scripts.phase1_fifo --workload "$WORKLOAD" --prefix "$prefix" \
      --k 4 --repeats 1 --np 4 --ctx 16384 --cache-ram "$cache" "$@"
}

for C in $CACHES; do
  go "p2_ctx2500_cache${C}" "$C" --policies memaware
  for N in $CAPS; do
    go "p2_ctx2500_cache${C}_cap${N}" "$C" --policies fifo_capped --max-active "$N"
  done
done

"$PY" -m analysis.cache_pressure results/raw/pressure_ctx2500_cache{1024,2048}_* results/raw/p2_ctx2500_* \
    --out results/phase2_check/summary.csv
