"""Builds the data of the static web app (web/data/) from the committed results, the questions and the ontology.

The web app is frontend only (no server, no database): everything it shows is in these JSON files.
Run it after a new run is committed, from the repository root:  python scripts/build_web_data.py
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "app"))
from query_layout import SPARQL_BREAKS, SQL_BREAKS, layout  # noqa: E402

OUT = ROOT / "web" / "data"
# The runs kept in the repository, newest first. Only these are published.
RUNS = {
    "slm-benchmark": "Official small-model benchmark: 100 questions, four models, conditions A, C, E1 and E2.",
    "test-opensource-slm": "Trial: 20 of the 100 questions, ten small models, all six conditions.",
    "v2-20261211": "100 questions, larger hosted models, conditions A and B. Only two models finished.",
    "20261210-134942": "First run: 30 questions, five larger models, conditions A and B.",
}
CONDITIONS = {
    "A": ("SQL", "The raw PostgreSQL schema (CREATE TABLE statements)."),
    "B": ("SPARQL", "Our hand-built ontology (olist.ttl, Turtle)."),
    "C": ("SQL", "The schema plus the semantic layer NVIDIA Auto Ontology generated (frozen export)."),
    "D": ("SQL", "The schema plus our Turtle ontology."),
    "E1": ("SQL", "The schema plus our ontology as YAML with notes (olist.yaml)."),
    "E2": ("SPARQL", "Our ontology as YAML with notes, alone."),
}
# Questions where a wrong mark may not be the model's fault, per question set (same as the Streamlit results page).
KNOWN_PROBLEMS = {"questions.json": {
    "Q17": "Condition B: Fuseki drops the minus sign when subtracting dates, which shifts this average.",
    "Q18": "Condition B: Fuseki drops the minus sign when subtracting dates, which shifts one average.",
    "Q20": "The expected month is the number 5, so a correct month written as '2018-05' is marked wrong.",
}}


def write(name, data):
    path = OUT / name
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), "utf-8")
    return path.stat().st_size


def metrics(answers, levels):
    """One model under one condition: the same figures as the Streamlit results page."""
    n, queries = len(answers), sum(r["attempts"] for r in answers)
    row = {"questions": n, "correct": sum(r["correct"] for r in answers),
           "ran": sum(bool(r["valid"]) for r in answers),  # answers whose final query ran
           "valid": 1 - sum(r["failed_queries"] for r in answers) / queries,  # share of all queries, retries included
           "invented": sum(r["invented_queries"] for r in answers) / queries,
           "attempts": queries / n,
           "tokens_in": sum(r["tokens_in"] for r in answers), "tokens_out": sum(r["tokens_out"] for r in answers),
           "seconds": sum(r["seconds"] for r in answers) / n, "levels": {}}
    for level in levels:
        marks = [r["correct"] for r in answers if r["difficulty"] == level]
        if marks:
            row["levels"][level] = [sum(marks), len(marks)]
    return row


def build_runs(question_sets):
    index = []
    for name, description in RUNS.items():
        folder = ROOT / "results" / name
        summaries = [json.loads(p.read_text("utf-8")) for p in sorted(folder.glob("*/summary.json"))]
        records = [json.loads(line) for p in sorted(folder.glob("*/results.jsonl"))
                   for line in p.read_text("utf-8").splitlines() if line.strip()]
        qfile = summaries[0].get("questions_file", "questions.json")
        levels = list(dict.fromkeys(q["difficulty"] for q in question_sets[qfile]))
        groups = {}
        for r in records:
            groups.setdefault((r["model"], r["condition"]), []).append(r)
        conditions = [c for c in CONDITIONS if any(c == k[1] for k in groups)]
        rows = [{"model": model.split("/")[-1], "condition": c, **metrics(answers, levels)}
                for (model, c), answers in sorted(groups.items())]
        index.append({"name": name, "description": description, "questions_file": qfile, "levels": levels,
                      "conditions": conditions, "models": sorted({r["model"] for r in rows}), "metrics": rows,
                      "answers": len(records)})
        # every answer, for the question view; loaded only when a reader opens it
        answers = [{"id": r["id"], "model": r["model"].split("/")[-1], "condition": r["condition"],
                    "correct": r["correct"], "attempts": r["attempts"], "query": r["query"], "error": r["error"],
                    "rows": (r["rows"] or [])[:10]} for r in records]
        size = write(f"run-{name}.json", answers)
        print(f"run {name}: {len(records)} answers, {len(rows)} model x condition rows, answers file {size // 1024} KB")
    return index


def build_questions():
    sets = {}
    for path in sorted((ROOT / "src" / "benchmark").glob("questions*.json")):
        questions = json.loads(path.read_text("utf-8"))["questions"]
        sets[path.name] = questions
        known = KNOWN_PROBLEMS.get(path.name, {})
        out = [{"id": q["id"], "difficulty": q["difficulty"], "topics": q["topics"], "question": q["question"],
                "answer": q["answer"], "sql": layout(q["sql"], SQL_BREAKS), "sparql": layout(q["sparql"], SPARQL_BREAKS),
                **({"known_problem": known[q["id"]]} if q["id"] in known else {})} for q in questions]
        write(f"questions-{path.stem}.json", out)
        print(f"questions {path.name}: {len(out)}")
    return sets


def build_ontology():
    """The ontology terms with their notes, read from the frozen olist.yaml."""
    raw = (ROOT / "ontology" / "olist.yaml").read_text("utf-8")
    data = yaml.safe_load(raw)
    lines = raw.splitlines()
    notes = {}
    for i, line in enumerate(lines):
        m = re.match(r"^  (ex:\w+):\s*$", line)
        if m and lines[i - 1].startswith("  # sql: "):
            notes[m.group(1)] = {"note": lines[i - 2][4:], "sql": lines[i - 1][len("  # sql: "):]}

    def terms(section):
        return [{"name": name[3:], **{k: (v[3:] if isinstance(v, str) and v.startswith("ex:") else v)
                                      for k, v in body.items()}, **notes.get(name, {})}
                for name, body in data[section].items()]

    out = {"classes": terms("classes"), "object_properties": terms("object_properties"),
           "datatype_properties": terms("datatype_properties"), "comment": data["ontology"].get("comment", "")}
    write("ontology.json", out)
    print(f"ontology: {len(out['classes'])} classes, {len(out['object_properties'])} object properties, "
          f"{len(out['datatype_properties'])} datatype properties")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    question_sets = build_questions()
    runs = build_runs(question_sets)
    build_ontology()
    write("site.json", {"runs": runs, "conditions": {k: {"language": v[0], "grounding": v[1]}
                                                     for k, v in CONDITIONS.items()},
                        "repository": "https://github.com/amkorwalid/Olist_Ontology_Benchmark"})
    print("site.json written")
