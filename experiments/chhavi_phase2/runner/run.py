"""Replay a workload against llama-server through a scheduler and record measurements.

Run on the GPU node from the repo root, with llama-server already running (NP >= K):
  python -m runner.run --workload workloads/generated/mixed.jsonl --sched fifo_request -k 4 --name mixed_k4

Writes results/raw/<name>/:
  config.json   run args, server props, workload meta, git commit
  requests.csv  one row per model call (queueing, TTFT, latency, prompt/cached/generated tokens, slot)
  tasks.csv     one row per agent task (completion time split into queue / model / tool time)
  memory.csv    GPU memory + utilization and llama-server RSS, sampled every --sample-ms
  metrics.csv   llama-server /metrics, polled every second
  summary.json  headline numbers (also printed)
"""
import argparse
import asyncio
import csv
import json
import socket
import subprocess
import threading
import time
from pathlib import Path

import numpy as np

from runner.llama_client import LlamaClient, chatml
from scheduler.adaptive import AdaptiveScheduler
from scheduler.final_step import FinalStepScheduler
from scheduler.memaware import MemoryAwareScheduler
from scheduler.prefix import PrefixPlacement
from scheduler.fifo import SCHEDULERS as FIFO_SCHEDULERS
from runner.fixed import load_tasks, evaluate

SCHEDULERS = {**FIFO_SCHEDULERS, AdaptiveScheduler.name: AdaptiveScheduler}
SCHEDULERS["adaptive_resume"] = AdaptiveScheduler
SCHEDULERS.update({cls.name: cls for cls in (MemoryAwareScheduler, FinalStepScheduler)})


class MemorySampler(threading.Thread):
    """Samples GPU memory/util (NVML) and llama-server host RSS in a background thread."""

    def __init__(self, clock, period_s):
        super().__init__(daemon=True)
        self.clock, self.period_s = clock, period_s
        self.rows, self.done = [], threading.Event()

    def run(self):
        try:
            import psutil
            import pynvml
            pynvml.nvmlInit()
            gpu = pynvml.nvmlDeviceGetHandleByIndex(0)
        except Exception as e:  # no GPU (e.g. local testing): skip sampling
            print(f"[memory] sampling disabled: {e}")
            return
        server = next((p for p in psutil.process_iter(["name"]) if p.info["name"] == "llama-server"), None)

        def gpu_reading(read):  # MIG slices (DataHub) refuse memory/util queries: record None
            try:
                return read()
            except Exception:
                return None

        while not self.done.is_set():
            mem = gpu_reading(lambda: round(pynvml.nvmlDeviceGetMemoryInfo(gpu).used / 2**20, 1))
            util = gpu_reading(lambda: pynvml.nvmlDeviceGetUtilizationRates(gpu).gpu)
            self.rows.append({
                "t": round(self.clock(), 3),
                "gpu_mem_mb": mem,
                "gpu_util": util,
                "server_rss_mb": round(server.memory_info().rss / 2**20, 1) if server else None,
            })
            self.done.wait(self.period_s)


async def poll_metrics(client, clock, rows, stop):
    while not stop.is_set():
        try:
            rows.append({"t": round(clock(), 3), **await client.metrics()})
        except Exception:
            pass
        await asyncio.sleep(1.0)


async def run_task(task, sched, clock, req_rows, task_rows, predictions=None, responses=None, tools=None):
    predictions = predictions if predictions is not None else []
    responses = responses if responses is not None else []
    tools = tools if tools is not None else []
    task_responses = []
    error = ""
    await asyncio.sleep(max(0.0, task["arrival_s"] - clock()))
    t_arrive = clock()
    status, tool_s, messages = "ok", 0.0, []
    async with sched.task(task) as ticket:
        t_admit = clock()
        tool_wait = getattr(sched, "tool_wait", None)
        for i, step in enumerate(task["steps"]):
            user = step["user"]
            tool = step.get("tool_before")
            t_tool = clock()
            if i and tool_wait is not None:
                tool_wait(ticket, step["tool_delay_s"])
            try:
                if step["tool_delay_s"] > 0:
                    await asyncio.sleep(step["tool_delay_s"])
                if tool:
                    result = task["fixtures"][tool["fixture_key"]]
                    user = f"[tool:{tool['name']}] " + json.dumps(result, separators=(",", ":")) + "\n\n" + user
                    tools.append({"task_id": task["task_id"], "before_step": i,
                                  "name": tool["name"], "arguments": tool["arguments"],
                                  "result": result, "t_start": t_tool, "t_done": clock(), "status": "ok"})
            except Exception as exc:
                status, error = "tool_error", str(exc)
                tools.append({"task_id": task["task_id"], "before_step": i, "status": status,
                              "error": error, "t_start": t_tool, "t_done": clock()})
                break
            finally:
                if tool or step["tool_delay_s"] > 0:
                    tool_s += clock() - t_tool
            messages.append(("user", user))
            generation = {k: step.get(k, task.get("generation", {}).get(k, default))
                          for k, default in (("ignore_eos", True), ("temperature", 0.0))}
            req = {"prompt": chatml(task["system"], messages), "max_tokens": step["max_tokens"],
                   "generation": generation, "task_id": task["task_id"], "step": i,
                   "n_steps": len(task["steps"])}
            res = await sched.request(req, ticket)
            task_responses.append(res)
            responses.append({"task_id": task["task_id"], "step": i, "prompt": req["prompt"],
                              "max_tokens": req["max_tokens"], "generation": req["generation"], **res})
            final, timings = res["final"], res["final"].get("timings", {})
            gen = timings.get("predicted_n", final.get("tokens_predicted", 0))
            req_rows.append({
                "task_id": task["task_id"], "type": task["type"], "step": i, "n_steps": len(task["steps"]),
                "prefix_group": task["prefix_group"], "status": res["status"], "error": res["error"],
                "t_enqueue": round(req["t_enqueue"], 4), "t_dispatch": round(req["t_dispatch"], 4),
                "t_first_token": round(res["t_first_token"], 4) if res["t_first_token"] else None,
                "t_done": round(res["t_done"], 4),
                "queue_s": round(req["t_dispatch"] - req["t_enqueue"], 4),
                "released_resume": req.get("released_resume", False),
                "placement_tokenize_s": req.get("placement_tokenize_s"),
                "ttft_s": round(res["t_first_token"] - req["t_dispatch"], 4) if res["t_first_token"] else None,
                "latency_s": round(res["t_done"] - req["t_enqueue"], 4),
                "prompt_tokens": timings.get("prompt_n"),   # prompt tokens actually computed
                "cached_tokens": timings.get("cache_n"),    # prompt tokens reused from KV cache
                "gen_tokens": gen, "max_tokens": step["max_tokens"], "ignore_eos": generation["ignore_eos"],
                "prefill_ms": timings.get("prompt_ms"), "decode_ms": timings.get("predicted_ms"),
                "slot": final.get("id_slot"), "truncated": final.get("truncated"),
                "stop_type": final.get("stop_type"),
            })
            if res["status"] != "ok":
                status, error = res["status"], res["error"]
                break
            messages.append(("assistant", res["text"]))
    t_done = clock()
    mine = [r for r in req_rows if r["task_id"] == task["task_id"]]
    task_rows.append({
        "task_id": task["task_id"], "type": task["type"], "n_steps": len(task["steps"]),
        "steps_done": sum(r["status"] == "ok" for r in mine), "status": status,
        "arrival_s": task["arrival_s"], "t_arrive": round(t_arrive, 4), "t_done": round(t_done, 4),
        "latency_s": round(t_done - t_arrive, 4),
        "admit_wait_s": round(t_admit - t_arrive, 4),
        "queue_s": round(t_admit - t_arrive + sum(r["queue_s"] for r in mine), 4),
        "tool_s": round(tool_s, 4),
        "model_s": round(sum(r["t_done"] - r["t_dispatch"] for r in mine), 4),
        "gen_tokens": sum(r["gen_tokens"] or 0 for r in mine),
        "est_peak_context": task["est_peak_context"],
    })
    predictions.append({"task_id": task["task_id"], "status": status, "error": error,
                        "steps_done": sum(r["status"] == "ok" for r in mine),
                        "response_complete": bool(task_responses) and all(r.get("response_complete", False) for r in task_responses),
                        "truncated": any(r["final"].get("truncated", False) for r in task_responses),
                        "text": task_responses[-1]["text"] if task_responses else ""})



def pct(xs, q):
    return round(float(np.percentile(xs, q)), 3) if len(xs) else None


def summarize(req_rows, task_rows, mem_rows, makespan):
    ok = [t for t in task_rows if t["status"] == "ok"]
    lat = [t["latency_s"] for t in ok]
    ok_req = [r for r in req_rows if r["status"] == "ok"]
    prompt = sum(r["prompt_tokens"] or 0 for r in ok_req)
    cached = sum(r["cached_tokens"] or 0 for r in ok_req)
    by_type = {}
    for kind in sorted({t["type"] for t in task_rows}):
        ts = [t for t in task_rows if t["type"] == kind]
        l = [t["latency_s"] for t in ts if t["status"] == "ok"]
        by_type[kind] = {"n": len(ts), "completed": len(l), "p50_s": pct(l, 50), "p95_s": pct(l, 95),
                         "queue_p50_s": pct([t["queue_s"] for t in ts], 50)}
    failures = {}
    for t in task_rows:
        if t["status"] != "ok":
            failures[t["status"]] = failures.get(t["status"], 0) + 1
    return {
        "tasks": len(task_rows), "completed": len(ok), "failed": failures,
        "failure_rate": round(1 - len(ok) / max(1, len(task_rows)), 4),
        "task_latency_s": {"p50": pct(lat, 50), "p95": pct(lat, 95), "p99": pct(lat, 99)},
        "request_queue_s": {"p50": pct([r["queue_s"] for r in req_rows], 50),
                            "p95": pct([r["queue_s"] for r in req_rows], 95)},
        "ttft_s": {"p50": pct([r["ttft_s"] for r in ok_req if r["ttft_s"] is not None], 50),
                   "p95": pct([r["ttft_s"] for r in ok_req if r["ttft_s"] is not None], 95)},
        "makespan_s": round(makespan, 2),
        "throughput_tasks_per_s": round(len(ok) / makespan, 4) if makespan else None,
        "throughput_gen_tok_per_s": round(sum(r["gen_tokens"] or 0 for r in ok_req) / makespan, 2) if makespan else None,
        "prefix_cache_hit_ratio": round(cached / max(1, prompt + cached), 4),
        "short_outputs": sum((r["gen_tokens"] or 0) < r["max_tokens"] for r in ok_req if r["ignore_eos"]),
        "peak_gpu_mem_mb": max((m["gpu_mem_mb"] for m in mem_rows if m["gpu_mem_mb"] is not None), default=None),
        "peak_server_rss_mb": max((m["server_rss_mb"] or 0 for m in mem_rows), default=None),
        "by_type": by_type,
    }


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def write_csv(path, rows):
    if not rows:
        return
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


async def main(args):
    if args.k < 1 or args.rate <= 0 or args.sample_ms <= 0 or (args.max_tasks is not None and args.max_tasks < 1) or (args.tool_delay is not None and args.tool_delay < 0):
        raise ValueError("K, rate, sample period and task limit must be positive; tool delay must be nonnegative")
    ram_hit_rate = getattr(args, "ram_hit_rate", 0)
    adaptive = args.sched in ("adaptive", "adaptive_resume")
    fresh_wait_s = getattr(args, "fresh_wait_s", None)
    if (args.sched == "adaptive_resume") != (fresh_wait_s is not None):
        raise ValueError("--fresh-wait-s is required for adaptive_resume only")
    if not 0 <= ram_hit_rate <= 1 or (ram_hit_rate and not adaptive):
        raise ValueError("RAM hit rate must be between 0 and 1 and applies only to adaptive")
    tasks, records = load_tasks(args.workload, args.arrival, args.rate, args.tool_delay, args.max_tasks)
    out = Path(args.out_dir) / args.name
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"Output directory is not empty: {out}. Choose a new run name.")
    out.mkdir(parents=True, exist_ok=True)
    write_jsonl(out / "offered_tasks.jsonl", records)
    write_jsonl(out / "schedule.jsonl", [{"task_id": t["task_id"], "arrival_s": t["arrival_s"],
                 "tool_delays_s": [step["tool_delay_s"] for step in t["steps"]]} for t in tasks])

    async with LlamaClient(args.url, args.req_timeout) as client:
        props = await client.props()
        n_slots = props.get("total_slots")
        if n_slots is not None and n_slots < args.k:
            raise ValueError(f"Server slots {n_slots} must be >= K={args.k}")
        if not args.no_warmup:
            await client.complete(chatml("warmup", [("user", "hi")]), 8)

        placement = None
        placement_mode = getattr(args, "prefix_placement", None)
        tokenization_start = time.monotonic()
        if placement_mode:
            initial_tokens = {}
            for task in tasks:
                first = task["steps"][0]
                if first.get("tool_before"):
                    raise ValueError("Prefix placement needs the first prompt before admission")
                prompt = chatml(task["system"], [("user", first["user"])])
                initial_tokens[task["task_id"]] = await client.tokenize(prompt)
            placement = PrefixPlacement(placement_mode, initial_tokens)
        placement_preparation_s = time.monotonic() - tokenization_start
        t0 = time.monotonic()
        clock = lambda: time.monotonic() - t0
        options = {"ram_hit_rate": ram_hit_rate, "fresh_wait_s": fresh_wait_s} if adaptive else {}
        if args.sched in ("memaware", "memaware_final"):
            slot_ctx = props.get("default_generation_settings", {}).get("n_ctx")
            cache_ram_mib = getattr(args, "cache_ram_mib", 0)
            if cache_ram_mib <= 0 or placement:
                raise ValueError("RAM-budget admission requires host cache and native placement")
            options.update(cache_ram_mib=cache_ram_mib,
                           gpu_kv_tokens=slot_ctx * n_slots if slot_ctx and n_slots else None)
        if placement:
            options["placement"] = placement
        sched = SCHEDULERS[args.sched](args.k, client, clock, **options)
        await sched.start()
        sampler = MemorySampler(clock, args.sample_ms / 1000)
        sampler.start()
        metric_rows, stop = [], asyncio.Event()
        poller = asyncio.ensure_future(poll_metrics(client, clock, metric_rows, stop))

        req_rows, task_rows = [], []
        predictions, responses, tool_rows = [], [], []
        try:
            await asyncio.gather(*(run_task(t, sched, clock, req_rows, task_rows, predictions, responses, tool_rows) for t in tasks))
        finally:
            stop.set()
            await poller
            await sched.stop()
            sampler.done.set()
            sampler.join()
        makespan = max((t["t_done"] for t in task_rows), default=clock())


    meta_path = Path(args.workload).with_suffix(".meta.json")
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    config = {
        "args": vars(args), "host": socket.gethostname(), "git_commit": commit,
        "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "server": {"total_slots": n_slots, "model_path": props.get("model_path"),
                   "n_ctx": props.get("default_generation_settings", {}).get("n_ctx")},
        "workload_meta": json.loads(meta_path.read_text()) if meta_path.exists() else None,
    }
    write_jsonl(out / "predictions.jsonl", predictions)
    write_jsonl(out / "responses.jsonl", responses)
    responses_by_task = {}
    for response in responses:
        responses_by_task.setdefault(response["task_id"], []).append(response)
    write_jsonl(out / "outputs.jsonl", [
        {"task_id": p["task_id"], "type": next(t["type"] for t in tasks if t["task_id"] == p["task_id"]),
         "status": p["status"], "steps_done": p["steps_done"],
         "response_complete": p["response_complete"], "truncated": p["truncated"],
         "stop_type": responses_by_task[p["task_id"]][-1]["final"].get("stop_type") if responses_by_task.get(p["task_id"]) else None,
         "text": p["text"], "step_texts": [r["text"] for r in responses_by_task.get(p["task_id"], [])]}
        for p in predictions])
    write_jsonl(out / "tools.jsonl", tool_rows)
    quality = evaluate(records, predictions)
    write_jsonl(out / "quality.jsonl", quality)
    summary = summarize(req_rows, task_rows, sampler.rows, makespan)
    if isinstance(sched, MemoryAwareScheduler):
        write_csv(out / "admissions.csv", sched.decisions)
        summary["admission"] = sched.stats()
    if isinstance(sched, FinalStepScheduler):
        write_jsonl(out / "priority.jsonl", sched.priority_events)
        summary["final_step_priority"] = {
            "priority_dispatches": sum(event["event"] == "priority_dispatch" for event in sched.priority_events),
            "priority_releases_with_waiters": sum(event["event"] == "budget_release" and event["waiting_agents"] > 0
                                                   for event in sched.priority_events),
        }
    if placement:
        write_jsonl(out / "placement.jsonl", placement.events)
        summary["prefix_placement"] = {
            "placement_mode": placement.mode, "placement_preparation_s": placement_preparation_s,
            "placement_decision_p95_us": pct([event["decision_us"] for event in placement.events], 95),
            "placement_decisions": len(placement.events),
            "placement_predicted_gain": sum(event["gain"] for event in placement.events),
            "placement_predicted_loss": sum(event["loss"] for event in placement.events),
        }
    if adaptive:
        write_jsonl(out / "decisions.jsonl", sched.events)
        decisions = [event for event in sched.events if "decision_us" in event]
        summary["adaptive"] = {
            "release": sum(event["event"] == "release" for event in decisions),
            "keep": sum(event["event"] == "keep" for event in decisions),
            "decision_p95_us": pct([event["decision_us"] for event in decisions], 95),
        }
    summary["quality"] = {"offered": len(quality), "correct": sum(r["correct"] is True for r in quality),
                          "pending_judgment": sum(r["correct"] is None for r in quality)}
    (out / "config.json").write_text(json.dumps(config, indent=2))
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    write_csv(out / "requests.csv", sorted(req_rows, key=lambda r: r["t_enqueue"]))
    write_csv(out / "tasks.csv", sorted(task_rows, key=lambda r: r["t_arrive"]))
    write_csv(out / "memory.csv", sampler.rows)
    write_csv(out / "metrics.csv", metric_rows)
    print(json.dumps(summary, indent=2))
    print(f"results in {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workload", required=True)
    ap.add_argument("--arrival", choices=["batch", "steady"], default="batch", help="Fixed tasks only; preserves synthetic schedules")
    ap.add_argument("--rate", type=float, default=1.0, help="Fixed steady arrivals, tasks/s")
    ap.add_argument("--tool-delay", type=float, help="Override fixed-tool delay in seconds")
    ap.add_argument("--name", required=True, help="run name (output subdirectory)")
    ap.add_argument("--sched", choices=sorted(SCHEDULERS), default="fifo_request")
    ap.add_argument("--ram-hit-rate", type=float, default=0,
                    help="Adaptive only: probability of host reuse once a GPU prefix is overwritten")
    ap.add_argument("--fresh-wait-s", type=float, help="Age at which a fresh queued request takes priority")
    ap.add_argument("--prefix-placement", choices=["first_free", "score"])
    ap.add_argument("--cache-ram-mib", type=int, default=0, help="Host RAM budget for admission policies")
    ap.add_argument("-k", type=int, default=4, help="fixed concurrency")
    ap.add_argument("--url", default="http://127.0.0.1:8080")
    ap.add_argument("--server-args", default="", help="llama-server flags used for this run (recorded only)")
    ap.add_argument("--req-timeout", type=float, default=300)
    ap.add_argument("--max-tasks", type=int, help="only replay the first N tasks (pilots)")
    ap.add_argument("--sample-ms", type=int, default=100)
    ap.add_argument("--no-warmup", action="store_true")
    ap.add_argument("--out-dir", default="results/raw")
    asyncio.run(main(ap.parse_args()))
