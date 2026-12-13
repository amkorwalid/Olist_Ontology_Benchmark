"""Benchmark questions: each question with its expected answer and its gold SQL and SPARQL."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from query_layout import SPARQL_BREAKS, SQL_BREAKS, layout

FOLDER = Path(__file__).parents[1] / "benchmark"

st.set_page_config(page_title="Olist benchmark questions", layout="wide")
st.title("Benchmark questions")
st.caption("Each question with its expected answer and the two reference queries that both return it.")

sets = {p.name: json.loads(p.read_text("utf-8"))["questions"] for p in sorted(FOLDER.glob("questions*.json"), reverse=True)}
left, middle, right = st.columns(3)
name = left.selectbox("Question set", sets, format_func=lambda n: f"{n} · {len(sets[n])} questions")
levels = middle.multiselect("Difficulty", list(dict.fromkeys(q["difficulty"] for q in sets[name])), placeholder="All")
topics = right.multiselect("Topic", sorted({t for q in sets[name] for t in q["topics"]}), placeholder="All")
shown = [q for q in sets[name]
         if (not levels or q["difficulty"] in levels) and (not topics or set(topics) & set(q["topics"]))]
if not shown:
    st.info("No question matches these filters.")
    st.stop()

st.dataframe(pd.DataFrame([{"id": q["id"], "level": q["difficulty"], "topics": ", ".join(q["topics"]),
                            "question": q["question"]} for q in shown]),
             hide_index=True, width="stretch", height=min(35 * (len(shown) + 1) + 3, 400),
             column_config={column: st.column_config.TextColumn(width=width)
                            for column, width in [("id", 55), ("level", 100), ("topics", 110)]})

question = st.selectbox(f"Question ({len(shown)} shown)", shown, format_func=lambda q: f"{q['id']} · {q['question']}")
st.subheader(question["id"])
st.markdown(question["question"])
st.markdown("**Expected answer**")
st.dataframe(pd.DataFrame(question["answer"]), hide_index=True)
for column, title, language, breaks in zip(st.columns(2), ["A · SQL", "B · SPARQL"], ["sql", "sparql"],
                                           [SQL_BREAKS, SPARQL_BREAKS]):
    with column:
        st.markdown(f"**{title}**")
        st.code(layout(question[language], breaks), language=language, wrap_lines=True)
