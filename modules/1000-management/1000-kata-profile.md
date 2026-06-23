---
type: module-kata-profile
module_id: 1000
title: Delivery & Project Management kata profile
created: 2026-06-01
last_reviewed: 2026-06-11
status: review
source_files: [1000-wide-katas.md, 1000-deep-katas.md, 1000-final-kata.md]
---

# Module 1000 Kata Profile — Delivery & Project Management

**Purpose.** This profile defines the delivery-management artefacts: everyone builds an RFP-to-proposal pack, while specialists build a 90-day adoption plan that moves a team toward AI-native delivery.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | learner-project | Proposal pack: generated RFP, qualification, solution outline, staffing variants, estimate, rollout plan, AI-native delivery section, assembled proposal | `artefacts/1000-wide/` | Fresh-session solution review and estimate risk check | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | learner-project | 90-day adoption plan: maturity baseline, operating model, governance, quality and risk gates, telemetry, champions, plan | `artefacts/1000-deep/` | Two checks: maturity evidence review and gate-enforcement review | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Presales needs a proposal that a delivery lead can defend. | Delivery lead must shift team practices from ad hoc AI use to AI-native operating model. |
| Bounded AI move | Generate, qualify, draft, vary, estimate, plan, or assemble one proposal artefact. | Score, design, govern, gate, instrument, organize, or package one adoption artefact. |
| Kept artefact | Proposal pack with AI-native delivery section. | 90-day adoption plan. |
| Verification move | Fresh-session proposal review and risk / assumptions pass. | Gate-enforcement review and telemetry validation. |
| Fallback | Sample files under `artefacts/1000-*/_fallbacks/`. | Sample files under `artefacts/1000-*/_fallbacks/`. |
| Role boundary | Wide learner supports proposal shaping; delivery lead owns commitments, staffing, and risk. | Delivery lead owns operating model and adoption; specialists own technical gates. |
| Visible superpower | A bid reviewer can see what is sold, who delivers it, what it costs, and which AI-native practices are included. | A leadership team can see a dated adoption plan with gates, telemetry, and owners. |

## Kata Inventory

**Wide:** K 10.W.1 generate RFP; K 10.W.2 qualify opportunity; K 10.W.3 solution outline; K 10.W.4 staffing variants; K 10.W.5 estimate; K 10.W.6 rollout plan; K 10.W.7 AI-native delivery section; K 10.W.8 proposal pack.

**Deep:** K 10.D.1 project context & results; K 10.D.2 stakeholder map; K 10.D.3 staffing scenarios; K 10.D.4 project second brain & status loop; K 10.D.5 maturity baseline; K 10.D.6 outcome-tied AI checkpoints; K 10.D.7 Safe Harbor quality & risk gates; K 10.D.8 adoption telemetry & status report; K 10.D.9 90-day adoption plan.

## Module 1111 Contract

- Final Kata output: Delivery / PM role-agent spec.
- Engine guide target: `project-local`, topic `Delivery + PR rules`.
- Assembly use: contributes delivery cadence, proposal / PR rules, adoption gates, and escalation triggers. The dedicated engine guide remains a documented gap.
