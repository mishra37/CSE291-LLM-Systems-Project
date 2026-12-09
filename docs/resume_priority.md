# Resume priority with aging

Implementation: [scheduler/resume_priority.py](../scheduler/resume_priority.py).
This Phase 2 policy changes the order of ready model requests. It releases
request capacity during tool waits and lets llama.cpp select the server slot.
It does not reserve slots or provide a memory bound itself.

## Dispatch rule

`resume_priority_aging` dispatches whenever one of K request workers is free:

1. If any ready request has waited at least `--aging-s`, dispatch the oldest
   such request, regardless of whether it is a first or returning step.
2. Otherwise dispatch the oldest returning request (`step > 0`).
3. Otherwise dispatch the oldest first request (`step == 0`).

The two queues preserve FIFO order, including ties. Aging is recomputed at
dispatch time; it never interrupts inference. The threshold measures time in
the ready queue, excluding tool waits and task admission. It is a promotion
threshold, not an upper bound on latency: busy requests and older queued work
can still delay dispatch. With finite request service times, newer arrivals
cannot continually overtake an aged request.

`resume_priority` is the ablation that always favors returning requests,
without age promotion. `--aging-s 0` on the aging policy gives FIFO request
dispatch and is a useful control. The default 2 seconds is an initial pilot
setting, not a tuned value.

Both policies inherit the optional `--max-active` cap from `fifo_capped`.
Without it, admission is unlimited. The cap limits active multistep agents;
single-call tasks bypass it. Use the same cap for `fifo_capped` and the priority
policies to isolate the effect of request ordering. This is independent of
the token-budget admission policy in `memaware` and the proposed selective
slot-release policy.

## Hypothesis and limitations

Resuming agents sooner may preserve reusable context and finish workflows
sooner, reducing the active context working set. Cache reuse, RAM use, and
throughput must be measured; priority alone does not guarantee a cache hit.
The no-aging variant may penalize new tasks. Under sustained heavy queueing,
the aging variant may behave much like FIFO. With no returning steps, both
variants reduce to FIFO. These are useful cases where little benefit is expected.

## Controlled pilot

From the repository root on the GPU host, first generate the fixed workload
and preview the four-policy comparison. Every executed run gets a fresh server
and the same warm-up. Use a new prefix for each experiment.

```bash
PY=~/llmsys/venv/bin/python
$PY -m scripts.select_validation
$PY -m scripts.phase1_fifo \
  --workload workloads/generated/validation_v2_60.jsonl \
  --prefix resume_pilot --k 4 --repeats 1 --np 4 --ctx 16384 \
  --cache-ram 1024 --aging-s 2 \
  --policies fifo_request fifo_task resume_priority resume_priority_aging --dry-run
```

Remove `--dry-run` to execute. For a matched admission comparison, use a second
new prefix with `--policies fifo_capped resume_priority resume_priority_aging`
and the same `--max-active` value selected on development workloads. Freeze K,
cap, and aging threshold before evaluation. Do not reuse the threshold-tuning
workloads to claim held-out performance.

Aggregate the completed pilot, explicitly requiring all four policies:

```bash
$PY -m analysis.phase1_report --prefix resume_pilot --out results/resume_pilot \
  --policies fifo_request fifo_task resume_priority resume_priority_aging
```

The default reporting policy set remains the two FIFOs for reproducing Phase 1.

## Measurements

Existing `requests.csv` records each task ID, step, queue time, generated and
cached tokens, and status. Compare step 0 versus later steps to measure the
trade-off between first-request wait and returning-request wait. Continue
reporting admission wait separately: an agent cap delays work before it reaches
the ready queue.

New `dispatches.csv` records task ID, step, dispatch reason (`aged`, `resume`,
or `new`), enqueue/dispatch timestamps, queue time, and remaining queue lengths.
`summary.json.scheduler` records the effective aging threshold, dispatch count,
aged-dispatch count, and dispatch-selection/logging CPU time. Admission-decision
time remains separate. These timings exclude inference and condition-variable
waiting; they are not a measurement of every Python/event-loop overhead.
The experiment driver also records the aging threshold in `deployment.json`.

Report completed and correct tasks/s, output tokens and truncations, first and
returning request p50/p95 waits, per-family task p95, resumed prompt recomputation,
active-agent count, peak GPU memory and server RSS, and decision overhead. Use
identical inputs, outputs caps, arrival schedules, model, and runtime per pair.
Quality judging happens after timed replay.

## Verification

```bash
python -m unittest discover -s tests -p test_resume_priority.py -v
python -m unittest discover -s tests -p test_fixed_runner.py -v
```

Tests cover priority ordering, threshold promotion, FIFO equivalence at zero
threshold, request concurrency, cancellation, client exceptions, and fixed
admission. Runner integration replays all 80 tasks against a local HTTP mock
under both new policies and verifies 252 model requests, 172 tool calls, complete
outputs, and dispatch records. These checks establish software behavior;
GPU performance and model-quality claims require live experiments.
