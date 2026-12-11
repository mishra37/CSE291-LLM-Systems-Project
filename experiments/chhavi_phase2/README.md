# Phase 2 AWS experiment code

This directory is a standalone source snapshot for the adaptive retention,
concurrency, resume priority, prefix placement, and final-step experiments.
The parent repository retains its original runner and scheduler.

From this directory on a Linux GPU host, copy the tracked v2 workload data
from the parent repository before running a mixed-workload experiment.

```bash
mkdir -p workloads/tasks
cp -R ../../workloads/tasks/v2 workloads/tasks/
bash setup/setup_node.sh
PY=~/llmsys/venv/bin/python
$PY -m scripts.phase2_concurrency --dry-run
```

The experiment drivers accept `--dry-run` to preview settings where supported.

| Experiment | Driver |
|---|---|
| Adaptive slot retention, pilot and development | `scripts.phase2_retention` |
| Adaptive slot retention, full evaluation | `scripts.phase2_full` |
| Concurrency through K=16 | `scripts.phase2_concurrency` |
| Bounded resume priority and higher thresholds | `scripts.phase2_resume` |
| Gain-minus-loss prefix placement | `scripts.phase2_prefix_placement` |
| RAM-budget final-step priority and contention check | `scripts.phase2_final_step` |

The full retention driver expects the development runs first. See the
[experiment protocol](../../docs/phase2_experiment.md) and
[metric summary](../../docs/phase2_metrics.md) for settings and measurements.
