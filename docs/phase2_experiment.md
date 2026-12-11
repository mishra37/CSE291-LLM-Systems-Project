# Adaptive slot-retention experiment

The policy keeps a model slot across a configured tool delay while capacity is
available. Under contention it scores each tool-wait reservation by the expected
extra KV recovery time and compares the lowest score to the earliest remaining
tool wait. The earliest return is a reconsideration horizon. A returning owner
can continue in its reserved slot, so a return can leave the ready queue waiting.
Released agents join the FIFO queue on their next step. New tasks use the first
free managed slot. Prefix-aware placement and resume priority for released agents
are separate experiments.

The estimated prefix length is the previous call's computed and cached prompt
tokens plus generated tokens. The policy interpolates the single-slot L4
measurements, with a configurable probability of a host RAM hit following an
overwrite. The cache-off pilot uses zero. Configured tool delays are available
to the policy in this pilot. Inference completion times and future arrivals are
unknown.

## Run the pilot

From the repository root on the GPU host, preview the crossed short/long context,
short/long tool delay, and steady-arrival-rate matrix:

```bash
PY=~/llmsys/venv/bin/python
$PY -m scripts.phase2_retention --prefix retention --dry-run
```

To run one small cell with a fresh server and the same warm-up for each policy:

```bash
$PY -m scripts.phase2_retention --prefix retention_pilot --contexts 500 \
    --delays 2 --rates 2 --tasks 6 --k 2 --repeats 1 --port 18081
$PY -m analysis.phase1_report --prefix retention_pilot_dev_c500_d2p0_a2p0 \
    --policies fifo_request fifo_task adaptive --out results/retention_pilot_report
```

Run on a GPU dedicated to this test for interpretable device memory samples.
Verify light and backlogged conditions from actual queue waits under each workload.
The generated synthetic workloads preserve task content across paired conditions
and provide mechanics and performance checks. They have no correctness references.
Adaptive runs write `decisions.jsonl` with the candidates, estimated costs,
chosen slot, decision time, and returning requests' observed token counts.
`same_slot_owner` is scheduler evidence of possible GPU reuse. A cached-token
count by itself cannot distinguish GPU from host cache. Keep the per-run server
logs when calibrating a host hit rate.

## Required comparisons

1. On development workloads, sweep both fixed FIFO policies at `K=1,2,4`
   and select the best eligible fixed configuration by completed tasks per
   second across the development conditions. Check completion, failures,
   quality, and tail latency before locking the choice. Record the selection
   and use that fixed configuration on held-out workloads.
2. On held-out workloads, compare adaptive retention with ordinary Request FIFO,
   Task FIFO, and the selected fixed configuration. Replay the same offered
   tasks and arrival trace within each condition. Include interleaved mixed
   workloads with scored QA and agent answers, writing review, and a condition
   where retention is expected to offer little benefit.
3. In the cache-enabled experiment, include **Request FIFO with a simple fixed
   host RAM cache budget**. Use the same nonzero `--cache-ram` budget for the
   adaptive policy, pass a `--ram-hit-rate` calibrated on separate development
   runs, and retain the cache-off FIFO runs as a reference. The fixed-budget
   pair tests whether adaptive retention helps beyond enabling host reuse.

Request FIFO uses llama.cpp's automatic slot choice. Adaptive uses explicit
slot assignment, like Task FIFO. Interpret the first policy comparisons as
end-to-end comparisons. To attribute gains solely to retention, add a comparison
using identical explicit slot assignment and always releasing on tool waits.

Report completed tasks, p50/p95, throughput, failures and truncation, memory,
generated lengths, correctness, per-family queue tails, and decision overhead.
Changing scheduler occupancy with `NP` and `CTX` fixed leaves the preallocated
GPU KV capacity fixed. Claims about memory pressure need a separate controlled
budget comparison.

## Full retention run

On the existing L4 deployment, start the development stage, then run the
coordinator. The coordinator waits for all development artifacts before using
them to lock the concurrency and starting any held-out runs.

```bash
PY=~/llmsys/venv/bin/python
$PY -m scripts.phase2_retention --prefix retention_full --rates 2 --tasks 6 \
    --k 1 2 4 --policies fifo_request fifo_task --port 18080
$PY -m scripts.phase2_full --port 18080
```

- Development has 24 runs across both FIFOs, three concurrency limits, two
  nominal context sizes (500 and 2,500), and two waits (0.25 and 8 seconds).
  Select by completion count, then by aggregate completed tasks per second.
- The held-out matrix has 48 runs across the two contexts, two waits, two
  arrival rates (0.1 and 2 tasks/s), three policies, and two repeats. Each run
  offers six synthetic tasks drawn from a disjoint task subset.
- One development calibration and eight held-out cache-enabled runs use a
  fixed 512 MiB host-cache budget. The held-out cache comparisons replay the
  cache-off long-context and long-wait cells at both arrival rates. The
  calibration estimates a host hit from substantial reuse on released,
  cross-owner resumes. This is a proxy and the calibration reports its sample
  size. Production cache-hit attribution requires runtime evidence.
- Six further runs compare the three policies on an interleaved 16-task v2 mix
  with two repeats. These runs provide QA/JSON scoring and writing length
  checks. Writing semantic judgments remain a separate report input.

The coordinator writes the fixed baseline selection, cache calibration, run
metrics, and per-family metrics under `results/full_report`. The raw artifacts
and workload files preserve each replay's settings and inputs.

## Concurrency through K=16

Run `python -m scripts.phase2_concurrency --dry-run --out /tmp/retention-preview`
to inspect the matrix. On the GPU host, run `python -m scripts.phase2_concurrency`
with the pinned model and runtime available. The sweep compares all three
policies at each of K=1, 2, 4, 8, and 16. Each run starts a fresh server with
16 slots, 65,536 total context tokens, and host RAM cache disabled. The larger
server allocation makes these a separate comparison from the earlier four-slot
study.

The three scenarios are an agent burst with varied context lengths and tool
waits, an interleaved mixed-family burst, and a paced agent workload at
0.1 tasks/s. The bursts offer 20 tasks so the test can exercise K=16. The
default uses one exploratory repeat per setting.

Under `results/phase2_concurrency/`:

- `manifest.json` records the run matrix, workload hashes, and judge version.
- `workloads/` holds the exact replay inputs and schedules.
- `raw/<run>/` holds deployment settings, request and task traces, quality,
  resource samples, and adaptive decisions. `server_logs/` keeps launch logs.
- `report/cells.csv` groups metrics by scenario, K, and policy.
  `report/runs.csv` preserves every repeat, and `report/task_families.csv`
  breaks down latency and correctness by task family. Use `--report-only`
  to regenerate these tables from saved artifacts.

The updated GitHub judge, `writing-judge-v2`, evaluates saved writing outputs
outside the serving timer. It requires the course endpoint, credentials, and
a judge model. Semantic judgments remain pending until that pass runs.

## Bounded resume priority

Run `python -m scripts.phase2_resume --dry-run` to preview the experiment
or omit `--dry-run` on the GPU host. A released agent becomes eligible for
resume priority when its next model request is ready. An eligible fresh request
at the head of its FIFO takes priority once its wait reaches the configured
age. This changes dispatch order when capacity can be assigned. Existing
inference and retained reservations still follow the adaptive policy.

The driver compares thresholds of 0.5 and 2 seconds on separate mixed
development tasks. It selects by completion count, achieved throughput, queue
p95, and then threshold. The chosen threshold is replayed against ordinary
adaptive retention on the mixed burst at K=4 and K=16 and the paced workload
at K=4. It uses the concurrency sweep's manifest, workload, raw, and report
layout under `results/phase2_resume/`, plus `selection.json`. The report
adds fresh, returning, and released-resume p95 and maximum queue waits.

For the higher-threshold follow-up, run
`python -m scripts.phase2_resume --higher-thresholds`. It compares ordinary
adaptive FIFO and thresholds of 2, 5, 10, and 20 seconds at K=4. Development
uses the same 20 mixed tasks under batch and steady arrivals (2 tasks/s).
The smallest eligible threshold must preserve completion, retain at least 95%
of baseline throughput, and keep fresh p95 and maximum wait within 10% or
0.25 seconds of FIFO in both conditions. It must also exercise resume priority
and reduce returning p95 by more than 5% in at least one condition. If no
threshold qualifies, the held-out run is labeled diagnostic. Held-out cases
use a separate 20-task mix with two repeats per policy and arrival condition.
Results are stored under `results/phase2_resume_thresholds/` with the same
layout and explicit priority dispatch counts.

## Prefix-aware slot placement

Preview with `python -m scripts.phase2_prefix_placement --dry-run`. The GPU
run compares explicit first-free placement with gain-minus-loss at K=4 and
K=16 for Request FIFO, Task FIFO, and adaptive retention. Native Request FIFO
is an additional reference because llama.cpp can select slots by prefix itself.
The server keeps 16 slots with 4,096 context tokens per slot and host cache
disabled. The default is one exploratory repeat per cell. Workloads are a
20-task burst with four interleaved shared documents and the 20-task mixed burst.

Only new tasks use the score. Task FIFO still pins admitted tasks. Adaptive
can still reclaim a reserved slot through its existing retention rule.
The explicit Request FIFO control and scored variant choose from the same
managed slots. Returning steps use the same dispatch behavior in both variants.

Both explicit modes pretokenize initial prompts before timed replay and use
the pinned server's tokenizer, streamed token IDs, and cache-size counter to
track each slot's known token prefix. The score subtracts unmatched cached
tokens from the exact token-prefix match. Finished and paused task context
both contribute to estimated loss. Returning-request tokenization is timed
inside the run; initial preparation is reported separately.

Results go to `results/phase2_prefix_placement/` in the standard layout.
`placement.jsonl` records chosen gain/loss, scores examined, and decision time.
The run and cell reports include prefill time and observed cached tokens for
first and returning requests. Join placement events to step zero by task ID
to compare predicted and observed reuse.

## Combined throughput by experiment objective

Throughput is completed tasks per second. The objective says what the
experiment tests, the condition groups related settings, and the workload
gives the exact run configuration. Compare policies within each row. Across
experiments, hardware, task mixes, and server allocations can differ. A dash
marks an untested policy. The fixed cap is a limit on active agents.

The context-and-tool-wait group preserves all eight cache-off combinations,
including both arrival rates. The two matching cache-off conditions also
appear under host-cache pressure next to their 512 MiB counterparts. They are
the same runs. In resume-priority rows, arrows compare ordinary adaptive with
bounded resume priority. In placement rows, arrows compare pinned first-free
with scored placement.

| High-level category | Condition | Workload and setup | Experiment / rule | Request FIFO | Task FIFO | Best fixed cap | Policy under test |
|---|---|---|---|---:|---:|---:|---:|
| Context size x tool wait | Short-context pilot | 6 agents, 500-token documents, 2 s waits, 2 tasks/s, cache off, K=2 | AWS retention pilot | 0.307 | 0.237 | - | 0.371 |
| Context size x tool wait | Short context, short wait | 500 tokens, 0.25 s wait, 2.0 tasks/s, cache off, K=4 | AWS adaptive retention | 0.493 | 0.488 | - | 0.478 |
| Context size x tool wait | Short context, short wait | 500 tokens, 0.25 s wait, 0.1 tasks/s, cache off, K=4 | AWS adaptive retention | 0.110 | 0.110 | - | 0.110 |
| Context size x tool wait | Short context, long wait | 500 tokens, 8 s wait, 2.0 tasks/s, cache off, K=4 | AWS adaptive retention | 0.235 | 0.142 | - | 0.236 |
| Context size x tool wait | Short context, long wait | 500 tokens, 8 s wait, 0.1 tasks/s, cache off, K=4 | AWS adaptive retention | 0.086 | 0.084 | - | 0.086 |
| Context size x tool wait | Long context, short wait | 2500 tokens, 0.25 s wait, 2.0 tasks/s, cache off, K=4 | AWS adaptive retention | 0.274 | 0.409 | - | 0.410 |
| Context size x tool wait | Long context, short wait | 2500 tokens, 0.25 s wait, 0.1 tasks/s, cache off, K=4 | AWS adaptive retention | 0.109 | 0.109 | - | 0.109 |
| Context size x tool wait | Long context, long wait | 2500 tokens, 8 s wait, 2.0 tasks/s, cache off, K=4 | AWS adaptive retention | 0.184 | 0.132 | - | 0.197 |
| Context size x tool wait | Long context, long wait | 2500 tokens, 8 s wait, 0.1 tasks/s, cache off, K=4 | AWS adaptive retention | 0.085 | 0.084 | - | 0.085 |
| Context size x tool wait | Mixed-family check | Mixed 16 tasks, 2 tasks/s, cache off, K=4 | AWS adaptive retention | 0.266 | 0.210 | - | 0.272 |
| Host-cache pressure | AWS fixed-cache comparison | 2500 tokens, 8 s wait, 0.1 tasks/s, cache off, K=4 | AWS adaptive retention | 0.085 | 0.084 | - | 0.085 |
| Host-cache pressure | AWS fixed-cache comparison | 2500 tokens, 8 s wait, 0.1 tasks/s, 512 MiB, K=4 | AWS adaptive retention | 0.084 | - | - | 0.084 |
| Host-cache pressure | AWS fixed-cache comparison | 2500 tokens, 8 s wait, 2.0 tasks/s, cache off, K=4 | AWS adaptive retention | 0.184 | 0.132 | - | 0.197 |
| Host-cache pressure | AWS fixed-cache comparison | 2500 tokens, 8 s wait, 2.0 tasks/s, 512 MiB, K=4 | AWS adaptive retention | 0.208 | - | - | 0.201 |
| Host-cache pressure | Phase 1 cache sweep | Host cache 0 MiB, K=2 | Phase 1 FIFO | 0.150 | 0.166 | - | - |
| Host-cache pressure | Phase 1 cache sweep | Host cache 8192 MiB, K=2 | Phase 1 FIFO | 0.174 | 0.164 | - | - |
| Host-cache pressure | AWS RAM-budget admission | 2.5k-token document agents, 2 s waits, 1 GiB (development), K=4 | AWS RAM-budget admission | 0.250 | 0.301 | 0.372 (cap 6) | 0.386 |
| Host-cache pressure | AWS RAM-budget admission | 2.5k-token document agents, 2 s waits, 2 GiB (development), K=4 | AWS RAM-budget admission | 0.253 | 0.298 | 0.408 (cap 16) | 0.413 |
| Host-cache pressure | AWS RAM-budget admission | 1.5k-token document agents, 2 s waits, 1 GiB, K=4 | AWS RAM-budget admission | 0.321 | 0.339 | 0.439 (cap 6) | 0.487 |
| Host-cache pressure | AWS RAM-budget admission | 1.5k-token document agents, 2 s waits, 2 GiB, K=4 | AWS RAM-budget admission | 0.325 | 0.338 | 0.473 (cap 10) | 0.479 |
| Host-cache pressure | AWS RAM-budget admission | 0.5k-token document agents, 2 s waits, 1 GiB, K=4 | AWS RAM-budget admission | 0.452 | 0.385 | 0.527 (cap 6) | 0.566 |
| Host-cache pressure | AWS RAM-budget admission | 0.5k-token document agents, 2 s waits, 2 GiB, K=4 | AWS RAM-budget admission | 0.600 | 0.377 | 0.574 (cap 10) | 0.572 |
| Host-cache pressure | AWS RAM-budget admission | Mixed 60 tasks, batch, 1 GiB, K=4 | AWS RAM-budget admission | 0.335 | 0.237 | 0.301 (cap 6) | 0.306 |
| Host-cache pressure | AWS RAM-budget admission | Mixed 60 tasks, batch, 2 GiB, K=4 | AWS RAM-budget admission | 0.338 | 0.243 | 0.311 (cap 10) | 0.318 |
| Host-cache pressure | AWS RAM-budget admission | Mixed 60 tasks, 0.5 tasks/s, 1 GiB, K=4 | AWS RAM-budget admission | 0.282 | 0.213 | 0.260 (cap 6) | 0.273 |
| Host-cache pressure | AWS RAM-budget admission | Mixed 60 tasks, 0.5 tasks/s, 2 GiB, K=4 | AWS RAM-budget admission | 0.280 | 0.211 | 0.278 (cap 10) | 0.271 |
| Concurrency scaling | Agent burst | Agent burst, K=1 | AWS adaptive concurrency | 0.196 | 0.080 | - | 0.203 |
| Concurrency scaling | Agent burst | Agent burst, K=2 | AWS adaptive concurrency | 0.285 | 0.151 | - | 0.314 |
| Concurrency scaling | Agent burst | Agent burst, K=4 | AWS adaptive concurrency | 0.378 | 0.254 | - | 0.416 |
| Concurrency scaling | Agent burst | Agent burst, K=8 | AWS adaptive concurrency | 0.412 | 0.380 | - | 0.440 |
| Concurrency scaling | Agent burst | Agent burst, K=16 | AWS adaptive concurrency | 0.453 | 0.410 | - | 0.479 |
| Concurrency scaling | Paced agents | Paced agents, 0.1 tasks/s, K=1 | AWS adaptive concurrency | 0.085 | 0.049 | - | 0.081 |
| Concurrency scaling | Paced agents | Paced agents, 0.1 tasks/s, K=2 | AWS adaptive concurrency | 0.084 | 0.082 | - | 0.084 |
| Concurrency scaling | Paced agents | Paced agents, 0.1 tasks/s, K=4 | AWS adaptive concurrency | 0.085 | 0.084 | - | 0.085 |
| Concurrency scaling | Paced agents | Paced agents, 0.1 tasks/s, K=8 | AWS adaptive concurrency | 0.085 | 0.085 | - | 0.085 |
| Concurrency scaling | Paced agents | Paced agents, 0.1 tasks/s, K=16 | AWS adaptive concurrency | 0.085 | 0.085 | - | 0.085 |
| Concurrency scaling | Mixed-family burst | Mixed 20-task burst, K=1 | AWS adaptive concurrency | 0.147 | 0.103 | - | 0.140 |
| Concurrency scaling | Mixed-family burst | Mixed 20-task burst, K=2 | AWS adaptive concurrency | 0.149 | 0.180 | - | 0.239 |
| Concurrency scaling | Mixed-family burst | Mixed 20-task burst, K=4 | AWS adaptive concurrency | 0.169 | 0.245 | - | 0.306 |
| Concurrency scaling | Mixed-family burst | Mixed 20-task burst, K=8 | AWS adaptive concurrency | 0.193 | 0.273 | - | 0.298 |
| Concurrency scaling | Mixed-family burst | Mixed 20-task burst, K=16 | AWS adaptive concurrency | 0.243 | 0.209 | - | 0.217 |
| Resume priority and fairness | Paced agents | Paced agents, K=4, 0.5 s threshold | AWS adaptive + resume priority | - | - | - | 0.085 → 0.085 |
| Resume priority and fairness | Staggered mixed arrivals | Held-out steady, K=4, 10 s threshold | AWS adaptive + resume priority | - | - | - | 0.290 → 0.276 |
| Resume priority and fairness | Mixed-family burst | Mixed burst, K=16, 0.5 s threshold | AWS adaptive + resume priority | - | - | - | 0.211 → 0.206 |
| Resume priority and fairness | Mixed-family burst | Mixed burst, K=4, 0.5 s threshold | AWS adaptive + resume priority | - | - | - | 0.318 → 0.307 |
| Resume priority and fairness | Mixed-family burst | Held-out batch, K=4, 10 s threshold | AWS adaptive + resume priority | - | - | - | 0.307 → 0.306 |
| Shared-prefix placement | Mixed-family burst | Mixed 20-task burst, K=4 | AWS scored placement | 0.307 → 0.299 (native 0.167) | 0.240 → 0.241 | - | 0.317 → 0.314 |
| Shared-prefix placement | Mixed-family burst | Mixed 20-task burst, K=16 | AWS scored placement | 0.241 → 0.247 (native 0.276) | 0.197 → 0.197 | - | 0.207 → 0.217 |
| Shared-prefix placement | Shared-document agents | Shared-document agents, K=4 | AWS scored placement | 0.488 → 0.464 (native 0.604) | 0.402 → 0.390 | - | 0.470 → 0.461 |
| Shared-prefix placement | Shared-document agents | Shared-document agents, K=16 | AWS scored placement | 0.646 → 0.708 (native 0.732) | 0.657 → 0.756 | - | 0.758 → 0.738 |
| Baseline characterization | Context size sweep | Initial document 500 tokens, K=2 | Phase 1 FIFO | 0.281 | 0.238 | - | - |
| Baseline characterization | Context size sweep | Initial document 1500 tokens, K=2 | Phase 1 FIFO | 0.229 | 0.223 | - | - |
| Baseline characterization | Context size sweep | Initial document 2500 tokens, K=2 | Phase 1 FIFO | 0.191 | 0.209 | - | - |
| Baseline characterization | Tool wait sweep | Tool wait 0 s, K=2 | Phase 1 FIFO | 0.155 | 0.245 | - | - |
| Baseline characterization | Tool wait sweep | Tool wait 2 s, K=2 | Phase 1 FIFO | 0.154 | 0.167 | - | - |
| Baseline characterization | Tool wait sweep | Tool wait 8 s, K=2 | Phase 1 FIFO | 0.159 | 0.081 | - | - |
| Baseline characterization | Light or paced arrivals | Steady arrival 0.25 tasks/s, K=2 | Phase 1 FIFO | 0.148 | 0.139 | - | - |
| Baseline characterization | Light or paced arrivals | Steady arrival 0.5 tasks/s, K=2 | Phase 1 FIFO | 0.181 | 0.152 | - | - |
| Baseline characterization | Light or paced arrivals | Steady arrival 1 tasks/s, K=2 | Phase 1 FIFO | 0.190 | 0.164 | - | - |
| Baseline characterization | Mixed task families | 60-task batch, K=1 | Phase 1 FIFO | 0.135 | 0.091 | - | - |
| Baseline characterization | Mixed task families | 60-task batch, K=2 | Phase 1 FIFO | 0.155 | 0.166 | - | - |
| Baseline characterization | Mixed task families | 60-task batch, K=4 | Phase 1 FIFO | 0.324 | 0.255 | - | - |
| Baseline characterization | Output length sweep | Forced output 32 tokens, K=2 | Phase 1 FIFO | 2.808 | 2.835 | - | - |
| Baseline characterization | Output length sweep | Forced output 128 tokens, K=2 | Phase 1 FIFO | 0.757 | 0.758 | - | - |
| Baseline characterization | Output length sweep | Forced output 512 tokens, K=2 | Phase 1 FIFO | 0.191 | 0.191 | - | - |

## Throughput results by workload

These tables cover the AWS experiments in this project thread. Throughput is
completed tasks per second. A dash indicates that a policy was not tested.
A fixed active-agent cap was evaluated only in the RAM-budget admission runs. The separate
fixed-concurrency baseline selected for the full adaptive retention experiment
was Request FIFO at K=4.

### Adaptive slot-retention pilot on AWS

Each policy replays six synthetic agents with 500-token initial documents,
two-second tool waits, 2 tasks/s, and the host cache disabled. All three
policies use four server slots. [Pilot results](../results/phase2_retention_pilot/pilot_report/runs.csv)

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| Six agents, K=2 | 0.307 | 0.237 | - | 0.371 |

### Adaptive slot retention on AWS

K=4 and four server slots throughout. Our rule is adaptive retention. Values are medians of two runs. Request FIFO at K=4 was selected as the best fixed-concurrency baseline on separate development tasks. The 512 MiB rows compare against Request FIFO with the same fixed cache budget. [Matched results](../results/phase2_retention_full/results/full_report/paired_cells.csv) and [Fixed concurrency selection](../results/phase2_retention_full/results/full_report/fixed_selection.json)

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| 2500 tokens, 8 s wait, 0.1 tasks/s, 512 MiB | 0.084 | - | - | 0.084 |
| 2500 tokens, 8 s wait, 2.0 tasks/s, 512 MiB | 0.208 | - | - | 0.201 |
| 2500 tokens, 0.25 s wait, 0.1 tasks/s, cache off | 0.109 | 0.109 | - | 0.109 |
| 2500 tokens, 0.25 s wait, 2.0 tasks/s, cache off | 0.274 | 0.409 | - | 0.410 |
| 2500 tokens, 8 s wait, 0.1 tasks/s, cache off | 0.085 | 0.084 | - | 0.085 |
| 2500 tokens, 8 s wait, 2.0 tasks/s, cache off | 0.184 | 0.132 | - | 0.197 |
| 500 tokens, 0.25 s wait, 0.1 tasks/s, cache off | 0.110 | 0.110 | - | 0.110 |
| 500 tokens, 0.25 s wait, 2.0 tasks/s, cache off | 0.493 | 0.488 | - | 0.478 |
| 500 tokens, 8 s wait, 0.1 tasks/s, cache off | 0.086 | 0.084 | - | 0.086 |
| 500 tokens, 8 s wait, 2.0 tasks/s, cache off | 0.235 | 0.142 | - | 0.236 |
| Mixed 16 tasks, 2 tasks/s, cache off | 0.266 | 0.210 | - | 0.272 |

### Concurrency sweep on AWS

Our rule is adaptive retention. The server allocates 16 slots at every K. Each cell has one exploratory run. [Per-K results](../results/phase2_concurrency/report/cells.csv)

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| Agent burst, K=1 | 0.196 | 0.080 | - | 0.203 |
| Agent burst, K=2 | 0.285 | 0.151 | - | 0.314 |
| Agent burst, K=4 | 0.378 | 0.254 | - | 0.416 |
| Agent burst, K=8 | 0.412 | 0.380 | - | 0.440 |
| Agent burst, K=16 | 0.453 | 0.410 | - | 0.479 |
| Mixed 20-task burst, K=1 | 0.147 | 0.103 | - | 0.140 |
| Mixed 20-task burst, K=2 | 0.149 | 0.180 | - | 0.239 |
| Mixed 20-task burst, K=4 | 0.169 | 0.245 | - | 0.306 |
| Mixed 20-task burst, K=8 | 0.193 | 0.273 | - | 0.298 |
| Mixed 20-task burst, K=16 | 0.243 | 0.209 | - | 0.217 |
| Paced agents, 0.1 tasks/s, K=1 | 0.085 | 0.049 | - | 0.081 |
| Paced agents, 0.1 tasks/s, K=2 | 0.084 | 0.082 | - | 0.084 |
| Paced agents, 0.1 tasks/s, K=4 | 0.085 | 0.084 | - | 0.085 |
| Paced agents, 0.1 tasks/s, K=8 | 0.085 | 0.085 | - | 0.085 |
| Paced agents, 0.1 tasks/s, K=16 | 0.085 | 0.085 | - | 0.085 |

### Bounded resume priority on AWS

Our rule shows ordinary adaptive to adaptive with bounded resume priority. Each held-out cell has two repeats. [First threshold sweep](../results/phase2_resume/report/cells.csv) and [Higher thresholds and held-out results](../results/phase2_resume_thresholds/report/cells.csv) and [Threshold selection and development results](../results/phase2_resume_thresholds/selection.json)

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| Paced agents, K=4, 0.5 s threshold | - | - | - | 0.085 to 0.085 |
| Mixed burst, K=16, 0.5 s threshold | - | - | - | 0.211 to 0.206 |
| Mixed burst, K=4, 0.5 s threshold | - | - | - | 0.318 to 0.307 |
| Held-out batch, K=4, 10 s threshold | - | - | - | 0.307 to 0.306 |
| Held-out steady, K=4, 10 s threshold | - | - | - | 0.290 to 0.276 |

### Gain-minus-loss slot placement on AWS

Cells show explicit first-free to scored placement, one run per cell. Every scored dispatch picked the same slot as first-free from its available candidates. Treat throughput differences as observed run-to-run variation. [Placement sweep](../results/phase2_prefix_placement/report/cells.csv)

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| Shared-document agents, K=4 | 0.488 to 0.464 (native 0.604) | 0.402 to 0.390 | - | 0.470 to 0.461 |
| Shared-document agents, K=16 | 0.646 to 0.708 (native 0.732) | 0.657 to 0.756 | - | 0.758 to 0.738 |
| Mixed 20-task burst, K=4 | 0.307 to 0.299 (native 0.167) | 0.240 to 0.241 | - | 0.317 to 0.314 |
| Mixed 20-task burst, K=16 | 0.241 to 0.247 (native 0.276) | 0.197 to 0.197 | - | 0.207 to 0.217 |

### RAM-budget admission on AWS

Same L4 instance as the other AWS runs, K=4, mean of 3 repeats. The fixed cap
was chosen on the 2.5k-token development workload (cap 6 at 1 GiB, cap 10 at
2 GiB) and frozen for the other workloads. On the L4 the best development cap
at 2 GiB turned out to be 16. All tasks completed in every run.
[Final table](../results/phase2_final/table.md)

| Workload | Request FIFO | Task FIFO | Fixed cap | Our rule |
|---|---:|---:|---:|---:|
| 2.5k-token document agents, 1 GiB (development) | 0.250 | 0.301 | 0.372 (cap 6) | 0.386 |
| 2.5k-token document agents, 2 GiB (development) | 0.253 | 0.298 | 0.408 (cap 16) | 0.413 |
| 1.5k-token document agents, 1 GiB | 0.321 | 0.339 | 0.439 (cap 6) | 0.487 |
| 1.5k-token document agents, 2 GiB | 0.325 | 0.338 | 0.473 (cap 10) | 0.479 |
| 0.5k-token document agents, 1 GiB | 0.452 | 0.385 | 0.527 (cap 6) | 0.566 |
| 0.5k-token document agents, 2 GiB | 0.600 | 0.377 | 0.574 (cap 10) | 0.572 |
| Mixed 60 tasks, batch, 1 GiB | 0.335 | 0.237 | 0.301 (cap 6) | 0.306 |
| Mixed 60 tasks, batch, 2 GiB | 0.338 | 0.243 | 0.311 (cap 10) | 0.318 |
| Mixed 60 tasks, 0.5 tasks/s, 1 GiB | 0.282 | 0.213 | 0.260 (cap 6) | 0.273 |
| Mixed 60 tasks, 0.5 tasks/s, 2 GiB | 0.280 | 0.211 | 0.278 (cap 10) | 0.271 |

Quality on mixed 60 (6 runs per policy): 32.5 vs 32.0 correct for our rule vs
Request FIFO, writing rubric 11.7 vs 11.7 out of 14, +1.5% generated tokens.
Admission overhead is about 5 µs per decision.

## Reference results from earlier experiments

### Phase 1 FIFO baselines

The core results have three repeats per setting. Follow-ups have two. [Core results](../results/phase1_v2_batch/) and [follow-up results](../results/phase1_followup_56/README.md).

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| 60-task batch, K=1 | 0.135 | 0.091 | - | - |
| 60-task batch, K=2 | 0.155 | 0.166 | - | - |
| 60-task batch, K=4 | 0.324 | 0.255 | - | - |
| Tool wait 0 s, K=2 | 0.155 | 0.245 | - | - |
| Tool wait 2 s, K=2 | 0.154 | 0.167 | - | - |
| Tool wait 8 s, K=2 | 0.159 | 0.081 | - | - |
| Steady arrival 0.25 tasks/s, K=2 | 0.148 | 0.139 | - | - |
| Steady arrival 0.5 tasks/s, K=2 | 0.181 | 0.152 | - | - |
| Steady arrival 1 tasks/s, K=2 | 0.190 | 0.164 | - | - |
| Initial document 500 tokens, K=2 | 0.281 | 0.238 | - | - |
| Initial document 1500 tokens, K=2 | 0.229 | 0.223 | - | - |
| Initial document 2500 tokens, K=2 | 0.191 | 0.209 | - | - |
| Forced output 32 tokens, K=2 | 2.808 | 2.835 | - | - |
| Forced output 128 tokens, K=2 | 0.757 | 0.758 | - | - |
| Forced output 512 tokens, K=2 | 0.191 | 0.191 | - | - |
| Host cache 0 MiB, K=2 | 0.150 | 0.166 | - | - |
| Host cache 8192 MiB, K=2 | 0.174 | 0.164 | - | - |

### RAM-budget admission on DataHub (earlier, 1 run each)

K=4 throughout. Our rule is the team's RAM-budget admission policy. [Development summary](https://github.com/mishra37/CSE291-LLM-Systems-Project/blob/6d691cc/results/phase2_check/summary.csv) and [evaluation summary](https://github.com/mishra37/CSE291-LLM-Systems-Project/blob/6d691cc/results/phase2_eval/summary.csv).

| Workload | Request FIFO | Task FIFO | Best fixed cap | Our rule |
|---|---:|---:|---:|---:|
| 2.5k-token document agents, 1 GiB (development) | 0.361 | 0.374 | 0.505 (cap 6) | 0.458 |
| 2.5k-token document agents, 2 GiB (development) | 0.361 | 0.374 | 0.565 (cap 10) | 0.565 |
| 1.5k-token document agents, 1 GiB | 0.466 | 0.409 | 0.574 (cap 6) | 0.641 |
| 1.5k-token document agents, 2 GiB | 0.467 | 0.409 | 0.669 (cap 10) | 0.661 |
| 0.5k-token document agents, 1 GiB | 0.655 | 0.451 | 0.649 (cap 6) | 0.780 |
| 0.5k-token document agents, 2 GiB | 0.819 | 0.451 | 0.799 (cap 10) | 0.791 |
| Mixed 60 tasks, batch, 1 GiB | 0.445 | 0.303 | 0.394 (cap 6) | 0.426 |
| Mixed 60 tasks, batch, 2 GiB | 0.458 | 0.300 | 0.419 (cap 10) | 0.424 |
| Mixed 60 tasks, 0.5 tasks/s, 1 GiB | 0.346 | 0.261 | 0.322 (cap 6) | 0.340 |
| Mixed 60 tasks, 0.5 tasks/s, 2 GiB | 0.346 | 0.261 | 0.339 (cap 10) | 0.345 |
