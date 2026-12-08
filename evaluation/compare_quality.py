"""Check that runs of the same workload did equal work at equal quality.

  python -m evaluation.compare_quality --ref results/raw/<baseline_run> \
      --run results/raw/<policy_run> [--run ...] [--out results/<report>/quality_parity.csv]

A scheduler must not look faster by skipping tasks, generating fewer tokens or answering worse.
For each run, against the reference run (same workload, same caps, greedy decoding):
  offered/completed tasks, correct tasks (QA + multistep), writing passes (if judged),
  generated tokens in total and by type, output-limit stops,
  tasks whose final text differs from the reference, tasks whose correctness flipped.
Greedy decoding can still differ slightly between runs (batching changes floating-point order),
so a few text differences are expected; check the flips and the token totals.
"""
import argparse
import collections
import csv
import json
from pathlib import Path


def read_jsonl(path):
    path = Path(path)
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()] if path.exists() else []


def load(run):
    outputs = {o["task_id"]: o for o in read_jsonl(run / "outputs.jsonl")}
    quality = {q["task_id"]: q for q in read_jsonl(run / "quality.jsonl")}
    writing = {w["task_id"]: w for w in read_jsonl(run / "quality" / "writing_judgments.jsonl")}
    with open(run / "requests.csv", newline="", encoding="utf-8") as f:
        reqs = list(csv.DictReader(f))
    return outputs, quality, writing, reqs


def correct(task_id, quality, writing):
    if task_id in writing:
        return writing[task_id]["passed"]  # None = pending judgment
    return quality.get(task_id, {}).get("correct")


def summarize(run, ref=None):
    outputs, quality, writing, reqs = load(run)
    gen_by_type = collections.Counter()
    limit_stops = collections.Counter()
    for r in reqs:
        gen_by_type[r["type"]] += int(float(r["gen_tokens"] or 0))
        if r.get("stop_type") == "limit":
            final = int(r["step"]) == int(r["n_steps"]) - 1
            limit_stops["final" if final else "intermediate"] += 1
    row = {
        "run": run.name,
        "offered": len(outputs),
        "completed": sum(o["status"] == "ok" for o in outputs.values()),
        "correct_auto": sum(q["correct"] is True for q in quality.values()),
        "writing_passed": sum(w["passed"] is True for w in writing.values()) if writing else None,
        "writing_pending": sum(w["passed"] is None for w in writing.values()) if writing else None,
        "gen_tokens": sum(gen_by_type.values()),
        **{f"gen_tokens_{k}": v for k, v in sorted(gen_by_type.items())},
        "limit_stops_intermediate": limit_stops["intermediate"],
        "limit_stops_final": limit_stops["final"],
    }
    if ref is not None:
        r_outputs, r_quality, r_writing, _ = ref
        shared = set(outputs) & set(r_outputs)
        row["missing_vs_ref"] = len(set(r_outputs) - set(outputs))
        row["text_differs_vs_ref"] = sum(outputs[t]["text"] != r_outputs[t]["text"] for t in shared)
        flips = [(t, correct(t, r_quality, r_writing), correct(t, quality, writing)) for t in sorted(shared)]
        flips = [f for f in flips if None not in f[1:] and f[1] != f[2]]
        row["became_correct"] = sum(1 for _, a, b in flips if b and not a)
        row["became_wrong"] = sum(1 for _, a, b in flips if a and not b)
        row["flipped_tasks"] = " ".join(t for t, _, _ in flips)
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", type=Path, required=True, help="reference run, e.g. the FIFO baseline")
    ap.add_argument("--run", type=Path, action="append", required=True)
    ap.add_argument("--out", type=Path, help="optional CSV output")
    args = ap.parse_args()

    ref = load(args.ref)
    rows = [summarize(args.ref)] + [summarize(run, ref) for run in args.run]
    keys = list(dict.fromkeys(k for r in rows for k in r))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    for r in rows:
        print(json.dumps(r))


if __name__ == "__main__":
    main()
