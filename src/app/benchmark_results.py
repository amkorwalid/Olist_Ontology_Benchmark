"""Benchmark results: the scores of one run and what each model answered, read from results/."""
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parents[2]
CONDITIONS = {"A": "A · SQL", "B": "B · SPARQL", "C": "C · SQL + Auto Ontology", "D": "D · SQL + our ontology",
              "E1": "E1 · SQL + YAML ontology", "E2": "E2 · SPARQL + YAML ontology"}
# Questions where a wrong mark may not be the model's fault, per question set.
KNOWN_PROBLEMS = {"questions.json": {
    "Q17": "Condition B: Fuseki drops the minus sign when subtracting dates, which shifts this average.",
    "Q18": "Condition B: Fuseki drops the minus sign when subtracting dates, which shifts one average.",
    "Q20": "The expected month is the number 5, so a correct month written as '2018-05' is marked wrong.",
}}


def read_run(folder):
    """The per-model summaries and answer records of one results folder."""
    summaries = [json.loads(p.read_text("utf-8")) for p in sorted(folder.glob("*/summary.json"))]
    records = [json.loads(line) for p in sorted(folder.glob("*/results.jsonl"))
               for line in p.read_text("utf-8").splitlines()]
    return summaries, records


def question_set(run):
    return run[0][0].get("questions_file", "questions.json")


def short(model):
    return model.split("/")[-1]


def score(answers, levels):
    """One chart row for a model and condition, from its saved answers, so a model still running is up to date.

    The *_label columns are the text beside each bar: they say how many questions the value rests on.
    """
    n, correct = len(answers), sum(r["correct"] for r in answers)
    queries = sum(r["attempts"] for r in answers)
    valid = 1 - sum(r["failed_queries"] for r in answers) / queries
    tokens = sum(r["tokens_in"] + r["tokens_out"] for r in answers)
    seconds = sum(r["seconds"] for r in answers) / n
    row = {"questions": n, "correct": correct, "accuracy": correct / n, "valid": valid,
           "invented": sum(r["invented_queries"] for r in answers) / queries, "attempts": queries / n,
           "tokens": tokens, "seconds": seconds,
           "accuracy_label": f"{correct / n:.0%} ({correct}/{n})", "valid_label": f"{valid:.0%} · {n} q",
           "tokens_label": f"{tokens / 1000:.{0 if tokens >= 10000 else 1}f}k · {n} q",
           "seconds_label": f"{seconds:.1f}s · {n} q"}
    for level in levels:
        marks = [r["correct"] for r in answers if r["difficulty"] == level]
        row[level] = sum(marks) / len(marks) if marks else None
        row[f"{level}_label"] = f"{row[level]:.0%} ({sum(marks)}/{len(marks)})" if marks else ""
    return row


def bars(data, value, order, label_format, domain_max=None):
    """Horizontal bars, one bar per condition and model, each labelled with its value and question count."""
    top = domain_max or data[value].max() * 1.5
    percent = label_format.endswith("%")
    axis = alt.Axis(format=label_format, values=[0, 0.25, 0.5, 0.75, 1]) if percent else alt.Axis(format="~s")
    base = alt.Chart(data).encode(
        y=alt.Y("model:N", sort=order, title=None, axis=alt.Axis(labelLimit=200)),
        yOffset=alt.YOffset("condition:N", scale=alt.Scale(paddingInner=0.1)),
        x=alt.X(f"{value}:Q", title=None, scale=alt.Scale(domain=[0, top]), axis=axis),
        tooltip=["model:N", "condition:N", alt.Tooltip(f"{value}:Q", format=label_format),
                 alt.Tooltip(f"{value}_label:N", title="with question count")])
    present = [c for c in CONDITIONS.values() if c in set(data["condition"])]  # an older run has no condition C
    # six conditions, in the order of CONDITIONS; both sets pass the colour-blind check when each bar keeps its place
    # beside the others (position and the value labels are the second cue), and orange next to green does not
    colors = (["#338ced", "#e76624", "#b57edc", "#3cb371", "#d94f9a", "#a89a2a"] if st.context.theme.type == "dark"
              else ["#257de0", "#f47230", "#8e55c4", "#2e9d5f", "#c2185b", "#8a7300"])
    marks = base.mark_bar(cornerRadiusEnd=4).encode(
        color=alt.Color("condition:N", title=None, legend=alt.Legend(orient="top", labelLimit=200),
                        scale=alt.Scale(domain=present, range=[colors[list(CONDITIONS.values()).index(c)] for c in present])))
    labels = base.mark_text(align="left", dx=4, fontSize=11,
                            color="#efefef" if st.context.theme.type == "dark" else "#191919"
                            ).encode(text=f"{value}_label:N" if show_counts else alt.Text(f"{value}:Q", format=label_format))
    return (marks + labels).properties(height=alt.Step(17, **{"for": "offset"}))


st.set_page_config(page_title="Olist benchmark results", layout="wide")
st.title("Benchmark results")

runs = {folder.name: read_run(folder) for folder in (ROOT / "results").glob("*") if folder.is_dir()}
runs = {name: run for name, run in runs.items() if run[0]}
if not runs:
    st.info("No results yet. Run: docker compose run --rm benchmark")
    st.stop()
name = st.selectbox("Run (the most complete one first)", sorted(runs, key=lambda n: (len(runs[n][1]), n), reverse=True),
                    format_func=lambda n: f"{n} · {question_set(runs[n])}")
show_counts = st.toggle("Show the number of questions beside each bar", value=True)
summaries, records = runs[name]
questions =json.loads((ROOT / "src/benchmark" / question_set(runs[name])).read_text("utf-8"))["questions"]
levels = list(dict.fromkeys(q["difficulty"] for q in questions))
known = KNOWN_PROBLEMS.get(question_set(runs[name]), {})

groups = {}
for r in records:
    groups.setdefault((r["model"], r["condition"]), []).append(r)
metrics = pd.DataFrame([{"model": short(model), "condition": CONDITIONS[c], **score(answered, levels)}
                        for (model, c), answered in sorted(groups.items())])
order = metrics.groupby("model")["accuracy"].mean().sort_values(ascending=False).index.tolist()

st.caption("A is the raw schema queried with SQL, B the ontology queried with SPARQL, C the schema with the semantic layer NVIDIA Auto Ontology generated, queried with SQL, D the schema together with our ontology, queried with SQL, E1 and E2 our ontology rewritten as YAML with notes, queried with SQL (E1, with the schema) and SPARQL (E2)." + (
    f" Official scores: {', '.join(known)} have known scoring problems, explained under “One question” below."
    if known else ""))
fewest, most = metrics["questions"].min(), metrics["questions"].max()
if fewest < most:
    st.warning(f"The models have not all answered the same number of questions ({fewest} to {most}), "
               "so compare their percentages with care. "
               + ("The count is beside every bar." if show_counts else "Switch on the toggle above to see each count."))
st.subheader("Correct answers")
if show_counts:
    st.caption("(14/20) means 14 correct out of 20 questions answered.")
st.altair_chart(bars(metrics, "accuracy", order, ".0%", 1.2), width="stretch")

for column, (value, title, label_format, top) in zip(st.columns(3), [
        ("valid", "Queries that ran without error", ".0%", 1.45),
        ("tokens", "Tokens used, input + output", ".3s", None),
        ("seconds", "Mean seconds per question", ".1f", None)]):
    with column:
        st.subheader(title)
        st.altair_chart(bars(metrics, value, order, label_format, top), width="stretch")

st.subheader("Correct answers by difficulty")
for row in (levels[:2], levels[2:]):
    for column, level in zip(st.columns(2), row):
        with column:
            st.markdown(f"**{level.capitalize()}**")
            st.altair_chart(bars(metrics.dropna(subset=[level]), level, order, ".0%", 1.3), width="stretch")

with st.expander("All numbers as a table"):
    percent = {c: "{:.0%}" for c in ["accuracy", "valid", "invented", *levels]}
    table = metrics[[c for c in metrics if not c.endswith("_label")]]
    st.dataframe(table.style.format({**percent, "attempts": "{:.2f}", "seconds": "{:.1f}"}, na_rep="–"),
                 hide_index=True, width="stretch")

answers = {(r["id"], short(r["model"]), r["condition"]): r for r in records}
columns = {f"{model} · {c}": (model, c) for model in order for c in CONDITIONS}

st.subheader("One question")
question = st.selectbox("Question", questions, format_func=lambda q: f"{q['id']} · {q['question']}")
st.markdown(question["question"])
if question["id"] in known:
    st.warning(known[question["id"]])
st.markdown("**Expected answer**")
st.dataframe(pd.DataFrame(question["answer"]), hide_index=True)
for title, key in columns.items():
    record = answers.get((question["id"], *key))
    if record is None:
        continue
    with st.expander(f"{'✓' if record['correct'] else '✗'} {title} · {record['attempts']} attempt(s)"):
        st.code(record["query"], language="sparql" if record["condition"] in ("B", "E2") else "sql")
        if record["error"]:
            st.error(record["error"])
        else:
            st.caption("Returned rows (first 10)")
            st.dataframe(pd.DataFrame(record["rows"]), hide_index=True)
