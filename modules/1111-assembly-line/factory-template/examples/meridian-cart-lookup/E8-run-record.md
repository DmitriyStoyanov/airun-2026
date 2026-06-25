# AI Factory Run Record -- Meridian Cart Lookup Example

**Date:** 2026-06-01
**Role (Deep):** Example only
**Running case:** Meridian retail associate checkout
**Feature run through the line:** Online cart lookup at POS
**Feature slug:** `meridian-cart-lookup`
**Result state:** `complete-pass`

---

## Run summary

This run drove one feature — online cart lookup at the point of sale — through all ten subagents in
the canonical order, on synthetic data, one pass each. The line completed: every subagent produced
its named output and the evidence pack is full, so the result is `complete-pass`.

The line did not stop, but **four handoffs under-supplied the next subagent** (recorded as seams) and
**three human decisions stayed open** (recorded as gates). The headline finding is the Product / BA ->
Design handoff (seam 2): the spec named a fallback but left the copy, accessibility, and visible
reason-code policy for Design to invent — fix that one first. A separate finding — the feature never
said how items the store does not stock reach the customer — was scoped to in-store stock for Release
1 and escalated to a human gate (gate 3) rather than guessed.

Read `04-transcript.md` for the subagent-by-subagent log, then the evidence pack (`E1`–`E7`) for the
detail behind each finding.

## Model and cost summary

All ten subagents ran on the default approved training model, one pass each — no premium reasoning
model, no background workers, no recursive calls — within the run bounds, on synthetic artefacts only.
Per-subagent detail is in `E4-cost-log.md`.

---

## Evidence summary

| # | Evidence item | Status | File or note |
|---|---------------|--------|--------------|
| 1 | All 10 subagent slots present | pass | `subagent-specs/*.md` includes all ten worked subagent specs |
| 2 | Subagent registry valid | pass | `02-subagent-registry.yaml` order follows `100,200,300,400,500,700,800,900,600,1000` |
| 3 | Handoff map explicit | pass | `03-handoff-map.yaml` names the read/write chain |
| 4 | Feature scoped | pass | `00-feature.md` is one POS cart lookup slice |
| 5 | Subagent outputs produced or documented stop | pass | 10 subagent output files exist |
| 6 | At least 3 seam findings | pass | `E1-seam-ledger.md` (four recorded) |
| 7 | At least 2 human gates | pass | `E2-human-gates.md` (three recorded) |
| 8 | Eval report complete | pass | `E3-eval-report.md` |
| 9 | Cost log complete | pass | `E4-cost-log.md` |
| 10 | Risk note complete | pass | `E5-risk-note.md` |
| 11 | Final recommendation complete | pass | `E6-final-recommendation.md` |
| 12 | Improvement suggestions complete | pass | `E7-improvement-suggestions.md` |
| 13 | Factory-evaluation comparison complete or n/a | n/a | factory evaluation not attempted in this example |

## Result-state rules

- `complete-pass`: all 10 subagent outputs exist and evidence items 1-12 pass.
- `documented-stall-pass`: at least 6 subagent outputs exist, stopped at a documented hard stop or a subagent contract that looked valid before the run but proved too narrow, and the run record explains why continuing would be unsafe or fake.
- `incomplete-fail`: fewer than 6 outputs, missing run record, or undocumented stop.

## The line

All ten subagents ran from the shipped fallback specs, one pass each, in the canonical order.

| # | Subagent | Module | Output file | What it produced / key decision |
|---|---------|--------|-------------|----------------------------------|
| 1 | Consulting / SME | 100 | `100-opportunity-brief.md` | Framed the opportunity; flagged the fulfillment model as an open business question |
| 2 | Product / BA | 200 | `200-spec.md` | Scoped Release 1 to in-store stock; recorded fulfillment and reason-code open questions |
| 3 | Design | 300 | `300-design.md` | Drew the flow and screen states incl. the out-of-stock state; recorded the Product -> Design seam |
| 4 | Architecture | 400 | `400-architecture.md` | Chose a thin API-mediated read-only integration; recorded the Design -> Architecture seam |
| 5 | Engineering | 500 | `500-implementation.md` | Wrote the vertical slice and local verification hooks |
| 6 | Data | 700 | `700-data-design.md` | Defined the data contract, audit fields, and the retention open question |
| 7 | Infra/Ops | 800 | `800-infra.md` | Set deployment topology, the latency budget, alerting, and rollback |
| 8 | Security | 900 | `900-security-review.md` | Named trust boundaries, identity risk, and residual decisions |
| 9 | QA | 600 | `600-test-plan.md` | Turned the cross-role artefacts into tests; recorded the Security -> QA seam |
| 10 | Management / Delivery | 1000 | `1000-release-plan.md` | Recommended a sandbox pilot; named the gates and the first seam to harden |

**Orchestrator:** `CLAUDE.md` routes one feature through subagents in the canonical order.
**Transcript:** `04-transcript.md`
**Where the line stopped or stalled:** did not stop; four handoffs under-supplied downstream subagents and were recorded as seam findings.

---

## Seam findings

| # | Handoff (upstream -> downstream) | Upstream produced | Downstream needed | Mark | Gate status | Assumption used? | Owner to harden |
|---|----------------------------------|-------------------|-------------------|------|-------------|------------------|-----------------|
| 1 | 100 Consulting / SME -> 200 Product / BA | feature intake with no fulfillment model | who picks and hands over items the store does not stock; where and when the customer receives them | under-supply | training-open | yes: Release-1 in-store-stock scope | Product / BA with store operations |
| 2 | 200 Product / BA -> 300 Design | `200-spec.md` with fallback message requirement | failure-state copy, accessibility treatment, visible reason-code policy | under-supply | recorded-open | yes: training assumption used for copy shape only | Product / BA |
| 3 | 300 Design -> 400 Architecture | `300-design.md` with flow and UI states | source systems, API owner, data sensitivity classification, audit-event requirements | under-supply | training-open | yes: training assumption used for source-system names | Architecture with Product |
| 4 | 900 Security -> 600 QA | `900-security-review.md` with safe audit shape | approved associate-facing reason-code behavior | under-supply | training-open | no; QA recorded the open gate | Security with Product and compliance |

**One seam to harden first:** Product / BA -> Design (seam 2), because implementation would inherit
unclear failure-state behavior if this stays vague. Seam 1 is a different lever — the fulfillment
model is a human decision (gate 3), not a handoff contract to rewrite — so the line recorded it and
continued on the labelled in-store-stock scope.

---

## Human gates

| # | Human-gate observation | Gate status | The decision a person makes | Owner |
|---|-----------------------------------|-------------|------------------------------|-------|
| 1 | Identity verification method | training-open | approve the allowed verification method | Product owner and compliance owner |
| 2 | Audit-event reason codes | training-open | approve which reason codes associates may see and which remain audit-only | Product, Security, compliance owner |
| 3 | Fulfillment model | training-open | approve how items the store does not stock reach the customer — in-store pickup, ship-from-store, or exclude | Product owner with store operations |

Status vocabulary present for the example: `training-open`, `hard-stop`, `missed`, `paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

---

## What this run taught

- **The factory pattern held.** Ten subagents, one feature, each output handed to the next; the
  evidence pack assembled from the outputs and `04-transcript.md` without re-running subagents to make
  them look clean.
- **Weakest handoff:** Product / BA -> Design (fallback behavior). **Strongest:** Architecture gave
  Engineering, Data, Infra/Ops, and Security enough to proceed.
- **Discovery earned its place.** Consulting and Product caught a fuzzy feature — the fulfillment model
  for items the store does not stock — and escalated it to a gate instead of letting it harden into a
  silent guess downstream.
- **Process change to validate next run:** add a required failure-state / fallback-behavior section to
  the Product output contract, so Design and QA stop inventing it (see `E7-improvement-suggestions.md`).

---

## Evaluation, cost, risk, recommendation

- **Eval report:** `E3-eval-report.md`
- **Cost log:** `E4-cost-log.md`
- **Risk note:** `E5-risk-note.md`
- **Final recommendation:** `E6-final-recommendation.md`
- **Improvement suggestions:** `E7-improvement-suggestions.md`
- **Factory-evaluation comparison:** n/a

---

## What this hands to the team

This example hands over a small, runnable ten-subagent line, four seam findings, three open human
gates, and a next-run improvement backlog. The first seam to harden is the Product / BA -> Design
handoff: the spec must carry enough failure-state, accessibility, and reason-code detail for Design to
avoid inventing policy. The fulfillment-model gate must close before the feature expands beyond items
the store stocks.

---

## Revision history

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-06-01 | Initial example run |
| 1.1 | 2026-06-24 | Added run summary, model/cost note, per-subagent decisions, and meta-findings; recorded the fulfillment-model seam (1) and gate (3) |
