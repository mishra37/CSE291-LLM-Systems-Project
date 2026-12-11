"""Compare FIFO and adaptive retention through K=16 at fixed server capacity."""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

from analysis.phase1_report import jsonl, percentile, report_run, rows, write_csv
from evaluation.judge_writing import PROMPT_VERSION
from scripts.phase1_fifo import plan, run, sha256
from workloads.build_phase1_sweeps import build


POLICIES = ("fifo_request", "fifo_task", "adaptive")
PREFIX = "retention_scale"


def workloads():
    cases = build()
    short = cases["phase1_context_500"]
    long = cases["phase1_context_2500"]
    burst = []
    for index in range(20):
        task = (short if index % 2 == 0 else long)[index]
        delay = 0.25 if index % 4 < 2 else 8
        for step in task["steps"][1:]:
            step["tool_delay_s"] = delay
        burst.append(task)
    paced = long[20:26]
    for index, task in enumerate(paced):
        task["arrival_s"] = index * 10
        for step in task["steps"][1:]:
            step["tool_delay_s"] = 8
    families = ("short_qa", "long_context", "long_generation", "multistep")
    sources = [jsonl(Path("workloads/tasks/v2") / (family + ".jsonl")) for family in families]
    mixed = [source[index] for index in range(-5, 0) for source in sources]
    return {"agent_burst": (burst, "batch", 1, None),
            "mixed_burst": (mixed, "batch", 1, 2),
            "agent_paced": (paced, "steady", 0.1, 8)}


def peak_inflight(requests):
    events = []
    for request in requests:
        start, end = float(request["t_dispatch"]), float(request["t_done"])
        if end > start:
            events.extend(((start, 1), (end, -1)))
    active = peak = 0
    for _, delta in sorted(events):
        active += delta
        peak = max(peak, active)
    return peak


def report(root, manifest):
    run_rows, type_rows = [], []
    groups = defaultdict(list)
    for scenario, names in manifest["runs"].items():
        for name in names:
            path = root / "raw" / name
            if not (path / "deployment.json").is_file():
                continue
            row, families = report_run(path)
            summary = json.loads((path / "summary.json").read_text(encoding="utf-8"))
            requests = rows(path / "requests.csv")
            row = {"scenario": scenario, **row, **summary.get("adaptive", {}),
                   **summary.get("prefix_placement", {}),
                   **summary.get("admission", {}), **summary.get("final_step_priority", {}),
                   "peak_inflight_requests": peak_inflight(requests)}
            row["prefill_ms_total"] = sum(float(r["prefill_ms"]) for r in requests if r["prefill_ms"])
            row["placement_tokenize_s_total"] = sum(float(r["placement_tokenize_s"]) for r in requests
                                                     if r.get("placement_tokenize_s"))
            for name, returning in (("initial", False), ("returning", True)):
                row[f"{name}_cached_tokens"] = sum(int(r["cached_tokens"]) for r in requests
                                                  if (r["step"] != "0") == returning and r["cached_tokens"])
            decisions = path / "decisions.jsonl"
            if decisions.is_file():
                choices = jsonl(decisions)
                for reason in ("resume_priority", "fresh_aged"):
                    row[f"{reason}_dispatches"] = sum(event.get("reason") == reason for event in choices)
            if requests and "released_resume" in requests[0]:
                cohorts = {"fresh": [r for r in requests if r["step"] == "0"],
                           "returning": [r for r in requests if r["step"] != "0"],
                           "released_resume": [r for r in requests if r["released_resume"] == "True"]}
                for label, cohort in cohorts.items():
                    waits = [float(r["queue_s"]) for r in cohort]
                    row[f"{label}_queue_p95_s"] = percentile(waits, 95)
                    row[f"{label}_queue_max_s"] = max(waits, default=None)
            run_rows.append(row)
            type_rows.extend({"scenario": scenario, "k": row["k"], "policy": row["policy"], **family}
                             for family in families)
            groups[scenario, row["k"], row["policy"]].append(row)
    cells = []
    metrics = ("throughput_completed_tasks_s", "latency_p50_s", "latency_p95_s",
               "queue_p95_s", "peak_gpu_mib", "peak_server_rss_mib", "peak_inflight_requests",
               "fresh_queue_p95_s", "fresh_queue_max_s", "returning_queue_p95_s",
               "returning_queue_max_s", "released_resume_queue_p95_s", "released_resume_queue_max_s",
               "admit_wait_p95_s", "peak_active", "peak_charged_tokens",
               "prefill_ms_total", "placement_tokenize_s_total", "initial_cached_tokens",
               "returning_cached_tokens", "placement_decision_p95_us")
    for (scenario, k, policy), group in sorted(groups.items()):
        cell = {"scenario": scenario, "k": k, "policy": policy, "repeats": len(group)}
        if "placement_mode" in group[0]:
            cell["placement_mode"] = group[0]["placement_mode"]
        for key in ("offered", "completed", "correct", "judged", "release", "keep",
                    "resume_priority_dispatches", "fresh_aged_dispatches", "priority_dispatches",
                    "priority_releases_with_waiters"):
            cell[key] = sum(row.get(key, 0) for row in group)
        for metric in metrics:
            values = [row[metric] for row in group if row.get(metric) is not None]
            cell[metric + "_median"] = round(statistics.median(values), 5) if values else None
        cells.append(cell)
    out = root / "report"
    out.mkdir(exist_ok=True)
    for name, data in (("runs", run_rows), ("task_families", type_rows), ("cells", cells)):
        write_csv(out / f"{name}.csv", data)
    return len(run_rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/phase2_concurrency"))
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--k", type=int, nargs="+", default=[16, 8, 4, 2, 1])
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--report-only", action="store_true")
    args = parser.parse_args()
    root = args.out
    manifest_path = root / "manifest.json"
    if args.report_only:
        print(f"{report(root, json.loads(manifest_path.read_text(encoding='utf-8')))} runs reported")
        return

    manifest = {"server_slots": 16, "total_context": 65536, "slot_context": 4096,
                "k": args.k, "repeats": args.repeats, "cache_ram_mib": 0,
                "writing_judge_version": PROMPT_VERSION, "scenarios": {}, "runs": {}}
    settings = []
    for scenario, (tasks, arrival, rate, delay) in workloads().items():
        path = root / "workloads" / f"{scenario}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = "".join(json.dumps(task, ensure_ascii=False) + "\n" for task in tasks).encode("utf-8")
        if path.exists() and path.read_bytes() != payload:
            raise ValueError(f"Existing workload differs: {path}")
        path.write_bytes(payload)
        prefix = f"{PREFIX}_{scenario}"
        manifest["scenarios"][scenario] = {"arrival": arrival, "rate": rate if arrival == "steady" else None,
                                           "tool_delay_override_s": delay, "tasks": len(tasks),
                                           "workload_sha256": sha256(path)}
        manifest["runs"][scenario] = [name for name, *_ in plan(prefix, args.k, args.repeats, POLICIES)]
        settings.append(argparse.Namespace(
            prefix=prefix, workload=str(path), k=args.k, repeats=args.repeats, np=16, ctx=65536,
            policies=POLICIES, cache_ram=0, arrival=arrival, rate=rate, tool_delay=delay,
            port=args.port, sample_ms=100, out_dir=str(root / "raw"), log_dir=str(root / "server_logs"),
            model="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf", llama_root="~/llmsys/llama.cpp",
            dry_run=args.dry_run))
    if manifest_path.exists() and json.loads(manifest_path.read_text(encoding="utf-8")) != manifest:
        raise ValueError(f"Existing experiment manifest differs: {manifest_path}")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    try:
        for config in settings:
            run(config)
    finally:
        if not args.dry_run:
            print(f"{report(root, manifest)} runs reported under {root}", flush=True)


if __name__ == "__main__":
    main()
