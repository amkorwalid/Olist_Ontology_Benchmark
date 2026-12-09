"""Step 4: replace the default graph of the Fuseki dataset with ontology/*.ttl (not shapes.ttl) + data/rdf/*.nt."""
import logging
import os
import sys
from pathlib import Path

import requests

log = logging.getLogger("etl.load_fuseki")
BASE = f"{os.getenv('FUSEKI_URL', 'http://localhost:3030').rstrip('/')}/{os.getenv('FUSEKI_DATASET', 'olist')}"
DATA = Path(os.getenv("DATA_DIR", "data"))
TYPES = {".ttl": "text/turtle", ".nt": "application/n-triples"}


def main():
    ontology = sorted(p for p in Path(os.getenv("ONTOLOGY_DIR", "ontology")).glob("*.ttl") if p.name != "shapes.ttl")
    instances = sorted((DATA / "rdf").glob("*.nt"))
    if not instances:
        sys.exit("no .nt files in data/rdf: run src.etl.to_rdf first")
    if not ontology:
        log.warning("no ontology files: loading instances only")

    requests.post(f"{BASE}/update", data={"update": "CLEAR DEFAULT"}).raise_for_status()
    for path in ontology + instances:
        with open(path, "rb") as fh:  # Graph Store Protocol: POST adds to the default graph
            requests.post(f"{BASE}/data?default", data=fh, headers={"Content-Type": TYPES[path.suffix]}).raise_for_status()
        log.info("uploaded %s", path.name)

    count = requests.post(f"{BASE}/sparql", data={"query": "SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }"},
                          headers={"Accept": "application/sparql-results+json"})
    log.info("%s holds %s triples", BASE, count.json()["results"]["bindings"][0]["n"]["value"])


if __name__ == "__main__":
    main()
