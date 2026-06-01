---
type: module-kata-profile
module_id: 600
title: Quality kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [600-wide-katas.md, 600-deep-katas.md, 600-final-kata.md]
---

# Module 600 Kata Profile — Quality

**Purpose.** This profile defines the Quality artefact chain: non-QA learners create a risk-based test report, while specialists create a versioned eval pack for AI behaviour.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | Test report pack: plan, risk-driven cases, PII-safe data, execution log, RCA, guard test, improvement backlog | `artefacts/600-wide/` | Defect RCA and guard-test verification | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | Case A | Eval pack: rubric, golden set, LLM-as-judge calibration, red-team log, drift monitor, bias spot-check | `artefacts/600-deep/` | Two verification moves: judge calibration and red-team pass | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Cross-channel feature needs a release-confidence call. | AI assistant needs repeatable eval evidence before release. |
| Bounded AI move | Expand cases, synthesize data, run, triage, or report one step. | Build and calibrate one eval asset at a time. |
| Kept artefact | One-page test report plus improvement backlog. | Versioned eval pack another team can run cold. |
| Verification move | Execute suite, log defects, and write guard test. | Calibrate judge, red-team, drift plan, and bias spot-check. |
| Fallback | Sample files under `artefacts/600-*/_fallbacks/`. | Sample files under `artefacts/600-*/_fallbacks/`. |
| Role boundary | Wide learner can report confidence; QA owns test strategy and release advice. | QA owns eval design and calibration; Product owns release call. |
| Visible superpower | A leader can read whether to roll out, hold, or fix first. | A team can rerun the eval pack and compare results across builds. |

## Kata Inventory

**Wide:** K 6.W.1 plan; K 6.W.2 expand cases; K 6.W.3 generate test data; K 6.W.4 execute and log defects; K 6.W.5 RCA and guard test; K 6.W.6 report and backlog.

**Deep:** K 6.D.1 rubric; K 6.D.2 golden dataset; K 6.D.3 judge; K 6.D.4 red-team; K 6.D.5 drift monitor; K 6.D.6 bias spot-check.

## Module 1111 Contract

- Final Kata output: QA role-agent spec scoped to one workflow step.
- Engine guide target: `.ai-run/guides/quality-gates.md`, topic `Quality gates + eval calibration`.
- Assembly use: contributes quality-gate rules, eval-calibration criteria, and drift escalation triggers.
