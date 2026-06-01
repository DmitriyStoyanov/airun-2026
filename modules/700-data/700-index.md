---
type: role-module
module_id: 700
title: Data
created: 2026-05-26
last_reviewed: 2026-06-01
status: review
role_focus: [data-engineer, analytics-engineer, ml-engineer, data-scientist]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600]
consumes_from: [200, 600]
carries_forward_to: [800, 1000, 1111]
wide_theory_minutes: 45
wide_katas_minutes: 105
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 210
total_minutes_wide_only: 210
total_minutes_with_deep: 600
tags: [data, medallion, data-product, ADLC, STTM, ODCS, data-contract, SCD2, data-quality, lineage, governance, DuckDB, conversational-BI]
---

# Module 700 — Data

**Focus:** Equip the whole team to read a data product — its lineage, contracts, metric definitions, and quality guarantees — and equip data specialists to build one AI-native: a governed bronze → silver → gold pipeline with quality gates, an Open Data Contract Standard (ODCS) contract, lineage, and a served metric, handed off so any downstream role can trust the numbers without re-deriving them.

**Deep for:** Data Engineers, Analytics Engineers, Machine Learning (ML) Engineers, Data Scientists, Business Intelligence (BI) Developers.

**Total time per learner:**
- Wide path: 45 min Theory + ~105 min katas (7 × 15 min) + 60 min Final Kata ≈ 3.5h
- Deep path (own role): + 180 min Theory + 210 min katas (7 × 30 min) ≈ +6.5h (Final Kata is universal — done once)

Most modules in this course treat data as something your role consumes — a dashboard you read, a metric you trust, a dataset you query. This module is the exception: it shows how a data product is built from the inside, and how the work changes when AI drafts the SQL, schemas, and quality checks. The L2 data engineer uses AI to draft a cleaning query and accepts it when it runs; the L3 data engineer treats the pipeline as a governed product — a spec the agent builds against, a contract published to consumers, quality rules that fire before bad data reaches a decision, and lineage that lets anyone trace a number back to its source. The carry-forward artefact is that product: a working pipeline and served metric the Infrastructure & Operations module deploys, the Delivery & Project Management module reports against, and the Final Assembly Line assembles into the end-to-end portfolio.

**Objectives**
- **Learn to do:** build a bronze → silver → gold pipeline with data-quality checks and a served business metric, then redo it by handing the pattern to a coding agent on a fresh dataset and comparing the two runs (Wide); produce a governed data product — source-to-target mapping (STTM) and product requirements document (PRD), schema plus Open Data Contract Standard (ODCS) contract, ingestion, Slowly Changing Dimension Type 2 (SCD Type 2) transformation, end-to-end data quality with auto-ticketing, lineage, and a schema-change runbook (Deep)
- **Skills (role):** data cleaning, transformation, and aggregation to business metrics; data-quality rule design; data modelling, schema, and contracts; lineage and governance
- **Skills (tooling):** DuckDB in Jupyter/Colab, SQL transformations, a served metric (Streamlit or FastAPI), Open Data Contract Standard (ODCS) contracts, Mermaid lineage diagrams, and directing a coding agent on a new dataset
- **Outcome:** a working pipeline + served metric + by-hand-vs-agent comparison (Wide); a governed data product with contracts and lineage + a schema-change runbook (Deep); a Data role-agent spec (Final Kata)
- **Tested by:** K 7.W.1–7 (Wide kata series) + K 7.3 (Final Kata); the Deep path adds K 7.D.1–7

---

## Table of Contents

- [0 — Role Context](#0--role-context)
- [1 — Theory](#1--theory)
  - [1.1 — Wide Theory](700-wide-theory.md) (for everyone, ~45 min)
  - [1.2 — Deep Theory](700-deep-theory.md) (for data specialists, ~180 min)
- [2 — Materials and Links](700-materials-links.md)
- [3 — Practice](#3--practice)
  - [3.1 — Wide kata series](700-wide-katas.md) — K 7.W.1–7 (~105 min, 7 × 15 min)
  - [3.2 — Deep kata series](700-deep-katas.md) — K 7.D.1–7 (~210 min, 7 × 30 min)
  - [3.3 — Final Kata](700-final-kata.md) — K 7.3 (~60 min)
- [4 — Carry-Forward](#4--carry-forward)
- [5 — Assessment](#5--assessment)

---

## 0 — Role Context

> **How to read this section.** Two audiences share it. If Data is your role, this is your own role description — read it as the L3 standard you produce against. If you take this module Wide — PROD/BA, design, architecture, engineering, QA, infrastructure, security, delivery, or management — read it to understand the role you collaborate with and the evidence a trustworthy data product should hand you. You are not expected to build the pipeline; you are expected to recognise a governed data product and ask for the lineage, contract, and quality guarantees when they are missing.

This section is anchored to the EPAM ADLC (Analytics Development Life Cycle) — the data-delivery lifecycle framework that structures how EPAM runs data projects from discovery to operation. The phase names and the discipline areas below come from it; the Materials and Links file points to the source.

### 0.1 — Role names and who they apply to

This module is for everyone on a delivery team, but only the data specialists take it Deep. If your primary work product is data — pipelines, models, metrics, contracts, or reports — the Deep path is yours, and it teaches you to build the governed product. Everyone else takes the Wide path and learns to read that product and ask for it when it is missing. Common data job titles (Deep):

- **Data Engineer** — builds and maintains ingestion, transformation, and serving pipelines; owns the schema, the quality gates, and the lineage.
- **Analytics Engineer** — owns the transformation layer between raw sources and business-facing tables; defines metrics, grain, and the silver → gold logic.
- **ML Engineer** — owns feature pipelines and the data contracts that feed models; treats training and serving data as a versioned product.
- **Data Scientist** — owns exploratory analysis, model logic, and the data assumptions a model depends on.
- **BI Developer** — owns the semantic model, measures, and the reports business users consume.
- Common synonyms across firms: Data Platform Engineer · ETL Developer · Database Engineer · Analytics Developer · Data Modeller · Pipeline Engineer.

If your title varies, the test is functional. Do you spend material time moving, modelling, cleaning, or serving data as a primary work product on a team that uses AI tools? If yes, this module covers you Deep. If instead you consume data products — you read the dashboard, sell against the metric, test the pipeline's outputs, or build a feature on top of the served data — the Wide path covers you, and teaches you to recognise a governed data product and ask for the lineage, contract, and quality guarantees when they are missing.

### 0.2 — Role description and core duties

The data specialist owns the surface between *"here are the raw sources and the business question"* and *"here is a versioned, documented, quality-checked data product, with lineage tracing every number back to its source."* In observable verbs:

- **Profiles and models** the data — runs exploratory analysis, then specifies conceptual, logical, and physical models before any pipeline code is written.
- **Specifies** the data product before building: writes the STTM (source-to-target mapping), KPI and metric definitions with formula and grain, access controls, and retention policy.
- **Builds** the pipeline across the medallion layers — ingestion with validation at ingress, bronze → silver cleaning, silver → gold business metrics — drafting SQL and scaffolding with AI and verifying the row-count math by hand.
- **Designs** schemas and publishes contracts — naming standards, schema versioning, additive-vs-breaking change classification, and an ODCS (Open Data Contract Standard) contract consumers can depend on.
- **Designs and runs** data-quality rules across the six dimensions (accuracy, completeness, consistency, uniqueness, timeliness, validity), with end-to-end monitoring and auto-ticketing on failure.
- **Documents** lineage and governs change — a source-to-target lineage graph, metadata published to the catalog, and a schema-change runbook with impact analysis and consumer notification.
- **Serves** the metric — a dashboard or API endpoint exposing live gold-layer numbers that business users and downstream roles consume.

What this role does *not* own: the business definition of a metric (PROD/BA owns what "revenue" means; the data engineer implements it), data classification and retention as legal calls (compliance owns the judgement; the engineer enforces it), and the platform cost budget (Architecture owns the constraint; the engineer builds within it).

### 0.3 — Main processes

The data specialist's work runs along the eight EPAM ADLC phases, applied to the medallion data discipline:

- **Learn** — investigate the business domain, identify data sources, profile available data, and surface unknown challenges. AI helps by drafting source questionnaires and running data profiling.
- **Plan** — define objectives, success metrics, governance rules, and stakeholder alignment. AI helps by drafting KPI definitions and intake briefs; the human signs off on every metric formula and data classification decision.
- **Validate** — evaluate data readiness, quality, and architecture fit before any build work. AI helps by generating readiness reports; humans confirm the data is trustworthy enough to build on.
- **Build** — implement ingestion, transformation, and serving across bronze → silver → gold. AI generates SQL, cleaning code, and pipeline scaffolding.
- **Verify** — test correctness, performance, and safety using automated DQ checks and metric validation against known-good samples. AI drafts test cases; the human confirms business-rule correctness.
- **Deploy** — promote validated artifacts to production via CI/CD pipelines with version control and model registries.
- **Operate** — monitor freshness, handle failures, process schema changes from sources, and govern runtime behaviours.
- **Observe** — analyse behaviour and drift, surface new insights, and feed findings back into the next Learn phase.

The ADLC is not linear, and the phases are not all strictly ordered — Plan and Validate in particular often run in parallel, and EPAM sequences them in either order depending on whether scoping or data-readiness leads. The loop also runs backwards: a quality issue found in Operate sends you back to Verify; a changed business requirement sends you back to Learn. The discipline areas these phases cut across — data modelling, schema and contracts, ingestion, transformation (including SCD Type 2), scheduling and orchestration, data quality, reporting and conversational BI, and lineage and governance — each map to a sub-section of Deep Theory.

### 0.4 — Role in SDLC

The data team sits **at the intersection of every other role** — it consumes business questions and source schemas from upstream, and delivers versioned datasets, metrics, and contracts that downstream roles act on. Pre-AI, the failure that breaks this position most often is data shipped without lineage: when a metric changes unexpectedly, the consuming team has no way to trace the cause. The cross-role audience contract:

| Your role | You send Data | You expect back |
|---|---|---|
| PROD/BA | Business questions in plain language; metric definitions with formula and grain; acceptance criteria for "correct" data | Versioned datasets with documented schemas; metric definitions with worked examples |
| Engineering | Source-system schemas; event definitions; read replicas or write access for ingestion | A data product that respects the source contracts and flags schema drift |
| QA | Test datasets; edge-case scenarios; the definition of "good enough" for data quality | Data-quality rules across the six dimensions, with a forced-failure proof the checks fire |
| Architecture | Platform constraints; latency requirements; cost budgets | A pipeline that stays within the documented platform and cost boundaries |

The lineage handoff is the test for every other role: before accepting a data delivery, ask "Can you show me the lineage from source to this table?" If the answer is "it's complicated," the lineage is undocumented and you have inherited a liability.

### 0.5 — How the role changed with AI (general)

AI does not replace data engineering. It compresses the time from requirement to working code, and shifts the engineer's job from writing boilerplate to reviewing, correcting, and governing what AI produces. AI drafts well: SQL for cleaning, aggregation, and joins; schema DDL from a plain-language description; data-quality checks from column profiles; dashboard scaffolding from a metric list; pipeline boilerplate; and documentation from code.

What collapsed: mechanical SQL authoring, schema boilerplate, first-pass DQ checks, and documentation drafting. What amplified: spec quality, business-rule verification, contract discipline, and lineage rigour. What survived and got more valuable: judgement — knowing when AI's SQL is wrong and why, deciding which anomaly is a data-quality issue versus a real business event, and classifying a schema change as breaking or additive.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the human still owns the work; AI is a copilot. Where AI assists:

- Drafting cleaning, aggregation, and join SQL from a column profile pasted into the chat.
- Generating schema DDL and STTM table rows from a plain-language description.
- Scaffolding data-quality checks and dashboard layouts from a metric list.
- Drafting documentation — STTM tables, lineage notes, end-user docs — from existing pipeline code.

Stays human at L2 (the lines that do not move): **what a business rule actually means**, **which data is PII or regulated**, **whether a schema change is breaking or additive**, and **which source is the source of truth**. A data engineer who uses AI only to draft SQL and accepts it when it runs is operating at L2. The team typically maintains a versioned AI prompt library so the drafting is consistent across every engineer.

### 0.7 — What changed at L3 (AI-native)

At L3 the workflow restructures around specification files, contracts, and an automated governance loop. The role gains reach; it does not disappear. The concrete shifts:

- **Spec before pipeline.** Each phase transition is triggered by a spec file — completing `design-spec.md` triggers a CI job where agents generate schema DDL, STTM tables, and DQ-rule skeletons. The human approves each transition, not the generation work itself.
- **Contract as published artefact.** A schema shipped to consumers is a contract. The ODCS contract is versioned alongside the pipeline; breaking it triggers the schema-change runbook before any consumer is affected.
- **Quality as an enforced gate, not a passing run.** DQ rules across all six dimensions fire in CI; a forced failure proves the check works before anyone trusts a passing result. On failure, an agent drafts the auto-ticket.
- **Lineage as generated infrastructure.** Lineage is auto-generated from pipeline code on every CI run and published to the catalog. When a source schema changes, an agent detects affected downstream datasets, drafts an impact analysis, and prepares consumer notifications — with human approval before they are sent.
- **The metric as a served product.** Gold-layer numbers are exposed through a dashboard or API endpoint that downstream roles consume directly, not a one-off export.

The Wide path teaches you to *recognise and evaluate* a governed data product. The Deep path teaches you to *build* it.

---

## 1 — Theory

| Path | File | Time |
|------|------|------|
| Wide (all learners) | [700-wide-theory.md](700-wide-theory.md) | ~45 min |
| Deep (data specialists) | [700-deep-theory.md](700-deep-theory.md) | ~180 min (ten disciplines, grouped into three depth layers: Intermediate → Advanced → Expert) |

---

## 2 — [Materials and Links](700-materials-links.md)

Tool references (DuckDB, Jupyter/Colab, Streamlit, FastAPI, Mermaid, the Data Contract CLI for ODCS, SQLFluff), the EPAM anchors for this module (the EPAM ADLC, EPAM DIAL, and EPAM), internal knowledge links, optional external references, and the reference-case task menu (Case C — Customer 360 on Databricks, Nordstar Materials — the designated data case; the Wide katas run on a synthetic dataset for zero-setup practice).

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** the Wide series runs on a small synthetic retail dataset generated on your laptop — no setup, no real customer data, no production deployment. The Deep series applies the same patterns to the designated data case, **Case C — Customer 360 on Databricks (Nordstar Materials)**, or to your own project data; stay on one dataset for the full Deep series, since switching mid-series breaks the carry-forward chain.

### 3.1 — [Wide kata series (all learners)](700-wide-katas.md)

K 7.W.1 → K 7.W.7 (seven katas, ~105 min total, 15-min cap each). **Superpower moment.** You set up a data workspace, generated a realistic dataset, cleaned it, computed business metrics, added quality checks, and built a dashboard — all with AI — then handed the whole pipeline pattern to a coding agent that rebuilt it on a fresh dataset, and you can name exactly where the agent saved time and where it went wrong. Chains into a working AI-built pipeline and served metric — notebook, cleaned parquet, gold-metric tables, DQ checks, dashboard, and the by-hand-vs-agent comparison.

### 3.2 — [Deep kata series (role specialists only)](700-deep-katas.md)

K 7.D.1 → K 7.D.7 (seven katas, ~210 min total, 30-min cap each). Specialist outcome: *a governed data product — STTM/PRD, schema plus ODCS contract, ingestion with error handling, an SCD Type 2 transformation verified idempotent, end-to-end data quality with auto-ticketing, lineage, and a schema-change runbook — that any downstream consumer can depend on and trace.*

### 3.3 — [Final Kata](700-final-kata.md)

K 7.3 — specify a runnable Data role-agent / Skill in a native format another teammate can load and use when no data specialist is on the team, with the human-owned decisions (business-rule interpretation, data classification, source-of-truth designation, retention) inline as guardrails.

---

## 4 — Carry-Forward

Three artefacts leave this module for consumption downstream.

### 4.1 — AI-Built Data Pipeline & Served Metric

- **Artefact name:** AI-Built Data Pipeline & Served Metric.
- **Source:** Wide kata series K 7.W.1–7 — workspace, synthetic dataset, bronze → silver cleaning, silver → gold metrics, DQ checks, served dashboard, and the by-hand-vs-agent comparison. Produced on the synthetic retail dataset (or a real dataset that fits the 15-min-per-kata cap).
- **Consuming stage(s):**
  - **Infrastructure & Operations module** — deploys the served metric and schedules the pipeline run, using the notebook and DQ checks as the deployable unit.
  - **Delivery & Project Management module** — reports against the served gold metric as a delivery signal, treating it as the source of truth for the number it tracks.
  - **Final Assembly Line** — the pipeline and served metric are the Data station in the end-to-end delivery scenario.
- **Format:** a Jupyter notebook plus parquet outputs and a Markdown comparison, under `artefacts/700-wide/` (fallbacks under `artefacts/700-wide/_fallbacks/`).

### 4.2 — Governed Data Product Pack

- **Artefact name:** Governed Data Product Pack.
- **Source:** Deep kata series K 7.D.1–7 — STTM/PRD, schema plus ODCS contract, ingestion with error handling, SCD Type 2 transformation, end-to-end DQ with auto-ticketing, lineage, and a schema-change runbook. Produced on Case C (or your own project data).
- **Consuming stage(s):**
  - **Infrastructure & Operations module** — consumes the ODCS contract, DQ rules, and schema-change runbook to operate and monitor the product in production.
  - **Delivery & Project Management module** — consumes the data-product spec and lineage to plan against data dependencies and report delivery risk.
  - **Final Assembly Line** — the Governed Data Product Pack is the specialist Data deliverable in the end-to-end portfolio.
- **Format:** Markdown plus YAML — STTM, runbook, lineage, and end-user docs as Markdown; the ODCS contract and catalog metadata as YAML — under `artefacts/700-deep/` (fallbacks under `artefacts/700-deep/_fallbacks/`).

### 4.3 — Data Role-Agent Spec

- **Artefact name:** Data Role-Agent Spec.
- **Source:** Final Kata K 7.3 (all learners; specialists add the depth sections covering the full data-product harness).
- **Consuming stage(s):** **the downstream role modules** load the Data role-agent when no data specialist is on the team — read in place for data context, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent under `.claude/`, with the human-owned decisions (business-rule interpretation, data classification, source-of-truth designation, retention) inline as guardrails.
- **Engine guide target:** `.ai-run/guides/data/database-patterns.md`, under header `## Data contracts + lineage rules (from Module 700 — Data)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** none.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. **(Wide Theory)** Name the three medallion layers in order and state what each one is for. Then explain why a data team builds three layers instead of cleaning raw data directly into a metric table — name one failure each layer is designed to catch.

2. **(Deep Theory)** Explain the difference between an additive schema change and a breaking one, and give one concrete example of each. Then walk the schema-change runbook: name the five steps a data specialist runs when a breaking change arrives, and explain why lineage is the first input.

3. **(Katas / Final Kata)** Walk the bronze → silver → gold arc of the Wide kata series and name the artefact each stage produces. Then name two decisions a data engineer must make personally in any AI-assisted pipeline — regardless of what the agent drafts — and explain why those decisions cannot be delegated to the agent.

### Self-Reflection (2–3 comparison prompts against the L3 standard)

1. Open a data product your team relies on today — a dashboard, a metric, or a table. Can you trace the lineage from the served number back to its source, end to end? If not, where does the trail go cold, and what would it take to document that link the way the L3 standard requires?

2. On the last metric you or your team published, where was the definition written down — formula and grain in a versioned spec, or implicit in the SQL? If implicit: what would happen if two consumers interpreted the metric differently, and what is the lightest-weight contract that would prevent it?

3. **(Specialist)** Honest check on your last pipeline change: did your data-quality checks fire on a forced bad row before you trusted a passing run, or did you trust the passing run on its own? If the latter, name the one DQ dimension most likely to have let a real defect through, and what an end-to-end check with auto-ticketing would have caught.
