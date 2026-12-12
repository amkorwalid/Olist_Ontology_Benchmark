# Olist Marketing Knowledge Graph and LLM Ontology Benchmark

## 1. Project Overview

This project builds a marketing campaign knowledge graph over the Olist Brazilian e-commerce data, using RDF and OWL for modelling and Apache Jena for storage and querying. It then uses that knowledge graph as the foundation for a benchmark that measures how well LLMs answer business questions under three grounding conditions:

1. **No ontology** – the LLM sees only the raw database schema.
2. **Hand-built ontology** – the LLM is grounded with the RDF/OWL ontology built in this project.
3. **Generated ontology** – the LLM is grounded with the semantic layer produced by NVIDIA Auto Ontology.

The comparison is made on **results, not artefacts**: every generated query is executed against the same data, and its answer is scored against a gold answer.

## 2. Goals

- Learn ontology engineering in practice with RDF, OWL, SPARQL and Apache Jena.
- Build a working knowledge graph that joins marketing funnel data with e-commerce orders.
- Design a fair, reproducible benchmark of LLM query generation.
- Produce a portfolio piece that demonstrates data engineering, semantic modelling and AI evaluation skills.

## 3. Datasets

**Brazilian E-Commerce Public Dataset by Olist** (Kaggle: olistbr/brazilian-ecommerce). About 100k orders from 2016 to 2018, with customers, sellers, products, order items, payments, reviews and geolocation.

**Marketing Funnel by Olist** (Kaggle: olistbr/marketing-funnel-olist). About 8k marketing qualified leads (MQLs) and the closed deals derived from them. Two files: `olist_marketing_qualified_leads_dataset.csv` and `olist_closed_deals_dataset.csv`.

**Join path:** leads → closed deals (via `mql_id`) → sellers (via `seller_id`) → order items → orders → customers and products.

**Licence note:** check the licence on each Kaggle page before publishing derived data or results.

## 4. Architecture

The project runs locally first, with an optional cloud phase later.

**Local stack**

- Python for ETL, CSV-to-RDF conversion (rdflib) and the benchmark harness.
- Apache Jena Fuseki as the triple store and SPARQL endpoint.
- PostgreSQL holding a relational copy of the Olist data, used for the no-ontology condition and by NVIDIA Auto Ontology.
- NVIDIA Auto Ontology, run locally against PostgreSQL to generate its semantic layer.
- An LLM accessed through an API, with model, temperature and prompt template fixed across conditions.
- A small web front end (for example Streamlit) over the Fuseki endpoint for the portfolio demo.

**Optional cloud phase:** move ETL to Databricks or Microsoft Fabric, and run many models in parallel.

## 5. Ontology Design

**Core classes**

- `Lead` – a marketing qualified lead (a seller who requested contact).
- `Campaign` / `LeadOrigin` – the acquisition source, such as organic search, paid search or social.
- `Channel` – the marketing channel used.
- `LandingPage` – the page through which the lead arrived.
- `Deal` – a closed deal converting a lead into a seller.
- `Seller`, `Customer`, `Product`, `ProductCategory`, `Order`, `OrderItem`, `Review`.
- `BusinessSegment` and `BusinessType` – descriptive attributes of the seller.
- `Result` – a measured outcome such as conversion, revenue or time to close.
- `Payment` – one payment record of an order (type, instalments, value).
- `ZipArea` and `GeoPoint` – a zip code prefix, and the coordinate records inside it.

**Key object properties**

- `hasOrigin` (Lead → LeadOrigin)
- `arrivedVia` (Lead → LandingPage)
- `convertedTo` (Lead → Deal)
- `producesSeller` (Deal → Seller)
- `sells` (Seller → Product)
- `belongsToCategory` (Product → ProductCategory)
- `placedBy` (Order → Customer)
- `containsItem` (Order → OrderItem)
- `hasReview` (Order → Review)
- `measuredBy` (Campaign → Result)
- `hasPayment` (Order → Payment)
- `locatedIn` (Customer or Seller → ZipArea)
- `inZipArea` (GeoPoint → ZipArea)

**Key data properties:** `firstContactDate`, `wonDate`, `declaredMonthlyRevenue`, `price`, `freightValue`, `reviewScore`, `orderStatus`.

**OWL constraints (examples)**

- Every `Deal` is derived from exactly one `Lead`.
- Every `Result` belongs to exactly one `Campaign`.
- `wonDate` must be later than `firstContactDate` (checked with SHACL or a SPARQL validation query).
- `Lead` and `Seller` are disjoint classes.

## 6. Knowledge Graph Build

1. Download both Olist datasets and load them into PostgreSQL.
2. Clean and normalise: parse dates, deduplicate, translate product category names with the provided translation table.
3. Write the ontology (TBox) in Turtle, or design it in Protégé and export it.
4. Map CSV rows to RDF instances (ABox) with Python and rdflib, using stable URIs such as `ex:lead/{mql_id}`.
5. Load the ontology and instances into Apache Jena Fuseki (TDB2 dataset).
6. Enable OWL reasoning in Jena for inferred types and relationships.
7. Validate with SHACL shapes or SPARQL checks.

## 7. Benchmark Design

**Question set:** 30 to 50 natural language business questions with gold answers, across difficulty levels:

- *Simple:* "How many leads came from paid search?"
- *Join:* "Which lead origin produced the most closed deals?"
- *Aggregation:* "What is the average time to close a deal by business segment?"
- *Multi-hop:* "What is the total revenue from orders sold by sellers acquired through social media?"

Gold answers are computed once with hand-written, verified queries and stored with the questions.

| Condition | Grounding given to the LLM | Query language |
| --- | --- | --- |
| A. No ontology | Raw PostgreSQL schema | SQL |
| B. Hand-built ontology | RDF/OWL ontology | SPARQL |
| C. NVIDIA Auto Ontology | Generated semantic layer | SQL |
| D. Hand-built ontology + schema | The ontology of B together with the schema of A (added later, to separate the effect of the query language from the effect of the grounding) | SQL |
| E1. YAML ontology + schema | The same ontology written as YAML with explanatory notes, with the schema of A (added later, to test the writing style) | SQL |
| E2. YAML ontology | The YAML ontology of E1 alone | SPARQL |

**Controls:** same LLM, temperature 0, same prompt template structure, same question set, same underlying data. Models that accept only their default temperature (`gpt-6-luna`) run at it, and the results say so.

**Execution:** each generated query runs on its engine (PostgreSQL or Fuseki), and the result is compared with the gold answer.

## 8. Metrics

- **Execution accuracy** – share of questions whose result matches the gold answer.
- **Valid query rate** – share of queries that run without error.
- **Hallucination rate** – share of queries referencing a table, column, class or property that does not exist.
- **Attempts to success** – retries needed when error feedback is allowed.
- **Cost and latency** – tokens and time per question.

Results are reported overall and per difficulty level.

## 9. Project Plan

1. **Phase 1 – Data and ontology:** load data, design the ontology, build the knowledge graph in Jena.
2. **Phase 2 – Queries and demo:** write analytic SPARQL queries and a small front end.
3. **Phase 3 – NVIDIA Auto Ontology:** install it, run it on PostgreSQL, review its output.
4. **Phase 4 – Benchmark:** write the question set and gold answers, build the harness, run the three conditions.
5. **Phase 5 – Analysis and write-up:** compare results, analyse errors, publish.
6. **Phase 6 (optional) – Cloud:** port ETL to Databricks or Fabric, test several LLMs.

## 10. Deliverables

- GitHub repository with ETL code, ontology files, SHACL shapes and the benchmark harness.
- Ontology diagram and data mapping documentation.
- Results tables and charts for the three conditions.
- A short demo app over the SPARQL endpoint.
- A blog post or report explaining the findings.

## 11. Risks and Notes

- SQL and SPARQL differ in difficulty for LLMs; treat this as a confounder when interpreting results.
- Fix the question set before running any condition, so it isn't tuned to one approach.
- Check NVIDIA Auto Ontology's README for its output format and supported databases before Phase 3.
- Respect dataset licences when publishing data or results.

## Sources

- [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- [Marketing Funnel by Olist](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist)
- [NVIDIA Auto Ontology on GitHub](https://github.com/NVIDIA/auto-ontology)
- [NVIDIA Auto Ontology evaluation toolkit](https://github.com/NVIDIA/auto-ontology-eval)
