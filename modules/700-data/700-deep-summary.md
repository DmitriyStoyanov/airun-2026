---
type: module-summary
module: 700-data
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-07-12
---

# Module 700 — Data · Deep summary

## In a nutshell

The L2 data specialist asks an AI tool to draft SQL, a schema, or a quality check — real individual velocity, but no data product the business can rely on. This Deep track is for the specialists who build data as their primary product (data engineers, analytics engineers, data analysts, ML engineers, data scientists, BI developers). The durable anchor: **a data product is governed when any consumer can trace any number back to its source, and a breaking change reaches them before it lands — not after; AI drafts every artefact, but the human still owns the business rule, the data classification, and the source-of-truth call.** It sits at the intersection of every other role — Product and Quality (modules 200, 600) hand you business questions and source schemas; you hand back a governed bronze → silver → gold product. Ten data-delivery disciplines, taught in EPAM ADLC (Analytics Development Life Cycle) phase order on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Data specialists: data engineers, analytics engineers, data analysts, ML engineers, data scientists, and BI developers.
- **What the role does (plain verbs).** Profiles and models the data; specifies the STTM and metric definitions before building; builds the bronze → silver → gold pipeline with validation at ingress; designs schemas and publishes an ODCS contract; runs six-dimension data-quality rules with auto-ticketing; documents lineage and governs schema change; serves the metric through a dashboard or API.
- **Where it sits.** At the intersection of every role. You receive business questions, metric definitions, and source schemas from upstream; you hand back versioned datasets, served metrics, an ODCS contract, six-dimension DQ, and lineage that traces every number to its source — Infrastructure deploys it, Delivery reports against it.
- **What you do not own.** The business definition of a metric (PROD/BA owns what "revenue" means; you implement it), data classification and retention as legal calls (compliance owns the judgement; you enforce it), and the platform cost budget (Architecture owns the constraint; you build within it).
- **The L2 → L3 shift.** From "accept the SQL when it runs" to owning the governed product — a spec the agent builds against, a contract published to consumers, DQ that fires before bad data reaches a decision, and lineage that lets anyone trace a number back to its source.

## Why this matters for you

Individual velocity — an AI that drafts SQL on request — is not the same as a data product the business can trust, hand off, and audit. Every discipline in this track exists because something specific breaks when it is absent: the design is committed before the data is profiled, "revenue" ships as a name with no formula, a breaking change deploys with no deprecation window, a zero-row load is persisted as valid data, the dashboard serves wrong numbers off stale silver. The Deep theory is the playbook that prevents each of those breaks before it reaches a business decision.

![AI drafting SQL on request versus the governed data product, compared across ground truth, metric definition, schema, ingestion, quality, and lineage.](diagrams/deep-summary-drafts-vs-product.svg)

## Topic recap

The track runs ten data-delivery disciplines in EPAM ADLC phase order, grouped into three depth layers — here is each in brief.

- **Data analysis and modeling (7.1).** Exploratory analysis establishes ground truth before any design commitment — AI compresses profiling (null distributions, outliers, cardinality), but the call on "quality issue versus legitimate business event" stays human. Covers conceptual → logical → physical modeling and volume/growth estimation, since every partition, storage, and cost decision depends on projected row counts.
- **Data product and report specification (7.2).** The STTM (source-to-target mapping) and metric spec name each definition exactly once — for every target column, the source, transformation, business rule, and type. A metric is a formula, grain, cadence, and owner, not a name ("revenue" is not a specification). Also covers fact/dimension grain, wireframe and access-control specs, and compliance flags — all before any SQL is written.
- **Ingestion and acquisition (7.5).** Choose batch, micro-batch, or streaming from the consumer's freshness requirement, not technology preference. Every ingestion job validates at ingress — schema, volume (a zero-row load is a broken source, not valid data), freshness — and routes failures to a dead-letter rather than silently dropping them. Covers retry with backoff, checkpoint/replay, and connector patterns.
- **Schema, naming standards, and contracts (7.4).** Physical schema (star schema, partitioning, clustering) plus enforced naming conventions, and the additive-vs-breaking change classification that decides whether a deprecation window is needed. The ODCS (Open Data Contract Standard) YAML is the machine-readable contract a consumer's pipeline depends on and `datacontract lint` enforces on every run — AI drafts it; the human verifies the business rule.
- **Transformation and engineering (7.6).** AI generates transformation SQL fast, and the failure mode is a plausible rule that is not the real one — every transformation is verified against 3–5 manually calculated rows. Covers cleaning patterns (null/dedup/cast/standardize), SCD Type 2 for dimension history, and idempotency: the same result on the first and tenth run, with the `NOT EXISTS` guard keyed on the natural key, never the surrogate.
- **Scheduling and orchestration (7.7).** Model the pipeline as a DAG so failure propagation is visible — if silver fails, gold does not run and the dashboard shows a stale-data warning rather than serving wrong numbers. Use a dedicated orchestrator (Airflow, Dagster, Prefect) over cron, with checkpoint restart and partial reprocessing, and track the three runtime health metrics — duration, row count, error rate — that catch most failures before consumers notice.
- **Adoption and exploration (7.3).** A data product nobody uses is waste — instrument consumption (query counts, active users) against an explicit 90-day adoption threshold, and stand up a formal consumer feedback channel. Schedule quarterly re-profiling (re-run the ADLC Learn phase) to catch schema drift and changing requirements before they break the product.
- **Report and conversational BI (7.8).** The report lifecycle runs requirement → metric spec → model → prototype → review → deploy; skipping the metric spec and building straight from raw data is the common failure. Covers Power BI (the semantic model and DAX measures, where each metric lives exactly once) and conversational BI, which needs clean, documented gold tables — a DAX measure with the wrong denominator is caught the same way as any AI formula, against 3–5 manual rows.
- **Data quality and validation (7.9).** DQ across six dimensions — accuracy, completeness, consistency, uniqueness, timeliness, validity — wired rule → check → monitor → alert, with auto-ticketing that names the rule, expected vs actual, row count, and blast radius. Structural checks alone create false confidence (a zero-amount completed order passes every null-and-range check), so a second pass with the domain owner encodes the business rules. Includes the three-cause RCA runbook.
- **Lineage and governance (7.10).** Lineage is an enforced system auto-generated from pipeline code on every run, not a README map written once — it turns a 4-hour breaking-change RCA into 15 minutes. The schema-change runbook runs one five-step workflow for incoming and detected changes (identify consumers from lineage → classify → deprecation branch → deploy new alongside old → retire old), and every gold table publishes catalog metadata and a plain-language end-user doc.

![The ten data-delivery disciplines on the Intermediate → Advanced → Expert depth ladder, each layer mapped to its EPAM ADLC phases and the named artefacts it produces.](diagrams/deep-summary-depth-ladder.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| **ADLC** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#analytics-development-lifecycle-adlc`) | EPAM's Analytics Development Life Cycle — the eight-phase data-delivery lifecycle this track maps to. |
| **Medallion architecture** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#medallion-architecture`) | The three-layer pipeline pattern: raw landing → cleaned → business-ready tables. |
| **STTM** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#sttm-source-to-target-mapping`) | Source-to-target mapping — the per-column spec of source, transformation, business rule, and type. |
| **ODCS** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#odcs-open-data-contract-standard`) | Open Data Contract Standard — a machine-readable YAML contract validated on every pipeline run. |
| **SCD Type 2** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#scd-type-2-slowly-changing-dimension`) | Slowly Changing Dimension Type 2 — preserves history with `valid_from` / `valid_to` / `is_current`. |
| **DAX** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#dax-data-analysis-expressions`) | Power BI's formula language; a measure defines a metric once for every visual that references it. |
| **Semantic model** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#semantic-model`) | The relationships-and-measures layer a Power BI report sits on over gold tables. |
| Grain | The level of detail one fact row represents (e.g. one order line). |
| DAG | Directed acyclic graph — pipeline jobs as nodes, dependencies as edges. |
| Dead-letter | The quarantine location an ingestion job routes records that fail ingress validation. |
| Idempotency | A transformation that yields the same result run once or ten times. |
| Blast radius | The set of downstream consumers a DQ failure or schema change affects. |

## Key takeaways

1. Profile before you design — a design committed before the data is profiled inherits every anomaly the engineer never saw; AI compresses profiling but not the "quality issue versus business event" call.
2. A metric is a formula, a grain, a cadence, and an owner — never a name; write each definition once in the STTM/spec, and every report, DAX measure, and conversational-BI answer inherits what you wrote there.
3. Verify AI SQL against the business rule, not the compiler — syntactically correct SQL that implements the wrong rule is the dominant data failure AI amplifies; 3–5 manually traced rows catch most formula errors, five catch grain errors.
4. Fail loudly — a zero-row load is a broken source, and an idempotent transformation yields the same row count on the first and tenth run; validation at ingress and idempotency testing keep wrong data from persisting silently.
5. A contract holds across organisational boundaries where a schema only describes one table — an ODCS YAML validated every run turns a breaking change into a classified, routed notification; the breaking-change call itself stays human.
6. Structural DQ checks create false confidence on their own — a zero-amount completed order passes every null-and-range check; encode the business rules as a second, independently testable layer with the domain owner.
7. Lineage is an enforced system, not a diagram — auto-generate it from pipeline code on every run and let the change runbook read from it; the four irreducible human calls (business rule, data classification, breaking-change approval, source-of-truth) sign off by name and date.
