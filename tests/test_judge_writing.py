import json
import unittest
from pathlib import Path

from evaluation.judge_writing import apply_pass_rule, judge_prompt, parse_judgment

TASK = json.loads(Path("workloads/tasks/v2/long_generation.jsonl").read_text(encoding="utf-8").splitlines()[0])
IDS = [c["id"] for c in TASK["evaluation"]["criteria"]]


def judgment(score=2, **overrides):
    scores = {i: {"score": overrides.get(i, score), "evidence": "x"} for i in IDS}
    return {"scores": scores, "critical_failures": []}


class JudgeWritingTests(unittest.TestCase):
    def test_prompt_is_blind_and_complete(self):
        prompt = judge_prompt(TASK, "some response")
        self.assertIn(TASK["prompt"], prompt)
        for i in IDS:
            self.assertIn(i, prompt)
        for word in ("fifo", "scheduler", "run"):
            self.assertNotIn(word, prompt.lower().replace("response to grade", ""))

    def test_parse_accepts_fenced_json(self):
        raw = "```json\n" + json.dumps(judgment()) + "\n```"
        scores, critical = parse_judgment(raw, TASK)
        self.assertEqual(set(scores), set(IDS))
        self.assertEqual(critical, [])

    def test_parse_rejects_missing_or_out_of_range(self):
        bad = judgment()
        del bad["scores"]["correctness"]
        with self.assertRaises(KeyError):
            parse_judgment(json.dumps(bad), TASK)
        with self.assertRaises(ValueError):
            parse_judgment(json.dumps(judgment(r1=3)), TASK)

    def test_pass_rule(self):
        wc = TASK["evaluation"]["word_count"]
        ok_words = wc["min"]
        scores, _ = parse_judgment(json.dumps(judgment()), TASK)
        self.assertTrue(apply_pass_rule(TASK, scores, [], ok_words, True)[3])
        # length outside range fails even with a perfect score
        self.assertFalse(apply_pass_rule(TASK, scores, [], wc["max"] + 1, True)[3])
        # correctness must be full
        s, _ = parse_judgment(json.dumps(judgment(correctness=1)), TASK)
        self.assertFalse(apply_pass_rule(TASK, s, [], ok_words, True)[3])
        # any criterion at 0 fails
        s, _ = parse_judgment(json.dumps(judgment(r2=0)), TASK)
        self.assertFalse(apply_pass_rule(TASK, s, [], ok_words, True)[3])
        # a critical failure fails
        self.assertFalse(apply_pass_rule(TASK, scores, ["DNS downloads the page"], ok_words, True)[3])
        # incomplete execution fails
        self.assertFalse(apply_pass_rule(TASK, scores, [], ok_words, False)[3])


if __name__ == "__main__":
    unittest.main()
