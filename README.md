# Memory-aware agent serving

This CSE291A project studies how to schedule agent workloads on a memory-limited local LLM server. An agent can make several model requests, pause for tool results, and return with a larger conversation. Phase 1 implements and measures two fixed-concurrency FIFO baselines. Phase 2 tests four scheduling mechanisms motivated by Phase 1: memory-aware admission (`memaware`, which limits in-progress agents so their paused KV caches fit in llama.cpp's host-RAM prompt cache), adaptive slot retention, bounded resume priority, and prefix-aware slot placement; see [Phase 2](#phase-2-scheduling-experiments). The main finding: when paused agents' contexts exceed the RAM cache, every agent returns to an evicted context and the cache is useless; capping in-progress agents to what the cache holds completes 25–54% more tasks per second than request FIFO at equal answer quality.

The main experiment runs **Qwen2.5-7B-Instruct Q4_K_M through llama.cpp** on one GPU host: final measurements on an AWS g6.xlarge (NVIDIA L4), development runs on UCSD DataHub. Inference uses the local `llama-server` HTTP endpoint. The UCSD/OpenAI-compatible API is used only to judge saved writing outputs after a run; it is not part of the measured serving path.

## How the repository fits together

```text
workloads/tasks/v2/ ──> runner/fixed.py ──> runner/run.py
                                               │
         scheduler/fifo.py, memaware.py ├──> runner/llama_client.py ──> llama-server
                                               │
                            local tool fixtures┘
                                               │
                               results/raw/<run>/ ──> evaluation/ + analysis/
```

| Path | Responsibility |
|---|---|
| [setup/](setup/) | Build llama.cpp with CUDA, download the GGUF model, create a Python environment, launch and smoke-test the server. |
| [workloads/](workloads/) | Store versioned task definitions, fixture data, builders, validators, and the fixed experiment selection. |
| [scheduler/fifo.py](scheduler/fifo.py) | Implement the two FIFO policies with a concurrency limit `K`. |
| [scheduler/memaware.py](scheduler/memaware.py) | Phase 2: `memaware` (cap on in-progress agents computed from the RAM-cache budget) and `fifo_capped` (same dispatch with a fixed cap; the tuned baseline). |
| [runner/](runner/) | Load tasks, schedule arrivals and model calls, execute scripted local tools, stream responses, and record timing, memory, and outputs. |
| [evaluation/](evaluation/) | Score QA and final JSON answers and writing length. `judge_writing.py` scores writing rubrics with an LLM judge after the run; `compare_quality.py` checks that two policies did the same work at the same quality. |
| [scripts/phase1_fifo.py](scripts/phase1_fifo.py) | Run paired FIFO comparisons, restarting the server before **every** run and recording deployment checksums. |
| [scripts/launch_phase1_all.sh](scripts/launch_phase1_all.sh) | Launch the complete Phase 1 matrix sequentially. Use the smaller commands below when starting out. |
| [scripts/pressure_check.sh](scripts/pressure_check.sh), [phase2_check.sh](scripts/phase2_check.sh), [phase2_eval.sh](scripts/phase2_eval.sh), [phase2_final.sh](scripts/phase2_final.sh) | Phase 2: find where the RAM cache thrashes, tune fixed caps on the development workload, evaluate on held-out workloads, and run the final 3-repeat set. |
| [analysis/](analysis/) | Validate raw runs, aggregate metrics by run and task family, and generate curves. `cache_pressure.py` measures how much agent context is recomputed after tool calls; `phase2_report.py` builds the Phase 2 tables and figures. |
| [tests/](tests/) | Check task data, scoring, runner behavior, and scheduler integration. |
| [results/](results/) | Raw run artifacts and generated reports. Phase 2 memory-aware admission: `results/phase2_final/` (tables and figures), `results/raw/{fdev,f}_*` (final AWS runs), `results/raw/{pressure,p2,p2v2,e}_*` (DataHub development runs). |
| [docs/](docs/) | Phase 1 protocol, matrix and results; Phase 2 [KV cost notes](docs/phase2_kv_costs.md) and [retention, resume-priority and placement experiments](docs/phase2_experiment.md). |

### What each policy schedules

Every policy serves eligible work in arrival order. `K` limits simultaneous work at the scheduler; `NP` is llama.cpp's server slot count, so use `NP >= K`.

| Policy | Queue unit | During a tool wait | Returning model step |
|---|---|---|---|
| `fifo_request` | Individual model request | Releases scheduler capacity for another request | Joins the request queue again; server KV reuse is not guaranteed. |
| `fifo_task` | Entire agent task | Keeps its admission and assigned server slot idle | Uses the same slot, allowing its context to remain reusable. |
| `fifo_capped` | Individual model request, with a fixed cap on in-progress agents | Releases its slot | Joins the request queue; its context is reusable if the RAM cache kept it. |
| `memaware` | Individual model request, with a cap computed from the RAM-cache budget | Releases its slot | Same as `fifo_capped`, but the cap comes from memory instead of tuning. |

The runner calls each policy through the same `task()` and `request()` interface. In task FIFO, the task obtains a slot ticket before its first model call and returns it after its final step. In request FIFO, `K` workers pull model requests from one queue; a tool wait occupies no worker. See [the runner guide](runner/README.md) for the execution sequence and failure rules.

## Workloads

The checked-in [v2 collection](workloads/tasks/v2/) contains 80 deterministic tasks. A fixed [60-task selection](results/validation_v2_60/selection.json) is used for the main controlled comparison; the remaining 20 are available for additional checks.

| Family | Count | Model and tool pattern | What it exercises |
|---|---:|---|---|
| Short QA | 20 | One model call; no tools | Short input and short answer. Selected from SQuAD 1.1 development data. |
| Long-context QA | 10 | One model call; no tools | Retrieval from an authored document with distractor records. |
| Long generation | 10 | One model call; no tools | Longer response and output-token cost. |
| Multistep | 40 | Several dependent model calls with 2, 4, or 7 scripted tool calls | Growing conversation, tool delay, and context reuse. Sales, logs, document, and inventory scenarios. |

Tool calls use local, fixed fixtures and controlled delays. The model is not asked to choose the next tool. Every later model call receives the prior conversation and the newly revealed tool result. Answer references remain in evaluator data and are not sent to the model. The task sources, construction, schemas, and validation commands are documented in [workloads/README.md](workloads/README.md). The older [v1 tasks](workloads/tasks/v1/) remain available to reproduce exploratory runs.

## Setup and first run

Run these commands from the repository root on a Linux GPU host. The setup script puts the llama.cpp build, model, and virtual environment under `~/llmsys` by default. Its requirements and platform notes are in [setup/README.md](setup/README.md).

```bash
bash setup/setup_node.sh
CTX=16384 NP=4 bash setup/launch_server.sh --cache-ram 0
~/llmsys/venv/bin/python setup/smoke_test.py
```

Check task definitions and run the software tests without using the GPU:

```bash
~/llmsys/venv/bin/python -m workloads.validate_collection
~/llmsys/venv/bin/python -m unittest discover -s tests -v
```

Run two short QA tasks through the live server:

```bash
~/llmsys/venv/bin/python -m runner.run \
  --workload workloads/tasks/v2/short_qa.jsonl --max-tasks 2 \
  --sched fifo_request -k 1 --name short_qa_smoke
```

Run names must be new: the runner refuses to overwrite an existing output directory. Direct `runner.run` calls use the server already running on `127.0.0.1:8080`; they do not restart it between policies. Use the experiment driver below for controlled comparisons.

## Reproduce the controlled FIFO comparison

The committed task definitions are ready to use. Generate the deterministic 60-task selection once, then preview a paired run. The example executes one repeat of each FIFO at `K=2` when `--dry-run` is removed; it does **not** launch the full matrix.

```bash
PY=~/llmsys/venv/bin/python
$PY -m scripts.select_validation
$PY -m scripts.phase1_fifo \
  --workload workloads/generated/validation_v2_60.jsonl \
  --prefix my_phase1_k2 --k 2 --repeats 1 --np 4 --ctx 16384 \
  --cache-ram 0 --dry-run

# After reviewing the planned run names, execute the pair:
$PY -m scripts.phase1_fifo \
  --workload workloads/generated/validation_v2_60.jsonl \
  --prefix my_phase1_k2 --k 2 --repeats 1 --np 4 --ctx 16384 \
  --cache-ram 0
```

`scripts.phase1_fifo` starts a fresh server for each policy/repeat, applies the same one-request warm-up, and writes the model, workload, runtime, and source checksums to `deployment.json`. It refuses to overwrite previous runs. Keep the model and precision fixed, pair policies on the same workload, and keep `NP` and `CTX` fixed while varying `K`. The complete controls and metric definitions are in [the Phase 1 protocol](docs/phase1_protocol.md); the exact core and follow-up sweep commands are in [the experiment matrix](docs/phase1_experiment_matrix.md).

Generate the paired synthetic context and output workloads only when running those sweeps:

```bash
$PY -m workloads.build_phase1_sweeps
```

To summarize and plot completed core runs, use a prefix that exists under `results/raw/`:

```bash
$PY -m analysis.phase1_report --prefix my_phase1_k2 --out results/my_phase1_k2
$PY -m analysis.phase1_core_plots --report results/my_phase1_k2
```

The historical `scripts/pilot.sh`, `scripts/quality.sh`, and `scripts/sweep.sh` reproduce earlier v1 exploration. They are kept separate from the controlled v2 driver and [audited here](docs/v1_sweep_audit.md).

## Measurements and saved artifacts

Each run creates `results/raw/<run-name>/`. The timing window covers the offered workload through its final terminal task state, including queue and tool waits. Results are retained at both model-request and complete-task granularity.

| File | Contents |
|---|---|
| `deployment.json`, `config.json` | Exact model/runtime/source/workload identity and run settings. |
| `offered_tasks.jsonl`, `schedule.jsonl` | Offered task set and planned arrivals/delays, including incomplete tasks. |
| `tasks.csv`, `requests.csv` | Per-task completion and queue times; per-request wait, token counts, cache reuse, and server timing. |
| `memory.csv`, `metrics.csv` | Sampled GPU and server memory plus llama.cpp metrics. |
| `responses.jsonl`, `tools.jsonl` | Model prompts/responses and local tool events. |
| `predictions.jsonl`, `quality.jsonl` | Final answers and per-task scoring or pending writing review. |
| `summary.json` | Offered, completed, failed, latency percentiles, throughput, memory peaks, and quality totals. |

The report scripts produce `runs.csv`, `types.csv`, `repetitions.csv`, and plots. Check completion and failure counts alongside latency and throughput; inspect generated-token counts, truncations, and per-family queue tails before comparing policies. Automatic correctness covers QA and multistep JSON. Writing length is checked automatically; semantic writing quality needs separate review. Full definitions and limits are in [the Phase 1 protocol](docs/phase1_protocol.md).

## Phase 2: scheduling experiments

Each experiment changes one scheduling decision and compares it with Request FIFO and Task FIFO:

| Experiment | Decision it changes | Main finding | Details |
|---|---|---|---|
| **1. Memory-aware admission** (`memaware`) | How many agents are in progress at once | When agent contexts exceed the RAM cache, 25–54% more tasks/s than request FIFO and up to 11% more than a tuned fixed cap; 3–9% slower when everything already fits | [Below](#1-memory-aware-admission) |
| 2. Adaptive slot retention | Whether an agent keeps its GPU slot during a tool wait | Matches the better FIFO in most cells (e.g. 0.410 vs 0.409 Task FIFO, long context and short wait); up to +81% over request FIFO at K=4 on a mixed burst; loses at K=16 on the mixed burst | [docs/phase2_experiment.md](docs/phase2_experiment.md) |
| 3. Bounded resume priority | Which ready request runs next | No throughput gain over adaptive retention (e.g. 0.307 → 0.306); kept as a fairness check | [docs/phase2_experiment.md](docs/phase2_experiment.md#bounded-resume-priority) |
| 4. Prefix-aware slot placement | Which slot a new task uses | Scored placement chose the same slot as first-free in every dispatch; differences are run-to-run noise | [docs/phase2_experiment.md](docs/phase2_experiment.md#prefix-aware-slot-placement) |

Experiments 2–4 used their own workloads and server settings (cache off or 512 MiB, K from 1 to 16, 4 or 16 slots), so their numbers cannot be compared directly with experiment 1. Their driver scripts (`scripts/phase2_retention.py`, `phase2_full.py`, `phase2_concurrency.py`, `phase2_resume.py`, `phase2_prefix_placement.py`) are described in [docs/phase2_experiment.md](docs/phase2_experiment.md) and are not yet on `main`.

### 1. Memory-aware admission

#### The bottleneck

In request FIFO, an agent gives up its GPU slot while it waits for a tool, and llama.cpp saves its context to the host-RAM prompt cache (`--cache-ram`). Restoring a context from RAM costs about 0.04 ms per token; recomputing it costs about 0.33 ms per token ([KV cost notes](docs/phase2_kv_costs.md)). The cache only helps if a context is still there when its agent returns. With 40 agents whose contexts reach about 3,100 tokens and a 1–2 GiB cache, every new context evicted an older one: 99% of agent context was recomputed. With an 8 GiB cache that held all of them, 4% was recomputed and throughput rose 53% ([pressure check](results/pressure_check/summary.csv)).

#### The policy

`memaware` limits the number of in-progress agents so their saved contexts fit in the cache:

```
budget_tokens = RAM cache bytes / KV bytes per token        (Qwen2.5-7B, f16 KV: 56 KiB per token)
admit the next agent only if  sum(active agents' estimated context) + its estimate <= budget_tokens
```

- Agents are admitted in arrival order, with no overtaking, so large agents are not starved.
- If no agent is active, one is always admitted, even if it exceeds the budget.
- Single-step tasks (QA, writing) bypass the cap; they never pause, so they need no cache space.
- Admitted agents' requests run FIFO on `K` workers and release their slots during tool waits.
- GPU slots are not counted: the next request overwrites a released slot, so only RAM keeps paused contexts.

Example: a 1 GiB cache holds about 18,700 tokens, and each agent in the 2,500-token-document workload is estimated at about 3,100 tokens, so 6 agents run at once. A 2 GiB cache gives 12, with no retuning.

The per-agent estimate (`est_peak_context`) overshoots the real context by about 1.2×, which matches the cache's measured per-context overhead, so no extra safety margin is applied (margin 1.0, chosen on the development workload). Each admission decision takes about 5 µs.

#### Results

AWS g6.xlarge (NVIDIA L4), K=4 on 4 server slots, mean of 3 runs, completed tasks per second. The fixed cap was tuned on the development workload and then frozen: 6 at 1 GiB, 10 at 2 GiB. Held-out workloads were not used to design the policy.

| Workload | Request FIFO | Task FIFO | Fixed cap | memaware |
|---|---:|---:|---:|---:|
| 2,500-token document, 1 GiB *(development)* | 0.250 | 0.301 | 0.372 | **0.386** |
| 2,500-token document, 2 GiB *(development)* | 0.253 | 0.298 | 0.408 (best: cap 16) | **0.413** |
| 1,500-token document, 1 GiB | 0.321 | 0.339 | 0.439 | **0.487** |
| 1,500-token document, 2 GiB | 0.325 | 0.338 | 0.473 | **0.479** |
| 500-token document, 1 GiB | 0.452 | 0.385 | 0.527 | **0.566** |
| 500-token document, 2 GiB | **0.600** | 0.377 | 0.574 | 0.572 |
| Mixed 60 tasks, 1 GiB | **0.335** | 0.237 | 0.301 | 0.306 |
| Mixed 60 tasks, 2 GiB | **0.338** | 0.243 | 0.311 | 0.318 |
| Light load (0.5 tasks/s), 1 GiB / 2 GiB | **0.282 / 0.280** | 0.213 / 0.211 | 0.260 / 0.278 | 0.273 / 0.271 |

The document workloads are `phase1_context_2500`, `_1500` and `_500`: 40 three-step agents each, starting from a 2,500-, 1,500- or 500-token document; tool results and replies grow each agent's context to about 3,100, 2,000 or 1,000 tokens. "Mixed 60" is `validation_v2_60` (QA, writing and agents).

- **When agent contexts exceed the cache,** `memaware` is 25–54% faster than request FIFO and 28–44% faster than task FIFO, and it matches or beats the tuned fixed cap. It is up to 11% faster than the fixed cap when context size differs from the tuning workload, because a fixed cap tuned for one workload is wrong for another.
- **When everything already fits** (mixed workload; 500-token documents at 2 GiB), request FIFO does not thrash and the cap costs 3–9%. Under light load the policies are close.
- **No work skipped:** every run completed every task.
- **Quality** (mixed workload, 6 AWS runs per policy): `memaware` vs request FIFO averaged 32.5 vs 32.0 correct answers of 60, 11.7 vs 11.7 of 14 on the writing rubric (judged by `api-deepseek-4.1-flash`, scheduler labels hidden), and 1.5% *more* generated tokens, so the speedup does not come from shorter or worse answers.
- **Fairness:** multistep agents are not delayed; their p95 latency under `memaware` is the lowest or near-lowest in every workload ([fairness.csv](results/phase2_final/fairness.csv)).
- **Limitations:** on the L4 the best fixed cap at 2 GiB was 16, not the frozen 10 (the difference is within noise), and the frozen caps came from development runs on a different GPU (DataHub RTX PRO 6000). Under light load at 2 GiB, `memaware` has a higher p95 than the fixed cap (114 s vs 87 s).

Figures and full tables: [results/phase2_final/](results/phase2_final/) (`throughput.png`, `p95.png`, `dev_caps.png`, `table.md`, `fairness.csv`). DataHub development runs are under `results/raw/{pressure,p2,p2v2,e}_*`; final AWS runs are under `results/raw/{fdev,f}_*`.

#### Reproduce

On a GPU host after setup:

```bash
bash scripts/pressure_check.sh       # where the cache thrashes: RAM cache 0 / 1 / 2 / 8 GiB
bash scripts/phase2_final.sh         # dev caps + held-out evaluation, 3 repeats (~6 h on an L4)
python -m analysis.phase2_report     # tables and figures -> results/phase2_final/
python -m evaluation.judge_writing --model <judge> --run results/raw/<run>      # needs OPENAI_BASE_URL, OPENAI_API_KEY
python -m evaluation.compare_quality --ref results/raw/<baseline run> --run results/raw/<policy run>
```

A single run: `python -m scripts.phase1_fifo --workload <jsonl> --prefix <name> --k 4 --repeats 1 --np 4 --ctx 16384 --cache-ram 1024 --policies memaware`. For a fixed cap, use `--policies fifo_capped --max-active N`.

## Documentation and results

- [Phase 2 KV cost notes](docs/phase2_kv_costs.md): keep in GPU vs restore from RAM vs recompute vs SSD, and why SSD is not used.
- [Phase 2 retention, resume-priority and placement experiments](docs/phase2_experiment.md): rules, run commands and all throughput tables for experiments 2–4.
- [Phase 2 final results](results/phase2_final/): averaged tables and figures.
- [Phase 1 protocol](docs/phase1_protocol.md): controlled comparison procedure and metric definitions.
- [Experiment matrix](docs/phase1_experiment_matrix.md): run configurations and reporting commands.
- [Phase 1 measurements](docs/phase1_results.md): detailed results, plots, interpretation, and exploratory v1 observations.
- [56 follow-up sweeps](results/phase1_followup_56/README.md): one detailed Markdown report, all five sweep report sets, and links to every raw run.
- [Phase 1 report draft](docs/phase1_report.tex): writeup and milestone appendix.
- [Generated reports](results/): raw data, per-group CSVs, and curves for the core, tool-delay, arrival-rate, context, output, and RAM-cache sweeps.
