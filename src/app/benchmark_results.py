"""Benchmark results: the scores of one run and what each model answered, read from results/."""
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parents[2]
CONDITIONS = {"A": "A · SQL", "B": "B · SPARQL"}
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


def bars(data, value, order, label_format, domain_max=None):
    """Horizontal bars, one pair (condition A and B) per model, each labelled with its value."""
    top = domain_max or data[value].max() * 1.18
    percent = label_format.endswith("%")
    axis = alt.Axis(format=label_format, values=[0, 0.25, 0.5, 0.75, 1]) if percent else alt.Axis(format="~s")
    base = alt.Chart(data).encode(
        y=alt.Y("model:N", sort=order, title=None, axis=alt.Axis(labelLimit=200)),
        yOffset=alt.YOffset("condition:N", scale=alt.Scale(paddingInner=0.1)),
        x=alt.X(f"{value}:Q", title=None, scale=alt.Scale(domain=[0, top]), axis=axis),
        tooltip=["model:N", "condition:N", alt.Tooltip(f"{value}:Q", format=label_format)])
    colors = ["#338ced", "#e76624"] if st.context.theme.type == "dark" else ["#257de0", "#f47230"]
    marks = base.mark_bar(cornerRadiusEnd=4).encode(
        color=alt.Color("condition:N", title=None, legend=alt.Legend(orient="top", labelLimit=200),
                        scale=alt.Scale(domain=list(CONDITIONS.values()), range=colors)))
    labels = base.mark_text(align="left", dx=4, fontSize=11,
                            color="#efefef" if st.context.theme.type == "dark" else "#191919"
                            ).encode(text=alt.Text(f"{value}:Q", format=label_format))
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
summaries, records = runs[name]
questions = json.loads((ROOT / "src/benchmark" / question_set(runs[name])).read_text("utf-8"))["questions"]
levels = list(dict.fromkeys(q["difficulty"] for q in questions))
known = KNOWN_PROBLEMS.get(question_set(runs[name]), {})

metrics = pd.DataFrame([
    {"model": short(s["model"]), "condition": CONDITIONS[c], "questions": m["questions"],
     "accuracy": m["execution_accuracy"], "valid": m["valid_query_rate"], "invented": m["hallucination_rate"],
     "attempts": m["mean_attempts"], "tokens": m["tokens_in"] + m["tokens_out"], "seconds": m["mean_seconds"],
     **{level: m["accuracy_by_difficulty"].get(level) for level in levels}}
    for s in summaries for c, m in s["conditions"].items()])
order = metrics.groupby("model")["accuracy"].mean().sort_values(ascending=False).index.tolist()

st.caption("A is the raw schema queried with SQL, B the ontology queried with SPARQL." + (
    f" Official scores: {', '.join(known)} have known scoring problems, explained under “One question” below."
    if known else ""))
st.subheader("Correct answers")
st.altair_chart(bars(metrics, "accuracy", order, ".0%", 1.1), width="stretch")

for column, (value, title, label_format, top) in zip(st.columns(3), [
        ("valid", "Queries that ran without error", ".0%", 1.2),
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
            st.altair_chart(bars(metrics.dropna(subset=[level]), level, order, ".0%", 1.15), width="stretch")

with st.expander("All numbers as a table"):
    percent = {c: "{:.0%}" for c in ["accuracy", "valid", "invented", *levels]}
    st.dataframe(metrics.style.format({**percent, "attempts": "{:.2f}", "seconds": "{:.1f}"}, na_rep="–"),
                 hide_index=True, width="stretch")

st.subheader("Every question")
answers = {(r["id"], short(r["model"]), r["condition"]): r for r in records}
columns = {f"{model} · {c}": (model, c) for model in order for c in CONDITIONS}
grid = pd.DataFrame(
    [{"question": q["id"], "level": q["difficulty"],
      **{title: "–" if (q["id"], *key) not in answers else "✓" if answers[q["id"], *key]["correct"] else "✗"
         for title, key in columns.items()}} for q in questions])
st.dataframe(grid.style.map(lambda v: "background-color: rgba(236, 70, 71, 0.25)" if v == "✗" else ""),
             hide_index=True, width="stretch", height=min(35 * (len(grid) + 1) + 3, 1100),
             column_config={"level": st.column_config.TextColumn(width=105)})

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
        st.code(record["query"], language="sql" if record["condition"] == "A" else "sparql")
        if record["error"]:
            st.error(record["error"])
        else:
            st.caption("Returned rows (first 10)")
            st.dataframe(pd.DataFrame(record["rows"]), hide_index=True)
