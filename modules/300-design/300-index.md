---
type: role-module
module_id: 300
title: Design & Experience
created: 2026-05-27
last_reviewed: 2026-07-03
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
deep_katas_minutes: 270
total_minutes_wide_only: 225
total_minutes_with_deep: 675
tags: [design, ux, jtbd, journey-mapping, heuristic-review, workshop-facilitation, vibe-coding, validation-plan, ai-feasibility, semantic-risk, governance-gate, prompt-governance, acceptance-criteria, agent-ready-handoff, agent-driven-design, ai-ux-evaluation, synthetic-personas, trust-ux, hitl, error-states, telemetry, ai-risk-register, design-handoff, reference-cases]
---

# Module 300 — Design & Experience

**Focus.** Every team learns to take a real user journey, find where it breaks, redesign it in a workshop, prototype the fix, and hand it off so an AI coding agent can build it — after checking whether AI even belongs in the feature. Designers go further: when AI ships *inside* the product, they run the feature-scope Practitioner bridge: feasibility and data-readiness gate, evidence-traced synthesis, prompt rules, audited concept, conversational paths, AI-aware SPEC and AC, token-bound prototype evidence, trust surface, feedback loop, and AI risk register. For designers this moves the craft from L1 (ad-hoc AI use) to L3 (AI-native); everyone else learns to recognise and consume what a designer produces.

**Deep for:** UX, Visual, Experience Consultant / Service, and Content designers on AI-native delivery teams.

**Total time per learner:**
- Wide path: 45 min Theory + ~120 min katas (8 × 15) + 60 min Final Kata ≈ 3.75h
- Deep path (own role): + 180 min Theory + ~270 min katas (9 × 30) ≈ +7.5h (the Final Kata is universal — done once)

**Objectives**
- **Learn to do:** Wide — redesign a real user journey from evidence into a feasibility-gated, workshop-driven clickable prototype with an agent-ready recommendation pack. Deep — run the AI Practitioner bridge for one contained AI feature, from feasibility gate through agent-ready SPEC, trust surface, risk register, and feedback loop.
- **Skills (role):** JTBD framing + journey/heuristic evidence, AI feasibility gating + AI-aware acceptance criteria, workshop prep/facilitation/synthesis, validation planning + agent-ready handoff.
- **Skills (tooling):** Mermaid journey maps, vision-LLM heuristic review, vibe-coded prototypes (v0 / Lovable / Claude Artifacts), Sheets synthesis, CONTEXT.md + SPEC.md handoff.
- **Outcome:** Wide — a clickable lo-fi prototype + recommendations doc + agent-ready handoff pack. Deep adds an AI Practitioner Bridge Pack: feasibility / governance gate, prompt rules, audited concept, conversational paths, AI-aware SPEC and AC, prototype evidence, trust surface, risk register, and evaluation loop.
- **Tested by:** the Wide kata chain (K 3.W.1 → K 3.W.8) + the Final Kata (K 3.3); Deep adds the specialist series (K 3.D.1 → K 3.D.9).

**Pick your track in 30 seconds:**

| Your role   | Track    | Time                                         |
| ----------- | -------- | -------------------------------------------- |
| Designer    | **Deep** | ~11.25h (Wide foundation + Deep on your role) |
| Anyone else | **Wide** | ~3.75h                                       |

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone who owns the experience surface — how the product looks, reads, and feels to use. Typical titles:

- **UX Designer** — interaction, flows, usability, prototypes.
- **Visual Designer** — visual language, assets, design-system application.
- **Experience Consultant / Service Designer** — end-to-end journeys and service blueprints across touchpoints.
- **Content Designer** — UX writing, tone of voice, microcopy.
- Synonyms across firms: Product Designer · UX/UI Designer · Experience Designer · Interaction Designer · Design Lead.

The test is functional, not the title: do you spend real time deciding how a product is experienced — its flows, visuals, copy, or service journey? If yes, take **Deep**. Everyone else takes **Wide** — you collaborate with a designer, or stand in for one.

### 0.2 — Role description and core duties

The designer owns the surface between *"here's what to build"* and *"here's how it's experienced and how a developer builds it."* The role is accountable for four outcomes; the activities that produce them, in order, are in §0.3:

- **The experience** — flows, interactions, visuals, copy, and the service journey: how the product looks, reads, and feels to use.
- **The evidence behind it** — proof that the design solves a real user problem and works, from research and evaluation rather than opinion.
- **The buildable spec** — the agent-ready handoff (CONTEXT.md + SPEC.md + design tokens) engineering and AI coding agents build from directly.
- **The AI judgment calls** — whether AI belongs at all, the trust surface when it ships in the product, and the audit that stops unchecked AI output from reaching production.

Not owned by this role: implementation, technical architecture, sprint prioritisation, and production sign-off — those are downstream.

### 0.3 — Main processes

Those responsibilities play out across the eight phases of a typical delivery lifecycle, in two bands — *defining the strategic direction* (Frame → Prioritise & Plan) and *delivering at speed & scale* (Design → Operate & Optimise) (activity detail in [1.1 Wide Theory](300-wide-theory.md)):

- **FRAME** (kickoff & setup) — feasibility, problem framing, as-is journey mapping, initial exploration.
- **INVESTIGATE** (research) — user research, personas, JTBD, design-system audit, test planning.
- **DEFINE & VALIDATE** (concept & validation) — ideation, wireframes, clickable prototypes, usability testing.
- **PRIORITISE & PLAN** (synthesis & planning) — iteration on testing insight, prioritisation, project wrap-up, AC drafting.
- **DESIGN** (detailed design) — detailed design, component variants, accessibility audit, the agent-ready spec.
- **DEVELOP** (build & handoff) — design QA, NFR negotiation, build support, handoff.
- **LAUNCH & SCALE** (go-to-market) — launch readiness, onboarding finalisation.
- **OPERATE & OPTIMISE** (post-launch) — feedback loops, performance optimisation, design-system governance.

### 0.4 — Role in SDLC

Design sits **downstream of Product Management & BA** — and, one step further up, **Consulting & SME** — and **upstream of Engineering**. It receives the spec package — **JTBD** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`), user segments, scope boundaries, success metrics, usability ACs, whose business framing traces back to the Consulting & SME **Opportunity Brief** (the business case the feasibility gate reads) — and turns it into prototypes and an agent-ready handoff. The audience contract:

| Your role | You send Design | You expect back |
|---|---|---|
| Product Management & BA | JTBD, user segments, success metrics, usability ACs | Prototypes, design-level ACs, a handoff pack |
| Architecture | Technical environment, constraints | CONTEXT.md aligning data-flow + environment |
| Engineering | What's already built, design-system state | The clickable prototype + SPEC.md + CONTEXT.md + tokens an agent can build from |
| Quality | The "done" shape for AI behaviour | AI-AC (confidence, refusal, latency, disclosure, feedback, negative) + HITL / error states to drive tests |

The most common upstream failure: a feature list arrives instead of a problem statement, and Design solves the wrong problem faster.

### 0.5 — How the role changed with AI (general)

Two shifts, at a high level:

- **Production collapses, validation multiplies.** Asset generation, multi-screen UI concepts, and evaluation cycles drop from hours to minutes — and the time saved buys more validation rounds, not only a faster finish (auditing eats some of it back).
- **Value shifts from pixels to context.** The designer's most valuable output becomes the *context* that lets engineers and AI agents build the right thing — not only the polished file. The concrete L3 artefacts are in §0.7.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the human still owns the design; AI is a copilot. Where AI assists:

- Generating visual assets (icons, illustrations, mood-board images, dummy copy).
- Generating UI concepts and multi-screen flows in greenfield mode.
- AI-accelerated heuristic evaluation and synthetic-persona walkthroughs.
- Drafting copy against a chosen tone of voice.

Stays human at L2 (the lines that don't move): **brand judgment, accessibility from lived experience, ethical trade-offs, controversial UX patterns, strategic IA, sensitive copy, and saying no** to a feature that fails the feasibility check. A designer who uses AI only to generate assets is still operating at L2.

### 0.7 — What changed at L3 (AI-native)

At L3 the work restructures around reusable assets and a continuous loop. The role gains reach; it does not disappear. The concrete shifts:

- **Designer as Context Architect.** The primary output is machine-readable context — CONTEXT.md, SPEC.md, design tokens, Figma MCP context — that agents consume directly, not only a visual file for human readers. Its quality drives code quality more than the pixels do.
- **The Day 1 / Day 2 loop.** **Day 1** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-1-design`) is greenfield concept generation (Figma Make / Lovable / v0); **Day 2** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-2-design`) is production-connected iteration via Figma MCP + Code Connect + tokens. The bridge between them is where most teams lose velocity.
- **Reusable prompt assets.** A structured, versioned project prompt library turns one designer's prompt wins into team capability — the design equivalent of an engineer's rule files.
- **An explicit audit step.** AI-generated assets and UI carry an audit (brand / technical / accessibility / IP) before they enter production; without it, AI UX debt accumulates as silent bugs.
- **New artefacts the role produces:** the agent-ready Design Handoff Pack, and a native-format design role-agent (Skill or sub-agent) that runs the role's work when no designer is on the team.

The Wide path teaches you to *recognise and consume* these artefacts; the Deep path teaches you to *produce* them.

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

> **Practice rule for every kata and the Final Kata:** use a real AI feature from your current project if you have one; otherwise run on **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md`) (the omnichannel-commerce platform whose carry-forward chain you inherit from Product Management & BA). The series anchors on one Meridian feature — the **cross-channel availability / click-&-collect assistant** (the AI surface that tells a shopper whether an item is really in stock at a nearby store). Stay on one subject across all katas so your artefacts compound; switching mid-series breaks the carry-forward chain.

### 3.1 — [Wide Katas](300-wide-katas.md)

K 3.W.1 → K 3.W.8. The superpower you build: *"I took a real user journey, gathered evidence on where it breaks, ran a workshop to redesign it, built a clickable prototype of the fix, and packaged it so an AI coding agent could build it — after checking whether AI even belonged."* Output: a **Journey Redesign Pack** (recommendations doc + clickable prototype) and an **Agent-Ready Handoff** (AI-AC + CONTEXT.md + SPEC.md).

### 3.2 — [Deep Katas](300-deep-katas.md)

K 3.D.1 → K 3.D.9. Specialist output: *an AI Practitioner Bridge Pack for a contained AI feature.* Path: feasibility and scope gate → evidence synthesis + governance gate → prompt rules → audited behavioural concept → conversational happy/sad paths → AI-aware SPEC and AC → token-bound prototype evidence → trust surface + risk register → evaluation and feedback loop.

### 3.3 — [Final Kata](300-final-kata.md)

K 3.3 — author a project-grounded Design role-agent in a native format a teammate can load and run.

---

## 4 — Carry-Forward

Four artefact groups leave this module: two from the Wide series, one from the Deep series, plus the Final-Kata role-agent.

### 4.1 — Journey Redesign Pack (Wide)

- **Artefact name:** Journey Redesign Pack.
- **Source:** Wide katas K 3.W.2 → K 3.W.8 — the journey map + heuristics, the workshop decision, the clickable lo-fi prototype, and the validation plan + 1-pager narrative.
- **Consuming stage(s):**
  - **Architecture** — consumes the journey + NFR-relevant constraints to ground technical options.
  - **Engineering** — consumes the **clickable prototype** it already expects from this module (see the Engineering Wide Theory — **500-ENG:Wide:Theory**, curriculum repo: `./modules/500-eng/500-wide-theory.md`).
  - **Final Assembly Line** — the prototype + recommendations join the portfolio.
- **Format:** Markdown + Mermaid + an HTML/URL prototype — `01-journey-map.md`, `03-decision.md`, `05-mockup.html`, `07-narrative.md`, `07-validation-plan.md`.

### 4.2 — Agent-Ready Handoff (Wide)

- **Artefact name:** Agent-Ready Handoff.
- **Source:** Wide katas K 3.W.5 (AI-AC) + K 3.W.7 (handoff pack).
- **Consuming stage(s):**
  - **Engineering** — consumes CONTEXT.md + SPEC.md as the AI-coding-agent input.
  - **Quality** — uses the AI-AC layer to drive test cases for AI-specific behaviour (confidence, refusal, latency, disclosure, feedback, negative AC).
  - **Architecture** — uses CONTEXT.md to align technical environment + data-flow constraints.
- **Format:** Markdown — `04-ai-ac.md`, `06-context.md`, `06-spec.md`. **Quality bar:** the six-point Definition of Handoff Done from Kata K 3.W.7 — all six must pass before the pack ships.

### 4.3 — AI Practitioner Bridge Pack (Deep)

- **Artefact name:** AI Practitioner Bridge Pack.
- **Source:** Deep katas K 3.D.6 (AI-aware SPEC and AC), K 3.D.7 (prototype evidence), K 3.D.8 (trust surface + risk register), and K 3.D.9 (evaluation / feedback loop), backed by K 3.D.1–5.
- **Consuming stage(s):**
  - **Engineering** — consumes `06-spec-and-ac.md` and `07-code-prototype/` as the build contract and prototype evidence.
  - **Quality** — consumes the AI-AC, HITL / error-state clauses, evaluation probes, and telemetry thresholds from K 3.D.6, K 3.D.8, and K 3.D.9.
  - **Security and Delivery & Project Management** — prospective consumers of the semantic-risk / governance gate, AI Risk Register, and escalation flags *(edge to wire when those modules adopt the canonical frontmatter)*.
- **Format:** Markdown + prototype/code evidence + spreadsheet-ready register — `01-feasibility-and-scope.md`, `02-synthesis-and-governance.md`, `03-prompt-rules.md`, `04-concept-and-audit.md`, `05-conversation-flow.md`, `06-spec-and-ac.md`, `07-code-prototype/`, `08-trust-surface-and-risk-register.md`, `09-eval-and-feedback.md`.

### 4.4 — Design Role-Agent (Final Kata)

- **Artefact name:** Design Role-Agent.
- **Source:** Final Kata K 3.3 (all learners; specialists add the depth-add sections).
- **Consuming stage(s):** **Architecture, Engineering, and Quality** load `.claude/skills/design/` or `.claude/agents/design.md` when no designer is on the team — read in place, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the human-owned design decisions inline as guardrails.
- **Engine guide target:** `.ai-run/guides/development/development-practices.md`, under header `## UI conventions (from Module 300 — Design)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.

---

## 5 — Assessment

A short knowledge check + self-reflection. Run it after you finish reading and practising — it verifies whether the section outcomes landed. Examples use **Case A — Meridian** (the cross-channel availability / click-&-collect assistant).

### Knowledge Check (3 retrieval-practice questions)

1. **(Wide Theory — framing & gate)** What makes a **JTBD** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) statement different from a feature request? Rewrite *"I want the app to show stock faster"* as a JTBD. Then name the two branches of the feasibility gate (AI **in the process** vs AI **in the product**) and one gate question for each.
2. **(Deep Theory — trust & HITL)** What makes something a *gap* in a mental-model audit, versus "users will be confused"? Give one concrete gap for the availability assistant. Then classify three availability-assistant actions as **agent-led / confirm-then-act / human-only**, and explain why classifying *everything* as confirm-then-act defeats the point of the AI.
3. **(Kata / Final Kata — AI-aware AC & handoff)** Name 3 of the 6 AI-specific AC layers and write one **testable** clause for the availability assistant (a number / threshold / observable condition). Why is the **negative AC** ("must NOT") the most expensive one to skip? Then name two of the six checks in the Definition of Handoff Done (K 3.W.7).

<details>
<summary><b>Answer hints</b></summary>

- **(Framing & gate)** A JTBD names a real-world outcome ("When I'm near a store and need an item today, I want to know it's actually on the shelf, so I don't drive over for nothing"), not a solution. Branch 1 (process): is AI permitted for the delivery team? approved tools? sensitive data? Branch 2 (product): is the stock data ready and fresh? regulatory framework? worst case if it's wrong (phantom-stock promise → wasted trip → churn)?
- **(Trust & HITL)** A gap is a specific sentence the user would say that reveals a false assumption ("It said *in stock* so I assumed it was held for me") — not a vague worry. Agent-led: estimate and display availability. Confirm-then-act: place a hold that commits store stock. Human-only: override a "no stock" signal. All-confirm kills the speed benefit — reserve confirmation for irreversible / costly actions and compensate agent-led ones with logging.
- **(AI-aware AC & handoff)** e.g. confidence (`WHEN stock-confidence < 0.7, label "Likely in stock" not "In stock"`), fallback (`WHEN the SAP sync is > 30 min stale, show "Check with store" + store phone`), disclosure ("Estimated from store data" badge). Negative AC: the assistant MUST NOT state an exact unit count or promise a guaranteed hold — the costliest failure is a confident false promise. Definition of Handoff Done includes (any two): ≥ 3 AI-AC refined to component / variant / token / placement / visual gate; CONTEXT.md covers feature + audience + environment + constraints + out-of-scope; SPEC.md lists ≥ 2 components with states + token references; negative AC carried into SPEC.md.

</details>

### Self-Reflection (3 comparison prompts against the L3 standard)

1. In your last project, where did a redesign discussion happen without a **named decision-owner**? What stalled because of it?
2. Of the trust / HITL / error-state surfaces you've seen shipped, which is weakest in a product you use — and what's the concrete next step to fix it?
3. When was the **last time you said no** to a "let's add AI" suggestion that failed the feasibility gate? If never — practice the exact words you'd use next time.
