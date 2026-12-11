"""Finish the Phase 2 matrix after the 24-run development tuning stage."""
import argparse
import json
import time
from collections import defaultdict
from itertools import product
from pathlib import Path

from analysis.phase1_report import jsonl, report_run, write_csv
from scripts.phase1_fifo import plan, run
from scripts.phase2_retention import prepare
from workloads.build_phase1_sweeps import build


PREFIX = "retention_full"
CONTEXTS = (500, 2500)
DELAYS = (0.25, 8)
RATES = (0.1, 2.0)
BASELINES = ("fifo_request", "fifo_task")
POLICIES = (*BASELINES, "adaptive")
RAM_MIB = 512


def cell(split, context, delay, rate):
    return f"{PREFIX}_{split}_c{context}_d{delay}_a{rate}".replace(".", "p")


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def select_fixed(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["policy"], row["k"]].append(row)
    scores = []
    for (policy, k), group in groups.items():
        completed = sum(row["completed"] for row in group)
        scores.append({"policy": policy, "k": k, "completed": completed,
                       "offered": sum(row["offered"] for row in group),
                       "tasks_per_s": completed / sum(row["makespan_s"] for row in group)})
    return sorted(scores, key=lambda row: (-row["completed"], -row["tasks_per_s"], row["k"], row["policy"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=18080)
    args = parser.parse_args()
    raw = Path("results/raw")
    out = Path("results/full_report")
    workloads = Path("workloads/generated")
    out.mkdir(parents=True, exist_ok=True)
    cases = build()
    dev_names = [name for context, delay in product(CONTEXTS, DELAYS)
                 for name, *_ in plan(cell("dev", context, delay, 2.0), [1, 2, 4], 1, BASELINES)]
    deadline = time.monotonic() + 3600
    while not all((raw / name / "deployment.json").is_file() for name in dev_names):
        if time.monotonic() >= deadline:
            raise RuntimeError("Development tuning did not produce all 24 run artifacts")
        time.sleep(10)
    scores = select_fixed([report_run(raw / name)[0] for name in dev_names])
    winner = scores[0]
    write_json(out / "fixed_selection.json", {"selected": winner, "development_scores": scores})
    k = winner["k"]
    print(f"Locked development winner: {winner}", flush=True)
    planned = [(name, "development") for name in dev_names]

    def replay(prefix, workload, stage, rate, delay, policies, repeats=2, cache=0, hit=0):
        names = [name for name, *_ in plan(prefix, [k], repeats, policies)]
        for name in names:
            planned.append((name, stage))
        if all((raw / name / "deployment.json").is_file() for name in names):
            return
        run(argparse.Namespace(workload=str(workload), prefix=prefix, k=[k], repeats=repeats,
                               np=4, ctx=16384, cache_ram=cache, ram_hit_rate=hit,
                               arrival="steady", rate=rate, tool_delay=delay, sample_ms=100,
                               policies=policies, port=args.port, out_dir=str(raw),
                               log_dir="results/server_logs", llama_root="~/llmsys/llama.cpp",
                               model="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf", dry_run=False))

    calibration = cell("ramcal", 2500, 8.0, 2.0)
    calibration_workload = workloads / (calibration + ".jsonl")
    prepare(cases["phase1_context_2500"], 2, 8, 0, 8, calibration_workload)
    replay(calibration, calibration_workload, "ram_calibration", 2, 8, ("adaptive",), 1, RAM_MIB)
    events = jsonl(raw / f"{calibration}_r1_k{k}_adaptive" / "decisions.jsonl")
    returned = [event for event in events if event["event"] == "resume" and
                event["released_at"] is not None and not event["same_slot_owner"] and event["status"] == "ok"]
    hits = sum((event["cached_tokens"] or 0) >= 0.8 * event["prior_prefix_tokens"] for event in returned)
    hit_rate = hits / len(returned) if returned else 0
    write_json(out / "ram_calibration.json",
               {"cache_ram_mib": RAM_MIB, "released_cross_owner_resumes": len(returned),
                "likely_host_hits": hits, "estimated_hit_rate": hit_rate,
                "rule": "at least 80% prior prefix reused on a released cross-owner resume; proxy"})
    print(f"Locked RAM hit estimate: {hit_rate:.3f} ({hits}/{len(returned)})", flush=True)

    for context, delay, rate in product(CONTEXTS, DELAYS, RATES):
        prefix = cell("heldout", context, delay, rate)
        workload = workloads / (prefix + ".jsonl")
        prepare(cases[f"phase1_context_{context}"], rate, delay, 20, 6, workload)
        replay(prefix, workload, "heldout", rate, delay, POLICIES)
        if context == 2500 and delay == 8:
            replay(cell("fixedram", context, delay, rate), workload, "fixed_ram", rate, delay,
                   ("fifo_request", "adaptive"), cache=RAM_MIB, hit=hit_rate)

    sources = [jsonl(Path("workloads/tasks/v2") / f"{kind}.jsonl") for kind in
               ("short_qa", "long_context", "long_generation", "multistep")]
    mixed = workloads / f"{PREFIX}_mixed.jsonl"
    with mixed.open("w", encoding="utf-8", newline="\n") as output:
        for index in (-4, -3, -2, -1):
            for source in sources:
                output.write(json.dumps(source[index], ensure_ascii=False) + "\n")
    replay(f"{PREFIX}_mixed", mixed, "mixed", 2, 2, POLICIES)

    run_rows, type_rows = [], []
    for name, stage in planned:
        row, types = report_run(raw / name)
        summary = json.loads((raw / name / "summary.json").read_text(encoding="utf-8"))
        run_rows.append({"stage": stage, **row, **summary.get("adaptive", {})})
        type_rows.extend({"stage": stage, **entry} for entry in types)
    write_csv(out / "runs.csv", run_rows)
    write_csv(out / "types.csv", type_rows)
    print(f"Completed {len(run_rows)} runs; final tables in {out}", flush=True)


if __name__ == "__main__":
    main()
