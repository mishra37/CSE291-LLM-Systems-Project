"""Compare RAM-budget FIFO with bounded priority for ready final steps."""
import argparse
import json
from pathlib import Path

from scripts.phase1_fifo import plan, run, sha256
from scripts.phase2_concurrency import report, workloads
from workloads.build_phase1_sweeps import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/phase2_final_step"))
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--repeats", type=int, default=2)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--contention-check", action="store_true",
                        help="Stage long single-step calls while admitted agents are returning")
    args = parser.parse_args()
    root = args.out
    if args.contention_check and root == Path("results/phase2_final_step"):
        root = Path("results/phase2_final_step_contention")
    policies = ("memaware", "memaware_final")
    synthetic = build()
    scenarios = {
        "long_agent_burst": synthetic["phase1_context_2500"][:20],
        "mixed_burst": workloads()["mixed_burst"][0],
    }
    if args.contention_check:
        agents = synthetic["phase1_context_2500"][:10]
        output_tasks = synthetic["phase1_output_512"][:16]
        for index, task in enumerate(agents):
            task["steps"][1]["tool_delay_s"] = 0.2 if index < 3 else 2
        for index, task in enumerate(output_tasks):
            task["arrival_s"] = (1.5, 4.5, 8, 12)[index // 4]
        scenarios = {"staggered_decode_contention": agents + output_tasks}
    manifest = {"server_slots": 4, "total_context": 16384, "cache_ram_mib": 1024,
                "k": [4], "repeats": args.repeats, "priority_streak_limit": 2,
                "runs": {}, "scenarios": {}}
    configs = []
    for scenario, tasks in scenarios.items():
        path = root / "workloads" / f"{scenario}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        data = "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks).encode("utf-8")
        if path.exists() and path.read_bytes() != data:
            raise ValueError(f"Existing workload differs: {path}")
        path.write_bytes(data)
        prefix = f"final_step_{scenario}"
        names = [name for name, *_ in plan(prefix, [4], args.repeats, policies)]
        manifest["runs"][scenario] = names
        manifest["scenarios"][scenario] = {
            "tasks": len(tasks), "workload_sha256": sha256(path),
            "arrival": "embedded_schedule" if args.contention_check else "batch",
            "tool_delay_s": None if args.contention_check else 2,
        }
        configs.append((names, argparse.Namespace(
            prefix=prefix, workload=str(path), k=[4], repeats=args.repeats, np=4, ctx=16384,
            cache_ram=1024, policies=policies, arrival="batch", rate=1, tool_delay=2, port=args.port,
            sample_ms=100, out_dir=str(root / "raw"), log_dir=str(root / "server_logs"),
            model="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf", llama_root="~/llmsys/llama.cpp",
            dry_run=args.dry_run)))
    manifest_path = root / "manifest.json"
    if manifest_path.exists() and json.loads(manifest_path.read_text(encoding="utf-8")) != manifest:
        raise ValueError(f"Existing experiment manifest differs: {manifest_path}")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    try:
        for names, config in configs:
            if not all((root / "raw" / name / "deployment.json").is_file() for name in names):
                run(config)
    finally:
        if not args.dry_run:
            print(f"{report(root, manifest)} runs reported under {root}", flush=True)


if __name__ == "__main__":
    main()
