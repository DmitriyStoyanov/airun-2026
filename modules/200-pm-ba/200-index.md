---
type: role-module
module_id: 200
title: Product Management & BA
created: 2026-05-26
last_reviewed: 2026-06-16
status: review
role_focus: [product-manager, product-owner, business-analyst]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100]
consumes_from: [100]
carries_forward_to: [300, 400, 500, 600, 700, 800, 900, 1000, 1111]
wide_theory_minutes: 45
wide_katas_minutes: 120
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 330
total_minutes_wide_only: 225
total_minutes_with_deep: 735
tags: [product-management, business-analysis, product-vision, requirements, executable-spec, acceptance-criteria, ai-eval-card, traceability, prioritization, decision-memory, okrs, prd, reference-cases]
---

# Module 200 — Product Management & BA

**Focus:** Turn the validated opportunity into the executable spec the rest of the SDLC builds against — product and solution framing, AI-native requirements (behaviour over output, non-determinism), acceptance criteria with embedded eval criteria, and a traceability chain that survives every handoff. Applies on every project (classic delivery, GenAI delivery, strategy engagements alike); spec discipline gains new dimensions when the system itself contains AI.

**Deep for:** Product Managers, Product Owners, Business Analysts (and the expanded BA roles — Feature Owner, Product Owner-as-BA, embedded analyst).

**Total time per learner:**
- Wide path: 45 min Theory + 120 min Katas (8 × 15) + 60 min Final Kata ≈ 3.75h
- Deep path (own role): + 180 min Theory + 330 min Katas (11 × 30) ≈ +8.5h (Final Kata is universal — done once)

This is where opportunity becomes executable. If the spec is bad, the agents downstream produce fast garbage — quickly, confidently, and at scale. PROD/BA is the highest-impact station in an L3 SDLC because everything after it amplifies what happens here: a falsifiable **acceptance criterion** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) downstreams into a design, a test, and an eval; an ambiguous one downstreams into three different guesses. The L3 distinction for this role is **spec-as-contract** — executable, evaluable, traceable artefacts that humans and agents act on together — backed by **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) that compounds across quarters instead of evaporating. This module trains you to produce that contract, and to consume it well when someone hands one to you.

**Objectives**
- **Learn to do:** take one feature from a framed opportunity to a developer-ready spec pack — vision, personas, stories with AI-native acceptance criteria, a prioritised backlog, a one-page PRD, a traceability matrix, and a release-readiness/communication pack (Wide); author the specialist spec-and-eval pack — golden set, eval rubric, AI Eval Cards, DoR/DoD, and an eval-gated release brief — for a feature on your own project (Deep).
- **Skills (role):** product & solution framing, AI-native requirements with falsifiable acceptance criteria, evaluator-driven prioritisation and traceability, Decision Memory authoring.
- **Skills (tooling):** AI spec/story drafting, adversarial critique in a fresh session, Mermaid journey maps, RICE/WSJF spreadsheets, AI Eval Cards, eval platforms (Promptfoo / Braintrust / LangSmith), `decision-NNN.md`.
- **Outcome:** one-page PRD + traceability matrix + release-readiness/communication pack on Case A — Meridian (Wide); the Deep path adds the specialist eval pack (golden set, rubric, AI Eval Cards, DoR/DoD, release brief); a PROD/BA role-agent spec (Final Kata).
- **Tested by:** the Wide kata chain K 2.W.1–8 + the Final Kata K 2.3; the Deep path adds K 2.D.1–11.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone who turns a validated problem into something a team — human or agent — can build and verify. Common job titles:

- **Product Manager (PM)** — owns product-level direction: vision, strategy, prioritisation, outcome ownership.
- **Product Owner (PO)** — owns the backlog and the "ready for sprint" call in a Scrum delivery.
- **Business Analyst (BA)** — owns requirements depth: elicitation, current/future/gap analysis, business rules, detailed spec.
- **Expanded BA roles** — **Feature Owner** (owns one feature end-to-end), **BA-as-PO** (backlog when no embedded PM), **BA-as-Analyst** (the metrics layer when there's no dedicated data analyst).
- Common synonyms across firms: Requirements Lead · Systems Analyst · Product Analyst · Solution Analyst · Functional Consultant · Technical Product Manager.

If your title varies, the test is functional: do you spend material time deciding *what* gets built and writing it down so others can act on it without re-asking you? If yes, this module covers you. The PM and BA disciplines are taught together because at L3 they converge — both produce executable, evaluable, traceable artefacts that agents and humans consume from the same repo.

### 0.2 — Role description and core duties

The PROD/BA owns the surface between *"we should solve this"* and *"here is exactly what to build and how we'll know it worked."* In observable verbs:

- **Frames** the product and solution — what kind of product this is (mobile app, service, agent, automation, decision-support) and which capabilities it offers.
- **Specifies** the executable spec: user stories, **acceptance criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`), **eval criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`), business rules, **non-functional requirements** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`).
- **Validates** the spec against real and synthetic signal before engineering invests — the three-stage loop (synthetic → prototype → metrics).
- **Prioritises** the backlog (frameworks inform; the human decides) and maintains the **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) from opportunity → spec → design → tests → production signal.
- **Records** scope decisions, rejected alternatives, and rationale in **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) so the team's reasoning compounds.

What this role does *not* own: implementation, the UI visual design (Design owns the pixels; PROD/BA owns the usability *requirements*), the technical architecture (PROD/BA states the requirements *of* the architecture, not the architecture), and production sign-off. Those belong downstream.

### 0.3 — Main processes

The recurring workflows this role runs:

- **Vision & strategy framing** — produce the one-paragraph Product/Solution Vision that sits above the spec and survives iterations; ground it in **OKRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) and a **north star metric** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#north-star-metric`).
- **Elicitation** — the prepare / conduct / confirm discipline that produces the requirements the spec rests on.
- **Requirements analysis** — current state → future state → gap analysis; conflict detection across sources before they reach engineering.
- **Spec co-creation** — draft the executable spec with AI as a synthesis-and-challenge partner; embed eval criteria at spec time.
- **Backlog refinement & prioritisation** — cluster, de-dupe, size, and rank; enforce the "ready for sprint" checklist.
- **Estimation & sprint planning** — team-velocity-grounded sizing; surface the dependency map and critical path before commit.
- **Traceability & change control** — keep the chain intact across iterations; version the spec; manage scope change against a baseline.
- **Validation** — synthetic-user panels, functional prototypes, and live experiments, in that order.
- **Rollout & communication** — release-scope alignment, demos, stakeholder notifications, release notes, spec updates.
- **Outcome auditing** — close the loop from production signal back to the spec; decide what a metric movement *means*.

### 0.4 — Role in SDLC

PROD/BA sits **downstream of Consulting/SME** and **upstream of every build role**. It receives the **Opportunity Brief** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-brief`) (value hypothesis, ROI hypothesis, risk-gate verdict, business context) and turns it into the spec package the rest of the SDLC consumes. The central audience contract — what you send PROD/BA and what you get back:

| Your role | You send PROD/BA | You expect back |
|---|---|---|
| Consulting/SME | Opportunity brief, business context, stakeholder map | Validated problem, prioritised opportunity |
| Design | Usability signals, pattern reuse, prior research | **JTBD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`), user segments, scope boundaries, success metrics |
| Architecture | Technical non-negotiables, existing systems | Behavioural spec + proposed AI capabilities + open questions |
| Engineering | Feasibility signals, what's already built | Acceptance criteria evaluable by **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) |
| Quality | Test-signal availability, "done" shape | Eval rubrics embedded at spec time, not after |
| Data | Behavioural data inventory, what's measurable | Spec-stated metrics + data dependencies |
| Infra | NFR constraints, operational reality | Spec-stated operational requirements |
| Security | Threat-model implications, compliance constraints | AI capability scope + trust requirements |
| Management | Velocity and capacity signals | Portfolio-rollup spec + eval criteria for tracking |

The single most common upstream failure: a PM hands a *feature list* instead of a *problem statement*. If that happens, discovery wasn't done — and Design and Engineering will solve the wrong problem faster.

### 0.5 — How the role changed with AI (general)

Two shifts, at high level:

- **Shift 1 — AI accelerates the requirements work itself.** Story drafting from transcripts, requirements synthesis, **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) generation, stakeholder summaries, Decision Memory authoring. This applies on every project — classic, GenAI, strategy alike. The PROD/BA's day moves from typing requirements to supervising AI drafts and holding the line on quality.
- **Shift 2 — when the system being specified contains AI, the spec takes on new dimensions.** Eval criteria are embedded in the spec (not produced later by QA); the PM proposes which AI capabilities the product offers and at what autonomy; acceptance criteria describe *behaviour* (distributions, refusal contracts, quality thresholds) because there are no exact-string ACs for non-deterministic outputs.

What collapsed: the mechanical drafting that used to fill a PROD/BA's week. What amplified: synthesis throughput, validation speed, and the ability to build a functional prototype in hours instead of waiting weeks for a dev spike. What survived and got more valuable: judgement — problem selection, scope trade-offs, "good enough to ship," and the calibration to tell fluent AI output from correct AI output.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the human still owns the spec; AI is a copilot. Where AI assists:

- Drafting user stories and acceptance criteria from interview notes and transcripts.
- Multi-source synthesis (tickets, surveys, workshop notes) into one structured input.
- Generating the first-pass traceability matrix and stakeholder/RACI matrix.
- Summarising for stakeholders; drafting Decision Memory entries from meeting notes.

Stays human at L2 (the lines that do not move): **scope and trade-offs**, **prioritisation** (frameworks rank; the human decides), **ethical boundaries** on what gets built, and **"good enough to ship."** A PM who uses AI only for spec-writing is operating at L2.

### 0.7 — What changed at L3 (AI-native)

At L3 the work restructures around reusable assets and a continuous loop. The role gains reach; it does not disappear. The concrete shifts:

- **Spec-as-asset.** Spec libraries and requirement templates by feature type turn individual spec-writing skill into team capability — the PROD/BA equivalent of an engineer's rule files.
- **Evaluator-driven requirements.** Write the eval rubric *before* the feature spec, then structure the spec so the rubric applies. The eval is the acceptance criterion for non-deterministic features.
- **Continuous discovery, not episodic.** Discovery runs as a parallel track alongside delivery — a weekly rhythm of signal processing, synthetic validation, and one real user touchpoint — instead of restarting at each project kickoff.
- **The PROD/BA operating model.** Four blocks name the L3 daily workflow: **Context Engineering** (curating the inputs that make spec-drafting agents accurate), **Spec Co-Creation** (AI as synthesis-and-challenge partner, not ghost-writer), **Agentic Prototyping** (throwaway prototypes that validate specs before engineering invests), and **Outcome Auditing** (closing the loop from production signal back to spec).
- **A shared context repo.** **PM Context Pack** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) + a version-controlled `/context /specs /decisions` directory the whole team loads into AI — the PM is usually the right person to architect it.
- **Traceability automation with human audit.** Agents maintain the links; humans audit them. **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) becomes a corpus the team consults, not a write-only artefact.

The Wide path teaches you to *recognise and consume* these artefacts. The Deep path teaches you to *produce* them.

---

## 1 — Theory

| Path | File | Time |
|------|------|------|
| Wide (all learners) | [200-wide-theory.md](200-wide-theory.md) | ~45 min |
| Deep (PROD/BA specialists) | [200-deep-theory.md](200-deep-theory.md) | ~180 min (Intermediate ~90 mandatory; Advanced ~60 and Expert ~30 selective by maturity) |

---

## 2 — [Materials and Links](200-materials-links.md)

Required materials, internal knowledge, optional external references, and the **reference-case task menu** (Case A — Meridian omnichannel commerce, primary; Case B — Kepler migration, secondary).

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** the Wide series runs on a public product *you* pick (a feature you can reason about from the outside); the Deep series runs on an AI feature you pick. If you have a real project, use it. The **carry-forward artefact handed downstream** (§4) is produced on one **Reference Case** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) — Case A unless you have a live engagement — so your spec compounds on the same project Design, Architecture, and Engineering will inherit. Switching cases mid-handoff breaks the carry-forward chain.

### 3.1 — [Wide Katas](200-wide-katas.md)

K 2.W.1 → K 2.W.8. Superpower: *own a feature from idea to a developer-ready pack, then to a release-ready one.* Chains into a PRD + traceability matrix, then a release-comms pack.

### 3.2 — [Deep Katas](200-deep-katas.md)

K 2.D.1 → K 2.D.11. Specialist outcome: *a release-quality eval pack for a non-deterministic (LLM-powered) feature* — a runnable eval harness + DoR/DoD + release brief + a pre-release review (UAT coverage + defect triage), then a role-specific depth pass (K 2.D.9) that applies your own craft to the same feature, and a two-kata **ATX** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#atx`) coda (K 2.D.10–11) that maps your own PROD/BA workflow to agent delegation.

> **Scope of the Deep series.** The first eight katas drill the one L3 skill all three roles share — turning a feature into an *evaluable, release-gated* spec for a non-deterministic system. They deliberately do not re-teach each role's full craft: **BA** elicitation/process-and-rule modelling, **PM** vision/strategy/continuous-discovery, and **PO** sprint-readiness are covered in Deep Theory §1.2 and drilled on your own role in **K 2.D.9, the role-specific depth pass**. The eval pack is the shared spine; K 2.D.9 is where you add your role's depth; the closing **ATX coda (K 2.D.10–11)** then turns the same lens on your own desk — which of your requirements activities go agent-first, and how to spec the agent that runs one.

### 3.3 — [Final Kata](200-final-kata.md)

K 2.3 — specify a runnable PROD/BA agent / skill in a native format another teammate can load and use.

---

## 4 — Carry-Forward

Two artefacts leave this module.

### 4.1 — Spec Package

- **Artefact name:** Spec Package.
- **Source:** the Wide series (`06-prd.md` + `06-traceability.md`, built from `00-feature` → `05-backlog`, plus the `07-release-comms.md` pack) for all learners; extended by the Deep series eval pack (`01-ai-metrics` → `06-release-brief`, plus `07-review-pack`) for specialists. Produced on one **Reference Case** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) (Case A — Meridian unless you have a live engagement) so the handoff is coherent.
- **Consuming stage(s):**
  - **Design** — consumes **JTBD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`), user segments, scope boundaries, success metrics, and usability ACs to ground personas, journeys, and prototypes.
  - **Architecture** — consumes the behavioural spec, the proposed AI capabilities, and the **NFRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) to evaluate technical options and confirm feasibility.
  - **Engineering** — consumes acceptance criteria evaluable by **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) as the build contract.
  - **QA** — consumes the embedded eval rubric, **golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`), and **DoR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`)/**DoD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-done`); runs the harness in CI and as **Eval-as-monitor** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#eval-as-monitor`) in production.
  - **Data** — consumes spec-stated metrics and data dependencies.
  - **Infra & Ops** — consumes spec-stated operational requirements and the release brief's rollback triggers and monitors.
  - **Security** — consumes the AI-capability scope, trust requirements, and sensitive-data handling.
  - **Management** — consumes the portfolio-rollup spec, eval criteria, and **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) for tracking.
  - **Final Assembly Line** — the Spec Package is subagent 2 of the end-to-end agentic delivery scenario (after the Consulting/SME Opportunity Brief).
- **Format:** Markdown in the engagement repo — `/specs/[feature].md` (PRD + stories + ACs / **AI Eval Card**, course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`), `/specs/[feature]-traceability.md`, the eval pack (`rubric.md`, `golden-set.jsonl`, `eval-run.md`, `dor-dod.md`, `release-brief.md`), and **Decision Memory** entries in `/decisions/`. Each story links forward to a test/eval and back to an outcome metric.

### 4.2 — PROD/BA Role-Agent Spec

- **Artefact name:** Role-Agent Spec.
- **Source:** Final Kata K 2.3 (all learners; specialists add the depth-add sections).
- **Consuming stage(s):** **the downstream build roles (Design through Management)** load `.claude/skills/pm-ba/` or `.claude/agents/pm-ba.md` when no PROD/BA is on the team — read in place for spec context, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the guardrails (human-owned decisions) inline.
- **Engine guide target:** `.ai-run/guides/project.md`, under header `## Acceptance-criteria style + ambiguity heuristics (from Module 200 — PROD/BA)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** `product-owner-stand-in` — the Final Assembly Line's decision-router uses it at gates `requirements.ambiguous` and `spec.clarification`; the spec's escalation triggers map to its `decision` / `confidence` / `risk_flags` verdict.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. **(Wide Theory)** Name the four **SVPG risks** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#risk-gates`) every spec must address, and explain why *"the output should be accurate"* fails as an acceptance criterion. Rewrite it as one falsifiable AC for a non-deterministic feature (name a metric, a threshold, and whether it's a gate or a monitor).
2. **(Deep Theory)** Walk the 4-block operating model on one feature: name the **Context Engineering** inputs, the **Spec Co-Creation** artefact, what the **Agentic Prototype** tested, and the **Outcome Auditing** signal that would reopen the spec. Then state what *evaluator-driven requirement definition* changes about the order of work — and why the eval is written before the feature.
3. **(Katas / Final Kata)** What does the Deep eval pack (`K 2.D.1–8`) require that a one-page PRD does not? Name three of its artefacts, and write one rollback trigger from the release brief in the correct form (*signal > threshold sustained for a time window*). Then name one decision the Final-Kata role-agent must **escalate** rather than make.

### Self-Reflection (2–3 comparison prompts against the L3 standard)

1. Compare your last real spec to the **spec-as-contract** L3 standard. Would a downstream engineer — or their role-agent — build the right thing from it without booking a call with you, or would ambiguity force a meeting? Of its acceptance criteria, how many were falsifiable ("refusal rate ≤ 5%") versus aspirational ("works well")?
2. Compare your team's prioritisation to the *framework-informs-the-human-decides* standard. The last time you ranked a backlog, did the framework's #1 silently become the decision — and was the rationale written somewhere a teammate could challenge it three months later, or did it live in your head?
3. **(Specialist)** Honest check on your eval pack: could a release manager make a mechanical go/no-go at 2 a.m. from your release-readiness brief without you in the room — are the gates and rollback triggers numeric with time windows, or do some still say *"if it breaks"*?
