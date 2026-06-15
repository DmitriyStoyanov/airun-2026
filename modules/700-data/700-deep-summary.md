---
type: module-summary
module: 700-data
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600]
time_minutes: 180
last_reviewed: 2026-06-15
---

## What this Deep track is about

The L2 data specialist asks AI to draft a SQL query, a schema, or a quality check and accepts it when it runs. That produces individual velocity but not a data product the business can rely on. This track teaches the L3 standard: treat the whole data-delivery lifecycle as a system — exploratory analysis that establishes ground truth before any design, specifications that name the mapping and metric exactly once, contracts that hold across organisational boundaries, ingestion and transformation that fail loudly, and lineage that lets any consumer trace any number to its source. The durable anchor: **a data product is governed when any consumer can trace any number back to its source, and a breaking change reaches them before it lands — not after.** The track is for the data specialists in `role_focus`: data engineers, analytics engineers, ML engineers, data scientists, and BI developers. It is taught as ten disciplines in EPAM ADLC phase order, grouped into three depth layers (Intermediate → Advanced → Expert).

## What you'll learn

- Generate an EDA report and a conceptual → logical → physical model, flagging anomalies and volume projections before any design commitment.
- Write a source-to-target mapping and a metric specification — formula, grain, cadence, owner, access tiers, compliance flags — another role can build and consume from.
- Build an ingestion job with ingress validation, retry, dead-letter, and checkpoint/replay, choosing batch/micro-batch/streaming from the consumer's freshness need.
- Author an ODCS data contract and a versioned schema, classifying any change as additive or breaking.
- Implement a verified SCD Type 2 transformation with idempotent execution, checked against 3–5 manually calculated examples.
- Compose an orchestrated DAG with dependency enforcement, failure propagation, and the three runtime health metrics that catch most failures.
- Deploy a six-dimension DQ suite that encodes business rules as a separate testable layer, with rule → check → monitor → auto-ticket.
- Produce an auto-generated lineage diagram and a schema-change runbook that routes a breaking change through a deprecation window, and ship the full governed data product pack.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| EDA | Exploratory data analysis that establishes ground truth about a dataset before design — nulls, cardinality, outliers, type mismatches. |
| Conceptual → logical → physical modeling | Name business entities → add attributes and types → translate to platform DDL (partition keys, clustering). |
| [STTM](modules/000-glossary.md#sttm-source-to-target-mapping) | Row-per-target-column spec: source column(s), transformation, business rule, and type — the build-to-consume contract. |
| Metric spec / grain | A metric is a formula, grain, cadence, and owner — not a name; the grain is the event you count or sum. |
| [PRD](modules/000-glossary.md#prd) | The product requirements document for a data product — STTM, KPIs, access control, retention. |
| [ODCS contract](modules/000-glossary.md#odcs-open-data-contract-standard) | Machine-readable YAML data contract (dataset, owner, quality, SLA, schema) validated on every run by the Data Contract CLI. |
| Additive vs. breaking change | Additive (nullable column, new table) deploys freely; breaking (drop/rename/retype) needs a deprecation window and consumer notice. |
| Ingestion patterns | Batch, micro-batch, or streaming — chosen by the consumer's freshness requirement, not technology preference. |
| Ingress validation / dead-letter / checkpoint | Validate before persisting (a zero-row load is a broken source); route bad records to quarantine; resume from the last processed offset. |
| [SCD Type 2](modules/000-glossary.md#scd-type-2-slowly-changing-dimension) | Preserve dimension history with `valid_from`/`valid_to`/`is_current` instead of overwriting; a correct load is idempotent. |
| Idempotency | A transformation that produces the same result run once or ten times — tested by running twice and comparing row counts. |
| Star schema / DAG | Fact + dimension tables for analytical queries; a directed acyclic graph that makes failure propagation visible. |
| Six DQ dimensions | Accuracy, completeness, consistency, uniqueness, timeliness, validity. |
| [Semantic model](modules/000-glossary.md#semantic-model) / [DAX](modules/000-glossary.md#dax-data-analysis-expressions) | The relationships-and-measures layer over gold tables; DAX is where a metric's formula becomes the single source every Power BI visual references. |
| Lineage / blast radius / schema-change runbook | Auto-generated source-to-consumer map; the set of downstream consumers a change affects; the five-step workflow for routing a breaking change. |

## Core claims

1. Profile before you design — a design committed before the data is profiled inherits every anomaly the engineer never saw; AI compresses profiling, but "quality issue vs. legitimate business event" stays human.
2. A metric is a formula, a grain, a cadence, and an owner; the STTM and metric spec are where each definition lives exactly once, and every downstream report and DAX measure inherits whatever you wrote there.
3. A data contract holds across organisational boundaries where a schema only describes one table — an ODCS YAML validated on every run turns a breaking change from a silent surprise into a classified, routed notification, with the breaking-change call human-owned.
4. Verify AI SQL against business rules, not the compiler — three to five manually traced rows catch most formula errors; a Nordstar weekly-sales metric error ran 11 weeks before catch, at €400k in under-reported revenue.
5. Structural DQ checks create false confidence on their own — a zero-amount completed order passes every null-and-range check, so a second pass with the domain owner encodes the business rules AI cannot infer.
6. Lineage is an enforced system auto-generated from pipeline code on every run, not a diagram written once — with enforced lineage, breaking-change RCA drops from 2–4 hours per incident to 15 minutes.
