---
type: module-summary
module: 300-design
track: wide
prerequisites: [10, 20, 100, 200]
time_minutes: 45
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 300 — Design & Experience · Wide Summary

## In a nutshell

Two teams brief the same AI to design the same feature. One hands over "add an AI assistant here"; the other hands over the user's real job, a feasibility verdict, and a spec an agent can read. The design that ships is only as good as the context handed in — **the designer architects intent; the AI executes it**, and the tool changes nothing about that. Design sits after Product Management & BA and before Architecture and Engineering: it turns a framed problem into a clickable prototype and an agent-ready handoff. The Wide path is for every non-designer — you learn to brief a designer, read their handoff, and spot AI-generated design that needs a second look, not to design it yourself.

## Role Context

- **Who it's for.** All non-designers on an AI-native project team.
- **What the role does.** Owns the experience surface — the user's flows, interactions, visuals, copy, and service journey — plus the evidence that the design solves a real problem, the buildable spec engineering and AI agents work from, and the AI judgment calls (whether AI belongs at all, and the audit that keeps unchecked AI output out of production).
- **Where it sits.** Downstream of Product Management & BA, upstream of Engineering. It receives the spec package — the user's job, segments, scope, success metrics, usability ACs — and hands back prototypes, design-level ACs, and an agent-ready handoff that Architecture, Engineering, and Quality build and test against.
- **The L2 → L3 shift.** The L2 designer uses AI to draft assets and first-pass screens and then polishes them by hand; the L3 designer makes the machine-readable context — CONTEXT.md, SPEC.md, design tokens — the primary output an agent builds from, and reviews AI proposals rather than drawing every state.
- **What they don't own.** Implementation, technical architecture, sprint prioritisation, and production sign-off — those sit downstream.

## Why this matters for you

Your team will ship features that AI helped design, and you will be on the hook to brief them, read the handoff, or estimate the build — sometimes to stand in when no designer is in the room. This hour gives you a working picture of the designer's job and where AI changes it in 2026, so you can hand over a brief that comes back built instead of full of questions, and catch AI-generated design that looks finished but isn't before it reaches production.

![Same feature handed over two ways: a four-row comparison of a feature drop that breaks downstream (you hand in "add an AI assistant", a Figma link, the happy path only, and the agent guesses) against a problem-led handoff that builds (the user's real job plus a feasibility verdict, CONTEXT.md and SPEC.md and tokens, every state plus a negative AC, and an agent that builds without follow-up).](diagrams/wide-summary-brief-vs-handoff.svg)

## Topic recap

The track runs in ten short blocks — here's each in brief.

- **Jobs-To-Be-Done (Block 1).** Users hire a product for an outcome, not a feature: "When [context], as a [user], I want [goal], so that [benefit]." A feature list with no job behind it builds the wrong thing faster, and the outcome clause has to name a real-world result — "I want a fast app" is a solution, not a job.
- **Journey map (Block 2).** A visual story of the user's steps, each tagged with a specific emotion, to find where the experience breaks down worst — usually the worst-emotion step, not the busiest one. The pain-points row is written as How-Might-We questions so the map hands straight to ideation; AI drafts it from a story, but lived experience fills the emotion layer.
- **Heuristic evaluation (Block 3).** A structured UI check against Nielsen's 10 usability heuristics, where a vision-capable AI runs a first pass on screenshots in minutes. Make it name the heuristic *and* quote the screen element, or discard the finding — AI produces plausible false positives.
- **Lo-fi prototyping (Block 4).** A rough, clickable version of one redesigned flow that demonstrates the change rather than looking shippable; v0, Lovable, Claude Artifacts, or paper all work. Put "rough, no branding" in the prompt — these tools polish by default, and polish shifts attention from whether it works to how it looks.
- **Task-based validation (Block 5).** Test by asking users to *do* tasks — "show me how you'd check whether this is in stock near you" — not for opinions, which only reveal politeness. Rule of thumb: five "show me how you'd…" prompts per test.
- **Tone of voice (Block 6).** Half of an experience is the words — labels, buttons, empty states, error copy. A tone of voice is a short, reusable description of how the product speaks so every screen stays consistent; AI drafts copy fast in a voice you set, but "make it friendly" isn't a voice — name the rules.
- **States (Block 7).** Every screen has empty, loading, error, and content-specific edge states, not only the happy path — and AI generates the success state by default and silently skips the rest. A screen with only the success state is a demo, not a feature, so the handoff SPEC must list every state.
- **AI feasibility check (Block 8).** At the start, decide two separate things: should AI be in the *product* (data readiness, regulation, worst case if it's wrong), and may the team use AI tools *in the process* (approved tools, sensitive data, permission). Conflating them — or treating "the client wants AI" as the answer — is where AI features fail after launch.
- **Agent-ready handoff (Block 9).** At L3 the handoff is machine-readable: CONTEXT.md (feature in one sentence, audience, environment, hard constraints, out-of-scope) plus SPEC.md (components, states, design tokens, acceptance criteria). An approved coding agent should build from both without follow-up; your part is to supply the inputs and read the outputs well enough to estimate the build.
- **When to escalate (Block 10).** Brand judgment, accessibility from lived experience, ethical trade-offs, controversial UX patterns, strategic information architecture, sensitive copy, and saying no to an AI feature stay human-owned. Anything touching visual language, design-system governance, or the production SPEC.md should involve a specialist before it ships.

![The discovery-to-handoff arc as six stages on one feature — frame the job and gate the AI, map the journey to find the worst moment, run a workshop that closes one named decision, build a rough clickable prototype, validate with tasks not opinions, and package the agent-ready handoff — over a band noting that AI drafts each step but every output passes a human audit, and brand, accessibility, ethics, and "no" stay human-owned.](diagrams/wide-summary-design-arc.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| design tokens | Named, reusable style values (colour, spacing, type) referenced by name in the handoff so code and design stay in sync. |
| AI-AC | The six AI-specific [acceptance-criteria](modules/000-glossary.md#acceptance-criteria) clauses — confidence, refusal/fallback, latency, disclosure, feedback, and negative — each one testable. |
| [HITL](modules/000-glossary.md#human-in-the-loop-hitl) | Human-in-the-loop — a person reviews or approves an AI action before it takes effect. |
| [MCP](modules/000-glossary.md#mcp-model-context-protocol) | Model Context Protocol — the standard that lets an AI tool read live data and tools (e.g. a Figma library) directly instead of from a paste. |
| [Day 1 / Day 2 design](modules/000-glossary.md#day-1-design) | Day 1 is fast greenfield AI concept generation; [Day 2](modules/000-glossary.md#day-2-design) is the production-connected loop against the real design system. |
| vibe coding | Generating a working UI from a plain-language prompt with a tool like v0, Lovable, or Claude Artifacts. |
| [NFR](modules/000-glossary.md#nfr) | Non-Functional Requirement — a quality target (speed, accessibility, reliability) the design must meet. |

## Key takeaways

1. Brief with a problem and a success metric, not a feature — "add an AI assistant" makes the designer guess and solve the wrong job faster.
2. Run the two-branch feasibility check before building: should AI be in the product, and may the team use AI tools at all — "the client asked" is a driver in the rationale, not the answer.
3. A handoff isn't done until every state and the negative AC ("must NOT…") are written down — a Figma link is reference, not the build contract, and that gap becomes your rework.
4. AI drafts; a human gate — the audit — stands between every AI-generated asset or screen and production, because hallucinated component names and missing error states are silent UX debt.
5. A workshop has to close a named decision with an owner; "align on the approach" leaves the room with Post-its and no commitment, and the real call then happens off-record.