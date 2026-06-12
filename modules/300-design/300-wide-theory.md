### 1.1 — Wide Theory (~45 min)

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. You could take this learn course as additional study.
---

#### Why This Matters for You

This section gives every non-designer a working picture of the designer's job and where AI changes it in 2026 — so you can brief one well, read their handoff, and estimate the build. On an AI-native team the **designer** owns the experience surface: the user's journey, the screens, the words on them, and — when no designer is in the room — the machine-readable brief an AI coding agent builds from. It's written for anyone who works *with* a designer (engineering, product, QA, delivery), or who stands in when there isn't one.

**The one idea to keep:** *the designer architects intent; the AI executes it.* What ships is only as good as the context handed in — not the tool used.

Knowing the designer's job — and where AI changes it — pays off in yours:

- hand over a brief a designer can act on, instead of one that bounces back with questions;
- read a handoff (CONTEXT.md + SPEC.md + tokens) well enough to estimate the build;
- spot AI-generated design that needs a second look before it ships;
- cover the basics yourself — frame a job, map a journey, package a handoff — when no specialist is available.

#### Goal

Recognize what a designer does at each delivery phase, where AI accelerates it in 2026, and which signals mean something is wrong — so you can write better design requests, read handoffs fluently, and estimate AI-augmented design effort.

#### Time

~45 min reading.

#### Audience

All non-designers on an AI-native project team.

#### Prerequisites

The Onboarding, AI-Native SDLC Fundamentals, Consulting & SME, and Product Management & BA modules. Have on hand: the framed product and requirements artefacts from Product Management & BA. No design craft required.

---

#### Must Cover

> **The designer architects intent; the AI executes it — so the quality of what ships is set by the context you hand in, not the tool.**

The concepts a non-specialist needs to cover a design gap with AI, defined in the next section:

- [**Jobs-To-Be-Done (JTBD)**](../000-glossary.md#jobs-to-be-done) — the real job a user hires the product to do.
- **Journey map** — the user's steps, each tagged with an emotion, to find the worst moment.
- **Heuristic evaluation** — a structured UI check against Nielsen's 10 usability heuristics.
- **Workshop facilitation** — a session that closes one named decision.
- **Lo-fi prototyping** — a rough clickable flow that proves the change.
- **Task-based validation** — testing by asking users to *do tasks*, not give opinions.
- **AI feasibility gate** — two gates (process and product) that must both pass before design starts.
- **Agent-ready handoff** — a machine-readable CONTEXT.md + SPEC.md an AI coding agent builds from.
- **When to escalate** — the calls that stay human-owned.

![Design role — what AI drafts vs what humans decide](diagrams/design-ai-human-split.svg)

---

#### Key Messages / Ideas

- **Design is evidence-first.** A journey map is a hypothesis, not a truth — it should be wrong in interesting ways. A heuristic review cheaply surfaces UX debt before you commit to user research.
- **A workshop must close a decision.** "Align on the approach" is not a decision. Name the call before booking the room.
- **A prototype tests the idea, not the implementation.** Keep it ugly — polish shifts attention to how it looks instead of whether it works. Three rough screens beat one polished one.
- **The designer is an architect of intent.** They decide *what* to build and *why*, then hand it over as machine-readable context (SPEC.md, CONTEXT.md, design tokens, Figma MCP context) that AI agents execute. That context is the primary output — not a pretty file.
- **AI accelerates production, not judgment.** Asset generation, UI variants, and evaluation cycles get much faster. Brand decisions, novel interactions, accessibility from lived experience, and ethical trade-offs stay human. Delegating those to AI is an anti-pattern — flag it.
- **The handoff is live, not a static drop.** It's a queryable surface the AI agent reads as it builds; its quality drives code quality more than the visuals do.
- **AI design needs an explicit audit step.** Skip it and AI UX debt piles up downstream as broken states, hallucinated component names, generic visuals, and missing edge cases. Unaudited AI output reaching production → escalate.
- **Output quality = context quality.** Garbage in, garbage out, instantly. A vague brief yields plausible-but-wrong output the same minute. The context shapes the result more than the tool does.

---

#### Structure (Per-topic context blocks)

##### Block 1 — Jobs-To-Be-Done (JTBD)

Users want outcomes, not features. Format: **"When {condition_of_case}[context], As a {type_of_user}[who], I want {goal_or_action}[what], so that {benefit_i_gain}[why]."** A feature list without a JTBD builds the wrong thing faster. **Watch:** "I want a fast app" is a solution, not a job — the outcome clause must name a real-world result, not a UI property.

![JTBD — the real job a user hires the product to do](diagrams/jtbd_forces_of_progress_v2.svg)

##### Block 2 — Journey map

A visual story of the user's steps through a service, each step tagged with an emotion. Five zones: actor, phases, actions per step, emotions/friction, opportunities. The redesign target isn't the step with the most clicks — it's the step with the worst emotion. **Watch:** AI can draft the map from a brief, but lived experience fills the emotion layer.

![Journey map — 5 zones](diagrams/journey-map-anatomy.svg)

##### Block 3 — Heuristic evaluation

A structured check of a UI against Nielsen's 10 usability heuristics (system-status visibility, match to the real world, user control and freedom, consistency and standards, error prevention, recognition over recall, flexibility and efficiency, minimalist design, error recovery, help and documentation). A vision-capable AI runs a first pass on screenshots in minutes. **Watch:** AI produces plausible false positives — force "name the heuristic AND quote the screen element," or discard the finding.

##### Block 4 — Workshop facilitation

A workshop closes at least one open decision — it's not a meeting. (1) Name the decision and the single owner before the room meets; (2) **diverge** with "How Might We" questions that name a user moment, not a solution; (3) **converge** by scoring ideas on impact × effort; (4) the owner makes the call and writes it down. **Watch:** no decision to make = a scheduled alignment that produces nothing actionable.

![Workshop structure — diverge then converge](diagrams/workshop-diverge-converge.svg)

##### Block 5 — Lo-fi prototyping

A rough, clickable version of one redesigned flow — it should *demonstrate the change*, not look shippable. v0.dev, the Lovable free tier, and Claude Artifacts produce a 3-screen flow in under 15 minutes from a one-paragraph brief. **Watch:** vibe-coding tools polish by default — put "rough, no branding" in the prompt.

##### Block 6 — Task-based validation

Test by asking users to *do tasks*, not share opinions. "Do you like it?" reveals only politeness; "Show me how you'd check whether this item is in stock near you" reveals whether the design works. **Rule of thumb:** 5 task questions per test, each phrased "show me how you'd…"

##### Block 7 — AI feasibility gate (two branches)

Before any AI feature is designed, two independent gates must pass: (1) *AI in the process* — can the team use AI tools at all (approved tools, sensitive data, contractual permission)? (2) *AI in the product* — should AI appear in this user-facing feature (data readiness, regulatory framework, worst case if it's wrong)? **Watch:** separate decisions with separate constraints — conflating them is where AI features fail three months after launch.

![AI feasibility gate — both branches must pass before design starts](diagrams/feasibility-gate.svg)

##### Block 8 — Agent-ready handoff

At L3 the handoff is machine-readable: a [`CONTEXT.md`](../000-glossary.md#contextmd) (feature in one sentence, audience, technical environment, hard constraints, out-of-scope) and a [`SPEC.md`](../000-glossary.md#specmd) (components, states, design tokens, acceptance criteria) that an AI coding agent (Cursor, Claude Code) reads without follow-up questions. **Your part:** supply the inputs (business goal, regulatory constraints, brand boundaries, data availability) and read the outputs well enough to estimate the build.

![Agent-ready handoff pack — CONTEXT.md plus SPEC.md plus tokens an AI agent builds from](diagrams/handoff-pack-anatomy.svg)

##### Block 9 — When to escalate to a designer

Brand judgment, accessibility from lived experience, ethical trade-offs, controversial UX patterns, strategic information architecture, sensitive copy, and saying no to an AI feature stay human-owned. Anything touching visual language, design-system governance, or the production SPEC.md should involve a specialist before shipping.

---

##### What the designer does per phase — and where AI accelerates it

Before the tables, four things to keep in mind:

- **L3 here = AI accelerating the design *process*.** It speeds the designer's work; it isn't necessarily part of the product. (When AI ships *inside* the product, that's the trust / [human-in-the-loop](../000-glossary.md#human-in-the-loop-hitl) surface the Deep path covers.)
- **AI moves augment the full design craft, they don't replace it.** User research, interaction, visual, content and service design, accessibility, and design systems remain the foundation. The tables show only the AI-accelerated slice.
- **The eight phases fall in two bands — *defining the strategic direction* (Frame → Prioritise & Plan) and *delivering at speed & scale* (Design → Operate & Optimise). Phases 1–6 are taught at L3 (discovery → handoff); Phases 7–8 are recognition-only** — you should spot the work, not perform it. The Wide kata series ([§3.1](300-wide-katas.md)) practises the full discovery→delivery arc; these tables show where the AI-specific moves slot in.
- **Maturity levels.** L1 = before bootcamp; L3 = after. In between, **L2 → L3 is the key shift:** at L2, *AI drafts and the human polishes* (shared prompt templates, AI-generated first drafts). At L3, *AI proposes and the human approves* (an agent opens the artefact as a pull request with automated checks; the designer reviews the reasoning and merges). Every phase runs this same shift.


![Delivery phases on two bands — strategic direction then delivery at speed — with taught-vs-recognition shading and the AI layer the designer adds at each phase](diagrams/delivery-phases-timeline.svg)

###### The eleven AI moves

AI-specific moves a designer adds on top of core craft. Each is defined once here; the per-phase tables show the before/after. *(These are the in-scope sub-skills of the EPAM AI Design Skill Matrix; full skill cards live in [Materials and Links](300-materials-links.md).)*

| AI move | What it is | Active in |
| --- | --- | --- |
| **AI Prompt Engineering** | Write structured, reusable prompts (fixed slots for role, context, style, constraints) so any teammate gets a similar-quality result. | All phases |
| **Prompt Library Governance** | Keep proven prompts in one versioned library so new joiners start from what works. | All phases |
| **AI Feasibility Assessment** | Run the two-branch gate — *can* the team use AI, *should* AI be in the product — to a Yes / Conditional / No verdict. | FRAME |
| **Synthetic Persona Testing** | Prompt an AI to role-play a user segment and walk your prototype, catching obvious friction in ~30 min. A filter before real users, never a replacement. | INVESTIGATE (reused in DEFINE & VALIDATE) |
| **AI Service Blueprinting** | Draft a four-lane blueprint (user actions / frontstage / backstage / support) from a one-paragraph description, then audit it. | INVESTIGATE (reused in DEFINE & VALIDATE) |
| **AI-Generated Assets** | Generate icons, illustrations, mood-boards, placeholder copy — and audit each for brand fit, accessibility, and IP risk before it enters a file. | DEFINE & VALIDATE (reused at LAUNCH) |
| **AI-Generated UI Design** | Generate whole screens/flows in Figma Make or Lovable ("Day 1" greenfield), then audit against the real design system. | DEFINE & VALIDATE (reused in DESIGN) |
| **AI UX Evaluation Methods** | Run AI-assisted heuristic reviews and usability analysis (incl. synthetic-user passes) in days, not weeks, then audit the findings. | PRIORITISE & PLAN (reused in OPERATE) |
| **AI User Stories & Acceptance Criteria** | Add the six AI-specific AC clauses — confidence, refusal/fallback, latency, disclosure, feedback, negative — each testable. | PRIORITISE & PLAN (reused in DESIGN) |
| **Agent-Ready Handoff** | Hand off a machine-readable CONTEXT.md + SPEC.md + tokens an agent builds from without follow-up — not a Figma link. | DESIGN |
| **Agent-Driven Design** | Direct an agent against your Figma library and Storybook to produce production-connected code ("Day 2"). | DEVELOP |

The biggest shift across the arc is **Day 1 → Day 2**: [Day 1](../000-glossary.md#day-1-design) is fast greenfield generation (Figma Make / Lovable / v0); [Day 2](../000-glossary.md#day-2-design) is the production-connected loop where an agent composes from the real design system. Phases 7–8 mostly reuse earlier moves.

**Directional speed-up by phase** (only if the audit step is enforced — skip it and the gains return as rework): FRAME ≈ 50% · INVESTIGATE ≈ 60% · DEFINE & VALIDATE ≈ 70% (highest, but Day-1 output audits slowly) · PRIORITISE & PLAN ≈ 50% · DESIGN ≈ 60% · DEVELOP ≈ 60% · LAUNCH & SCALE ≈ 40% · OPERATE & OPTIMISE ≈ 60%. Use these to sanity-check effort, not as a contract.

![Directional AI speed-up by delivery phase — only if the audit step is enforced](diagrams/phase-speedup-bars.svg)

###### Cross-cutting (all phases)

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI Prompt Engineering** | Ad-hoc prompts; unpredictable results. | Structured promptframes (role / context / style / scope / constraints); reproducible; feeds the team library. |
| **Prompt Library Governance** | Prompts kept locally or not at all. | A versioned project prompt library, handed off to new joiners. (Org-wide governance is out of L3 scope.) |

###### Phase 1 — FRAME (kickoff & setup)

**Goal:** align the team and client on goals; set the project up for success on a user-centric footing.

**Designer does:** kickoff and goals/KPI workshops · problem framing (How-Might-We) · review of existing info · as-is journey mapping · documentation review · initial mood boards · baseline research.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI Feasibility Assessment** | No systematic check; "let's add AI" without one. | Two templates: (1) AI-Product Readiness — is the project ready to become AI-augmented; (2) AI Booster Feasibility — client permission, data availability, which parts can be automated. |

###### Phase 2 — INVESTIGATE (research)

**Goal:** discovery — analyse the as-is, scan trends and best practice, prioritise features by impact.

**Designer does:** user research · industry/user/e-commerce trends scan · persona profiles · JTBD definition · hypotheses log · design-system audit · experience opportunities · test planning (screener, recruiter brief).

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Synthetic Persona Testing** | Proto-personas from the designer's hypotheses; thin and quickly outdated. | Detailed personas from large datasets; used to validate decisions and surface non-obvious insights; kept current automatically. |
| **AI Service Blueprinting** | Blueprint built manually or missing. | Generated by prompt and kept current as functionality changes, accounting for connections and consequences. |

###### Phase 3 — DEFINE & VALIDATE (concept & validation)

**Goal:** envision the future experience and support strategy; validate it via prototypes, testing, and iteration.

**Designer does:** envision workshop (playback + prioritisation of needs) · co-creation / ideation workshop · wireframes for key journeys · clickable prototypes · UX / usability testing.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI-Generated Assets** | Generates assets ad-hoc; ships the first acceptable output unaudited. | Generates *and* audits for brand fit, accessibility, IP risk; catches sub-par output before production. |
| **AI-Generated UI Design** | Not used, or used ad-hoc without a system. | Generates full screens in Figma Make / Builder.io / Lovable (Day 1 / greenfield) and checks compliance. |

> **Carryover from Phase 2:** Synthetic Persona Testing pre-validates generated variants without a recruitment cycle; AI Service Blueprinting is taken to a full, kept-current blueprint. (The AI-as-participant swim-lane is Scenario B — Practitioner scope.)

###### Phase 4 — PRIORITISE & PLAN (synthesis & planning)

**Goal:** crystallise the target vision; prioritise by impact; build the case for change; deliver the final report.

**Designer does:** further design iterations from testing insights · prioritisation (impact × effort) · packaged wrap-up (final report with journey, findings, plan).

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI UX Evaluation Methods** | Manual heuristic eval; analysis takes days; new screens need recruiting. | AI-assisted heuristic scoring, automated usability analysis, eval on AI-generated UI with synthetic users — no recruitment cycle. |
| **AI User Stories & Acceptance Criteria** | Designer doesn't write AC; requirements passed verbally or via Figma. | Designer adds design-specific AC — component names, states, token references, visual gates — in a format an AI coding agent (Cursor / Claude Code) can interpret and validate. |

###### Phase 5 — DESIGN (detailed design)

**Goal:** turn the validated concept into detailed, buildable design and the agent-ready spec.

**Designer does:** detailed and micro-interaction design · component variants and design-system extension · accessibility audit · handoff annotation.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Agent-Ready Handoff** | Figma file + verbal explanation; dev spends hours interpreting. | SPEC.md + CONTEXT.md + tokens; the agent consumes them without follow-up. |

###### Phase 6 — DEVELOP (build & handoff)

**Goal:** turn the spec into a working product; build support → functional elements → testing.

**Designer does:** design QA (built-vs-spec) · NFR negotiation with architecture · build support.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Agent-Driven Design** | Designs only in Figma; no link to the codebase. | Connects an agent / Claude Code to the Figma library (via MCP) and Storybook; iterates via CLI/IDE — the Day-2 production-connected loop. |

> **Carryover:** Day-1 greenfield UI (Phase 3) bridges into the Day-2 loop — the designer hands the bridgeable parts in instead of starting over. User stories & AC (Phase 4) travel into the handoff with SPEC.md.

###### Phase 7 — LAUNCH & SCALE (go-to-market) — *recognition only*

**Goal:** market introduction · user acquisition · scaling to a wider audience.

**Designer does:** launch-readiness review · onboarding finalisation · marketing/sales coordination · scaling decisions.

**In scope:** AI-Generated Assets for launch variants / localisation, AI Prompt Engineering for copy. Deeper work (A/B variant generation, launch-comms automation) is out of L3 scope.

###### Phase 8 — OPERATE & OPTIMISE (post-launch) — *recognition only*

**Goal:** smooth operation · continuous improvement from feedback and performance data.

**Designer does:** operations management · feedback collection · performance optimisation · design-system governance · mentoring · strategic direction.

**In scope:** AI UX Evaluation Methods for continuous heuristic eval and regression detection. AI feedback-loop design and AI UX-debt measurement are out of L3 scope.

> **In scope at the L3 designer floor (Deep series):** **AI Trust UX Patterns** — the surface that lets users calibrate trust in AI: confidence indicators, citations / sources, refusal and "I'm not sure" states, human-in-the-loop surfaces, AI error states (Deep katas K 3.D.2–D.5). Wide readers meet these as recognition (spot a missing confidence cue or a dead-end "something went wrong"); designers practise them as craft. **Conversational design** (chatbot / voice flows) is touched only for error-state and refusal copy.
>
> **Out of L3 scope (awareness only — Expert / AI-product depth):** service blueprinting where the AI is itself a decision-making participant (Scenario B); AI-driven information architecture; automating the design system; AI-augmented CI/CD for design; Practitioner/Expert trust surfaces (multimodal systems, org-wide pattern libraries); AI feedback-loop design.

---

##### Working with the designer — your side

The phases above are the *designer's* work. Here's yours.

**Before design starts — the one-page Day-1 brief.** The designer can only frame the job and run the feasibility gate from the context you supply. Bring, on one page:

- the business goal and its success metric — a number, not "improve the experience";
- the AI footprint — is AI in the *product* the user sees, and is it generative or predictive;
- data sensitivity and the regulatory frame (PII / PHI / financial? GDPR, EU AI Act risk class?);
- what happens when the AI is unsure (fallback, human review), and the worst case if it's wrong;
- brand boundaries and the approved-tool list.

A thin or contradictory brief produces a confident, plausible, wrong design the same minute. Name what's missing and send it back rather than letting the designer guess.

**At handoff — what to read back.** A complete handoff is CONTEXT.md + SPEC.md + design tokens an agent can build from without follow-up — not a Figma link. If the component states (loading / empty / low-confidence / error) and the negative AC ("must NOT…") aren't written down, the handoff isn't done — and that gap becomes your rework.

**When to pull in a specialist.** See *When to escalate* above — brand, lived-experience accessibility, ethics, controversial patterns, strategic IA, sensitive copy, and refusing an AI feature stay human-owned.

---

#### Anti-Patterns

Failure modes you'll meet covering this role or working alongside a designer. Each has a name, what goes wrong, the cost, and the fix.

**Adding AI because the client asked.**

- *Wrong:* the team skips the two-branch feasibility gate; "the client wants AI" is treated as the decision. Nobody checks data readiness, regulation, or whether the approved toolset can deliver it.
- *Cost:* the feature ships, then breaks three months later — stale data, a flagged consent flow, or a model never wired to live inventory. The fix costs more than the build.
- *Right:* run the two-branch check as a named charter activity. Record the verdict in `00-jtbd-feasibility.md` (Branch 1: AI in process / Branch 2: AI in product) with a Yes/Conditional/No per branch, a one-line rationale, and a named approved-tools list. Re-run it when scope changes. "The client asked" is a driver in the rationale, not a bypass.

**Workshop with no decision to close.**

- *Wrong:* a three-hour session booked to "align" or "explore options." No decision named before the room meets.
- *Cost:* the team leaves with Post-its but no commitment. The real decision happens days later in Slack, usually going to whoever argued loudest, and is never documented — so when it's wrong, nobody can trace it.
- *Right:* the invite names the decision to close and the owner (by role and person). In the last 10 minutes the owner writes the decision in one sentence, reads it aloud, and the facilitator records it before the room disperses. No decision → extend or reschedule.

**Handoff as a Figma file drop.**

- *Wrong:* a Figma link in Slack, story marked ready. No CONTEXT.md, no SPEC.md, no machine-readable tokens.
- *Cost:* engineering spends 3–5 hours interpreting intent and asks 15 follow-ups; the AI coding agent (Cursor, Claude Code, CodeMie Claude) can't read the Figma file at all. Every hour of ambiguity here costs 2–4 hours of build.
- *Right:* the handoff isn't done until CONTEXT.md and SPEC.md pass the Definition-of-Handoff-Done checklist. CONTEXT.md: feature in one sentence, audience, technical environment, hard constraints, out-of-scope. SPEC.md: every component named by its exact design-system ID, all states covered, tokens referenced by name (not colour value), negative AC carried verbatim. Figma is linked as reference, not the deliverable.

**AI-generated UI shipped without a component-system audit.**

- *Wrong:* screens generated in Figma Make / Lovable look correct and get handed off without checking the component names against the real design system.
- *Cost:* the generated UI uses names like `CardSurface` and `ActionChip` that don't exist; the team spends two weeks reconciling — work that should have taken 30 minutes.
- *Right:* before any generated screen enters a file, run a component-name parity check — list every component in the output, verify each exists in the system *by exact name* (not "looks similar"). Resolve mismatches first: rename to match, or rebuild from the system. A 15-minute step that prevents a two-week reconciliation.

**Trust surface added as an afterthought.**

- *Wrong:* an AI feature ships with a polished happy path and no error, confidence, or fallback states — "edge cases" deferred to post-launch.
- *Cost:* low confidence shows a blank state; a timeout shows a spinner that never resolves; a refusal shows nothing. These aren't edge cases — they decide whether the user trusts the feature, and churn from a first bad AI experience is hard to recover.
- *Right:* design the trust surface alongside the happy path. Every AI feature's brief includes five required surfaces: happy path, low-confidence, refusal/fallback, three latency/loading states, and at least one error state per failure mode. Missing any → the deliverable is incomplete, like a button with no disabled state.

**Briefing the designer with a feature, not a problem.**

- *Wrong:* "add an AI assistant here" handed over with no problem behind it, no data sensitivity, no regulatory frame, no confidence/fallback expectation, no worst case. The fun "what feature?" question gets answered; the risky data/compliance/fallback ones don't.
- *Cost:* the designer stalls or guesses; the feasibility gate runs on assumptions; the wrong job gets solved faster, surfacing in build — or in a regulatory review months later.
- *Right:* bring the one-page Day-1 brief (goal + metric, AI footprint and type, data sensitivity + regulatory frame, uncertainty/fallback expectation, worst case) so the gate runs on facts. "We don't know yet" is logged as a named unknown to resolve in week one, not skipped.

---

#### Outcomes

After this section you can:

- **Name** the eight delivery phases and say which consume designer effort and which don't.
- **Identify** which standard designer activities AI accelerates and which stay manual or human-owned.
- **Spot** at least three design anti-patterns from your seat — e.g. a Figma-only handoff, hallucinated component names, an AI feature with no error states.
- **Brief** a designer with what they need before work starts: business goal + metric, regulatory frame, brand boundaries, data availability.
- **Read** a handoff pack (CONTEXT.md + SPEC.md + tokens) well enough to judge whether it's complete and estimate the build to first order.

![Wide theory recap — the one mental model plus eight key messages](diagrams/key-messages-recap.svg)