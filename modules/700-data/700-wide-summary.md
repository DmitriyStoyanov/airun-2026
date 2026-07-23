---
type: module-summary
module: 700-data
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600]
time_minutes: 45
page_budget: 1.5-2-a4
last_reviewed: 2026-07-12
---

# Module 700 — Data · Wide Summary

## In a nutshell

A regional sales manager asks which product line to push next quarter. The answer comes from one of two places: someone's gut feeling, or a dashboard showing last quarter's margin, return rate, and regional demand — same question, completely different quality of answer. This is the one track in the course where you look at data delivery from the inside, after Engineering and Quality: how raw activity becomes a number a decision-maker can trust. The durable anchor: **a data product is a trustworthy answer you can act on and trace back to its source — not the pipeline that produced it; AI drafts the pipeline fast, but a human still owns what the numbers mean.** The Wide path is for every role: you build one small synthetic pipeline with AI so you can commission, read, and challenge a governed data product without learning production platform design.

## Role Context

- **Who it's for.** All learners, including teams that have no dedicated data specialist and must cover the data role with AI. Specialists — data engineers, analytics engineers, ML engineers, and data scientists — can read this as a refresher; the depth is in the Deep Theory section.
- **What the role does.** Profiles and models the data, writes a spec before building, builds the bronze → silver → gold pipeline, designs schemas and publishes a contract, runs quality rules that fire before bad data reaches a decision, documents lineage from source to number, and serves the metric downstream roles consume.
- **Where it sits.** At the intersection of every other role — it receives business questions and source schemas from upstream, and delivers versioned datasets, metrics, contracts, and lineage that downstream roles act on. When a data delivery arrives, your job is to recognise a governed product and ask for the lineage, contract, and quality guarantees when they're missing.
- **The L2 → L3 shift.** The L2 engineer uses AI to draft a cleaning query and accepts it when it runs; the L3 engineer treats the pipeline as a governed product — a spec the agent builds against, a contract published to consumers, quality rules that fire on bad data, and lineage that traces every number back to its source.
- **What they don't own.** The business meaning of a metric (PROD/BA owns what "revenue" means), data classification and retention as legal calls (compliance owns the judgement), and the platform cost budget (Architecture owns the constraint). The data role implements and enforces these; it does not decide them.

## Why this matters for you

Every organisation makes decisions, and the only question is whether they run on evidence or on instinct. You may never design a production pipeline, but your team will ship metrics, dashboards, and datasets that AI helped produce. The Wide katas let you build a small synthetic pipeline so you can inspect the evidence behind those outputs. This 45-minute theory gives you the vocabulary to commission a data product, the structure to spot when a pipeline is a liability rather than an asset, and the review prompt to separate evidence, inference, and missing proof. If your team has no data specialist, it is the floor of working knowledge you need to cover the role yourself with AI.

![Same business question answered two ways: an instinct answer (one person's hunch, unverifiable, shifts with mood) against an evidence answer (a metric built from source data, with the layers, owner, and lineage that make it traceable).](diagrams/wide-summary-instinct-vs-evidence.svg)

## Topic recap

The track runs in seven short blocks — here's each in brief.

- **Why data projects exist (Block 1).** A data team delivers an *answer* a business person can act on — a dashboard, a metric, an API — not a database or a pipeline; the infrastructure is the means, not the goal. The factory analogy frames it: raw data is ungraded timber, cleaned data is graded lumber, metrics and reports are the finished chairs. Every project answers one of two questions — "what happened?" (descriptive) or "what should we do?" (prescriptive) — and knowing which shapes every design choice.
- **From raw data to business insight (Block 2).** Raw data becomes trustworthy business output through the medallion pipeline — bronze (raw as-received, an audit log), silver (cleaned, standardised, point-in-time-trustworthy), gold (business-ready metrics and aggregates consumers read). Three layers beat one because each boundary is an audit point and a failure boundary: a wrong gold number is diagnosed by checking silver, then bronze. A single-layer pipeline gives you one mystery blob to sort through.
- **Data platforms and the organisational landscape (Block 3).** Most organisational data lives on a shared platform — Databricks, Snowflake, Microsoft Fabric — where the medallion runs and which every role both produces to and consumes from. Knowing what data exists, who owns it, and what quality it carries is the precondition for sourcing any feature or designing a report another team can reuse. These platforms increasingly host AI capabilities too — embeddings, model endpoints, BI query interfaces — so ask what's already provisioned before standing up separate infrastructure.
- **Data products vs. data pipelines (Block 4).** A pipeline moves data from A to B and is forgotten; a data product is served with guarantees and a named owner. Six components make the difference — owner, contract, lineage, SLA, quality monitors, and a deprecation policy. A pipeline without them works on launch day and becomes a liability by month six, when it breaks silently with no owner and no alert; the product keeps its freshness, ownership, and accountability.
- **The EPAM ADLC (Block 5).** Data delivery has its own eight-phase lifecycle — Learn, Plan, Validate, Build, Verify, Deploy, Operate, Observe — distinct from software delivery because data grows continuously and a bug can corrupt decisions retroactively. The phases iterate rather than run in a straight line: a quality issue found in Operate sends you back to Verify, a changed requirement back to Learn. AI accelerates every phase, but a named human approves each phase transition.
- **AI in data work (Block 6).** AI drafts well — cleaning and aggregation SQL, schema DDL, quality checks from column profiles, dashboard scaffolding, documentation — compressing the time from requirement to working code. Six decisions stay human: business-rule interpretation, data classification, schema commitments, source-of-truth designation, access control, and retention. The engineer's value shifts from "writing SQL" to "knowing when AI's SQL is wrong and why."
- **The collaboration model (Block 7).** The data team works at the intersection of every role: it needs business questions and metric definitions from PROD/BA, source schemas from Engineering, test datasets and quality bars from QA, and platform constraints from Architecture — and hands back versioned datasets, metric definitions, lineage, contracts, and readable documentation. The handoff that breaks most often is data shipped without lineage; before accepting any delivery, ask to see the trail from source to table.

![The medallion pipeline as a flow: SOURCE → BRONZE (raw, audit log) → SILVER (cleaned, point-in-time) → GOLD (business metrics) → CONSUMERS, with each layer boundary marked as an audit and failure point, and a note that a human still owns what the numbers mean.](diagrams/wide-summary-medallion-flow.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| descriptive vs. prescriptive analytics | "What happened?" (sales by region, churn by cohort) versus "what should we do?" (which customers to contact, which inventory to reorder). |
| grain | The level of detail one row represents — per order, per day, per customer — and part of what pins a metric's exact meaning. |
| metric definition | A number's formula plus its grain, written down so two consumers can't read the same metric two different ways. |
| [STTM](modules/000-glossary.md#sttm-source-to-target-mapping) | Source-to-target mapping — the document that maps each source field to the target column it lands in, and the rule that transforms it. |
| [data contract (ODCS)](modules/000-glossary.md#odcs-open-data-contract-standard) | A machine-readable promise about a dataset's schema, quality, and refresh that consumers depend on; ODCS is the open standard for writing it. |
| SLA | The freshness promise attached to a data product — "data is fresh within 4 hours of source update", a commitment rather than a hope. |
| six data-quality dimensions | The standard lenses a quality check covers: accuracy, completeness, consistency, uniqueness, timeliness, validity. |

## Key takeaways

1. A data deliverable is an answer someone can act on, not a raw table dump — commission a named metric or dashboard with a stated business question, so the output is usable the day it arrives.
2. Trust is built in layers: three medallion boundaries give you three places to diagnose a wrong number; a single-layer pipeline gives you one mystery blob.
3. Six components separate a product from a pipeline — owner, contract, lineage, SLA, quality monitors, deprecation policy. Without them, a pipeline works on day one and becomes a liability by month six.
4. AI drafts the SQL fast, but six decisions stay human — what a business rule means, which data is PII, whether a schema change breaks consumers, which source is authoritative, who gets access, and how long data is kept.
5. Demand lineage before accepting any delivery: "Can you show me the lineage from source to this table?" If the answer is "it's complicated," the lineage is undocumented and you have inherited the liability.
6. Review the supplied product spec, metric definition, schema, lineage, quality results, and monitor configuration as evidence. Label unsupported conclusions as inference or missing evidence, and leave governed decisions with named human owners.
