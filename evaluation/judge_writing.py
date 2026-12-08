"""Judge saved writing (long_gen) outputs against their fixed rubrics with an LLM, after timed runs.

  python -m evaluation.judge_writing --run results/raw/<run_a> [--run results/raw/<run_b> ...] \
      --model <judge-model> [--tasks workloads/tasks/v2/long_generation.jsonl]

Uses any OpenAI-compatible endpoint (e.g. the course TritonAI API) from OPENAI_BASE_URL and
OPENAI_API_KEY, read from the environment or a .env file in the repo root.
  python -m evaluation.judge_writing --list-models     # show models the endpoint offers

Blinding: the judge sees only the task prompt, rubric, critical-failure rules, reference notes
and the response text. Run names, scheduler labels and timings are never sent.

Judgments are cached by (task, response text, judge model, prompt version) in
results/judge_cache.jsonl, so identical outputs across schedulers/repeats are judged once and
get identical scores. Failed or unparseable judgments stay "pending"; they are never passes.

Writes <run>/quality/writing_judgments.jsonl and <run>/quality/writing_summary.json.
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

PROMPT_VERSION = "writing-judge-v2"
DEFAULT_TASKS = Path("workloads/tasks/v2/long_generation.jsonl")
CACHE = Path("results/judge_cache.jsonl")

JUDGE_SYSTEM = (
    "You are a strict, careful grader. Score a response against a fixed rubric. "
    "Use only the rubric and reference notes; do not reward length or style beyond the rubric. "
    "Give short evidence for every score, paraphrased or quoted with single quotes only "
    "(never double quotes inside strings). Return only one valid JSON object."
)


def read_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def load_env(path=Path(".env")):
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip().removeprefix("export ").strip(), value.strip().strip("'\""))


def judge_prompt(task, text):
    ev = task["evaluation"]
    criteria = "\n".join(f"- {c['id']} (0-{c['max_score']}): {c['description']}" for c in ev["criteria"])
    scale = "\n".join(f"{k}: {v}" for k, v in ev["score_scale"].items())
    critical = "\n".join(f"- {c}" for c in ev["critical_failures"]) or "- none"
    notes = "\n".join(f"- {n}" for n in ev.get("reference_notes", [])) or "- none"
    ids = ", ".join(f'"{c["id"]}"' for c in ev["criteria"])
    return f"""TASK GIVEN TO THE WRITER
{task['prompt']}

RUBRIC CRITERIA
{criteria}

SCORE SCALE
{scale}

CRITICAL FAILURES (any one present is a critical failure)
{critical}

REFERENCE NOTES (for the grader only)
{notes}

Do not judge word count; it is checked separately.

RESPONSE TO GRADE
<<<
{text}
>>>

Return JSON exactly in this shape, with every criterion id ({ids}) present:
{{"scores": {{"<criterion id>": {{"score": 0, "evidence": "short reason, no double quotes"}}}},
  "critical_failures": ["<copy of each critical failure rule that the response commits>"]}}"""


def parse_judgment(raw, task):
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.strip("`").split("\n", 1)[1] if "\n" in raw else raw
    start, end = raw.find("{"), raw.rfind("}")
    data = json.loads(raw[start:end + 1])
    scores = {}
    for c in task["evaluation"]["criteria"]:
        s = data["scores"][c["id"]]
        value = s["score"] if isinstance(s, dict) else s
        if not isinstance(value, int) or not 0 <= value <= c["max_score"]:
            raise ValueError(f"bad score for {c['id']}: {value!r}")
        scores[c["id"]] = {"score": value, "evidence": s.get("evidence", "") if isinstance(s, dict) else ""}
    critical = [str(x) for x in data.get("critical_failures", []) if str(x).strip()]
    return scores, critical


def apply_pass_rule(task, scores, critical, words, completed):
    rule = task["evaluation"]["pass_rule"]
    wc = task["evaluation"]["word_count"]
    total = sum(s["score"] for s in scores.values())
    word_ok = wc["min"] <= words <= wc["max"]
    checks = {
        "total_ok": total >= rule["minimum_total"],
        "each_ok": all(s["score"] >= rule["minimum_each_criterion"] for s in scores.values()),
        "full_score_ok": all(scores[c]["score"] == next(x["max_score"] for x in task["evaluation"]["criteria"] if x["id"] == c)
                             for c in rule["required_full_score"]),
        "word_range_ok": word_ok or not rule["word_range_required"],
        "execution_ok": completed or not rule["execution_complete_required"],
        "critical_ok": len(critical) <= rule["critical_failures_allowed"],
    }
    return total, word_ok, checks, all(checks.values())


def cache_key(task_id, text, model):
    return hashlib.sha256(json.dumps([PROMPT_VERSION, model, task_id, text]).encode()).hexdigest()


def call_judge(client, model, prompt, task, retries):
    """Call the judge until it returns a parseable judgment; API errors, empty replies (a
    reasoning model that ran out of tokens) and invalid JSON are all retried."""
    messages = [{"role": "system", "content": JUDGE_SYSTEM}, {"role": "user", "content": prompt}]
    json_mode, last = True, None
    for _ in range(retries + 1):
        try:
            kwargs = {"response_format": {"type": "json_object"}} if json_mode else {}
            resp = client.chat.completions.create(model=model, temperature=0, max_tokens=8000,
                                                  messages=messages, **kwargs)
            raw = resp.choices[0].message.content
            if not raw or not raw.strip():
                raise ValueError(f"empty reply (finish_reason={resp.choices[0].finish_reason})")
            scores, critical = parse_judgment(raw, task)
            return raw, scores, critical
        except Exception as exc:
            if json_mode and "response_format" in str(exc):
                json_mode = False  # endpoint does not support JSON mode: plain prompting
            last = exc
    raise RuntimeError(f"judge failed after {retries + 1} attempts: {last}")


def judge_run(run, tasks, client, model, cache, retries):
    outputs = {o["task_id"]: o for o in read_jsonl(run / "outputs.jsonl")}
    quality = {q["task_id"]: q for q in read_jsonl(run / "quality.jsonl")} if (run / "quality.jsonl").exists() else {}
    rows = []
    for task in tasks:
        out = outputs.get(task["task_id"])
        if out is None:  # not offered in this run
            continue
        text = out["text"]
        words = len(text.split())
        completed = bool(quality.get(task["task_id"], {}).get("completed", out["status"] == "ok"))
        row = {"task_id": task["task_id"], "subtype": task["subtype"], "words": words, "completed": completed,
               "judge_model": model, "prompt_version": PROMPT_VERSION}
        if not completed or not text.strip():
            rows.append({**row, "judgment": "execution_failed", "passed": False})
            continue
        key = cache_key(task["task_id"], text, model)
        if key not in cache:
            try:
                raw, scores, critical = call_judge(client, model, judge_prompt(task, text), task, retries)
                cache[key] = {"key": key, "task_id": task["task_id"], "scores": scores,
                              "critical_failures": critical, "raw": raw}
                with open(CACHE, "a", encoding="utf-8") as f:
                    f.write(json.dumps(cache[key], ensure_ascii=False) + "\n")
            except Exception as exc:
                print(f"[pending] {run.name} {task['task_id']}: {exc}", file=sys.stderr)
                rows.append({**row, "judgment": "pending", "passed": None, "error": str(exc)})
                continue
        j = cache[key]
        total, word_ok, checks, passed = apply_pass_rule(task, j["scores"], j["critical_failures"], words, completed)
        rows.append({**row, "judgment": "judged", "total": total, "word_range_ok": word_ok, **checks,
                     "passed": passed, "critical_failures": j["critical_failures"],
                     "scores": {k: v["score"] for k, v in j["scores"].items()}})
    n = len(rows)
    judged = [r for r in rows if r["judgment"] == "judged"]
    summary = {
        "run": str(run), "judge_model": model, "prompt_version": PROMPT_VERSION, "offered": n,
        "judged": len(judged), "pending": sum(r["judgment"] == "pending" for r in rows),
        "execution_failed": sum(r["judgment"] == "execution_failed" for r in rows),
        "passed": sum(r["passed"] is True for r in rows),
        "pass_rate_all_offered": round(sum(r["passed"] is True for r in rows) / n, 4) if n else None,
        "mean_total": round(sum(r["total"] for r in judged) / len(judged), 3) if judged else None,
        "semantic_ok_ignoring_length": sum(all(r[c] for c in ("total_ok", "each_ok", "full_score_ok", "critical_ok"))
                                           for r in judged),
        "word_range_ok": sum(r["word_range_ok"] for r in judged),
    }
    qdir = run / "quality"
    qdir.mkdir(exist_ok=True)
    (qdir / "writing_judgments.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (qdir / "writing_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", type=Path, action="append", default=[])
    ap.add_argument("--model", help="judge model id offered by the endpoint")
    ap.add_argument("--tasks", type=Path, default=DEFAULT_TASKS)
    ap.add_argument("--retries", type=int, default=2)
    ap.add_argument("--list-models", action="store_true")
    args = ap.parse_args()

    load_env()
    if not os.environ.get("OPENAI_API_KEY") or not os.environ.get("OPENAI_BASE_URL"):
        raise SystemExit("Set OPENAI_BASE_URL and OPENAI_API_KEY (environment or .env).")
    from openai import OpenAI
    client = OpenAI()
    if args.list_models:
        for m in client.models.list().data:
            print(m.id)
        return
    if not args.run or not args.model:
        raise SystemExit("--run and --model are required")

    tasks = read_jsonl(args.tasks)
    cache = {c["key"]: c for c in read_jsonl(CACHE)} if CACHE.exists() else {}
    for run in args.run:
        print(json.dumps(judge_run(run, tasks, client, args.model, cache, args.retries)))


if __name__ == "__main__":
    main()
