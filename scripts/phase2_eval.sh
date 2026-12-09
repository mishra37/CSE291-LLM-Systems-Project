#!/usr/bin/env bash
# Phase 2 evaluation on workloads NOT used to design the policy.
# Frozen from the development workload (phase1_context_2500, scripts/phase2_check.sh):
#   memaware safety=1.0; best fixed caps: 6 at 1 GiB, 10 at 2 GiB.
# Policies per cell: fifo_request, fifo_task, fifo_capped (frozen cap), memaware.
# Existing runs are skipped, so it can be re-run after a disconnect.
#   REPS=1 bash scripts/phase2_eval.sh        # quick pass (DataHub)
#   REPS=3 bash scripts/phase2_eval.sh        # final (AWS)
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-$HOME/llmsys/venv/bin/python}"
REPS="${REPS:-1}"
TAG="${TAG:-e}"   # run-name prefix; use a new one per platform (e = DataHub dev, f = AWS final)
CACHES="${CACHES:-1024 2048}"
G=workloads/generated
declare -A CAP=([1024]=6 [2048]=10)

[ -f $G/phase1_context_500.jsonl ] || "$PY" -m workloads.build_phase1_sweeps
[ -f $G/validation_v2_60.jsonl ] || "$PY" -m scripts.select_validation

go() {  # go <prefix> <workload> <cache> [extra args]
  local prefix=$1 workload=$2 cache=$3; shift 3
  if ls -d results/raw/${prefix}_* >/dev/null 2>&1; then echo "== skip $prefix (exists)"; return; fi
  echo "== $prefix"
  "$PY" -m scripts.phase1_fifo --workload "$workload" --prefix "$prefix" \
      --k 4 --repeats "$REPS" --np 4 --ctx 16384 --cache-ram "$cache" "$@"
}

cell() {  # cell <name> <workload> [arrival args]
  local name=$1 workload=$2; shift 2
  for C in $CACHES; do
    go "${TAG}_${name}_cache${C}"        "$workload" "$C" --policies fifo_request fifo_task memaware "$@"
    go "${TAG}_${name}_cache${C}_capped" "$workload" "$C" --policies fifo_capped --max-active "${CAP[$C]}" "$@"
  done
}

cell ctx500   $G/phase1_context_500.jsonl                 # small contexts: many fit, fixed cap too tight
cell ctx1500  $G/phase1_context_1500.jsonl
cell mix60    $G/validation_v2_60.jsonl                   # real QA/writing/agent mix, quality-scored
cell mix60r05 $G/validation_v2_60.jsonl --arrival steady --rate 0.5   # light load: little benefit expected

mkdir -p "results/phase2_eval_${TAG}"
"$PY" -m analysis.cache_pressure results/raw/${TAG}_* --out "results/phase2_eval_${TAG}/summary.csv"
