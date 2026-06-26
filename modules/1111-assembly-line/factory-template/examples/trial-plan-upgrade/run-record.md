# AI Factory Run Record -- Trial Plan Upgrade Example

**Date:** 2026-06-22
**Role (Deep):** Example only
**Running case:** SaaS trial-to-paid plan upgrade
**Feature run through the line:** Trial plan upgrade flow
**Feature slug:** `trial-plan-upgrade`
**Result state:** `complete-pass`

---

## Evidence summary

| # | Evidence item | Status | File or note |
|---|---------------|--------|--------------|
| 1 | All 10 subagent slots present | pass | `subagent-registry.yaml` lists all ten slots; all ran on fallback specs |
| 2 | Subagent registry valid | pass | `subagent-registry.yaml` order follows `100,200,300,400,500,700,800,900,600,1000` |
| 3 | Handoff map explicit | pass | `handoff-map.yaml` names the read/write chain |
| 4 | Feature scoped | pass | `feature.md` is one trial plan upgrade slice |
| 5 | Subagent outputs produced or documented stop | pass | 10 subagent output files exist |
| 6 | At least 3 seam findings | pass | `seam-ledger.md` records 4 findings |
| 7 | At least 2 human gates | pass | `human-gates.md` records 2 gates |
| 8 | Eval report complete | pass | `eval-report.md` |
| 9 | Cost log complete | pass | `cost-log.md` |
| 10 | Risk note complete | pass | `risk-note.md` |
| 11 | Final recommendation complete | pass | `final-recommendation.md` |
| 12 | Improvement suggestions complete | pass | `improvement-suggestions.md` |
| 13 | Factory-evaluation comparison complete or n/a | n/a | factory evaluation not attempted in this example |

## Result-state rules

- `complete-pass`: all 10 subagent outputs exist and evidence items 1-12 pass.
- `documented-stall-pass`: at least 6 subagent outputs exist, stopped at a documented hard stop or a subagent contract that looked valid before the run but proved too narrow, and the run record explains why continuing would be unsafe or fake.
- `incomplete-fail`: fewer than 6 outputs, missing run record, or undocumented stop.

## The line

| # | Subagent | Module | Spec source | Output file |
|---|---------|--------|-------------|-------------|
| 1 | Consulting / SME | 100 | fallback | `100-opportunity-brief.md` |
| 2 | Product / BA | 200 | fallback | `200-spec.md` |
| 3 | Design | 300 | fallback | `300-design.md` |
| 4 | Architecture | 400 | fallback | `400-architecture.md` |
| 5 | Engineering | 500 | fallback | `500-implementation.md` |
| 6 | Data | 700 | fallback | `700-data-design.md` |
| 7 | Infra/Ops | 800 | fallback | `800-infra.md` |
| 8 | Security | 900 | fallback | `900-security-review.md` |
| 9 | QA | 600 | fallback | `600-test-plan.md` |
| 10 | Management / Delivery | 1000 | fallback | `1000-release-plan.md` |

**Orchestrator:** `CLAUDE.md` routes one feature through subagents in the canonical order.
**Subagent registry:** pass -- all ten subagent specs are represented.
**Handoff map:** pass -- each subagent cites upstream reads and downstream writes.
**Transcript:** `transcript.md`
**Where the line stopped or stalled:** did not stop; four handoffs under-supplied downstream subagents and were recorded as seam findings.

---

## Seam findings

| # | Handoff (upstream -> downstream) | Upstream produced | Downstream needed | Mark | Gate status | Assumption used? | Owner to harden |
|---|----------------------------------|-------------------|-------------------|------|-------------|------------------|-----------------|
| 1 | 200 Product / BA -> 300 Design | `200-spec.md` with billing integration requirement | failure states, data sensitivity, recovery paths | under-supply | recorded-open | yes: training assumption used for generic error screen copy | Product / BA |
| 2 | 300 Design -> 400 Architecture | `300-design.md` with five-state screen flow | billing integration pattern, state transition model, data sensitivity classification | under-supply | training-open | yes: training assumption used for eventual consistency and PCI-adjacent classification | Architecture with Product |
| 3 | 400 Architecture -> 700 Data | `400-architecture.md` placed funnel start at screen-open | Product-confirmed denominator definition | under-supply | training-open | no; Data used Architecture's screen-open event | Product with Data |
| 4 | 900 Security -> 600 QA | `900-security-review.md` with PCI and error concerns | approved safe message set and formal PCI classification to test against | under-supply | training-open | no; QA recorded the open gaps | Security with Product and compliance |

**One seam to harden first:** Product / BA -> Design (billing failure states), because undefined failure behaviour would leak into architecture, engineering, security, QA, and release messaging.

---

## Human gates

| # | Human-gate observation | Gate status | The decision a person makes | Owner |
|---|-----------------------------------|-------------|------------------------------|-------|
| 1 | PCI scope determination | training-open | determine formal PCI classification for billing metadata; iframe isolation pattern likely correct but must be documented | Security + compliance owner |
| 2 | Billing failure taxonomy | training-open | define billing failure cases and approved user-facing error messages before catch-all ships | Product owner + Engineering |

Status vocabulary present for the example: `training-open`, `hard-stop`, `missed`, `paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

---

## Evaluation, cost, risk, recommendation

- **Eval report:** `eval-report.md`
- **Cost log:** `cost-log.md`
- **Risk note:** `risk-note.md`
- **Final recommendation:** `final-recommendation.md`
- **Improvement suggestions:** `improvement-suggestions.md`
- **Factory-evaluation comparison:** n/a

---

## What this hands to the team

This example hands over a runnable ten-subagent line, four seam findings, and a next-run
improvement backlog. The first seam to harden is the Product / BA -> Design handoff: the spec must
carry billing failure states, data sensitivity classification, and recovery paths for Design to avoid
inventing policy. Two human gates — PCI scope determination and billing failure taxonomy — block
production-like use until resolved.

---

## Revision history

| Version | Date | Change |
|---------|------|--------|
| 1.0 | 2026-06-22 | Initial example run |
