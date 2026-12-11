"""Tune bounded resume priority on development tasks and replay held-out cases."""
import argparse
import json
from pathlib import Path

from analysis.phase1_report import jsonl, percentile, report_run, rows
from scripts.phase1_fifo import plan, run, sha256
from scripts.phase2_concurrency import report, workloads


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/phase2_resume"))
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--repeats", type=int, default=2)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--higher-thresholds", action="store_true",
                        help="Compare 2, 5, 10, and 20 seconds on burst and staggered development workloads")
    args = parser.parse_args()
    root = args.out
    if args.higher_thresholds and root == Path("results/phase2_resume"):
        root = Path("results/phase2_resume_thresholds")
    manifest = {"server_slots": 16, "total_context": 65536, "slot_context": 4096,
                "cache_ram_mib": 0, "scenarios": {}, "runs": {}}
    selected_path = root / "selection.json"

    def replay(scenario, tasks, arrival, rate, delay, ks, policies, repeats, threshold=None):
        path = root / "workloads" / f"{scenario}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        content = "".join(json.dumps(task, ensure_ascii=False) + "\n" for task in tasks).encode("utf-8")
        if path.exists() and path.read_bytes() != content:
            raise ValueError(f"Existing workload differs: {path}")
        path.write_bytes(content)
        names = [name for name, *_ in plan(f"resume_{scenario}", ks, repeats, policies)]
        manifest["runs"][scenario] = names
        manifest["scenarios"][scenario] = {
            "arrival": arrival, "rate": rate, "tool_delay_override_s": delay,
            "fresh_wait_s": threshold, "workload_sha256": sha256(path), "tasks": len(tasks),
            "k": ks, "repeats": repeats,
        }
        (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        paths = [root / "raw" / name for name in names]
        if all((path / "deployment.json").is_file() for path in paths):
            return paths
        run(argparse.Namespace(
            prefix=f"resume_{scenario}", workload=str(path), k=ks, repeats=repeats, np=16,
            ctx=65536, policies=policies, cache_ram=0, arrival=arrival, rate=rate,
            tool_delay=delay, port=args.port, sample_ms=100, out_dir=str(root / "raw"),
            log_dir=str(root / "server_logs"), fresh_wait_s=threshold,
            model="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf", llama_root="~/llmsys/llama.cpp",
            dry_run=args.dry_run))
        return paths

    source = Path("workloads/tasks/v2")
    families = ("short_qa", "long_context", "long_generation", "multistep")
    records = [jsonl(source / f"{family}.jsonl") for family in families]
    development = [family[index] for index in range(-10, -5) for family in records]
    if args.higher_thresholds:
        scores = {}
        candidates = (None, 2, 5, 10, 20)
        for arrival in ("batch", "steady"):
            for threshold in candidates:
                label = "fifo" if threshold is None else f"{threshold}s"
                policy = "adaptive" if threshold is None else "adaptive_resume"
                paths = replay(f"dev_{arrival}_{label}", development, arrival, 2, 2,
                               [4], (policy,), 1, threshold)
                if args.dry_run:
                    continue
                row, _ = report_run(paths[0])
                calls = rows(paths[0] / "requests.csv")
                fresh = [float(r["queue_s"]) for r in calls if r["step"] == "0"]
                returning = [float(r["queue_s"]) for r in calls if r["step"] != "0"]
                choices = jsonl(paths[0] / "decisions.jsonl")
                scores[arrival, threshold] = {
                    "arrival": arrival, "fresh_wait_s": threshold, "completed": row["completed"],
                    "throughput": row["throughput_completed_tasks_s"], "fresh_p95_s": percentile(fresh, 95),
                    "fresh_max_s": max(fresh), "returning_p95_s": percentile(returning, 95),
                    "resume_priority_dispatches": sum(e.get("reason") == "resume_priority" for e in choices),
                }
        eligible = []
        if scores:
            for threshold in candidates[1:]:
                comparisons = [(scores[arrival, threshold], scores[arrival, None])
                               for arrival in ("batch", "steady")]
                safe = all(a["completed"] >= b["completed"] and
                           a["throughput"] >= 0.95 * b["throughput"] and
                           all(a[key] <= b[key] + max(0.25, 0.10 * b[key])
                               for key in ("fresh_p95_s", "fresh_max_s")) for a, b in comparisons)
                useful = any(a["resume_priority_dispatches"] > 0 and
                             a["returning_p95_s"] < 0.95 * b["returning_p95_s"]
                             for a, b in comparisons)
                if safe and useful:
                    eligible.append(threshold)
            exercised = [threshold for threshold in candidates[1:] if any(
                scores[arrival, threshold]["resume_priority_dispatches"] for arrival in ("batch", "steady"))]
            selected = min(eligible or exercised or [2])
            selected_path.write_text(json.dumps({
                "selected_fresh_wait_s": selected, "eligible_thresholds_s": eligible,
                "diagnostic_only": not eligible,
                "selection_rule": "Smallest passing threshold. Otherwise test the smallest threshold that exercised priority, or 2 s if none did.",
                "trials": list(scores.values()),
            }, indent=2) + "\n", encoding="utf-8")
        else:
            selected = 2
        heldout, *_ = workloads()["mixed_burst"]
        for arrival in ("batch", "steady"):
            replay(f"heldout_{arrival}", heldout, arrival, 2, 2, [4],
                   ("adaptive", "adaptive_resume"), args.repeats, selected)
        if not args.dry_run:
            print(f"{report(root, manifest)} runs reported under {root}")
        return

    scores = []
    for threshold in (0.5, 2.0):
        paths = replay(f"dev_{str(threshold).replace('.', 'p')}s", development, "batch", 1, 2,
                       [4], ("adaptive_resume",), 1, threshold)
        if not args.dry_run:
            row, _ = report_run(paths[0])
            scores.append({"fresh_wait_s": threshold, "completed": row["completed"],
                           "throughput": row["throughput_completed_tasks_s"],
                           "queue_p95_s": row["queue_p95_s"]})
    selected = min(scores, key=lambda row: (-row["completed"], -row["throughput"],
                                             row["queue_p95_s"], row["fresh_wait_s"])) if scores else None
    if selected:
        selected_path.write_text(json.dumps({"selected": selected, "trials": scores}, indent=2) + "\n",
                                 encoding="utf-8")
    cases = workloads()
    for scenario, ks in (("mixed_burst", [4, 16]), ("agent_paced", [4])):
        replay(scenario, *cases[scenario], ks, ("adaptive", "adaptive_resume"), args.repeats,
               selected["fresh_wait_s"] if selected else 0.5)
    if not args.dry_run:
        print(f"{report(root, manifest)} runs reported under {root}")


if __name__ == "__main__":
    main()
