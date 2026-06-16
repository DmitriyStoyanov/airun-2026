### 1.1 — Wide Theory (~45 min)

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI Run — GenAI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. Use it as optional pre-work if you need a managerial GenAI primer before the role-specific material.

---

#### Why This Matters for You

This section gives every non-designer a working picture of the designer's job and where AI changes it in 2026, so you can brief one well, read their handoff, and estimate the build. On an AI-native team the **designer** owns the experience surface: the user's journey, the screens, the words on them, and, when no designer is in the room, the machine-readable brief an AI coding agent builds from. You use this when you work *with* a designer, or when you stand in because the project has no specialist.

**The one idea to keep:** *the designer architects intent; the AI executes it.* What ships is only as good as the context handed in — not the tool used.

Knowing the designer's job pays off in your own work:

- hand a designer a brief they can act on, instead of one that comes back with questions;
- read the handoff pack well enough to estimate the build;
- spot AI-generated design that needs a second look before it ships;
- cover the gap yourself — frame a job, map a journey, package a handoff — when no specialist is available.

#### Goal

Recognise what a designer does at each delivery phase, where AI accelerates it in 2026, and which signals mean something is wrong — so you can write better design requests, read handoffs fluently, and estimate AI-augmented design effort.

#### Time

~45 min reading.

#### Audience

All non-designers on an AI-native project team.

#### Prerequisites

The Onboarding, AI-Native SDLC Fundamentals, Consulting & SME, and Product Management & BA modules. Have on hand: the framed product and requirements artefacts from Product Management & BA. No design craft required.

---

#### Must Cover

> **The designer architects intent; the AI executes it — so the quality of what ships is set by the context you hand in, not the tool.**

These concepts let a non-specialist cover a design gap with AI. The next section defines each one in enough detail to use in review:

- **Jobs-To-Be-Done (JTBD)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) — the real job a user hires the product to do.
- **Journey map** — the user's steps, each tagged with an emotion, to find the worst moment.
- **Heuristic evaluation** — a structured UI check against Nielsen's 10 usability heuristics.
- **Lo-fi prototyping** — a rough clickable flow that proves the change.
- **Task-based validation** — testing by asking users to *do tasks*, not give opinions.
- **Tone of voice (the words)** — a short, reusable description of how the product speaks, so every screen sounds consistent.
- **States — a screen is more than the happy path** — empty / loading / error / content-specific edge cases; AI generates only the happy path by default.
- **AI feasibility check** — at the start, decide whether the *product* will include AI, and whether you're allowed to use AI tools in the process.
- **Agent-ready handoff** — a machine-readable handoff pack an AI coding agent builds from.
- **When to escalate** — the calls that stay human-owned.

The boundary in practice — what AI runs, what it advises, and what humans own:

**AI Executes** — drafts or generates the artefact; the output still passes a human gate before it lands: JTBD draft from the brief · journey-map first pass · heuristic-evaluation scorecard · How-Might-We questions from frustrations · UI concepts (Figma Make / Lovable) · handoff pack from the spec · synthetic-persona run.

**AI Recommends** — informs, doesn't replace judgment: concept options & revision paths · usability / accessibility / code-alignment findings · brand & compliance risk flags · validation results (synthetic & real-user).

**Human Decides** — owns CX, accessibility, ethics: brand voice & visual language · accessibility from lived experience · ethical trade-offs (show vs hide) · feasibility go / no-go · whether AI belongs in the product · sensitive copy (medical / financial) · final design sign-off.

Everything under **AI Executes** still passes a human gate — the audit — before it enters a file or handoff. Full autonomy with no human in the loop belongs only to AI that ships *inside the product* — recognise-and-escalate territory, outside this module's scope.

![Three-column AI-human decision boundary: AI executes drafts and generated artefacts with human audit, AI recommends options and risk signals without replacing judgment, and humans decide brand, accessibility, ethics, feasibility, sensitive copy, and final sign-off](diagrams/ai-human-decision-boundary.svg)

---

#### Key Messages / Ideas

- **Design is evidence-first.** A journey map is a hypothesis, not a truth — it should be wrong in interesting ways. A heuristic review (or a synthetic-persona pass) cheaply surfaces UX debt before you commit to user research.
- **A workshop must close a decision.** "Align on the approach" is not a decision. Name the call before booking the room, and write down what was decided.
- **A prototype tests the idea, not the implementation.** Keep it ugly — polish shifts attention to how it looks instead of whether it works. Three rough screens beat one polished one.
- **The designer is an architect of intent.** They decide *what* to build and *why*, then hand it over as machine-readable context: the screen spec, design tokens, constraints, and live design-system context an AI agent can execute. That context is the primary output.
- **AI accelerates the *making*, not the judgment.** Asset generation, UI variants, and evaluation cycles speed up, but the time *moves* rather than vanishes. Brand decisions, novel interactions, accessibility from lived experience, and ethical trade-offs stay human. Delegating those to AI is an anti-pattern — flag it.
- **The handoff is live, not a static drop.** It's a queryable surface the AI agent reads as it builds; its quality drives code quality more than the visuals do.
- **AI design needs an explicit audit step.** Skip it and AI UX debt piles up downstream as broken states, hallucinated component names, generic visuals, and missing edge cases. Unaudited AI output reaching production → escalate.
- **Output quality = context quality.** A vague brief yields plausible-but-wrong output the same minute. The context shapes the result more than the tool does.
- **Where the time really goes.** AI speeds up the *making* — a first-draft asset, a UI, a clickable flow — but not the work around it: you still describe the users, problem, constraints, and success conditions up front, then audit the output. On a first or novel pass, especially early in a project, that can net out to about the same total time. What changes is the work itself: you describe and direct instead of drawing every state by hand. The payoff compounds later, once prompts, patterns, constraints, shared context, and skills are reused. The gain is uneven by phase: research synthesis, heuristic eval, and synthetic-persona runs pay off early; agent-driven design (Day 2) speeds up only after the context, specs, rules, and hooks are in place.

---

#### Structure (Per-topic context blocks)

##### Block 1 — Jobs-To-Be-Done (JTBD)

Users want outcomes, not features. Format: **"When [condition/context], as a [type of user], I want [goal/action], so that [benefit/outcome]."** A feature list without a JTBD builds the wrong thing faster. **Watch:** "I want a fast app" is a solution, not a job — the outcome clause must name a real-world result, not a UI property.

![Jobs-To-Be-Done job-story anatomy: When names the condition or context, as a names the user type, I want names the goal or action, and so that names the real-world benefit; the outcome must not be a UI property](diagrams/jtbd-job-story.svg)

##### Block 2 — Journey map

A visual story of the user's steps through a service, each step tagged with an emotion. The classic rows: **phases** (in time order), **actions**, **touchpoints**, **thoughts & emotions**, and **pain points & opportunities** — write the pain-points row directly as **How-Might-We** questions, so the map hands off to ideation without translation. The redesign target isn't the step with the most clicks — it's the step where the experience breaks down most (usually the worst emotion). Tie each emotion to a *specific* trigger, never a bare adjective on the phase. **Watch:** AI can draft the map from a brief, but lived experience fills the emotion layer.

Worked example — a lunch-delivery order (US), all five rows (deliberately a different case from the retail-availability feature the katas use, so the technique gets practised on fresh context):

| Row ↓ / Phase → | 1. Browse | 2. Order & Pay | 3. Wait & Track | 4. Handoff | 5. Aftermath |
|---|---|---|---|---|---|
| **Actions** | Sorts by price; picks a $13.50 bowl over a $16 one; ETA "18 min" | Adds a drink; at checkout sees delivery + service + small-order fees + tip; pays | Re-opens the app 6× in 25 min; watches the ETA + map | Gets a "Delivered" push; goes to the door | Eats at 1:05, break gone; weighs reordering |
| **Touchpoints** | Home feed, price sort | Cart, checkout, fee breakdown | Tracking screen, live map, push | "Delivered" push + photo, door | Order history, rating prompt |
| **Thoughts & Emotions** | 🙂 "$13.50 and 18 min — cheaper *and* fast." | 😠 "$13.50 became $25.70 once fees + tip stacked — and I only see it on the last screen." | 😟→😠 "ETA slid 18→45 min and the map dot hasn't moved in 8 min — stuck, or forgotten?" | 😮‍💨 "Finally here." | 😔 "Overpaid by $12 and ate at 1:05 — probably won't reorder." |
| **Pain Points & Opportunities (HMW)** | HMW make the true all-in price honest from the first screen? | **HMW show the full price (food + fees + tip) at browse time, not a number that nearly doubles at checkout?** | **HMW keep the user confident the order is progressing when the ETA slips — showing why, not only a bigger number?** | HMW make "Delivered" verifiable (right door, complete order)? | HMW make value + timing visible *before* ordering? |

*Every emotion is tied to a specific trigger; the redesign targets are the two worst-emotion steps, not the busiest one; the pain-points row is written as How-Might-We so it carries straight into ideation. AI drafts the rows from a free-form story; you audit that every emotion is specific and every HMW hides no solution.*

##### Block 3 — Heuristic evaluation

A structured check of a UI against Nielsen's 10 usability heuristics (system-status visibility, match to the real world, user control and freedom, consistency and standards, error prevention, recognition over recall, flexibility and efficiency, minimalist design, error recovery, help and documentation). A vision-capable AI runs a first pass on screenshots in minutes. **Watch:** AI produces plausible false positives — force "name the heuristic AND quote the screen element," or discard the finding.

##### Block 4 — Lo-fi prototyping

A rough, clickable version of one redesigned flow should *demonstrate the change*, not look shippable. In this module, v0, Lovable, Claude Artifacts, or pen and paper are enough to create a three-screen flow from a one-paragraph brief. **Watch:** vibe-coding tools polish by default — put "rough, no branding" in the prompt.

##### Block 5 — Task-based validation

Test by asking users to *do tasks*, not share opinions. "Do you like it?" reveals only politeness; "Show me how you'd check whether this item is in stock near you" reveals whether the design works. **Rule of thumb:** 5 task questions per test, each phrased "show me how you'd…"

##### Block 6 — Tone of voice (the words)

Half of an experience is the words — labels, button text, empty-state messages, error copy. A *tone of voice* is a short, reusable description of how the product speaks (e.g. "calm, plain, always names the next step") so every screen sounds consistent and on-brand. AI drafts copy fast in a given voice; you set the voice and check it never alarms, over-promises, or leaves the user without a next step. **Watch:** "make it friendly" isn't a voice — name the rules (sentence case, no jargon, always offer a next action).

##### Block 7 — States (a screen is more than the happy path)

Every screen has several states, not only "it worked": **empty** (no data yet), **loading**, **error / failure**, and content-specific edge cases. A transactions list has *empty / loading / error / populated*; a charge screen has *unknown / pending review / resolved / normal*. AI generates the happy path by default and silently skips the rest — a screen with only the success state is a demo, not a shippable feature, and the handoff SPEC must list every state. **Watch:** "looks done" usually means only the success state was designed.

![Screen state model showing that the happy path is only one state: empty, loading, error or failure, and content-specific edge cases must also be designed, and the handoff SPEC must list every state before build](diagrams/screen-states-model.svg)

##### Block 8 — AI feasibility check

At the start of a project, decide two separate things: (1) *AI in the product* — should AI appear in this user-facing feature (data readiness, regulatory constraints, worst case if it's wrong)? and (2) *AI in the process* — can the team use AI tools at all (approved tools, sensitive data, contractual permission)? **Watch:** separate decisions with separate constraints — conflating them, or treating "the client wants AI" as the answer, is where AI features fail after launch.

![AI feasibility gate with two separate branches: AI in the process checks delivery permission, sensitive data handling, and approved tools; AI in the product checks data readiness, regulatory frame, and worst-case harm; each branch receives a Yes, Conditional, or No verdict](diagrams/feasibility-gate.svg)

##### Block 9 — Agent-ready handoff

At L3 (AI-native — the workflow itself is built around agents) the handoff is machine-readable: **`CONTEXT.md`** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contextmd`) captures the feature in one sentence, audience, technical environment, hard constraints, and out-of-scope; **`SPEC.md`** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#specmd`) captures components, states, design tokens, and acceptance criteria. An approved coding agent such as CodeMie, Cursor, or Claude Code should be able to read both without follow-up questions. **Your part:** supply the inputs (business goal, regulatory constraints, brand boundaries, data availability) and read the outputs well enough to estimate the build.

![Agent-ready handoff anatomy showing CONTEXT.md with feature, audience, environment, hard constraints, and out-of-scope, plus SPEC.md with exact components, states, design tokens, acceptance criteria, and negative AC; Figma is reference, not the deliverable](diagrams/handoff-pack-anatomy.svg)

##### Block 10 — When to escalate to a designer

Brand judgment, accessibility from lived experience, ethical trade-offs, controversial UX patterns, strategic information architecture, sensitive copy, and saying no to an AI feature stay human-owned. Anything touching visual language, design-system governance, or the production `SPEC.md` should involve a specialist before shipping.

##### Classic concept → how we do it with AI (crosswalk)

This crosswalk separates three cases: classic design concepts that become an AI move, classic craft that gets an AI-assisted first pass, and decisions that stay human-owned.

![Classic-to-AI crosswalk showing which design concepts become AI moves, which get an AI-assisted first pass, and which remain human-owned craft across JTBD, journey maps, heuristic evaluation, lo-fi prototyping, validation, feasibility, and handoff](diagrams/classic-to-ai-crosswalk.svg)

---

##### What the designer does per phase — and where AI accelerates it

Four boundaries matter before the phase tables:

- **Here, L3 means AI accelerates the design *process*.** It speeds the designer's work; it isn't necessarily part of the product. (When AI ships *inside* the product, that's the trust / **human-in-the-loop** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) surface — recognise-and-escalate, out of scope here.)
- **AI moves augment the full design craft, they don't replace it.** User research, interaction, visual, content and service design, accessibility, and design systems remain the foundation. The tables show only the AI-accelerated slice.
- **The eight phases fall in two bands — *defining the strategic direction* (Frame → Prioritise & Plan) and *delivering at speed & scale* (Design → Operate & Optimise). Phases 1–6 are taught at L3 (discovery → handoff); Phases 7–8 are recognition-only** — you should spot the work, not perform it.
- **Maturity levels.** L1 = before bootcamp; L3 = after. In between, **L2 → L3 is the key shift:** at L2, *AI drafts and the human polishes* (shared prompt templates, AI-generated first drafts). At L3, *AI proposes and the human approves* (an agent opens the artefact as a pull request with automated checks; the designer reviews the reasoning and merges). Every phase runs this same shift.

The Wide kata series (**300-DESIGN:Wide:Katas**, curriculum repo: `./modules/300-design/300-wide-katas.md`) walks the discovery→handoff arc on one Meridian feature — the cross-channel availability / click-&-collect assistant: *frame the job & gate the AI* → **K 3.W.1**; *walk & map the journey with evidence* → **K 3.W.2**; *prepare & run a generative workshop* → **K 3.W.3**; *synthesise & decide the change* → **K 3.W.4**; *write AI-aware acceptance criteria* → **K 3.W.5**; *build the lo-fi prototype* → **K 3.W.6**; *package the agent-ready handoff* → **K 3.W.7**; *draft the validation plan & narrative* → **K 3.W.8**. The journey-map example above uses a lunch-delivery order, so the kata practises the technique on a *different* case.

Each phase also carries an AI-role verb — **SCAN** (FRAME) · **ASSESS** (INVESTIGATE) · **SOLVE** (DEFINE & VALIDATE) · **MODEL** (PRIORITISE & PLAN) · **CREATE** (DESIGN) · **TEST** (DEVELOP) · **ADAPT** (LAUNCH & SCALE) · **BOOST** (OPERATE & OPTIMISE).

![Eight EPAM delivery phases split into strategic direction and delivery at speed, with AI-role verbs from SCAN to BOOST and an AI layer showing what the designer adds on top of core craft; phases 1 through 6 are taught at L3 and phases 7 through 8 are recognition only](diagrams/lifecycle-phases-ai-roles.svg)

###### The twelve AI moves

AI-specific moves a designer adds on top of core craft. Each is defined once here; the per-phase tables show the before/after. *(These are the in-scope sub-skills of the EPAM AI Design Skill Matrix; full skill cards live in the Materials and Links section (**300-DESIGN:Materials**, curriculum repo: `./modules/300-design/300-materials-links.md`).)*

| # | AI move | What it is | Active in |
|---|---|---|---|
| 1 | **AI Prompt Engineering** | Write structured, reusable prompts (fixed slots for role, context, style, constraints) so any teammate gets a similar-quality result. | All phases |
| 2 | **Prompt Library Governance** | Keep proven prompts in one versioned library so new joiners start from what works. | All phases |
| 3 | **AI Feasibility Assessment** | Run the two-branch check — *can* the team use AI, *should* AI be in the product — to a Yes / Conditional / No verdict. | FRAME |
| 4 | **Synthetic Persona Testing** | Prompt an AI to role-play a user segment and walk your prototype, catching obvious friction before real-user testing. A filter before real users, never a replacement. | INVESTIGATE (reused in DEFINE & VALIDATE) |
| 5 | **AI Service Blueprinting** | Draft a four-lane blueprint (user actions / frontstage / backstage / support) from a one-paragraph description, then audit it. | INVESTIGATE (reused in DEFINE & VALIDATE) |
| 6 | **AI Research Synthesis** | Cluster interview notes and desk research into themes in minutes — then verify every theme against the source, because AI invents plausible-looking ones (hallucinated, surface-level, or misattributed). | INVESTIGATE (reused in DEFINE & VALIDATE, PRIORITISE & PLAN) |
| 7 | **AI-Generated Assets** | Generate icons, illustrations, mood boards, placeholder copy — and audit each for brand fit, accessibility, and IP risk before it enters a file. | DEFINE & VALIDATE (reused at LAUNCH) |
| 8 | **AI-Generated UI Design** | Generate whole screens/flows in Figma Make or Lovable ("Day 1" greenfield), then audit against the real design system. | DEFINE & VALIDATE (reused in DESIGN/DEVELOP) |
| 9 | **AI UX Evaluation Methods** | Run AI-assisted heuristic reviews and synthetic-user passes before recruiting, then audit the findings. | PRIORITISE & PLAN (reused in OPERATE) |
| 10 | **AI User Stories & Acceptance Criteria** | Add the six AI-specific AC clauses — confidence, refusal/fallback, latency, disclosure, feedback, negative — each testable. *(In-product — recognised here; practised only when AI ships in the product, so the Wide katas don't drill it.)* | PRIORITISE & PLAN (reused in DESIGN) |
| 11 | **Agent-Ready Handoff** | Hand off machine-readable `CONTEXT.md`, `SPEC.md`, and tokens an agent builds from without follow-up — not a Figma link. | DESIGN |
| 12 | **Agent-Driven Design** | Direct an agent against your Figma library and Storybook to produce production-connected code ("Day 2"). | DEVELOP |

The biggest shift across the arc is **Day 1 → Day 2**: **Day 1** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-1-design`) is fast greenfield generation (Figma Make / Lovable / v0); **Day 2** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-2-design`) is the production-connected loop where an agent composes from the real design system. Phases 7–8 mostly reuse earlier moves.

![Timeline matrix of twelve AI design moves across the eight EPAM delivery phases, marking each move's primary phase and later reuse, with launch and operate phases shown as recognition only](diagrams/twelve-ai-moves-timeline.svg)

**Directional speed-up by phase** (from the EPAM AI Design Skill Matrix; use as a planning heuristic, not a contract): FRAME ≈ 50% · INVESTIGATE ≈ 60% · DEFINE & VALIDATE ≈ 70% (highest, but Day-1 output audits slowly) · PRIORITISE & PLAN ≈ 50% · DESIGN ≈ 60% · DEVELOP ≈ 60% · LAUNCH & SCALE ≈ 40% · OPERATE & OPTIMISE ≈ 60%. Read these as gains on the *generation* step. The up-front context work and the mandatory audit offset much of them on a first pass, so the net payoff compounds with reuse.

![Bar chart of directional AI speed-up by delivery phase: Frame 50 percent, Investigate 60 percent, Define and Validate 70 percent, Prioritise and Plan 50 percent, Design 60 percent, Develop 60 percent, Launch and Scale 40 percent, and Operate and Optimise 60 percent, with phases 7 and 8 marked recognition only](diagrams/phase-speedup-panel.svg)

###### Cross-cutting (all phases)

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI Prompt Engineering** | Ad-hoc prompts; unpredictable results. | Structured prompt frames (role / context / style / scope / constraints); reproducible; feeds the team library. |
| **Prompt Library Governance** | Prompts kept locally or not at all. | A versioned project prompt library, handed off to new joiners. (Org-wide governance is out of L3 scope.) |

###### Phase 1 — FRAME (kickoff & setup) — **AI role: SCAN**

**Goal:** align the team and client on goals; set the project up for success on a user-centric footing.
**Designer does:** kickoff and goals/KPI workshops · problem framing (How-Might-We) · review of existing info · as-is journey mapping · documentation review · initial mood boards · baseline research.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI Feasibility Assessment** | No systematic check; "let's add AI" without one. | A short check at kickoff: does the *product* need AI (data, regulation, worst case), and are AI tools allowed in the work — a clear verdict per question. |

###### Phase 2 — INVESTIGATE (research) — **AI role: ASSESS**

**Goal:** discovery — analyse the as-is, scan trends and best practice, prioritise features by impact.
**Designer does:** user research · industry/user/e-commerce trends scan · persona profiles · JTBD definition · hypotheses log · design-system audit · experience opportunities · test planning (screener, recruiter brief).

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Synthetic Persona Testing** | Proto-personas from the designer's hypotheses; thin and quickly outdated. | Richer personas drafted from source material; used to test obvious friction before real users are recruited. |
| **AI Service Blueprinting** | Blueprint built manually or missing. | Drafted by prompt and refreshed as functionality changes; the human audits connections and consequences. |
| **AI Research Synthesis** | Notes + desk research synthesised by hand over days. | AI clusters notes into themes in minutes — every theme source-traced to evidence; the new craft is catching AI-fabricated patterns. |

###### Phase 3 — DEFINE & VALIDATE (concept & validation) — **AI role: SOLVE**

**Goal:** envision the future experience and support strategy; validate it via prototypes, testing, and iteration.
**Designer does:** envision workshop (playback + prioritisation of needs) · co-creation / ideation workshop · wireframes for key journeys · clickable prototypes · UX / usability testing.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI-Generated Assets** | Generates assets ad-hoc; ships the first acceptable output unaudited. | Generates *and* audits for brand fit, accessibility, and IP risk before production. |
| **AI-Generated UI Design** | Not used, or used ad-hoc without a system. | Generates full screens in Figma Make / Builder.io / Lovable (Day 1 / greenfield) and checks compliance. |

> **Carryover from Phase 2:** Synthetic Persona Testing pre-validates generated variants without a recruitment cycle; AI Service Blueprinting is taken to a full, kept-current blueprint; AI Research Synthesis re-clusters fresh test findings.

###### Phase 4 — PRIORITISE & PLAN (synthesis & planning) — **AI role: MODEL**

**Goal:** crystallise the target vision; prioritise by impact; build the case for change; deliver the final report.
**Designer does:** further design iterations from testing insights · prioritisation (impact × effort) · acceptance-criteria review with BA + QA · packaged wrap-up (final report with journey, findings, plan).

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **AI UX Evaluation Methods** | Manual heuristic eval; every new screen waits for review or recruiting. | AI-assisted heuristic scoring and synthetic-user passes create a first pass before recruiting; the human audit decides what survives. |
| **AI User Stories & Acceptance Criteria** | Designer doesn't write AC; requirements passed verbally or via Figma. | Designer adds design-specific AC — component names, states, token references, visual gates — in a format an AI coding agent (Cursor / Claude Code) can interpret and validate. |

###### Phase 5 — DESIGN (detailed design) — **AI role: CREATE**

**Goal:** turn the validated concept into detailed, buildable design and the agent-ready spec.
**Designer does:** detailed and micro-interaction design · component variants and design-system extension · accessibility audit · non-functional requirement (NFR) negotiation with architecture · handoff annotation.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Agent-Ready Handoff** | Figma file + verbal explanation; engineering interprets intent by hand. | `SPEC.md` + `CONTEXT.md` + tokens; the agent consumes them without follow-up. |

###### Phase 6 — DEVELOP (build & handoff) — **AI role: TEST**

**Goal:** turn the spec into a working product; build support → functional elements → testing.
**Designer does:** design QA (built-vs-spec) · accessibility QA · build support.

| AI move | L1 — before | L3 — after |
| --- | --- | --- |
| **Agent-Driven Design** | Designs only in Figma; no link to the codebase. | Connects an approved coding agent to the Figma library through **MCP** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`) and Storybook; iterates via CLI/IDE — the Day-2 production-connected loop. |

> **Phases 5 + 6 run as a band at project scale.** Detailed design and the build loop overlap on a project engagement — the two phases stay named so the **TEST** role (AI-driven QA, design-quality CI checkpoints, SPEC-vs-built drift review) stays a visible deliverable rather than dissolving into "design and build."
> **Carryover:** Day-1 greenfield UI (Phase 3) bridges into the Day-2 loop — the designer carries forward only the parts that already match the production design system + tokens; everything else is rebuilt against real components before the loop starts. User stories & AC (Phase 4) travel into the handoff with `SPEC.md`.

###### Phase 7 — LAUNCH & SCALE (go-to-market) — **AI role: ADAPT** — *recognition only*

**Goal:** market introduction · user acquisition · scaling to a wider audience.
**Designer does:** launch-readiness review · onboarding finalisation · marketing/sales coordination · scaling decisions.
**In scope:** AI-Generated Assets for launch variants / localisation, AI Prompt Engineering for copy. Deeper work (A/B variant generation, launch-comms automation) is out of L3 scope.

###### Phase 8 — OPERATE & OPTIMISE (post-launch) — **AI role: BOOST** — *recognition only*

**Goal:** smooth operation · continuous improvement from feedback and performance data.
**Designer does:** operations management · feedback collection · performance optimisation · design-system governance · mentoring · strategic direction.
**In scope:** AI UX Evaluation Methods for continuous heuristic eval and regression detection. AI feedback-loop design and AI UX-debt measurement are out of L3 scope.

> **Recognition only — beyond this Wide path.** When AI ships *in the product* it needs a trust surface (confidence cues, sources, refusal / "I'm not sure" states, human-in-the-loop, error states) and conversational sad-path copy — you should *spot* a missing confidence cue or a dead-end error, but designing these is a separate, in-product track. Also out of scope here (awareness only): service blueprinting where AI is a decision-making participant (Scenario B), AI-driven information architecture, design-system automation, AI-augmented CI/CD for design, Practitioner/Expert trust surfaces, AI feedback-loop design, and user-AI interaction research.

---

##### Working with the designer — your side

The phases above are the *designer's* work. Here's yours.

**Before design starts — the one-page Day-1 brief.** The designer can only frame the job and run the feasibility check from the context you supply. Bring, on one page:

- the business goal and its success metric — a number, not "improve the experience";
- the AI footprint — is AI in the *product* the user sees, and is it generative or predictive;
- data sensitivity and the regulatory frame (PII / PHI / financial? GDPR, EU AI Act risk class?);
- what happens when the AI is unsure (fallback, human review), and the worst case if it's wrong;
- brand boundaries and the approved-tool list.

A thin or contradictory brief produces a confident, plausible, wrong design the same minute. Name what's missing and send it back rather than letting the designer guess.

**At handoff — what to read back.** A complete handoff is `CONTEXT.md` + `SPEC.md` + design tokens an agent can build from without follow-up — not a Figma link. If the component states (loading / empty / low-confidence / error) and the negative AC ("must NOT…") aren't written down, the handoff isn't done — and that gap becomes your rework.

**When to pull in a specialist.** See *When to escalate* above — brand, lived-experience accessibility, ethics, controversial patterns, strategic IA, sensitive copy, and refusing an AI feature stay human-owned.

---

#### Anti-Patterns

Failure modes you'll meet covering this role or working alongside a designer. Each has a name, what goes wrong, the cost, and the fix.

**Adding AI because the client asked.**

- *Wrong:* the team skips the two-branch feasibility check; "the client wants AI" is treated as the decision. Nobody checks data readiness, regulation, or whether the approved toolset can deliver it.
- *Cost:* the feature ships, then breaks three months later — stale data, a flagged consent flow, or a model never wired to live inventory. The fix costs more than the build.
- *Done right:* run the two-branch check as a named charter activity. Record the verdict (Branch 1: AI in process / Branch 2: AI in product) with a Yes/Conditional/No per branch, a one-line rationale, and a named approved-tools list. Re-run it when scope changes. "The client asked" is a driver in the rationale, not a bypass.

**Workshop with no decision to close.**

- *Wrong:* a three-hour session booked to "align" or "explore options." No decision named before the room meets.
- *Cost:* the team leaves with Post-its but no commitment. The real decision happens days later in Microsoft Teams, usually going to whoever argued loudest, and is never documented — so when it's wrong, nobody can trace it.
- *Done right:* the invite names the decision to close and the owner (by role and person). In the last 10 minutes the owner writes the decision in one sentence, reads it aloud, and the facilitator records it before the room disperses. No decision → extend or reschedule.

**Handoff as a Figma file drop.**

- *Wrong:* a Figma link in Microsoft Teams, story marked ready. No `CONTEXT.md`, no `SPEC.md`, no machine-readable tokens.
- *Cost:* engineering interprets intent by hand and asks follow-up questions; the AI coding agent (CodeMie, Cursor, or Claude Code) cannot read a Figma link as the build contract. Ambiguity here returns as build rework.
- *Done right:* the handoff isn't done until `CONTEXT.md` and `SPEC.md` pass the Definition-of-Handoff-Done checklist. `CONTEXT.md`: feature in one sentence, audience, technical environment, hard constraints, out-of-scope. `SPEC.md`: every component named by its exact design-system ID, all states covered, tokens referenced by name (not colour value), negative AC carried verbatim. Figma is linked as reference, not the deliverable.

**AI-generated UI shipped without a component-system audit.**

- *Wrong:* screens generated in Figma Make / Lovable look correct and get handed off without checking the component names against the real design system.
- *Cost:* the generated UI uses names like `CardSurface` and `ActionChip` that don't exist; the team rebuilds or reconciles screens that looked ready.
- *Done right:* before any generated screen enters a file, run a component-name parity check — list every component in the output, verify each exists in the system *by exact name* (not "looks similar"). Resolve mismatches first: rename to match, or rebuild from the system.

**Trust surface added as an afterthought.**

- *Wrong:* an AI feature ships with a polished happy path and no error, confidence, or fallback states — "edge cases" deferred to post-launch.
- *Cost:* low confidence shows a blank state; a timeout shows a spinner that never resolves; a refusal shows nothing. These aren't edge cases — they decide whether the user trusts the feature, and churn from a first bad AI experience is hard to recover.
- *Done right:* design the trust surface alongside the happy path. Every AI feature's brief includes five required surfaces: happy path, low-confidence, refusal/fallback, three latency/loading states, and at least one error state per failure mode. Missing any → the deliverable is incomplete, like a button with no disabled state.

**Briefing the designer with a feature, not a problem.**

- *Wrong:* "add an AI assistant here" handed over with no problem behind it, no data sensitivity, no regulatory frame, no confidence/fallback expectation, no worst case. The fun "what feature?" question gets answered; the risky data/compliance/fallback ones don't.
- *Cost:* the designer stalls or guesses; the feasibility check runs on assumptions; the wrong job gets solved faster, surfacing in build or in regulatory review.
- *Done right:* bring the one-page Day-1 brief (goal + metric, AI footprint and type, data sensitivity + regulatory frame, uncertainty/fallback expectation, worst case) so the check runs on facts. "We don't know yet" is logged as a named unknown to resolve in week one, not skipped.

![Six design anti-patterns table showing the failure mode, cost, and fix for adding AI because the client asked, running a workshop with no decision, dropping only a Figma handoff, skipping component-system audit, adding trust surface late, and briefing with a feature rather than a problem](diagrams/anti-patterns-card.svg)

---

#### Outcomes

After this section you can:

- **Name** the eight delivery phases (each with its AI-role verb — SCAN · ASSESS · SOLVE · MODEL · CREATE · TEST · ADAPT · BOOST) and say which are in-scope for this Wide path versus recognition-only.
- **Identify** which standard designer activities AI accelerates and which stay manual or human-owned.
- **Spot** at least three design anti-patterns from your seat — e.g. a Figma-only handoff, hallucinated component names, an AI feature with no error states.
- **Brief** a designer with what they need before work starts: business goal + metric, regulatory frame, brand boundaries, data availability.
- **Read** a handoff pack (`CONTEXT.md` + `SPEC.md` + tokens) well enough to judge whether it's complete and estimate the build to first order.

![Wide Theory recap card with the mental model that the designer architects intent and AI executes it, followed by the nine key messages on evidence-first design, decision-closing workshops, rough prototypes, machine-readable context, human judgment, live handoff, explicit audit, context quality, and where time goes](diagrams/key-messages-recap.svg)
