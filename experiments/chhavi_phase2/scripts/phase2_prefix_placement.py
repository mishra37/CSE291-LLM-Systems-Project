"""Compare first-free and gain-minus-loss placement on matched workloads."""
import argparse
import json
import random
from pathlib import Path

from scripts.phase1_fifo import plan, run, sha256
from scripts.phase2_concurrency import POLICIES, report, workloads
from workloads import generate
from workloads.build_phase1_sweeps import base_task, estimate


def shared_workload():
    documents = [generate.text(random.Random(712 + i), size)
                 for i, size in enumerate((450, 750, 1050, 1500))]
    tasks = []
    for index in range(20):
        group = (index + index // 4) % len(documents)
        task = base_task("multistep", index)
        first = task["steps"][0]
        first["user"] = f"Document:\n{documents[group]}\n\n{first['user']}"
        task["prefix_group"] = f"document_{group}"
        task["est_peak_context"] = estimate(task)
        tasks.append(task)
    return tasks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/phase2_prefix_placement"))
    parser.add_argument("--k", nargs="+", type=int, default=[4, 16])
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = args.out
    manifest = {"server_slots": 16, "total_context": 65536, "slot_context": 4096,
                "cache_ram_mib": 0, "k": args.k, "repeats": args.repeats,
                "scenarios": {}, "runs": {}}
    mixed, *_ = workloads()["mixed_burst"]
    settings = []
    for workload, records in (("shared", shared_workload()), ("mixed", mixed)):
        path = root / "workloads" / f"{workload}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        content = "".join(json.dumps(task, ensure_ascii=False) + "\n" for task in records).encode("utf-8")
        if path.exists() and path.read_bytes() != content:
            raise ValueError(f"Existing workload differs: {path}")
        path.write_bytes(content)
        for placement in ("first_free", "score", "native"):
            scenario = f"{workload}_{placement}"
            prefix = f"prefix_{scenario}"
            policies = ("fifo_request",) if placement == "native" else POLICIES
            manifest["runs"][scenario] = [name for name, *_ in plan(prefix, args.k, args.repeats, policies)]
            manifest["scenarios"][scenario] = {
                "workload_sha256": sha256(path), "tasks": len(records), "arrival": "batch",
                "placement": placement, "tool_delay_s": 2,
            }
            settings.append(argparse.Namespace(
                prefix=prefix, workload=str(path), k=args.k, repeats=args.repeats, np=16, ctx=65536,
                policies=policies, cache_ram=0, arrival="batch", rate=1, tool_delay=2,
                prefix_placement=None if placement == "native" else placement,
                port=args.port, sample_ms=100, out_dir=str(root / "raw"), log_dir=str(root / "server_logs"),
                model="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf", llama_root="~/llmsys/llama.cpp",
                dry_run=args.dry_run))
    path = root / "manifest.json"
    if path.exists() and json.loads(path.read_text(encoding="utf-8")) != manifest:
        raise ValueError(f"Existing experiment manifest differs: {path}")
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    try:
        for config in settings:
            names = manifest["runs"][config.prefix.removeprefix("prefix_")]
            if not all((root / "raw" / name / "deployment.json").is_file() for name in names):
                run(config)
    finally:
        if not args.dry_run:
            print(f"{report(root, manifest)} runs reported under {root}", flush=True)


if __name__ == "__main__":
    main()
