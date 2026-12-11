"""Ask an LLM every question under each condition, run its query and score the result.

    python -m src.benchmark.runner                     # every model in models.json
    python -m src.benchmark.runner --provider groq     # only that provider's models
    python -m src.benchmark.runner --provider groq --model <id> [--conditions A B] [--only Q01 Q02]
    python -m src.benchmark.runner --provider groq --list-models
    python -m src.benchmark.runner --questions questions_v2.json   # another question set in this folder

Results go to results/<run>/<model>/. Repeat the command with `--run <run>` to resume an interrupted run.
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
from .llm import LLM, ProviderError

QUESTIONS = Path(__file__).with_name("questions.json")
MODELS = Path(__file__).with_name("models.json")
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


def slug(text):
    return re.sub(r"[^\w.-]+", "-", text)


def run_model(llm, provider, model, questions, questions_file, conditions, folder):
    """Run the questions that are not in this model's folder yet. Raises ProviderError."""
    folder.mkdir(parents=True, exist_ok=True)
    log = folder / "results.jsonl"
    records = [json.loads(line) for line in log.read_text("utf-8").splitlines()] if log.exists() else []
    done = {(r["condition"], r["id"]) for r in records}
    try:
        for question in questions:
            for name, condition in conditions.items():
                if (name, question["id"]) in done:
                    continue
                record = {"condition": name, "id": question["id"], "difficulty": question["difficulty"],
                          "provider": provider, "model": model, "temperature": llm.temperature,  # None = model default
                          **solve(llm, condition, question)}
                records.append(record)
                with log.open("a", encoding="utf-8", newline="\n") as fh:
                    fh.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
                print(f"{model} {question['id']} {name} {'ok   ' if record['correct'] else 'WRONG'} "
                      f"attempts={record['attempts']} tokens={record['tokens_in']}+{record['tokens_out']}", flush=True)
    finally:
        if records:
            summary = {"provider": provider, "model": model, "temperature": llm.temperature,
                       "questions_file": questions_file,
                       "conditions": summarise(records)}
            (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", "utf-8")


def report(folder):
    """Combine the per-model summaries into results/<run>/summary.json and print them as a table."""
    summaries = [json.loads(path.read_text("utf-8")) for path in sorted(folder.glob("*/summary.json"))]
    if not summaries:
        return
    (folder / "summary.json").write_text(json.dumps(summaries, indent=2) + "\n", "utf-8")
    print(f"\n{'model':28} cond   n  accuracy  valid  invented  tokens in+out")
    for s in summaries:
        for name, c in s["conditions"].items():
            print(f"{s['model']:28} {name:4} {c['questions']:3}  {c['execution_accuracy']:8.0%}  {c['valid_query_rate']:5.0%}  "
                  f"{c['hallucination_rate']:8.0%}  {c['tokens_in']}+{c['tokens_out']}")
    print(f"saved in {folder}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--provider", help="only the models of this provider")
    parser.add_argument("--model", help="one model id (with --provider), listed in models.json or not")
    parser.add_argument("--conditions", nargs="+", choices=CONDITIONS, default=list(CONDITIONS))
    parser.add_argument("--only", nargs="+", metavar="ID", help="run only these question ids")
    parser.add_argument("--run", help="name of the results folder; reuse it to resume")
    parser.add_argument("--questions", default=QUESTIONS.name, help="questions file in src/benchmark")
    parser.add_argument("--list-models", action="store_true", help="list the models your key can use and exit")
    parser.add_argument("--dry-run", action="store_true", help="show prompt sizes without calling any LLM")
    args = parser.parse_args()

    if (args.model or args.list_models) and not args.provider:
        parser.error("--model and --list-models need --provider")
    if args.list_models:
        try:
            print("\n".join(LLM(args.provider, None).models()))
        except ProviderError as error:
            sys.exit(str(error))
        return
    listed = json.loads(MODELS.read_text("utf-8"))
    targets = [(args.provider, args.model)] if args.model else [
        (provider, model) for provider, models in listed.items() if args.provider in (None, provider) for model in models]
    if not targets:
        parser.error(f"no models listed for {args.provider!r} in {MODELS.name}")

    conditions = {name: CONDITIONS[name]() for name in args.conditions}
    questions = json.loads(QUESTIONS.with_name(args.questions).read_text("utf-8"))["questions"]
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    if args.dry_run:
        print("models:", ", ".join(model for _, model in targets))
        for name, condition in conditions.items():
            chars = len(SYSTEM) + len(condition.grounding)
            print(f"{name}: about {chars // 4} input tokens per call, "
                  f"{chars // 4 * len(questions)} per model for {len(questions)} questions without retries")
        return

    run = args.run or f"{datetime.now():%Y%m%d-%H%M%S}"
    folder = Path("results") / run
    for path in folder.glob("*/summary.json"):  # two question sets in one run would be summarised together
        used = json.loads(path.read_text("utf-8")).get("questions_file", QUESTIONS.name)
        if used != args.questions:
            sys.exit(f"{folder} was run with {used}; pass --questions {used} or another --run")
    failed = []
    for provider, model in targets:
        try:
            run_model(LLM(provider, model), provider, model, questions, args.questions, conditions,
                      folder / slug(f"{provider}-{model}"))
        except ProviderError as error:
            print(f"{model} stopped: {error}", flush=True)
            failed.append(model)
    report(folder)
    if failed:
        sys.exit(f"\nnot finished: {', '.join(failed)}\nrepeat the same command with --run {run} to resume")


if __name__ == "__main__":
    main()
