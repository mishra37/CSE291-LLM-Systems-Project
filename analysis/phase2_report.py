"""Phase 2 final results: average repeats into tables and draw the report figures.

  python -m analysis.phase2_report [--out results/phase2_final]

Reads results/phase2_dev_f/summary.csv and results/phase2_eval_f/summary.csv (one row per run,
written by analysis.cache_pressure) plus each run's tasks.csv and summary.json, and writes:
  table.csv / table.md    mean, std, min, max over repeats per (workload, policy)
  fairness.csv            multistep-agent p50/p95 latency per (workload, policy)
  throughput.png          tasks/s per workload and policy (bars = mean, whiskers = min..max)
  p95.png                 p95 task latency, same layout
  dev_caps.png            development workload: fixed caps 6/10/16 vs memaware
"""
import argparse
import csv
import json
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

import numpy as np

POLICIES = ["fifo_request", "fifo_task", "fifo_capped", "memaware"]
LABELS = {"fifo_request": "Request FIFO", "fifo_task": "Task FIFO",
          "fifo_capped": "Fixed cap (tuned on dev)", "memaware": "memaware"}
COLORS = {"fifo_request": "#257de0", "fifo_task": "#f47230", "fifo_capped": "#00b894", "memaware": "#f2a600"}
WORKLOADS = [  # (key, label) in display order
    ("ctx500_cache1024", "Small context\n1 GB"), ("ctx500_cache2048", "Small context\n2 GB"),
    ("ctx1500_cache1024", "Medium context\n1 GB"), ("ctx1500_cache2048", "Medium context\n2 GB"),
    ("mix60_cache1024", "Mixed 60\n1 GB"), ("mix60_cache2048", "Mixed 60\n2 GB"),
    ("mix60r05_cache1024", "Light load\n1 GB"), ("mix60r05_cache2048", "Light load\n2 GB"),
]
RUN = re.compile(r"(?P<tag>fdev|f)_(?P<wl>\w+?_cache\d+)(?:_cap(?P<cap>\d+)|_capped)?_r(?P<rep>\d+)_k4_(?P<pol>\w+)$")
METRICS = ["throughput_tasks_s", "p50_s", "p95_s", "resume_recomputed_frac", "completed", "peak_server_rss_mb"]


def load(paths):
    groups = defaultdict(list)
    for path in paths:
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                m = RUN.match(row["run"])
                if not m:
                    continue
                pol = m["pol"] + (f"_{m['cap']}" if m["cap"] else "")
                groups[(m["tag"], m["wl"], pol)].append(row)
    return groups


def agg(rows, metric):
    xs = [float(r[metric]) for r in rows]
    return {"mean": st.mean(xs), "std": st.stdev(xs) if len(xs) > 1 else 0.0, "min": min(xs), "max": max(xs)}


def overhead_and_agents(raw, rows):
    """Admission-decision overhead and multistep-agent latency, from the per-run files."""
    over, p50, p95 = [], [], []
    for r in rows:
        d = raw / r["run"]
        s = json.loads((d / "summary.json").read_text()).get("scheduler")
        if s:
            over.append(s["decision_overhead_us_per_admission"])
        with open(d / "tasks.csv", newline="") as f:
            lat = [float(t["latency_s"]) for t in csv.DictReader(f) if t["type"] == "multistep"]
        if lat:
            p50.append(np.percentile(lat, 50))
            p95.append(np.percentile(lat, 95))
    return (st.mean(over) if over else None, st.mean(p50) if p50 else None, st.mean(p95) if p95 else None)


def write_tables(groups, raw, out):
    rows, fair = [], []
    for (tag, wl, pol), rs in sorted(groups.items()):
        row = {"set": "dev" if tag == "fdev" else "eval", "workload": wl, "policy": pol, "repeats": len(rs),
               "tasks": rs[0]["tasks"]}
        for m in METRICS:
            a = agg(rs, m)
            row.update({f"{m}_mean": round(a["mean"], 4), f"{m}_std": round(a["std"], 4),
                        f"{m}_min": round(a["min"], 4), f"{m}_max": round(a["max"], 4)})
        over, a50, a95 = overhead_and_agents(raw, rs)
        row["decision_overhead_us"] = round(over, 2) if over is not None else ""
        rows.append(row)
        fair.append({"workload": wl, "policy": pol, "agent_p50_s": round(a50, 1) if a50 else "",
                     "agent_p95_s": round(a95, 1) if a95 else ""})
    for name, data in (("table.csv", rows), ("fairness.csv", fair)):
        with open(out / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
    lines = ["| Set | Workload | Policy | Tasks/s (mean ± sd) | p95 s | Recomputed | Completed | Peak RSS MB |",
             "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['set']} | {r['workload']} | {r['policy']} | {r['throughput_tasks_s_mean']:.3f} ± "
                     f"{r['throughput_tasks_s_std']:.3f} | {r['p95_s_mean']:.1f} | {r['resume_recomputed_frac_mean']:.2f} | "
                     f"{r['completed_min']:.0f}/{r['tasks']} | {r['peak_server_rss_mb_mean']:.0f} |")
    (out / "table.md").write_text("\n".join(lines) + "\n")
    return rows


def style(ax, ylabel):
    ax.set_ylabel(ylabel, color="#666666")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    ax.tick_params(colors="#666666")
    ax.yaxis.grid(True, color="#e6e6e6", linewidth=0.8)
    ax.set_axisbelow(True)


def grouped_bars(groups, metric, ylabel, title, path):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(11, 4.2), dpi=150)
    n, width = len(POLICIES), 0.19
    x = np.arange(len(WORKLOADS))
    for i, pol in enumerate(POLICIES):
        means, lo, hi = [], [], []
        for wl, _ in WORKLOADS:
            a = agg(groups[("f", wl, pol)], metric)
            means.append(a["mean"]); lo.append(a["mean"] - a["min"]); hi.append(a["max"] - a["mean"])
        pos = x + (i - (n - 1) / 2) * width
        ax.bar(pos, means, width - 0.02, color=COLORS[pol], label=LABELS[pol], edgecolor="white", linewidth=1)
        ax.errorbar(pos, means, yerr=[lo, hi], fmt="none", ecolor="#444444", elinewidth=0.8, capsize=2)
    ax.set_xticks(x, [label for _, label in WORKLOADS], fontsize=8.5)
    style(ax, ylabel)
    ax.set_title(title, loc="left", fontsize=11, color="#191919", pad=26)
    ax.legend(ncol=4, frameon=False, fontsize=8.5, loc="lower left", bbox_to_anchor=(0, 1.0), borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def dev_caps(groups, path):
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), dpi=150, sharey=True)
    bars = [("fifo_request", "Request\nFIFO"), ("fifo_task", "Task\nFIFO"), ("fifo_capped_6", "Cap 6"),
            ("fifo_capped_10", "Cap 10"), ("fifo_capped_16", "Cap 16"), ("memaware", "memaware")]
    for ax, cache in zip(axes, ("1024", "2048")):
        wl = f"ctx2500_cache{cache}"
        for i, (pol, label) in enumerate(bars):
            a = agg(groups[("fdev", wl, pol)], "throughput_tasks_s")
            color = COLORS[pol.rsplit("_", 1)[0] if pol.startswith("fifo_capped") else pol]
            ax.bar(i, a["mean"], 0.7, color=color, edgecolor="white", linewidth=1)
            ax.errorbar(i, a["mean"], yerr=[[a["mean"] - a["min"]], [a["max"] - a["mean"]]],
                        fmt="none", ecolor="#444444", elinewidth=0.8, capsize=2)
            ax.text(i, a["max"] + 0.008, f"{a['mean']:.2f}", ha="center", fontsize=8, color="#191919")
        ax.set_xticks(range(len(bars)), [b for _, b in bars], fontsize=8)
        ax.set_title(f"Large context (development), {int(cache) // 1024} GB RAM cache", loc="left", fontsize=10, color="#191919")
        style(ax, "Completed tasks / s" if cache == "1024" else "")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=Path("results/phase2_final"))
    ap.add_argument("--raw", type=Path, default=Path("results/raw"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    groups = load([Path("results/phase2_dev_f/summary.csv"), Path("results/phase2_eval_f/summary.csv")])
    rows = write_tables(groups, args.raw, args.out)
    grouped_bars(groups, "throughput_tasks_s", "Completed tasks / s",
                 "Throughput on evaluation workloads (L4, mean of 3 runs; whiskers = min–max)",
                 args.out / "throughput.png")
    grouped_bars(groups, "p95_s", "p95 task latency (s)",
                 "Tail latency on evaluation workloads (lower is better)", args.out / "p95.png")
    dev_caps(groups, args.out / "dev_caps.png")
    print(f"{len(rows)} (workload, policy) cells -> {args.out}")


if __name__ == "__main__":
    main()
