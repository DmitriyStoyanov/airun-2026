### 1.1 — Wide Theory (~45 min)

> 🎓 **Before you start — managerial on-ramp.*** In a managerial role with beginner-level AI experience? [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. You could take this learn course as additional study.
---

#### Why This Matters for You

On an AI-native team, the **designer** owns the experience surface — the user's journey, the flows and screens, the words on them, and (when no designer is in the room) the brief that tells an AI coding agent what to build. This Wide section is written for everyone who works *with* that designer — product, engineering, QA, delivery — or who stands in for one when a project has no designer of its own.

Knowing what the designer does now, and where AI changes it, pays off directly in your own work:

- you can hand the designer a brief they can act on, instead of one that bounces back with questions;
- you can read a design handoff (CONTEXT.md + SPEC.md + tokens) fluently enough to estimate the build;
- you can spot when an AI-generated design needs a second look before it ships;
- and you can cover the basics yourself — frame a job, map a journey, package a handoff — when no specialist is available.

By the end you'll have a working mental model of the role: what designers produce, what AI accelerates, and which calls stay human.

---

#### Goal

Recognize what a designer does at each phase of a typical delivery lifecycle, where AI accelerates that work in 2026, and which signals indicate something is wrong. Use this understanding to write better design requests, read handoff documents fluently, and estimate AI-augmented design effort more accurately.

---

#### Time

~45 min reading

---

#### Audience

all non-designers on an AI-native project team.

---

#### Prerequisites

Modules 010, 020, 100, and 200 completed. Helpful inputs to have on hand: the framed product and requirements artefacts carried forward from PROD/BA (Module 200). No prior design craft required.

---

#### Must Cover

> **The designer architects intent; the AI executes it — so the quality of what ships is set by the context you hand in, not the tool.**

These are the concepts a non-specialist needs to cover a design gap using AI — shared vocabulary, the role's inputs and outputs, and when to escalate to a real designer. Mental model first, formal definition second; this section covers:

- **Jobs-To-Be-Done (JTBD)** — the real-world job a user hires the product to do, not a feature.
- **Journey map** — the user's steps through a service with an emotion on each, to find the worst moment.
- **Heuristic evaluation** — a structured UI check against Nielsen's 10 usability heuristics.
- **Workshop facilitation** — a session that closes one named decision: diverge, then converge.
- **Lo-fi prototyping** — a rough clickable flow that demonstrates the change, kept ugly on purpose.
- **Task-based validation** — testing a design by asking users to *do tasks*, not share opinions.
- **AI feasibility gate (two branches)** — the process and product gates that must both pass before design starts.
- **Agent-ready handoff** — a machine-readable CONTEXT.md + SPEC.md an AI coding agent builds from.
- **When to escalate to a real designer** — the judgment calls that stay human-owned.

![Design role — what AI drafts vs what humans decide](diagrams/design-ai-human-split.svg)

---

#### Key Messages / Ideas

1. **Design is evidence-first.** The journey map is a hypothesis document, not a truth document — it should be wrong in interesting ways. The heuristic review is a cheap way to surface low-hanging UX debt before committing to user research.
2. **The workshop must close a decision.** "Align on the approach" is not a decision. Name the call before booking the room: "Decide: do we show estimated availability with a confidence cue, or hide it until the store confirms?"
3. **The prototype tests the idea, not the implementation.** Keep it ugly — polish shifts attention from whether the idea works to whether the execution looks good. Three rough screens beat one polished one.
4. **The designer is a Context Architect — an architect of intent, not a pixel-pusher.** In AI-native SDLC, the designer decides *what* to build and *why*, then hands it over as machine-readable context (SPEC.md, CONTEXT.md, design tokens, Figma MCP context) that AI agents execute — the primary output is that context, not only a visual file for human readers. The through-line of this module: *the designer architects intent; the AI executes it.*
5. **AI accelerates production; it does not replace judgment.** Asset generation, UI variants, evaluation cycles speed up substantially. Brand decisions, novel interaction patterns, accessibility from lived experience, and ethical trade-offs stay human-owned. A designer delegating those to AI is an anti-pattern you can flag.
6. **The handoff is no longer a static drop.** It's a live, queryable surface the AI coding agent reads in real time. Quality of that surface determines code quality more than the visual design does.
7. **AI-generated design requires an explicit audit step.** Without it, AI UX Debt accumulates downstream as silent bugs (broken states, hallucinated component names, generic-looking visuals, missing edge cases). When you see AI output reaching production unaudited — escalate.
8. **AI output quality = context quality — garbage in, garbage out, instantly.** The biggest lever on what AI produces is the context it is given: clear goals, hard constraints, business rules. A vague brief yields plausible-but-wrong output the same minute. The context you hand the designer — and the context the designer hands the AI — shapes the result more than the choice of tool does.

---

#### Structure (Per-topic context blocks)

**Jobs-To-Be-Done (JTBD).** A user doesn't buy a product — they *hire* it to get a job done. The job is a real-world outcome, not a feature or a solution; the format is *"When [situation], I want [motivation], so I can [outcome]."* **Why it matters:** a feature list without a JTBD produces the wrong solution faster; a JTBD keeps the team asking "does this actually help the user do the job?" **Watch:** *"I want a fast app"* is a solution masquerading as a job — the outcome clause must name a real-world result, not a UI property.

**Journey map.** A visual story of the user's steps through a service, with an emotion attached to each step. The five zones: actor, phases, actions per step, emotions/friction, opportunities. **Why it matters:** a journey map without emotions is a flowchart — the redesign target is not the step with the most clicks, it's the step with the worst emotion. **Watch:** AI can draft the initial map from a brief, but lived experience fills the emotion layer.

![Journey map — 5 zones](diagrams/journey-map-anatomy.svg)

**Heuristic evaluation.** A structured check of a UI against Nielsen's 10 usability heuristics (visibility of system status, match between system and real world, user control and freedom, consistency and standards, error prevention, recognition rather than recall, flexibility and efficiency of use, aesthetic and minimalist design, help users recognize/diagnose/recover from errors, help and documentation). A vision-capable AI can run a first-pass review on screenshots in minutes. **Watch:** the output still needs a human audit — AI produces plausible-looking false positives, so force "name the heuristic AND quote the screen element," or discard the finding.

**Workshop facilitation.** A workshop is not a meeting — it closes at least one open decision. The structure: (1) name the decision to close and the single decision-owner before the room meets; (2) **diverge** using "How Might We" (HMW) questions that name a user moment, not a solution; (3) **converge** by scoring ideas on impact × effort; (4) the decision-owner makes the call and writes it down. **Watch:** a workshop with no decision to make is a scheduled alignment that produces nothing actionable.

![Workshop structure — diverge then converge](diagrams/workshop-diverge-converge.svg)

**Lo-fi prototyping.** A rough, clickable version of one redesigned flow — the outcome is "demonstrates the change," not "looks shippable." Keep it ugly on purpose: polish shifts attention from the idea to the execution. Tools like v0.dev, the Lovable free tier, and Claude Artifacts produce a 3-screen clickable flow in under 15 minutes from a one-paragraph brief. **Watch:** vibe-coding tools add polish by default — put "rough, no branding" in the prompt.

**Task-based validation.** Testing a design means asking users to *do tasks*, not share opinions. "Do you like it?" is a preference question; "Show me how you'd check whether this item is in stock near you" is a task. **Why it matters:** tasks reveal whether the design actually works; preferences only reveal whether the user is polite. **Rule of thumb:** every usability test plan has 5 task-based questions, each phrased as "show me how you'd…"

**AI feasibility gate (two branches).** Before any AI feature is designed, two independent gates must pass: (1) *AI in the process* — can the delivery team use AI tools at all (approved tools, sensitive data, contractual permissions)? (2) *AI in the product* — should AI appear in this user-facing feature (data readiness, regulatory framework, worst-case if it's wrong)? **Watch:** these are separate decisions with separate constraints — conflating them is where AI features typically fail 3 months after launch.

![AI feasibility gate — two branches, both must pass before design starts](diagrams/feasibility-gate.svg)

**Agent-ready handoff.** At L3 the designer's handoff is machine-readable: a [`CONTEXT.md`](../000-glossary.md#contextmd) (feature in one sentence, audience, technical environment, hard constraints, out-of-scope) and a [`SPEC.md`](../000-glossary.md#specmd) (components, states, design tokens, acceptance criteria) that an AI coding agent (Cursor, Claude Code) reads directly, without follow-up questions. **Your part:** supply the inputs (business goal, regulatory constraints, brand boundaries, data availability) and read the outputs fluently enough to estimate implementation effort.

**When to escalate to a real designer.** Brand judgment, accessibility from lived experience, ethical tradeoffs, controversial UX patterns, strategic information architecture, sensitive copy, and saying no to an AI feature — these stay human-owned. Anything involving visual language, design-system governance, or the production SPEC.md should involve a specialist before shipping.

---

#### Designer's work per phase + where AI accelerates it

> **Calibration — keep these in mind before the tables:**
>
> - **L3 here = AI accelerating the design *process*.** AI speeds the designer's work; it isn't necessarily a component of the product itself. (When AI ships *inside* the product, that's the trust / HITL surface the Deep path designs.)
> - **The AI sub-skills below augment, not replace, the full designer portfolio.** The full design craft — user research, interaction design, visual design, content design, service design, accessibility, design systems — remains the foundation. AI sub-skills combine with these core skills in different proportions depending on project type, phase, and constraints. The tables below show only the AI-accelerated slice; the rest of the designer's work continues as core craft.
> - **The Wide kata series ([§3.1](300-wide-katas.md)) practises the full discovery→delivery arc.** Even as a non-designer you'll frame a job, map a journey from evidence, run a workshop, prototype the fix, and package an agent-ready handoff — the design craft AI accelerates. The tables below show where the AI-specific moves (feasibility, heuristic review, AI-aware AC, handoff) slot into that arc.
>
> - **Phases 6–7 (Launch & Scale, Operate & Optimise) are recognised, not taught at L3 depth here.** This module focuses on discovery→handoff (Phases 1–5); for the later phases your job is recognition, not execution.

> **L2 vs L3, in one move.** At **L2**, the team shares prompt templates and most first-draft discovery artefacts are AI-generated before a designer reviews them — *AI drafts, the human polishes.* At **L3**, an agent produces the artefact (JTBD, journey map, AI-aware AC, CONTEXT.md / SPEC.md) as a pull request with automated checks, and the designer reviews the reasoning and merges — *AI proposes, the human approves.* Every phase below runs that same L2 → L3 shift — that's why it isn't repeated per phase.

![The seven phases of a typical delivery lifecycle — Phases 1–5 taught at L3 (discovery → handoff), Phases 6–7 recognition-only](diagrams/delivery-phases-timeline.svg)

##### The eleven AI moves — what each is, and when it enters

These are the AI-specific moves a designer adds on top of core design craft. Each is defined once here; the per-phase detail below shows the before/after for each. *(They are the in-scope sub-skills of the EPAM AI Design Skill Matrix; the full skill cards live in [Materials and Links](300-materials-links.md).)*

| AI move | What it is | Active in |
| --- | --- | --- |
| **AI Prompt Engineering** | Write structured, reusable prompts — fixed slots for role, context, style, and constraints — so any teammate gets a similar-quality result, instead of one-off prompts that work once. | All phases (cross-cutting) |
| **Prompt Library Governance** | Keep the team's proven prompts in one versioned library so a new joiner starts from what works, not a blank box. | All phases (cross-cutting) |
| **AI Feasibility Assessment** | Run a two-branch gate before designing — *can* the team use AI in delivery, and *should* AI appear in the product — to a Yes / Conditional / No verdict. | FRAME |
| **Synthetic Persona Testing** | Prompt an AI to role-play a real user segment and walk your prototype, catching obvious friction in ~30 min — a filter before real users, never a replacement for them. | INVESTIGATE (reused in ENVISION) |
| **AI Service Blueprinting** | Use AI to draft a four-lane service blueprint (user actions / frontstage / backstage / support) from a one-paragraph description, then audit it. | INVESTIGATE (reused in ENVISION) |
| **AI-Generated Assets** | Generate icons, illustrations, mood-board images, and placeholder copy with AI — and audit each for brand fit, accessibility, and IP risk before it enters a design file. | ENVISION (reused at LAUNCH) |
| **AI-Generated UI Design** | Generate whole screens and flows in a tool like Figma Make or Lovable ("Day 1" greenfield), then audit against the real design system before bridging them in. | ENVISION (reused in DESIGN & DEVELOP) |
| **AI UX Evaluation Methods** | Run AI-assisted heuristic reviews and usability analysis — including synthetic-user passes — in days, not weeks, then audit the findings. | ANALYZE & DEFINE (reused in OPERATE) |
| **AI User Stories & Acceptance Criteria** | Add the six AI-specific acceptance-criteria clauses — confidence, refusal/fallback, latency, disclosure, feedback, negative — to a story, each testable. | ANALYZE & DEFINE (reused in DESIGN & DEVELOP) |
| **Agent-Ready Handoff** | Hand off a machine-readable CONTEXT.md + SPEC.md + design tokens an AI coding agent builds from without follow-up — not a Figma link. | DESIGN & DEVELOP |
| **Agent-Driven Design** | Direct an AI agent against your Figma library and Storybook to produce production-connected code ("Day 2"), not visuals alone. | DESIGN & DEVELOP |

*The biggest shift across the arc is the **Day 1 → Day 2** move from ENVISION into DESIGN & DEVELOP: Day 1 is fast greenfield generation (Figma Make / Lovable / v0); Day 2 is the production-connected loop where an agent composes from the real design system. Phases 6–7 mostly reuse earlier moves — AI acceleration there is largely beyond this module's L3 scope.*

*Directional speed-up by phase, assuming the audit step is enforced — skip the audit and the gains come back as rework: FRAME ≈ 50% · INVESTIGATE ≈ 60% · ENVISION ≈ 70% (highest, but Day 1 generation audits slowly) · ANALYZE & DEFINE ≈ 50% · DESIGN & DEVELOP ≈ 60% (lower raw gain, lower audit cost) · LAUNCH & SCALE ≈ 40% · OPERATE & OPTIMISE ≈ 60%. Directional estimates from this module's design-process AI-acceleration mapping — use them to sanity-check, not as a contract.*

##### Cross-cutting skills (apply across all 7 phases)

| AI move                         | L1 — before bootcamp                                            | L3 — after bootcamp                                                                                                                       |
| --------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **AI Prompt Engineering**     | Ad-hoc prompts; unpredictable result                            | Structured Promptframes (Role / Context / Style / Scope / Constraints); reproducible result; contributes to the team's prompt library     |
| **Prompt Library Governance** | Each designer keeps prompts locally or doesn't store them at all | Maintains a project-level prompt library: structures, versions, hands off to new participants; org-wide governance is outside L3 scope    |

##### Phase 1 — FRAME (Kickoff & Setup)

**Goal:** alignment of the team and the client around goals/ambitions; project setup for success; user-centric foundation.

**What the designer does:** kickoff workshop · goals/KPI workshop · problem framing (How-Might-We) · evaluation of existing information · journey mapping (as-is) · documentation review · initial design exploration (mood boards) · baseline research.

**AI accelerates exactly these activities (L1 → L3):**

| AI move                         | L1 — before bootcamp                                              | L3 — after bootcamp                                                                                                                                                                                                  |
| --------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **AI Feasibility Assessment** | No systematic approach; "let's add AI" without assessment         | Uses two templates: (1) AI-Product Readiness — whether the project is ready to become AI-augmented; (2) AI Booster Feasibility — client permission, data availability, which parts of the process can be automated |

##### Phase 2 — INVESTIGATE (Research)

**Goal:** discovery — inward analysis of as-is + outward exploration of trends and best practices; prioritization of features by impact.

**What the designer does:** user research · industry / user / e-commerce trends scan · customer mindset + persona profiles · JTBD definition · hypotheses log · design-system audit · experience opportunities based on insights · user testing planning (screener, recruiter brief).

**AI accelerates exactly these activities (L1 → L3):**

| AI move                                                            | L1 — before bootcamp                                                                           | L3 — after bootcamp                                                                                                                                             |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Synthetic Persona Testing**                                    | Proto-personas based on designer's hypotheses; limited parameter set, becomes outdated quickly | Builds detailed personas from large data sets; uses them to validate design decisions, auto-tests, and surface non-obvious insights; kept current automatically |
| **AI Service Blueprinting** (Scenario A — AI as a drafting tool) | Blueprint is created manually or is absent                                                     | Generated quickly by prompt; automatically kept current as functionality or context changes, accounting for all connections and consequences                    |

##### Phase 3 — ENVISION (Concept & Prototype)

**Goal:** envision the future experience and customer support strategy; validate the concept through prototypes, testing, iteration.

**What the designer does:** envision workshop (playback of findings + prioritization of needs) · generative / co-creation workshop (ideation, sketching) · wireframes for key journeys · clickable prototypes (high-fidelity or low-fi) · UX / resonance / usability testing.

**AI accelerates exactly these activities (L1 → L3):**

| AI move                      | L1 — before bootcamp                                                                              | L3 — after bootcamp                                                                                                                          |
| ------------------------------ | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **AI-Generated Assets**    | Generates assets (illustrations, icons, copy) ad-hoc; takes the first acceptable output unaudited | Generates + audits assets: brand fit, accessibility, IP risk; recognizes sub-par output before it reaches production                         |
| **AI-Generated UI Design** | Doesn't use, or uses ad-hoc without a system                                                      | Generates and prototypes full UI / screens in Figma Make / Builder.io / Lovable (Day 1 / greenfield); checks compliance                       |

> **Carryover from Phase 2:** Synthetic Persona Testing is applied here as pre-validation of generated variants (catching obvious blockers without a recruitment cycle); AI Service Blueprinting is brought to a full-fledged blueprint that includes the AI swim-lane.

##### Phase 4 — ANALYZE & DEFINE (Synthesis)

**Goal:** crystallise target vision; build case for change; recommendations to move forward; comprehensive final report.

**What the designer does:** further iterations on design based on testing insights · packaged project wrap-up (final report with journey, discoveries, plan).

**AI accelerates exactly these activities (L1 → L3):**

| AI move                                                | L1 — before bootcamp                                                                                                  | L3 — after bootcamp                                                                                                                                                                                                                            |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **AI UX Evaluation Methods**                         | Heuristic eval and usability analysis done manually; analysis takes days; evaluation of new screens requires recruiting | AI accelerates eval: AI-assisted heuristic scoring, automated usability analysis, eval on AI-generated UI with synthetic users — without a recruitment cycle                                                                                  |
| **AI User Stories & Acceptance Criteria** (drafting) | Designer doesn't participate in formulating AC; design requirements are communicated verbally or via Figma             | Designer adds design-specific AC to BA stories: component names, states, token references, visual acceptance gates — in a format that an AI coding agent (Cursor / Claude Code) can interpret and validate                                    |

##### Phase 5 — DESIGN & DEVELOP (Detailed Design & Handoff)

**Goal:** transform actionable plans into tangible products/services; detailed design → functional elements → testing.

**What the designer does:** detailed design creation · micro-interaction / detailed interaction design · component variants and design system extension · accessibility audit · design QA (built-vs-spec review) · NFR negotiation with architecture · build collaboration and development support · handoff annotation.

**AI accelerates exactly these activities (L1 → L3):**

| AI move                   | L1 — before bootcamp                                                          | L3 — after bootcamp                                                                                                                                              |
| --------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Agent-Ready Handoff** | Figma file + verbal explanations; dev spends hours on interpretation          | SPEC.md + CONTEXT.md + design tokens; AI coding agent consumes without follow-up questions                                                                       |
| **Agent-Driven Design** | Designs exclusively in Figma; no connection between design and the codebase   | Connects an AI agent / Claude Code to the Figma library via MCP and to Storybook; iterates design through CLI/IDE — not only in Figma; Day 2 production-connected loop |

> **Carryover from Phase 3:** AI-Generated UI Design (Day 1 / greenfield) bridges into Day 2 production — the designer hands the bridgeable parts of the concept into the agent-driven loop instead of starting from scratch.
> **Carryover from Phase 4:** User Stories & AC transfer into the handoff context together with SPEC.md.

##### Phase 6 — LAUNCH & SCALE (Go-to-Market)

**Goal:** market introduction · user acquisition · scaling the product/service to a wider audience.

**What the designer does:** launch readiness review · onboarding flow finalization · coordination with marketing/sales · scaling decisions.

**AI acceleration:** primary L3 outcomes of this phase are **outside the module's scope**. Within the module, already-known skills apply — AI-Generated Assets for launch variants / localization, AI Prompt Engineering for copy prompts. Deeper work (A/B variant generation, launch comms automation) falls outside the course's L3 criteria.

##### Phase 7 — OPERATE & OPTIMISE (Post-launch)

**Goal:** smooth operation · continuous improvement based on feedback and performance data.

**What the designer does:** operations management · user feedback collection · performance optimisation · design system governance · team mentoring · strategic direction.

**AI acceleration:** primary L3 coverage of this phase lives largely in AI feedback-loop design (production telemetry that tunes the experience over time) and AI UX-debt measurement (tracking the UX debt AI-generated output introduces) — **both outside the module's L3 scope**. Within the module, AI UX Evaluation Methods continues to be used for continuous heuristic evaluation and regression detection.

> **In scope at the L3 designer floor (Deep series):** **AI Trust UX Patterns** — the surface that lets a user calibrate trust in AI — enters this module for designers: confidence indicators, citations / sources, refusal and "I'm not sure" states, human-in-the-loop surfaces, and AI error states (Deep katas K 3.D.2–D.5). The Wide audience meets these as recognition (you can spot a missing confidence cue or a "something went wrong" dead-end); designers practise them as craft. **Conversational design** — chatbot / voice happy- and sad-path flows — is touched only for error-state and refusal copy.
>
> **Still outside this module's L3 scope (awareness only — Expert and AI-product depth):** service blueprinting where the AI is itself a participant with its own decision loop (Scenario B); AI-driven information architecture; automating the design system with AI; AI-augmented CI/CD for design; the trust surface at Practitioner/Expert depth (multimodal trust systems, org-wide trust-pattern libraries); and AI feedback-loop design (production telemetry that tunes the experience over time). The module builds awareness of these but does not produce L3-level outcomes for them.

---

#### Working with the designer — your side of it

The phases above are what the *designer* does. Most readers of this section are not designers — so here is the other side of the table: what you hand in, what you read back, and when to pull a specialist in.

**What to give before design starts (the Day-1 brief).** A designer can only frame the job and run the feasibility gate if you supply the context. Bring, on one page:

- the business goal and how success is measured — a number, not "improve the experience";
- the AI footprint — whether AI is in the *product* the user sees, and whether it's generative or predictive;
- data sensitivity and the regulatory frame (PII / PHI / financial? GDPR, EU AI Act risk class?);
- what should happen when the AI is unsure (fallback, human review) and the worst case if it's wrong;
- brand boundaries and the approved-tool list.

A thin or contradictory brief produces a confident, plausible, wrong design the same minute — name what's missing and send it back rather than letting the designer guess.

**What to read back at handoff.** A complete handoff is a `CONTEXT.md` + `SPEC.md` + design tokens an AI coding agent can build from without follow-up — not a Figma link. If the component states (loading / empty / low-confidence / error) and the negative AC ("must NOT…") aren't written down, the handoff isn't done, and that ambiguity becomes your team's rework.

**When to pull in a specialist.** Brand judgment, accessibility from lived experience, ethical trade-offs, controversial UX patterns, strategic information architecture, sensitive copy, and saying no to an AI feature stay human-owned — flag these for a designer rather than letting an agent decide them.

---

#### Anti-Patterns

Failure modes a non-specialist will encounter when covering this role or working alongside a designer on an AI-augmented project. Each pattern has a name, a description of what actually happens, and the consequence it produces.

**"Adding AI because the client asked."**

*Wrongdoing:* The team skips the two-branch feasibility gate and treats "the client wants AI" as a sufficient decision. Nobody checks data readiness, regulatory constraints, or whether the approved toolset can deliver what the client imagined

*Cost:* the feature gets designed, built, and launched. Three months later it breaks — data is stale, a regulatory review flags the consent flow, or the model was never connected to live inventory. The fix costs more than the original build

*Done right:* at kickoff, the team runs the two-branch feasibility check as a named activity — it's on the project charter, not in someone's notes. The verdict is documented in `00-jtbd-feasibility.md` (Branch 1: AI in process / Branch 2: AI in product) with a Yes/Conditional/No per branch, a one-line rationale, and a named approved-tools list. When scope changes mid-engagement, the check is re-run. "The client asked" is noted as a driver in the rationale, not as a bypass

**Workshop with no decision to close.**

*Wrongdoing:* The facilitator books a three-hour session to "align on the approach" or "explore options." No decision is named before the room meets

*Cost:* the team leaves with energy and Post-it notes but no commitment. The actual decision happens informally in a Slack thread two days later, usually reverting to whoever argued loudest. Nothing is documented; when the decision proves wrong, nobody can trace it

*Done right:* the workshop agenda names the specific decision to be closed in the meeting invite. The decision-owner is named by role and person. In the last 10 minutes, the decision-owner writes the decision in one sentence, reads it aloud, and the facilitator records it in the session document before the room disperses. If no decision emerges, the workshop is extended or rescheduled — it does not close without one

**Handoff as a Figma file drop.**

*Wrongdoing:* The designer drops a Figma link in Slack and marks the story as ready for development. There is no CONTEXT.md explaining what the feature is, no SPEC.md listing component names and states, no design tokens in a machine-readable format

*Cost:* engineering spends 3–5 hours interpreting intent, asks the designer 15 follow-up questions, and the AI coding agent (Cursor, Claude Code, CodeMie Claude) cannot read the Figma file at all. Every hour of ambiguity at this stage costs 2–4 hours of build time

*Done right:* the handoff is not done until `CONTEXT.md` and `SPEC.md` exist and pass the Definition-of-Handoff-Done checklist. CONTEXT.md: feature in one sentence, audience, technical environment, hard constraints, out-of-scope. SPEC.md: every component named with the exact design-system identifier, all states covered, design tokens referenced by token name (not colour value), negative AC carried verbatim. The Figma file is linked as a reference; it is not the deliverable

**AI-generated UI shipped without component system audit.**

*Wrongdoing:* A designer uses Figma Make, Lovable, or a similar tool to generate screens. The output looks correct. It gets handed off without checking whether the component names in the generated UI map to anything in the actual design system

*Cost:* engineering discovers that the generated components use names like `CardSurface` and `ActionChip` that don't exist in the design system. The team spends two weeks reconciling generated UI against real components — a reconciliation that should have taken 30 minutes during design

*Done right:* before any AI-generated screen enters a design file, the designer runs a component-name parity check: list every component in the generated output, verify each exists in the design system by its exact name (not visually similar — by name). Any component that doesn't exist gets resolved before bridging: either the name is corrected to match the system, or the component is rebuilt manually from the system. The parity check is a 15-minute step that prevents a two-week reconciliation

**Trust surface added as an afterthought.**

*Wrongdoing:* An AI feature ships with a fully designed happy path and no error states, confidence indicators, or fallback messages. The team ran out of design time and decided these were "edge cases" to handle post-launch

*Cost:* when the model produces a low-confidence result, the user sees a blank state. When it times out, the user sees a generic spinner that never resolves. When it refuses, the user sees nothing. These are not edge cases — they are the moments that determine whether a user trusts the feature or abandons it. Churn from a first bad AI experience is difficult to recover

*Done right:* the trust surface — confidence indicators, refusal states, error states, HITL checkpoints — is designed at the same time as the happy path, not after. The design brief for any AI feature includes five required surfaces: happy path, low-confidence state, refusal/fallback, three latency/loading states, and at least one error state per failure mode. A design deliverable that omits any of these surfaces is incomplete, the same way a button without a disabled state is incomplete.

**Briefing the designer with a feature, not a problem.**

*Wrongdoing:* A PM or BA hands the designer "add an AI assistant here" — the feature — without the problem behind it, the data sensitivity, the regulatory frame, the confidence/fallback expectation, or the worst case if the AI is wrong. The exciting "what AI feature?" question gets answered; the data, compliance, and fallback questions — where the risk lives — don't

*Cost:* the designer either stalls waiting for answers or fills the gaps with guesses. The feasibility gate runs on assumptions, the wrong job gets solved faster, and the mismatch surfaces in build — or, worse, in a regulatory review months later

*Done right:* the requester brings a one-page Day-1 brief to kickoff — business goal + success metric, AI footprint and type, data sensitivity + regulatory frame, the uncertainty/fallback expectation, and the worst case — so the designer frames the job and runs the two-branch feasibility gate against facts, not guesses. "We don't know yet" is logged as a named unknown to resolve in week one, not skipped

---

#### Outcomes

After this section, you can:

- **Name** the seven phases of a typical delivery lifecycle, and say which consume designer effort and which don't.
- **Identify** which standard designer activities AI accelerates, and which stay manual or human-owned.
- **Spot** at least three design anti-patterns from your seat — for example, a Figma-only handoff, hallucinated component names, or an AI feature shipped with no error states.
- **Brief** a designer with the context they need before work starts: the business goal and its metric, the regulatory frame, brand boundaries, and data availability.
- **Read** a handoff pack (CONTEXT.md + SPEC.md + design tokens) well enough to tell whether it's complete and to estimate the build to first order.

