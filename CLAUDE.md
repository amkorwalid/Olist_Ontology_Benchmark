# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Current state: infrastructure and ETL

The database and Docker setup and the four-step ETL (`src/etl/`) exist and have been tested end to end on small synthetic CSVs. All four steps have run on the real Kaggle data: Fuseki `/olist` holds about 3.0M instance triples (`ontology/olist.ttl` is written but not loaded yet: rerun `load_fuseki`), and sample SQL and SPARQL answers match. `/olist-inf` has not been queried at this size. In the real data only 380 of the 842 closed-deal sellers appear in `sellers` (and have orders), and one deal has `won_date` before `first_contact_date`. `src/app/streamlit_app.py` is a read-only graph explorer over `/olist` (`docker compose up -d app`, http://localhost:8501; rebuild with `docker compose build app` after edits). The benchmark code does not exist yet.

- **Done:** `docker-compose.yml`, `.env`/`.env.example`, `Makefile`, `docker/postgres/init/` (pgvector extension and the `olist` schema DDL), `docker/fuseki/` (Dockerfile, `entrypoint.sh`, `config.ttl`), `docker/python/Dockerfile`, `requirements.txt`, and empty `src/`, `ontology/`, `data/`, `results/` and `vendor/` folders.
- **ETL:** `download.py` (skips datasets whose CSVs are already in `data/raw`), `load_postgres.py` (cleans, truncates and reloads in one transaction; PostgreSQL itself parses dates, numbers and booleans during COPY, and a bad value aborts the load), `to_rdf.py` and `load_fuseki.py`, chained by `run_all.py`. `to_rdf` reads the cleaned rows from PostgreSQL, not the CSVs, so both stores hold identical data. It streams N-Triples (`data/rdf/*.nt`, one file per entity, driven by the declarative `ENTITIES` table, and it does not delete stale files). `load_fuseki` clears the default graph first and loads `ontology/*.ttl` except `shapes.ttl`.
- **Not done:** `src/benchmark/`, `ontology/shapes.ttl` and loading the ontology into Fuseki. `load_fuseki` loads every `ontology/*.ttl` except `shapes.ttl`, and warns if there are none. The RDF vocabulary (`ex:` = `http://example.org/olist#`, instances under `http://example.org/olist/id/`) is defined by `to_rdf.py`, and `ontology/olist.ttl` must keep using the same IRIs. Payments, geolocation, Campaign, Channel and Result are not mapped. `vendor/auto-ontology` has to be cloned by hand before condition C works.
- The `etl` image bakes in `src/`, so rebuild it (`docker compose build etl`) after editing ETL code.
- `docker compose up -d postgres fuseki` works. Postgres init scripts run only on an empty `pg-data` volume, so schema changes need `docker compose down -v` (or `make reset`) to take effect.

Fuseki specifics:
- `/olist` is the plain read/write TDB2 dataset (endpoints `sparql`, `query`, `update`, `data`, `get`), and `/olist-inf` is a read-only OWL Micro reasoning view over the same data.
- Load data into the default graph. Do not set `tdb2:unionDefaultGraph true`, because it hides default-graph triples from queries.
- Admin endpoints (`/$/**`) need basic auth as `admin` with `FUSEKI_ADMIN_PASSWORD`. Data and query endpoints are open.
- `FUSEKI_VERSION` is a required build arg, and the tarball comes from archive.apache.org.

The README and `docs/description.md` overlap heavily. `docs/description.md` is the spec (ontology design, benchmark design, risks), and the README is the operational guide. Keep them consistent when changing either, and note that the README embeds a copy of `docker-compose.yml`, which can drift from the real file.

## What the project is

A marketing-campaign knowledge graph over two Olist Kaggle datasets (Brazilian E-Commerce, and Marketing Funnel). It serves as the base for a benchmark of LLM query generation under three grounding conditions:

| Condition | Grounding | Query language | Engine |
| --- | --- | --- | --- |
| A | Raw PostgreSQL schema | SQL | postgres |
| B | Hand-built RDF/OWL ontology | SPARQL | Fuseki |
| C | NVIDIA Auto Ontology semantic layer | SQL | postgres |

The comparison is on **executed results scored against gold answers**, not on the ontology artefacts. Controls: same LLM, temperature 0, same prompt-template structure, same question set, same data. Only the grounding varies.

## Architecture (planned)

- One data flow feeds two stores. The `etl` job downloads the CSVs, cleans them and loads PostgreSQL. It also maps rows to RDF with rdflib (ABox, with stable URIs like `ex:lead/{mql_id}`) and loads the TBox and ABox into Fuseki (TDB2, with OWL reasoning).
- PostgreSQL (pgvector image) is shared by condition A and by `auto-ontology` (condition C). Fuseki serves condition B and the Streamlit demo.
- The `benchmark` harness reads `src/benchmark/questions.yaml`, builds per-condition prompts (`conditions/`), calls the LLM, executes each query on its engine, and scores it (`scoring.py`). Output goes to a timestamped folder under `results/`.
- Join path through the data: leads → closed deals (`mql_id`) → sellers (`seller_id`) → order items → orders → customers and products. Multi-hop questions and the ontology both depend on this chain.
- All services share the `kg-net` network and reach each other by service name. Inside containers the Postgres host is `postgres`, not `localhost`.
- Compose profiles: `jobs` (etl, benchmark) and `condition-c` (auto-ontology) are excluded from a plain `docker compose up`. `auto-ontology` is built from a clone of the NVIDIA repo in `vendor/auto-ontology`, and its port and config come from that repo's README.

## Commands (once the code exists)

```bash
cp .env.example .env                      # then fill in values; .env is never committed
docker compose build
docker compose up -d postgres fuseki
docker compose run --rm etl               # runs src.etl.run_all (download → load_postgres → to_rdf → load_fuseki)
docker compose run --rm etl python -m src.etl.to_rdf        # a single ETL step
docker compose --profile condition-c up -d auto-ontology
docker compose run --rm benchmark                           # all conditions A B C
docker compose run --rm benchmark python -m src.benchmark.runner --conditions B   # one condition
docker compose down -v                    # full reset, deletes volumes
```

Services are reachable at Fuseki http://localhost:3030 (SPARQL at `/olist/sparql`), the Streamlit app http://localhost:8501, and pgAdmin http://localhost:5050 (`docker compose up -d pgadmin`; login from `PGADMIN_*` in `.env`; the "Olist" server in `docker/pgadmin/servers.json` hardcodes user and database `olist`).

## Project rules from the spec

- **Freeze `questions.yaml` before running any condition**, so the question set isn't tuned to one approach. It holds 30–50 questions across simple, join, aggregation and multi-hop difficulty, each with a verified gold query.
- Gold answers are computed once from hand-written, verified queries and stored with the questions.
- SQL versus SPARQL difficulty is a known confounder. Account for it when interpreting results.
- Metrics: execution accuracy, valid query rate, hallucination rate (non-existent table, column, class or property), attempts to success, and cost and latency. Report overall and per difficulty level.
- Planned ontology constraints: each `Deal` has exactly one `Lead`, each `Result` has exactly one `Campaign`, `Lead` and `Seller` are disjoint, and `wonDate` is later than `firstContactDate` (enforced via SHACL in `ontology/shapes.ttl` or a SPARQL check).
- `data/raw/` and `data/rdf/` are meant to be git-ignored. `.env` is git-ignored too. Check the Kaggle dataset licences before publishing derived data.
