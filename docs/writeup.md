# Olist ontology benchmark: what we have achieved so far

Status on 2026-12-11, nine days after the first commit (41 commits). Numbers come from the saved runs in `results/`.

## In short

- We built a working pipeline from two Kaggle datasets to a PostgreSQL database and an RDF knowledge graph (about 8.2 million triples in Fuseki), with a hand-written ontology on top.
- We wrote **two frozen question sets** (30 and 100 questions). Every question has a gold SQL query and a gold SPARQL query that return the same answer on the real data.
- We built a **benchmark harness** that asks an LLM each question twice, once with the raw database schema (condition A, SQL) and once with the ontology (condition B, SPARQL), runs the query, and scores the answer.
- We ran **15 models** through it (Gemini answered only one question). Strong models reach 93 to 97% in both conditions. Small models (3B to 26B) reach 55% with SQL and 36% with SPARQL.
- So far the hand-built ontology **has not given a consistent accuracy advantage**. Condition C (NVIDIA Auto Ontology) is not built, so the original three-way comparison is not done yet.

## What was built

**Data pipeline** (`src/etl/`, about 340 lines of Python). Four steps: download both Kaggle datasets (122 MB of CSV), load them into PostgreSQL, convert the rows to RDF (1.2 GB of N-Triples), load the graph into Fuseki. Everything runs in Docker Compose (Postgres, Fuseki, pgAdmin, the app, and two job containers).

**Knowledge graph and ontology** (`ontology/olist.ttl`, 166 lines). 16 classes, 17 object properties and 49 datatype properties. The graph links the marketing funnel (lead, closed deal, seller) to the e-commerce side (order item, order, customer, product, payments, reviews) and adds zip areas and geolocation points. A read-only reasoning view (`/olist-inf`) exists but has not been queried at this data size.

**Streamlit app** (`src/app/`), three pages:
- a graph explorer that walks the neighbourhood of any node;
- a benchmark questions page showing each question, its expected answer and both gold queries;
- a benchmark results page with charts per model and difficulty, question counts beside every bar (with a toggle), and each model's query for any question.

**Benchmark harness** (`src/benchmark/`, about 430 lines). One OpenAI-format client for five providers (Gemini, Groq, DeepSeek, OpenAI, OpenRouter). It gives a model up to three attempts per question, feeding back the error message, and records tokens, seconds, whether the query ran, and whether it used names that do not exist. Runs can be resumed, and a model that runs out of quota is skipped instead of stopping the run.

## The question sets

| Set | Questions | Levels | Frozen |
| --- | --- | --- | --- |
| `questions.json` | 30 | simple 8, join 7, aggregation 8, multi-hop 7 | 2026-12-10 |
| `questions_v2.json` | 100 | direct 10, join 30, aggregation 30, combined 30 | 2026-12-11 |

The second set was written because the first one proved easy. For all 130 questions the gold SQL and gold SPARQL were run against the real data and returned identical results. Both sets are frozen: they are not changed to suit model results.

## Runs and results

Accuracy is the share of questions whose result matches the gold answer. A = raw schema with SQL, B = ontology with SPARQL.

### 1. First full run: 30 questions, five larger models (`20261210-134942`)

| Model | A | B |
| --- | --- | --- |
| deepseek-flash | 97% | 93% |
| gpt-6-luna | 93% | 97% |
| gpt-oss-120b | 80% | 87% |
| gpt-oss-20b | 83% | 67% |
| qwen3.8-27b | 77% | 80% |

Two scoring artefacts (not model mistakes) affected this run: a Fuseki bug that drops the minus sign of a negative date difference (Q17, Q18), and a correct month written as `2018-05` where the number 5 was expected (Q20). Without them the figures would be 100/100, 97/100, 83/87, 87/67 and 77/80 in the order above. Gemini produced nothing because its free quota was exhausted.

### 2. Harder set: 100 questions (`v2-20261211`)

Only two models finished.

| Model | A | B | Queries that ran (A / B) | Tokens (A / B) |
| --- | --- | --- | --- | --- |
| deepseek-flash | 96% | 95% | 100% / 79% | 163k / 528k |
| gpt-6-luna | 93% | 93% | 100% / 85% | 106k / 386k |

Both models scored 100% on the direct questions and 90% or more at every other level, so the "harder" set is only slightly harder for them. The other models stopped at their free daily limits after 52 to 87 questions (gpt-oss-120b 84% / 79%, gpt-oss-20b 87% / 85%, qwen3.8-27b 77% / 75% on the questions they did answer) and Gemini answered one question. Those partial figures are not comparable with the finished ones.

### 3. Small models: 20 of the 100 questions (`test-opensource-slm`)

The 20 questions are 2 direct, 6 join, 6 aggregation and 6 combined, chosen by position, not by results. Each model answered all 20 in both conditions.

| Model | Size | A (SQL) | B (SPARQL) | SPARQL queries that ran |
| --- | --- | --- | --- | --- |
| gpt-oss-20b | 20B | 16 | 13 | 83% |
| Gemma 4 | 26B (4B active) | 14 | 14 | 80% |
| Ministral | 14B | 14 | 8 | 47% |
| Qwen3.5 | 9B | 14 | 9 | 48% |
| Qwen3 | 14B | 13 | 11 | 80% |
| Gemma 3 | 12B | 10 | 6 | 25% |
| Ministral | 8B | 10 | 7 | 23% |
| Llama 3.1 | 8B | 9 | 3 | 24% |
| Gemma 3 | 4B | 5 | 0 | 8% |
| Ministral | 3B | 4 | 1 | 15% |
| **All ten** | | **109 of 200 (55%)** | **72 of 200 (36%)** | |

Llama 3.2 3B has no results: its only host kept rate-limiting it.

## What the results say

1. **No consistent accuracy gain from the ontology.** In the 30-question run condition B was ahead for three models and behind for two. On the harder set the two finished models were level. For the small models SQL won or tied for every model.
2. **SPARQL costs more.** For the finished models it used 3.2 to 3.6 times the tokens of SQL, and 15 to 21% of its queries failed to run at least once, against none in SQL.
3. **Size matters more than grounding for small models.** Within one family accuracy climbs with size: Ministral 3B, 8B, 14B scored 4, 10, 14 in SQL and 1, 7, 8 in SPARQL; Gemma 3 4B, 12B and Gemma 4 26B scored 5, 10, 14 and 0, 6, 14. Below about 14B most SPARQL queries do not run at all.
4. **Invented names.** Weak models invent table or column names in SQL (Llama 3.1 8B in 39% of its queries, Ministral 3B 33%, Gemma 3 4B 23%). Invented ontology terms in SPARQL were rarer overall: 5% of queries against 15% in SQL. This is the one place the ontology looks helpful, but the two checks work differently (the database rejecting a name, against comparing with the ontology's terms), so treat it as a hint.
5. **Reasoning models are slow.** The Qwen models took 29 to 44 seconds per answer, the others 2 to 6 seconds (gpt-oss-20b took 32 seconds on SPARQL).

## Decisions made after seeing results

These affect how far results can be compared, so they are listed openly.

- **Missing SPARQL prefixes are added automatically** (`add_prefixes`). Small models often forgot the `PREFIX` lines. In a test on 20 saved queries that had failed for that reason, 10 then ran and 4 were correct. Runs 1 and 2 predate this change, so their SPARQL scores are not comparable with run 3.
- **A reply length limit of 8,000 tokens** was set for OpenRouter models, after one Gemma 3 12B request kept going for over half an hour.
- **Empty replies are retried.** DeepSeek once returned an empty reply that crashed a run.
- **Each OpenRouter model is pinned to one host** at the fullest precision available. Qwen3.5 9B was moved to a second host after rate limits, and its first 19 answers were redone, so all 40 come from one host.
- **`gpt-6-luna` runs at its default temperature**, because it rejects temperature 0. All other models run at 0.
- From now on the benchmark covers only the eleven small open models in `models.json`.

## Limits

- 20 questions per small model means one question is 5 points. Differences of one or two questions are noise.
- Each model ran once. Nothing was repeated to measure run-to-run variation.
- SQL and SPARQL differ in difficulty for LLMs. The comparison measures that as much as it measures the ontology.
- The ontology was built by us and given to the model whole. A bigger or messier ontology could behave differently.
- Hosts differ in precision (for example Qwen3 14B ran at `fp8`, Ministral's precision is not published).
- The "marketing campaign" side is thin: Campaign, Channel and Result are in the spec but not in the graph, because the datasets hold no source data for them.

## Not done

- **Condition C** (NVIDIA Auto Ontology), so the three-way comparison from the spec is still open.
- **SHACL shapes** (`ontology/shapes.ttl`) and the planned ontology constraints.
- The **100-question set on the small models** (only 20 questions so far, which cost about $0.29 on OpenRouter in total), and Llama 3.2 3B.
- **Repeated runs** for confidence ranges.
- **Dataset licences** have not been checked, although small aggregates of the data are now public in the committed results.

## Open points to review

- **Q014 is ambiguous.** "How many sellers ... sold items to customers in each of the three states" wants one number, but most models returned a count per state. The larger models failed it too.
- **Q013** asks for "distinct people (unique customer IDs)". Several models answered 7 instead of 28, probably because they counted `customer_id`, which is one per order (not checked in detail).

Both questions are in the frozen set, so they are noted, not changed. A fair option is to report scores with and without them.

## Where things are

- Spec: `docs/description.md`. Operational guide: `README.md`. Working notes: `CLAUDE.md`.
- Questions: `src/benchmark/questions.json`, `questions_v2.json` and readable copies (`.md`).
- Results: `results/20261210-134942`, `results/v2-20261211`, `results/test-opensource-slm`.
- App: http://localhost:8501 (graph explorer), `/questions`, `/benchmark`.
