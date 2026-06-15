---
type: module-summary
module: 300-design
track: deep
prerequisites: [10, 20, 100, 200]
time_minutes: 180
last_reviewed: 2026-06-15
---

# Module 300 — Design & Experience · Deep Summary

## What this Deep track is about

A polished happy path is the easy half of an AI feature. The half that decides whether users keep trusting it — what shows when the model is unsure, when it refuses, when it's slow, when it's wrong — usually gets deferred to "edge cases" and bolted on after launch. This track is for UX, Visual, Service, and Content designers who own that surface: you learn to design the trust layer (confidence, citations, refusal, [human-in-the-loop](../000-glossary.md#human-in-the-loop-hitl) checkpoints, and an honest error state for every failure mode), to write production-grade SPEC slices an AI coding agent builds once instead of iterating on for a week, and to log who owns each AI risk. The anchor extends the Wide one: **the designer architects intent and the AI executes it — so the trust surface, the handoff, and the risk register are only as good as the context and judgment you put into them.** Twelve sub-skills are organised Intermediate → Advanced → Expert, with the in-product trust surface (Skill 6) as the spine of the Deep kata series.

## What you'll learn

- **Write** reproducible [Promptframes](../000-glossary.md#promptframe) (Role / Context / Style / Scope / Constraints) and govern them in a versioned, project-scoped prompt library so one designer's win becomes team capability.
- **Run** the two-branch feasibility gate on any AI-touched engagement, apply an input filter to a thin brief, and push it back rather than guess.
- **Generate and audit** service blueprints, visual assets, and full-UI Day 1 concepts — each generation step paired with its brand / technical / accessibility / IP audit before it enters production work.
- **Audit** the user's mental model — naming five concrete gaps as sentences the user would actually say ("it said *in stock* so I assumed it was held for me"), ranked by disappointment impact.
- **Design** trust artifacts that differ in *strategy* not styling, a human-in-the-loop flow classifying every action as agent-led / confirm-then-act / human-only, and four failure-mode error states — emitting a testable AI-AC clause from each.
- **Produce** a production-grade `SPEC.md` slice for one trust component (all states, token references, props, negative AC carried verbatim) that passes the Definition of SPEC Done.
- **Build** a clickable trust/HITL prototype and a one-page AI risk register with a single named owner per row and the top 3 escalated to product/legal.
- **Recognise and intervene** on the ten anti-patterns at depth and protect the seven human-owned decisions from AI-shortcutting.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [Promptframe](../000-glossary.md#promptframe) | A five-slot reusable prompt (Role / Context / Style / Scope / Constraints) that gives any teammate a similar-quality output. |
| Prompt library governance | One versioned, project-scoped library structured by use case, with a one-line review gate before a prompt hits production. |
| Input filter | The discipline of naming exactly what a brief is missing (goal, constraints, metric, data freshness, worst-case) and returning it for rework. |
| Synthetic persona testing | Prompting an AI to role-play a user segment and walk the prototype as cheap pre-validation — a filter before real users, never a replacement. |
| [AI service blueprinting](../000-glossary.md#service-blueprint) | Drafting a four-lane blueprint (user actions / frontstage / backstage / support) by prompt, then auditing for missing steps (Scenario A only). |
| Mental-model audit | Naming the gaps between what the user assumes the AI can do and what it actually does, each written as the user's own sentence. |
| Trust artifacts | Confidence indicators, source/citation cues, and refusal states — three *strategy*-distinct variations, not three colours. |
| [Human-in-the-loop (HITL)](../000-glossary.md#human-in-the-loop-hitl) | Classifying each AI action as agent-led, confirm-then-act, or human-only by reversibility and cost — confirmation reserved for costly/irreversible actions. |
| AI error states | A screen per failure mode (model-wrong / slow / refusing / gibberish), each naming the issue plainly and offering a next step — a path, not an apology. |
| Confidence bands | Score ranges (≥0.85 / 0.65–0.84 / 0.40–0.64 / <0.40) that each drive a concrete UI treatment; never surface a bare number. |
| Definition of SPEC Done | The five-check cargo-cult test (state model, error/edge states, latency budget, fallback contract, token/component binding) every screen-level SPEC must pass. |
| Production SPEC slice | A component spec an AI coding agent builds once — exact design-system IDs, variants, token names, state triggers, linked and negative AC. |
| Day 1 → Day 2 bridge | The step that evaluates each generated component against the production system (exists in Code Connect? correct tokens?) before connecting it to the pipeline. |
| AI risk register | Ethical / usability / accessibility risks scored likelihood × impact, each with a mitigation and a single role-owner; top 3 escalated to product/legal. |

## Core claims

1. Trust fails at the gap between assumed and actual capability — the mental-model audit is a liability-mapping exercise, not a UX nicety, and "it said *in stock* so I assumed it was held for me" is a churn event you name before a customer does.
2. Three trust variations must differ in strategy (placement, prominence, copy approach), not styling — a confidence cue that appears only when confidence is low teaches a different mental model than one that's always on.
3. Classifying everything as "confirm-then-act" defeats the AI — reserve confirmation for costly or irreversible actions and compensate agent-led ones with logging.
4. Every AI error state needs a path, not an apology: name the issue plainly → offer a next step → never use technical jargon ("call the store, or reserve where we *can* confirm" beats "Something went wrong").
5. A `SPEC.md` that *looks* done but carries no decisions is cargo-cult — failing the five-check test moves ambiguity downstream where it costs an order of magnitude more; the trust surface is the most likely to be specced loosely because it feels "soft".
6. An AI risk register where every row is owned by "the team" is a wish list — each risk needs a single role-owner who can be asked "is the mitigation done?", and a missing owner or mitigation blocks launch sign-off.
7. Project scope is L3; org-scale infrastructure (token systems, org-wide MCP, cross-team prompt governance) is Tier 2 DesignOps — flag and brief it from one seat, don't try to own it.
