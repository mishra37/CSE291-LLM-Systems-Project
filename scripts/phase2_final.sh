#!/usr/bin/env bash
# Phase 2 final measurements on AWS (L4), 3 repeats, unattended (~12 h, ~$10).
#   tmux new -s final
#   bash scripts/phase2_final.sh 2>&1 | tee ~/phase2_final.log
# Part 1, development workload (policy design): 3k-token agents, RAM cache 1 / 2 GiB,
#   both FIFOs, memaware, fixed caps 6 / 10 / 16.
# Part 2, evaluation workloads (frozen policy and caps): scripts/phase2_eval.sh with TAG=f.
# Every run starts a fresh server; finished runs are skipped, so re-running resumes.
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-$HOME/llmsys/venv/bin/python}"
REPS="${REPS:-3}"
W=workloads/generated/phase1_context_2500.jsonl
[ -f "$W" ] || "$PY" -m workloads.build_phase1_sweeps

go() {  # go <prefix> <cache> [extra args]
  local prefix=$1 cache=$2; shift 2
  if ls -d results/raw/${prefix}_* >/dev/null 2>&1; then echo "== skip $prefix (exists)"; return; fi
  echo "== $(date -u +%H:%M) $prefix"
  "$PY" -m scripts.phase1_fifo --workload "$W" --prefix "$prefix" \
      --k 4 --repeats "$REPS" --np 4 --ctx 16384 --cache-ram "$cache" "$@"
}

for C in 1024 2048; do
  go "fdev_ctx2500_cache${C}" "$C" --policies fifo_request fifo_task memaware
  for N in 6 10 16; do
    go "fdev_ctx2500_cache${C}_cap${N}" "$C" --policies fifo_capped --max-active "$N"
  done
done
mkdir -p results/phase2_dev_f
"$PY" -m analysis.cache_pressure results/raw/fdev_* --out results/phase2_dev_f/summary.csv

TAG=f REPS="$REPS" bash scripts/phase2_eval.sh
echo "== $(date -u +%H:%M) all done"
