---
type: role-module
module_id: 400
title: Architecture
created: 2026-05-30
last_reviewed: 2026-06-01
status: review
role_focus: [solution-architect, software-architect, technical-architect, enterprise-architect]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300]
consumes_from: [100, 200, 300]
carries_forward_to: [500, 600, 800, 1000, 1111]
wide_theory_minutes: 45
wide_katas_minutes: 120
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 150
total_minutes_wide_only: 225
total_minutes_with_deep: 555
tags: [architecture, c4, adr, nfr, design-patterns, options-first, integration-contracts, adversarial-review, ai-native-architecture, agent-contracts, governance, mcp, fitness-functions, cost-aware-orchestration, reference-cases]
---

# Module 400 — Architecture

**Focus:** Equip every team to take an ambiguous problem to a defensible architecture — generate real options, choose one with evidence, draw the C4 pack, record the decisions, set measurable budgets, and stress-test the result — driving AI through the workflow and catching what it consistently gets wrong. For architects, it moves the craft from L2 (AI as a diagram generator) to L3 (AI-native architecture: agent-readable decisions, automation agents, and an AI-native architecture layer with fallbacks).

**Deep for:** Solution, Software, Technical, and Enterprise architects on AI-native delivery teams.

**Total time per learner:**
- Wide path: 45 min Theory + ~120 min kata series (8 × 15) + 60 min Final Kata ≈ 3.75h
- Deep path (own role): + 180 min Theory + ~150 min kata series (5 × 30) ≈ +5.5h (Final Kata is universal — done once)

The architect produces the materials the rest of the team — and its AI tools — consume every day: context, options, diagrams, decisions, contracts, and budgets. The L3 distinction for this role is twofold: **decisions become agent-readable constraints** (an ADR whose Agent-Readable Summary stops a coding agent from quietly reversing it), and **the architect ships automation** — impact-analysis, governance-conformance, handoff, and documentation agents that run the role's recurring work, plus an AI-native architecture layer designed with fallbacks. This module trains you to produce both — and to consume them well when an architect hands them to you.

**Objectives**
- **Learn to do:** take an ambiguous problem to a chosen architecture — generate options, choose one with evidence, draw the C4 pack, record decisions, set NFR budgets, and run a fresh-session pre-mortem (Wide); build the architecture-automation agents and design the AI-native architecture layer with fallbacks (Deep).
- **Skills (role):** framing inputs and generating conceptual options; trade-off-based decisions recorded as ADRs; structuring the solution (C4, integration contracts, pattern placement); NFR budgeting and adversarial review.
- **Skills (tooling):** Mermaid C4 + sequence diagrams, four-layer context doc, comparison matrix, ADR template, NFR budget table, fresh-session pre-mortem, agent-contract authoring (Deep).
- **Outcome:** a Meridian Architecture Pack (context, options, C4, integration contract, ADRs, patterns, NFR budgets, pre-mortem); the Deep path adds four architecture-automation agents and an AI-native architecture pack with fallbacks.
- **Tested by:** the Wide kata chain (K 4.W.1 → K 4.W.8) + the Final Kata (K 4.3); the Deep path adds the specialist kata series (K 4.D.1 → K 4.D.5).

**Pick your track in 30 seconds:**

| Your role | Track | Time |
| --------- | ----- | ---- |
| Architect | **Deep** | ~9.25h (Wide foundation + Deep on your role) |
| Anyone else | **Wide** | ~3.75h |

---

## Table of Contents

- [0 — Role Context](#0--role-context)
- [1 — Theory](#1--theory)
  - [1.1 — Wide Theory](400-wide-theory.md) (for everyone, ~45 min)
  - [1.2 — Deep Theory](400-deep-theory.md) (for architects, ~180 min)
- [2 — Materials and Links](400-materials-links.md)
- [3 — Practice](#3--practice)
  - [3.1 — Wide Katas](400-wide-katas.md) — K 4.W.1–8 (~120 min)
  - [3.2 — Deep Katas](400-deep-katas.md) — K 4.D.1–5 (~150 min)
  - [3.3 — Final Kata](400-final-kata.md) — K 4.3 (~60 min)
- [4 — Carry-Forward](#4--carry-forward)
- [5 — Assessment](#5--assessment)

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone who owns the shape of the solution — how the system is structured, how its parts integrate, and which decisions are load-bearing. Common job titles:

- **Solution Architect** — end-to-end solution shape across systems and integrations.
- **Software Architect** — structure and patterns inside the application boundary.
- **Technical Architect** — technology selection, NFRs, and delivery-time technical guidance.
- **Enterprise Architect** — standards, governance, and cross-program coherence.
- Common synonyms across firms: Application Architect · Cloud Architect · Principal Engineer (architecture-leaning) · Tech Lead (on smaller teams).

If your title varies, the test is functional: do you decide how a system is structured — its boundaries, integrations, and the decisions that are expensive to reverse? If yes, the **Deep** track covers you. Everyone else takes the **Wide** track: you collaborate with an architect (or stand in for one) on AI-native work.

### 0.2 — Role description and core duties

The architect owns the space between *"here's what to build"* and *"here's how it's structured and why."* In observable verbs:

- **Mines** context — turns a prose brief into structured, agent-readable constraints across the business, product, engineering, and regulatory layers.
- **Generates** options — produces genuinely different ways to solve a problem before committing to one.
- **Decides** with evidence — scores options against constraints and records the choice as ADRs that survive contact with a fresh AI session.
- **Structures** the solution — C4 diagrams, dependency graphs, integration contracts.
- **Budgets** the non-functionals — measurable latency, cost, quality, reliability, and security & compliance targets owned by named containers.
- **Stress-tests** the design — adversarial pre-mortems before production runs the experiment for you.
- **Researches** prior art — studies how other EPAM teams solved similar problems and brings those patterns into the current engagement, querying the internal [MCP server](../000-glossary.md#mcp-server)s now open to every employee instead of starting each problem from scratch.

What this role does *not* own: final ownership of the production code, the sprint backlog, or production sign-off. Those belong downstream in Engineering. On many teams the architect is also the most senior engineer on the project and is hands-on in the code every day — the carve-out is about where final accountability sits, not about staying out of the codebase.

### 0.3 — Main processes

Architecture work recurs across an EPAM delivery project as five activities (detailed in the Wide and Deep Theory):

- **Discovery** — context review, existing-system assessment, constraint and dependency identification, risk analysis.
- **Solution structure** — diagrams, boundaries, dependency and flow modelling, integration contracts.
- **Decisions** — option generation, trade-off analysis, ADRs, pattern selection.
- **Non-functional requirements** — performance, reliability, security, and cost quality attributes as budgets.
- **Governance, handoff & AI architecture** — standards, conformance, impact analysis, documentation from models, the AI-native architecture layer (specialist depth), and — where the architect holds admin access — provisioning and monitoring the team's AI tooling and infrastructure (who gets which tools, which model access, and at what scope).

### 0.4 — Role in SDLC

Architecture sits **downstream of Design (Module 300) and PROD/BA (Module 200)** and **upstream of Engineering (Module 500)**. It receives the redesigned journey, the agent-ready handoff, and the requirements; it produces the structure, decisions, and budgets the build runs against. The audience contract:

| Your role | You send Architecture | You expect back |
|---|---|---|
| Design (M300) | Redesigned journey, CONTEXT.md, agent-ready handoff | A C4 pack + integration contracts that honour the experience |
| PROD/BA (M200) | Requirements, scope, success metrics | NFR budgets traceable to the requirements |
| Engineering (M500) | What's already built, the repo state | C4 + ADRs + NFR budgets + patterns an AI coding agent can build against |
| Quality (M600) | "Done" shape for the system | NFR budgets with test approaches that drive the test plan |

The most common upstream failure: a solution arrives named in the brief, and Architecture skips the actual job — generating and choosing between options.

### 0.5 — How the role changed with AI (general)

AI collapsed the cost of producing architecture *materials* — a C4 diagram, a first-draft ADR, an NFR table, a pattern list are minutes of work now, not hours. It amplified the architect's reach: three options explored in the time one used to take, a fresh-session pre-mortem on demand. And it shifted the deliverable — a decision is no longer a PDF a human reads once, but an agent-readable constraint a coding agent reads on every invocation. The work that stays is the judgment: which problem, which option, which risk to accept.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the architect still owns the architecture; AI is a copilot. Where AI assists: generating C4 and sequence diagrams from a description, drafting ADRs and NFR tables, listing candidate patterns, summarising a brief into context. Stays human at L2: the option choice, the trust-boundary and PCI-scope decisions, the accept-vs-reject verdict on a trade-off, and saying no to a design that fails its budget. An architect who uses AI only to draw diagrams is operating at L2.

### 0.7 — What changed at L3 (AI-native)

At L3 the work restructures around agent-readable artefacts and automation. The role gains reach; it does not disappear. The concrete shifts:

- **Decisions as constraints.** ADRs carry an Agent-Readable Summary that stops a coding agent reversing the decision; governance becomes rule-file content, not a SharePoint PDF.
- **The architect ships agents.** Impact-analysis, governance-conformance, handoff, and documentation agents run the role's recurring work — the specialist authors the contracts, not the one-off reports.
- **The architect co-builds the AI Factory.** Beyond shipping their own role-agents, the architect helps the team stand up the project's [AI Factory](../000-glossary.md#ai-factory) — the shared agentic delivery pipeline the whole team runs against — and owns the technical side of it: which platform capabilities to build, how the role-agents chain, and who provisions and monitors access to them. Seniority and a broad view of the client's architecture and ways of working are usually what put the architect in the best position to see how to stand it up.
- **An AI-native architecture layer.** When AI ships inside the product, the architect designs the component map, request flow, fallback/degradation, cost and rate-limit architecture, observability, and security — failure-mode design is first-class.
- **New artefacts the role produces:** the agent-readable Architecture Pack, the four architecture-automation agents, and a native-format Architecture role-agent.

The Wide path teaches you to *recognise and consume* these artefacts. The Deep path teaches you to *produce* them.

---

## 1 — Theory

| Path | File | Time |
|------|------|------|
| Wide (all learners) | [400-wide-theory.md](400-wide-theory.md) | ~45 min |
| Deep (architects) | [400-deep-theory.md](400-deep-theory.md) | ~180 min |

---

## 2 — [Materials and Links](400-materials-links.md)

Required materials, internal EPAM knowledge, external references, and the Meridian reference-case task menu live in [400-materials-links.md](400-materials-links.md).

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** use a real architecture problem from your current project if you have one; otherwise run on **[Case A — Meridian](../001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer)** (the omnichannel-commerce platform whose carry-forward chain you inherit from the Design module). Stay on one subject across all katas so your artefacts compound; switching mid-series breaks the carry-forward chain.

### 3.1 — [Wide Katas](400-wide-katas.md)

K 4.W.1 → K 4.W.8. Superpower: *"I took an ambiguous problem, generated real architectural options, chose one with evidence, drew the C4 pack, recorded the decisions, set measurable budgets, and only then tried to break it."* Chains into the **Meridian Architecture Pack** — context, options, C4 + integration contract, ADRs, patterns, NFR budgets, and a fresh-session pre-mortem.

### 3.2 — [Deep Katas](400-deep-katas.md)

K 4.D.1 → K 4.D.5. Specialist outcome: *four architecture-automation agents plus an AI-native architecture pack with fallbacks* — an impact-analysis agent, a governance-conformance agent, a handoff-pack generator, a documentation-from-models agent, and the Phase 3 AI-system architecture (component map, request flow, fallback chain, cost, observability, security).

### 3.3 — [Final Kata](400-final-kata.md)

K 4.3 — author a project-grounded Architecture role-agent in a native format another teammate can load and run on a fresh design question.

---

## 4 — Carry-Forward

Three artefacts leave this module: the Wide-series Architecture Pack, the Deep-series automation agents + AI-native architecture pack, and the Final-Kata role-agent.

### 4.1 — Meridian Architecture Pack (Wide)

- **Artefact name:** Architecture Pack.
- **Source:** Wide katas K 4.W.1 → K 4.W.8 — context, options, C4 + integration contract, ADRs, patterns, NFR budgets, pre-mortem.
- **Consuming stage(s):**
  - **Module 500 (Engineering)** — consumes the C4 + ADRs + patterns as the build contract, and the ADR Agent-Readable Summaries as coding-agent constraints.
  - **Module 600 (QA)** — consumes the NFR budgets (each with a test approach) to drive the test plan.
  - **Module 800 (Infrastructure & Operations)** — consumes the C4 containers, NFR budgets (availability, reliability, cost), and resilience patterns (Bulkhead, Circuit Breaker) to shape deployment topology, the AI gateway, and operational SLOs.
  - **Module 1111 (Final Assembly)** — the pack is part of the portfolio.
- **Format:** Markdown + Mermaid — `meridian-arch-pack/` with `00-discovery-context.md`, `00-options.md`, `01-context.mmd`, `02-containers.mmd`, `03-flow-instore-cart.mmd`, `03-deps.mmd`, `03-integrations.md`, `04-adr-001..003.md`, `05-patterns.md`, `06-nfrs.md`, `07-adversarial.md`.

### 4.2 — Architecture Automation Agents + AI-Native Pack (Deep)

- **Artefact name:** Architecture Agents, plus the Phase 3 AI-native architecture pack.
- **Source:** Deep katas K 4.D.1–4 (the four agents) and K 4.D.5 (the AI-system architecture).
- **Consuming stage(s):**
  - **Module 500 (Engineering)** — the governance-conformance and impact-analysis agents run against PRs; the AI-native pack grounds AI-feature implementation.
  - **Module 900 (Security)** — prospective consumer of the trust-boundary and security sections of the AI-native pack *(edge to wire when Security adopts 400 in its `consumes_from`)*.
  - **Module 1000 (Management)** — the impact-analysis agent feeds change-control reporting.
  - **Module 1111** — the agents join the agent roster.
- **Format:** Markdown agent contracts — `meridian-arch-agents/arch-impact/`, `governance-check/`, `handoff-gen/`, `docs-gen/`, and `phase3-ai-arch/`.

### 4.3 — Architecture Role-Agent (Final Kata)

- **Artefact name:** Architecture Role-Agent.
- **Source:** Final Kata K 4.3 (all learners; specialists add the depth-add sections).
- **Consuming stage(s):** **Modules 500–600** load `.claude/skills/architecture/` or `.claude/agents/architecture.md` when no architect is on the team — read in place, not transformed. **Module 1111** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the human-owned architecture decisions inline as guardrails.
- **Engine guide target:** `.ai-run/guides/architecture/architecture.md`, under header `## NFR budgets, integration patterns, ADR shape (from Module 400 — Architecture)`. This is the authoritative chain mapping; the spec's chain:rules delimiter attributes mirror it; on disagreement this line wins.
- **Optional stand-in override (Deep only):** `tech-lead-reviewer` — Module 1111 decision-router gates `spec.approved`, `plan.approved`; escalation triggers map to its verdict.

---

## 5 — Assessment

A short knowledge check + self-reflection per track. Run it after you finish reading and practising — it verifies whether the section outcomes landed. Examples use **Case A — Meridian**.

### Wide track assessment (~10 min)

### Knowledge Check (3 retrieval-practice questions)

1. **(Options before diagrams)** Why does this module generate options *before* drawing any C4 — what does the architect lose by drawing the first idea the AI suggests? Name one load-bearing dimension on which three Meridian inventory-bridge options could genuinely diverge.
2. **(Decisions as constraints)** What makes an ADR's Agent-Readable Summary a *constraint* rather than a *label*? Rewrite "We use Kafka" as a constraint a coding agent could not accidentally reverse.
3. **(Budgets & stress-test)** Name the five NFR families and write one testable budget for Meridian's EU checkout. Then explain why an adversarial review must run in a *fresh* AI session.

<details>
<summary><b>Answer hints</b></summary>

- **(Options before diagrams)** Drawing the first idea skips the actual architectural job — comparing genuinely different shapes and choosing one with evidence; you inherit the AI's default instead of a defended decision. A real divergence dimension: synchronous SAP reads vs an event-driven read model hydrated via Kafka vs a bought cross-channel inventory service (they differ on latency, operability, and cost).
- **(Decisions as constraints)** A label restates the choice; a constraint tells a tool what *not* to do. e.g. "All cross-service ordering/inventory events transit Kafka with the Outbox pattern; do not introduce direct synchronous calls between Order, Cart, and Inventory services."
- **(Budgets & stress-test)** Latency, cost, quality, reliability, security & compliance. e.g. "Cart-to-checkout p95 < 1500ms in the EU including PSD2 SCA, tested by a nightly synthetic checkout per region." A fresh session has not seen the design rationale, so it breaks the artefacts instead of defending them.

</details>

### Self-Reflection (2 questions)

1. In your last project, where did a design get drawn before the options were really compared? What did choosing the first idea cost?
2. What's one architecture decision you've made that an AI coding agent could quietly reverse today — and how would you write its Agent-Readable Summary to stop that?

### Deep track assessment (~15 min)

### Knowledge Check (3 retrieval-practice questions)

1. **(Governance as handoff)** What turns a governance document into a governance *handoff* an agent actually obeys? Name the three required downstream handoffs for the Deep kata series.
2. **(Agent as component)** Name the six sections of an agent contract and the two that most often fail review. Why does a missing cost ceiling matter more for an agent than for a microservice?
3. **(AI-native architecture)** For Meridian's Phase 3 LLM personalization, name the three failure modes an AI request flow must design for and one fallback for each. Why does an AI architecture without an eval pipeline reduce to "we added an LLM"?

<details>
<summary><b>Answer hints</b></summary>

1. A handoff is a one-paragraph constraint in the repo (rule file), read by the agent on every invocation and updated when the architecture changes — not a PDF read once. Required: AI Engineer, AI QA, AI DevOps agents.
2. Purpose, Inputs, Outputs, Constraints, Observability, Dependencies. The two that fail: a missing cost ceiling and a missing scope boundary. An agent has variable, non-deterministic cost — without a ceiling a single invocation can run up an unbounded bill a microservice never would.
3. Model down → cache or fallback model; model slow → tighter timeout + degraded response; model returns junk → output validator + human escalation. Without an eval pipeline you cannot tell whether the LLM is getting better or worse, so you cannot govern it.

</details>

### Self-Reflection (3 questions)

- Pick one anti-pattern from the Deep Theory. Have you or your team hit it in the past 6 months? What would you do differently now?
- Of the four architecture-automation agents, which would save your team the most time this quarter — and what is the one human-owned decision it must always escalate?
- When did you last design a fallback for an AI feature *before* it shipped? If never — name the first failure mode you'd design for on your current product.
