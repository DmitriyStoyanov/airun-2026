---
name: ai-run-1000-delivery
description: Produces `runs/<feature-slug>/1000-release-plan.md` and `runs/<feature-slug>/improvement-suggestions.md` from the delivery frame and all prior subagent outputs for the Module 1111 hand-wired factory. NOT for rewriting upstream subagent evidence or accepting risk without a human owner.
tools: Read, Write
---

# INVALID PLACEHOLDER -- DO NOT RUN

Replace this wrapper with your Module 1000 Final Kata spec, an `own+overlay` adaptation, or the
matching fallback spec before the required run.

## Module 1111 subagent overlay

- **Visible subagent slot:** `subagent-slots/1000-delivery.md`
- **Claude adapter:** `.claude/agents/1000-delivery.md`
- **Role:** Management / Delivery
- **Subagent source:** `own` / `own+overlay` / `fallback` / `fallback-after-gap`
- **Reads:** `factory-run-brief.md` if it exists; all prior subagent outputs in `runs/<feature-slug>/`; `transcript.md` if it exists
- **Writes:** `runs/<feature-slug>/1000-release-plan.md` and `runs/<feature-slug>/improvement-suggestions.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** pause if scope, schedule, budget, risk acceptance, or release approval needs owner decision.
- **Fallback-gap instruction:** if your Module 1000 spec is weekly status only and cannot produce a feature release plan, record the gap and use `fallback-specs/1000-delivery.md`.
- **Done when:** the run has a recommendation: adopt for team use, pilot with fixes, or defer; and `improvement-suggestions.md` names one change to validate on the next run.

## Role rules

Paste the role rules from your Management / Delivery Final Kata output here.
