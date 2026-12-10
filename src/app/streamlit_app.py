"""Graph explorer: pick a lead or seller and see what it connects to in the Fuseki knowledge graph."""
import json
import os
import re
from collections import Counter
from urllib.parse import unquote

import requests
import streamlit as st

ENDPOINT = (f"{os.getenv('FUSEKI_URL', 'http://localhost:3030').rstrip('/')}/"
            f"{os.getenv('FUSEKI_DATASET', 'olist')}/sparql")
ID = "http://example.org/olist/id/"
PREFIXES = "PREFIX ex: <http://example.org/olist#> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> "
COLORS = {"lead": "#ffe08a", "deal": "#ffc078", "seller": "#ff9b85", "product": "#b5e48c", "orderItem": "#d9ed92",
          "order": "#90dbf4", "customer": "#a3c4f3", "review": "#cfbaf0", "payment": "#ffc8dd"}
# Shared by thousands of things, so they are only expanded when they are the starting node.
HUBS = {"origin", "landingPage", "businessSegment", "businessType", "category", "zipArea"}

# A node is written as "kind/key", e.g. "seller/4a3ca931..." (its IRI without the ID prefix).


@st.cache_data(ttl=600, show_spinner=False)
def query(sparql):
    response = requests.post(ENDPOINT, data={"query": PREFIXES + sparql},
                             headers={"Accept": "application/sparql-results+json"}, timeout=60)
    response.raise_for_status()
    return [{k: v["value"] for k, v in row.items()} for row in response.json()["results"]["bindings"]]


def links(node):
    """(subject, property, object) links between this node and others, in both directions."""
    iri = f"<{ID}{node}>"
    rows = query(f"""SELECT ?s ?p ?o WHERE {{
        {{ BIND({iri} AS ?s) {iri} ?p ?o }} UNION {{ BIND({iri} AS ?o) ?s ?p {iri} }}
        FILTER(isIRI(?o) && STRSTARTS(STR(?o), "{ID}") && ?p != ex:derivedFrom)
    }} ORDER BY ?p ?s ?o""")
    return [(r["s"].removeprefix(ID), r["p"].split("#")[-1], r["o"].removeprefix(ID)) for r in rows]


def neighbourhood(centre, hops, cap):
    """Breadth-first walk from `centre`, keeping at most `cap` links of each type per node."""
    nodes, edges, frontier, truncated = {centre}, set(), [centre], False
    for _ in range(hops):
        found = []
        for node in frontier:
            if node != centre and node.split("/")[0] in HUBS:
                continue
            shown = Counter()
            for s, p, o in links(node):
                if (s, p, o) in edges:
                    continue
                kind_of_link = (p, s == node)
                if shown[kind_of_link] >= cap:
                    truncated = True
                    continue
                shown[kind_of_link] += 1
                edges.add((s, p, o))
                other = o if s == node else s
                if other not in nodes:
                    nodes.add(other)
                    found.append(other)
        frontier = found
    return nodes, edges, truncated


def label(node):
    kind, key = node.split("/", 1)
    if kind in HUBS - {"landingPage"}:  # these keys are readable names, the others are hashes
        return f"{kind}\n{unquote(key)[:30]}"
    if kind == "orderItem":
        return f"{kind}\n{key[:8]} #{key.rsplit('_', 1)[-1]}"
    return f"{kind}\n{key[:8]}"


def to_dot(centre, nodes, edges):
    def q(text):
        return json.dumps(text, ensure_ascii=False)

    lines = ['digraph { rankdir=LR; node [shape=box, style="rounded,filled", fontname=Helvetica];',
             "edge [fontname=Helvetica, fontsize=10, color=gray];"]
    for node in sorted(nodes):
        color = COLORS.get(node.split("/")[0], "#e5e5e5")
        lines.append(f"{q(node)} [label={q(label(node))}, tooltip={q(unquote(node))}, "
                     f'fillcolor="{color}", penwidth={3 if node == centre else 1}];')
    lines += [f"{q(s)} -> {q(o)} [label={q(p)}];" for s, p, o in sorted(edges)]
    return "\n".join(lines + ["}"])


def open_node(node):
    st.session_state.node = node


def open_typed():
    typed = st.session_state.typed.strip()
    if re.fullmatch(r"[A-Za-z]+/[A-Za-z0-9_%.\-]+", typed):
        open_node(typed)
    elif typed:
        st.toast("Use the form kind/id, for example seller/4a3ca9315b744ce9f8e9374361493884")


st.set_page_config(page_title="Olist graph explorer", layout="wide")
st.title("Olist knowledge graph")

try:
    starts = query("""SELECT ?lead ?seller ?origin (COUNT(?item) AS ?items) WHERE {
        ?lead ex:hasOrigin/rdfs:label ?origin ; ex:convertedTo/ex:producesSeller ?seller .
        ?item ex:soldBy ?seller .
    } GROUP BY ?lead ?seller ?origin ORDER BY DESC(?items) ?lead LIMIT 100""")
except requests.RequestException as error:
    st.error(f"Cannot query Fuseki at {ENDPOINT}: {error}")
    st.stop()
if not starts:
    st.warning("The graph is empty. Run the ETL first: docker compose run --rm etl")
    st.stop()

with st.sidebar:
    kind = st.radio("Start from", ["Lead", "Seller"], horizontal=True)
    choice = st.selectbox(
        f"{kind} (most items sold first)", starts,
        format_func=lambda r: f"{r[kind.lower()].split('/')[-1][:8]} · {r['origin']} · {r['items']} items")
    picked = choice[kind.lower()].removeprefix(ID)
    if st.session_state.get("picked") != picked:  # a new pick here resets the view
        st.session_state.picked = st.session_state.node = picked
    st.text_input("Or open any ID", key="typed", on_change=open_typed, placeholder="order/…")
    hops = st.slider("Steps away from the start", 1, 5, 3)
    cap = st.slider("Max links of each type per node", 1, 10, 2)

centre = st.session_state.node
nodes, edges, truncated = neighbourhood(centre, hops, cap)
details = query(f"SELECT ?p ?o WHERE {{ <{ID}{centre}> ?p ?o FILTER(isLiteral(?o)) }} ORDER BY ?p")
if not edges and not details:
    st.warning(f"Nothing found for {centre}")
    st.stop()

st.caption(f"Centred on **{unquote(centre)}** · {len(nodes)} nodes, {len(edges)} links"
           + (" · some links hidden by the limit" if truncated else ""))
st.graphviz_chart(to_dot(centre, nodes, edges), width="stretch")

left, right = st.columns(2)
with left:
    st.subheader("Values of the centre node")
    st.dataframe([{"property": r["p"].split("#")[-1], "value": r["o"]} for r in details],
                 hide_index=True, width="stretch")
with right:
    st.subheader("Explore further")
    others = sorted(nodes - {centre})
    if others:
        target = st.selectbox("Node", others, format_func=unquote)
        st.button("Centre the graph here", on_click=open_node, args=(target,))
