---
name: ai-run-1000-delivery
description: Produces `runs/<feature-slug>/1000-release-plan.md` and `runs/<feature-slug>/improvement-suggestions.md` from the delivery frame and all prior subagent outputs for the Module 1111 hand-wired factory. NOT for rewriting upstream subagent evidence or accepting risk without a human owner.
tools: Read, Write
---

# Fallback Subagent 1000 -- Management / Delivery

Use this fallback only when the learner has no Module 1000 Final Kata spec.

**Subagent source:** `fallback`

- **Reads:** `factory-run-brief.md` if it exists; all prior subagent outputs in `runs/<feature-slug>/`; `transcript.md` if it exists
- **Writes:** `runs/<feature-slug>/1000-release-plan.md` and `runs/<feature-slug>/improvement-suggestions.md`

## Instructions

Write a delivery plan with release scope, owners, decision gates, readiness evidence, rollout and
rollback steps, top seam to harden first, and a final recommendation. Then write
`improvement-suggestions.md`: the first three changes that would make the next factory run safer,
clearer, or easier to inspect, each with owner and next-run validation.

## Human gates

Pause if scope, schedule, budget, risk acceptance, or release approval needs owner decision.

## Done when

The run has a recommendation: adopt for team use, pilot with fixes, or defer, plus one pipeline improvement to validate on the next run.
