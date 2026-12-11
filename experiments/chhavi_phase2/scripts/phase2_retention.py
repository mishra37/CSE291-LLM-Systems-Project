"""Run a crossed, reproducible pilot of adaptive slot retention."""
import argparse
import json
from itertools import product
from pathlib import Path

from scripts.phase1_fifo import run
from workloads.build_phase1_sweeps import CONTEXT_LEVELS, N_TASKS, build


def prepare(records, rate, delay, offset, count, path):
    selected = records[offset:offset + count]
    for index, task in enumerate(selected):
        task["arrival_s"] = index / rate
        for step in task["steps"][1:]:
            step["tool_delay_s"] = delay
    payload = "".join(json.dumps(task, ensure_ascii=False) + "\n" for task in selected)
    if path.exists():
        if path.read_text(encoding="utf-8") != payload:
            raise ValueError(f"Workload already exists with different contents: {path}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as output:
            output.write(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--contexts", nargs="+", type=int, choices=CONTEXT_LEVELS, default=[500, 2500])
    parser.add_argument("--delays", nargs="+", type=float, default=[0.25, 8])
    parser.add_argument("--rates", nargs="+", type=float, default=[0.1, 2])
    parser.add_argument("--split", choices=["dev", "heldout"], default="dev")
    parser.add_argument("--tasks", type=int, default=12)
    parser.add_argument("--k", nargs="+", type=int, default=[2, 4])
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--np", type=int, default=4)
    parser.add_argument("--ctx", type=int, default=16384)
    parser.add_argument("--cache-ram", type=int, default=0)
    parser.add_argument("--ram-hit-rate", type=float, default=0)
    parser.add_argument("--policies", nargs="+", choices=["fifo_request", "fifo_task", "adaptive"],
                        default=["fifo_request", "fifo_task", "adaptive"])
    parser.add_argument("--sample-ms", type=int, default=100)
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--out-dir", default="results/raw")
    parser.add_argument("--workload-dir", type=Path, default=Path("workloads/generated"))
    parser.add_argument("--log-dir", default="results/server_logs")
    parser.add_argument("--llama-root", default="~/llmsys/llama.cpp")
    parser.add_argument("--model", default="~/llmsys/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not args.prefix or not args.prefix.replace("-", "_").replace("_", "").isalnum():
        parser.error("Prefix must contain only letters, numbers, hyphens and underscores")
    if not 1 <= args.tasks <= N_TASKS // 2:
        parser.error(f"--tasks must be between 1 and {N_TASKS // 2}")
    if any(not 0 < rate < float("inf") for rate in args.rates):
        parser.error("Arrival rates must be positive and finite")
    if any(not 0 <= delay < float("inf") for delay in args.delays):
        parser.error("Tool delays must be finite and nonnegative")
    if any(len(set(levels)) != len(levels) for levels in (args.contexts, args.delays, args.rates)):
        parser.error("Factor levels must be unique")
    source = build()
    offset = 0 if args.split == "dev" else N_TASKS // 2
    for context, delay, rate in product(args.contexts, args.delays, args.rates):
        label = lambda value: str(value).replace(".", "p").replace("+", "")
        prefix = f"{args.prefix}_{args.split}_c{context}_d{label(delay)}_a{label(rate)}"
        workload = args.workload_dir / f"{prefix}.jsonl"
        prepare(source[f"phase1_context_{context}"], rate, delay, offset, args.tasks, workload)
        settings = vars(args) | {"prefix": prefix, "workload": str(workload),
                                 "arrival": "steady", "rate": rate, "tool_delay": delay}
        run(argparse.Namespace(**settings))


if __name__ == "__main__":
    main()
