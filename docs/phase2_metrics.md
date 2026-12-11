# Phase 2 results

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
with scored placement. In final-step rows, arrows compare RAM-budget FIFO
with RAM-budget FIFO plus final-step priority.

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
| Host-cache pressure | DataHub 1 GiB budget | 0.5k-token document agents, 2 s waits, 1 GiB, K=4 | DataHub RAM-budget admission | 0.655 | 0.451 | 0.649 (cap 6) | 0.780 |
| Host-cache pressure | DataHub 1 GiB budget | 2.5k-token document agents, 2 s waits, 1 GiB (development), K=4 | DataHub RAM-budget admission | 0.361 | 0.374 | 0.505 (cap 6) | 0.458 |
| Host-cache pressure | DataHub 1 GiB budget | 1.5k-token document agents, 2 s waits, 1 GiB, K=4 | DataHub RAM-budget admission | 0.466 | 0.409 | 0.574 (cap 6) | 0.641 |
| Host-cache pressure | DataHub 1 GiB budget | Mixed 60 tasks, 0.5 tasks/s, 1 GiB, K=4 | DataHub RAM-budget admission | 0.346 | 0.261 | 0.322 (cap 6) | 0.340 |
| Host-cache pressure | DataHub 1 GiB budget | Mixed 60 tasks, batch, 1 GiB, K=4 | DataHub RAM-budget admission | 0.445 | 0.303 | 0.394 (cap 6) | 0.426 |
| Host-cache pressure | DataHub 2 GiB budget | 0.5k-token document agents, 2 s waits, 2 GiB, K=4 | DataHub RAM-budget admission | 0.819 | 0.451 | 0.799 (cap 10) | 0.791 |
| Host-cache pressure | DataHub 2 GiB budget | 2.5k-token document agents, 2 s waits, 2 GiB (development), K=4 | DataHub RAM-budget admission | 0.361 | 0.374 | 0.565 (cap 10) | 0.565 |
| Host-cache pressure | DataHub 2 GiB budget | 1.5k-token document agents, 2 s waits, 2 GiB, K=4 | DataHub RAM-budget admission | 0.467 | 0.409 | 0.669 (cap 10) | 0.661 |
| Host-cache pressure | DataHub 2 GiB budget | Mixed 60 tasks, 0.5 tasks/s, 2 GiB, K=4 | DataHub RAM-budget admission | 0.346 | 0.261 | 0.339 (cap 10) | 0.345 |
| Host-cache pressure | DataHub 2 GiB budget | Mixed 60 tasks, batch, 2 GiB, K=4 | DataHub RAM-budget admission | 0.458 | 0.300 | 0.419 (cap 10) | 0.424 |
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
| Ready final-step priority | Long-context burst | 20 long-context agents, K=4, 1 GiB cache | AWS RAM-budget admission | - | - | - | 0.387 → 0.386 |
| Ready final-step priority | Mixed-family burst | Mixed 20-task burst, K=4, 1 GiB cache | AWS RAM-budget admission | - | - | - | 0.299 → 0.308 |
| Ready final-step priority | Staggered decode contention | 10 agents and 16 generation tasks, K=4, 1 GiB cache | AWS RAM-budget admission | - | - | - | 0.333 → 0.334 |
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
Fixed active-agent caps were evaluated in the RAM-budget admission runs. The separate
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

### RAM-budget admission on DataHub (earlier, one run each)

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

## Full metric results

Expand an experiment to see its saved per-run measurements. Values are recorded as published by each report. A dash means the source did not supply a value. Latencies and waits are in seconds unless marked ms or us. GPU memory and server RSS are sampled. Per-family reports and raw traces retain finer-grained measurements. Semantic writing scores are included only where a saved judgment exists.

<details>
<summary>Phase 1 core (18 runs)</summary>

[Per-run CSV](../results/phase1_v2_batch/runs.csv) and [per-family CSV](../results/phase1_v2_batch/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_v2_batch_r1_k1_fifo_request | 60 | 60 | 0 | 1.0 | 187.3621 | 439.2512 | 443.0318 | 179.6842 | 406.2381 | 0.0 | {"ok": 60} | 443.84 | 0.13518 | 0.07435 | 158.8302 | 160.9051 | 0.6543 | 0 | 0 | 388.34 | 9.168 |
| phase1_v2_batch_r1_k1_fifo_task | 60 | 60 | 0 | 1.0 | 129.7272 | 588.3106 | 637.8518 | 118.6332 | 569.6839 | 569.6839 | {"ok": 60} | 656.94 | 0.09133 | 0.04719 | 0.0 | 6.8469 | 0.5236 | 0 | 0 | 591.302 | 9.198 |
| phase1_v2_batch_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 145.5362 | 383.7345 | 387.0473 | 133.0252 | 331.3809 | 0.0 | {"ok": 60} | 387.12 | 0.15499 | 0.08524 | 112.3436 | 117.4693 | 0.6888 | 0 | 0 | 382.328 | 10.31 |
| phase1_v2_batch_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 79.0997 | 321.2518 | 349.2376 | 64.898 | 303.5191 | 303.5191 | {"ok": 60} | 362.24 | 0.16564 | 0.08834 | 0.0 | 6.4172 | 0.593 | 0 | 0 | 357.041 | 10.237 |
| phase1_v2_batch_r1_k4_fifo_request | 60 | 60 | 0 | 1.0 | 75.4815 | 188.4666 | 189.2762 | 64.2497 | 136.6913 | 0.0 | {"ok": 60} | 189.33 | 0.31691 | 0.1743 | 61.5022 | 64.8477 | 1.0066 | 0 | 0 | 176.078 | 10.337 |
| phase1_v2_batch_r1_k4_fifo_task | 60 | 60 | 0 | 1.0 | 54.4015 | 212.9704 | 229.0051 | 41.4068 | 189.245 | 189.245 | {"ok": 60} | 242.81 | 0.24711 | 0.12767 | 0.0 | 8.3328 | 0.6303 | 0 | 0 | 236.63 | 10.231 |
| phase1_v2_batch_r2_k1_fifo_request | 60 | 60 | 0 | 1.0 | 186.9005 | 439.3704 | 443.2332 | 179.2139 | 406.2058 | 0.0 | {"ok": 60} | 444.06 | 0.13512 | 0.07431 | 158.4013 | 160.4745 | 0.6776 | 0 | 0 | 396.302 | 9.212 |
| phase1_v2_batch_r2_k1_fifo_task | 60 | 60 | 0 | 1.0 | 130.4703 | 588.6381 | 638.1542 | 119.3818 | 570.0374 | 570.0374 | {"ok": 60} | 657.22 | 0.09129 | 0.04717 | 0.0 | 6.8308 | 0.5505 | 0 | 0 | 577.229 | 9.289 |
| phase1_v2_batch_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 145.4939 | 383.4779 | 386.7713 | 132.9805 | 331.2351 | 0.0 | {"ok": 60} | 386.84 | 0.1551 | 0.08531 | 112.2311 | 117.3545 | 0.6804 | 0 | 0 | 379.621 | 10.276 |
| phase1_v2_batch_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 79.0826 | 321.0838 | 349.7077 | 64.8314 | 301.4963 | 301.4963 | {"ok": 60} | 363.41 | 0.1651 | 0.0853 | 0.0 | 6.4286 | 0.5916 | 0 | 0 | 360.156 | 10.247 |
| phase1_v2_batch_r2_k4_fifo_request | 60 | 60 | 0 | 1.0 | 71.2781 | 184.2008 | 185.1438 | 61.3248 | 133.2029 | 0.0 | {"ok": 60} | 185.31 | 0.32378 | 0.16729 | 57.6184 | 60.6848 | 1.1173 | 0 | 0 | 176.492 | 10.582 |
| phase1_v2_batch_r2_k4_fifo_task | 60 | 60 | 0 | 1.0 | 55.1636 | 209.7618 | 223.4449 | 41.7726 | 184.6009 | 184.6009 | {"ok": 60} | 234.36 | 0.25602 | 0.13228 | 0.0 | 8.8092 | 0.7368 | 0 | 0 | 235.795 | 10.13 |
| phase1_v2_batch_r3_k1_fifo_request | 60 | 60 | 0 | 1.0 | 187.285 | 438.4063 | 442.2734 | 179.6022 | 405.2743 | 0.0 | {"ok": 60} | 443.1 | 0.13541 | 0.07448 | 158.9386 | 161.0153 | 0.6855 | 0 | 0 | 392.744 | 9.176 |
| phase1_v2_batch_r3_k1_fifo_task | 60 | 60 | 0 | 1.0 | 130.2967 | 588.6117 | 637.984 | 119.2381 | 570.0387 | 570.0387 | {"ok": 60} | 657.0 | 0.09132 | 0.04718 | 0.0 | 6.8264 | 0.5429 | 0 | 0 | 578.018 | 9.242 |
| phase1_v2_batch_r3_k2_fifo_request | 60 | 60 | 0 | 1.0 | 145.2306 | 384.4771 | 387.7876 | 132.7321 | 331.9676 | 0.0 | {"ok": 60} | 387.86 | 0.15469 | 0.08508 | 112.0656 | 117.199 | 0.6887 | 0 | 0 | 383.968 | 10.266 |
| phase1_v2_batch_r3_k2_fifo_task | 60 | 60 | 0 | 1.0 | 79.2464 | 316.5443 | 344.2852 | 65.0046 | 298.7219 | 298.7219 | {"ok": 60} | 356.95 | 0.16809 | 0.08965 | 0.0 | 6.4369 | 0.593 | 0 | 0 | 351.55 | 10.246 |
| phase1_v2_batch_r3_k4_fifo_request | 60 | 60 | 0 | 1.0 | 72.7899 | 182.0975 | 183.1561 | 62.4197 | 132.5151 | 0.0 | {"ok": 60} | 183.33 | 0.32728 | 0.16364 | 58.9266 | 61.8587 | 0.8798 | 0 | 0 | 166.421 | 10.32 |
| phase1_v2_batch_r3_k4_fifo_task | 60 | 60 | 0 | 1.0 | 52.8974 | 204.9383 | 222.3103 | 40.043 | 182.6372 | 182.6372 | {"ok": 60} | 235.06 | 0.25525 | 0.13614 | 0.0 | 8.355 | 0.7282 | 0 | 0 | 234.339 | 10.122 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_v2_batch_r1_k1_fifo_request | 5920.9 | 867.6 | 5908.9 | 843.3 | 141259 | 16361 |
| phase1_v2_batch_r1_k1_fifo_task | 5916.9 | 851.5 | 5908.9 | 843.1 | 52186 | 105122 |
| phase1_v2_batch_r1_k2_fifo_request | 5922.9 | 873.0 | 5908.9 | 843.3 | 145941 | 12773 |
| phase1_v2_batch_r1_k2_fifo_task | 5916.9 | 860.4 | 5908.9 | 843.2 | 52788 | 104795 |
| phase1_v2_batch_r1_k4_fifo_request | 5924.9 | 875.6 | 5908.9 | 843.5 | 144896 | 13086 |
| phase1_v2_batch_r1_k4_fifo_task | 5916.9 | 865.5 | 5912.9 | 843.4 | 53053 | 105375 |
| phase1_v2_batch_r2_k1_fifo_request | 5920.9 | 867.6 | 5908.9 | 843.3 | 141259 | 16361 |
| phase1_v2_batch_r2_k1_fifo_task | 5916.9 | 851.9 | 5908.9 | 843.2 | 52186 | 105122 |
| phase1_v2_batch_r2_k2_fifo_request | 5922.9 | 872.8 | 5908.9 | 843.4 | 145941 | 12773 |
| phase1_v2_batch_r2_k2_fifo_task | 5916.9 | 860.5 | 5908.9 | 843.2 | 52789 | 104888 |
| phase1_v2_batch_r2_k4_fifo_request | 5924.9 | 874.2 | 5912.9 | 843.7 | 145937 | 12090 |
| phase1_v2_batch_r2_k4_fifo_task | 5916.9 | 864.6 | 5908.9 | 843.3 | 53042 | 103339 |
| phase1_v2_batch_r3_k1_fifo_request | 5920.9 | 867.5 | 5908.9 | 843.1 | 141259 | 16361 |
| phase1_v2_batch_r3_k1_fifo_task | 5916.9 | 851.8 | 5908.9 | 843.1 | 52186 | 105122 |
| phase1_v2_batch_r3_k2_fifo_request | 5922.9 | 873.1 | 5908.9 | 843.3 | 145941 | 12773 |
| phase1_v2_batch_r3_k2_fifo_task | 5916.9 | 860.4 | 5908.9 | 843.3 | 52780 | 103638 |
| phase1_v2_batch_r3_k4_fifo_request | 5924.9 | 874.2 | 5908.9 | 843.5 | 145082 | 12503 |
| phase1_v2_batch_r3_k4_fifo_task | 5916.9 | 864.8 | 5908.9 | 843.4 | 53042 | 104944 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_v2_batch_r1_k1_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 20752 | 109.0 | 353.15 | 0 | 73 | 0 | 46.7556 |
| phase1_v2_batch_r1_k1_fifo_task | 31 | 50 | 0.62 | 10 | 5 | 20662 | 107.5 | 353.15 | 0 | 75 | 0 | 31.4519 |
| phase1_v2_batch_r1_k2_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 21500 | 128.0 | 342.7 | 0 | 82 | 2 | 55.5383 |
| phase1_v2_batch_r1_k2_fifo_task | 32 | 50 | 0.64 | 10 | 4 | 20998 | 110.5 | 306.6 | 0 | 74 | 0 | 57.9671 |
| phase1_v2_batch_r1_k4_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 20929 | 125.0 | 337.0 | 0 | 79 | 1 | 110.5424 |
| phase1_v2_batch_r1_k4_fifo_task | 31 | 50 | 0.62 | 10 | 5 | 20992 | 127.5 | 326.55 | 0 | 80 | 0 | 86.4544 |
| phase1_v2_batch_r2_k1_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 20752 | 109.0 | 353.15 | 0 | 73 | 0 | 46.7324 |
| phase1_v2_batch_r2_k1_fifo_task | 31 | 50 | 0.62 | 10 | 5 | 20662 | 107.5 | 353.15 | 0 | 75 | 0 | 31.4385 |
| phase1_v2_batch_r2_k2_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 21500 | 128.0 | 342.7 | 0 | 82 | 2 | 55.5785 |
| phase1_v2_batch_r2_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 20986 | 110.0 | 306.6 | 0 | 75 | 0 | 57.7474 |
| phase1_v2_batch_r2_k4_fifo_request | 31 | 50 | 0.62 | 10 | 4 | 20824 | 122.0 | 350.3 | 0 | 80 | 0 | 112.3739 |
| phase1_v2_batch_r2_k4_fifo_task | 31 | 50 | 0.62 | 10 | 5 | 20200 | 100.5 | 332.25 | 0 | 69 | 1 | 86.1922 |
| phase1_v2_batch_r3_k1_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 20752 | 109.0 | 353.15 | 0 | 73 | 0 | 46.8337 |
| phase1_v2_batch_r3_k1_fifo_task | 31 | 50 | 0.62 | 10 | 5 | 20662 | 107.5 | 353.15 | 0 | 75 | 0 | 31.449 |
| phase1_v2_batch_r3_k2_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 21500 | 128.0 | 342.7 | 0 | 82 | 2 | 55.4324 |
| phase1_v2_batch_r3_k2_fifo_task | 32 | 50 | 0.64 | 10 | 4 | 20520 | 100.0 | 306.6 | 0 | 66 | 0 | 57.487 |
| phase1_v2_batch_r3_k4_fifo_request | 30 | 50 | 0.6 | 10 | 4 | 20837 | 121.0 | 352.2 | 0 | 75 | 0 | 113.6584 |
| phase1_v2_batch_r3_k4_fifo_task | 32 | 50 | 0.64 | 10 | 5 | 20814 | 117.5 | 332.25 | 0 | 78 | 1 | 88.5476 |

</details>

<details>
<summary>Phase 1 delay sweep (12 runs)</summary>

[Per-run CSV](../results/phase1_followup_56/delay/runs.csv) and [per-family CSV](../results/phase1_followup_56/delay/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_delay_0_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 137.474 | 361.7948 | 364.0635 | 127.5104 | 325.9229 | 0.0 | {"ok": 60} | 364.08 | 0.1648 | 0.08789 | 105.3378 | 109.9885 | 0.7216 | 0 | 0 | 394.536 | 10.428 |
| phase1_delay_0_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 75.5353 | 221.5369 | 237.8195 | 64.6144 | 209.7126 | 209.7126 | {"ok": 60} | 244.22 | 0.24568 | 0.12693 | 0.0 | 6.4258 | 0.5822 | 0 | 0 | 250.628 | 10.247 |
| phase1_delay_0_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 191.363 | 411.3141 | 414.7587 | 178.1078 | 377.7085 | 0.0 | {"ok": 60} | 415.16 | 0.14452 | 0.07708 | 155.7652 | 160.8833 | 0.8086 | 0 | 0 | 442.533 | 9.983 |
| phase1_delay_0_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 75.7501 | 222.0428 | 238.3892 | 64.8269 | 210.1884 | 210.1884 | {"ok": 60} | 244.82 | 0.24508 | 0.12662 | 0.0 | 6.4339 | 0.5889 | 0 | 0 | 247.635 | 10.236 |
| phase1_delay_2_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 191.6514 | 413.1664 | 416.5909 | 176.3362 | 365.3313 | 0.0 | {"ok": 60} | 416.99 | 0.14389 | 0.07674 | 156.0623 | 161.1946 | 0.8341 | 0 | 0 | 423.683 | 9.978 |
| phase1_delay_2_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 76.5864 | 320.5926 | 348.5758 | 64.6221 | 302.7358 | 302.7358 | {"ok": 60} | 361.33 | 0.16605 | 0.09133 | 0.0 | 6.4147 | 0.6035 | 0 | 0 | 368.922 | 10.491 |
| phase1_delay_2_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 138.6574 | 363.3028 | 365.5585 | 126.656 | 313.4032 | 0.0 | {"ok": 60} | 365.57 | 0.16413 | 0.08753 | 106.3977 | 111.0584 | 0.7148 | 0 | 0 | 361.55 | 10.507 |
| phase1_delay_2_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 78.5555 | 318.5084 | 345.8782 | 64.3284 | 299.2626 | 299.2626 | {"ok": 60} | 357.27 | 0.16794 | 0.08677 | 0.0 | 6.4002 | 0.5763 | 0 | 0 | 357.442 | 10.088 |
| phase1_delay_8_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 139.0928 | 364.838 | 367.54 | 121.0482 | 272.6691 | 0.0 | {"ok": 60} | 367.58 | 0.16323 | 0.08706 | 106.8542 | 111.5442 | 0.7346 | 0 | 0 | 316.644 | 10.454 |
| phase1_delay_8_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 85.0275 | 643.5716 | 706.5201 | 64.8594 | 600.5112 | 600.5112 | {"ok": 60} | 736.64 | 0.08145 | 0.04344 | 0.0 | 6.4282 | 0.5861 | 0 | 0 | 710.337 | 10.133 |
| phase1_delay_8_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 144.5981 | 382.3181 | 385.5706 | 126.1517 | 288.134 | 0.0 | {"ok": 60} | 385.64 | 0.15559 | 0.08557 | 111.3602 | 116.4694 | 0.6671 | 0 | 0 | 338.759 | 10.272 |
| phase1_delay_8_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 83.6427 | 642.6706 | 706.3457 | 62.2749 | 599.3091 | 599.3091 | {"ok": 60} | 736.98 | 0.08141 | 0.04478 | 0.0 | 7.9266 | 0.5962 | 0 | 0 | 743.002 | 10.397 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_delay_0_r1_k2_fifo_request | 5922.9 | 873.1 | 5912.9 | 843.5 | 143219 | 13740 |
| phase1_delay_0_r1_k2_fifo_task | 5916.9 | 860.6 | 5908.9 | 843.4 | 52864 | 105236 |
| phase1_delay_0_r2_k2_fifo_request | 5922.9 | 872.9 | 5908.9 | 843.7 | 143266 | 14493 |
| phase1_delay_0_r2_k2_fifo_task | 5916.9 | 860.7 | 5908.9 | 843.3 | 52864 | 105236 |
| phase1_delay_2_r1_k2_fifo_request | 5922.9 | 872.7 | 5908.9 | 843.7 | 143266 | 14493 |
| phase1_delay_2_r1_k2_fifo_task | 5916.9 | 859.8 | 5908.9 | 843.3 | 52788 | 105060 |
| phase1_delay_2_r2_k2_fifo_request | 5922.9 | 873.2 | 5912.9 | 843.5 | 143219 | 13740 |
| phase1_delay_2_r2_k2_fifo_task | 5916.9 | 859.8 | 5908.9 | 843.2 | 52785 | 104281 |
| phase1_delay_8_r1_k2_fifo_request | 5922.9 | 873.0 | 5912.9 | 843.5 | 143219 | 13740 |
| phase1_delay_8_r1_k2_fifo_task | 5916.9 | 859.7 | 5908.9 | 843.2 | 52804 | 105565 |
| phase1_delay_8_r2_k2_fifo_request | 5922.9 | 872.8 | 5908.9 | 843.3 | 145940 | 12774 |
| phase1_delay_8_r2_k2_fifo_task | 5916.9 | 860.3 | 5912.9 | 843.3 | 52802 | 104561 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_delay_0_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 5 | 20724 | 111.5 | 340.8 | 0 | 74 | 1 | 56.9216 |
| phase1_delay_0_r1_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 21222 | 126.5 | 306.6 | 0 | 80 | 0 | 86.8971 |
| phase1_delay_0_r2_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 20859 | 121.0 | 358.85 | 0 | 78 | 0 | 50.2433 |
| phase1_delay_0_r2_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 21222 | 126.5 | 306.6 | 0 | 80 | 0 | 86.6841 |
| phase1_delay_2_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 20859 | 121.0 | 358.85 | 0 | 78 | 0 | 50.0228 |
| phase1_delay_2_r1_k2_fifo_task | 33 | 50 | 0.66 | 10 | 5 | 20929 | 110.0 | 306.6 | 0 | 74 | 1 | 57.9221 |
| phase1_delay_2_r2_k2_fifo_request | 32 | 50 | 0.64 | 10 | 5 | 20724 | 111.5 | 340.8 | 0 | 74 | 1 | 56.6896 |
| phase1_delay_2_r2_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 20744 | 101.5 | 306.6 | 0 | 71 | 0 | 58.0625 |
| phase1_delay_8_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 5 | 20724 | 111.5 | 340.8 | 0 | 74 | 1 | 56.3796 |
| phase1_delay_8_r1_k2_fifo_task | 32 | 50 | 0.64 | 10 | 4 | 21133 | 119.5 | 306.6 | 0 | 77 | 0 | 28.6884 |
| phase1_delay_8_r2_k2_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 21500 | 128.0 | 342.7 | 0 | 82 | 2 | 55.7515 |
| phase1_delay_8_r2_k2_fifo_task | 33 | 50 | 0.66 | 10 | 3 | 20705 | 105.5 | 379.75 | 0 | 75 | 0 | 28.0944 |

</details>

<details>
<summary>Phase 1 rate sweep (12 runs)</summary>

[Per-run CSV](../results/phase1_followup_56/rate/runs.csv) and [per-family CSV](../results/phase1_followup_56/rate/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_rate_100_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 89.1084 | 268.5521 | 269.9452 | 77.1342 | 223.4765 | 0.0 | {"ok": 60} | 315.79 | 0.19 | 0.09817 | 51.351 | 53.5703 | 0.6886 | 0 | 0 | 2283635.0 | 1.0 |
| phase1_rate_100_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 59.3607 | 272.8773 | 297.5008 | 46.6038 | 253.461 | 253.461 | {"ok": 60} | 366.78 | 0.16359 | 0.08452 | 0.0 | 7.5908 | 0.5452 | 0 | 0 | - | - |
| phase1_rate_100_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 89.0401 | 269.77 | 271.1095 | 77.0444 | 224.4589 | 0.0 | {"ok": 60} | 316.9 | 0.18933 | 0.09782 | 51.23 | 53.5104 | 0.6831 | 0 | 0 | 2293973.0 | 1.0 |
| phase1_rate_100_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 57.1413 | 270.1203 | 295.3095 | 44.9956 | 250.9978 | 250.9978 | {"ok": 60} | 366.12 | 0.16388 | 0.08467 | 0.0 | 7.3418 | 0.5247 | 0 | 0 | - | - |
| phase1_rate_25_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 35.4967 | 209.0436 | 220.0124 | 23.1266 | 168.6568 | 0.0 | {"ok": 60} | 409.71 | 0.14645 | 0.07322 | 35.8719 | 39.7434 | 0.7118 | 0 | 0 | 1695910.0 | 1.0 |
| phase1_rate_25_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 31.1905 | 168.824 | 188.1882 | 19.191 | 153.6431 | 153.6431 | {"ok": 60} | 435.91 | 0.13764 | 0.0757 | 0.0 | 6.54 | 0.5133 | 0 | 0 | - | - |
| phase1_rate_25_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 33.2268 | 188.7092 | 210.3484 | 20.356 | 146.1737 | 0.0 | {"ok": 60} | 398.76 | 0.15047 | 0.08025 | 33.567 | 37.248 | 0.7191 | 0 | 0 | 1587906.0 | 1.0 |
| phase1_rate_25_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 31.7514 | 165.9547 | 183.5084 | 18.4094 | 147.064 | 147.064 | {"ok": 60} | 427.79 | 0.14026 | 0.0748 | 0.0 | 6.5471 | 0.5151 | 0 | 0 | 1533112.0 | 1.0 |
| phase1_rate_50_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 78.3425 | 237.6173 | 244.3724 | 61.9327 | 192.7122 | 0.0 | {"ok": 60} | 328.27 | 0.18278 | 0.09748 | 37.2877 | 40.6908 | 0.7442 | 0 | 0 | 2026506.0 | 1.0 |
| phase1_rate_50_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 48.3903 | 241.7223 | 265.2865 | 35.1746 | 223.251 | 223.251 | {"ok": 60} | 395.27 | 0.15179 | 0.07843 | 0.0 | 7.2358 | 0.5119 | 0 | 0 | - | - |
| phase1_rate_50_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 79.3329 | 243.5647 | 249.7354 | 63.9218 | 202.9254 | 0.0 | {"ok": 60} | 333.91 | 0.17969 | 0.09883 | 39.8143 | 43.6912 | 0.6663 | 0 | 0 | 2068626.0 | 1.0 |
| phase1_rate_50_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 50.6176 | 241.3106 | 264.0548 | 36.6357 | 223.5761 | 223.5761 | {"ok": 60} | 392.75 | 0.15277 | 0.08657 | 0.0 | 7.0935 | 0.5347 | 0 | 0 | - | - |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_rate_100_r1_k2_fifo_request | 5924.9 | 872.7 | 5908.9 | 843.2 | 143064 | 13617 |
| phase1_rate_100_r1_k2_fifo_task | 5916.9 | 859.7 | 5908.9 | 843.1 | 52813 | 103760 |
| phase1_rate_100_r2_k2_fifo_request | 5924.9 | 873.1 | 5908.9 | 843.3 | 143064 | 13617 |
| phase1_rate_100_r2_k2_fifo_task | 5916.9 | 860.9 | 5908.9 | 843.2 | 52817 | 103737 |
| phase1_rate_25_r1_k2_fifo_request | 5922.9 | 873.5 | 5908.9 | 843.3 | 138269 | 20441 |
| phase1_rate_25_r1_k2_fifo_task | 5916.9 | 859.2 | 5908.9 | 843.2 | 52808 | 105347 |
| phase1_rate_25_r2_k2_fifo_request | 5922.9 | 873.5 | 5908.9 | 843.2 | 136831 | 21233 |
| phase1_rate_25_r2_k2_fifo_task | 5916.9 | 859.0 | 5908.9 | 843.2 | 52779 | 103990 |
| phase1_rate_50_r1_k2_fifo_request | 5922.9 | 874.1 | 5908.9 | 843.3 | 140359 | 16910 |
| phase1_rate_50_r1_k2_fifo_task | 5916.9 | 860.3 | 5908.9 | 843.1 | 52807 | 106131 |
| phase1_rate_50_r2_k2_fifo_request | 5922.9 | 874.1 | 5908.9 | 843.2 | 139386 | 16731 |
| phase1_rate_50_r2_k2_fifo_task | 5916.9 | 858.9 | 5908.9 | 843.2 | 52797 | 105345 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_rate_100_r1_k2_fifo_request | 31 | 50 | 0.62 | 10 | 4 | 20697 | 100.5 | 356.95 | 0 | 69 | 0 | 65.5404 |
| phase1_rate_100_r1_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 20652 | 102.5 | 360.75 | 0 | 64 | 0 | 56.3062 |
| phase1_rate_100_r2_k2_fifo_request | 31 | 50 | 0.62 | 10 | 4 | 20697 | 100.5 | 356.95 | 0 | 69 | 0 | 65.3108 |
| phase1_rate_100_r2_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 20549 | 102.5 | 356.0 | 0 | 71 | 0 | 56.1264 |
| phase1_rate_25_r1_k2_fifo_request | 30 | 50 | 0.6 | 10 | 4 | 21396 | 128.0 | 326.55 | 0 | 88 | 0 | 52.2223 |
| phase1_rate_25_r1_k2_fifo_task | 33 | 50 | 0.66 | 10 | 4 | 21095 | 125.0 | 326.55 | 0 | 81 | 0 | 48.393 |
| phase1_rate_25_r2_k2_fifo_request | 32 | 50 | 0.64 | 10 | 5 | 21004 | 127.0 | 326.55 | 0 | 79 | 0 | 52.6733 |
| phase1_rate_25_r2_k2_fifo_task | 32 | 50 | 0.64 | 10 | 4 | 20724 | 105.5 | 326.55 | 0 | 68 | 0 | 48.4443 |
| phase1_rate_50_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 20817 | 109.5 | 356.95 | 0 | 76 | 0 | 63.4143 |
| phase1_rate_50_r1_k2_fifo_task | 31 | 50 | 0.62 | 10 | 4 | 21274 | 127.5 | 356.95 | 0 | 80 | 0 | 53.8214 |
| phase1_rate_50_r2_k2_fifo_request | 33 | 50 | 0.66 | 10 | 4 | 20566 | 104.0 | 356.95 | 0 | 71 | 0 | 61.5914 |
| phase1_rate_50_r2_k2_fifo_task | 34 | 50 | 0.68 | 10 | 4 | 21123 | 128.0 | 345.55 | 0 | 83 | 0 | 53.7823 |

</details>

<details>
<summary>Phase 1 context sweep (12 runs)</summary>

[Per-run CSV](../results/phase1_followup_56/context/runs.csv) and [per-family CSV](../results/phase1_followup_56/context/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_context_1500_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 146.4636 | 171.7555 | 175.1402 | 133.661 | 160.6392 | 0.0 | {"ok": 40} | 175.15 | 0.22838 | 0.0 | 55.6512 | 58.2066 | 1.1045 | 0 | 0 |
| phase1_context_1500_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 93.9848 | 170.7786 | 179.3032 | 85.0152 | 161.8003 | 161.8003 | {"ok": 40} | 179.31 | 0.22308 | 0.0 | 0.0 | 2.1849 | 0.885 | 0 | 0 |
| phase1_context_1500_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 145.5631 | 171.0612 | 174.4836 | 132.799 | 159.988 | 0.0 | {"ok": 40} | 174.49 | 0.22924 | 0.0 | 55.5703 | 58.315 | 1.1103 | 0 | 0 |
| phase1_context_1500_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 94.558 | 171.4403 | 179.9525 | 85.5225 | 162.4721 | 162.4721 | {"ok": 40} | 179.96 | 0.22227 | 0.0 | 0.0 | 2.2162 | 0.9011 | 0 | 0 |
| phase1_context_2500_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 175.5148 | 206.1546 | 210.144 | 160.947 | 193.3629 | 0.0 | {"ok": 40} | 210.15 | 0.19034 | 0.0 | 66.4999 | 69.9915 | 1.6651 | 0 | 0 |
| phase1_context_2500_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 100.9045 | 182.6213 | 191.6929 | 91.3452 | 173.0616 | 173.0616 | {"ok": 40} | 191.7 | 0.20866 | 0.0 | 0.0 | 2.7675 | 1.4238 | 0 | 0 |
| phase1_context_2500_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 174.5262 | 205.242 | 209.2641 | 160.0392 | 192.438 | 0.0 | {"ok": 40} | 209.27 | 0.19114 | 0.0 | 65.8405 | 69.5032 | 1.6554 | 0 | 0 |
| phase1_context_2500_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 100.5799 | 182.6653 | 191.7709 | 90.9996 | 173.06 | 173.06 | {"ok": 40} | 191.78 | 0.20857 | 0.0 | 0.0 | 2.7587 | 1.4204 | 0 | 0 |
| phase1_context_500_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 118.9221 | 139.9415 | 142.8698 | 107.7351 | 129.9739 | 0.0 | {"ok": 40} | 142.88 | 0.27996 | 0.0 | 45.1417 | 47.4721 | 0.5927 | 0 | 0 |
| phase1_context_500_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 88.0058 | 159.8006 | 167.7559 | 79.6035 | 151.4144 | 151.4144 | {"ok": 40} | 167.77 | 0.23842 | 0.0 | 0.0 | 1.6632 | 0.3745 | 0 | 0 |
| phase1_context_500_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 118.5707 | 139.3748 | 142.2661 | 107.417 | 129.4414 | 0.0 | {"ok": 40} | 142.28 | 0.28114 | 0.0 | 44.8791 | 47.0721 | 0.5827 | 0 | 0 |
| phase1_context_500_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 88.2966 | 160.1949 | 168.1463 | 79.8627 | 151.7984 | 151.7984 | {"ok": 40} | 168.16 | 0.23787 | 0.0 | 0.0 | 1.6705 | 0.3844 | 0 | 0 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_context_1500_r1_k2_fifo_request | 5916.9 | 863.8 | 5914.9 | 847.1 | 183527 | 2671 |
| phase1_context_1500_r1_k2_fifo_task | 5916.9 | 858.5 | 5914.9 | 845.9 | 62597 | 123601 |
| phase1_context_1500_r2_k2_fifo_request | 5916.9 | 863.8 | 5914.9 | 847.1 | 183527 | 2671 |
| phase1_context_1500_r2_k2_fifo_task | 5916.9 | 858.2 | 5914.9 | 847.2 | 62597 | 123601 |
| phase1_context_2500_r1_k2_fifo_request | 5916.9 | 870.8 | 5914.9 | 847.8 | 283607 | 2671 |
| phase1_context_2500_r1_k2_fifo_task | 5916.9 | 861.3 | 5914.9 | 847.9 | 96006 | 190271 |
| phase1_context_2500_r2_k2_fifo_request | 5916.9 | 869.4 | 5914.9 | 847.8 | 283607 | 2671 |
| phase1_context_2500_r2_k2_fifo_task | 5916.9 | 860.4 | 5914.9 | 846.2 | 96006 | 190271 |
| phase1_context_500_r1_k2_fifo_request | 5916.9 | 864.8 | 5914.9 | 846.4 | 83447 | 2671 |
| phase1_context_500_r1_k2_fifo_task | 5924.9 | 862.6 | 5914.9 | 845.5 | 29237 | 56881 |
| phase1_context_500_r2_k2_fifo_request | 5916.9 | 864.7 | 5914.9 | 846.4 | 83447 | 2671 |
| phase1_context_500_r2_k2_fifo_task | 5924.9 | 867.2 | 5914.9 | 846.4 | 29241 | 56874 |

**Output and quality**

| Run | correct | judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_context_1500_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 43.8481 |
| phase1_context_1500_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 42.8309 |
| phase1_context_1500_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 44.014 |
| phase1_context_1500_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 42.6762 |
| phase1_context_2500_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 36.5453 |
| phase1_context_2500_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 40.0626 |
| phase1_context_2500_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 36.699 |
| phase1_context_2500_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 40.0459 |
| phase1_context_500_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 53.7514 |
| phase1_context_500_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 45.777 |
| phase1_context_500_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 53.9781 |
| phase1_context_500_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 7680 | 64.0 | 64.0 | 0 | 80 | 40 | 45.6708 |

</details>

<details>
<summary>Phase 1 output sweep (12 runs)</summary>

[Per-run CSV](../results/phase1_followup_56/output/runs.csv) and [per-family CSV](../results/phase1_followup_56/output/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_output_128_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 27.6825 | 50.2722 | 52.7698 | 25.0429 | 47.6318 | 0.0 | {"ok": 40} | 52.78 | 0.75786 | 0.0 | 47.6318 | 50.2718 | 0.0888 | 0 | 0 |
| phase1_output_128_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 27.6835 | 50.2656 | 52.7663 | 25.0436 | 47.6247 | 47.6247 | {"ok": 40} | 52.78 | 0.75786 | 0.0 | 0.0 | 2.6421 | 0.0885 | 0 | 0 |
| phase1_output_128_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 27.8286 | 50.4278 | 52.9248 | 25.1757 | 47.7882 | 0.0 | {"ok": 40} | 52.93 | 0.75572 | 0.0 | 47.7882 | 50.4274 | 0.0905 | 0 | 0 |
| phase1_output_128_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 27.72 | 50.2991 | 52.8064 | 25.0811 | 47.6586 | 47.6586 | {"ok": 40} | 52.82 | 0.75729 | 0.0 | 0.0 | 2.6466 | 0.0884 | 0 | 0 |
| phase1_output_32_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 7.4859 | 13.5916 | 14.2601 | 6.7744 | 12.8754 | 0.0 | {"ok": 40} | 14.27 | 2.80308 | 0.0 | 12.8754 | 13.5912 | 0.09 | 0 | 0 |
| phase1_output_32_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 7.4649 | 13.5421 | 14.2076 | 6.7555 | 12.8311 | 12.8311 | {"ok": 40} | 14.22 | 2.81294 | 0.0 | 0.0 | 0.7154 | 0.088 | 0 | 0 |
| phase1_output_32_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 7.4625 | 13.541 | 14.2086 | 6.7523 | 12.8317 | 0.0 | {"ok": 40} | 14.22 | 2.81294 | 0.0 | 12.8317 | 13.5406 | 0.0883 | 0 | 0 |
| phase1_output_32_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 7.2379 | 13.3189 | 13.9862 | 6.5288 | 12.6077 | 12.6077 | {"ok": 40} | 14.0 | 2.85714 | 0.0 | 0.0 | 0.7114 | 0.0873 | 0 | 0 |
| phase1_output_512_r1_k2_fifo_request | 40 | 40 | 0 | 1.0 | 109.5686 | 198.8289 | 208.7522 | 99.1379 | 188.3761 | 0.0 | {"ok": 40} | 208.76 | 0.19161 | 0.0 | 188.3761 | 198.8284 | 0.0897 | 0 | 0 |
| phase1_output_512_r1_k2_fifo_task | 40 | 40 | 0 | 1.0 | 109.7235 | 199.0634 | 208.9922 | 99.2843 | 188.6291 | 188.6291 | {"ok": 40} | 209.0 | 0.19139 | 0.0 | 0.0 | 10.459 | 0.0897 | 0 | 0 |
| phase1_output_512_r2_k2_fifo_request | 40 | 40 | 0 | 1.0 | 109.7542 | 199.1309 | 209.0593 | 99.2937 | 188.6733 | 0.0 | {"ok": 40} | 209.07 | 0.19132 | 0.0 | 188.6733 | 199.1305 | 0.0908 | 0 | 0 |
| phase1_output_512_r2_k2_fifo_task | 40 | 40 | 0 | 1.0 | 109.7284 | 199.1164 | 209.0458 | 99.2732 | 188.6676 | 188.6676 | {"ok": 40} | 209.06 | 0.19133 | 0.0 | 0.0 | 10.462 | 0.0903 | 0 | 0 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_output_128_r1_k2_fifo_request | 5906.9 | 854.5 | 5906.9 | 849.3 | 2212 | 988 |
| phase1_output_128_r1_k2_fifo_task | 5906.9 | 852.9 | 5906.9 | 847.6 | 2209 | 991 |
| phase1_output_128_r2_k2_fifo_request | 5906.9 | 854.5 | 5906.9 | 849.3 | 2212 | 988 |
| phase1_output_128_r2_k2_fifo_task | 5906.9 | 852.8 | 5906.9 | 847.6 | 2209 | 991 |
| phase1_output_32_r1_k2_fifo_request | 5906.9 | 854.1 | 5906.9 | 849.4 | 2212 | 988 |
| phase1_output_32_r1_k2_fifo_task | 5906.9 | 852.3 | 5906.9 | 844.9 | 2209 | 991 |
| phase1_output_32_r2_k2_fifo_request | 5906.9 | 854.0 | 5906.9 | 849.3 | 2212 | 988 |
| phase1_output_32_r2_k2_fifo_task | 5910.9 | 856.1 | 5906.9 | 845.2 | 2209 | 991 |
| phase1_output_512_r1_k2_fifo_request | 5906.9 | 855.7 | 5906.9 | 849.4 | 2212 | 988 |
| phase1_output_512_r1_k2_fifo_task | 5906.9 | 853.9 | 5906.9 | 847.7 | 2209 | 991 |
| phase1_output_512_r2_k2_fifo_request | 5906.9 | 855.7 | 5906.9 | 849.4 | 2212 | 988 |
| phase1_output_512_r2_k2_fifo_task | 5906.9 | 853.9 | 5906.9 | 847.6 | 2209 | 991 |

**Output and quality**

| Run | correct | judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_output_128_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 5120 | 128.0 | 128.0 | 0 | 0 | 40 | 97.0064 |
| phase1_output_128_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 5120 | 128.0 | 128.0 | 0 | 0 | 40 | 97.0064 |
| phase1_output_128_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 5120 | 128.0 | 128.0 | 0 | 0 | 40 | 96.7315 |
| phase1_output_128_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 5120 | 128.0 | 128.0 | 0 | 0 | 40 | 96.933 |
| phase1_output_32_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 1280 | 32.0 | 32.0 | 0 | 0 | 40 | 89.6987 |
| phase1_output_32_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 1280 | 32.0 | 32.0 | 0 | 0 | 40 | 90.0141 |
| phase1_output_32_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 1280 | 32.0 | 32.0 | 0 | 0 | 40 | 90.0141 |
| phase1_output_32_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 1280 | 32.0 | 32.0 | 0 | 0 | 40 | 91.4286 |
| phase1_output_512_r1_k2_fifo_request | 0 | 0 | 40 | 0 | 20480 | 512.0 | 512.0 | 0 | 0 | 40 | 98.1031 |
| phase1_output_512_r1_k2_fifo_task | 0 | 0 | 40 | 0 | 20480 | 512.0 | 512.0 | 0 | 0 | 40 | 97.9904 |
| phase1_output_512_r2_k2_fifo_request | 0 | 0 | 40 | 0 | 20480 | 512.0 | 512.0 | 0 | 0 | 40 | 97.9576 |
| phase1_output_512_r2_k2_fifo_task | 0 | 0 | 40 | 0 | 20480 | 512.0 | 512.0 | 0 | 0 | 40 | 97.9623 |

</details>

<details>
<summary>Phase 1 cache sweep (8 runs)</summary>

[Per-run CSV](../results/phase1_followup_56/cache/runs.csv) and [per-family CSV](../results/phase1_followup_56/cache/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_cache_0_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 191.2311 | 411.7672 | 415.2164 | 175.9456 | 364.0622 | 0.0 | {"ok": 60} | 415.62 | 0.14436 | 0.07699 | 155.7201 | 160.8745 | 0.8096 | 0 | 0 | 423.402 | 10.001 |
| phase1_cache_0_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 79.04 | 319.9969 | 348.408 | 64.8286 | 300.41 | 300.41 | {"ok": 60} | 361.75 | 0.16586 | 0.09122 | 0.0 | 6.4063 | 0.5953 | 0 | 0 | 356.447 | 10.286 |
| phase1_cache_0_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 145.6906 | 383.8279 | 387.1497 | 133.2012 | 331.4606 | 0.0 | {"ok": 60} | 387.22 | 0.15495 | 0.08522 | 112.4884 | 117.6151 | 0.6897 | 0 | 0 | 378.42 | 10.329 |
| phase1_cache_0_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 78.515 | 322.4371 | 349.7173 | 64.5924 | 304.3921 | 304.3921 | {"ok": 60} | 361.36 | 0.16604 | 0.08855 | 0.0 | 6.3785 | 0.5942 | 0 | 0 | 355.841 | 10.23 |
| phase1_cache_8192_r1_k2_fifo_request | 60 | 60 | 0 | 1.0 | 142.9634 | 343.5252 | 345.1636 | 129.974 | 299.831 | 0.0 | {"ok": 60} | 345.58 | 0.17362 | 0.0926 | 108.6522 | 113.0959 | 0.8092 | 0 | 0 | 329.503 | 10.261 |
| phase1_cache_8192_r1_k2_fifo_task | 60 | 60 | 0 | 1.0 | 80.8023 | 327.1088 | 354.3539 | 70.9449 | 308.9175 | 308.9175 | {"ok": 60} | 365.8 | 0.16402 | 0.08475 | 0.0 | 8.2432 | 0.6469 | 0 | 0 | 351.199 | 10.314 |
| phase1_cache_8192_r2_k2_fifo_request | 60 | 60 | 0 | 1.0 | 142.623 | 342.6547 | 345.2616 | 129.6492 | 301.1675 | 0.0 | {"ok": 60} | 345.81 | 0.17351 | 0.09254 | 108.291 | 112.7439 | 0.8004 | 0 | 0 | 335.154 | 10.259 |
| phase1_cache_8192_r2_k2_fifo_task | 60 | 60 | 0 | 1.0 | 80.776 | 327.4882 | 355.063 | 70.8559 | 309.5214 | 309.5214 | {"ok": 60} | 367.58 | 0.16323 | 0.08978 | 0.0 | 8.2116 | 0.6482 | 0 | 0 | 353.24 | 10.292 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| phase1_cache_0_r1_k2_fifo_request | 5922.9 | 872.8 | 5908.9 | 843.7 | 143266 | 14493 |
| phase1_cache_0_r1_k2_fifo_task | 5916.9 | 860.5 | 5908.9 | 843.2 | 52785 | 104164 |
| phase1_cache_0_r2_k2_fifo_request | 5922.9 | 872.6 | 5908.9 | 843.3 | 145940 | 12774 |
| phase1_cache_0_r2_k2_fifo_task | 5916.9 | 860.6 | 5908.9 | 843.2 | 52792 | 104676 |
| phase1_cache_8192_r1_k2_fifo_request | 5916.9 | 4799.5 | 5912.9 | 844.8 | 54982 | 103218 |
| phase1_cache_8192_r1_k2_fifo_task | 5916.9 | 4950.9 | 5912.9 | 844.4 | 52219 | 104964 |
| phase1_cache_8192_r2_k2_fifo_request | 5916.9 | 4842.9 | 5912.9 | 844.8 | 54982 | 103218 |
| phase1_cache_8192_r2_k2_fifo_task | 5916.9 | 4909.3 | 5912.9 | 844.5 | 51993 | 105927 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| phase1_cache_0_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 20859 | 121.0 | 358.85 | 0 | 78 | 0 | 50.1877 |
| phase1_cache_0_r1_k2_fifo_task | 33 | 50 | 0.66 | 10 | 4 | 20858 | 110.0 | 306.6 | 0 | 71 | 0 | 57.6586 |
| phase1_cache_0_r2_k2_fifo_request | 33 | 50 | 0.66 | 10 | 5 | 21500 | 128.0 | 342.7 | 0 | 82 | 2 | 55.524 |
| phase1_cache_0_r2_k2_fifo_task | 32 | 50 | 0.64 | 10 | 4 | 21032 | 121.0 | 306.6 | 0 | 78 | 0 | 58.2023 |
| phase1_cache_8192_r1_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 21249 | 126.0 | 357.9 | 0 | 79 | 0 | 61.4879 |
| phase1_cache_8192_r1_k2_fifo_task | 31 | 50 | 0.62 | 10 | 3 | 21201 | 111.0 | 390.2 | 0 | 72 | 0 | 57.9579 |
| phase1_cache_8192_r2_k2_fifo_request | 32 | 50 | 0.64 | 10 | 4 | 21241 | 126.0 | 357.9 | 0 | 79 | 0 | 61.4239 |
| phase1_cache_8192_r2_k2_fifo_task | 33 | 50 | 0.66 | 10 | 3 | 21319 | 111.5 | 390.2 | 0 | 77 | 0 | 57.9983 |

</details>

<details>
<summary>Adaptive retention pilot (3 runs)</summary>

[Per-run CSV](../results/phase2_retention_pilot/pilot_report/runs.csv) and [per-family CSV](../results/phase2_retention_pilot/pilot_report/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_adaptive | 6 | 6 | 0 | 1.0 | 13.0295 | 13.7862 | 13.8171 | 3.7162 | 4.5552 | 0.0 | {"ok": 6} | 16.17 | 0.37106 | 0.0 | 1.7153 | 3.5342 | 0.3137 | 0 | 0 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 16.3963 | 17.1445 | 17.1715 | 5.3881 | 7.0867 | 0.0 | {"ok": 6} | 19.54 | 0.30706 | 0.0 | 2.555 | 5.1674 | 0.3119 | 0 | 0 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 15.6846 | 22.991 | 23.0296 | 7.316 | 14.6892 | 14.6892 | {"ok": 6} | 25.35 | 0.23669 | 0.0 | 0.0 | 1.6764 | 0.2258 | 0 | 0 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_adaptive | 5916.9 | 815.6 | 5914.9 | 803.4 | 12890 | 371 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_request | 5916.9 | 819.2 | 5914.9 | 805.2 | 12936 | 325 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_task | 5916.9 | 815.4 | 5914.9 | 803.6 | 4537 | 8724 |

**Output and quality**

| Run | correct | judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_adaptive | 0 | 0 | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 71.243 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_request | 0 | 0 | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 58.956 |
| retention_pilot_dev_c500_d2p0_a2p0_r1_k2_fifo_task | 0 | 0 | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.4438 |

</details>

<details>
<summary>Adaptive retention (87 runs)</summary>

[Per-run CSV](../results/phase2_retention_full/results/full_report/runs.csv) and [per-family CSV](../results/phase2_retention_full/results/full_report/types.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_request | 6 | 6 | 0 | 1.0 | 20.5474 | 22.7499 | 22.945 | 15.756 | 17.9637 | 0.0 | {"ok": 6} | 25.5 | 0.23529 | 0.0 | 6.9882 | 8.4644 | 0.2746 | 0 | 0 | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_task | 6 | 6 | 0 | 1.0 | 14.0352 | 22.7554 | 23.5308 | 9.6635 | 18.3791 | 18.3791 | {"ok": 6} | 26.23 | 0.22875 | 0.0 | 0.0 | 1.3832 | 0.1824 | 0 | 0 | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 16.4154 | 16.9493 | 16.98 | 8.8651 | 10.5419 | 0.0 | {"ok": 6} | 19.34 | 0.31024 | 0.0 | 4.2525 | 7.0069 | 0.3175 | 0 | 0 | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 8.9271 | 12.8484 | 12.879 | 3.9425 | 7.9388 | 7.9388 | {"ok": 6} | 15.23 | 0.39396 | 0.0 | 0.0 | 1.6853 | 0.2249 | 0 | 0 | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 9.8331 | 10.0544 | 10.0882 | 2.0382 | 2.2715 | 0.0 | {"ok": 6} | 12.11 | 0.49546 | 0.0 | 1.094 | 3.7929 | 0.3582 | 0 | 0 | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 6.8187 | 10.0413 | 10.1137 | 0.0 | 4.5572 | 4.5572 | {"ok": 6} | 12.27 | 0.489 | 0.0 | 0.0 | 2.3278 | 0.2364 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_request | 6 | 6 | 0 | 1.0 | 22.7967 | 25.0469 | 25.2464 | 2.4544 | 4.7085 | 0.0 | {"ok": 6} | 27.8 | 0.21583 | 0.0 | 3.6999 | 5.0906 | 0.2853 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_task | 6 | 6 | 0 | 1.0 | 68.3879 | 112.0165 | 115.8944 | 48.4922 | 92.1286 | 92.1286 | {"ok": 6} | 119.36 | 0.05027 | 0.0 | 0.0 | 1.395 | 0.1884 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 23.7363 | 24.4859 | 24.5087 | 0.7001 | 2.7917 | 0.0 | {"ok": 6} | 26.9 | 0.22305 | 0.0 | 2.1788 | 3.721 | 0.3142 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 39.7249 | 59.0432 | 59.0742 | 19.3383 | 38.7362 | 38.7362 | {"ok": 6} | 61.43 | 0.09767 | 0.0 | 0.0 | 1.6844 | 0.2282 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 23.1501 | 23.5551 | 23.5674 | 0.0 | 1.4672 | 0.0 | {"ok": 6} | 25.66 | 0.23383 | 0.0 | 0.6715 | 3.1092 | 0.3749 | 0 | 0 | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 21.3211 | 39.7601 | 39.7757 | 0.0 | 19.2608 | 19.2608 | {"ok": 6} | 42.2 | 0.14218 | 0.0 | 0.0 | 2.0802 | 0.2449 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_request | 6 | 6 | 0 | 1.0 | 29.2131 | 32.688 | 32.999 | 22.7719 | 26.2236 | 0.0 | {"ok": 6} | 35.58 | 0.16863 | 0.0 | 9.7988 | 11.8516 | 0.8132 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_task | 6 | 6 | 0 | 1.0 | 16.2414 | 26.4029 | 27.3071 | 11.2354 | 21.3844 | 21.3844 | {"ok": 6} | 30.03 | 0.1998 | 0.0 | 0.0 | 1.9427 | 0.7015 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 26.7915 | 28.5988 | 28.6903 | 15.2183 | 18.465 | 0.0 | {"ok": 6} | 30.76 | 0.19506 | 0.0 | 6.9479 | 11.0354 | 1.0341 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 10.954 | 16.1774 | 16.2732 | 4.842 | 10.0739 | 10.0739 | {"ok": 6} | 18.32 | 0.32751 | 0.0 | 0.0 | 2.7625 | 1.4292 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 19.3373 | 19.6994 | 19.765 | 4.5516 | 6.8991 | 0.0 | {"ok": 6} | 21.82 | 0.27498 | 0.0 | 3.578 | 8.3193 | 1.7009 | 0 | 0 | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 8.4671 | 12.411 | 12.5027 | 0.0 | 6.5097 | 6.5097 | {"ok": 6} | 14.57 | 0.41181 | 0.0 | 0.0 | 3.99 | 1.5356 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_request | 6 | 6 | 0 | 1.0 | 29.3788 | 32.8871 | 33.2011 | 7.4034 | 10.8873 | 0.0 | {"ok": 6} | 35.78 | 0.16769 | 0.0 | 5.9021 | 7.8326 | 0.8231 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_task | 6 | 6 | 0 | 1.0 | 70.5529 | 115.579 | 119.5808 | 50.0347 | 95.0709 | 95.0709 | {"ok": 6} | 123.08 | 0.04875 | 0.0 | 0.0 | 1.9389 | 0.6996 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 28.9078 | 30.7106 | 30.8023 | 1.8721 | 6.0462 | 0.0 | {"ok": 6} | 32.87 | 0.18254 | 0.0 | 4.679 | 7.0324 | 1.0299 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 41.9391 | 62.6338 | 62.7297 | 20.3426 | 41.0597 | 41.0597 | {"ok": 6} | 64.78 | 0.09262 | 0.0 | 0.0 | 2.7577 | 1.4145 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 30.0743 | 30.6492 | 30.7409 | 0.0 | 5.7725 | 0.0 | {"ok": 6} | 32.81 | 0.18287 | 0.0 | 2.3805 | 5.8046 | 1.6793 | 0 | 0 | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 23.9711 | 43.4183 | 43.5099 | 0.0 | 22.0147 | 22.0147 | {"ok": 6} | 45.58 | 0.13164 | 0.0 | 0.0 | 4.0291 | 1.5337 | 0 | 0 | - | - |
| retention_full_ramcal_c2500_d8p0_a2p0_r1_k4_adaptive | 8 | 8 | 0 | 1.0 | 30.8749 | 32.5891 | 32.6926 | 1.3246 | 4.2387 | 0.0 | {"ok": 8} | 34.89 | 0.22929 | 0.0 | 2.4082 | 6.4586 | 2.6048 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 4.3822 | 4.3988 | 4.3991 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.37 | 0.11035 | 0.0 | 0.0 | 1.3898 | 0.1815 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 4.38 | 4.3874 | 4.3884 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.37 | 0.11035 | 0.0 | 0.0 | 1.3846 | 0.1812 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 4.3796 | 4.3877 | 4.3896 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.38 | 0.11033 | 0.0 | 0.0 | 1.3816 | 0.1776 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 4.3851 | 4.3953 | 4.3966 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.37 | 0.11035 | 0.0 | 0.0 | 1.3881 | 0.1823 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 4.3791 | 4.3932 | 4.3959 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.38 | 0.11033 | 0.0 | 0.0 | 1.3848 | 0.1809 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 4.3736 | 4.3885 | 4.3916 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.37 | 0.11035 | 0.0 | 0.0 | 1.3795 | 0.1772 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 9.796 | 9.9955 | 10.0289 | 2.0514 | 2.2504 | 0.0 | {"ok": 6} | 12.07 | 0.4971 | 0.0 | 1.0886 | 3.7715 | 0.3571 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 6.8217 | 10.0228 | 10.0917 | 0.0 | 4.5614 | 4.5614 | {"ok": 6} | 12.26 | 0.4894 | 0.0 | 0.0 | 2.3097 | 0.2393 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 10.0097 | 10.1932 | 10.2171 | 2.0877 | 2.2632 | 0.0 | {"ok": 6} | 12.43 | 0.4827 | 0.0 | 1.0865 | 3.7562 | 0.3586 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 9.9696 | 10.1739 | 10.2107 | 2.1035 | 2.3181 | 0.0 | {"ok": 6} | 12.26 | 0.4894 | 0.0 | 1.1141 | 3.8516 | 0.3577 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 6.8771 | 10.1005 | 10.1694 | 0.0 | 4.6254 | 4.6254 | {"ok": 6} | 12.34 | 0.48622 | 0.0 | 0.0 | 2.3162 | 0.2295 | 0 | 0 | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 10.2607 | 10.4347 | 10.4509 | 2.1557 | 2.3917 | 0.0 | {"ok": 6} | 12.69 | 0.47281 | 0.0 | 1.1288 | 3.8932 | 0.3615 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 21.2293 | 22.5058 | 22.5795 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.15 | 0.08553 | 0.0 | 0.0 | 2.7038 | 0.2303 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 21.1863 | 22.5539 | 22.6492 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.37 | 0.08407 | 0.0 | 0.0 | 2.7543 | 0.2221 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 20.5557 | 21.1412 | 21.1523 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.12 | 0.08557 | 0.0 | 0.0 | 1.9721 | 0.2219 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 21.1508 | 22.3821 | 22.4455 | 0.0 | 0.0001 | 0.0 | {"ok": 6} | 70.14 | 0.08554 | 0.0 | 0.0 | 2.6254 | 0.2235 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 21.1227 | 22.4131 | 22.5013 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.27 | 0.08419 | 0.0 | 0.0 | 2.6678 | 0.2217 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 20.5379 | 21.1213 | 21.1354 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.1 | 0.08559 | 0.0 | 0.0 | 1.9683 | 0.2219 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 23.0615 | 23.4074 | 23.4095 | 0.0 | 1.3822 | 0.0 | {"ok": 6} | 25.54 | 0.23493 | 0.0 | 0.6931 | 3.1435 | 0.3759 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 21.2994 | 39.7322 | 39.7481 | 0.0 | 19.2628 | 19.2628 | {"ok": 6} | 42.17 | 0.14228 | 0.0 | 0.0 | 2.051 | 0.2356 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.5649 | 23.5657 | 23.6195 | 0.0 | 0.1624 | 0.0 | {"ok": 6} | 25.39 | 0.23631 | 0.0 | 0.0858 | 2.8387 | 0.3153 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 23.1135 | 23.4602 | 23.4623 | 0.0 | 1.4302 | 0.0 | {"ok": 6} | 25.6 | 0.23438 | 0.0 | 0.7079 | 3.1774 | 0.3707 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 21.3049 | 39.7403 | 39.7559 | 0.0 | 19.2687 | 19.2687 | {"ok": 6} | 42.18 | 0.14225 | 0.0 | 0.0 | 2.0636 | 0.2378 | 0 | 0 | - | - |
| retention_full_heldout_c500_d8_a2p0_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.6369 | 23.6707 | 23.7177 | 0.0 | 0.156 | 0.0 | {"ok": 6} | 25.52 | 0.23511 | 0.0 | 0.0976 | 2.8842 | 0.3417 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 4.9738 | 4.9896 | 4.9926 | 0.0 | 0.0001 | 0.0 | {"ok": 6} | 54.96 | 0.10917 | 0.0 | 0.0 | 1.9156 | 0.6819 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 4.97 | 4.9839 | 4.9867 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.97 | 0.10915 | 0.0 | 0.0 | 1.9092 | 0.6761 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 4.9638 | 4.984 | 4.9871 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.96 | 0.10917 | 0.0 | 0.0 | 1.9078 | 0.6744 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 4.9734 | 4.9874 | 4.9876 | 0.0001 | 0.0001 | 0.0 | {"ok": 6} | 54.96 | 0.10917 | 0.0 | 0.0001 | 1.9161 | 0.6813 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 4.9726 | 4.9844 | 4.9871 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.97 | 0.10915 | 0.0 | 0.0 | 1.9119 | 0.6784 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 4.9752 | 4.9899 | 4.993 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 54.97 | 0.10915 | 0.0 | 0.0 | 1.911 | 0.6771 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 19.2078 | 19.5511 | 19.6156 | 4.5252 | 6.8435 | 0.0 | {"ok": 6} | 21.67 | 0.27688 | 0.0 | 3.5774 | 8.2825 | 1.6931 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 8.4172 | 12.3218 | 12.4137 | 0.0 | 6.4608 | 6.4608 | {"ok": 6} | 14.48 | 0.41436 | 0.0 | 0.0 | 3.998 | 1.525 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 8.4315 | 12.3472 | 12.4389 | 0.0 | 6.4757 | 0.0 | {"ok": 6} | 14.5 | 0.41379 | 0.0 | 6.3705 | 8.7276 | 1.5221 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 19.6972 | 20.0517 | 20.1178 | 4.6585 | 7.062 | 0.0 | {"ok": 6} | 22.18 | 0.27051 | 0.0 | 3.6937 | 8.5142 | 1.7263 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 8.7307 | 12.6819 | 12.7734 | 0.0 | 6.7771 | 6.7771 | {"ok": 6} | 14.84 | 0.40431 | 0.0 | 0.0 | 4.1431 | 1.5622 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 8.661 | 12.5991 | 12.6907 | 0.0 | 6.7083 | 0.0 | {"ok": 6} | 14.76 | 0.4065 | 0.0 | 6.5949 | 8.9734 | 1.5576 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 22.8171 | 23.9979 | 24.1408 | 0.0001 | 0.0008 | 0.0 | {"ok": 6} | 70.75 | 0.08481 | 0.0 | 0.0004 | 3.2798 | 0.7702 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 22.8164 | 23.9478 | 24.0919 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.11 | 0.08438 | 0.0 | 0.0 | 3.2002 | 0.7833 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.1602 | 22.2123 | 22.2169 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.93 | 0.08459 | 0.0 | 0.0 | 2.202 | 0.7713 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 22.7722 | 23.9676 | 24.1112 | 0.0001 | 0.0004 | 0.0 | {"ok": 6} | 70.72 | 0.08484 | 0.0 | 0.0001 | 3.2624 | 0.7682 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 22.7992 | 23.9281 | 24.0719 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.09 | 0.0844 | 0.0 | 0.0 | 3.2003 | 0.7678 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.1554 | 22.2102 | 22.2168 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.92 | 0.0846 | 0.0 | 0.0 | 2.1992 | 0.7721 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 22.9245 | 24.2254 | 24.3383 | 0.0001 | 0.0001 | 0.0 | {"ok": 6} | 71.2 | 0.08427 | 0.0 | 0.0001 | 3.4659 | 0.9105 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.2917 | 22.3993 | 22.4022 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.35 | 0.08409 | 0.0 | 0.0 | 2.3902 | 0.9817 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 22.9121 | 24.2276 | 24.3411 | 0.0 | 0.0004 | 0.0 | {"ok": 6} | 71.2 | 0.08427 | 0.0 | 0.0001 | 3.4701 | 0.9107 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.2916 | 22.3989 | 22.4019 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.35 | 0.08409 | 0.0 | 0.0 | 2.3893 | 0.9782 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 29.8065 | 30.3922 | 30.4559 | 0.0003 | 5.6222 | 0.0 | {"ok": 6} | 32.51 | 0.18456 | 0.0 | 2.323 | 5.7358 | 1.688 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 23.7951 | 43.1716 | 43.2634 | 0.0 | 21.8364 | 21.8364 | {"ok": 6} | 45.33 | 0.13236 | 0.0 | 0.0 | 3.9263 | 1.5019 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 26.9438 | 28.274 | 28.37 | 0.3618 | 3.5268 | 0.0 | {"ok": 6} | 30.42 | 0.19724 | 0.0 | 2.2954 | 4.7092 | 1.524 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 29.9483 | 30.5089 | 30.6007 | 0.0003 | 5.7466 | 0.0 | {"ok": 6} | 32.67 | 0.18365 | 0.0 | 2.3523 | 5.7685 | 1.6954 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_task | 6 | 6 | 0 | 1.0 | 23.8992 | 43.2886 | 43.3802 | 0.0 | 21.9414 | 21.9414 | {"ok": 6} | 45.45 | 0.13201 | 0.0 | 0.0 | 3.9856 | 1.5146 | 0 | 0 | - | - |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 27.0309 | 28.3575 | 28.4533 | 0.3661 | 3.4794 | 0.0 | {"ok": 6} | 30.5 | 0.19672 | 0.0 | 2.3114 | 4.766 | 1.5393 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 26.3294 | 26.6021 | 26.639 | 0.0006 | 3.6482 | 0.0 | {"ok": 6} | 28.79 | 0.20841 | 0.0 | 2.3415 | 4.9265 | 1.737 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 26.5123 | 27.5411 | 27.6326 | 0.0586 | 3.7062 | 0.0 | {"ok": 6} | 29.7 | 0.20202 | 0.0 | 2.3495 | 4.8942 | 1.514 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_fifo_request | 6 | 6 | 0 | 1.0 | 26.3888 | 26.6592 | 26.6956 | 0.0006 | 3.701 | 0.0 | {"ok": 6} | 28.85 | 0.20797 | 0.0 | 2.3979 | 4.9887 | 1.7395 | 0 | 0 | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 26.6718 | 27.705 | 27.7968 | 0.0582 | 3.8576 | 0.0 | {"ok": 6} | 29.86 | 0.20094 | 0.0 | 2.3823 | 4.9322 | 1.5157 | 0 | 0 | - | - |
| retention_full_mixed_r1_k4_fifo_request | 16 | 16 | 0 | 1.0 | 10.108 | 54.8192 | 56.0669 | 2.5015 | 12.2058 | 0.0 | {"ok": 16} | 61.88 | 0.25856 | 0.12928 | 10.2186 | 16.6673 | 0.9409 | 0 | 0 | 2.593 | 0.947 |
| retention_full_mixed_r1_k4_fifo_task | 16 | 16 | 0 | 1.0 | 20.8306 | 55.4648 | 65.0474 | 5.6027 | 24.5666 | 24.5666 | {"ok": 16} | 74.94 | 0.2135 | 0.09341 | 0.0 | 14.0923 | 0.8911 | 0 | 0 | 1.596 | 0.989 |
| retention_full_mixed_r1_k4_adaptive | 16 | 16 | 0 | 1.0 | 8.6789 | 49.9803 | 51.0486 | 1.6135 | 11.3456 | 0.0 | {"ok": 16} | 57.04 | 0.2805 | 0.12272 | 9.7811 | 15.8872 | 0.899 | 0 | 0 | 2.871 | 0.929 |
| retention_full_mixed_r2_k4_fifo_request | 16 | 16 | 0 | 1.0 | 11.3655 | 52.5938 | 52.8486 | 2.7997 | 13.3267 | 0.0 | {"ok": 16} | 58.53 | 0.27336 | 0.1196 | 11.3337 | 17.5978 | 0.9585 | 0 | 0 | 2.495 | 0.953 |
| retention_full_mixed_r2_k4_fifo_task | 16 | 16 | 0 | 1.0 | 22.3086 | 60.2477 | 68.1206 | 5.1783 | 25.2433 | 25.2433 | {"ok": 16} | 77.59 | 0.20621 | 0.10311 | 0.0 | 12.9906 | 0.9718 | 0 | 0 | 1.607 | 0.99 |
| retention_full_mixed_r2_k4_adaptive | 16 | 16 | 0 | 1.0 | 10.8438 | 52.1318 | 53.1823 | 1.5829 | 13.8803 | 0.0 | {"ok": 16} | 60.95 | 0.26251 | 0.13126 | 12.0179 | 17.9988 | 0.8985 | 0 | 0 | 3.47 | 0.931 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_request | 5916.9 | 814.2 | 5914.9 | 805.2 | 12324 | 937 |
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_task | 5920.9 | 810.8 | 5914.9 | 803.4 | 4514 | 8747 |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_request | 5916.9 | 819.2 | 5914.9 | 805.2 | 11526 | 1735 |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_task | 5916.9 | 815.3 | 5914.9 | 803.5 | 4537 | 8724 |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_request | 5916.9 | 819.2 | 5914.9 | 805.1 | 12936 | 325 |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_task | 5916.9 | 819.5 | 5914.9 | 803.6 | 4583 | 8678 |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_request | 5916.9 | 814.3 | 5914.9 | 805.1 | 12936 | 325 |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_task | 5916.9 | 807.8 | 5914.9 | 803.4 | 4514 | 8747 |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_request | 5916.9 | 819.2 | 5914.9 | 805.2 | 12936 | 325 |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_task | 5916.9 | 815.3 | 5914.9 | 803.5 | 4537 | 8724 |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_request | 5916.9 | 819.3 | 5914.9 | 805.2 | 12936 | 325 |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_task | 5916.9 | 819.3 | 5914.9 | 803.5 | 4583 | 8678 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_request | 5916.9 | 821.5 | 5914.9 | 806.2 | 42960 | 325 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_task | 5916.9 | 810.7 | 5914.9 | 804.7 | 14522 | 28763 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_request | 5916.9 | 826.7 | 5914.9 | 806.3 | 42960 | 325 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_task | 5916.9 | 819.5 | 5914.9 | 804.8 | 14545 | 28740 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_request | 5916.9 | 822.7 | 5914.9 | 806.2 | 42960 | 325 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_task | 5916.9 | 824.0 | 5914.9 | 804.8 | 14591 | 28694 |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_request | 5916.9 | 821.6 | 5914.9 | 806.2 | 42960 | 325 |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_task | 5916.9 | 811.6 | 5914.9 | 804.8 | 14522 | 28763 |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_request | 5916.9 | 825.6 | 5914.9 | 806.2 | 42960 | 325 |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_task | 5916.9 | 819.5 | 5914.9 | 804.7 | 14545 | 28740 |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_request | 5916.9 | 822.5 | 5914.9 | 806.2 | 42960 | 325 |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_task | 5916.9 | 824.0 | 5914.9 | 804.8 | 14591 | 28694 |
| retention_full_ramcal_c2500_d8p0_a2p0_r1_k4_adaptive | 5916.9 | 1327.6 | 5914.9 | 806.0 | 54580 | 2909 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_request | 5916.9 | 814.4 | 5914.9 | 805.1 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_task | 5916.9 | 814.6 | 5914.9 | 803.5 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_adaptive | 5920.9 | 810.8 | 5914.9 | 803.4 | 4481 | 8681 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_request | 5916.9 | 814.6 | 5914.9 | 805.3 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_task | 5916.9 | 814.6 | 5914.9 | 803.4 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_adaptive | 5920.9 | 810.9 | 5914.9 | 803.6 | 4481 | 8681 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_request | 5916.9 | 819.3 | 5914.9 | 805.2 | 12837 | 325 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_task | 5916.9 | 819.4 | 5914.9 | 803.5 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_adaptive | 5916.9 | 819.4 | 5914.9 | 803.5 | 12837 | 325 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_request | 5916.9 | 819.3 | 5914.9 | 805.1 | 12837 | 325 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_task | 5916.9 | 819.3 | 5914.9 | 803.5 | 4550 | 8612 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_adaptive | 5916.9 | 819.5 | 5914.9 | 803.6 | 12837 | 325 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_request | 5916.9 | 818.3 | 5914.9 | 805.2 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_task | 5916.9 | 818.6 | 5914.9 | 803.6 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_adaptive | 5916.9 | 818.0 | 5914.9 | 803.4 | 4527 | 8635 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_request | 5916.9 | 819.5 | 5914.9 | 805.2 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_task | 5916.9 | 818.4 | 5914.9 | 803.5 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_adaptive | 5916.9 | 816.5 | 5914.9 | 803.5 | 4527 | 8635 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_request | 5916.9 | 819.3 | 5914.9 | 805.2 | 12837 | 325 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_task | 5916.9 | 819.5 | 5914.9 | 803.4 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_adaptive | 5916.9 | 819.4 | 5914.9 | 803.5 | 10017 | 3145 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_request | 5916.9 | 819.3 | 5914.9 | 805.2 | 12837 | 325 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_task | 5916.9 | 819.3 | 5914.9 | 803.5 | 4550 | 8612 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_adaptive | 5916.9 | 819.4 | 5914.9 | 803.5 | 10017 | 3145 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_request | 5916.9 | 818.4 | 5914.9 | 806.2 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_task | 5916.9 | 818.7 | 5914.9 | 804.8 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_adaptive | 5916.9 | 811.1 | 5914.9 | 804.7 | 14489 | 28697 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_request | 5916.9 | 818.4 | 5914.9 | 806.2 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_task | 5916.9 | 818.7 | 5914.9 | 804.8 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_adaptive | 5916.9 | 811.2 | 5914.9 | 804.7 | 14489 | 28697 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_request | 5916.9 | 822.8 | 5914.9 | 806.2 | 42861 | 325 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_task | 5916.9 | 823.7 | 5914.9 | 804.9 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_adaptive | 5916.9 | 823.7 | 5914.9 | 804.7 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_request | 5916.9 | 823.0 | 5914.9 | 806.3 | 42861 | 325 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_task | 5916.9 | 823.7 | 5914.9 | 804.8 | 14558 | 28628 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_adaptive | 5916.9 | 823.5 | 5914.9 | 804.7 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_request | 5916.9 | 823.3 | 5914.9 | 806.2 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_task | 5916.9 | 823.6 | 5914.9 | 804.8 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_adaptive | 5916.9 | 821.0 | 5914.9 | 804.7 | 14535 | 28651 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_request | 5916.9 | 823.4 | 5914.9 | 806.4 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_task | 5916.9 | 823.7 | 5914.9 | 804.7 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_adaptive | 5916.9 | 821.0 | 5914.9 | 804.6 | 14535 | 28651 |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_fifo_request | 5916.9 | 1254.2 | 5914.9 | 807.4 | 14558 | 28628 |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_adaptive | 5916.9 | 1251.7 | 5914.9 | 806.1 | 14535 | 28651 |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_fifo_request | 5916.9 | 1253.9 | 5914.9 | 807.5 | 14558 | 28628 |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_adaptive | 5916.9 | 1251.6 | 5914.9 | 806.0 | 14535 | 28651 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_request | 5916.9 | 822.8 | 5914.9 | 806.3 | 42861 | 325 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_task | 5916.9 | 823.6 | 5914.9 | 804.7 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_adaptive | 5916.9 | 823.7 | 5914.9 | 804.8 | 33386 | 9800 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_request | 5916.9 | 822.8 | 5914.9 | 806.3 | 42861 | 325 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_task | 5916.9 | 823.6 | 5914.9 | 804.8 | 14558 | 28628 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_adaptive | 5916.9 | 823.7 | 5914.9 | 804.8 | 33386 | 9800 |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_fifo_request | 5916.9 | 1325.4 | 5914.9 | 807.5 | 21739 | 21447 |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_adaptive | 5916.9 | 1335.6 | 5914.9 | 806.1 | 28834 | 14352 |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_fifo_request | 5916.9 | 1325.0 | 5914.9 | 807.6 | 21739 | 21447 |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_adaptive | 5916.9 | 1326.3 | 5914.9 | 806.1 | 28834 | 14352 |
| retention_full_mixed_r1_k4_fifo_request | 5916.9 | 822.6 | 5906.9 | 803.8 | 19778 | 22986 |
| retention_full_mixed_r1_k4_fifo_task | 5916.9 | 821.1 | 5906.9 | 802.1 | 16284 | 25072 |
| retention_full_mixed_r1_k4_adaptive | 5916.9 | 821.3 | 5906.9 | 802.1 | 19274 | 22990 |
| retention_full_mixed_r2_k4_fifo_request | 5916.9 | 820.8 | 5906.9 | 802.1 | 18856 | 23812 |
| retention_full_mixed_r2_k4_fifo_task | 5916.9 | 821.2 | 5906.9 | 802.1 | 16403 | 24802 |
| retention_full_mixed_r2_k4_adaptive | 5916.9 | 821.3 | 5906.9 | 802.1 | 19084 | 23096 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.1765 |
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 43.9192 |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 59.5657 |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 75.6402 |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 95.128 |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 93.8875 |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 41.4388 |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 9.6515 |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 42.8253 |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 18.7531 |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 44.8948 |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 27.2986 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 32.3777 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 38.3616 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 37.4512 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 62.8821 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 52.7956 |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 79.0666 |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 32.1968 |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 9.3598 |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 35.0472 |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 17.7833 |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 35.1112 |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 25.2742 |
| retention_full_ramcal_c2500_d8p0_a2p0_r1_k4_adaptive | 0 | 0 | - | 8 | 0 | 1536 | 64.0 | 64.0 | 0 | 16 | 8 | 44.0241 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1882 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1882 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1843 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1882 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1843 |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 21.1882 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 95.4432 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 93.9641 |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 92.679 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 93.9641 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 93.3549 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 90.7801 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.422 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1412 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.429 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.4243 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1639 |
| retention_full_heldout_c500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.4337 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.1057 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 27.318 |
| retention_full_heldout_c500_d8_a2p0_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.3722 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.0 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 27.3115 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 45.1411 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9607 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9569 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9607 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9607 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9569 |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 20.9569 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 53.1611 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 79.558 |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 79.4483 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 51.9387 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 77.628 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 78.0488 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2827 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2003 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2414 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2896 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2048 |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2437 |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1798 |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1458 |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1798 |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.1458 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 35.4353 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 25.4136 |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 37.8698 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 35.2617 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 25.3465 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 37.7705 |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 40.0139 |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 38.7879 |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 39.9307 |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 38.58 |
| retention_full_mixed_r1_k4_fifo_request | 8 | 12 | 0.6667 | 4 | 2 | 5613 | 128.0 | 441.0 | 0 | 24 | 0 | 90.7078 |
| retention_full_mixed_r1_k4_fifo_task | 7 | 12 | 0.5833 | 4 | 2 | 5345 | 127.0 | 418.0 | 0 | 16 | 0 | 71.3237 |
| retention_full_mixed_r1_k4_adaptive | 7 | 12 | 0.5833 | 4 | 3 | 5422 | 128.0 | 400.0 | 0 | 22 | 0 | 95.0561 |
| retention_full_mixed_r2_k4_fifo_request | 7 | 12 | 0.5833 | 4 | 3 | 5679 | 128.0 | 488.0 | 0 | 23 | 0 | 97.0272 |
| retention_full_mixed_r2_k4_fifo_task | 8 | 12 | 0.6667 | 4 | 2 | 5259 | 112.0 | 373.0 | 0 | 15 | 0 | 67.7794 |
| retention_full_mixed_r2_k4_adaptive | 8 | 12 | 0.6667 | 4 | 2 | 5703 | 128.0 | 512.0 | 0 | 20 | 1 | 93.5685 |

**Admission, placement, and scheduler decisions**

| Run | release | keep | decision p95 us |
|---|---:|---:|---:|
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_request | - | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k1_fifo_task | - | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_request | - | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k2_fifo_task | - | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_dev_c500_d0p25_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_request | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k1_fifo_task | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_request | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k2_fifo_task | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_dev_c500_d8_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_request | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k1_fifo_task | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_request | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k2_fifo_task | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_dev_c2500_d0p25_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_request | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k1_fifo_task | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_request | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k2_fifo_task | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_dev_c2500_d8_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_ramcal_c2500_d8p0_a2p0_r1_k4_adaptive | 16 | 0 | 27.182 |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r1_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d0p25_a0p1_r2_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r1_k4_adaptive | 12 | 0 | 18.877 |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d0p25_a2p0_r2_k4_adaptive | 12 | 0 | 25.406 |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d8_a0p1_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d8_a2p0_r1_k4_adaptive | 8 | 0 | 23.555 |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c500_d8_a2p0_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c500_d8_a2p0_r2_k4_adaptive | 8 | 0 | 25.282 |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r1_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d0p25_a0p1_r2_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r1_k4_adaptive | 0 | 14 | 36.008 |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d0p25_a2p0_r2_k4_adaptive | 0 | 14 | 36.285 |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_fifo_request | - | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r1_k4_adaptive | 0 | 0 | - |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_fifo_request | - | - | - |
| retention_full_fixedram_c2500_d8_a0p1_r2_k4_adaptive | 0 | 0 | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d8_a2p0_r1_k4_adaptive | 8 | 2 | 44.576 |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_request | - | - | - |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_fifo_task | - | - | - |
| retention_full_heldout_c2500_d8_a2p0_r2_k4_adaptive | 8 | 2 | 43.956 |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_fifo_request | - | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r1_k4_adaptive | 8 | 3 | 46.453 |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_fifo_request | - | - | - |
| retention_full_fixedram_c2500_d8_a2p0_r2_k4_adaptive | 8 | 3 | 45.683 |
| retention_full_mixed_r1_k4_fifo_request | - | - | - |
| retention_full_mixed_r1_k4_fifo_task | - | - | - |
| retention_full_mixed_r1_k4_adaptive | 7 | 0 | 19.595 |
| retention_full_mixed_r2_k4_fifo_request | - | - | - |
| retention_full_mixed_r2_k4_fifo_task | - | - | - |
| retention_full_mixed_r2_k4_adaptive | 7 | 0 | 28.736 |

</details>

<details>
<summary>Concurrency scaling (45 runs)</summary>

[Per-run CSV](../results/phase2_concurrency/report/runs.csv) and [per-family CSV](../results/phase2_concurrency/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_scale_agent_burst_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 33.0952 | 44.1561 | 44.1563 | 0.6031 | 10.2659 | 0.0 | {"ok": 20} | 44.16 | 0.4529 | 0.0 | 9.1193 | 17.7674 | 5.6556 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 33.3883 | 48.7762 | 48.7916 | 0.0 | 20.6081 | 20.6081 | {"ok": 20} | 48.81 | 0.40975 | 0.0 | 0.0 | 9.902 | 6.1162 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 31.9177 | 41.7799 | 41.7801 | 0.0001 | 10.3914 | 0.0 | {"ok": 20} | 41.78 | 0.4787 | 0.0 | 9.3485 | 15.4054 | 5.8543 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k8_fifo_request | 20 | 20 | 0 | 1.0 | 41.1377 | 48.2023 | 48.5035 | 13.1368 | 24.0264 | 0.0 | {"ok": 20} | 48.58 | 0.41169 | 0.0 | 12.7017 | 19.0085 | 2.2033 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k8_fifo_task | 20 | 20 | 0 | 1.0 | 28.7382 | 52.6095 | 52.6256 | 12.638 | 28.7357 | 28.7357 | {"ok": 20} | 52.64 | 0.37994 | 0.0 | 0.0 | 6.2044 | 2.4642 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k8_adaptive | 20 | 20 | 0 | 1.0 | 36.8472 | 45.448 | 45.4798 | 12.5461 | 19.0915 | 0.0 | {"ok": 20} | 45.49 | 0.43966 | 0.0 | 12.6727 | 17.1619 | 2.6738 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 45.1976 | 52.7609 | 52.8668 | 24.5912 | 35.0891 | 0.0 | {"ok": 20} | 52.89 | 0.37814 | 0.0 | 14.8212 | 18.266 | 1.1469 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 37.992 | 78.543 | 78.6192 | 26.6915 | 57.5363 | 57.5363 | {"ok": 20} | 78.64 | 0.25432 | 0.0 | 0.0 | 3.4472 | 0.8531 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 39.9145 | 48.0955 | 48.1118 | 18.5046 | 29.8959 | 0.0 | {"ok": 20} | 48.12 | 0.41563 | 0.0 | 17.2474 | 19.7637 | 1.8024 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k2_fifo_request | 20 | 20 | 0 | 1.0 | 60.1299 | 69.7207 | 70.0517 | 43.3777 | 51.1374 | 0.0 | {"ok": 20} | 70.14 | 0.28514 | 0.0 | 21.1824 | 23.5386 | 0.8569 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k2_fifo_task | 20 | 20 | 0 | 1.0 | 69.0474 | 132.2661 | 132.4314 | 55.8282 | 111.2924 | 111.2924 | {"ok": 20} | 132.47 | 0.15098 | 0.0 | 0.0 | 2.2101 | 0.7464 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k2_adaptive | 20 | 20 | 0 | 1.0 | 51.9041 | 61.712 | 63.2742 | 35.7724 | 43.5849 | 0.0 | {"ok": 20} | 63.67 | 0.31412 | 0.0 | 25.342 | 27.546 | 1.0874 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k1_fifo_request | 20 | 20 | 0 | 1.0 | 86.2453 | 101.0389 | 102.0201 | 72.8237 | 85.6837 | 0.0 | {"ok": 20} | 102.27 | 0.19556 | 0.0 | 31.3711 | 33.3483 | 0.782 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k1_fifo_task | 20 | 20 | 0 | 1.0 | 118.7644 | 229.3007 | 244.877 | 106.3175 | 209.3782 | 209.3782 | {"ok": 20} | 248.77 | 0.0804 | 0.0 | 0.0 | 1.9254 | 0.6895 | 0 | 0 | - | - |
| retention_scale_agent_burst_r1_k1_adaptive | 20 | 20 | 0 | 1.0 | 81.6424 | 96.4725 | 98.0387 | 67.0267 | 76.6178 | 0.0 | {"ok": 20} | 98.43 | 0.20319 | 0.0 | 40.4615 | 42.385 | 0.793 | 0 | 0 | - | - |
| retention_scale_mixed_burst_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 21.0408 | 82.1027 | 82.2694 | 0.009 | 3.9905 | 0.0 | {"ok": 20} | 82.31 | 0.24298 | 0.10934 | 2.013 | 37.7866 | 3.907 | 0 | 0 | 3.508 | 2.282 |
| retention_scale_mixed_burst_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 27.2162 | 95.6044 | 95.725 | 0.0 | 5.0784 | 5.0784 | {"ok": 20} | 95.77 | 0.20883 | 0.10442 | 0.0 | 48.1129 | 4.7464 | 0 | 0 | 8.047 | 5.994 |
| retention_scale_mixed_burst_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 25.4218 | 91.3946 | 92.0378 | 0.0 | 5.1441 | 0.0 | {"ok": 20} | 92.2 | 0.21692 | 0.09761 | 3.1115 | 50.0723 | 4.6335 | 0 | 0 | 5.236 | 4.611 |
| retention_scale_mixed_burst_r1_k8_fifo_request | 20 | 20 | 0 | 1.0 | 29.1649 | 103.4238 | 103.5444 | 3.5044 | 16.8075 | 0.0 | {"ok": 20} | 103.58 | 0.19309 | 0.08689 | 15.0381 | 56.0381 | 2.2388 | 0 | 0 | 1.874 | 1.021 |
| retention_scale_mixed_burst_r1_k8_fifo_task | 20 | 20 | 0 | 1.0 | 25.142 | 60.2839 | 70.5556 | 2.8697 | 25.8217 | 25.8217 | {"ok": 20} | 73.13 | 0.27349 | 0.13674 | 0.0 | 24.5435 | 2.0197 | 0 | 0 | 1.123 | 1.016 |
| retention_scale_mixed_burst_r1_k8_adaptive | 20 | 20 | 0 | 1.0 | 14.3723 | 66.8823 | 67.0008 | 2.8061 | 7.68 | 0.0 | {"ok": 20} | 67.03 | 0.29837 | 0.14919 | 6.8315 | 23.9133 | 2.2212 | 0 | 0 | 1.43 | 1.034 |
| retention_scale_mixed_burst_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 34.2096 | 115.3591 | 117.5625 | 16.9034 | 52.5192 | 0.0 | {"ok": 20} | 118.11 | 0.16933 | 0.08467 | 37.0194 | 51.0675 | 0.9575 | 0 | 0 | 1.846 | 1.015 |
| retention_scale_mixed_burst_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 27.8572 | 70.3737 | 79.4081 | 13.1666 | 31.0899 | 31.0899 | {"ok": 20} | 81.67 | 0.24489 | 0.12244 | 0.0 | 14.0511 | 1.336 | 0 | 0 | 1.412 | 1.01 |
| retention_scale_mixed_burst_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.6503 | 65.3342 | 65.3503 | 10.3669 | 24.0427 | 0.0 | {"ok": 20} | 65.36 | 0.306 | 0.153 | 16.9741 | 23.3654 | 1.3152 | 0 | 0 | 1.598 | 1.015 |
| retention_scale_mixed_burst_r1_k2_fifo_request | 20 | 20 | 0 | 1.0 | 39.1441 | 133.1032 | 133.7582 | 36.5033 | 85.7929 | 0.0 | {"ok": 20} | 133.92 | 0.14934 | 0.07467 | 47.0578 | 65.3765 | 0.8964 | 0 | 0 | 2.008 | 1.006 |
| retention_scale_mixed_burst_r1_k2_fifo_task | 20 | 20 | 0 | 1.0 | 36.2101 | 89.098 | 106.487 | 23.5677 | 69.8464 | 69.8464 | {"ok": 20} | 110.84 | 0.18044 | 0.09022 | 0.0 | 9.0621 | 0.8767 | 0 | 0 | 1.171 | 1.003 |
| retention_scale_mixed_burst_r1_k2_adaptive | 20 | 20 | 0 | 1.0 | 22.6562 | 82.0613 | 83.4776 | 20.2696 | 45.4429 | 0.0 | {"ok": 20} | 83.83 | 0.23858 | 0.11929 | 27.1936 | 35.217 | 0.8887 | 0 | 0 | 1.812 | 1.008 |
| retention_scale_mixed_burst_r1_k1_fifo_request | 20 | 20 | 0 | 1.0 | 39.5311 | 134.4868 | 135.368 | 38.8469 | 101.1951 | 0.0 | {"ok": 20} | 135.59 | 0.1475 | 0.07375 | 56.7333 | 57.624 | 0.8408 | 0 | 0 | 1.922 | 1.003 |
| retention_scale_mixed_burst_r1_k1_fifo_task | 20 | 20 | 0 | 1.0 | 64.2936 | 162.5253 | 187.2187 | 60.2758 | 152.8173 | 152.8173 | {"ok": 20} | 193.39 | 0.10342 | 0.05171 | 0.0 | 8.8406 | 0.8094 | 0 | 0 | 1.081 | 1.001 |
| retention_scale_mixed_burst_r1_k1_adaptive | 20 | 20 | 0 | 1.0 | 38.7615 | 141.9179 | 142.9509 | 38.0703 | 107.401 | 0.0 | {"ok": 20} | 143.21 | 0.13966 | 0.06983 | 59.7553 | 60.4171 | 0.8392 | 0 | 0 | 1.957 | 1.003 |
| retention_scale_agent_paced_r1_k16_fifo_request | 6 | 6 | 0 | 1.0 | 22.1478 | 22.2068 | 22.2122 | 0.0003 | 0.0005 | 0.0 | {"ok": 6} | 70.91 | 0.08461 | 0.0 | 0.0004 | 2.191 | 0.7685 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k16_fifo_task | 6 | 6 | 0 | 1.0 | 22.1445 | 22.2086 | 22.2124 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.93 | 0.08459 | 0.0 | 0.0 | 2.198 | 0.7708 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k16_adaptive | 6 | 6 | 0 | 1.0 | 22.1741 | 22.2217 | 22.2258 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.94 | 0.08458 | 0.0 | 0.0 | 2.2084 | 0.7766 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k8_fifo_request | 6 | 6 | 0 | 1.0 | 22.1654 | 22.217 | 22.2219 | 0.0003 | 0.0008 | 0.0 | {"ok": 6} | 70.94 | 0.08458 | 0.0 | 0.0004 | 2.2078 | 0.7769 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k8_fifo_task | 6 | 6 | 0 | 1.0 | 22.1643 | 22.2134 | 22.219 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.93 | 0.08459 | 0.0 | 0.0 | 2.1971 | 0.7722 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k8_adaptive | 6 | 6 | 0 | 1.0 | 22.1449 | 22.2093 | 22.2155 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.92 | 0.0846 | 0.0 | 0.0 | 2.1909 | 0.7651 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k4_fifo_request | 6 | 6 | 0 | 1.0 | 22.1514 | 22.2112 | 22.2166 | 0.0004 | 0.0006 | 0.0 | {"ok": 6} | 70.92 | 0.0846 | 0.0 | 0.0004 | 2.1951 | 0.7686 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k4_fifo_task | 6 | 6 | 0 | 1.0 | 22.7944 | 23.9229 | 24.0671 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 71.08 | 0.08441 | 0.0 | 0.0 | 3.1968 | 0.7697 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.1473 | 22.2047 | 22.2098 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.92 | 0.0846 | 0.0 | 0.0 | 2.1894 | 0.7668 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k2_fifo_request | 6 | 6 | 0 | 1.0 | 23.2999 | 23.8172 | 23.825 | 0.67 | 3.1486 | 0.0 | {"ok": 6} | 71.82 | 0.08354 | 0.0 | 3.1161 | 4.4286 | 0.7259 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k2_fifo_task | 6 | 6 | 0 | 1.0 | 22.8447 | 24.075 | 24.2026 | 1.4001 | 2.8634 | 2.8634 | {"ok": 6} | 73.6 | 0.08152 | 0.0 | 0.0 | 2.073 | 0.7353 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k2_adaptive | 6 | 6 | 0 | 1.0 | 22.2306 | 24.5626 | 24.688 | 0.0 | 2.4306 | 0.0 | {"ok": 6} | 71.38 | 0.08406 | 0.0 | 1.3271 | 3.3422 | 1.2232 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k1_fifo_request | 6 | 6 | 0 | 1.0 | 21.9293 | 24.4466 | 24.4692 | 1.4646 | 3.9682 | 0.0 | {"ok": 6} | 70.93 | 0.08459 | 0.0 | 1.5794 | 3.1032 | 0.6777 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k1_fifo_task | 6 | 6 | 0 | 1.0 | 46.6515 | 70.1787 | 72.27 | 26.1796 | 49.7241 | 49.7241 | {"ok": 6} | 122.79 | 0.04886 | 0.0 | 0.0 | 1.9123 | 0.6803 | 0 | 0 | - | - |
| retention_scale_agent_paced_r1_k1_adaptive | 6 | 6 | 0 | 1.0 | 24.7039 | 25.8496 | 25.8735 | 2.8539 | 3.9704 | 0.0001 | {"ok": 6} | 73.7 | 0.08141 | 0.0 | 2.0018 | 3.9603 | 0.7746 | 0 | 0 | - | - |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| retention_scale_agent_burst_r1_k16_fifo_request | 8604.9 | 864.7 | 8602.9 | 821.5 | 59297 | 33896 |
| retention_scale_agent_burst_r1_k16_fifo_task | 8612.9 | 869.0 | 8602.9 | 820.4 | 31673 | 61520 |
| retention_scale_agent_burst_r1_k16_adaptive | 8612.9 | 869.6 | 8602.9 | 819.9 | 45715 | 47475 |
| retention_scale_agent_burst_r1_k8_fifo_request | 8612.9 | 871.2 | 8602.9 | 818.5 | 62027 | 31166 |
| retention_scale_agent_burst_r1_k8_fifo_task | 8604.9 | 847.7 | 8602.9 | 817.2 | 31489 | 61704 |
| retention_scale_agent_burst_r1_k8_adaptive | 8610.9 | 852.0 | 8602.9 | 817.8 | 66075 | 27118 |
| retention_scale_agent_burst_r1_k4_fifo_request | 8604.9 | 863.6 | 8602.9 | 817.1 | 69872 | 23321 |
| retention_scale_agent_burst_r1_k4_fifo_task | 8604.9 | 839.3 | 8602.9 | 815.4 | 31446 | 61746 |
| retention_scale_agent_burst_r1_k4_adaptive | 8604.9 | 846.0 | 8602.9 | 815.3 | 68376 | 24816 |
| retention_scale_agent_burst_r1_k2_fifo_request | 8604.9 | 868.6 | 8602.9 | 816.4 | 76895 | 16298 |
| retention_scale_agent_burst_r1_k2_fifo_task | 8604.9 | 835.9 | 8602.9 | 814.8 | 31351 | 61842 |
| retention_scale_agent_burst_r1_k2_adaptive | 8610.9 | 840.6 | 8602.9 | 814.8 | 68331 | 24862 |
| retention_scale_agent_burst_r1_k1_fifo_request | 8604.9 | 861.1 | 8602.9 | 816.0 | 89744 | 3449 |
| retention_scale_agent_burst_r1_k1_fifo_task | 8608.9 | 830.7 | 8602.9 | 814.2 | 31328 | 61865 |
| retention_scale_agent_burst_r1_k1_adaptive | 8608.9 | 832.6 | 8602.9 | 814.2 | 68308 | 24885 |
| retention_scale_mixed_burst_r1_k16_fifo_request | 8608.9 | 861.5 | 8602.9 | 819.0 | 21234 | 28345 |
| retention_scale_mixed_burst_r1_k16_fifo_task | 8604.9 | 858.2 | 8596.9 | 816.0 | 21238 | 29543 |
| retention_scale_mixed_burst_r1_k16_adaptive | 8604.9 | 857.6 | 8596.9 | 816.0 | 21237 | 28965 |
| retention_scale_mixed_burst_r1_k8_fifo_request | 8604.9 | 858.0 | 8596.9 | 814.5 | 23671 | 27090 |
| retention_scale_mixed_burst_r1_k8_fifo_task | 8604.9 | 841.7 | 8596.9 | 814.3 | 21192 | 28410 |
| retention_scale_mixed_burst_r1_k8_adaptive | 8604.9 | 841.6 | 8596.9 | 814.3 | 25097 | 24908 |
| retention_scale_mixed_burst_r1_k4_fifo_request | 8604.9 | 856.9 | 8596.9 | 813.8 | 29957 | 20577 |
| retention_scale_mixed_burst_r1_k4_fifo_task | 8604.9 | 835.2 | 8596.9 | 813.7 | 21177 | 29544 |
| retention_scale_mixed_burst_r1_k4_adaptive | 8604.9 | 835.0 | 8596.9 | 813.8 | 32528 | 18025 |
| retention_scale_mixed_burst_r1_k2_fifo_request | 8610.9 | 854.6 | 8596.9 | 813.6 | 32487 | 17218 |
| retention_scale_mixed_burst_r1_k2_fifo_task | 8604.9 | 830.5 | 8596.9 | 813.6 | 21088 | 29346 |
| retention_scale_mixed_burst_r1_k2_adaptive | 8610.9 | 835.3 | 8596.9 | 813.5 | 46141 | 3789 |
| retention_scale_mixed_burst_r1_k1_fifo_request | 8608.9 | 845.8 | 8596.9 | 813.2 | 31746 | 19017 |
| retention_scale_mixed_burst_r1_k1_fifo_task | 8604.9 | 823.6 | 8596.9 | 812.9 | 21200 | 29617 |
| retention_scale_mixed_burst_r1_k1_adaptive | 8608.9 | 827.0 | 8596.9 | 813.0 | 44523 | 6294 |
| retention_scale_agent_paced_r1_k16_fifo_request | 8604.9 | 844.1 | 8602.9 | 817.1 | 14607 | 28579 |
| retention_scale_agent_paced_r1_k16_fifo_task | 8604.9 | 842.2 | 8602.9 | 815.4 | 14604 | 28582 |
| retention_scale_agent_paced_r1_k16_adaptive | 8604.9 | 836.4 | 8602.9 | 815.5 | 14535 | 28651 |
| retention_scale_agent_paced_r1_k8_fifo_request | 8604.9 | 844.1 | 8602.9 | 817.1 | 14607 | 28579 |
| retention_scale_agent_paced_r1_k8_fifo_task | 8604.9 | 842.4 | 8602.9 | 815.7 | 14604 | 28582 |
| retention_scale_agent_paced_r1_k8_adaptive | 8604.9 | 836.3 | 8602.9 | 815.4 | 14535 | 28651 |
| retention_scale_agent_paced_r1_k4_fifo_request | 8604.9 | 844.0 | 8602.9 | 817.0 | 14607 | 28579 |
| retention_scale_agent_paced_r1_k4_fifo_task | 8604.9 | 838.1 | 8602.9 | 815.5 | 14558 | 28628 |
| retention_scale_agent_paced_r1_k4_adaptive | 8604.9 | 836.4 | 8602.9 | 815.6 | 14535 | 28651 |
| retention_scale_agent_paced_r1_k2_fifo_request | 8604.9 | 841.6 | 8602.9 | 817.1 | 14607 | 28579 |
| retention_scale_agent_paced_r1_k2_fifo_task | 8604.9 | 834.0 | 8602.9 | 815.5 | 14512 | 28674 |
| retention_scale_agent_paced_r1_k2_adaptive | 8604.9 | 834.5 | 8602.9 | 815.5 | 26272 | 16914 |
| retention_scale_agent_paced_r1_k1_fifo_request | 8604.9 | 835.6 | 8602.9 | 817.0 | 14607 | 28579 |
| retention_scale_agent_paced_r1_k1_fifo_task | 8604.9 | 824.7 | 8602.9 | 815.5 | 14489 | 28697 |
| retention_scale_agent_paced_r1_k1_adaptive | 8604.9 | 824.7 | 8602.9 | 815.5 | 40493 | 2693 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retention_scale_agent_burst_r1_k16_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 86.9565 |
| retention_scale_agent_burst_r1_k16_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 78.6724 |
| retention_scale_agent_burst_r1_k16_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 91.91 |
| retention_scale_agent_burst_r1_k8_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 79.0449 |
| retention_scale_agent_burst_r1_k8_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 72.9483 |
| retention_scale_agent_burst_r1_k8_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 84.4142 |
| retention_scale_agent_burst_r1_k4_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 72.6035 |
| retention_scale_agent_burst_r1_k4_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 48.8301 |
| retention_scale_agent_burst_r1_k4_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 79.8005 |
| retention_scale_agent_burst_r1_k2_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 54.7476 |
| retention_scale_agent_burst_r1_k2_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 28.9877 |
| retention_scale_agent_burst_r1_k2_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 60.311 |
| retention_scale_agent_burst_r1_k1_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 37.5477 |
| retention_scale_agent_burst_r1_k1_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 15.4359 |
| retention_scale_agent_burst_r1_k1_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 39.0125 |
| retention_scale_mixed_burst_r1_k16_fifo_request | 9 | 15 | 0.6 | 5 | 2 | 6367 | 128.0 | 404.8 | 0 | 23 | 0 | 77.3539 |
| retention_scale_mixed_burst_r1_k16_fifo_task | 10 | 15 | 0.6667 | 5 | 1 | 6433 | 128.0 | 412.0 | 0 | 27 | 0 | 67.1713 |
| retention_scale_mixed_burst_r1_k16_adaptive | 9 | 15 | 0.6 | 5 | 3 | 6493 | 128.0 | 416.4 | 0 | 26 | 0 | 70.423 |
| retention_scale_mixed_burst_r1_k8_fifo_request | 9 | 15 | 0.6 | 5 | 2 | 6497 | 128.0 | 435.6 | 0 | 27 | 0 | 62.7245 |
| retention_scale_mixed_burst_r1_k8_fifo_task | 10 | 15 | 0.6667 | 5 | 0 | 6702 | 128.0 | 445.6 | 0 | 23 | 0 | 91.645 |
| retention_scale_mixed_burst_r1_k8_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6663 | 128.0 | 471.8 | 0 | 26 | 0 | 99.4033 |
| retention_scale_mixed_burst_r1_k4_fifo_request | 10 | 15 | 0.6667 | 5 | 2 | 6543 | 128.0 | 486.0 | 0 | 27 | 1 | 55.3975 |
| retention_scale_mixed_burst_r1_k4_fifo_task | 10 | 15 | 0.6667 | 5 | 1 | 6498 | 128.0 | 459.2 | 0 | 26 | 0 | 79.5641 |
| retention_scale_mixed_burst_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6602 | 128.0 | 436.6 | 0 | 25 | 0 | 101.0098 |
| retention_scale_mixed_burst_r1_k2_fifo_request | 10 | 15 | 0.6667 | 5 | 2 | 6604 | 128.0 | 467.2 | 0 | 25 | 0 | 49.313 |
| retention_scale_mixed_burst_r1_k2_fifo_task | 10 | 15 | 0.6667 | 5 | 2 | 6395 | 128.0 | 438.4 | 0 | 27 | 0 | 57.6958 |
| retention_scale_mixed_burst_r1_k2_adaptive | 10 | 15 | 0.6667 | 5 | 1 | 6457 | 128.0 | 405.2 | 0 | 26 | 0 | 77.0249 |
| retention_scale_mixed_burst_r1_k1_fifo_request | 10 | 15 | 0.6667 | 5 | 3 | 6501 | 128.0 | 372.8 | 0 | 27 | 0 | 47.946 |
| retention_scale_mixed_burst_r1_k1_fifo_task | 10 | 15 | 0.6667 | 5 | 0 | 6740 | 128.0 | 457.6 | 0 | 28 | 0 | 34.8519 |
| retention_scale_mixed_burst_r1_k1_adaptive | 10 | 15 | 0.6667 | 5 | 0 | 6728 | 128.0 | 457.6 | 0 | 28 | 0 | 46.98 |
| retention_scale_agent_paced_r1_k16_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2459 |
| retention_scale_agent_paced_r1_k16_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2414 |
| retention_scale_agent_paced_r1_k16_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2391 |
| retention_scale_agent_paced_r1_k8_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2391 |
| retention_scale_agent_paced_r1_k8_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2414 |
| retention_scale_agent_paced_r1_k8_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2437 |
| retention_scale_agent_paced_r1_k4_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2437 |
| retention_scale_agent_paced_r1_k4_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2071 |
| retention_scale_agent_paced_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2437 |
| retention_scale_agent_paced_r1_k2_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.0401 |
| retention_scale_agent_paced_r1_k2_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 15.6522 |
| retention_scale_agent_paced_r1_k2_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.139 |
| retention_scale_agent_paced_r1_k1_fifo_request | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2414 |
| retention_scale_agent_paced_r1_k1_fifo_task | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 9.3819 |
| retention_scale_agent_paced_r1_k1_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 15.6309 |

**Admission, placement, and scheduler decisions**

| Run | peak inflight requests | release | keep | decision p95 us |
|---|---:|---:|---:|---:|
| retention_scale_agent_burst_r1_k16_fifo_request | 16 | - | - | - |
| retention_scale_agent_burst_r1_k16_fifo_task | 16 | - | - | - |
| retention_scale_agent_burst_r1_k16_adaptive | 16 | 12 | 6 | 37.358 |
| retention_scale_agent_burst_r1_k8_fifo_request | 8 | - | - | - |
| retention_scale_agent_burst_r1_k8_fifo_task | 8 | - | - | - |
| retention_scale_agent_burst_r1_k8_adaptive | 8 | 29 | 18 | 25.964 |
| retention_scale_agent_burst_r1_k4_fifo_request | 4 | - | - | - |
| retention_scale_agent_burst_r1_k4_fifo_task | 4 | - | - | - |
| retention_scale_agent_burst_r1_k4_adaptive | 4 | 30 | 22 | 22.614 |
| retention_scale_agent_burst_r1_k2_fifo_request | 2 | - | - | - |
| retention_scale_agent_burst_r1_k2_fifo_task | 2 | - | - | - |
| retention_scale_agent_burst_r1_k2_adaptive | 2 | 30 | 15 | 24.854 |
| retention_scale_agent_burst_r1_k1_fifo_request | 1 | - | - | - |
| retention_scale_agent_burst_r1_k1_fifo_task | 1 | - | - | - |
| retention_scale_agent_burst_r1_k1_adaptive | 1 | 30 | 10 | 18.758 |
| retention_scale_mixed_burst_r1_k16_fifo_request | 16 | - | - | - |
| retention_scale_mixed_burst_r1_k16_fifo_task | 16 | - | - | - |
| retention_scale_mixed_burst_r1_k16_adaptive | 16 | 0 | 0 | - |
| retention_scale_mixed_burst_r1_k8_fifo_request | 8 | - | - | - |
| retention_scale_mixed_burst_r1_k8_fifo_task | 8 | - | - | - |
| retention_scale_mixed_burst_r1_k8_adaptive | 8 | 10 | 0 | 23.446 |
| retention_scale_mixed_burst_r1_k4_fifo_request | 4 | - | - | - |
| retention_scale_mixed_burst_r1_k4_fifo_task | 4 | - | - | - |
| retention_scale_mixed_burst_r1_k4_adaptive | 4 | 19 | 0 | 23.168 |
| retention_scale_mixed_burst_r1_k2_fifo_request | 2 | - | - | - |
| retention_scale_mixed_burst_r1_k2_fifo_task | 2 | - | - | - |
| retention_scale_mixed_burst_r1_k2_adaptive | 2 | 29 | 0 | 18.969 |
| retention_scale_mixed_burst_r1_k1_fifo_request | 1 | - | - | - |
| retention_scale_mixed_burst_r1_k1_fifo_task | 1 | - | - | - |
| retention_scale_mixed_burst_r1_k1_adaptive | 1 | 29 | 0 | 17.467 |
| retention_scale_agent_paced_r1_k16_fifo_request | 3 | - | - | - |
| retention_scale_agent_paced_r1_k16_fifo_task | 3 | - | - | - |
| retention_scale_agent_paced_r1_k16_adaptive | 3 | 0 | 0 | - |
| retention_scale_agent_paced_r1_k8_fifo_request | 3 | - | - | - |
| retention_scale_agent_paced_r1_k8_fifo_task | 3 | - | - | - |
| retention_scale_agent_paced_r1_k8_adaptive | 3 | 0 | 0 | - |
| retention_scale_agent_paced_r1_k4_fifo_request | 3 | - | - | - |
| retention_scale_agent_paced_r1_k4_fifo_task | 3 | - | - | - |
| retention_scale_agent_paced_r1_k4_adaptive | 3 | 0 | 0 | - |
| retention_scale_agent_paced_r1_k2_fifo_request | 2 | - | - | - |
| retention_scale_agent_paced_r1_k2_fifo_task | 2 | - | - | - |
| retention_scale_agent_paced_r1_k2_adaptive | 2 | 5 | 3 | 34.439 |
| retention_scale_agent_paced_r1_k1_fifo_request | 1 | - | - | - |
| retention_scale_agent_paced_r1_k1_fifo_task | 1 | - | - | - |
| retention_scale_agent_paced_r1_k1_adaptive | 1 | 11 | 0 | 31.347 |

</details>

<details>
<summary>Bounded resume priority (14 runs)</summary>

[Per-run CSV](../results/phase2_resume/report/runs.csv) and [per-family CSV](../results/phase2_resume/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio | fresh queue p95 s | fresh queue max s | returning queue p95 s | returning queue max s | released resume queue p95 s | released resume queue max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| resume_dev_0p5s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 17.7623 | 42.1259 | 43.1194 | 9.5524 | 20.0865 | 0.0 | {"ok": 20} | 43.37 | 0.46115 | 0.23057 | 17.6035 | 25.2271 | 0.9101 | 0 | 0 | 1.324 | 1.014 | 18.3087 | 18.6365 | 12.8519 | 13.5059 | 13.0531 | 13.5059 |
| resume_dev_2p0s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 16.7882 | 47.9967 | 48.6855 | 9.642 | 20.6482 | 0.0 | {"ok": 20} | 48.86 | 0.40933 | 0.20467 | 16.6314 | 25.4169 | 0.9186 | 0 | 0 | 1.458 | 1.015 | 17.312 | 17.3345 | 13.8981 | 13.9161 | 13.9036 | 13.9161 |
| resume_mixed_burst_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 16.3672 | 61.6417 | 61.6419 | 9.723 | 21.9183 | 0.0 | {"ok": 20} | 61.64 | 0.32446 | 0.16223 | 15.7066 | 21.5934 | 1.2811 | 0 | 0 | 1.567 | 1.016 | 17.0282 | 18.8769 | 12.9383 | 13.7176 | 13.3734 | 13.7176 |
| resume_mixed_burst_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 16.7803 | 65.1193 | 65.6248 | 10.0358 | 22.6094 | 0.0 | {"ok": 20} | 65.75 | 0.30418 | 0.15209 | 16.1172 | 22.1331 | 1.2918 | 0 | 0 | 1.549 | 1.016 | 17.4463 | 19.3453 | 13.2501 | 14.0905 | 13.7454 | 14.0905 |
| resume_mixed_burst_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 26.9385 | 93.0311 | 93.2268 | 0.0 | 5.6484 | 0.0 | {"ok": 20} | 93.28 | 0.21441 | 0.09648 | 3.0914 | 52.3761 | 4.6704 | 0 | 0 | 4.071 | 3.046 | 5.6484 | 5.6495 | 0.0 | 0.0 | - | - |
| resume_mixed_burst_r1_k16_adaptive_resume | 20 | 20 | 0 | 1.0 | 27.346 | 96.009 | 96.1311 | 0.0 | 5.1282 | 0.0 | {"ok": 20} | 96.16 | 0.20799 | 0.10399 | 2.8904 | 49.8961 | 4.7881 | 0 | 0 | 7.867 | 5.853 | 5.1282 | 5.8124 | 0.0 | 0.0 | - | - |
| resume_mixed_burst_r2_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.4717 | 64.3307 | 64.3469 | 10.3685 | 23.5011 | 0.0 | {"ok": 20} | 64.35 | 0.3108 | 0.1554 | 16.7941 | 22.9526 | 1.3209 | 0 | 0 | 1.58 | 1.015 | 18.1538 | 20.1017 | 13.8816 | 14.7406 | 14.3766 | 14.7406 |
| resume_mixed_burst_r2_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 17.5765 | 64.6617 | 64.6779 | 10.4414 | 23.836 | 0.0 | {"ok": 20} | 64.68 | 0.30921 | 0.15461 | 16.8984 | 23.2302 | 1.3208 | 0 | 0 | 1.586 | 1.016 | 18.2611 | 20.2691 | 14.1425 | 15.0428 | 14.6608 | 15.0428 |
| resume_mixed_burst_r2_k16_adaptive | 20 | 20 | 0 | 1.0 | 27.4338 | 96.2657 | 96.3871 | 0.0 | 5.1428 | 0.0 | {"ok": 20} | 96.42 | 0.20743 | 0.10371 | 2.8938 | 50.0568 | 4.8007 | 0 | 0 | 7.961 | 5.918 | 5.1428 | 5.8316 | 0.0 | 0.0 | - | - |
| resume_mixed_burst_r2_k16_adaptive_resume | 20 | 20 | 0 | 1.0 | 27.3374 | 97.6304 | 97.7513 | 0.0 | 5.1606 | 0.0 | {"ok": 20} | 97.78 | 0.20454 | 0.10227 | 2.9076 | 50.1673 | 4.8181 | 0 | 0 | 7.878 | 5.864 | 5.1606 | 5.8452 | 0.0 | 0.0 | - | - |
| resume_agent_paced_r1_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.1884 | 22.2336 | 22.2342 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.94 | 0.08458 | 0.0 | 0.0 | 2.2299 | 0.7775 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| resume_agent_paced_r1_k4_adaptive_resume | 6 | 6 | 0 | 1.0 | 22.1892 | 22.2229 | 22.2288 | 0.0 | 0.0001 | 0.0 | {"ok": 6} | 70.94 | 0.08458 | 0.0 | 0.0 | 2.2255 | 0.7818 | 0 | 0 | - | - | 0.0001 | 0.0001 | 0.0 | 0.0 | - | - |
| resume_agent_paced_r2_k4_adaptive | 6 | 6 | 0 | 1.0 | 22.1676 | 22.217 | 22.2232 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.93 | 0.08459 | 0.0 | 0.0 | 2.1984 | 0.7728 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| resume_agent_paced_r2_k4_adaptive_resume | 6 | 6 | 0 | 1.0 | 22.1546 | 22.2073 | 22.2123 | 0.0 | 0.0 | 0.0 | {"ok": 6} | 70.92 | 0.0846 | 0.0 | 0.0 | 2.1985 | 0.7701 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| resume_dev_0p5s_r1_k4_adaptive_resume | 8604.9 | 834.3 | 8596.9 | 813.5 | 21815 | 5277 |
| resume_dev_2p0s_r1_k4_adaptive_resume | 8604.9 | 838.0 | 8596.9 | 813.5 | 21729 | 5331 |
| resume_mixed_burst_r1_k4_adaptive | 8604.9 | 834.7 | 8596.9 | 813.7 | 32528 | 18025 |
| resume_mixed_burst_r1_k4_adaptive_resume | 8604.9 | 835.2 | 8596.9 | 813.7 | 31375 | 19178 |
| resume_mixed_burst_r1_k16_adaptive | 8604.9 | 856.5 | 8600.9 | 817.0 | 21237 | 28819 |
| resume_mixed_burst_r1_k16_adaptive_resume | 8604.9 | 858.1 | 8596.9 | 815.9 | 21238 | 29543 |
| resume_mixed_burst_r2_k4_adaptive | 8604.9 | 835.0 | 8596.9 | 813.8 | 32528 | 18025 |
| resume_mixed_burst_r2_k4_adaptive_resume | 8604.9 | 835.1 | 8596.9 | 813.7 | 32528 | 18025 |
| resume_mixed_burst_r2_k16_adaptive | 8604.9 | 858.2 | 8596.9 | 816.0 | 21238 | 29543 |
| resume_mixed_burst_r2_k16_adaptive_resume | 8604.9 | 858.1 | 8596.9 | 816.0 | 21238 | 29543 |
| resume_agent_paced_r1_k4_adaptive | 8604.9 | 836.3 | 8602.9 | 815.5 | 14535 | 28651 |
| resume_agent_paced_r1_k4_adaptive_resume | 8604.9 | 836.4 | 8602.9 | 815.5 | 14535 | 28651 |
| resume_agent_paced_r2_k4_adaptive | 8604.9 | 836.4 | 8602.9 | 815.6 | 14535 | 28651 |
| resume_agent_paced_r2_k4_adaptive_resume | 8604.9 | 836.4 | 8602.9 | 815.5 | 14535 | 28651 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| resume_dev_0p5s_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 5316 | 127.5 | 667.55 | 0 | 12 | 1 | 122.5732 |
| resume_dev_2p0s_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 5268 | 122.0 | 734.6 | 0 | 10 | 1 | 107.8183 |
| resume_mixed_burst_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6601 | 128.0 | 436.6 | 0 | 25 | 0 | 107.0896 |
| resume_mixed_burst_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6579 | 128.0 | 436.6 | 0 | 25 | 0 | 100.0608 |
| resume_mixed_burst_r1_k16_adaptive | 9 | 15 | 0.6 | 5 | 0 | 6335 | 128.0 | 438.4 | 0 | 26 | 0 | 67.9138 |
| resume_mixed_burst_r1_k16_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6469 | 128.0 | 412.0 | 0 | 27 | 0 | 67.2733 |
| resume_mixed_burst_r2_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6602 | 128.0 | 436.6 | 0 | 25 | 0 | 102.5952 |
| resume_mixed_burst_r2_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6602 | 128.0 | 436.6 | 0 | 25 | 0 | 102.0717 |
| resume_mixed_burst_r2_k16_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6469 | 128.0 | 412.0 | 0 | 27 | 0 | 67.0919 |
| resume_mixed_burst_r2_k16_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6505 | 128.0 | 412.0 | 0 | 27 | 0 | 66.5269 |
| resume_agent_paced_r1_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2391 |
| resume_agent_paced_r1_k4_adaptive_resume | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2391 |
| resume_agent_paced_r2_k4_adaptive | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2414 |
| resume_agent_paced_r2_k4_adaptive_resume | 0 | 0 | - | 6 | 0 | 1152 | 64.0 | 64.0 | 0 | 12 | 6 | 16.2437 |

**Admission, placement, and scheduler decisions**

| Run | release | keep | decision p95 us | peak inflight requests |
|---|---:|---:|---:|---:|
| resume_dev_0p5s_r1_k4_adaptive_resume | 10 | 0 | 20.075 | 4 |
| resume_dev_2p0s_r1_k4_adaptive_resume | 10 | 0 | 21.865 | 4 |
| resume_mixed_burst_r1_k4_adaptive | 19 | 0 | 21.757 | 4 |
| resume_mixed_burst_r1_k4_adaptive_resume | 18 | 0 | 34.647 | 4 |
| resume_mixed_burst_r1_k16_adaptive | 0 | 0 | - | 16 |
| resume_mixed_burst_r1_k16_adaptive_resume | 0 | 0 | - | 16 |
| resume_mixed_burst_r2_k4_adaptive | 19 | 0 | 25.297 | 4 |
| resume_mixed_burst_r2_k4_adaptive_resume | 19 | 0 | 20.763 | 4 |
| resume_mixed_burst_r2_k16_adaptive | 0 | 0 | - | 16 |
| resume_mixed_burst_r2_k16_adaptive_resume | 0 | 0 | - | 16 |
| resume_agent_paced_r1_k4_adaptive | 0 | 0 | - | 3 |
| resume_agent_paced_r1_k4_adaptive_resume | 0 | 0 | - | 3 |
| resume_agent_paced_r2_k4_adaptive | 0 | 0 | - | 3 |
| resume_agent_paced_r2_k4_adaptive_resume | 0 | 0 | - | 3 |

</details>

<details>
<summary>Higher resume thresholds (18 runs)</summary>

[Per-run CSV](../results/phase2_resume_thresholds/report/runs.csv) and [per-family CSV](../results/phase2_resume_thresholds/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio | fresh queue p95 s | fresh queue max s | returning queue p95 s | returning queue max s | released resume queue p95 s | released resume queue max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| resume_dev_batch_fifo_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.7587 | 42.1026 | 43.095 | 9.5452 | 20.0713 | 0.0 | {"ok": 20} | 43.34 | 0.46147 | 0.23073 | 17.5994 | 25.2258 | 0.9138 | 0 | 0 | 1.324 | 1.014 | 18.3066 | 18.6343 | 12.8564 | 13.513 | 13.0585 | 13.513 |
| resume_dev_batch_2s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 15.2698 | 45.5108 | 46.6022 | 9.7067 | 19.3891 | 0.0 | {"ok": 20} | 46.88 | 0.42662 | 0.19198 | 15.7174 | 25.2626 | 0.9051 | 0 | 0 | 1.465 | 1.014 | 16.473 | 18.2024 | 13.385 | 14.3036 | 13.6676 | 14.3036 |
| resume_dev_batch_5s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 15.6006 | 46.1416 | 47.2312 | 9.8871 | 19.8816 | 0.0 | {"ok": 20} | 47.51 | 0.42096 | 0.18943 | 16.0507 | 25.7993 | 0.9144 | 0 | 0 | 1.467 | 1.013 | 16.81 | 18.5475 | 13.6973 | 14.6257 | 13.983 | 14.6257 |
| resume_dev_batch_10s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 16.5455 | 42.3506 | 42.7721 | 11.1622 | 19.9006 | 0.0 | {"ok": 20} | 42.88 | 0.46642 | 0.23321 | 17.6295 | 27.9472 | 0.9185 | 0 | 0 | 1.271 | 1.011 | 18.0869 | 18.5692 | 8.381 | 9.7991 | 8.8173 | 9.7991 |
| resume_dev_batch_20s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 17.9433 | 44.0052 | 47.2658 | 6.7637 | 21.0367 | 0.0 | {"ok": 20} | 48.08 | 0.41597 | 0.20799 | 20.3609 | 31.5833 | 0.9407 | 0 | 0 | 1.125 | 1.052 | 21.0367 | 21.244 | 3.4396 | 4.5738 | 4.0503 | 4.5738 |
| resume_dev_steady_fifo_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 13.9101 | 37.7153 | 38.5788 | 5.3618 | 15.9134 | 0.0 | {"ok": 20} | 47.16 | 0.42409 | 0.21204 | 12.5518 | 22.6958 | 0.9592 | 0 | 0 | 1.44 | 0.975 | 12.6461 | 12.8275 | 12.2333 | 12.458 | 12.3197 | 12.458 |
| resume_dev_steady_2s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 12.4512 | 39.9286 | 41.2705 | 5.4879 | 18.3089 | 0.0 | {"ok": 20} | 49.34 | 0.40535 | 0.20268 | 13.6316 | 23.1595 | 0.9669 | 0 | 0 | 2.244 | 0.968 | 9.8471 | 12.8495 | 15.2934 | 15.6819 | 15.4129 | 15.6819 |
| resume_dev_steady_5s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 11.8707 | 38.2944 | 38.9151 | 6.4668 | 14.5364 | 0.0 | {"ok": 20} | 47.76 | 0.41876 | 0.18844 | 11.9268 | 23.6765 | 0.9706 | 0 | 0 | 1.403 | 0.974 | 11.6873 | 12.4278 | 11.9268 | 12.0785 | 11.9851 | 12.0785 |
| resume_dev_steady_10s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 11.9776 | 37.4213 | 38.5863 | 4.8386 | 13.034 | 0.0 | {"ok": 20} | 47.88 | 0.41771 | 0.18797 | 11.5576 | 24.9859 | 0.9729 | 0 | 0 | 1.29 | 0.976 | 11.833 | 12.8803 | 5.7393 | 5.7602 | 5.7474 | 5.7602 |
| resume_dev_steady_20s_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 14.8492 | 39.5798 | 40.6819 | 2.2228 | 14.2052 | 0.0 | {"ok": 20} | 49.96 | 0.40032 | 0.18014 | 14.1224 | 23.5782 | 1.0386 | 0 | 0 | 1.047 | 0.978 | 14.2052 | 14.3082 | 1.6601 | 1.709 | 1.6864 | 1.709 |
| resume_heldout_batch_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.6826 | 65.1048 | 65.1207 | 10.5432 | 23.9466 | 0.0 | {"ok": 20} | 65.13 | 0.30708 | 0.15354 | 17.0045 | 23.3082 | 1.3194 | 0 | 0 | 1.585 | 1.015 | 18.3651 | 20.3383 | 14.1381 | 14.9901 | 14.6299 | 14.9901 |
| resume_heldout_batch_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 17.8955 | 65.4555 | 65.4557 | 10.6176 | 24.1495 | 0.0 | {"ok": 20} | 65.46 | 0.30553 | 0.15277 | 17.214 | 23.5228 | 1.3237 | 0 | 0 | 1.586 | 1.015 | 18.5842 | 20.595 | 14.341 | 15.251 | 14.8715 | 15.251 |
| resume_heldout_batch_r2_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.8015 | 65.1871 | 65.2191 | 10.6044 | 24.3202 | 0.0 | {"ok": 20} | 65.23 | 0.30661 | 0.1533 | 17.1155 | 23.5371 | 1.3273 | 0 | 0 | 1.586 | 1.015 | 18.4947 | 20.5235 | 14.3058 | 15.1853 | 14.7734 | 15.1853 |
| resume_heldout_batch_r2_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 17.9924 | 65.0638 | 65.0799 | 10.6543 | 24.0839 | 0.0 | {"ok": 20} | 65.09 | 0.30727 | 0.15363 | 17.312 | 23.5202 | 1.3271 | 0 | 0 | 1.573 | 1.015 | 18.6782 | 20.6455 | 14.3255 | 15.2292 | 14.8791 | 15.2292 |
| resume_heldout_steady_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 14.3634 | 58.6647 | 59.3777 | 5.3645 | 18.6527 | 0.0 | {"ok": 20} | 69.06 | 0.2896 | 0.1448 | 13.6114 | 19.4695 | 0.9667 | 0 | 0 | 1.714 | 0.977 | 13.2912 | 14.0446 | 12.9709 | 14.1792 | 13.9169 | 14.1792 |
| resume_heldout_steady_r1_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 13.1353 | 65.977 | 67.3915 | 11.1706 | 17.4972 | 0.0 | {"ok": 20} | 75.38 | 0.26532 | 0.13266 | 12.2567 | 20.4774 | 0.9623 | 0 | 0 | 1.526 | 0.979 | 12.6631 | 14.7461 | 7.4934 | 7.9988 | 7.9669 | 7.9988 |
| resume_heldout_steady_r2_k4_adaptive | 20 | 20 | 0 | 1.0 | 14.5045 | 58.4008 | 59.0995 | 5.4222 | 18.5304 | 0.0 | {"ok": 20} | 68.77 | 0.29082 | 0.14541 | 13.6086 | 19.5485 | 0.9653 | 0 | 0 | 1.679 | 0.978 | 13.4624 | 14.2172 | 12.9464 | 14.3148 | 13.849 | 14.3148 |
| resume_heldout_steady_r2_k4_adaptive_resume | 20 | 20 | 0 | 1.0 | 13.0173 | 60.2605 | 61.5854 | 11.1168 | 17.3796 | 0.0 | {"ok": 20} | 69.67 | 0.28707 | 0.14353 | 12.151 | 20.3765 | 0.9636 | 0 | 0 | 1.534 | 0.979 | 12.5461 | 14.5901 | 7.5266 | 8.0288 | 7.9818 | 8.0288 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached |
|---|---:|---:|---:|---:|---:|---:|
| resume_dev_batch_fifo_r1_k4_adaptive | 8604.9 | 834.4 | 8596.9 | 813.5 | 21815 | 5277 |
| resume_dev_batch_2s_r1_k4_adaptive_resume | 8604.9 | 834.2 | 8596.9 | 813.5 | 21439 | 5505 |
| resume_dev_batch_5s_r1_k4_adaptive_resume | 8604.9 | 834.4 | 8596.9 | 813.5 | 21439 | 5505 |
| resume_dev_batch_10s_r1_k4_adaptive_resume | 8612.9 | 839.1 | 8596.9 | 813.6 | 21594 | 5048 |
| resume_dev_batch_20s_r1_k4_adaptive_resume | 8612.9 | 837.4 | 8596.9 | 813.4 | 21006 | 5794 |
| resume_dev_steady_fifo_r1_k4_adaptive | 8612.9 | 837.1 | 8596.9 | 812.9 | 21115 | 5672 |
| resume_dev_steady_2s_r1_k4_adaptive_resume | 8604.9 | 834.4 | 8596.9 | 813.1 | 21609 | 5181 |
| resume_dev_steady_5s_r1_k4_adaptive_resume | 8612.9 | 837.5 | 8596.9 | 813.0 | 21093 | 5991 |
| resume_dev_steady_10s_r1_k4_adaptive_resume | 8612.9 | 837.5 | 8596.9 | 813.0 | 21400 | 5404 |
| resume_dev_steady_20s_r1_k4_adaptive_resume | 8604.9 | 834.5 | 8596.9 | 812.9 | 20758 | 6326 |
| resume_heldout_batch_r1_k4_adaptive | 8604.9 | 835.3 | 8596.9 | 813.7 | 32528 | 18025 |
| resume_heldout_batch_r1_k4_adaptive_resume | 8604.9 | 835.1 | 8596.9 | 813.8 | 32528 | 18025 |
| resume_heldout_batch_r2_k4_adaptive | 8604.9 | 835.0 | 8596.9 | 813.7 | 32528 | 18025 |
| resume_heldout_batch_r2_k4_adaptive_resume | 8604.9 | 835.5 | 8596.9 | 813.8 | 32528 | 18025 |
| resume_heldout_steady_r1_k4_adaptive | 8604.9 | 835.1 | 8596.9 | 813.0 | 30836 | 19913 |
| resume_heldout_steady_r1_k4_adaptive_resume | 8612.9 | 840.2 | 8596.9 | 812.9 | 28263 | 22461 |
| resume_heldout_steady_r2_k4_adaptive | 8604.9 | 835.0 | 8596.9 | 812.9 | 30836 | 19913 |
| resume_heldout_steady_r2_k4_adaptive_resume | 8612.9 | 840.2 | 8596.9 | 812.9 | 28727 | 21997 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| resume_dev_batch_fifo_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 5316 | 127.5 | 667.55 | 0 | 12 | 1 | 122.6581 |
| resume_dev_batch_2s_r1_k4_adaptive_resume | 9 | 15 | 0.6 | 5 | 2 | 5233 | 126.0 | 677.35 | 0 | 11 | 0 | 111.6254 |
| resume_dev_batch_5s_r1_k4_adaptive_resume | 9 | 15 | 0.6 | 5 | 2 | 5230 | 126.0 | 677.35 | 0 | 11 | 0 | 110.0821 |
| resume_dev_batch_10s_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 5085 | 88.5 | 728.9 | 0 | 9 | 0 | 118.5868 |
| resume_dev_batch_20s_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 5236 | 126.0 | 699.4 | 0 | 11 | 1 | 108.9018 |
| resume_dev_steady_fifo_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 5165 | 121.5 | 680.55 | 0 | 9 | 1 | 109.5208 |
| resume_dev_steady_2s_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 5171 | 121.5 | 680.2 | 0 | 10 | 1 | 104.8034 |
| resume_dev_steady_5s_r1_k4_adaptive_resume | 9 | 15 | 0.6 | 5 | 2 | 5262 | 126.5 | 694.8 | 0 | 12 | 0 | 110.1759 |
| resume_dev_steady_10s_r1_k4_adaptive_resume | 9 | 15 | 0.6 | 5 | 2 | 5263 | 125.0 | 688.7 | 0 | 11 | 1 | 109.9206 |
| resume_dev_steady_20s_r1_k4_adaptive_resume | 9 | 15 | 0.6 | 5 | 2 | 5202 | 126.5 | 655.8 | 0 | 12 | 0 | 104.1233 |
| resume_heldout_batch_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6601 | 128.0 | 436.6 | 0 | 25 | 0 | 101.3511 |
| resume_heldout_batch_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6602 | 128.0 | 436.6 | 0 | 25 | 0 | 100.8555 |
| resume_heldout_batch_r2_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6601 | 128.0 | 436.6 | 0 | 25 | 0 | 101.1958 |
| resume_heldout_batch_r2_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6602 | 128.0 | 436.6 | 0 | 25 | 0 | 101.4288 |
| resume_heldout_steady_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 1 | 6754 | 128.0 | 438.4 | 0 | 27 | 0 | 97.799 |
| resume_heldout_steady_r1_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6429 | 128.0 | 394.2 | 0 | 27 | 0 | 85.2879 |
| resume_heldout_steady_r2_k4_adaptive | 10 | 15 | 0.6667 | 5 | 1 | 6754 | 128.0 | 438.4 | 0 | 27 | 0 | 98.2114 |
| resume_heldout_steady_r2_k4_adaptive_resume | 10 | 15 | 0.6667 | 5 | 2 | 6457 | 128.0 | 394.2 | 0 | 27 | 0 | 92.6798 |

**Admission, placement, and scheduler decisions**

| Run | release | keep | decision p95 us | peak inflight requests | resume priority dispatches | fresh aged dispatches |
|---|---:|---:|---:|---:|---:|---:|
| resume_dev_batch_fifo_r1_k4_adaptive | 10 | 0 | 21.923 | 4 | 0 | 0 |
| resume_dev_batch_2s_r1_k4_adaptive_resume | 10 | 0 | 26.678 | 4 | 0 | 9 |
| resume_dev_batch_5s_r1_k4_adaptive_resume | 10 | 0 | 21.646 | 4 | 0 | 9 |
| resume_dev_batch_10s_r1_k4_adaptive_resume | 10 | 0 | 20.076 | 4 | 2 | 9 |
| resume_dev_batch_20s_r1_k4_adaptive_resume | 7 | 0 | 18.294 | 4 | 5 | 2 |
| resume_dev_steady_fifo_r1_k4_adaptive | 9 | 0 | 19.078 | 4 | 0 | 0 |
| resume_dev_steady_2s_r1_k4_adaptive_resume | 10 | 0 | 24.081 | 4 | 0 | 9 |
| resume_dev_steady_5s_r1_k4_adaptive_resume | 9 | 0 | 20.46 | 4 | 1 | 9 |
| resume_dev_steady_10s_r1_k4_adaptive_resume | 9 | 0 | 20.999 | 4 | 3 | 5 |
| resume_dev_steady_20s_r1_k4_adaptive_resume | 7 | 0 | 20.411 | 4 | 5 | 0 |
| resume_heldout_batch_r1_k4_adaptive | 19 | 0 | 27.694 | 4 | 0 | 0 |
| resume_heldout_batch_r1_k4_adaptive_resume | 19 | 0 | 21.522 | 4 | 0 | 8 |
| resume_heldout_batch_r2_k4_adaptive | 19 | 0 | 20.622 | 4 | 0 | 0 |
| resume_heldout_batch_r2_k4_adaptive_resume | 19 | 0 | 21.052 | 4 | 0 | 8 |
| resume_heldout_steady_r1_k4_adaptive | 17 | 1 | 27.712 | 4 | 0 | 0 |
| resume_heldout_steady_r1_k4_adaptive_resume | 14 | 0 | 21.305 | 4 | 3 | 8 |
| resume_heldout_steady_r2_k4_adaptive | 17 | 1 | 22.179 | 4 | 0 | 0 |
| resume_heldout_steady_r2_k4_adaptive_resume | 15 | 0 | 19.713 | 4 | 3 | 8 |

</details>

<details>
<summary>Prefix placement (28 runs)</summary>

[Per-run CSV](../results/phase2_prefix_placement/report/runs.csv) and [per-family CSV](../results/phase2_prefix_placement/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio | fresh queue p95 s | fresh queue max s | returning queue p95 s | returning queue max s | released resume queue p95 s | released resume queue max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prefix_shared_first_free_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 35.0384 | 40.974 | 40.9902 | 22.3498 | 28.7433 | 0.0 | {"ok": 20} | 41.0 | 0.4878 | 0.0 | 10.5011 | 13.1331 | 0.9994 | 0 | 0 | - | - | 10.6972 | 10.698 | 9.4573 | 9.6671 | - | - |
| prefix_shared_first_free_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 30.0416 | 49.8023 | 49.8025 | 20.0585 | 39.9387 | 39.9387 | {"ok": 20} | 49.81 | 0.40153 | 0.0 | 0.0 | 2.6784 | 1.0463 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_shared_first_free_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 36.2471 | 42.533 | 42.5491 | 23.2767 | 29.9025 | 0.0 | {"ok": 20} | 42.55 | 0.47004 | 0.0 | 10.7248 | 13.4735 | 1.0231 | 0 | 0 | - | - | 10.9241 | 10.9247 | 9.958 | 10.2295 | 9.958 | 10.2295 |
| prefix_shared_first_free_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 29.2552 | 30.9257 | 30.942 | 2.4682 | 7.5875 | 0.0 | {"ok": 20} | 30.95 | 0.6462 | 0.0 | 7.0475 | 14.4662 | 4.7895 | 0 | 0 | - | - | 7.0526 | 7.1061 | 4.1759 | 4.1773 | - | - |
| prefix_shared_first_free_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 17.2028 | 30.4355 | 30.4358 | 0.0 | 16.9039 | 16.9039 | {"ok": 20} | 30.45 | 0.65681 | 0.0 | 0.0 | 7.2148 | 4.614 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_shared_first_free_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 21.4556 | 26.3438 | 26.3596 | 0.3258 | 9.4847 | 0.0 | {"ok": 20} | 26.37 | 0.75844 | 0.0 | 7.0014 | 9.0098 | 4.5928 | 0 | 0 | - | - | 7.0451 | 7.1832 | 2.6086 | 2.6127 | 2.6115 | 2.6127 |
| prefix_shared_score_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 36.7696 | 43.0682 | 43.0844 | 23.5815 | 30.4508 | 0.0 | {"ok": 20} | 43.09 | 0.46414 | 0.0 | 10.9133 | 13.6427 | 1.0247 | 0 | 0 | - | - | 11.1156 | 11.1161 | 10.1471 | 10.4175 | - | - |
| prefix_shared_score_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 31.1291 | 51.2859 | 51.2862 | 20.8163 | 41.2739 | 41.2739 | {"ok": 20} | 51.29 | 0.38994 | 0.0 | 0.0 | 2.8574 | 0.9788 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_shared_score_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 36.9741 | 43.3221 | 43.3383 | 23.7776 | 30.5931 | 0.0 | {"ok": 20} | 43.34 | 0.46147 | 0.0 | 10.9322 | 13.7332 | 1.0297 | 0 | 0 | - | - | 11.1377 | 11.1383 | 10.1746 | 10.4564 | 10.1746 | 10.4564 |
| prefix_shared_score_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 26.0821 | 28.226 | 28.2422 | 1.2103 | 10.614 | 0.0 | {"ok": 20} | 28.25 | 0.70796 | 0.0 | 7.034 | 12.4085 | 4.8769 | 0 | 0 | - | - | 7.0708 | 7.0717 | 3.0487 | 3.5412 | - | - |
| prefix_shared_score_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 16.9462 | 26.4439 | 26.4442 | 0.0 | 16.8814 | 16.8814 | {"ok": 20} | 26.46 | 0.75586 | 0.0 | 0.0 | 7.2544 | 4.4298 | 0 | 0 | - | - | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_shared_score_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 21.768 | 27.0874 | 27.1032 | 0.4657 | 10.2876 | 0.0 | {"ok": 20} | 27.11 | 0.73774 | 0.0 | 7.051 | 9.186 | 4.4296 | 0 | 0 | - | - | 7.1351 | 7.19 | 2.1783 | 2.6998 | 2.326 | 2.6998 |
| prefix_shared_native_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 28.5041 | 33.0729 | 33.0896 | 18.0558 | 22.7208 | 0.0 | {"ok": 20} | 33.1 | 0.60423 | 0.0 | 8.6665 | 10.6003 | 0.5311 | 0 | 0 | - | - | 8.696 | 8.7776 | 7.296 | 7.2972 | - | - |
| prefix_shared_native_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 24.1552 | 27.3173 | 27.3175 | 0.9037 | 7.4297 | 0.0 | {"ok": 20} | 27.32 | 0.73206 | 0.0 | 6.9402 | 12.2362 | 4.1391 | 0 | 0 | - | - | 6.9444 | 6.9952 | 2.459 | 2.5236 | - | - |
| prefix_mixed_first_free_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 16.8162 | 64.8953 | 65.1368 | 9.9911 | 22.5653 | 0.0 | {"ok": 20} | 65.2 | 0.30675 | 0.15337 | 16.1383 | 22.1643 | 1.3046 | 0 | 0 | 1.532 | 1.016 | 17.4928 | 19.3738 | 13.3326 | 14.1258 | - | - |
| prefix_mixed_first_free_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 26.7728 | 75.205 | 81.8317 | 12.9438 | 29.8385 | 29.8385 | {"ok": 20} | 83.49 | 0.23955 | 0.11977 | 0.0 | 12.2165 | 1.1371 | 0 | 0 | 1.361 | 1.01 | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_mixed_first_free_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.0878 | 63.0686 | 63.1008 | 10.4884 | 21.6679 | 0.0 | {"ok": 20} | 63.11 | 0.31691 | 0.15845 | 16.4105 | 22.8521 | 1.0951 | 0 | 0 | 1.472 | 1.016 | 17.812 | 20.586 | 12.8024 | 15.1629 | 13.6635 | 15.1629 |
| prefix_mixed_first_free_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 22.5408 | 82.6698 | 82.7922 | 0.0084 | 5.0936 | 0.0 | {"ok": 20} | 82.82 | 0.24149 | 0.12074 | 3.1472 | 43.1014 | 4.7505 | 0 | 0 | 4.093 | 3.052 | 5.0936 | 5.7742 | 0.0001 | 0.0004 | - | - |
| prefix_mixed_first_free_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 25.2136 | 101.226 | 101.3312 | 0.0 | 4.3848 | 4.3848 | {"ok": 20} | 101.38 | 0.19728 | 0.09864 | 0.0 | 46.2905 | 4.8028 | 0 | 0 | 4.181 | 3.095 | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_mixed_first_free_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 26.4702 | 96.4296 | 96.6571 | 0.0 | 4.244 | 0.0 | {"ok": 20} | 96.72 | 0.20678 | 0.09305 | 1.9907 | 52.2097 | 5.7691 | 0 | 0 | 3.183 | 1.002 | 4.244 | 6.3296 | 0.0 | 0.0 | - | - |
| prefix_mixed_score_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 17.8755 | 66.6977 | 66.9256 | 10.5644 | 23.7926 | 0.0 | {"ok": 20} | 66.98 | 0.2986 | 0.1493 | 17.1919 | 23.441 | 1.3355 | 0 | 0 | 1.515 | 1.015 | 18.5598 | 20.4975 | 14.2692 | 15.1836 | - | - |
| prefix_mixed_score_r1_k4_fifo_task | 20 | 20 | 0 | 1.0 | 27.5363 | 71.084 | 80.5809 | 13.1535 | 30.7518 | 30.7518 | {"ok": 20} | 82.96 | 0.24108 | 0.12054 | 0.0 | 14.0448 | 1.3329 | 0 | 0 | 1.415 | 1.007 | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_mixed_score_r1_k4_adaptive | 20 | 20 | 0 | 1.0 | 17.2066 | 63.7403 | 63.7722 | 10.5117 | 22.0365 | 0.0 | {"ok": 20} | 63.78 | 0.31358 | 0.15679 | 16.5189 | 23.0646 | 1.1004 | 0 | 0 | 1.485 | 1.016 | 17.9414 | 20.7242 | 12.9465 | 15.3626 | 13.7656 | 15.3626 |
| prefix_mixed_score_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 23.1614 | 80.9524 | 81.0446 | 0.0084 | 4.2504 | 0.0 | {"ok": 20} | 81.07 | 0.2467 | 0.12335 | 2.1208 | 45.2643 | 5.5241 | 0 | 0 | 2.006 | 1.001 | 4.2504 | 4.2516 | 0.0005 | 0.0005 | - | - |
| prefix_mixed_score_r1_k16_fifo_task | 20 | 20 | 0 | 1.0 | 25.1828 | 101.1899 | 101.2953 | 0.0 | 4.3764 | 4.3764 | {"ok": 20} | 101.34 | 0.19736 | 0.09868 | 0.0 | 46.2548 | 4.7974 | 0 | 0 | 4.19 | 3.1 | 0.0 | 0.0 | 0.0 | 0.0 | - | - |
| prefix_mixed_score_r1_k16_adaptive | 20 | 20 | 0 | 1.0 | 25.3514 | 92.024 | 92.1737 | 0.0 | 5.3151 | 0.0 | {"ok": 20} | 92.21 | 0.2169 | 0.0976 | 1.4292 | 48.3211 | 5.7718 | 0 | 0 | 5.444 | 1.773 | 5.3151 | 5.3163 | 0.0 | 0.0 | - | - |
| prefix_mixed_native_r1_k4_fifo_request | 20 | 20 | 0 | 1.0 | 34.8933 | 117.1092 | 119.0586 | 17.287 | 53.4818 | 0.0 | {"ok": 20} | 119.55 | 0.16729 | 0.08365 | 37.6935 | 51.9029 | 1.0028 | 0 | 0 | 1.843 | 1.015 | 36.1347 | 45.2502 | 37.5567 | 41.9473 | - | - |
| prefix_mixed_native_r1_k16_fifo_request | 20 | 20 | 0 | 1.0 | 17.8589 | 72.4449 | 72.5352 | 0.009 | 4.4863 | 0.0 | {"ok": 20} | 72.56 | 0.27563 | 0.13782 | 3.2222 | 36.6114 | 4.1194 | 0 | 0 | 4.087 | 3.058 | 4.4863 | 5.8937 | 0.0 | 0.0001 | - | - |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached | prefill ms total | initial cached tokens | returning cached tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prefix_shared_first_free_r1_k4_fifo_request | 8604.9 | 835.2 | 8602.9 | 817.2 | 57498 | 7555 | 23203.454 | 371 | 7184 |
| prefix_shared_first_free_r1_k4_fifo_task | 8604.9 | 837.1 | 8602.9 | 818.5 | 22017 | 43036 | 12695.516999999996 | 371 | 42665 |
| prefix_shared_first_free_r1_k4_adaptive | 8604.9 | 835.7 | 8602.9 | 817.7 | 57498 | 7555 | 23598.504999999997 | 371 | 7184 |
| prefix_shared_first_free_r1_k16_fifo_request | 8612.9 | 870.2 | 8602.9 | 819.4 | 58274 | 6779 | 50607.43600000001 | 1098 | 5681 |
| prefix_shared_first_free_r1_k16_fifo_task | 8612.9 | 866.4 | 8602.9 | 819.0 | 21916 | 43137 | 24954.086 | 472 | 42665 |
| prefix_shared_first_free_r1_k16_adaptive | 8612.9 | 864.6 | 8602.9 | 819.3 | 34635 | 30418 | 37645.493999999984 | 3227 | 27191 |
| prefix_shared_score_r1_k4_fifo_request | 8604.9 | 835.8 | 8602.9 | 817.7 | 57498 | 7555 | 23745.11899999999 | 371 | 7184 |
| prefix_shared_score_r1_k4_fifo_task | 8604.9 | 835.6 | 8602.9 | 817.8 | 22017 | 43036 | 13273.611 | 371 | 42665 |
| prefix_shared_score_r1_k4_adaptive | 8604.9 | 835.9 | 8602.9 | 817.8 | 57498 | 7555 | 23746.235000000008 | 371 | 7184 |
| prefix_shared_score_r1_k16_fifo_request | 8612.9 | 868.1 | 8602.9 | 819.4 | 47737 | 17316 | 47273.42199999999 | 3227 | 14089 |
| prefix_shared_score_r1_k16_fifo_task | 8612.9 | 863.9 | 8602.9 | 818.5 | 19161 | 45892 | 26330.469999999994 | 3227 | 42665 |
| prefix_shared_score_r1_k16_adaptive | 8604.9 | 860.2 | 8602.9 | 818.5 | 34953 | 30100 | 31621.60800000001 | 3227 | 26873 |
| prefix_shared_native_r1_k4_fifo_request | 8612.9 | 847.1 | 8602.9 | 815.9 | 19917 | 45136 | 12925.56 | 12896 | 32240 |
| prefix_shared_native_r1_k16_fifo_request | 8612.9 | 869.4 | 8602.9 | 819.7 | 40985 | 24068 | 42306.08800000001 | 2350 | 21718 |
| prefix_mixed_first_free_r1_k4_fifo_request | 8604.9 | 836.4 | 8596.9 | 816.3 | 35327 | 15226 | 14411.828000000001 | 387 | 14839 |
| prefix_mixed_first_free_r1_k4_fifo_task | 8604.9 | 836.0 | 8596.9 | 816.2 | 21064 | 29685 | 10262.787000000004 | 225 | 29460 |
| prefix_mixed_first_free_r1_k4_adaptive | 8604.9 | 836.2 | 8596.9 | 816.2 | 30659 | 19999 | 12510.376999999999 | 387 | 19612 |
| prefix_mixed_first_free_r1_k16_fifo_request | 8604.9 | 858.6 | 8600.9 | 818.5 | 37658 | 12220 | 29409.365000000013 | 51 | 12169 |
| prefix_mixed_first_free_r1_k16_fifo_task | 8604.9 | 862.3 | 8596.9 | 818.5 | 21238 | 29467 | 23906.754999999994 | 51 | 29416 |
| prefix_mixed_first_free_r1_k16_adaptive | 8608.9 | 862.8 | 8600.9 | 818.6 | 21238 | 29075 | 22028.820999999993 | 51 | 29024 |
| prefix_mixed_score_r1_k4_fifo_request | 8604.9 | 836.0 | 8596.9 | 816.2 | 35327 | 15226 | 14704.625 | 387 | 14839 |
| prefix_mixed_score_r1_k4_fifo_task | 8604.9 | 835.3 | 8596.9 | 816.1 | 21177 | 29544 | 10811.586 | 111 | 29433 |
| prefix_mixed_score_r1_k4_adaptive | 8604.9 | 836.1 | 8596.9 | 816.2 | 30659 | 19999 | 12585.190000000002 | 387 | 19612 |
| prefix_mixed_score_r1_k16_fifo_request | 8604.9 | 861.7 | 8600.9 | 818.8 | 34479 | 15134 | 28800.589000000004 | 51 | 15083 |
| prefix_mixed_score_r1_k16_fifo_task | 8604.9 | 862.3 | 8596.9 | 818.5 | 21238 | 29467 | 23889.436999999987 | 51 | 29416 |
| prefix_mixed_score_r1_k16_adaptive | 8604.9 | 857.6 | 8596.9 | 817.5 | 21232 | 28589 | 21175.839999999993 | 51 | 28538 |
| prefix_mixed_native_r1_k4_fifo_request | 8604.9 | 856.1 | 8596.9 | 813.1 | 29957 | 20577 | 13726.439 | 719 | 19858 |
| prefix_mixed_native_r1_k16_fifo_request | 8608.9 | 864.0 | 8602.9 | 819.1 | 21235 | 29071 | 24925.94499999999 | 51 | 29020 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prefix_shared_first_free_r1_k4_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 93.6585 |
| prefix_shared_first_free_r1_k4_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 77.093 |
| prefix_shared_first_free_r1_k4_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 90.2468 |
| prefix_shared_first_free_r1_k16_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 124.0711 |
| prefix_shared_first_free_r1_k16_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 126.1084 |
| prefix_shared_first_free_r1_k16_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 145.62 |
| prefix_shared_score_r1_k4_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 89.1158 |
| prefix_shared_score_r1_k4_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 74.8684 |
| prefix_shared_score_r1_k4_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 88.6018 |
| prefix_shared_score_r1_k16_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 135.9292 |
| prefix_shared_score_r1_k16_fifo_task | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 145.1247 |
| prefix_shared_score_r1_k16_adaptive | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 141.6451 |
| prefix_shared_native_r1_k4_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 116.0121 |
| prefix_shared_native_r1_k16_fifo_request | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 140.5564 |
| prefix_mixed_first_free_r1_k4_fifo_request | 10 | 15 | 0.6667 | 5 | 2 | 6579 | 128.0 | 436.6 | 0 | 25 | 0 | 100.9049 |
| prefix_mixed_first_free_r1_k4_fifo_task | 10 | 15 | 0.6667 | 5 | 1 | 6474 | 128.0 | 434.0 | 0 | 27 | 0 | 77.5422 |
| prefix_mixed_first_free_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6373 | 128.0 | 419.4 | 0 | 25 | 0 | 100.9824 |
| prefix_mixed_first_free_r1_k16_fifo_request | 10 | 15 | 0.6667 | 5 | 1 | 6483 | 128.0 | 424.6 | 0 | 24 | 0 | 78.2782 |
| prefix_mixed_first_free_r1_k16_fifo_task | 10 | 15 | 0.6667 | 5 | 3 | 6564 | 128.0 | 386.0 | 0 | 27 | 0 | 64.7465 |
| prefix_mixed_first_free_r1_k16_adaptive | 9 | 15 | 0.6 | 5 | 3 | 6502 | 128.0 | 438.4 | 0 | 27 | 0 | 67.225 |
| prefix_mixed_score_r1_k4_fifo_request | 10 | 15 | 0.6667 | 5 | 2 | 6579 | 128.0 | 436.6 | 0 | 25 | 0 | 98.2234 |
| prefix_mixed_score_r1_k4_fifo_task | 10 | 15 | 0.6667 | 5 | 0 | 6672 | 128.0 | 460.8 | 0 | 26 | 0 | 80.4243 |
| prefix_mixed_score_r1_k4_adaptive | 10 | 15 | 0.6667 | 5 | 2 | 6373 | 128.0 | 419.4 | 0 | 25 | 0 | 99.9216 |
| prefix_mixed_score_r1_k16_fifo_request | 10 | 15 | 0.6667 | 5 | 1 | 6553 | 128.0 | 433.4 | 0 | 24 | 0 | 80.8314 |
| prefix_mixed_score_r1_k16_fifo_task | 10 | 15 | 0.6667 | 5 | 3 | 6564 | 128.0 | 386.0 | 0 | 27 | 0 | 64.7721 |
| prefix_mixed_score_r1_k16_adaptive | 9 | 15 | 0.6 | 5 | 3 | 6127 | 128.0 | 400.8 | 0 | 21 | 0 | 66.4462 |
| prefix_mixed_native_r1_k4_fifo_request | 10 | 15 | 0.6667 | 5 | 2 | 6559 | 128.0 | 486.0 | 0 | 27 | 1 | 54.8641 |
| prefix_mixed_native_r1_k16_fifo_request | 10 | 15 | 0.6667 | 5 | 3 | 6405 | 128.0 | 464.0 | 0 | 24 | 1 | 88.2718 |

**Admission, placement, and scheduler decisions**

| Run | placement preparation s | placement decision p95 us | placement decisions | placement predicted gain | placement predicted loss | peak inflight requests | placement tokenize s total | release | keep | decision p95 us | resume priority dispatches | fresh aged dispatches |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prefix_shared_first_free_r1_k4_fifo_request | 0.048563334999983 | 18.011 | 20 | 368 | 15369 | 4 | 0.16117938699994738 | - | - | - | - | - |
| prefix_shared_first_free_r1_k4_fifo_task | 0.048013303000004726 | 15.011 | 20 | 368 | 20528 | 4 | 0.15663161799975 | - | - | - | - | - |
| prefix_shared_first_free_r1_k4_adaptive | 0.04761775999998008 | 8.571 | 4 | 0 | 0 | 4 | 0.12872607800005653 | 40 | 0 | 19.413 | 0 | 0 |
| prefix_shared_first_free_r1_k16_fifo_request | 0.04760928000001741 | 51.107 | 20 | 1095 | 1956 | 16 | 0.20190048999995724 | - | - | - | - | - |
| prefix_shared_first_free_r1_k16_fifo_task | 0.04771888499999477 | 18.055 | 20 | 469 | 4159 | 16 | 0.24160583800005497 | - | - | - | - | - |
| prefix_shared_first_free_r1_k16_adaptive | 0.04749175300003117 | 6.037 | 16 | 0 | 0 | 16 | 0.21270759500004033 | 22 | 27 | 50.147 | 0 | 0 |
| prefix_shared_score_r1_k4_fifo_request | 0.04741290599997683 | 19.344 | 20 | 368 | 15369 | 4 | 0.17261291300002313 | - | - | - | - | - |
| prefix_shared_score_r1_k4_fifo_task | 0.04746851299995569 | 18.522 | 20 | 368 | 20528 | 4 | 0.15814055099997404 | - | - | - | - | - |
| prefix_shared_score_r1_k4_adaptive | 0.04725896399997964 | 14.413 | 4 | 0 | 0 | 4 | 0.15425385499986533 | 40 | 0 | 23.261 | 0 | 0 |
| prefix_shared_score_r1_k16_fifo_request | 0.04814809399999831 | 93.528 | 20 | 3224 | 767 | 16 | 0.1833213379998142 | - | - | - | - | - |
| prefix_shared_score_r1_k16_fifo_task | 0.04771164900000713 | 92.422 | 20 | 3224 | 2058 | 16 | 0.24223709400018834 | - | - | - | - | - |
| prefix_shared_score_r1_k16_adaptive | 0.04790819699996973 | 19.658 | 16 | 0 | 0 | 16 | 0.21407918700003847 | 20 | 31 | 53.096 | 0 | 0 |
| prefix_shared_native_r1_k4_fifo_request | - | - | - | - | - | 4 | 0 | - | - | - | - | - |
| prefix_shared_native_r1_k16_fifo_request | - | - | - | - | - | 16 | 0 | - | - | - | - | - |
| prefix_mixed_first_free_r1_k4_fifo_request | 0.03547454099998504 | 19.348 | 20 | 385 | 17566 | 4 | 0.10450944399997297 | - | - | - | - | - |
| prefix_mixed_first_free_r1_k4_fifo_task | 0.03519249300006777 | 14.121 | 20 | 222 | 20356 | 4 | 0.10565899899995657 | - | - | - | - | - |
| prefix_mixed_first_free_r1_k4_adaptive | 0.0353335849999894 | 11.848 | 16 | 90 | 16317 | 4 | 0.1032348720001437 | 17 | 0 | 22.143 | 0 | 0 |
| prefix_mixed_first_free_r1_k16_fifo_request | 0.035466145999976106 | 14.623 | 20 | 48 | 737 | 16 | 0.09648446199958016 | - | - | - | - | - |
| prefix_mixed_first_free_r1_k16_fifo_task | 0.035604211000190844 | 14.621 | 20 | 48 | 737 | 16 | 0.10267273299996305 | - | - | - | - | - |
| prefix_mixed_first_free_r1_k16_adaptive | 0.03605563900009656 | 12.278 | 20 | 48 | 737 | 16 | 0.10840084100027525 | 0 | 0 | - | 0 | 0 |
| prefix_mixed_score_r1_k4_fifo_request | 0.03580344400006652 | 19.703 | 20 | 385 | 17566 | 4 | 0.11431721200028733 | - | - | - | - | - |
| prefix_mixed_score_r1_k4_fifo_task | 0.03569641300009607 | 17.381 | 20 | 108 | 20548 | 4 | 0.10252588200023638 | - | - | - | - | - |
| prefix_mixed_score_r1_k4_adaptive | 0.0356582280001021 | 15.823 | 16 | 90 | 16317 | 4 | 0.09828065300007438 | 17 | 0 | 22.609 | 0 | 0 |
| prefix_mixed_score_r1_k16_fifo_request | 0.03526509799985433 | 23.358 | 20 | 48 | 866 | 16 | 0.09942215699948065 | - | - | - | - | - |
| prefix_mixed_score_r1_k16_fifo_task | 0.035372573999893575 | 22.148 | 20 | 48 | 737 | 16 | 0.09923693300083869 | - | - | - | - | - |
| prefix_mixed_score_r1_k16_adaptive | 0.035557095999820376 | 16.226 | 20 | 48 | 737 | 16 | 0.09647573400025067 | 0 | 0 | - | 0 | 0 |
| prefix_mixed_native_r1_k4_fifo_request | - | - | - | - | - | 4 | 0 | - | - | - | - | - |
| prefix_mixed_native_r1_k16_fifo_request | - | - | - | - | - | 16 | 0 | - | - | - | - | - |

</details>

<details>
<summary>Ready final-step priority (8 runs)</summary>

[Per-run CSV](../results/phase2_final_step/report/runs.csv) and [per-family CSV](../results/phase2_final_step/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | multistep to short queue p95 ratio | long context to short queue p95 ratio | fresh queue p95 s | fresh queue max s | returning queue p95 s | returning queue max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_long_agent_burst_r1_k4_memaware | 20 | 20 | 0 | 1.0 | 30.8831 | 51.3529 | 51.3531 | 18.2514 | 40.7285 | 40.0522 | {"ok": 20} | 51.35 | 0.38948 | 0.0 | 1.3665 | 5.1094 | 1.632 | 0 | 0 | - | - | 4.2954 | 4.3187 | 0.7402 | 1.3675 |
| final_step_long_agent_burst_r1_k4_memaware_final | 20 | 20 | 0 | 1.0 | 31.1007 | 51.6048 | 51.6049 | 18.4098 | 40.9213 | 40.3389 | {"ok": 20} | 51.61 | 0.38752 | 0.0 | 1.388 | 4.7888 | 1.9249 | 0 | 0 | - | - | 4.347 | 4.3477 | 1.3001 | 1.3886 |
| final_step_long_agent_burst_r2_k4_memaware | 20 | 20 | 0 | 1.0 | 31.3321 | 51.951 | 51.9512 | 18.5773 | 41.2325 | 40.6247 | {"ok": 20} | 51.95 | 0.38499 | 0.0 | 1.4116 | 4.857 | 1.9184 | 0 | 0 | - | - | 4.3848 | 4.3854 | 1.3509 | 1.4124 |
| final_step_long_agent_burst_r2_k4_memaware_final | 20 | 20 | 0 | 1.0 | 31.5183 | 52.0985 | 52.0987 | 18.7062 | 41.3972 | 40.8381 | {"ok": 20} | 52.1 | 0.38388 | 0.0 | 1.475 | 4.9436 | 1.9237 | 0 | 0 | - | - | 4.3888 | 4.3894 | 1.3508 | 1.4758 |
| final_step_mixed_burst_r1_k4_memaware | 20 | 20 | 0 | 1.0 | 17.9541 | 63.7336 | 67.1192 | 10.2858 | 21.5111 | 0.0 | {"ok": 20} | 67.97 | 0.29425 | 0.14712 | 17.9758 | 22.074 | 1.1054 | 0 | 0 | 1.362 | 1.014 | 19.1864 | 19.4563 | 12.831 | 13.8925 |
| final_step_mixed_burst_r1_k4_memaware_final | 20 | 20 | 0 | 1.0 | 19.2565 | 63.1471 | 63.9383 | 10.4503 | 23.4702 | 0.0 | {"ok": 20} | 64.14 | 0.31182 | 0.15591 | 18.5734 | 23.8957 | 1.3504 | 0 | 0 | 1.456 | 1.015 | 19.8839 | 20.7823 | 14.8321 | 15.8411 |
| final_step_mixed_burst_r2_k4_memaware | 20 | 20 | 0 | 1.0 | 17.5099 | 65.3587 | 65.6025 | 9.8242 | 20.2703 | 0.0 | {"ok": 20} | 65.66 | 0.3046 | 0.13707 | 17.5349 | 22.2397 | 0.967 | 0 | 0 | 1.393 | 1.016 | 18.8193 | 19.2129 | 13.6955 | 15.5835 |
| final_step_mixed_burst_r2_k4_memaware_final | 20 | 20 | 0 | 1.0 | 19.7222 | 64.5947 | 65.3809 | 10.7217 | 24.319 | 0.0 | {"ok": 20} | 65.58 | 0.30497 | 0.15249 | 19.0286 | 24.5555 | 1.3738 | 0 | 0 | 1.466 | 1.015 | 20.3608 | 21.2762 | 15.3773 | 16.3936 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached | budget tokens | peak charged tokens | prefill ms total | initial cached tokens | returning cached tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_long_agent_burst_r1_k4_memaware | 5916.9 | 1814.3 | 5914.9 | 806.5 | 48077 | 95156 | 18724 | 18700 | 25690.954 | 371 | 94785 |
| final_step_long_agent_burst_r1_k4_memaware_final | 5916.9 | 1792.4 | 5914.9 | 789.6 | 48077 | 95156 | 18724 | 18700 | 26672.95599999999 | 371 | 94785 |
| final_step_long_agent_burst_r2_k4_memaware | 5916.9 | 1814.4 | 5914.9 | 808.2 | 48077 | 95156 | 18724 | 18700 | 26934.962000000003 | 371 | 94785 |
| final_step_long_agent_burst_r2_k4_memaware_final | 5916.9 | 1811.2 | 5914.9 | 808.3 | 48077 | 95156 | 18724 | 18700 | 26921.731000000003 | 371 | 94785 |
| final_step_mixed_burst_r1_k4_memaware | 5916.9 | 1876.5 | 5908.9 | 803.6 | 22935 | 27107 | 18724 | 10571 | 10632.761 | 627 | 26480 |
| final_step_mixed_burst_r1_k4_memaware_final | 5916.9 | 1891.6 | 5908.9 | 803.5 | 21777 | 28942 | 18724 | 10571 | 10569.390000000003 | 627 | 28315 |
| final_step_mixed_burst_r2_k4_memaware | 5916.9 | 1862.0 | 5914.9 | 806.4 | 21936 | 28587 | 18724 | 10571 | 9521.628999999999 | 627 | 27960 |
| final_step_mixed_burst_r2_k4_memaware_final | 5916.9 | 1891.4 | 5908.9 | 803.5 | 21777 | 28942 | 18724 | 10571 | 10754.129999999997 | 627 | 28315 |

**Output and quality**

| Run | correct | judged | correct rate judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_long_agent_burst_r1_k4_memaware | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 74.7809 |
| final_step_long_agent_burst_r1_k4_memaware_final | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 74.4042 |
| final_step_long_agent_burst_r2_k4_memaware | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 73.9172 |
| final_step_long_agent_burst_r2_k4_memaware_final | 0 | 0 | - | 20 | 0 | 3840 | 64.0 | 64.0 | 0 | 40 | 20 | 73.7044 |
| final_step_mixed_burst_r1_k4_memaware | 10 | 15 | 0.6667 | 5 | 1 | 6398 | 128.0 | 417.0 | 0 | 22 | 0 | 94.1298 |
| final_step_mixed_burst_r1_k4_memaware_final | 10 | 15 | 0.6667 | 5 | 2 | 6670 | 128.0 | 457.2 | 0 | 26 | 0 | 103.9913 |
| final_step_mixed_burst_r2_k4_memaware | 9 | 15 | 0.6 | 5 | 3 | 6350 | 128.0 | 413.6 | 0 | 27 | 0 | 96.7103 |
| final_step_mixed_burst_r2_k4_memaware_final | 10 | 15 | 0.6667 | 5 | 2 | 6669 | 128.0 | 457.2 | 0 | 26 | 0 | 101.6926 |

**Admission, placement, and scheduler decisions**

| Run | admissions | peak active | decision overhead s | decision overhead us per admission | peak inflight requests | placement tokenize s total | priority dispatches | priority releases with waiters |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_long_agent_burst_r1_k4_memaware | 20 | 6 | 0.000114 | 5.69 | 4 | 0 | - | - |
| final_step_long_agent_burst_r1_k4_memaware_final | 20 | 6 | 0.000111 | 5.54 | 4 | 0 | 0 | 0 |
| final_step_long_agent_burst_r2_k4_memaware | 20 | 6 | 0.000104 | 5.18 | 4 | 0 | - | - |
| final_step_long_agent_burst_r2_k4_memaware_final | 20 | 6 | 0.0001 | 5.02 | 4 | 0 | 0 | 0 |
| final_step_mixed_burst_r1_k4_memaware | 5 | 5 | 9e-06 | 1.82 | 4 | 0 | - | - |
| final_step_mixed_burst_r1_k4_memaware_final | 5 | 5 | 1e-05 | 1.94 | 4 | 0 | 0 | 0 |
| final_step_mixed_burst_r2_k4_memaware | 5 | 5 | 9e-06 | 1.8 | 4 | 0 | - | - |
| final_step_mixed_burst_r2_k4_memaware_final | 5 | 5 | 8e-06 | 1.64 | 4 | 0 | 0 | 0 |

</details>

<details>
<summary>Final-step contention check (4 runs)</summary>

[Per-run CSV](../results/phase2_final_step_contention/report/runs.csv) and [per-family CSV](../results/phase2_final_step_contention/report/task_families.csv)

**Completion and latency**

| Run | offered | completed | failed or incomplete | completion rate | latency p50 s | latency p95 s | latency p99 s | queue p50 s | queue p95 s | admit wait p95 s | task status counts | makespan s | throughput completed tasks s | throughput correct judged tasks s | request queue p95 s | request latency p95 s | ttft p95 s | model request failures | context truncations | fresh queue p95 s | fresh queue max s | returning queue p95 s | returning queue max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_staggered_decode_contention_r1_k4_memaware | 26 | 26 | 0 | 1.0 | 48.5987 | 76.0703 | 76.9755 | 35.9181 | 65.0842 | 62.511 | {"ok": 26} | 76.98 | 0.33775 | 0.0 | 35.9184 | 48.5983 | 1.9321 | 0 | 0 | 35.9191 | 35.9408 | 35.7742 | 35.7969 |
| final_step_staggered_decode_contention_r1_k4_memaware_final | 26 | 26 | 0 | 1.0 | 47.4578 | 76.9184 | 77.819 | 37.2166 | 65.995 | 50.0697 | {"ok": 26} | 77.82 | 0.3341 | 0.0 | 38.9323 | 51.5821 | 1.9517 | 0 | 0 | 38.9391 | 38.9398 | 37.6865 | 37.7084 |
| final_step_staggered_decode_contention_r2_k4_memaware | 26 | 26 | 0 | 1.0 | 50.6168 | 78.4968 | 79.4111 | 37.4085 | 67.2695 | 64.628 | {"ok": 26} | 79.41 | 0.32741 | 0.0 | 37.4086 | 50.6161 | 1.9669 | 0 | 0 | 37.4092 | 37.4308 | 37.0307 | 37.0539 |
| final_step_staggered_decode_contention_r2_k4_memaware_final | 26 | 26 | 0 | 1.0 | 48.4544 | 76.8141 | 77.7125 | 37.58 | 65.9667 | 50.508 | {"ok": 26} | 77.71 | 0.33458 | 0.0 | 39.1842 | 51.5928 | 1.9903 | 0 | 0 | 39.191 | 39.1915 | 38.3072 | 38.3293 |

**Memory, prefill, and cache activity**

| Run | peak gpu mib | peak server rss mib | first gpu mib | first server rss mib | prompt tokens computed | prompt tokens cached | budget tokens | peak charged tokens | prefill ms total | initial cached tokens | returning cached tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_staggered_decode_contention_r1_k4_memaware | 5916.9 | 1828.3 | 5914.9 | 808.4 | 27304 | 45655 | 18724 | 18700 | 17979.361000000004 | 507 | 45148 |
| final_step_staggered_decode_contention_r1_k4_memaware_final | 5916.9 | 1833.7 | 5914.9 | 808.3 | 29625 | 43334 | 18724 | 18700 | 19928.474000000002 | 493 | 42841 |
| final_step_staggered_decode_contention_r2_k4_memaware | 5916.9 | 1828.4 | 5914.9 | 808.3 | 27325 | 45634 | 18724 | 18700 | 18289.034000000003 | 507 | 45127 |
| final_step_staggered_decode_contention_r2_k4_memaware_final | 5916.9 | 1832.0 | 5914.9 | 806.7 | 27318 | 45641 | 18724 | 18700 | 17677.636999999995 | 493 | 45148 |

**Output and quality**

| Run | correct | judged | unjudged | length ok | generated tokens | request generated tokens p50 | request generated tokens p95 | forced short outputs | output limit intermediate | output limit final | generated tokens per s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_staggered_decode_contention_r1_k4_memaware | 0 | 0 | 26 | 0 | 10112 | 64.0 | 512.0 | 0 | 20 | 26 | 131.3588 |
| final_step_staggered_decode_contention_r1_k4_memaware_final | 0 | 0 | 26 | 0 | 10112 | 64.0 | 512.0 | 0 | 20 | 26 | 129.9409 |
| final_step_staggered_decode_contention_r2_k4_memaware | 0 | 0 | 26 | 0 | 10112 | 64.0 | 512.0 | 0 | 20 | 26 | 127.3391 |
| final_step_staggered_decode_contention_r2_k4_memaware_final | 0 | 0 | 26 | 0 | 10112 | 64.0 | 512.0 | 0 | 20 | 26 | 130.1248 |

**Admission, placement, and scheduler decisions**

| Run | admissions | peak active | decision overhead s | decision overhead us per admission | peak inflight requests | placement tokenize s total | priority dispatches | priority releases with waiters |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| final_step_staggered_decode_contention_r1_k4_memaware | 10 | 6 | 2.9e-05 | 2.91 | 4 | 0 | - | - |
| final_step_staggered_decode_contention_r1_k4_memaware_final | 10 | 6 | 2.5e-05 | 2.53 | 4 | 0 | 6 | 4 |
| final_step_staggered_decode_contention_r2_k4_memaware | 10 | 6 | 2.9e-05 | 2.87 | 4 | 0 | - | - |
| final_step_staggered_decode_contention_r2_k4_memaware_final | 10 | 6 | 2.4e-05 | 2.44 | 4 | 0 | 6 | 4 |

</details>

<details>
<summary>DataHub RAM-budget development (14 runs)</summary>

[Per-run CSV](https://github.com/mishra37/CSE291-LLM-Systems-Project/blob/6d691cc/results/phase2_check/summary.csv)

**Completion and latency**

| Run | completed | tasks | throughput tasks s | p50 s | p95 s | makespan s |
|---|---:|---:|---:|---:|---:|---:|
| pressure_ctx2500_cache1024_r1_k4_fifo_request | 40 | 40 | 0.3609 | 93.962 | 110.817 | 110.85 |
| pressure_ctx2500_cache1024_r1_k4_fifo_task | 40 | 40 | 0.3743 | 58.781 | 106.875 | 106.88 |
| pressure_ctx2500_cache2048_r1_k4_fifo_request | 40 | 40 | 0.3609 | 93.972 | 110.818 | 110.85 |
| pressure_ctx2500_cache2048_r1_k4_fifo_task | 40 | 40 | 0.374 | 58.816 | 106.96 | 106.96 |
| p2_ctx2500_cache1024_cap10_r1_k4_fifo_capped | 40 | 40 | 0.4736 | 50.901 | 83.504 | 84.45 |
| p2_ctx2500_cache1024_cap16_r1_k4_fifo_capped | 40 | 40 | 0.3892 | 79.281 | 102.766 | 102.77 |
| p2_ctx2500_cache1024_cap6_r1_k4_fifo_capped | 40 | 40 | 0.5053 | 46.12 | 76.479 | 79.16 |
| p2_ctx2500_cache1024_r1_k4_memaware | 40 | 40 | 0.4783 | 52.162 | 81.87 | 83.62 |
| p2_ctx2500_cache2048_cap10_r1_k4_fifo_capped | 40 | 40 | 0.5647 | 42.983 | 68.639 | 70.84 |
| p2_ctx2500_cache2048_cap16_r1_k4_fifo_capped | 40 | 40 | 0.5366 | 52.178 | 74.507 | 74.54 |
| p2_ctx2500_cache2048_cap6_r1_k4_fifo_capped | 40 | 40 | 0.5005 | 46.077 | 77.734 | 79.92 |
| p2_ctx2500_cache2048_r1_k4_memaware | 40 | 40 | 0.5459 | 51.014 | 73.092 | 73.28 |
| p2v2_ctx2500_cache1024_r1_k4_memaware | 40 | 40 | 0.4578 | 49.481 | 85.662 | 87.37 |
| p2v2_ctx2500_cache2048_r1_k4_memaware | 40 | 40 | 0.5645 | 42.984 | 68.658 | 70.85 |

**Memory, prefill, and cache activity**

| Run | resume steps | resume recomputed frac | resume miss rate | resume prefill s | peak server rss mb |
|---|---:|---:|---:|---:|---:|
| pressure_ctx2500_cache1024_r1_k4_fifo_request | 80 | 0.991 | 1.0 | 77.0 | 1813.3 |
| pressure_ctx2500_cache1024_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 9.5 | 1807.5 |
| pressure_ctx2500_cache2048_r1_k4_fifo_request | 80 | 0.991 | 1.0 | 77.0 | 2844.9 |
| pressure_ctx2500_cache2048_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 9.5 | 2810.5 |
| p2_ctx2500_cache1024_cap10_r1_k4_fifo_capped | 80 | 0.351 | 0.325 | 26.9 | 1789.9 |
| p2_ctx2500_cache1024_cap16_r1_k4_fifo_capped | 80 | 0.801 | 0.8 | 63.1 | 1814.8 |
| p2_ctx2500_cache1024_cap6_r1_k4_fifo_capped | 80 | 0.04 | 0.0 | 6.7 | 1792.5 |
| p2_ctx2500_cache1024_r1_k4_memaware | 80 | 0.336 | 0.312 | 26.4 | 1790.9 |
| p2_ctx2500_cache2048_cap10_r1_k4_fifo_capped | 80 | 0.04 | 0.0 | 6.6 | 2790.5 |
| p2_ctx2500_cache2048_cap16_r1_k4_fifo_capped | 80 | 0.162 | 0.125 | 15.9 | 2845.4 |
| p2_ctx2500_cache2048_cap6_r1_k4_fifo_capped | 80 | 0.04 | 0.0 | 9.5 | 2798.8 |
| p2_ctx2500_cache2048_r1_k4_memaware | 80 | 0.137 | 0.1 | 15.9 | 2830.5 |
| p2v2_ctx2500_cache1024_r1_k4_memaware | - | - | - | - | 1793.1 |
| p2v2_ctx2500_cache2048_r1_k4_memaware | - | - | - | - | 2792.9 |

</details>

<details>
<summary>DataHub RAM-budget evaluation (32 runs)</summary>

[Per-run CSV](https://github.com/mishra37/CSE291-LLM-Systems-Project/blob/6d691cc/results/phase2_eval/summary.csv)

**Completion and latency**

| Run | completed | tasks | throughput tasks s | p50 s | p95 s | makespan s |
|---|---:|---:|---:|---:|---:|---:|
| e_ctx1500_cache1024_capped_r1_k4_fifo_capped | 40 | 40 | 0.5742 | 40.27 | 67.783 | 69.66 |
| e_ctx1500_cache1024_r1_k4_fifo_request | 40 | 40 | 0.4655 | 72.763 | 85.889 | 85.92 |
| e_ctx1500_cache1024_r1_k4_fifo_task | 40 | 40 | 0.4094 | 53.746 | 97.699 | 97.7 |
| e_ctx1500_cache1024_r1_k4_memaware | 40 | 40 | 0.6415 | 36.886 | 60.821 | 62.35 |
| e_ctx1500_cache2048_capped_r1_k4_fifo_capped | 40 | 40 | 0.6686 | 36.853 | 59.478 | 59.83 |
| e_ctx1500_cache2048_r1_k4_fifo_request | 40 | 40 | 0.4665 | 72.613 | 85.714 | 85.74 |
| e_ctx1500_cache2048_r1_k4_fifo_task | 40 | 40 | 0.4092 | 53.757 | 97.739 | 97.74 |
| e_ctx1500_cache2048_r1_k4_memaware | 40 | 40 | 0.6606 | 44.73 | 59.604 | 60.55 |
| e_ctx500_cache1024_capped_r1_k4_fifo_capped | 40 | 40 | 0.6489 | 35.814 | 60.058 | 61.64 |
| e_ctx500_cache1024_r1_k4_fifo_request | 40 | 40 | 0.6548 | 51.269 | 61.067 | 61.09 |
| e_ctx500_cache1024_r1_k4_fifo_task | 40 | 40 | 0.4511 | 48.792 | 88.667 | 88.67 |
| e_ctx500_cache1024_r1_k4_memaware | 40 | 40 | 0.7797 | 37.212 | 49.651 | 51.3 |
| e_ctx500_cache2048_capped_r1_k4_fifo_capped | 40 | 40 | 0.7986 | 30.561 | 49.257 | 50.08 |
| e_ctx500_cache2048_r1_k4_fifo_request | 40 | 40 | 0.8193 | 42.048 | 48.82 | 48.82 |
| e_ctx500_cache2048_r1_k4_fifo_task | 40 | 40 | 0.4512 | 48.804 | 88.653 | 88.66 |
| e_ctx500_cache2048_r1_k4_memaware | 40 | 40 | 0.7914 | 37.016 | 49.459 | 50.54 |
| e_mix60_cache1024_capped_r1_k4_fifo_capped | 60 | 60 | 0.3941 | 43.266 | 139.65 | 152.23 |
| e_mix60_cache1024_r1_k4_fifo_request | 60 | 60 | 0.445 | 60.915 | 132.943 | 134.83 |
| e_mix60_cache1024_r1_k4_fifo_task | 60 | 60 | 0.3034 | 45.041 | 176.255 | 197.75 |
| e_mix60_cache1024_r1_k4_memaware | 60 | 60 | 0.4259 | 47.231 | 129.298 | 140.87 |
| e_mix60_cache2048_capped_r1_k4_fifo_capped | 60 | 60 | 0.4186 | 46.57 | 130.796 | 143.33 |
| e_mix60_cache2048_r1_k4_fifo_request | 60 | 60 | 0.4582 | 59.117 | 129.79 | 130.94 |
| e_mix60_cache2048_r1_k4_fifo_task | 60 | 60 | 0.2996 | 45.195 | 171.601 | 200.27 |
| e_mix60_cache2048_r1_k4_memaware | 60 | 60 | 0.4238 | 53.549 | 128.481 | 141.58 |
| e_mix60r05_cache1024_capped_r1_k4_fifo_capped | 60 | 60 | 0.3216 | 20.159 | 61.874 | 186.59 |
| e_mix60r05_cache1024_r1_k4_fifo_request | 60 | 60 | 0.3464 | 19.452 | 69.549 | 173.19 |
| e_mix60r05_cache1024_r1_k4_fifo_task | 60 | 60 | 0.2605 | 20.282 | 94.225 | 230.33 |
| e_mix60r05_cache1024_r1_k4_memaware | 60 | 60 | 0.3397 | 19.006 | 54.049 | 176.62 |
| e_mix60r05_cache2048_capped_r1_k4_fifo_capped | 60 | 60 | 0.3392 | 17.545 | 56.946 | 176.88 |
| e_mix60r05_cache2048_r1_k4_fifo_request | 60 | 60 | 0.3459 | 20.405 | 75.007 | 173.48 |
| e_mix60r05_cache2048_r1_k4_fifo_task | 60 | 60 | 0.2613 | 22.842 | 94.406 | 229.61 |
| e_mix60r05_cache2048_r1_k4_memaware | 60 | 60 | 0.3455 | 19.448 | 69.529 | 173.67 |

**Memory, prefill, and cache activity**

| Run | resume steps | resume recomputed frac | resume miss rate | resume prefill s | peak server rss mb |
|---|---:|---:|---:|---:|---:|
| e_ctx1500_cache1024_capped_r1_k4_fifo_capped | 80 | 0.06 | 0.0 | 11.8 | 1810.0 |
| e_ctx1500_cache1024_r1_k4_fifo_request | 80 | 0.986 | 1.0 | 50.4 | 1810.4 |
| e_ctx1500_cache1024_r1_k4_fifo_task | 80 | 0.06 | 0.0 | 9.2 | 1811.3 |
| e_ctx1500_cache1024_r1_k4_memaware | 80 | 0.06 | 0.0 | 7.4 | 1812.9 |
| e_ctx1500_cache2048_capped_r1_k4_fifo_capped | 80 | 0.06 | 0.0 | 6.3 | 2829.2 |
| e_ctx1500_cache2048_r1_k4_fifo_request | 80 | 0.986 | 1.0 | 50.4 | 2842.7 |
| e_ctx1500_cache2048_r1_k4_fifo_task | 80 | 0.06 | 0.0 | 9.2 | 2839.9 |
| e_ctx1500_cache2048_r1_k4_memaware | 80 | 0.06 | 0.0 | 10.7 | 2834.9 |
| e_ctx500_cache1024_capped_r1_k4_fifo_capped | 80 | 0.123 | 0.0 | 7.3 | 1798.3 |
| e_ctx500_cache1024_r1_k4_fifo_request | 80 | 0.971 | 1.0 | 39.9 | 1807.9 |
| e_ctx500_cache1024_r1_k4_fifo_task | 80 | 0.123 | 0.0 | 9.1 | 1803.8 |
| e_ctx500_cache1024_r1_k4_memaware | 80 | 0.135 | 0.013 | 12.5 | 1777.8 |
| e_ctx500_cache2048_capped_r1_k4_fifo_capped | 80 | 0.124 | 0.0 | 6.2 | 2653.9 |
| e_ctx500_cache2048_r1_k4_fifo_request | 80 | 0.123 | 0.0 | 9.0 | 2642.2 |
| e_ctx500_cache2048_r1_k4_fifo_task | 80 | 0.124 | 0.0 | 9.2 | 2769.3 |
| e_ctx500_cache2048_r1_k4_memaware | 80 | 0.123 | 0.0 | 10.0 | 2746.5 |
| e_mix60_cache1024_capped_r1_k4_fifo_capped | 122 | 0.163 | 0.041 | 8.5 | 1876.0 |
| e_mix60_cache1024_r1_k4_fifo_request | 122 | 0.252 | 0.189 | 11.0 | 1868.0 |
| e_mix60_cache1024_r1_k4_fifo_task | 122 | 0.147 | 0.0 | 8.4 | 1840.9 |
| e_mix60_cache1024_r1_k4_memaware | 122 | 0.159 | 0.041 | 9.0 | 1856.8 |
| e_mix60_cache2048_capped_r1_k4_fifo_capped | 122 | 0.165 | 0.057 | 8.6 | 2858.8 |
| e_mix60_cache2048_r1_k4_fifo_request | 122 | 0.157 | 0.041 | 8.8 | 2839.6 |
| e_mix60_cache2048_r1_k4_fifo_task | 122 | 0.146 | 0.0 | 7.3 | 2859.2 |
| e_mix60_cache2048_r1_k4_memaware | 122 | 0.162 | 0.041 | 9.3 | 2843.5 |
| e_mix60r05_cache1024_capped_r1_k4_fifo_capped | 122 | 0.174 | 0.066 | 8.8 | 1862.3 |
| e_mix60r05_cache1024_r1_k4_fifo_request | 122 | 0.169 | 0.049 | 9.1 | 1871.0 |
| e_mix60r05_cache1024_r1_k4_fifo_task | 122 | 0.145 | 0.0 | 7.2 | 1865.2 |
| e_mix60r05_cache1024_r1_k4_memaware | 122 | 0.169 | 0.066 | 8.9 | 1857.6 |
| e_mix60r05_cache2048_capped_r1_k4_fifo_capped | 122 | 0.158 | 0.033 | 8.9 | 2849.8 |
| e_mix60r05_cache2048_r1_k4_fifo_request | 122 | 0.175 | 0.082 | 9.3 | 2995.1 |
| e_mix60r05_cache2048_r1_k4_fifo_task | 122 | 0.145 | 0.0 | 7.2 | 2879.6 |
| e_mix60r05_cache2048_r1_k4_memaware | 122 | 0.167 | 0.049 | 8.8 | 2918.7 |

</details>

<details>
<summary>DataHub cache pressure check (8 runs)</summary>

[Per-run CSV](https://github.com/mishra37/CSE291-LLM-Systems-Project/blob/6d691cc/results/pressure_check/summary.csv)

**Completion and latency**

| Run | completed | tasks | throughput tasks s | p50 s | p95 s | makespan s |
|---|---:|---:|---:|---:|---:|---:|
| pressure_ctx2500_cache0_r1_k4_fifo_request | 40 | 40 | 0.3698 | 91.692 | 108.123 | 108.15 |
| pressure_ctx2500_cache0_r1_k4_fifo_task | 40 | 40 | 0.3814 | 57.938 | 104.872 | 104.88 |
| pressure_ctx2500_cache1024_r1_k4_fifo_request | 40 | 40 | 0.3609 | 93.962 | 110.817 | 110.85 |
| pressure_ctx2500_cache1024_r1_k4_fifo_task | 40 | 40 | 0.3743 | 58.781 | 106.875 | 106.88 |
| pressure_ctx2500_cache2048_r1_k4_fifo_request | 40 | 40 | 0.3609 | 93.972 | 110.818 | 110.85 |
| pressure_ctx2500_cache2048_r1_k4_fifo_task | 40 | 40 | 0.374 | 58.816 | 106.96 | 106.96 |
| pressure_ctx2500_cache8192_r1_k4_fifo_request | 40 | 40 | 0.5712 | 62.363 | 69.991 | 70.03 |
| pressure_ctx2500_cache8192_r1_k4_fifo_task | 40 | 40 | 0.3728 | 58.887 | 107.293 | 107.3 |

**Memory, prefill, and cache activity**

| Run | resume steps | resume recomputed frac | resume miss rate | resume prefill s | peak server rss mb |
|---|---:|---:|---:|---:|---:|
| pressure_ctx2500_cache0_r1_k4_fifo_request | 80 | 0.991 | 1.0 | 76.1 | 804.3 |
| pressure_ctx2500_cache0_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 5.9 | 806.9 |
| pressure_ctx2500_cache1024_r1_k4_fifo_request | 80 | 0.991 | 1.0 | 77.0 | 1813.3 |
| pressure_ctx2500_cache1024_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 9.5 | 1807.5 |
| pressure_ctx2500_cache2048_r1_k4_fifo_request | 80 | 0.991 | 1.0 | 77.0 | 2844.9 |
| pressure_ctx2500_cache2048_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 9.5 | 2810.5 |
| pressure_ctx2500_cache8192_r1_k4_fifo_request | 80 | 0.04 | 0.0 | 6.4 | 6070.2 |
| pressure_ctx2500_cache8192_r1_k4_fifo_task | 80 | 0.04 | 0.0 | 9.5 | 6474.5 |

</details>

[KV recovery microbenchmark](phase2_kv_costs.md) and [AWS smoke log](../results/aws_smoke_i-09e06d92bd0c1d6bd/smoke.log).

<details>
<summary>AWS RAM-budget admission aggregate metrics and fairness</summary>

**Aggregate outcomes** ([Source CSV](../results/phase2_final/table.csv))

| set | workload | policy | repeats | tasks | throughput_tasks_s_mean | throughput_tasks_s_std | throughput_tasks_s_min | throughput_tasks_s_max | p50_s_mean | p50_s_std | p50_s_min | p50_s_max | p95_s_mean | p95_s_std | p95_s_min | p95_s_max | resume_recomputed_frac_mean | resume_recomputed_frac_std | resume_recomputed_frac_min | resume_recomputed_frac_max | completed_mean | completed_std | completed_min | completed_max | peak_server_rss_mb_mean | peak_server_rss_mb_std | peak_server_rss_mb_min | peak_server_rss_mb_max | decision_overhead_us |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| eval | ctx1500_cache1024 | fifo_capped | 3 | 40 | 0.4391 | 0.0043 | 0.4361 | 0.444 | 52.7807 | 1.4489 | 51.134 | 53.86 | 89.0597 | 1.3182 | 87.543 | 89.93 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 1885.8667 | 4.2194 | 1881.0 | 1888.5 | 5.84 |
| eval | ctx1500_cache1024 | fifo_request | 3 | 40 | 0.3206 | 0.0023 | 0.3182 | 0.3227 | 105.5347 | 0.6809 | 104.926 | 106.27 | 124.7253 | 0.8827 | 123.903 | 125.658 | 0.986 | 0.0 | 0.986 | 0.986 | 40.0 | 0.0 | 40.0 | 40.0 | 1887.9 | 0.3606 | 1887.5 | 1888.2 | - |
| eval | ctx1500_cache1024 | fifo_task | 3 | 40 | 0.3387 | 0.0069 | 0.3317 | 0.3455 | 65.8283 | 1.0766 | 65.108 | 67.066 | 118.1363 | 2.3978 | 115.775 | 120.569 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 1892.5 | 0.1 | 1892.4 | 1892.6 | - |
| eval | ctx1500_cache1024 | memaware | 3 | 40 | 0.4869 | 0.019 | 0.4651 | 0.4996 | 47.026 | 2.1268 | 45.551 | 49.464 | 79.9153 | 3.3833 | 77.682 | 83.808 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 1888.2 | 1.1136 | 1887.0 | 1889.2 | 7.89 |
| eval | ctx1500_cache2048 | fifo_capped | 3 | 40 | 0.4733 | 0.0116 | 0.4607 | 0.4834 | 50.9707 | 1.8299 | 48.884 | 52.302 | 82.562 | 2.0751 | 80.771 | 84.836 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 2900.3667 | 3.722 | 2896.9 | 2904.3 | 4.61 |
| eval | ctx1500_cache2048 | fifo_request | 3 | 40 | 0.325 | 0.0031 | 0.3217 | 0.3278 | 104.2013 | 1.1579 | 103.306 | 105.509 | 123.0153 | 1.1655 | 121.979 | 124.277 | 0.986 | 0.0 | 0.986 | 0.986 | 40.0 | 0.0 | 40.0 | 40.0 | 2915.2667 | 0.3512 | 2914.9 | 2915.6 | - |
| eval | ctx1500_cache2048 | fifo_task | 3 | 40 | 0.3384 | 0.0067 | 0.3312 | 0.3444 | 65.5133 | 1.9462 | 63.271 | 66.764 | 118.2237 | 2.3435 | 116.146 | 120.764 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 2917.0667 | 0.0577 | 2917.0 | 2917.1 | - |
| eval | ctx1500_cache2048 | memaware | 3 | 40 | 0.4793 | 0.012 | 0.4674 | 0.4913 | 62.144 | 2.057 | 60.23 | 64.319 | 83.0057 | 2.0799 | 80.95 | 85.109 | 0.06 | 0.0 | 0.06 | 0.06 | 40.0 | 0.0 | 40.0 | 40.0 | 2909.0667 | 2.5813 | 2906.1 | 2910.8 | 5.61 |
| eval | ctx500_cache1024 | fifo_capped | 3 | 40 | 0.5268 | 0.0209 | 0.5027 | 0.539 | 43.7723 | 1.8233 | 42.14 | 45.74 | 74.0313 | 2.8975 | 72.341 | 77.377 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 1889.4667 | 3.5473 | 1886.3 | 1893.3 | 4.64 |
| eval | ctx500_cache1024 | fifo_request | 3 | 40 | 0.4516 | 0.0049 | 0.448 | 0.4572 | 74.667 | 0.5158 | 74.081 | 75.052 | 88.546 | 0.9572 | 87.457 | 89.254 | 0.971 | 0.0 | 0.971 | 0.971 | 40.0 | 0.0 | 40.0 | 40.0 | 1893.6667 | 0.3055 | 1893.4 | 1894.0 | - |
| eval | ctx500_cache1024 | fifo_task | 3 | 40 | 0.3849 | 0.0212 | 0.3616 | 0.4029 | 57.1987 | 3.287 | 54.579 | 60.887 | 104.134 | 5.8438 | 99.274 | 110.618 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 1888.2 | 0.6083 | 1887.8 | 1888.9 | - |
| eval | ctx500_cache1024 | memaware | 3 | 40 | 0.5659 | 0.0306 | 0.5366 | 0.5977 | 51.0307 | 3.2439 | 47.711 | 54.193 | 70.3307 | 4.5956 | 65.432 | 74.547 | 0.127 | 0.0069 | 0.123 | 0.135 | 40.0 | 0.0 | 40.0 | 40.0 | 1874.2 | 10.5698 | 1864.4 | 1885.4 | 4.05 |
| eval | ctx500_cache2048 | fifo_capped | 3 | 40 | 0.5744 | 0.0107 | 0.5626 | 0.5834 | 42.0937 | 0.9183 | 41.4 | 43.135 | 69.6513 | 1.3019 | 68.564 | 71.094 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 2786.0667 | 14.6159 | 2776.6 | 2802.9 | 3.07 |
| eval | ctx500_cache2048 | fifo_request | 3 | 40 | 0.5996 | 0.0534 | 0.5653 | 0.6611 | 57.807 | 4.8977 | 52.157 | 60.845 | 67.0477 | 5.6882 | 60.499 | 70.76 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 2826.6 | 32.1868 | 2792.4 | 2856.3 | - |
| eval | ctx500_cache2048 | fifo_task | 3 | 40 | 0.3773 | 0.0102 | 0.3696 | 0.3889 | 58.2117 | 2.3049 | 55.673 | 60.173 | 106.057 | 2.8333 | 102.849 | 108.217 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 2866.1333 | 18.5907 | 2855.4 | 2887.6 | - |
| eval | ctx500_cache2048 | memaware | 3 | 40 | 0.5716 | 0.0186 | 0.554 | 0.591 | 51.892 | 1.1865 | 51.198 | 53.262 | 69.53 | 3.0533 | 66.198 | 72.194 | 0.123 | 0.0 | 0.123 | 0.123 | 40.0 | 0.0 | 40.0 | 40.0 | 2821.9 | 5.8847 | 2817.2 | 2828.5 | 1.8 |
| eval | mix60_cache1024 | fifo_capped | 3 | 60 | 0.3011 | 0.0058 | 0.2946 | 0.3058 | 61.779 | 1.1039 | 60.526 | 62.608 | 178.484 | 3.4164 | 176.44 | 182.428 | 0.1673 | 0.0055 | 0.162 | 0.173 | 60.0 | 0.0 | 60.0 | 60.0 | 1950.0333 | 20.5081 | 1926.7 | 1965.2 | 5.13 |
| eval | mix60_cache1024 | fifo_request | 3 | 60 | 0.3353 | 0.0031 | 0.3317 | 0.3374 | 81.14 | 1.0777 | 80.099 | 82.251 | 175.7403 | 1.6505 | 174.6 | 177.633 | 0.235 | 0.0 | 0.235 | 0.235 | 60.0 | 0.0 | 60.0 | 60.0 | 1908.6333 | 25.0859 | 1894.1 | 1937.6 | - |
| eval | mix60_cache1024 | fifo_task | 3 | 60 | 0.2368 | 0.0044 | 0.2325 | 0.2412 | 62.6233 | 2.7508 | 59.521 | 64.765 | 220.3943 | 6.6063 | 212.849 | 225.139 | 0.146 | 0.001 | 0.145 | 0.147 | 60.0 | 0.0 | 60.0 | 60.0 | 1933.9333 | 13.1717 | 1924.6 | 1949.0 | - |
| eval | mix60_cache1024 | memaware | 3 | 60 | 0.3065 | 0.0007 | 0.3058 | 0.3071 | 67.284 | 1.7495 | 65.844 | 69.231 | 177.9207 | 0.7631 | 177.252 | 178.752 | 0.162 | 0.0035 | 0.158 | 0.164 | 60.0 | 0.0 | 60.0 | 60.0 | 1952.1 | 4.5574 | 1946.9 | 1955.4 | 6.85 |
| eval | mix60_cache2048 | fifo_capped | 3 | 60 | 0.3113 | 0.0029 | 0.3086 | 0.3143 | 63.223 | 0.2376 | 62.963 | 63.429 | 175.5237 | 0.6424 | 174.981 | 176.233 | 0.16 | 0.0121 | 0.153 | 0.174 | 60.0 | 0.0 | 60.0 | 60.0 | 2949.7333 | 9.6573 | 2938.8 | 2957.1 | 3.88 |
| eval | mix60_cache2048 | fifo_request | 3 | 60 | 0.3384 | 0.0069 | 0.3305 | 0.3434 | 79.5007 | 5.5206 | 74.708 | 85.537 | 173.4073 | 4.138 | 169.809 | 177.929 | 0.1647 | 0.0058 | 0.158 | 0.168 | 60.0 | 0.0 | 60.0 | 60.0 | 2926.8 | 12.406 | 2915.9 | 2940.3 | - |
| eval | mix60_cache2048 | fifo_task | 3 | 60 | 0.2432 | 0.0033 | 0.2396 | 0.2461 | 60.4057 | 3.5709 | 56.476 | 63.452 | 218.543 | 3.4295 | 215.162 | 222.019 | 0.1463 | 0.0006 | 0.146 | 0.147 | 60.0 | 0.0 | 60.0 | 60.0 | 2961.4667 | 9.3329 | 2951.5 | 2970.0 | - |
| eval | mix60_cache2048 | memaware | 3 | 60 | 0.3181 | 0.0119 | 0.3058 | 0.3296 | 71.0853 | 2.3461 | 68.593 | 73.251 | 169.9853 | 5.3463 | 164.085 | 174.508 | 0.1657 | 0.005 | 0.161 | 0.171 | 60.0 | 0.0 | 60.0 | 60.0 | 2950.5333 | 15.8614 | 2933.7 | 2965.2 | 4.18 |
| eval | mix60r05_cache1024 | fifo_capped | 3 | 60 | 0.2602 | 0.0076 | 0.255 | 0.2689 | 31.692 | 1.4342 | 30.042 | 32.64 | 97.966 | 5.8104 | 91.668 | 103.118 | 0.1683 | 0.0047 | 0.163 | 0.172 | 60.0 | 0.0 | 60.0 | 60.0 | 1928.8333 | 4.5059 | 1924.2 | 1933.2 | 6.38 |
| eval | mix60r05_cache1024 | fifo_request | 3 | 60 | 0.2817 | 0.0037 | 0.2783 | 0.2856 | 37.914 | 6.1651 | 34.036 | 45.023 | 115.1673 | 2.8672 | 111.938 | 117.414 | 0.1927 | 0.0136 | 0.182 | 0.208 | 60.0 | 0.0 | 60.0 | 60.0 | 2011.9333 | 38.0764 | 1977.8 | 2053.0 | - |
| eval | mix60r05_cache1024 | fifo_task | 3 | 60 | 0.2129 | 0.0017 | 0.2115 | 0.2148 | 33.409 | 1.1839 | 32.042 | 34.102 | 141.225 | 4.8595 | 136.636 | 146.316 | 0.1457 | 0.0015 | 0.144 | 0.147 | 60.0 | 0.0 | 60.0 | 60.0 | 1950.8333 | 19.9325 | 1933.9 | 1972.8 | - |
| eval | mix60r05_cache1024 | memaware | 3 | 60 | 0.2726 | 0.0083 | 0.2637 | 0.2801 | 30.5747 | 2.5231 | 27.875 | 32.873 | 90.452 | 6.0006 | 85.059 | 96.916 | 0.166 | 0.0044 | 0.161 | 0.169 | 60.0 | 0.0 | 60.0 | 60.0 | 1950.3 | 15.0263 | 1940.5 | 1967.6 | 9.95 |
| eval | mix60r05_cache2048 | fifo_capped | 3 | 60 | 0.2784 | 0.0081 | 0.2709 | 0.287 | 27.4993 | 0.9187 | 26.654 | 28.477 | 86.8953 | 6.0828 | 79.885 | 90.777 | 0.1607 | 0.0081 | 0.156 | 0.17 | 60.0 | 0.0 | 60.0 | 60.0 | 2942.4 | 6.4094 | 2936.2 | 2949.0 | 5.19 |
| eval | mix60r05_cache2048 | fifo_request | 3 | 60 | 0.2804 | 0.0089 | 0.2725 | 0.29 | 42.3607 | 4.4074 | 38.211 | 46.987 | 116.7403 | 5.4752 | 111.215 | 122.164 | 0.1743 | 0.0021 | 0.172 | 0.176 | 60.0 | 0.0 | 60.0 | 60.0 | 3009.3667 | 23.3121 | 2986.5 | 3033.1 | - |
| eval | mix60r05_cache2048 | fifo_task | 3 | 60 | 0.2114 | 0.0017 | 0.2096 | 0.213 | 33.0037 | 0.3026 | 32.669 | 33.258 | 138.378 | 5.1286 | 132.457 | 141.435 | 0.1453 | 0.0006 | 0.145 | 0.146 | 60.0 | 0.0 | 60.0 | 60.0 | 2956.2 | 15.6368 | 2938.3 | 2967.2 | - |
| eval | mix60r05_cache2048 | memaware | 3 | 60 | 0.2706 | 0.0026 | 0.2677 | 0.2725 | 39.52 | 0.2832 | 39.351 | 39.847 | 114.1297 | 0.7586 | 113.602 | 114.999 | 0.1713 | 0.0025 | 0.169 | 0.174 | 60.0 | 0.0 | 60.0 | 60.0 | 2983.5 | 19.1204 | 2966.5 | 3004.2 | 8.41 |
| dev | ctx2500_cache1024 | fifo_capped_10 | 3 | 40 | 0.3714 | 0.0021 | 0.369 | 0.3729 | 66.1203 | 1.4995 | 65.116 | 67.844 | 105.696 | 0.613 | 105.255 | 106.396 | 0.1873 | 0.0681 | 0.148 | 0.266 | 40.0 | 0.0 | 40.0 | 40.0 | 1879.3333 | 10.95 | 1866.7 | 1886.1 | 4.74 |
| dev | ctx2500_cache1024 | fifo_capped_16 | 3 | 40 | 0.2723 | 0.007 | 0.2667 | 0.2801 | 113.6207 | 3.4388 | 109.801 | 116.47 | 146.8827 | 3.7246 | 142.737 | 149.947 | 0.801 | 0.0 | 0.801 | 0.801 | 40.0 | 0.0 | 40.0 | 40.0 | 1886.8333 | 2.8449 | 1884.9 | 1890.1 | 3.45 |
| dev | ctx2500_cache1024 | fifo_capped_6 | 3 | 40 | 0.3719 | 0.0012 | 0.3708 | 0.3731 | 61.5297 | 0.2126 | 61.302 | 61.723 | 104.5237 | 0.1898 | 104.34 | 104.719 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 1855.8667 | 1.115 | 1854.6 | 1856.7 | 5.12 |
| dev | ctx2500_cache1024 | fifo_request | 3 | 40 | 0.2504 | 0.0042 | 0.2456 | 0.2532 | 134.9957 | 2.6282 | 133.071 | 137.99 | 159.7137 | 2.6758 | 157.926 | 162.79 | 0.991 | 0.0 | 0.991 | 0.991 | 40.0 | 0.0 | 40.0 | 40.0 | 1884.0333 | 1.7156 | 1882.2 | 1885.6 | - |
| dev | ctx2500_cache1024 | fifo_task | 3 | 40 | 0.3013 | 0.0049 | 0.298 | 0.3069 | 73.919 | 1.0068 | 73.137 | 75.055 | 132.781 | 2.1373 | 130.325 | 134.219 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 1873.6 | 0.3606 | 1873.2 | 1873.9 | - |
| dev | ctx2500_cache1024 | memaware | 3 | 40 | 0.3863 | 0.0028 | 0.3838 | 0.3893 | 58.5307 | 0.1318 | 58.384 | 58.639 | 100.6663 | 0.677 | 99.929 | 101.26 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 1862.0 | 6.6776 | 1854.5 | 1867.3 | 7.85 |
| dev | ctx2500_cache2048 | fifo_capped_10 | 3 | 40 | 0.4003 | 0.0073 | 0.3918 | 0.4046 | 61.602 | 1.5616 | 59.864 | 62.887 | 97.96 | 1.844 | 96.868 | 100.089 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 2914.4 | 0.8888 | 2913.7 | 2915.4 | 3.92 |
| dev | ctx2500_cache2048 | fifo_capped_16 | 3 | 40 | 0.4077 | 0.003 | 0.4043 | 0.4101 | 71.5377 | 1.3026 | 70.148 | 72.731 | 98.0597 | 0.7312 | 97.493 | 98.885 | 0.0563 | 0.0283 | 0.04 | 0.089 | 40.0 | 0.0 | 40.0 | 40.0 | 2910.5667 | 8.2718 | 2901.1 | 2916.4 | 3.38 |
| dev | ctx2500_cache2048 | fifo_capped_6 | 3 | 40 | 0.3815 | 0.0043 | 0.3774 | 0.3859 | 60.2973 | 0.6339 | 59.566 | 60.689 | 101.9763 | 1.0338 | 100.928 | 102.995 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 2859.7 | 2.4062 | 2857.4 | 2862.2 | 5.54 |
| dev | ctx2500_cache2048 | fifo_request | 3 | 40 | 0.2527 | 0.0034 | 0.2501 | 0.2566 | 133.9577 | 2.4623 | 131.13 | 135.629 | 158.2667 | 2.1489 | 155.832 | 159.899 | 0.991 | 0.0 | 0.991 | 0.991 | 40.0 | 0.0 | 40.0 | 40.0 | 2908.7 | 0.2646 | 2908.5 | 2909.0 | - |
| dev | ctx2500_cache2048 | fifo_task | 3 | 40 | 0.2981 | 0.0045 | 0.2946 | 0.3032 | 73.9397 | 1.8389 | 72.58 | 76.032 | 134.2057 | 2.0373 | 131.905 | 135.781 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 2870.3667 | 0.7506 | 2869.5 | 2870.8 | - |
| dev | ctx2500_cache2048 | memaware | 3 | 40 | 0.4134 | 0.0201 | 0.3912 | 0.4303 | 56.072 | 2.0522 | 53.772 | 57.716 | 95.7437 | 5.7689 | 91.206 | 102.236 | 0.04 | 0.0 | 0.04 | 0.04 | 40.0 | 0.0 | 40.0 | 40.0 | 2908.9333 | 1.9399 | 2906.7 | 2910.2 | 5.96 |

**Task-family fairness** ([Source CSV](../results/phase2_final/fairness.csv))

| workload | policy | agent_p50_s | agent_p95_s |
|---|---|---|---|
| ctx1500_cache1024 | fifo_capped | 52.8 | 89.1 |
| ctx1500_cache1024 | fifo_request | 105.5 | 124.7 |
| ctx1500_cache1024 | fifo_task | 65.8 | 118.1 |
| ctx1500_cache1024 | memaware | 47.0 | 79.9 |
| ctx1500_cache2048 | fifo_capped | 51.0 | 82.6 |
| ctx1500_cache2048 | fifo_request | 104.2 | 123.0 |
| ctx1500_cache2048 | fifo_task | 65.5 | 118.2 |
| ctx1500_cache2048 | memaware | 62.1 | 83.0 |
| ctx500_cache1024 | fifo_capped | 43.8 | 74.0 |
| ctx500_cache1024 | fifo_request | 74.7 | 88.5 |
| ctx500_cache1024 | fifo_task | 57.2 | 104.1 |
| ctx500_cache1024 | memaware | 51.0 | 70.3 |
| ctx500_cache2048 | fifo_capped | 42.1 | 69.7 |
| ctx500_cache2048 | fifo_request | 57.8 | 67.0 |
| ctx500_cache2048 | fifo_task | 58.2 | 106.1 |
| ctx500_cache2048 | memaware | 51.9 | 69.5 |
| mix60_cache1024 | fifo_capped | 125.2 | 181.1 |
| mix60_cache1024 | fifo_request | 148.2 | 178.5 |
| mix60_cache1024 | fifo_task | 158.2 | 233.6 |
| mix60_cache1024 | memaware | 131.1 | 179.3 |
| mix60_cache2048 | fifo_capped | 127.3 | 177.3 |
| mix60_cache2048 | fifo_request | 147.9 | 175.5 |
| mix60_cache2048 | fifo_task | 154.3 | 226.8 |
| mix60_cache2048 | memaware | 136.2 | 175.7 |
| mix60r05_cache1024 | fifo_capped | 65.4 | 103.2 |
| mix60r05_cache1024 | fifo_request | 82.1 | 122.6 |
| mix60r05_cache1024 | fifo_task | 99.4 | 146.4 |
| mix60r05_cache1024 | memaware | 67.2 | 96.3 |
| mix60r05_cache2048 | fifo_capped | 64.2 | 92.1 |
| mix60r05_cache2048 | fifo_request | 84.4 | 125.2 |
| mix60r05_cache2048 | fifo_task | 96.4 | 145.1 |
| mix60r05_cache2048 | memaware | 82.1 | 120.1 |
| ctx2500_cache1024 | fifo_capped_10 | 66.1 | 105.7 |
| ctx2500_cache1024 | fifo_capped_16 | 113.6 | 146.9 |
| ctx2500_cache1024 | fifo_capped_6 | 61.5 | 104.5 |
| ctx2500_cache1024 | fifo_request | 135.0 | 159.7 |
| ctx2500_cache1024 | fifo_task | 73.9 | 132.8 |
| ctx2500_cache1024 | memaware | 58.5 | 100.7 |
| ctx2500_cache2048 | fifo_capped_10 | 61.6 | 98.0 |
| ctx2500_cache2048 | fifo_capped_16 | 71.5 | 98.1 |
| ctx2500_cache2048 | fifo_capped_6 | 60.3 | 102.0 |
| ctx2500_cache2048 | fifo_request | 134.0 | 158.3 |
| ctx2500_cache2048 | fifo_task | 73.9 | 134.2 |
| ctx2500_cache2048 | memaware | 56.1 | 95.7 |

</details>
