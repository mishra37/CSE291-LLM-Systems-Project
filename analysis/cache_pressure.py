"""How much agent context is recomputed after a tool call, per run?

  python -m analysis.cache_pressure results/raw/<run> [results/raw/<run> ...] [--out results/x.csv]

For every agent step after a tool call (step > 0), llama.cpp reports prompt tokens it had to
compute (prompt_n) and tokens it reused from KV cache (cache_n). If the agent's context was
still in a GPU slot or restored from the host RAM cache, almost everything is reused; if it was
evicted, it is recomputed. This shows whether a RAM-cache budget creates real memory pressure.
"""
import argparse
import csv
import json
from pathlib import Path


def num(x):
    return float(x) if x not in (None, "", "None") else 0.0


def analyze(run):
    summary = json.loads((run / "summary.json").read_text())
    config = json.loads((run / "config.json").read_text())
    with open(run / "requests.csv", newline="") as f:
        resume = [r for r in csv.DictReader(f) if int(r["step"]) > 0 and r["status"] == "ok"]
    computed = sum(num(r["prompt_tokens"]) for r in resume)
    cached = sum(num(r["cached_tokens"]) for r in resume)
    # A resume step "missed" if it recomputed more than half of its context.
    misses = sum(num(r["prompt_tokens"]) > 0.5 * (num(r["prompt_tokens"]) + num(r["cached_tokens"])) for r in resume)
    return {
        "run": run.name,
        "sched": config["args"]["sched"],
        "k": config["args"]["k"],
        "server_args": config["args"]["server_args"],
        "resume_steps": len(resume),
        "resume_recomputed_frac": round(computed / max(1, computed + cached), 3),
        "resume_miss_rate": round(misses / max(1, len(resume)), 3),
        "resume_prefill_s": round(sum(num(r["prefill_ms"]) for r in resume) / 1000, 1),
        "completed": summary["completed"],
        "tasks": summary["tasks"],
        "throughput_tasks_s": summary["throughput_tasks_per_s"],
        "p50_s": summary["task_latency_s"]["p50"],
        "p95_s": summary["task_latency_s"]["p95"],
        "makespan_s": summary["makespan_s"],
        "peak_server_rss_mb": summary["peak_server_rss_mb"],
        "peak_gpu_mem_mb": summary["peak_gpu_mem_mb"],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", type=Path, nargs="+")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    rows = [analyze(r) for r in args.runs if (r / "summary.json").exists()]
    cols = ["run", "resume_recomputed_frac", "resume_miss_rate", "resume_prefill_s", "completed",
            "throughput_tasks_s", "p50_s", "p95_s", "peak_server_rss_mb"]
    print("  ".join(f"{c:>22}" if c != "run" else f"{c:<44}" for c in cols))
    for r in rows:
        print("  ".join(f"{str(r[c]):>22}" if c != "run" else f"{r[c]:<44}" for c in cols))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
