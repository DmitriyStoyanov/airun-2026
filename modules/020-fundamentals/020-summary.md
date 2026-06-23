---
type: module-summary
module: 020-fundamentals
track: foundation
prerequisites: ["010"]
time_minutes: 277
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 020 — AI-Native SDLC Fundamentals · Summary

## In a nutshell

Two teams buy the same AI licences. Six months later one is faster as a team and can prove it; the other has a few fast individuals, no shared prompts, and no ROI answer for leadership. The difference is not the tools — it is the operating model. This module gives every delivery role the shared vocabulary, the maturity diagnostic, and the cost intuition to move a team from "we use AI" to "we deliver with AI." The anchor for the whole module: **L3 (AI-native) is an operating model, not a toolset — installing tools makes you a team with tools; L3 is when those tools run inside a defined process that produces versioned artefacts with measured outcomes across all roles.** It is the second of three foundation modules and it is for all ten delivery roles.

## Where this sits

- **What it covers.** The shift from AI-Assisted to AI-Native delivery (Software 3.0, L2 → L3 as an operating model), the AI Factory and why artefacts are the unit of delivery, the five-dimension AI Maturity Matrix, how individual gains become team and org gains, the seven anti-patterns that block progress, ten shared terms, and the full four-pillar AI Factory framework.
- **Who it's for.** All ten delivery roles — Consulting/SME, Product/BA, Design, Architecture, Engineering, Quality, Data, Infrastructure, Security, and Delivery — at any starting maturity. It is role-neutral but technical: the goal is fluency in the operating model, not deep AI expertise.
- **Where it sits in the program.** The middle of three foundation modules (010 → 020 → 030), ahead of the ten role modules (100–1000) and the 1111 Assembly Line. It consumes the running case and baseline picked in Onboarding and carries its vocabulary and maturity framing forward into every later module.
- **The shift it sets up.** From AI helping individuals in side chats (L2) to AI embedded in how the team delivers — shared artefacts, defined metrics, and Champions in every role (L3).

## Why this matters for you

In 2026 the question is no longer whether to use AI — it is why your team is not getting the results others report. That is almost always an operating-model gap, not a tooling one, and you cannot close a gap you cannot name. This module gives you the words and the diagnostic to name it: where your team actually sits, what is blocking the next level, and what a realistic 30-day move looks like. Every role uses the same vocabulary here, so it is also what lets a BA, an engineer, and a QA talk about the same "agent" or "context" without talking past each other.

![AI-Assisted versus AI-Native compared across five rows — unit of work, AI output, prompts and skills, measurement, and where AI knowledge lives — showing the same tools producing different operating models](diagrams/summary-assisted-vs-native.svg)

## Topic recap

The Theory runs in eight short blocks plus a wrap-up — here's each in brief.

- **Why this matters right now (Block 0).** Sets the framing: in 2026 the conversation is about the operating model, not tooling, and most teams plateau after 3–6 months with faster individuals but flat team velocity and no metrics. Introduces the ten delivery roles the course is built for and three baseline questions you answer with data by Block 3.
- **AI-Native vs AI-Assisted (Block 1).** Software has passed through three paradigms — 1.0 explicit code, 2.0 learned weights, 3.0 natural-language programs — so prompts, specs, and skills are now software artefacts. AI-Assisted and AI-Native teams use the same tools but differ in how they are organized; L3 is an operating model, and Commodity (proven, L2) capabilities are the foundation Novel (experimental, L3) ones are built on.
- **The AI Factory and artefacts (Block 2).** The AI Factory is EPAM's model for AI-native delivery: a reusable, stage-aware, artefact-driven system spanning every SDLC stage, not only coding. The key shift is that artefacts — reviewed, committed, versioned outputs — not chats or prompts, are the unit of delivery. This block also covers the spec-spend vs run-spend cost shape (you pay once to specify, cheaply many times to run) and context engineering as the foundation under good output.
- **The AI Maturity Matrix (Block 3).** Maturity is scored on five independent dimensions — AI Capabilities, Reusability, AI Champions, Performance Tracking, and DAU — each at L1, L2, or L3, and read as a profile rather than a single average. Includes a token-economy sub-signal that verifies the Capabilities score and worked examples of uneven and fragile profiles.
- **Individual vs team vs org gains (Block 4).** AI gains exist at three levels and do not aggregate automatically: individual gains come quickly but are non-transferable, team gains are the primary unit the matrix measures, and organizational gains are durable but require governance. A team is only as mature as what it can deliver consistently regardless of who is in the room.
- **Anti-patterns that block progression (Block 5).** Seven named anti-patterns, each tied to the maturity transition it blocks — Artefact Hoarding, Tool Cargo Cult, Individual Hero/Team Zero, Anecdote as Metric, Chat as Delivery, Babysitting the Agent, and Largest Model by Default. The first group blocks L1 → L2; the cost-shaped ones block L2 → L3.
- **Shared vocabulary: ten terms (Block 6).** The minimum shared language for cross-role work — agent, sub-agent, context window, evaluator, RAG, orchestration, memory, artefact, prompt caching, and token budget — plus two emerging interfaces (agentic browser, voice mode). Terminology drift between roles is a silent source of misalignment, so these are defined to be used precisely.
- **The AI Factory in depth (Block 7).** Widens Block 2's pipeline view into the full four-pillar framework: Delivery Plan (a 3 × 3 stages-by-actors matrix), Environment (six shared primitives — skill, subagent, hook, command, context files, rule), People (five role profiles scored on eight competencies), and Team Trajectory (an eight-week ramp with four dated milestones). The pillars are interdependent, not stackable.
- **Wrap-up and bridge to kata (Block 8).** Closes the loop on the three opening questions and names the seven load-bearing ideas the rest of the bootcamp builds on, then hands off to the three katas — model-selection note, shared prompt/skill template, and maturity gap analysis.

![The AI Maturity Matrix as a grid: five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, DAU) each with its L1, L2, and L3 label, read as a profile rather than an average](diagrams/summary-maturity-matrix.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [AI Factory](modules/000-glossary.md#ai-factory) | EPAM's operating model for AI-native delivery — a reusable, stage-aware, artefact-driven system across the whole SDLC. |
| [AI Maturity Matrix](modules/000-glossary.md#ai-maturity-matrix) | The five-dimension, three-level model you score your team against to find its profile. |
| L1 / L2 / L3 | At Risk (occasional individual use) / Baseline (AI-assisted, >50% of work) / Frontier (AI-native, agentic across roles). |
| [AI Champion](modules/000-glossary.md#ai-champion) | A hands-on senior practitioner with a mandate to make a role capable of AI delivery — and partially redundant within 90 days. |
| DAU (daily active usage) | The share of the team that actually uses AI tools every working day — the simplest adoption signal. |
| [Agent](modules/000-glossary.md#agent) | An LLM that plans, acts, observes, and decides its next step in a loop — not a single prompt-response. |
| [RAG](modules/000-glossary.md#rag-retrieval-augmented-generation) | Retrieval-Augmented Generation — pulling project documents at query time to ground the model's answer in real data. |
| [Prompt caching](modules/000-glossary.md#prompt-prefix-caching) | Marking a stable prompt prefix so reuse is charged at a fraction of the input price. |

## Key takeaways

1. You cannot reliably run Novel (L3) capabilities without first mastering Commodity (L2) ones — L2 is the foundation L3 is built on, not a stage to skip.
2. Artefacts, not chats or prompts, are the unit of delivery — if AI output mattered to your work, it has to exist somewhere reviewable, versioned, and reusable.
3. Read maturity as a profile across all five dimensions, not as one average — a 2.0 with a lone Champion and no metrics is a fragile L2 that drops to L1 the moment that person leaves.
4. The team, not the individual, is the unit that counts — a team with one L3 person and four L1 people is an L1 team, because maturity is what you can deliver regardless of who is in the room.
5. Costs follow the artefact graph — spec spend is paid once by a human, run spend many times by agents at cache and batch discounts; long interactive sessions where a spec should run unattended are the signal you are paying for the Factory without operating it.
6. Name the anti-pattern before you fix it — most stalled teams are blocked by one of the seven, and the fix is usually a process decision (share the prompt, define two metrics), not a new tool.
