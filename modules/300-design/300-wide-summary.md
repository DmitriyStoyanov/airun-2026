---
type: module-summary
module: 300-design
track: wide
prerequisites: [10, 20, 100, 200]
time_minutes: 45
last_reviewed: 2026-06-15
---

# Module 300 — Design & Experience · Wide Summary

## What this Wide track is about

Before AI, a designer handed engineering a Figma file and a verbal walkthrough, and the build started from someone's interpretation of it. On an AI-native team the deliverable changes: the designer hands over machine-readable context — a journey, acceptance criteria, and a `CONTEXT.md` + `SPEC.md` an AI coding agent builds from directly — after first checking whether AI even belongs in the feature. This track gives every non-designer a working picture of that job so you can brief a designer well, read their handoff fluently enough to estimate the build, spot AI-generated design that needs a second look, and cover the basics yourself when no specialist is in the room. The one idea to carry: **the designer architects intent; the AI executes it — so what ships is only as good as the context you hand in, not the tool you used.** It's for everyone who works with a designer (engineering, product, QA, delivery) or stands in for one.

## What you'll learn

- **Frame** a real user need as a [Jobs-To-Be-Done](../000-glossary.md#jobs-to-be-done) statement — an outcome, not a feature request — and run the two-branch AI-feasibility gate to a Yes / Conditional / No verdict before any screen is designed.
- **Map** a user journey from evidence, tagging each step with an emotion to find the worst moment, and run an AI-assisted heuristic review that names the heuristic *and* quotes the screen element.
- **Prepare and run** a generative workshop that closes one named decision with a single owner, then synthesise the result into a committed change.
- **Write** the six AI-specific acceptance criteria — confidence, refusal/fallback, latency, disclosure, feedback, and the negative "must NOT" clause — each testable.
- **Build** a rough clickable lo-fi prototype of the redesigned flow in a vibe-coding tool (v0 / Lovable / Claude Artifacts) and draft a task-based validation plan.
- **Package** an agent-ready handoff (`CONTEXT.md` + `SPEC.md` + tokens) and judge whether a handoff you receive is complete enough to build from.
- **Identify** common failure modes from your seat — a Figma-only handoff, hallucinated component names, an AI feature with no error states, a workshop with no decision to close.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [Jobs-To-Be-Done (JTBD)](../000-glossary.md#jobs-to-be-done) | The real-world outcome a user hires the product for, written "When [situation], I want [motivation], so I can [outcome]" — never a UI property. |
| Journey map | The user's steps through a service, each tagged with an emotion; the redesign target is the worst emotion, not the most clicks. |
| Heuristic evaluation | A structured UI check against Nielsen's 10 usability heuristics; a vision-capable AI runs a first pass on screenshots in minutes. |
| Workshop facilitation | A session that closes at least one named decision with a single owner — diverge with "How Might We", converge on impact × effort. |
| Lo-fi prototyping | A rough, clickable version of one flow that demonstrates the change rather than looking shippable. |
| Task-based validation | Testing by asking users to *do tasks* ("show me how you'd…"), not give opinions; ~5 task questions per test. |
| AI feasibility gate | Two independent gates — AI *in the process* (can the team use AI?) and AI *in the product* (should AI appear here?) — that must both pass. |
| Agent-ready handoff | A machine-readable [`CONTEXT.md`](../000-glossary.md#contextmd) + [`SPEC.md`](../000-glossary.md#specmd) + design tokens an AI coding agent builds from without follow-up questions. |
| AI-aware acceptance criteria | Six testable clauses for AI behaviour: confidence, refusal/fallback, latency, disclosure, feedback, and the negative ("must NOT") AC. |
| [Day 1 / Day 2 design](../000-glossary.md#day-1-design) | Day 1 is greenfield concept generation (Figma Make / Lovable / v0); [Day 2](../000-glossary.md#day-2-design) is the production-connected loop via Figma MCP + Code Connect + tokens. |

## Core claims

1. Design is evidence-first: a journey map is a hypothesis to be wrong in interesting ways, and a heuristic review surfaces UX debt cheaply before you commit to user research.
2. The feasibility gate has two separate branches with separate permissions, data, and risks — conflating "can we use AI" with "should AI be in the product" is where AI features fail three months after launch.
3. Output quality tracks context quality instantly: a thin or contradictory brief produces a confident, plausible, wrong design the same minute, so the most valuable designer output is the context, not the pixels.
4. The handoff isn't done until `CONTEXT.md` + `SPEC.md` + tokens pass the Definition of Handoff Done — a Figma link in Slack costs engineering 3–5 hours of interpretation and the AI coding agent can't read it at all.
5. AI accelerates production (asset generation, UI variants, evaluation), not judgment — brand decisions, lived-experience accessibility, ethical trade-offs, and saying no to a feature stay human-owned, and delegating them to AI is an anti-pattern to flag.
6. Every generation step needs an explicit audit (brand / technical / accessibility / IP); skip it and AI UX debt piles up downstream as broken states, hallucinated component names, and missing edge cases.
