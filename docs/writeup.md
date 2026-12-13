# Olist ontology benchmark: what we have achieved so far

Status on 2026-12-13, eleven days after the first commit (47 commits). Numbers come from the saved runs in `results/`.

## In short

- We built a working pipeline from two Kaggle datasets to a PostgreSQL database and an RDF knowledge graph (about 8.2 million triples in Fuseki), with a hand-written ontology on top.
- We wrote **two frozen question sets** (30 and 100 questions). Every question has a gold SQL query and a gold SPARQL query that return the same answer on the real data.
- We built a **benchmark harness** that gives an LLM each question under several grounding conditions, runs the query, and scores the answer. There are now six conditions (A to E2, see below).
- The **official small-model benchmark** (`slm-benchmark`: 100 questions, four models, conditions A, C, E1 and E2) is finished. Out of 400 answers per condition: **A 274, E1 275, C 250, E2 171**.
- So far **no ontology format has beaten the plain database schema**. The ontology as YAML next to the schema (E1) ties the schema alone (A). NVIDIA's generated layer (C) is lower. Asking for SPARQL (E2) is far lower than asking for SQL on the same ontology file, because small models often write SPARQL that does not run.

## The conditions

All conditions use the same models, questions, temperature 0 and prompt template. Only the grounding (and so the query language) changes.

| Condition | What the model is given | Answers in |
| --- | --- | --- |
| A | the raw PostgreSQL `CREATE TABLE` schema | SQL |
| B | our hand-built ontology (`ontology/olist.ttl`, Turtle) | SPARQL |
| C | the schema plus the semantic layer NVIDIA Auto Ontology generated from it (frozen export) | SQL |
| D | the schema plus our Turtle ontology | SQL |
| E1 | the schema plus our ontology written as YAML with `#` notes (`ontology/olist.yaml`) | SQL |
| E2 | the YAML ontology alone | SPARQL |

- **D** was added after seeing that A and B differ in query language as well as in grounding. It tells the language effect apart from the grounding effect.
- **E1 and E2** test whether writing the ontology as commented YAML helps. The YAML holds the same facts as `olist.ttl` (checked: the two give identical triples). Everything extra is in `#` notes: what a term means, units, the exact values in the data, and an `sql:` line naming the table and column of each term. The notes were written from the ontology, the ETL mapping and the data, not from the questions, and leave out the known data quirks that affect gold answers.
- **C** was generated with NVIDIA Auto Ontology run against our database, with its four models served through OpenRouter. It was compiled three times, with different results each time (the compilation is not repeatable). The third was kept, with one change to NVIDIA's term prompt so every term gets a description, and one join added by hand (`closed_deals.seller_id` to `sellers`) that the third compile had lost. It is frozen: `ontology/auto_ontology/FROZEN.md` says how, and a checksum makes the runner refuse an edited file. The YAML of E1 and E2 is frozen the same way (`ontology/SHA256SUMS`).

Prompt size per call (input tokens): A about 1,000; C 4,100; D 3,300; E1 5,100; E2 4,100.

## What was built

**Data pipeline** (`src/etl/`, about 340 lines of Python). Four steps: download both Kaggle datasets (122 MB of CSV), load them into PostgreSQL, convert the rows to RDF (1.2 GB of N-Triples), load the graph into Fuseki. Everything runs in Docker Compose (Postgres, Fuseki, pgAdmin, the app, and two job containers).

**Knowledge graph and ontology** (`ontology/olist.ttl`, 166 lines; `ontology/olist.yaml`, the same facts with notes). 16 classes, 17 object properties and 49 datatype properties. The graph links the marketing funnel (lead, closed deal, seller) to the e-commerce side (order item, order, customer, product, payments, reviews) and adds zip areas and geolocation points. A read-only reasoning view (`/olist-inf`) exists but has not been queried at this data size.

**Streamlit app** (`src/app/`), three pages:
- a graph explorer that walks the neighbourhood of any node;
- a benchmark questions page showing each question, its expected answer and both gold queries;
- a benchmark results page with charts per model and difficulty for every condition present in a run, question counts beside every bar (with a toggle), and each model's query for any question.

**Benchmark harness** (`src/benchmark/`, about 720 lines with the conditions). One OpenAI-format client for five providers (Gemini, Groq, DeepSeek, OpenAI, OpenRouter). It gives a model up to three attempts per question, feeding back the error message, and records tokens, seconds, whether the query ran, and whether it used names that do not exist. Runs can be resumed, and a model that runs out of quota is skipped instead of stopping the run. `scripts/run_slm_benchmark.sh` runs the official benchmark.

## The question sets

| Set | Questions | Levels | Frozen |
| --- | --- | --- | --- |
| `questions.json` | 30 | simple 8, join 7, aggregation 8, multi-hop 7 | 2026-12-10 |
| `questions_v2.json` | 100 | direct 10, join 30, aggregation 30, combined 30 | 2026-12-11 |

The second set was written because the first one proved easy. For all 130 questions the gold SQL and gold SPARQL were run against the real data and returned identical results. Both sets are frozen: they are not changed to suit model results.

## Runs and results

Accuracy is the share of questions whose result matches the gold answer.

### 1. First full run: 30 questions, five larger models (`20261210-134942`)

Conditions A and B only.

| Model | A | B |
| --- | --- | --- |
| deepseek-flash | 97% | 93% |
| gpt-6-luna | 93% | 97% |
| gpt-oss-120b | 80% | 87% |
| gpt-oss-20b | 83% | 67% |
| qwen3.8-27b | 77% | 80% |

Two scoring artefacts (not model mistakes) affected this run: a Fuseki bug that drops the minus sign of a negative date difference (Q17, Q18), and a correct month written as `2018-05` where the number 5 was expected (Q20). Without them the figures would be 100/100, 97/100, 83/87, 87/67 and 77/80 in the order above. Gemini produced nothing because its free quota was exhausted.

### 2. Harder set: 100 questions (`v2-20261211`)

Conditions A and B only. Only two models finished.

| Model | A | B | Queries that ran (A / B) | Tokens (A / B) |
| --- | --- | --- | --- | --- |
| deepseek-flash | 96% | 95% | 100% / 79% | 163k / 528k |
| gpt-6-luna | 93% | 93% | 100% / 85% | 106k / 386k |

Both models scored 100% on the direct questions and 90% or more at every other level, so the "harder" set is only slightly harder for them. The other models stopped at their free daily limits after 52 to 87 questions (gpt-oss-120b 84% / 79%, gpt-oss-20b 87% / 85%, qwen3.8-27b 77% / 75% on the questions they did answer) and Gemini answered one question. Those partial figures are not comparable with the finished ones.

### 3. Small models: 20 of the 100 questions, six conditions (`test-opensource-slm`)

The 20 questions are 2 direct, 6 join, 6 aggregation and 6 combined, chosen by position, not by results. Each model answered all 20 in every condition. Correct answers out of 20:

| Model | Size | A | B | C | D | E1 | E2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-oss-20b | 20B | 16 | 13 | 15 | 16 | 14 | 14 |
| Gemma 4 | 26B (4B active) | 14 | 14 | 13 | 14 | 15 | 13 |
| Ministral | 14B | 14 | 8 | 11 | 11 | 11 | 10 |
| Qwen3.5 | 9B | 14 | 9 | 14 | 11 | 13 | 11 |
| Qwen3 | 14B | 13 | 11 | 12 | 12 | 15 | 11 |
| Gemma 3 | 12B | 10 | 6 | 10 | 10 | 8 | 5 |
| Ministral | 8B | 10 | 7 | 10 | 8 | 10 | 3 |
| Llama 3.1 | 8B | 9 | 3 | 6 | 6 | 7 | 2 |
| Gemma 3 | 4B | 5 | 0 | 5 | 4 | 6 | 0 |
| Ministral | 3B | 4 | 1 | 2 | 4 | 4 | 0 |
| **All ten (of 200)** | | **109** | **72** | **98** | **96** | **103** | **69** |

Llama 3.2 3B has no results: its only host kept rate-limiting it.

This run was a trial to choose what to run on the 100 questions. A premise from the time proved wrong: condition C did not beat A (98 against 109). D, which gives the model SQL plus our Turtle ontology, scored 96, so the gap between B and D (72 against 96) is the language effect with the ontology held constant.

### 4. Official small-model benchmark: 100 questions, four models (`slm-benchmark`)

Conditions A, C, E1 and E2 (B and D were left out). The four models were chosen by the project owner from the trial's ten. Correct answers out of 100, finished 2026-12-13:

| Model | A (SQL) | C (NVIDIA layer, SQL) | E1 (YAML + schema, SQL) | E2 (YAML, SPARQL) |
| --- | --- | --- | --- | --- |
| gpt-oss-20b | 83 | 83 | 84 | 72 |
| Qwen3 14B | 81 | 70 | 79 | 55 |
| Ministral 14B | 66 | 56 | 71 | 32 |
| Gemma 3 12B | 44 | 41 | 41 | 12 |
| **All four (of 400)** | **274** | **250** | **275** | **171** |

By difficulty, correct answers across the four models (A / C / E1 / E2):

| Level | Answers per condition | A / C / E1 / E2 |
| --- | --- | --- |
| direct | 40 | 39 / 37 / 38 / 27 |
| join | 120 | 87 / 83 / 90 / 61 |
| aggregation | 120 | 89 / 82 / 94 / 54 |
| combined | 120 | 59 / 48 / 53 / 29 |

Other measures over the 400 answers per condition:

| | A | C | E1 | E2 |
| --- | --- | --- | --- | --- |
| Input tokens | 437k | 2.0M | 2.5M | 3.2M |
| Output tokens | 293k | 310k | 266k | 670k |
| Attempts used | 471 | 472 | 457 | 640 |
| Answers with an invented name | 22 | 21 | 21 | 9 |
| Queries that ran (valid answers), per model | 95 to 100 | 93 to 100 | 98 to 100 | 55 to 95 |

The runs came with many OpenRouter rate-limit (HTTP 429) responses that the runner waited out and retried; all 1,600 answers were saved. The run was stopped twice by the harness for low system memory and resumed (finished answers are kept), which does not change any answer.

## What the results say

1. **The ontology as YAML next to the schema ties the schema alone.** On 100 questions E1 scored 275 against A's 274, with 28 questions going each way. Per model it helped one (Ministral 14B, +5), was level on gpt-oss-20b (+1) and cost two (Qwen3 14B, -2; Gemma 3 12B, -3). The earlier 20-question suggestion that YAML helps (E1 103 against D's 96) is not confirmed: on 20 questions the same E1 was below A (103 against 109), and on 100 it is level with A. The "YAML helps" idea is not supported yet. We did not run D on the 100 questions, so we cannot compare YAML against Turtle there.
2. **NVIDIA's generated layer is slightly worse than the plain schema.** C scored 250 against 274 for A. It hurt Qwen3 14B (-11) and Ministral 14B (-10) and was level on gpt-oss-20b. C and E1 prompts are 4 to 5 times longer than A's.
3. **The query language is the big effect.** E1 and E2 use the same ontology file, but E2 (SPARQL) scored 171 against 275 for E1 (SQL). SQL was right where SPARQL was wrong 120 times, the reverse 16 times. For Gemma 3 12B only 55 of 100 SPARQL queries even ran, for Ministral 14B 72, Qwen3 14B 90 and gpt-oss-20b 95. The errors are mostly SPARQL syntax (a stray `AS`, `{`, `SELECT` or `CAST`) and timeouts. Part of this gap is the schema: E1 also sees the tables, E2 does not, and a SPARQL condition with the schema would make no sense. The 20-question trial separates the two (B 72, D 96, same ontology, with and without the schema, different language).
4. **SPARQL costs more.** E2 used 640 attempts against 457 to 472 for the SQL conditions, 670k output tokens against 266k to 310k, and took 9 to 31 seconds per answer against 3 to 22 in SQL.
5. **Combined questions are hard in every condition** (A 59 of 120, E1 53, C 48, E2 29), and join and aggregation questions are where E1 is above A, though by 3 and 5 answers out of 120, which is within noise.
6. **Size and model family matter more than grounding for small models.** The ranking gpt-oss-20b, Qwen3 14B, Ministral 14B, Gemma 3 12B holds in all four conditions. Within the 20-question trial, accuracy climbs with size inside a family (Ministral 3B, 8B, 14B scored 4, 10, 14 in SQL).
7. **Invented names.** Weak models invent table or column names in SQL (in the trial Llama 3.1 8B in 39% of its queries, Ministral 3B 33%, Gemma 3 4B 23%). In the official run invented names were rare for gpt-oss-20b and Qwen3 14B (0 to 1 answers per condition) and more common for Gemma 3 12B (9 to 13) and Ministral 14B (4 to 11). Invented ontology terms in SPARQL were rarer overall, but the two checks work differently (the database rejecting a name against comparing with the ontology's terms), so treat it as a hint.
8. **Reasoning models are slow.** Qwen3 14B took about 20 seconds per SQL answer and gpt-oss-20b 7 seconds (29 seconds on SPARQL); Gemma 3 12B and Ministral 14B took 3 to 7.

## Decisions made after seeing results

These affect how far results can be compared, so they are listed openly.

- **Missing SPARQL prefixes are added automatically** (`add_prefixes`). Small models often forgot the `PREFIX` lines. In a test on 20 saved queries that had failed for that reason, 10 then ran and 4 were correct. Runs 1 and 2 predate this change, so their SPARQL scores are not comparable with runs 3 and 4.
- **A reply length limit of 8,000 tokens** was set for OpenRouter models, after one Gemma 3 12B request kept going for over half an hour.
- **Empty replies are retried.** DeepSeek once returned an empty reply that crashed a run.
- **Each OpenRouter model is pinned to one host** at the fullest precision available. Qwen3.5 9B was moved to a second host after rate limits, and its first 19 answers were redone, so all 40 come from one host.
- **`gpt-6-luna` runs at its default temperature**, because it rejects temperature 0. All other models run at 0.
- From 2026-12-11 the benchmark covers only the eleven small open models in `models.json`.
- **Condition D** was added after the 20-question run showed A and B differ in language as well as grounding. **E1 and E2** were added after the trial, when the idea arose that a commented YAML ontology reads more naturally to a language model than Turtle.
- **The NVIDIA layer (C) was compiled three times and patched** (one prompt change, one hand-added join). The layer was then frozen. The three runs gave different layers, so a fourth might score differently.
- **B and D were left out of the 100-question benchmark** to save cost, so the language effect and the YAML-against-Turtle comparison come from the 20-question trial only.
- **The YAML file was frozen before the trial** (checksum in `ontology/SHA256SUMS`) and has not changed since.

## Limits

- In the trial, 20 questions per model means one question is 5 points. In the official run one question is 1 point per model, and differences of a few questions (A against E1, 274 against 275) are noise.
- Each model ran once. Nothing was repeated to measure run-to-run variation.
- Only four models, all small (12B to 20B). The result may not hold for larger models: in run 1 the larger models scored 77 to 97% in both conditions.
- SQL and SPARQL differ in difficulty for LLMs. The E2 against E1 comparison measures that, plus the missing schema, as much as the ontology format.
- The ontology was built by us and given to the model whole. A bigger or messier ontology could behave differently.
- The YAML notes were written by us after seeing the ontology and the data. The `sql:` notes tell E1 where each term lives, which a plain Turtle ontology does not, so E1 compares "ontology plus mapping notes", not format alone.
- Hosts differ in precision (for example Qwen3 14B ran at `fp8`, Ministral's precision is not published).
- The "marketing campaign" side is thin: Campaign, Channel and Result are in the spec but not in the graph, because the datasets hold no source data for them.

## Not done

- **B and D on the 100 questions**, which would give the language effect and the YAML-against-Turtle comparison at that size.
- **A fourth compilation of C**, to see how much the NVIDIA layer varies from run to run.
- **SHACL shapes** (`ontology/shapes.ttl`) and the planned ontology constraints.
- **The other seven small models on the 100 questions**, and Llama 3.2 3B.
- **Repeated runs** for confidence ranges.
- **Dataset licences** have not been checked, although small aggregates of the data are now public in the committed results.

## Open points to review

- **Q014 is ambiguous.** "How many sellers ... sold items to customers in each of the three states" wants one number, but most models returned a count per state. The larger models failed it too.
- **Q013** asks for "distinct people (unique customer IDs)". Several models answered 7 instead of 28, probably because they counted `customer_id`, which is one per order (not checked in detail).

Both questions are in the frozen set, so they are noted, not changed. A fair option is to report scores with and without them.

## Where things are

- Spec: `docs/description.md`. Operational guide: `README.md`. Working notes: `CLAUDE.md`.
- Questions: `src/benchmark/questions.json`, `questions_v2.json` and readable copies (`.md`).
- Ontology: `ontology/olist.ttl` (Turtle), `ontology/olist.yaml` (YAML with notes, frozen), `ontology/auto_ontology/` (NVIDIA's layer, frozen).
- Results: `results/20261210-134942`, `results/v2-20261211`, `results/test-opensource-slm`, `results/slm-benchmark`.
- Run script for the official benchmark: `scripts/run_slm_benchmark.sh`.
- App: http://localhost:8501 (graph explorer), `/questions`, `/benchmark`.
