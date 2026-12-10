"""Ask an LLM every question under each condition, run its query and score the result.

    python -m src.benchmark.runner --provider groq --list-models
    python -m src.benchmark.runner --provider groq --model <id> [--conditions A B] [--only Q01 Q02]

Results go to results/<run>/. Repeat the command with `--run <run>` to resume an interrupted run.
"""
import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from .conditions import CONDITIONS
from .llm import LLM, OutOfQuota

QUESTIONS = Path(__file__).with_name("questions.json")
MAX_ATTEMPTS = 3  # the first query plus two retries after an execution error

SYSTEM = """You translate a business question into one {language} query over the data described below.
Reply with the query only, in a ```{fence} code block.
Select exactly the values the question asks for, one column per value.

{label}:
{grounding}"""
RETRY = "That query failed with this error:\n{error}\nReply with a corrected query only."


def extract(reply):
    reply = re.sub(r"<think>.*?</think>", "", reply, flags=re.S)
    blocks = re.findall(r"```[a-zA-Z]*\n(.*?)```", reply, re.S)
    return (blocks[-1] if blocks else reply).strip()


def comparable(rows):
    """Row order matters; column names and column order do not; numbers are compared to 2 decimals."""
    def value(v):
        if isinstance(v, (int, float, Decimal)) and not isinstance(v, bool):
            return round(float(v), 2)
        return v if v is None or isinstance(v, bool) else str(v)
    return [sorted((value(v) for v in row), key=repr) for row in rows]


def solve(llm, condition, question):
    system = SYSTEM.format(language=condition.language, fence=condition.fence, label=condition.label,
                           grounding=condition.grounding)
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question["question"]}]
    record = {"attempts": 0, "failed_queries": 0, "invented_queries": 0, "invented": [],
              "tokens_in": 0, "tokens_out": 0, "seconds": 0.0}
    for _ in range(MAX_ATTEMPTS):
        reply, tokens_in, tokens_out, seconds = llm.ask(messages)
        query = extract(reply)
        started = time.time()
        rows, error, invented = condition.execute(query)
        record["attempts"] += 1
        record["tokens_in"] += tokens_in
        record["tokens_out"] += tokens_out
        record["seconds"] += seconds + time.time() - started
        record["invented_queries"] += bool(invented)
        record["invented"] += invented
        if error is None:
            break
        record["failed_queries"] += 1
        messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": RETRY.format(error=error)}]
    expected = [list(row.values()) for row in question["answer"]]
    record.update(correct=error is None and comparable(rows) == comparable(expected),
                  valid=error is None, query=query, error=error,
                  rows=None if rows is None else rows[:10], seconds=round(record["seconds"], 2))
    return record


def summarise(records):
    def mean(values):
        values = list(values)
        return round(sum(values) / len(values), 3) if values else None

    summary = {}
    for name in sorted({r["condition"] for r in records}):
        rows = [r for r in records if r["condition"] == name]
        queries = sum(r["attempts"] for r in rows)
        summary[name] = {
            "questions": len(rows),
            "execution_accuracy": mean(r["correct"] for r in rows),
            "valid_query_rate": round(1 - sum(r["failed_queries"] for r in rows) / queries, 3),
            "hallucination_rate": round(sum(r["invented_queries"] for r in rows) / queries, 3),
            "mean_attempts": mean(r["attempts"] for r in rows),
            "tokens_in": sum(r["tokens_in"] for r in rows),
            "tokens_out": sum(r["tokens_out"] for r in rows),
            "mean_seconds": mean(r["seconds"] for r in rows),
            "accuracy_by_difficulty": {d: mean(r["correct"] for r in rows if r["difficulty"] == d)
                                       for d in dict.fromkeys(r["difficulty"] for r in rows)},
        }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--provider", default=os.getenv("LLM_PROVIDER"))
    parser.add_argument("--model", default=os.getenv("LLM_MODEL"))
    parser.add_argument("--conditions", nargs="+", choices=CONDITIONS, default=list(CONDITIONS))
    parser.add_argument("--only", nargs="+", metavar="ID", help="run only these question ids")
    parser.add_argument("--run", help="name of the results folder; reuse it to resume")
    parser.add_argument("--list-models", action="store_true", help="list the provider's models and exit")
    parser.add_argument("--dry-run", action="store_true", help="show prompt sizes without calling any LLM")
    args = parser.parse_args()

    conditions = {name: CONDITIONS[name]() for name in args.conditions}
    questions = json.loads(QUESTIONS.read_text("utf-8"))["questions"]
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    if args.dry_run:
        for name, condition in conditions.items():
            chars = len(SYSTEM) + len(condition.grounding)
            print(f"{name}: about {chars // 4} input tokens per call, "
                  f"{chars // 4 * len(questions)} for {len(questions)} questions without retries")
        return
    if not args.provider:
        parser.error("give --provider or set LLM_PROVIDER")
    llm = LLM(args.provider, args.model)
    if args.list_models:
        print("\n".join(llm.models()))
        return
    if not args.model:
        parser.error("give --model or set LLM_MODEL (see --list-models)")

    run = args.run or re.sub(r"[^\w.-]+", "-", f"{datetime.now():%Y%m%d-%H%M%S}-{args.provider}-{args.model}")
    folder = Path("results") / run
    folder.mkdir(parents=True, exist_ok=True)
    log = folder / "results.jsonl"
    records = [json.loads(line) for line in log.read_text("utf-8").splitlines()] if log.exists() else []
    if any((r["provider"], r["model"]) != (args.provider, args.model) for r in records):
        parser.error(f"run {run!r} was made with another provider or model")
    done = {(r["condition"], r["id"]) for r in records}

    stopped = None
    try:
        for question in questions:
            for name, condition in conditions.items():
                if (name, question["id"]) in done:
                    continue
                record = {"condition": name, "id": question["id"], "difficulty": question["difficulty"],
                          "provider": args.provider, "model": args.model, **solve(llm, condition, question)}
                records.append(record)
                with log.open("a", encoding="utf-8", newline="\n") as fh:
                    fh.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
                print(f"{question['id']} {name} {'ok   ' if record['correct'] else 'WRONG'} "
                      f"attempts={record['attempts']} tokens={record['tokens_in']}+{record['tokens_out']}", flush=True)
    except OutOfQuota as error:
        stopped = f"stopped: {error}\nresume later with: --provider {args.provider} --model {args.model} --run {run}"

    if records:
        summary = {"provider": args.provider, "model": args.model, "conditions": summarise(records)}
        (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", "utf-8")
        print(json.dumps(summary, indent=2), f"\nsaved in {folder}")
    if stopped:
        sys.exit(stopped)


if __name__ == "__main__":
    main()
