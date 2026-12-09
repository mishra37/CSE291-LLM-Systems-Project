import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from analysis.phase1_report import main


class PolicyReportTests(unittest.TestCase):
    def report(self, requested, present):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            records = {}
            for policy in present:
                path = root / f'pilot_r1_k4_{policy}'
                path.mkdir()
                (path / 'deployment.json').write_text('{}')
                (path / 'summary.json').write_text('{}')
                row = dict.fromkeys(('workload_sha256', 'model_sha256', 'llama_commit',
                    'source_commit', 'np', 'ctx', 'cache_ram_mib', 'arrival', 'rate',
                    'tool_delay_override_s', 'quality_scope'), 'same')
                row.update(dict.fromkeys(('throughput_completed_tasks_s', 'latency_p50_s',
                    'latency_p95_s', 'queue_p95_s', 'peak_gpu_mib', 'peak_server_rss_mib',
                    'completion_rate', 'correct', 'correct_rate_judged'), 1))
                row.update(policy=policy, repeat=1, k=4)
                records[path.name] = row
            argv = ['report', '--raw', str(root), '--prefix', 'pilot', '--out', str(root / 'report')]
            if requested is not None:
                argv += ['--policies', *requested]
            with patch('sys.argv', argv), patch('analysis.phase1_report.report_run',
                    side_effect=lambda path: (records[path.name], [])):
                main()
            with (root / 'report' / 'runs.csv').open(newline='') as source:
                return {r['policy'] for r in csv.DictReader(source)}

    def test_all_four_policies_are_included(self):
        policies = ['fifo_request', 'fifo_task', 'resume_priority', 'resume_priority_aging']
        self.assertEqual(self.report(policies, policies), set(policies))

    def test_missing_new_policy_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Missing paired policy'):
            self.report(['fifo_request', 'resume_priority_aging'], ['fifo_request'])

    def test_default_retains_original_fifo_comparison(self):
        self.assertEqual(self.report(None, ['fifo_request', 'fifo_task', 'resume_priority']),
                         {'fifo_request', 'fifo_task'})
