---
type: module-kata-profile
module_id: 700
title: Data kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [700-wide-katas.md, 700-deep-katas.md, 700-final-kata.md]
---

# Module 700 Kata Profile — Data

**Purpose.** This profile defines the Data artefacts: everyone builds an AI-assisted data pipeline, while data specialists produce a governed data-product pack.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case C | Data pipeline pack: workspace, raw data, bronze to silver, gold metrics, quality checks, dashboard, agent handoff | `artefacts/700-wide/` | Quality checks and dashboard sanity pass | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | Case C | Governed data-product pack: spec, ODCS contract, ingestion, SCD2, DQ with ticketing, lineage, change runbook | `artefacts/700-deep/` | Contract checks, idempotency check, DQ evidence | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Customer 360 data needs a usable metric surface. | Team needs a governed, change-safe data product. |
| Bounded AI move | Generate, clean, transform, check, serve, or hand off one data artefact. | Specify, contract, ingest, version, validate, document, or govern one artefact. |
| Kept artefact | Working data-pipeline evidence folder. | Governed data-product pack. |
| Verification move | Data quality checks and served-output sanity check. | Contract, idempotency, lineage, and schema-change checks. |
| Fallback | Sample files under `artefacts/700-*/_fallbacks/`. | Sample files under `artefacts/700-*/_fallbacks/`. |
| Role boundary | Wide learner can build and inspect a pipeline; data specialist owns contracts and lineage. | Data specialist owns data contracts and quality gates; consumers own metric interpretation. |
| Visible superpower | A learner can show raw-to-dashboard flow and quality checks. | A senior data engineer can hand over a governed product another team can change safely. |

## Kata Inventory

**Wide:** K 7.W.1 setup; K 7.W.2 generate raw data; K 7.W.3 clean data; K 7.W.4 build metrics; K 7.W.5 add quality checks; K 7.W.6 serve data; K 7.W.7 hand to coding agent.

**Deep:** K 7.D.1 specify product; K 7.D.2 design schema and ODCS; K 7.D.3 ingestion; K 7.D.4 SCD Type 2; K 7.D.5 DQ and ticketing; K 7.D.6 lineage and docs; K 7.D.7 schema-change runbook.

## Module 1111 Contract

- Final Kata output: Data role-agent spec.
- Engine guide target: `.ai-run/guides/data/database-patterns.md`, topic `Data contracts + lineage rules`.
- Assembly use: contributes data-contract rules, quality-gate thresholds, lineage requirements, and escalation triggers.
