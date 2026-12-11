"""The app's three pages."""
import streamlit as st

st.navigation([st.Page("streamlit_app.py", title="Graph explorer", default=True),
               st.Page("benchmark_questions.py", title="Benchmark questions", url_path="questions"),
               st.Page("benchmark_results.py", title="Benchmark results", url_path="benchmark")]).run()
