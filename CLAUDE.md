# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What the project is

A marketing-campaign knowledge graph over two Olist Kaggle datasets (Brazilian E-Commerce, and Marketing Funnel). It serves as the base for a benchmark of LLM query generation under six grounding conditions:

| Condition | Grounding | Query language | Engine |
| --- | --- | --- | --- |
| A | Raw PostgreSQL schema | SQL | postgres |
| B | Hand-built RDF/OWL ontology | SPARQL | Fuseki |
| C | NVIDIA Auto Ontology semantic layer (frozen export) | SQL | postgres |
| D | Raw PostgreSQL schema plus the hand-built ontology (A's and B's grounding together) | SQL | postgres |
| E1 | Raw schema plus the same ontology as YAML with notes (`ontology/olist.yaml`, frozen) | SQL | postgres |
| E2 | The YAML ontology alone | SPARQL | Fuseki |

The comparison is on **executed results scored against gold answers**, not on the ontology artefacts. Controls: same LLM, temperature 0, same prompt-template structure, same question set, same data. Only the grounding varies. Exception: `gpt-6-luna` rejects temperature 0, so it runs at its default (`DEFAULT_TEMPERATURE_ONLY` in `llm.py`).

## Current state

- **Working on the real data:** the Docker stack, the four-step ETL, the ontology (`ontology/olist.ttl`) and an app with a graph explorer, a benchmark questions page and a benchmark results page. Fuseki `/olist` holds about 8.2M instance triples (more than half are geolocation points) plus 16 classes, 17 object and 49 datatype properties. Sample SQL and SPARQL answers match.
- **Questions:** `src/benchmark/questions.json` holds 30 questions, frozen on 2026-12-10: do not change them, or tune the prompts or ontology, to suit model results. `questions_v2.json` is a harder set of 100 (direct, join, aggregation, combined), frozen on 2026-12-11 under the same rule; choose it with `--questions questions_v2.json`.
- **Benchmark harness:** works for conditions A, B, C, D, E1 and E2. From 2026-12-11 the benchmark covers only eleven open-weight small models, all through OpenRouter (`src/benchmark/models.json`). Four runs are committed under `results/` (the rest stay local, see `.gitignore`): `20261210-134942` (30 questions, larger hosted models), `v2-20261211` (100 questions, the same models, partly unfinished), `test-opensource-slm` (20 questions, ten small models, all six conditions; Llama 3.2 3B has no results) and `slm-benchmark` (the official run: 100 questions, four models, A, C, E1, E2; `scripts/run_slm_benchmark.sh`). The first two predate `add_prefixes`, so their condition B scores are not comparable with the third.
- **Condition C** (built 2026-12-12; results in `test-opensource-slm` and `slm-benchmark`): the model gets the semantic layer NVIDIA Auto Ontology generated, as prompt text, and answers in SQL like condition A. It reads the frozen export `ontology/auto_ontology/olist.auto_ontology.yaml`; `FROZEN.md` next to it says how it was made (compiled three times with different results, one prompt patch, one join added by hand) and `SHA256SUMS` makes the runner refuse an edited file. Do not recompile it to suit results. **Condition D** (added 2026-12-12 after seeing that A and B differ in query language as well as grounding) is A's schema plus B's ontology text, answered in SQL; it subclasses A like C does. It is not in `docs/description.md`'s original three. **Conditions E1 and E2** (added 2026-12-12) give our ontology as `ontology/olist.yaml`: the same facts as `olist.ttl`, in YAML, plus `#` notes (meaning, units, values, the `sql:` table and column of each term). E1 = schema + YAML, SQL (subclasses A); E2 = YAML, SPARQL (subclasses B). The file is frozen by `ontology/SHA256SUMS`; do not edit the notes to suit results (`frozen_bytes()` makes the runner refuse a changed file). `vendor/auto-ontology` (git-ignored) holds NVIDIA's stack, needed only to regenerate the layer.
- **Not built:** `ontology/shapes.ttl`. `/olist-inf` has not been queried at this data size. The `auto-ontology` service in `docker-compose.yml` and the README copy of it are wrong (NVIDIA's project is several services with its own Compose file) and unused.
- **Static web app** (`web/`, added 2026-12-13): a frontend-only copy of the results, questions and ontology pages for publishing (Vercel, root directory `web`). `python scripts/build_web_data.py` rebuilds `web/data/*.json` from the runs listed in its `RUNS`; rerun it after committing a new run. The overview's findings text is hand-written in `web/assets/app.js`.
- There are no tests or linter. Changes are checked by running the step and comparing the same question in SQL and SPARQL.

## Benchmark questions

Each entry has `id`, `difficulty`, `topics`, `question`, `answer`, `sql` and `sparql`; `meta.scoring_notes` states the comparison rules. Each answer came from the gold SQL and was returned identically by the gold SPARQL.

- `questions.md` and `questions_v2.md` next to them are readable copies for people; update them whenever the JSON changes.
- The runner compares rows in order, ignores column names and column order, and rounds numbers to 2 decimals.
- A question must ask for every column of its answer, or a correct query is scored wrong.
- After changing a question or the data mapping, rerun both gold queries: SPARQL raises no error for a misspelled property, it just returns nothing.

## Commands

```bash
# first create .env with the variables in README "Configuration"; it is never committed
docker compose up -d postgres fuseki
docker compose build etl                  # services under a profile must be named to build
docker compose run --rm etl               # all four steps: download → load_postgres → to_rdf → load_fuseki
docker compose run --rm etl python -m src.etl.to_rdf       # one step (about 2.5 min on the full data)
docker compose run --rm etl python -m src.etl.load_fuseki  # reload graph + ontology (about 1.5 min)
docker compose build app && docker compose up -d app       # graph explorer, questions and results pages
docker compose up -d pgadmin                               # Postgres web UI
docker compose run --rm benchmark python -m src.benchmark.runner --dry-run   # prompt sizes, no key
docker compose run --rm benchmark python -m src.benchmark.runner --only Q01      # every listed model, one question
docker compose exec postgres psql -U olist -d olist
docker compose down -v                    # full reset, DELETES all volumes
```

`Makefile` wraps the common ones. The `condition-c` profile in `docker-compose.yml` does not work yet.

- Fuseki: http://localhost:3030 (SPARQL at `/olist/sparql`); app: http://localhost:8501; pgAdmin: http://localhost:5050 (login from `PGADMIN_*` in `.env`).
- `etl` and `app` are separate images with `src/` baked in: rebuild after editing. `etl` mounts `./data` and `./ontology`, so ontology edits only need `load_fuseki`. `benchmark` mounts `./src`, the ontology and the schema, so it needs no rebuild.

## Architecture

One data flow feeds two stores, so that all benchmark conditions see the same data:

`data/raw/*.csv` → `load_postgres.py` → PostgreSQL (`olist` schema) → `to_rdf.py` → `data/rdf/*.nt` → `load_fuseki.py` → Fuseki

- **`docker/postgres/init/02_schema.sql` is the only schema definition.** `load_postgres.py` asks Postgres which columns are integers; Postgres parses dates, numbers and booleans during COPY, and a bad value aborts the whole transaction. Its `TABLES` list holds load order, primary keys and the foreign-key columns used to drop orphan rows.
- **`to_rdf.py` reads Postgres, not the CSVs.** The declarative `ENTITIES` list drives it: one entry per output file (SQL source, IRI kind and key columns, class, value columns, link columns). It does not delete stale `.nt` files, and `load_fuseki.py` loads every one it finds.
- **Vocabulary:** `ex:` = `http://example.org/olist#`; instances are `http://example.org/olist/id/{kind}/{key}`. A new mapping needs both an `ENTITIES` entry and a declaration in `ontology/olist.ttl` with the same IRI.
- **`load_fuseki.py`** clears the default graph, then uploads `ontology/*.ttl` (except `shapes.ttl`) and `data/rdf/*.nt`.
- **Graph shape:** lead → deal → seller ← order item → product, order → items / payments / reviews / customer; customer and seller `locatedIn` a `ZipArea`, which `GeoPoint`s are `inZipArea`. Campaign, Channel and Result from the spec are not mapped (no source data).
- **`src/app/`:** `main.py` lists the three pages; `benchmark_questions.py` shows each question's expected answer, gold SQL and gold SPARQL; `benchmark_results.py` charts `results/` (mounted read-only) and shows each model's query per question. **`streamlit_app.py`** is read-only: it walks the neighbourhood of a node over SPARQL. Nodes shared by thousands of things are listed in `HUBS` and not expanded.
- **`src/benchmark/`:** `llm.py` is one OpenAI-format client for Gemini, Groq, DeepSeek, OpenAI and OpenRouter (`{PROVIDER}_API_KEY` in `.env`; `OPENROUTER_HOSTS` pins each OpenRouter model to one host, so add an entry for a new one); `conditions/` holds each condition's grounding, execution and invented-name check (C subclasses A, so it runs the same SQL path, and renders the frozen export with `semantic_layer_text`); `runner.py` retries on execution errors (3 attempts), scores, and writes `results/<run>/<model>/` plus a combined `summary.json`. A model that fails or runs out of quota is skipped, not fatal. All conditions share one prompt template: change it for all or none. `add_prefixes` declares the standard SPARQL prefixes a model left out (added 2026-12-11, so earlier condition B results are not comparable); saved queries are the model's own text. A gets only the `CREATE TABLE` statements, B the ontology without `#` comments, C the frozen export as text (about 4,100 input tokens against about 1,000 for A), E1 the schema followed by the YAML (about 5,100), E2 the YAML alone (about 4,100), D the schema followed by B's ontology text (about 3,300; built from `ontology_text()`, which B also uses).
- All services share the `kg-net` network; inside containers the Postgres host is `postgres`.

## Pitfalls already hit

- Load data into the default graph, and do not set `tdb2:unionDefaultGraph true` in `config.ttl`: it hides default-graph triples.
- rdflib's `Literal.n3()` triple-quotes multi-line strings, which is invalid N-Triples. `to_rdf.py` escapes strings with `json.dumps`.
- The `kaggle` package imports `six` without declaring it; keep it in `requirements.txt`.
- Postgres and pgAdmin passwords are set when their volume is first created. Editing `.env` later does not change them.
- Jena's `fn:days-from-duration` drops the minus sign of a negative duration; the gold queries apply the sign explicitly. Dividing a duration by `"P1D"` loses it too, which marks some correct condition B queries wrong on Q17 and Q18.
- Fuseki admin endpoints (`/$/**`) need basic auth (`admin` / `FUSEKI_ADMIN_PASSWORD`); data and query endpoints are open. `/olist-inf` is a read-only OWL Micro reasoning view of the same data.

## Data facts that affect gold queries

- Only 380 of the 842 closed deals have a seller present in `sellers` (and with orders).
- One deal has `won_date` before the lead's `first_contact_date`.
- An order can have several payments and several items: joining both multiplies money.
- Some zip prefixes used by customers or sellers have no geolocation record.
- `sellers` has 3,095 rows but the graph has 3,557 `Seller`s (it adds the 462 deal sellers with no sales), so an unfiltered seller count differs between SQL and SPARQL.

## Project rules from the spec

- **Freeze `questions.json` before running any condition**, so the question set isn't tuned to one approach. It holds 30–50 questions across simple, join, aggregation and multi-hop difficulty, each with a verified gold query computed once and stored with the question.
- SQL versus SPARQL difficulty is a known confounder. Account for it when interpreting results.
- Metrics: execution accuracy, valid query rate, hallucination rate (non-existent table, column, class or property), attempts to success, and cost and latency. Report overall and per difficulty level.
- Planned ontology constraints: each `Deal` has exactly one `Lead`, each `Result` has exactly one `Campaign`, `Lead` and `Seller` are disjoint, and `wonDate` is later than `firstContactDate` (SHACL in `ontology/shapes.ttl` or a SPARQL check).
- Check the Kaggle dataset licences before publishing derived data.

`docs/description.md` is the spec and `README.md` the operational guide. They overlap, so keep them consistent, and note that the README embeds a copy of `docker-compose.yml`, which can drift from the real file.
