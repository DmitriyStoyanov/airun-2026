# AI Factory Run Record -- [Your name]

**Date:** YYYY-MM-DD
**Role (Deep):** [Your role]
**Running case:** [One-line scope]
**Feature run through the line:** [The feature with the richest carry-forward chain]
**Feature slug:** `[feature-slug]`
**Delivery frame:** `factory-run-brief.md`
**Result state:** `complete-pass` / `documented-stall-pass` / `incomplete-fail`

---

## Evidence summary

| # | Evidence item | Status | File or note |
|---|---------------|--------|--------------|
| 1 | All 10 subagent slots present | pass / fail | `.claude/agents/*.md` or `subagent-slots/*.md` |
| 2 | Subagent registry valid | pass / fail | `subagent-registry.yaml` |
| 3 | Handoff map explicit | pass / fail | `handoff-map.yaml` / `CLAUDE.md` |
| 4 | Feature scoped | pass / fail | `feature.md` |
| 5 | Subagent outputs produced or documented stop | pass / fail | At least 6 subagent outputs exist, and any missing later subagent output is explained by a documented hard stop; otherwise all 10 are expected. |
| 6 | At least 3 seam findings | pass / fail | `seam-ledger.md` |
| 7 | At least 2 human gates | pass / fail | `human-gates.md` |
| 8 | Eval report complete | pass / fail | `eval-report.md` |
| 9 | Cost log complete | pass / fail | `cost-log.md` |
| 10 | Risk note complete | pass / fail | `risk-note.md` |
| 11 | Final recommendation complete | pass / fail | `final-recommendation.md` |
| 12 | Improvement suggestions complete | pass / fail | `improvement-suggestions.md` |
| 13 | Factory-evaluation comparison complete or n/a | pass / fail / n/a | `sdlc-factory-adaptation-note.md` or `n/a` |

## Result-state rules

- `complete-pass`: all 10 subagent outputs exist and evidence items 1-12 pass.
- `documented-stall-pass`: at least 6 subagent outputs exist, stopped at a documented hard stop or a subagent contract that looked valid before the run but proved too narrow, and the run record explains why continuing would be unsafe or fake.
- `incomplete-fail`: fewer than 6 outputs, missing run record, or undocumented stop.

A raw shipped placeholder found during preflight is not a documented stall. Replace it with your own
spec, an `own+overlay` subagent, or the matching fallback before the first subagent call.

## The line

| # | Subagent | Module | Spec source (`own` / `own+overlay` / `fallback` / `fallback-after-gap`) | Output file |
|---|---------|--------|----------------------------------------|-------------|
| 1 | Consulting / SME | 100 | | `runs/<feature-slug>/100-opportunity-brief.md` |
| 2 | Product / BA | 200 | | `runs/<feature-slug>/200-spec.md` |
| 3 | Design | 300 | | `runs/<feature-slug>/300-design.md` |
| 4 | Architecture | 400 | | `runs/<feature-slug>/400-architecture.md` |
| 5 | Engineering | 500 | | `runs/<feature-slug>/500-implementation.md` |
| 6 | Data | 700 | | `runs/<feature-slug>/700-data-design.md` |
| 7 | Infra/Ops | 800 | | `runs/<feature-slug>/800-infra.md` |
| 8 | Security | 900 | | `runs/<feature-slug>/900-security-review.md` |
| 9 | QA | 600 | | `runs/<feature-slug>/600-test-plan.md` |
| 10 | Management / Delivery | 1000 | | `runs/<feature-slug>/1000-release-plan.md` + `improvement-suggestions.md` |

**Orchestrator:** `CLAUDE.md` / `AGENTS.md` / `.cursor/rules/ai-factory.mdc` / manual prompts
**Subagent registry:** `subagent-registry.yaml` -- [pass/fail and note]
**Handoff map:** `handoff-map.yaml` -- [pass/fail and note]
**Transcript:** `runs/<feature-slug>/transcript.md`
**Where the line stopped or stalled:** [subagent(s), and why; write "did not stop" if complete]

---

## Seam findings

| # | Handoff (upstream -> downstream) | Upstream produced | Downstream needed | Mark (under-supply / over-supply / missing / routing / clean) | Gate status | Assumption used? | Owner to harden |
|---|----------------------------------|-------------------|-------------------|---------------------------------------------------------------|-------------|------------------|-----------------|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

**One seam I will propose the team hardens first:** [Name it]

---

## Human gates

Use statuses from `human-gates.md`: `training-open`, `hard-stop`, `missed`, `paused-approved`,
`paused-blocked`, `recorded-open`, `n/a`.

| # | Human-gate observation | Gate status | The decision a person makes | Owner |
|---|-----------------------------------|-------------|------------------------------|-------|
| 1 | | | | |
| 2 | | | | |

---

## Evaluation, cost, risk, recommendation

- **Eval report:** `runs/<feature-slug>/eval-report.md`
- **Cost log:** `runs/<feature-slug>/cost-log.md`
- **Risk note:** `runs/<feature-slug>/risk-note.md`
- **Final recommendation:** `runs/<feature-slug>/final-recommendation.md`
- **Improvement suggestions:** `runs/<feature-slug>/improvement-suggestions.md`
- **Factory-evaluation comparison:** `runs/<feature-slug>/sdlc-factory-adaptation-note.md` or `n/a`

---

## What I am handing the team

[One paragraph: the runnable line, result state, fallback usage, the named seam to harden first, and the improvement to validate on the next run.]

---

## Revision history

| Version | Date | Change |
|---------|------|--------|
| 1.0 | YYYY-MM-DD | Initial commit |
