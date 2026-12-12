# Frozen semantic layer for condition C

Frozen on 2026-12-12. Condition C of the benchmark reads `olist.auto_ontology.yaml` and nothing else from here.
Do not recompile or edit it to suit model results; `SHA256SUMS` records the files and condition C refuses to run if the
native file no longer matches. To use a different semantic layer, make a new folder and a new condition.

How it was made (NVIDIA Auto Ontology, https://github.com/NVIDIA/auto-ontology, commit `70706112b7b5fee7df449798a913c152c63307eb`):

1. Source: the `olist` schema of our PostgreSQL (11 tables, 70 columns), read through a read-only role.
2. Models, all through OpenRouter: `nvidia/nemotron-3.5-lightning` (reasoning and non-reasoning),
   `nvidia/nemotron-3.5-embed-1b`, `nvidia/nemotron-3.5-rerank-8b`. OpenRouter chose the host for each call.
3. Semantic compilation with the defaults, plus one change to NVIDIA's code: the term prompt did not ask for a
   description, so five terms had none. `term_extractor.patch` adds one rule asking for it. Compiled three times; the
   result differs from run to run, so this third run is the one that was kept.
4. One join added by hand: `closed_deals.seller_id -> sellers.seller_id`. The database declares no foreign key there
   (462 of 842 deal sellers have no row in `sellers`), and the compiler found the link in two runs but not in the third.
   It is marked in the file (`method: null`, with a rationale). All other links are the 7 foreign keys the database declares.
5. Exported with the tool's own export (`POST /api/model/export`), as native YAML and as Apache Ossie YAML.

What is in it: 11 terms with generated definitions, 63 column descriptions attached to terms, no synonyms (the tool reads
them only from table comments, and our database has none), no SQL metrics (that step is off by default), 8 semantic links.
