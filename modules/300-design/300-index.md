---
type: role-module
module_id: 300
title: Design & Experience
created: 2026-05-27
last_reviewed: 2026-06-01
status: review
role_focus: [ux-designer, visual-designer, service-designer, content-designer]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200]
consumes_from: [100, 200]
carries_forward_to: [400, 500, 600, 1000, 1111]
wide_theory_minutes: 45
wide_katas_minutes: 120
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 180
total_minutes_wide_only: 225
total_minutes_with_deep: 585
tags: [design, ux, jtbd, journey-mapping, heuristic-review, workshop-facilitation, vibe-coding, validation-plan, ai-feasibility, acceptance-criteria, agent-ready-handoff, agent-driven-design, ai-ux-evaluation, synthetic-personas, trust-ux, hitl, error-states, ai-risk-register, design-handoff, reference-cases]
---

# Module 300 — Design & Experience

**Focus:** Equip every team to redesign a real user journey from evidence into a clickable prototype and an agent-ready handoff — gating AI before it's built, and (for designers) designing the trust, transparency, and [human-in-the-loop](../000-glossary.md#human-in-the-loop-hitl) surface when AI ships inside the product. For designers, it moves the craft from L1 (ad-hoc AI use) to L3 (AI-native design).

**Deep for:** UX, Visual, Experience Consultant / Service, and Content designers on AI-native delivery teams.

**Total time per learner:**
- Wide path: 45 min Theory + ~120 min kata series (8 × 15) + 60 min Final Kata ≈ 3.75h
- Deep path (own role): + 180 min Theory + ~180 min kata series (6 × 30) ≈ +6h (Final Kata is universal — done once)

The designer turns lived evidence into a redesigned journey, a clickable prototype, and machine-readable context — a [SPEC.md](../000-glossary.md#specmd), a [CONTEXT.md](../000-glossary.md#contextmd), and an agent-ready handoff that AI coding agents consume directly. The L3 distinction for this role is twofold: **the designer as Context Architect** (the handoff is a queryable surface whose quality determines code quality more than the pixels do) and, when AI ships in the product, **the designer as the owner of the trust surface** — confidence, citations, refusal, human-in-the-loop, and error states. This module trains you to produce both — and to consume them well when a designer hands them to you.

**Objectives**
- **Learn to do:** redesign a real user journey from evidence into a feasibility-gated, workshop-driven clickable prototype with an agent-ready recommendation pack (Wide); design the trust / HITL / error surface and AI risk register for an AI feature (Deep).
- **Skills (role):** JTBD framing + journey/heuristic evidence, AI feasibility gating + AI-aware acceptance criteria, workshop prep/facilitation/synthesis, validation planning + agent-ready handoff.
- **Skills (tooling):** Mermaid journey, vision-LLM heuristic review, vibe-coding prototype (v0 / Lovable / Claude Artifacts), Sheets synthesis, CONTEXT.md + SPEC.md handoff.
- **Outcome:** a clickable lo-fi prototype + recommendations doc + agent-ready handoff pack (Wide); the Deep path adds a trust / HITL prototype + AI risk register + a production SPEC.md slice.
- **Tested by:** the Wide kata chain (K 3.W.1 → K 3.W.8) + the Final Kata (K 3.3); the Deep path adds the specialist kata series (K 3.D.1 → K 3.D.6).

**Pick your track in 30 seconds:**

| Your role  | Track    | Time                                          |
| ---------- | -------- | --------------------------------------------- |
| Designer   | **Deep** | ~9.75h (Wide foundation + Deep on your role)  |
| Anyone else | **Wide** | ~3.75h                                        |

---

## Table of Contents

- [0 — Role Context](#0--role-context)
- [1 — Theory](#1--theory)
  - [1.1 — Wide Theory](300-wide-theory.md) (for everyone, ~45 min)
  - [1.2 — Deep Theory](300-deep-theory.md) (for designers, ~180 min)
- [2 — Materials and Links](300-materials-links.md)
- [3 — Practice](#3--practice)
  - [3.1 — Wide Katas](300-wide-katas.md) — K 3.W.1–8 (~120 min)
  - [3.2 — Deep Katas](300-deep-katas.md) — K 3.D.1–6 (~180 min)
  - [3.3 — Final Kata](300-final-kata.md) — K 3.3 (~60 min)
- [4 — Carry-Forward](#4--carry-forward)
- [5 — Assessment](#5--assessment)

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone who owns the experience surface — how the product looks, reads, and feels to use. Common job titles:

- **UX Designer** — interaction, flows, usability, prototypes.
- **Visual Designer** — visual language, assets, design-system application.
- **Experience Consultant / Service Designer** — end-to-end journeys and service blueprints across touchpoints.
- **Content Designer** — UX writing, tone of voice, microcopy.
- Common synonyms across firms: Product Designer · UX/UI Designer · Experience Designer · Interaction Designer · Design Lead.

If your title varies, the test is functional: do you spend material time deciding how a product is experienced — its flows, visuals, copy, or service journey? If yes, the **Deep** track covers you. Everyone else on the team takes the **Wide** track: you collaborate with a designer (or stand in for one) on AI-native work.

### 0.2 — Role description and core duties

The designer owns the surface between *"here's what to build"* and *"here's how it's experienced and how a developer builds it."* In observable verbs:

- **Frames** feasibility — whether AI belongs in the process, the product, or neither (the gate this module opens with).
- **Researches** users and journeys — personas, JTBD, service blueprints, heuristic and usability evaluation.
- **Envisions** the experience — concepts, wireframes, clickable prototypes, generated UI.
- **Specifies** design-level acceptance criteria — component, variant, token, state, and visual gate on top of behavioural AC.
- **Hands off** an agent-ready pack — CONTEXT.md + SPEC.md + design tokens + asset references an AI coding agent consumes directly.
- **Evaluates** AI-augmented output — auditing generated assets, UI, and AI-feature behaviour before it reaches production.

What this role does *not* own: implementation, the technical architecture, prioritisation of the sprint, or production sign-off. Those belong downstream.

### 0.3 — Main processes

Designer work maps to the seven phases of a typical delivery lifecycle (detailed in [1.1 Wide Theory](300-wide-theory.md)):

- **FRAME** (Kickoff & Setup) — feasibility, problem framing, journey mapping (as-is), initial exploration.
- **INVESTIGATE** (Research) — user research, personas, JTBD, design-system audit, test planning.
- **ENVISION** (Concept & Prototype) — ideation, wireframes, clickable prototypes, usability testing.
- **ANALYZE & DEFINE** (Synthesis) — iteration on testing insight, project wrap-up, AC drafting.
- **DESIGN & DEVELOP** (Detailed Design & Handoff) — detailed design, component variants, accessibility audit, design QA, handoff.
- **LAUNCH & SCALE** (Go-to-Market) — launch readiness, onboarding finalisation.
- **OPERATE & OPTIMISE** (Post-launch) — feedback loops, performance optimisation, design-system governance.

### 0.4 — Role in SDLC

Design sits **downstream of Product Management & BA** and **upstream of Engineering**. It receives the spec package — [JTBD](../000-glossary.md#jobs-to-be-done), user segments, scope boundaries, success metrics, usability ACs — and turns it into prototypes and an agent-ready handoff. The audience contract:

| Your role | You send Design | You expect back |
|---|---|---|
| Product Management & BA | JTBD, user segments, success metrics, usability ACs | Prototypes, design-level ACs, a handoff pack |
| Architecture | Technical environment, constraints | CONTEXT.md aligning data-flow + environment |
| Engineering | What's already built, design-system state | The clickable prototype + SPEC.md + CONTEXT.md + tokens an agent can build from |
| Quality | "Done" shape for AI behaviour | AI-AC (confidence, refusal, latency, disclosure, feedback, negative) + HITL/error states to drive tests |

The most common upstream failure: a feature list arrives instead of a problem statement, and Design solves the wrong problem faster.

### 0.5 — How the role changed with AI (general)

Two shifts, at a high level:

- **Production collapses, validation multiplies.** Asset generation, multi-screen UI concepts, and evaluation cycles drop from hours to minutes — and the time saved buys more validation rounds, not only a faster finish (audit time eats some of the savings back).
- **Value shifts from pixels to context.** The designer's most valuable output becomes the *context* that lets engineers and AI agents build the right thing — not only the polished visual file. What that restructuring looks like — and the new artefacts it produces — is the L3 story in §0.7 below.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the human still owns the design; AI is a copilot. Where AI assists:

- Generating visual assets (icons, illustrations, mood-board images, dummy copy).
- Generating UI concepts and multi-screen flows in greenfield mode.
- AI-accelerated heuristic evaluation and synthetic-persona walkthroughs.
- Drafting copy against a chosen tone of voice.

Stays human at L2 (the lines that do not move): **brand judgment**, **accessibility from lived experience**, **ethical trade-offs**, **controversial UX patterns**, **strategic IA**, **sensitive copy**, and **saying no** to a feature that fails the feasibility check. A designer who uses AI only to generate assets is operating at L2.

### 0.7 — What changed at L3 (AI-native)

At L3 the work restructures around reusable assets and a continuous loop. The role gains reach; it does not disappear. The concrete shifts:

- **Designer as Context Architect.** The primary output is machine-readable context — CONTEXT.md, SPEC.md, design tokens, Figma MCP context — that agents consume directly, not only a visual file for human readers.
- **The Day 1 / Day 2 loop.** [Day 1](../000-glossary.md#day-1-design) is greenfield concept generation (Figma Make / Lovable / v0); [Day 2](../000-glossary.md#day-2-design) is production-connected iteration via Figma MCP + Code Connect + tokens. The bridge between them is where most teams lose velocity.
- **Reusable prompt assets.** A project-level prompt library (structured, versioned) turns one designer's prompt wins into team capability — the design equivalent of an engineer's rule files.
- **An explicit audit step.** AI-generated assets and UI carry an audit (brand / technical / accessibility / IP) before they enter production; without it, AI UX debt accumulates as silent bugs.
- **New artefacts the role produces:** the agent-ready Design Handoff Pack, and a native-format design role-agent (Skill or sub-agent) that runs the role's work when no designer is on the team.

The Wide path teaches you to *recognise and consume* these artefacts. The Deep path teaches you to *produce* them.

---

## 1 — Theory

| Path | File | Time |
|------|------|------|
| Wide (all learners) | [300-wide-theory.md](300-wide-theory.md) | ~45 min |
| Deep (designers) | [300-deep-theory.md](300-deep-theory.md) | ~180 min |

---

## 2 — [Materials and Links](300-materials-links.md)

EPAM design repositories (AI Design Skill Matrix, Design Outcome Templates, Design Playbooks), platform anchors (CodeMie · DIAL · LEAP · Prompts Library), the external tool list, and the reference-case task menu.

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** use a real AI feature from your current project if you have one; otherwise run on **[Case A — Meridian](../001-reference-cases.md)** (the omnichannel-commerce platform whose carry-forward chain you inherit from Product Management & BA). The series anchors on one Meridian feature — the **cross-channel availability / click-&-collect assistant** (the AI surface that tells a shopper whether an item is really in stock at a nearby store). Stay on one subject across all katas so your artefacts compound; switching mid-series breaks the carry-forward chain.

### 3.1 — [Wide Katas](300-wide-katas.md)

K 3.W.1 → K 3.W.8. Superpower: *"I took a real user journey, gathered evidence on where it breaks, ran a workshop to redesign it, built a clickable prototype of the fix, and packaged it so an AI coding agent could build it — checking first whether AI even belonged."* Chains into a **Journey Redesign Pack** (recommendations doc + clickable prototype) plus an **Agent-Ready Handoff** (AI-AC + CONTEXT.md + SPEC.md).

### 3.2 — [Deep Katas](300-deep-katas.md)

K 3.D.1 → K 3.D.6. Specialist outcome: *a clickable prototype + risk register for an AI-powered feature, with trust / transparency / human-in-the-loop designed into the surface* — mental-model audit → trust artifacts → HITL flow → error states → stitched prototype → AI risk register, with a production SPEC.md slice for one trust component.

### 3.3 — [Final Kata](300-final-kata.md)

K 3.3 — author a project-grounded Design role-agent in a native format another teammate can load and use.

---

## 4 — Carry-Forward

Five artefacts leave this module: two from the Wide series, two from the Deep series, plus the Final-Kata role-agent.

### 4.1 — Journey Redesign Pack (Wide)

- **Artefact name:** Journey Redesign Pack.
- **Source:** Wide katas K 3.W.2 → K 3.W.8 — the journey map + heuristics, the workshop decision, the clickable lo-fi prototype, and the validation plan + 1-pager narrative.
- **Consuming stage(s):**
  - **Architecture** — consumes the journey + NFR-relevant constraints to ground technical options.
  - **Engineering** — consumes the **clickable prototype** it already expects from this module (see `500-eng/500-wide-theory.md`).
  - **Final Assembly Line** — the prototype + recommendations are part of the portfolio.
- **Format:** Markdown + Mermaid + an HTML/URL prototype — `01-journey-map.md`, `03-decision.md`, `05-mockup.html`, `07-narrative.md`, `07-validation-plan.md`.

### 4.2 — Agent-Ready Handoff (Wide)

- **Artefact name:** Agent-Ready Handoff.
- **Source:** Wide katas K 3.W.5 (AI-AC) + K 3.W.7 (handoff pack).
- **Consuming stage(s):**
  - **Engineering** — consumes CONTEXT.md + SPEC.md as the AI-coding-agent input.
  - **Quality** — uses the AI-AC layer to drive test cases for AI-specific behaviour (confidence, refusal, latency, disclosure, feedback, negative AC).
  - **Architecture** — uses CONTEXT.md to align technical environment + data-flow constraints.
- **Format:** Markdown — `04-ai-ac.md`, `06-context.md`, `06-spec.md`. **Quality bar:** the six-point Definition of Handoff Done from Kata K 3.W.7 — all six must pass before the pack ships.

### 4.3 — AI Trust/HITL Prototype + Risk Register (Deep)

- **Artefact name:** AI Trust/HITL Prototype, with a production SPEC.md slice, plus the AI Risk Register.
- **Source:** Deep katas K 3.D.5 (prototype + production SPEC slice) and K 3.D.6 (risk register), backed by K 3.D.1–4.
- **Consuming stage(s):**
  - **Engineering** — consumes the production SPEC slice for one trust component as a build contract.
  - **Quality** — consumes the HITL/error-state AC clauses emitted in K 3.D.3–4.
  - **Security and Delivery & Project Management** — prospective consumers of the AI Risk Register *(edge to wire when those modules adopt the canonical frontmatter)*.
- **Format:** a Figma/URL prototype + `04-spec-slice.md` + `05-risk-register.xlsx`.

### 4.4 — Design Role-Agent (Final Kata)

- **Artefact name:** Design Role-Agent.
- **Source:** Final Kata K 3.3 (all learners; specialists add the depth-add sections).
- **Consuming stage(s):** **Architecture, Engineering, and Quality** load `.claude/skills/design/` or `.claude/agents/design.md` when no designer is on the team — read in place, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the human-owned design decisions inline as guardrails.
- **Engine guide target:** `.ai-run/guides/development/development-practices.md`, under header `## UI conventions (from Module 300 — Design)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.

---

## 5 — Assessment

A short knowledge check + self-reflection per track. Run it after you finish reading and practising — it verifies whether the section outcomes landed. Examples use **Case A — Meridian** (the cross-channel availability / click-&-collect assistant).

### Wide track assessment (~10 min)

### Knowledge Check (3 retrieval-practice questions)

1. **(Framing & gate)** What makes a [JTBD](../000-glossary.md#jobs-to-be-done) statement different from a feature request? Rewrite *"I want the app to show stock faster"* as a JTBD. Then name the two branches of the feasibility gate (AI **in the process** vs AI **in the product**) and one gate question for each.
2. **(Evidence & workshop)** A journey map without one thing is only a flowchart — what must every step capture, and why does it change the redesign? Then explain why a workshop with *no decision to make* is only a meeting.
3. **(AI-aware AC & handoff)** Name 3 of the 6 AI-specific AC layers and write one **testable** clause for the availability assistant (a number / threshold / observable condition). Why is the **negative AC** ("must NOT") the most expensive one to skip?

<details>
<summary><b>Answer hints</b></summary>

- **(Framing & gate)** JTBD names a real-world outcome ("When I'm near a store and need an item today, I want to know it's actually on the shelf, so I don't drive over for nothing"), not a solution. Branch 1 (process): is AI permitted for the delivery team? approved tools? sensitive data? Branch 2 (product): is the stock data ready/fresh? regulatory framework? worst-case if it's wrong (phantom-stock promise → wasted trip → churn)?
- **(Evidence & workshop)** Every step needs the user's **emotion / friction** (not only the action) — that's what surfaces *where to redesign*. A workshop must close at least one open decision (e.g. "show estimated availability with confidence, or hide it until confirmed?"); otherwise it produces no convergence.
- **(AI-aware AC & handoff)** e.g. confidence (`WHEN stock-confidence < 0.7, label "Likely in stock" not "In stock"`), fallback (`WHEN the SAP sync is > 30 min stale, show "Check with store" + store phone`), disclosure ("Estimated from store data" badge). Negative AC: the assistant MUST NOT state an exact unit count or promise a guaranteed hold — the costliest failure is a confident false promise.

</details>

### Self-Reflection (2 questions)

1. In your last project, where did a redesign discussion happen without a **named decision-owner**? What stalled because of it?
2. What's **one thing you'll do differently** next time AI is proposed for a feature — before any pixels get drawn?

### Deep track assessment (~15 min)

### Knowledge Check (3 retrieval-practice questions)

1. **(Mental model & trust)** What makes something a *gap* in a mental-model audit, versus "users will be confused"? Give one concrete gap for the availability assistant. Then explain why three trust-artifact variations must differ in **strategy**, not styling — name three trust patterns you'd vary.
2. **(HITL & error states)** Classify three availability-assistant actions as **agent-led / confirm-then-act / human-only**, and explain why classifying *everything* as confirm-then-act defeats the point of the AI. Then write next-step error copy for the "model isn't sure" state (name the issue + offer a path — no "something went wrong").
3. **(AC refinement & risk)** Name the 6 design-refinement slots that turn a behaviour-level AI-AC into a design-level one. Then name the 3 risk categories in an AI risk register and explain why every risk needs a **single owner role**, not "the team."

<details>
<summary><b>Answer hints</b></summary>

1. A gap is a specific sentence the user would say that reveals a false assumption ("It said *in stock* so I assumed it was held for me") — not a vague worry. Trust variations differ in strategy: *placement* (inline vs on-tap), *prominence* (always-on confidence vs only-when-low), *copy strategy* (hedge vs exact-source). Three patterns: citations/source, confidence indicator, refusal / "not sure" state.
2. Agent-led: estimate and display availability. Confirm-then-act: place a hold that commits store stock. Human-only: override a "no stock" signal. All-confirm kills the speed benefit — reserve confirmation for irreversible / costly actions, and compensate agent-led actions with logging. Error copy: "We can't confirm stock at this store right now — call the store, or reserve at a store we *can* confirm."
3. Component · Variant · Colour token · Typography · Placement · Visual gate. Risk categories: ethical, usability, accessibility. Single owner because "the team" owns nothing — an unowned mitigation never ships; a named role can be asked "is it done?"

</details>

### Self-Reflection (3 questions)

- Pick one anti-pattern from the ten in [1.2 Deep Theory](300-deep-theory.md). Have you or your team hit it in the past 6 months? What would you do differently now to intervene?
- Of the trust / HITL / error-state surfaces you designed in the Deep katas, which is weakest in a product you've shipped — and what's the concrete next step to fix it?
- When was the **last time you said no** to a "let's add AI" suggestion that failed the feasibility gate? If never — practice the exact words you'd use next time.
