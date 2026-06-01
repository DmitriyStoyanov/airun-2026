---
type: role-module
module_id: 100
title: Consulting & SME
created: 2026-05-25
last_reviewed: 2026-06-01
status: review
role_focus: [consultant, sme-vertical, sme-horizontal, principal-consultant, solution-architect-discovery]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20]
carries_forward_to: [200, 300, 400, 1000, 1111]
consumes_from: []
wide_theory_minutes: 45
wide_katas_minutes: 120
deep_theory_minutes: 180
deep_katas_minutes: 240
final_kata_minutes: 60
total_minutes_wide_only: 225
total_minutes_with_deep: 645
tags: [consulting, sme-vertical, sme-horizontal, continuous-discovery, opportunity-brief, decision-memory, forward-deployed, responsible-ai, jtbd, wardley-mapping, nist-ai-rmf, eu-ai-act, atx, reference-cases]
---


# Module 100 — Consulting & SME

**Focus:** Set the SDLC's entry-point quality bar — turn ambiguous business intent into an opportunity brief that downstream PROD/BA, Design, Architecture, and Delivery can act on without re-doing discovery.
**Deep for:** Consultants and SMEs (vertical/horizontal), plus principal consultants and solution architects in client-facing strategy or discovery roles.
**Total time:**
- Wide path: 45 min Theory + 120 min Katas (8 × 15) + 60 min Final Kata ≈ 3.75h
- Deep path (own role): + 180 min Theory + 240 min Katas (8 × 30) ≈ +7h (Final Kata is universal — done once)

Consulting and SME work sits at the gateway of the SDLC. Every downstream stage — PROD/BA, Design, Architecture, Engineering, QA, Data, Infra, Security, Management — inherits whatever decisions strategy, discovery made or skipped. The L3 distinction for this role is **discovery-as-asset** or **analysis-as-asset**: opportunity briefs, context packs, and **Decision Memory** entries are version-controlled artefacts that compound across engagements rather than slide decks that decay. This module trains you to produce that asset — and to consume it well when someone else hands one to you.

**Objectives**
- **Learn to do:** turn ambiguous business intent into a validated, decision-grade opportunity brief (Wide); apply the EPAM Agentic Transformation Framework (ATX) end-to-end on one bounded function to produce a CIO-ready transformation pack (Deep).
- **Skills (role):** opportunity framing with six-gate risk evaluation, commodity-vs-novel positioning, eval-shaped ROI rigour, Decision Memory authoring.
- **Skills (tooling):** multi-source research synthesis with provenance, primary-signal capture from transcripts, ROI modelling in spreadsheets, ATX cognitive-load mapping.
- **Outcome:** an exec-ready opportunity pack on Case A or B (Wide); an ATX transformation pack — CSA, redesign, viability, prototype brief, metrics, roadmap, business case (Deep); a Consulting/SME role-agent (Final Kata).
- **Tested by:** the Wide kata chain K 1.W.1–8 + the Final Kata K 1.3; the Deep path adds K 1.D.1–8.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone whose work begins before a backlog exists — the people who frame what is worth building and on what evidence. Common job titles:

- **Consultant** (Management Consultant, Strategy Consultant, AI Consultant)
- **SME — vertical** (Industry Expert in banking, pharma, retail, telco, insurance, public sector)
- **SME — horizontal** (Domain Expert in identity, billing, claims, ordering, content, observability)
- **Principal Consultant** (the consultant who carries firm-IP across engagements)
- **Solution Architect — discovery** (the technical-strategy partner during pre-sales and engagement scoping)
- Common synonyms across firms: Domain Lead · Industry Analyst · Strategy Lead · Pre-Sales Architect · Engagement Lead · Discovery Lead · Innovation Consultant.

If your title varies, the test is functional: do you spend material time framing problems, scoping opportunities, or carrying domain knowledge into engagements that don't yet have backlogs? If yes, this module covers you.

### 0.2 — Role description and core duties

The consultant/SME owns the discovery surface end-to-end. In observable verbs:

- **Frames** the strategic problem in the client's language and surfaces what is worth solving (and what is deliberately *not*).
- **Validates** the value hypothesis, the ROI hypothesis, and the risk picture against multiple sources before commitments are made downstream.
- **Produces** the **Opportunity Brief**, the **Industry Context Pack**, and the **Decision Memory** trail that PROD/BA, Design, Architecture, and Delivery consume.
- **Advises** delivery throughout — answering questions of *"is this still the right problem?"* and *"what changed in the market that should reshape the bet?"*
- **Reviews** the implemented functionality and its outcomes against the original opportunity brief — gives feedback on whether what shipped matches the value hypothesis, whether observed outcomes track the ROI hypothesis, and what should reopen the brief, update the context pack, or feed back into Decision Memory.

What this role does *not* own: implementation, prioritisation of the active sprint, design of the user interface, or sign-off on production releases. Those belong downstream.

### 0.3 — Main processes

The recurring workflows this role runs:


- **Engagement kickoff** — receive client goals, regulatory context, prior learnings; agree on scope and the decisions to be made.
- **Idea capture** — collect and document new product ideas, opportunities, or improvement suggestions from internal sources (sales conversations, support tickets, production signal, executive prompts, team retrospectives) and external sources (market feeds, analyst notes, customer interviews) into a structured idea backlog. Deduplicate against existing entries on intake.
- **Current-state assessment** — document the function as it runs today: as-is process, volume, FTEs, and baseline KPIs, with each pain point and gap tied to a named KPI deficit (which KPI sits below benchmark, by how much, costing how much per quarter). Produces the baseline the opportunity brief's value and ROI hypotheses are measured against.
- **Discovery cycle** — multi-source research → synthesis → opportunity framing → risk-gate evaluation → recommendation.
- **Opportunity assessment** — evaluate one or more candidate opportunities against the four (extended to six for AI-native) risk gates and produce a recommendation.
- **Handoff to PROD/BA** — transfer the opportunity brief, context pack, and Decision Memory; clarify open questions; agree on what re-opens the brief.
- **Delivery advisory** — ongoing input through delivery on long engagements: monitor production signal and eval drift, surface scope-drift candidates, advise on go/no-go at stage gates, refresh the opportunity brief and Decision Memory when learning lands.
- **Outcome feedback** — once functionality ships, review what was built against the opportunity brief and provide structured feedback: does the implemented behaviour match the value hypothesis, do measured outcomes (KPIs, eval scores, adoption signal) track the ROI hypothesis, and which gaps need a brief amendment, a context-pack update, or a new Decision Memory entry. The loop closes back into Continuous Discovery.
- **Continuous Discovery** — on long engagements, the discovery cycle becomes an ongoing rhythm: weekly customer-contact, monthly opportunity-backlog review, quarterly context-pack refresh, plus on-trigger reviews fired by market, regulatory, or production signal.
- **Cross-engagement reuse** — at engagement end, extract reusable assets (horizontal context-pack additions, prompt-library entries, eval-rubric refinements) into firm-level storage.

### 0.4 — Role in SDLC

The consultant/SME sits **upstream of PROD/BA** — at the engagement entry point in the SDLC. They receive from the client: business goals, regulatory context, prior delivery learnings, production signal from live systems. They hand off downstream:

- **To PROD/BA (Module 200):** the opportunity brief (value hypothesis, ROI hypothesis, risk-gate evaluation), the context pack, and Decision Memory entries.
- **To Design (Module 300):** the target customer segment and the binding-gate verdict that grounds personas and journeys.
- **To Architecture (Module 400):** the commodity-vs-novel positioning and the no-AI baseline that grounds build-vs-buy.
- **To Delivery & Management (Module 1000):** Decision Memory and the opportunity backlog for portfolio rollup.

Interfaces during the engagement: executive sponsors, regulatory/compliance counsel, finance, the client's internal product lead. The consultant/SME is also the role that says *"this isn't the right problem"* — the line nobody else in the SDLC is positioned to draw.

### 0.5 — How the role changed with AI (general)

Three shifts, at high level:

- **Collapsed:** the bottom-of-pyramid work — deck production, framework population, market-scan synthesis, research-only deliverables. LLMs and AI agents are competent at exactly the work the entry-level consultant used to do. Consulting deliverables without unique body of knowledge and data are now a commodity; the work that survives is judgment, calibration, and reusable artefacts.
- **Amplified:** depth, parallelism, source coverage. A consultant in 2026 can run three parallel research passes on different angles, surface contradictions a single pass smooths over, draft and stress-test five strategic framings in the time it used to take to populate one. Discovery throughput is higher than it has ever been.
- **Disappeared:** the slide deck as the deliverable. What survived is *discovery-as-asset* — opportunity briefs, context packs, prototypes-on-real-data — and the **Forward Deployed Engineering** posture that the asset is the artefact, not a slide about one.

### 0.6 — What changed at L2 (AI-assistant)

At L2, the human still owns the brief. AI is a copilot. The concrete tasks where AI assists:

- Multi-source aggregation across market reports, analyst notes, regulatory filings, support tickets, sales transcripts, production telemetry.
- First-pass theme extraction with verbatim source quotes attached.
- Opportunity-canvas drafting from interview snapshots.
- ROI-sketch generation with assumption ranges and sensitivity tables.
- Adversarial review and pre-mortem of the executive narrative.
- Drafting Decision Memory entries from meeting notes.

Stays human at L2 (the lines that do not move):

- **Problem selection** — which problem to solve, and which to deliberately *not* solve.
- **Value-hypothesis design** — the falsifiable claim, including the *"we will know we are wrong if"* clause.
- **ROI rigour** — the named business outcome with baseline, target, horizon, and measurement method.
- **Ethical boundaries** — what we will not build, regardless of business case.
- **Stakeholder trust** — the relational work that cannot be drafted.
- **Calibration** — distinguishing fluent AI output from accurate AI output.

### 0.7 — What changed at L3 (AI-native)

At L3 the work is restructured around agents and reusable assets. The role doesn't disappear; it gains reach. The concrete shifts:

- **SME-as-platform.** The vertical or horizontal SME stops being *"the person who knows"* and starts being *"the source of an artefact, context every downstream agent consumes."* Their domain knowledge is codified into a queryable, version-controlled industry context pack and data.
- **Discovery agents in the loop.** Continuous-discovery agents monitor production signal (usage patterns and statistics, data and metrics, agent traces, NPS) between engagements and surface candidate opportunities for human review — the consultant validates and frames, the agent does the watch.
- **Agentic Capabilities for Business.** The Agentic Transformation Framework by EPAM (ATX) that you will learn in Deep katas for this role apply to *client* functions also applies to the discovery function. Tasks classify as agent-led (multi-source aggregation, deduplication, draft synthesis), agent-assisted (canvas drafting, ROI sketching, narrative drafting), or human-only (problem selection, ethical go/no-go, stakeholder commitments).
- **New artefacts the role produces:**
  - A native-format role-agent (a Claude Skill or sub-agent) — the L3 cut on *"the SME's approach, written down and runnable."* When the SME is unavailable, the agent runs the discovery loop in their style.
  - A version-controlled context pack with named owner, refresh cadence, and retirement criteria.
  - A Decision Memory corpus the team consults (not a write-only artefact).
  - Eval rubrics for the briefs themselves — the L3 firm grades its own briefs the same way it grades the AI capabilities the briefs propose.


---

## 1 — Theory

### 1.1 — [Wide Theory](100-wide-theory.md)

### 1.2 — [Deep Theory](100-deep-theory.md)

## 2 — [Materials and Links](100-materials-links.md)

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** use a real, recurring task from your current project. If you don't have one, pick ONE Reference Case (§2 → Reference Cases) and stay on it across every kata so your artefacts compound on the same project. Switching cases mid-module breaks the carry-forward chain.

### 3.1 — [Wide Katas](100-wide-katas.md) — K 1.W.1–8

### 3.2 — [Deep Katas](100-deep-katas.md) — K 1.D.1–8

### 3.3 — [Final Kata](100-final-kata.md) — K 1.3

---

## 4 — Carry-Forward

Two distinct artefacts leave this module.

### 4.1 — Opportunity Brief (canonical, 14 fields)

- **Artefact name:** Opportunity Brief.
- **Source:** assembled from Wide katas K 1.W.1 → K 1.W.8 (exec-ready opportunity pack) for non-specialists; extended by Deep katas K 1.D.1 → K 1.D.8 (ATX transformation pack) for specialists.
- **Consuming stage(s):**
  - **Module 200 (PROD/BA)** — the brief becomes the input to spec co-creation; the value hypothesis seeds acceptance criteria; the ROI hypothesis seeds the eval criteria.
  - **Module 300 (Design)** — grounds intent in the value hypothesis; personas reference the target customer segment; the binding-gate verdict shapes journey priorities.
  - **Module 400 (Architecture)** — evaluates technical alternatives against the brief; commodity-vs-novel framing and the no-AI baseline shape build-vs-buy.
  - **Module 1000 (Delivery & Management)** — rolls up opportunity-level decisions into portfolio view; Decision Memory connects to Module 1000's portfolio-scope Decision Memory. The brief's ROI hypothesis is *decision-grade* (pursue / don't); ongoing commercial and portfolio finance is owned by Module 1000 §10.7, not duplicated here (see §1.2 Deep Theory A5).
  - **Module 1111 (Final Assembly Line)** — the brief is station 1 of the end-to-end agentic delivery scenario.
- **Format:** Markdown at `/discovery/opportunity-brief.md` in the engagement repo. 14 fields (see §1.2 Intermediate). Supporting artefacts (discovery prompt/agent, opportunity map, industry context pack, Decision Memory log, prototype brief (`04-prototype-brief.md`, Deep kata K 1.D.5), ATX transformation pack) live in the same repo and are linked from the brief.

### 4.2 — Role-agent (native-format Skill or sub-agent)

- **Artefact name:** Consulting/SME Role-Agent.
- **Source:** Final Kata K 1.3 (all learners). Deep learners extend the Wide-required seven fields with the four depth-add items nested in (Reserved Decisions, Escalation Triggers, Eval Rubric, bundled context pack).
- **Consuming stage(s):**
  - **Modules 200–1000** — each loads the agent from `.claude/skills/` or `.claude/agents/` when no consultant is on the team. It is consumed in place — read by other role-agents when they need consulting context, not transformed.
  - **Module 1111 (Final Assembly Line)** — the agent roster is part of the portfolio handoff: a teammate joining the project reads `.claude/skills/` and `.claude/agents/` to see what role-agents already exist and what each is grounded to.
- **Format:** A single runnable agent file — `.claude/skills/consulting-sme/SKILL.md` (Skill) or `.claude/agents/consulting-sme.md` (sub-agent). Version-controlled, body ≤ 2 pages, with the minimal YAML frontmatter and the seven discoverable fields defined in Kata K 1.3, the guardrails (human-owned decisions) inline.
- **Engine guide target:** `.ai-run/guides/project.md`, under header `## Business context + scope guardrails (from Module 100 — Consulting/SME)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** none (no stand-in for this role).

> The `.claude/skills/` and `.claude/agents/` paths are the Claude Code convention. Other coding agents use different directories — for example, GitHub Copilot uses `.github/skills/` and `.github/agents/`. Adapt the path to whichever agent harness your team runs.

### 4.3 — Forward reference: AI-factory / team-mode layer

After this module (and the equivalent Wide series in other discipline modules), the artefacts above are applied collaboratively in **Module 1111 (Final Assembly Line)** — the cross-discipline AI-factory / team-mode layer that orchestrates role-agents and carry-forward artefacts across the full SDLC. Module 100 produces the artefacts; Module 1111 wires them together.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. **(Wide Theory)** Name the four risk gates Wide-level discovery evaluates, plus the two extension gates Deep-level discovery adds for AI-native opportunities. For each of the two extensions, name one concrete checklist item the brief must answer.
2. **(Deep Theory)** Walk through *Discovery → Decision Memory → Actions → Backlog* on one example: name an opportunity, the Decision Memory entry, two named actions, and the backlog entry that traces back. Show how an auditor would chain from the backlog entry back to the original signal.
3. **(Katas / Final Kata)** What does the Final-Kata role-agent require that a generic `agent.md` does not? Name three sections that make it project-grounded rather than role-generic, and one example of what *project-grounded* looks like in each section.

### Self-Reflection (2–3 comparison prompts against the L3 standard)

1. Compare your current discovery practice to the **discovery-as-asset** L3 standard set by this module. Of the artefacts your last engagement produced — opportunity briefs, context packs, Decision Memory entries, role-agent specs — which would survive past the engagement end, and which would decay because they live as slides, meeting notes, or in someone's head?
2. Compare your team's current opportunity brief format (if one exists) to the 14-field canonical version in §1.2 Intermediate. Which fields are missing — and where does the gap show up downstream (PROD/BA spec ambiguity, Architecture build-vs-buy without a no-AI baseline, Compliance late surprises)?
3. Honest self-evaluation on your Final-Kata role-agent: would it actually run on a teammate's machine without you in the room? If a teammate fed it a fresh Reference-Case task tomorrow, would the output be useful — or would it require you to re-explain the context?

---
[NEXT BLOCK] — Module 200 (Product Management & BA): the spec as contract.
