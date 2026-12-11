"""The conditions: what the LLM is grounded with, how its query runs, and which names it invented.

`execute(query)` never raises; it returns (rows or None, error message or None, invented names).
"""
import os
import re
from pathlib import Path

import psycopg
import requests

from src.etl.load_postgres import connect

SCHEMA = Path("docker/postgres/init/02_schema.sql")
ONTOLOGY = Path("ontology/olist.ttl")
NAMESPACE = "http://example.org/olist#"
# Added to a SPARQL query that uses one without declaring it: boilerplate that SQL has no equivalent of.
PREFIXES = {"ex": NAMESPACE, "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
            "xsd": "http://www.w3.org/2001/XMLSchema#", "fn": "http://www.w3.org/2005/xpath-functions#"}
TIMEOUT = 60       # seconds, the same for both engines
MAX_ROWS = 1000    # every gold answer is far smaller


class ConditionA:
    """Raw PostgreSQL schema -> SQL."""
    language, fence, label = "PostgreSQL SQL", "sql", "Database schema"

    def __init__(self):
        # Only the table definitions: the file's comments are notes for developers.
        self.grounding = "\n\n".join(re.findall(r"^CREATE TABLE .*?^\);", SCHEMA.read_text("utf-8"), re.M | re.S))
        self._conn = None

    @property
    def conn(self):
        if self._conn is None or self._conn.closed:
            self._conn = connect()
            self._conn.execute(f"SET statement_timeout = '{TIMEOUT}s'")
            self._conn.commit()
            self._conn.read_only = True
        return self._conn

    def execute(self, query):
        if not re.match(r"[\s(]*(select|with)\b", re.sub(r"--[^\n]*|/\*.*?\*/", "", query, flags=re.S), re.I):
            return None, "only a SELECT query is allowed", []
        conn = self.conn
        try:
            with conn.cursor() as cur:
                cur.execute(query, prepare=True)  # prepare: refuses several statements in one string
                return [list(row) for row in cur.fetchmany(MAX_ROWS)], None, []
        except psycopg.Error as error:
            message = str(error).strip()
            # 42P01 = undefined table, 42703 = undefined column
            return None, message, [message.splitlines()[0]] if error.sqlstate in ("42P01", "42703") else []
        finally:
            conn.rollback()


class ConditionB:
    """Hand-built ontology -> SPARQL."""
    language, fence, label = "SPARQL 1.1", "sparql", "Ontology (Turtle); the data uses these classes and properties"

    def __init__(self):
        text = ONTOLOGY.read_text("utf-8")
        self.grounding = "\n".join(line for line in text.splitlines() if not line.startswith("#")).strip()
        self.terms = set(re.findall(r"^ex:(\w+)\s+a\s+owl:", text, re.M))
        self.url = f"{os.getenv('FUSEKI_URL', 'http://localhost:3030')}/{os.getenv('FUSEKI_DATASET', 'olist')}/sparql"

    def invented(self, query):
        """SPARQL raises no error for an unknown term, so compare the query with the ontology."""
        prefixes = dict(re.findall(r"PREFIX\s+([\w-]*):\s*<([^>]*)>", query, re.I))
        used = set(re.findall(rf"<{re.escape(NAMESPACE)}(\w+)>", query))
        code = _bare(query)
        for prefix in [p for p, iri in prefixes.items() if iri == NAMESPACE] or ["ex"]:
            used |= set(re.findall(rf"(?<![\w-]){prefix}:(\w+)", code))
        wrong = {iri for iri in prefixes.values() if "olist" in iri and iri != NAMESPACE}
        return sorted(used - self.terms) + sorted(wrong)

    def execute(self, query):
        invented = self.invented(query)
        try:
            response = requests.post(self.url, data={"query": add_prefixes(query), "timeout": TIMEOUT},
                                     headers={"Accept": "application/sparql-results+json"}, timeout=TIMEOUT + 10)
            if not response.ok:
                return None, response.text[:500].strip(), invented
            body = response.json()
        except (requests.RequestException, ValueError) as error:
            return None, str(error)[:500], invented
        if "boolean" in body:
            return [[body["boolean"]]], None, invented
        names = body["head"]["vars"]
        return [[_value(row.get(n)) for n in names] for row in body["results"]["bindings"][:MAX_ROWS]], None, invented


def _bare(query):
    """The query without its strings, IRIs and comments."""
    return re.sub(r"#[^\n]*", "", re.sub(r'"[^"\n]*"|<[^<>\s]*>', " ", query))


def add_prefixes(query):
    """Declare the standard prefixes the query uses but left out; change nothing else."""
    code = _bare(query)
    missing = [p for p in PREFIXES
               if re.search(rf"(?<![\w-]){p}:", code) and not re.search(rf"PREFIX\s+{p}\s*:", code, re.I)]
    # on the first line, so the line numbers in an error message still match the model's query
    return "".join(f"PREFIX {p}: <{PREFIXES[p]}> " for p in missing) + query


def _value(cell):
    if cell is None:
        return None
    kind = cell.get("datatype", "").rsplit("#", 1)[-1]
    if kind in ("integer", "decimal", "double", "float"):
        return float(cell["value"])
    if kind == "boolean":
        return cell["value"] == "true"
    return cell["value"]


CONDITIONS = {"A": ConditionA, "B": ConditionB}
