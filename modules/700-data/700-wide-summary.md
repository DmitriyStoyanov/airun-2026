---
type: module-summary
module: 700-data
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600]
time_minutes: 45
last_reviewed: 2026-06-15
---

## What this Wide track is about

This is the one module in the course where you look at data delivery from the inside instead of consuming it. Everywhere else, data is a dashboard you read or a metric you trust; here you learn what it takes to build that dashboard and judge whether the number behind it is trustworthy. The durable anchor: **a data product is a trustworthy answer someone can act on and trace back to its source — not the pipeline that produced it.** AI drafts the pipeline fast, but a human still owns what the numbers mean. This track is for every role on a delivery team — including teams with no dedicated data specialist who must cover the role with AI.

## What you'll learn

- Build a bronze → silver → gold pipeline with data-quality checks and a served business metric, directing AI from the first keystroke.
- Hand the whole pipeline pattern to a coding agent on a fresh dataset, then name exactly where the agent saved time and where it went wrong.
- Describe the medallion architecture and state why three layers diagnose a bad metric better than one.
- List the six components of a data product and identify when a deliverable is a liability rather than an asset.
- Name the eight EPAM ADLC phases and say where AI accelerates each and where a human gate sits.
- Distinguish what AI drafts well from the six decisions a human must own.
- Demand source-to-table lineage before accepting any data delivery.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [Data product](modules/000-glossary.md#data-product) | Data served with guarantees and a named owner — the opposite of a one-off pipeline that is built, handed over, and forgotten. |
| [Medallion architecture](modules/000-glossary.md#medallion-architecture) | The bronze → silver → gold pattern that turns raw source data into trustworthy business output. |
| Bronze / silver / gold | Raw as-received (audit log) → cleaned and type-cast (point-in-time trustworthy) → joined and aggregated (business-ready tables consumers read). |
| Data platform | The shared infrastructure (Databricks, Snowflake, Microsoft Fabric) where organizational data lives and the medallion runs. |
| Pipeline vs. product | A pipeline moves data A→B and is forgotten; a product refreshes on a cadence, has an owner, and fires an alert when it breaks its contract. |
| [ADLC](modules/000-glossary.md#analytics-development-lifecycle-adlc) | EPAM's eight-phase analytics delivery lifecycle: Learn, Plan, Validate, Build, Verify, Deploy, Operate, Observe. |
| Lineage | The traceable map from a served number back through gold, silver, and bronze to its source. |
| SLA | A promise about the data — "fresh within 4 hours of source update" — not a hope. |
| Descriptive vs. prescriptive | "What happened?" (sales by region) versus "What should we do?" (which inventory to reorder). |
| Human-owned decisions | The six calls AI must not make: business rule, data classification, schema commitments, source-of-truth, access, retention. |

## Core claims

1. A data deliverable is an answer a business person can act on — a dashboard, metric, or API — not the database or pipeline behind it.
2. The medallion's three layers give three audit points and three failure boundaries; a single-layer pipeline gives you one mystery blob to diagnose.
3. The six data-product components (owner, contract, lineage, SLA, quality monitors, deprecation policy) are what keep a deliverable useful at month six instead of a liability.
4. AI compresses requirement-to-code, but business-rule interpretation, data classification, schema commitments, source-of-truth, access, and retention stay with a named human.
5. The ADLC's eight phases iterate rather than run straight — a quality issue in Operate sends you back to Verify; a changed requirement sends you back to Learn.
6. Lineage is the handoff to demand: if the answer to "show me the lineage from source to this table" is "it's complicated," you have inherited a liability.
