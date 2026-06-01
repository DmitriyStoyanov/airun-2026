# Module 300 — Design

> Unfamiliar term? The full [Glossary](#glossary) lives at the end of this document — open it in a side tab and skip back whenever a term lands cold.

> **"Classic" in this module.** "Classic project" and "classic process" are shorthand specific to this module (not standard industry usage) for the pre-AI baseline: a project whose product is **not** an AI product, run with a design process that originally used no AI. The whole module is about adding **AI Boost** to that classic baseline — AI accelerates the *process*, while the *product* stays classic. When AI lives in the product itself, that's AI-native territory, largely outside this module's scope.

## Table of content

- [**Who is this for**](#who-is-this-for) — track selector (Wide / Deep)
- [**The nine AI design skills**](#the-nine-ai-design-skills--and-what-this-module-covers) — what this module covers vs. awareness-only
- [**1 — Theory**](#1--theory)
    - [**1.1 Wide Theory**](#11--wide-theory-45-min) (~45 min) — for non-designers
        - [Why This Matters for You](#why-this-matters-for-you)
        - [Goal · Time · Audience · Prerequisites](#goal--time--audience--prerequisites)
        - [Designer's work per phase + where AI accelerates it](#designers-work-per-phase--where-ai-accelerates-it) (cross-cutting block + 7 phases of the EPAM delivery framework)
        - [Key Messages / Ideas](#key-messages--ideas)
        - [Outcomes](#outcomes)
    - [**1.2 Deep Theory**](#12--deep-theory-180-min) (~180 min) — for designers
        - [Why This Matters for You](#why-this-matters-for-you-1)
        - [Goal · Time · Audience · Prerequisites](#goal--time--audience--prerequisites-1)
        - [L3 sub-skills covered](#l3-sub-skills-covered) (11 in-scope sub-skills across Phase 1–5 + cross-cutting)
        - [Anti-patterns at depth](#anti-patterns-at-depth) (8)
        - [Human-owned decisions](#human-owned-decisions) (7)
        - [Tool reality-check (2026)](#tool-reality-check-2026) (7 failure modes)
        - [Outcomes](#outcomes-1)
- [**2 — Materials and Links**](#2--materials-and-links)
- [**3 — Practice**](#3--practice)
    - [**3.1 Wide Kata**](#31--wide-kata-120-min) (~120 min) — 5 katas; hands-on lite-execution
        - [Kata 300.1.1 — Feasibility check](#kata-30011--feasibility-check-10-min) (~10 min)
        - [Kata 300.1.2 — Draft user story + base AC](#kata-30012--draft-user-story--base-ac-25-min) (~25 min)
        - [Kata 300.1.3 — Generate visual assets + author tone-of-voice prompt](#kata-30013--generate-visual-assets--author-tone-of-voice-prompt-25-min) (~25 min)
        - [Kata 300.1.4 — Generate UI concepts](#kata-30014--generate-ui-concepts-30-min) (~30 min)
        - [Kata 300.1.5 — Refine AC + package handoff](#kata-30015--refine-ac--package-handoff-30-min) (~30 min)
    - [**3.2 Deep Kata**](#32--deep-kata-300-min) (~300 min) — 4 katas; production-grade execution
        - [Kata 300.2.1 — Orchestrating the Vision (Cross-discipline Synthesis)](#kata-30021--orchestrating-the-vision-cross-discipline-synthesis-60-min) (~60 min)
        - [Kata 300.2.2 — GenUI, Bridging & Prompt Governance](#kata-30022--genui-bridging--prompt-governance-60-min) (~60 min)
        - [Kata 300.2.3 — Systemic Evaluation & Catching Drift](#kata-30023--systemic-evaluation--catching-drift-60-min) (~60 min)
        - [Kata 300.2.4 — Setting up the Day 2 Continuous Loop](#kata-30024--setting-up-the-day-2-continuous-loop-120-min) (~120 min)
- [**4 — Carry-Forward**](#4--carry-forward)
    - [Wide track — Design Handoff Pack](#wide-track--design-handoff-pack)
    - [Deep track — Production Handoff Pack](#deep-track--production-handoff-pack)
- [**5 — Assessment**](#5--assessment)
    - [Wide track assessment](#wide-track-assessment-10-min) (~10 min)
    - [Deep track assessment](#deep-track-assessment-15-min) (~15 min)
- [**Skill and kata map**](#skill-and-kata-map-across-the-design-process) — phases × sub-skills × katas × product type
- [**Glossary**](#glossary) — terms used in this module, grouped by topic

---

## Who is this for

This module is built for two audiences with different depth of immersion. Pick your track in 30 seconds — don't spend time on the other one.

### 🟢 Wide track — for everyone except designers

**Who:** PO · BA · Architect · Dev · QA · Data · Infra · Security · Management — any role on an agile team that collaborates with a designer on an AI-native project.

**What you'll get:** a baseline understanding of the designer's role in the AI Factory, how to write a design request without round-trips, how to read a handoff pack (SPEC.md + CONTEXT.md + tokens), and how to recognize 3 key design anti-patterns when they become your problem.

**Time:** ~45 min theory + ~120 min practice = **~2.5 hours total**.

**Where to go next:** [1.1 Wide Theory](#11--wide-theory-45-min) → [3.1 Wide Kata](#31--wide-kata-120-min).

**What you will NOT find here:** the inner mechanics of Figma MCP, structured prompts and Promptframe patterns for designers, the Day 1 / Day 2 design loop. If those terms sound useful for your work — look at the Deep track instead.

### 🔵 Deep track — designers only

**Who:** UX Designer · Visual Designer · Service Designer · Content Designer on a project with AI-native SDLC. Prerequisite: baseline design craft + Wide foundation from modules 0.1 / 0.2.

**What you'll get:** the transition from ad-hoc AI tool use to **AI Boost on a classic project** — Practitioner-level command of structured prompts, AI-Generated Assets / UI, Agent-Ready Handoff, Agent-Driven Design, and AI UX Evaluation Methods. The output artifact is a full design handoff pack that an AI coding agent accepts without follow-up questions.

**Time:** ~180 min theory + ~300 min practice = **~8 hours total**.

**Where to go next:** [1.2 Deep Theory](#12--deep-theory-180-min) → [3.2 Deep Kata](#32--deep-kata-300-min).

**Can I skip Wide?** If you read other roles' handoff documents confidently and know how PM / BA / Dev / QA perceive AI design — yes, skip it. Otherwise — run through Wide in 15 minutes as a level-setter.

### Quick decision matrix

| Your role  | Track    | Time                                                        |
| ---------- | -------- | ----------------------------------------------------------- |
| Designer   | **Deep** | ~8 hrs (+ optional 15-min Wide level-setter)                |
| Anyone else | Wide     | ~2.5 hrs                                                    |

> *Note on cross-references:* the `1.1 Wide Theory` / `1.2 Deep Theory` / `3.1 Wide Kata` / `3.2 Deep Kata` sections referenced above are part of the full module outline and will be added to this canonical file as they are finalized from the working draft.

---

## The nine AI design skills — and what this module covers

The AI Design Skill Matrix has nine macro-skills in three groups. This module (300) teaches the **AI-as-a-tool** and **strategy & evaluation** skills as *boosters on a classic project* — hands-on, with katas. The **AI-as-part-of-the-product** group is covered at awareness level only.

| Group | Macro-skill | In this module |
| --- | --- | --- |
| **I · AI as a tool** *(booster on any project)* | **1 · AI Literacy and Ethics** | Used — hands-on (katas) |
| | **2 · AI-Augmented Production** | Used — hands-on (katas) |
| | **3 · AI Prompt Engineering for Design** | Used — hands-on (katas) |
| | **4 · AI Design-to-Code Delivery** | Used — hands-on (katas) |
| **II · AI strategy and evaluation** | **8 · AI Experience Evaluation** | Used — evaluation methods only |
| | **9 · AI Business Strategy and Service Design** | Used — Service Blueprinting (Scenario A) only |
| **III · AI as part of the product** | **5 · Conversational Design** | Awareness only |
| | **6 · AI Trust UX Patterns** | Awareness only |
| | **7 · AI Feedback Loop Design** | Awareness only |

*Groups I and II are taught hands-on with katas; group III is covered at awareness level only.*

---

## 1 — Theory

### 1.1 — Wide Theory (~45 min)

#### Why This Matters for You

If you've worked with a designer on a project where AI shows up — in the product, in the design tooling, or both — you've probably hit one of these: a Figma file that doesn't match what gets built; AI-generated components whose names don't exist in the design system; estimates that overshoot or undershoot because nobody knew AI changes designer time; a handoff conversation that takes three round-trips because the designer assumed something you didn't ask about. And the ones that bite later: an AI-generated research report you're not sure you can trust — was the designer's prompt even right?; a discovery summary where you can't tell whether AI quietly hallucinated, dropped a key insight, or ignored a business constraint; a set of synthetic personas nobody can explain the basis of; a first round of AI concepts that somehow took *longer* than sketching in Figma would have.

Those frictions aren't personal. They come from each role applying classic mental models to a process where the designer's role has shifted. This section gives you the updated mental model — what designers do now, what AI changes, what stays human — so the next handoff goes faster and the next estimate is closer. One image ties it together and recurs throughout this module: the designer is an **architect of intent** — they decide what to build and why, then hand it to AI agents as machine-readable context to execute.

#### Goal · Time · Audience · Prerequisites

- **Goal:** recognize what a designer does at each phase of a classic EPAM delivery project, where AI accelerates that work in 2026, and which signals indicate something is wrong. Use this understanding to write better design requests, read handoff documents fluently, and estimate AI-augmented design effort more accurately.
- **Time:** ~45 min reading + ~120 min [Wide Kata](#31--wide-kata-120-min).
- **Audience:** all non-designers on an AI-native project team — see [Who is this for](#who-is-this-for) above for the full role list.
- **Prerequisites:** modules 0.1 / 0.2 of the bootcamp (Wide foundation: AI-Native SDLC, team-maturity model, AI agents). No design craft required.

#### Designer's work per phase + where AI accelerates it

> **Calibration — two things to keep in mind before reading the tables:**
>
> - **AI Boost on a classic project = the calibration anchor of this module.** AI accelerates the designer's work, but is not a core component of the product itself.
> - **The AI sub-skills below augment, not replace, the full designer portfolio.** Classic design craft — user research, interaction design, visual design, content design, service design, accessibility, design systems — remains the foundation. AI sub-skills combine with classic ones in different proportions depending on project type, phase, and constraints. The tables below show only the AI-accelerated slice; the rest of the designer's work continues as classic craft.

Columns are the seven phases of the EPAM delivery framework; rows are the 11 in-scope sub-skills. ● = applied in this phase · ○ = carryover / reused.

| Sub-skill | 1 · FRAME | 2 · INVESTIGATE | 3 · ENVISION | 4 · ANALYZE & DEFINE | 5 · DESIGN & DEVELOP | 6 · LAUNCH & SCALE | 7 · OPERATE & OPTIMISE |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **3-1 AI Prompt Engineering** *(cross-cutting)* | ● | ● | ● | ● | ● | ○ | ○ |
| **3-3 Prompt Library Governance** *(cross-cutting)* | ● | ● | ● | ● | ● | ○ | ○ |
| **1-1 AI Feasibility Assessment** | ● | | | | | | |
| **8-2 Synthetic Persona Testing** | | ● | ○ | | | | |
| **9-1 AI Service Blueprinting** *(Scen. A)* | | ● | ○ | | | | |
| **2-1 AI-Generated Assets** | | | ● | | | ○ | |
| **2-2 AI-Generated UI Design** | | | ● | | ○ | | |
| **8-1 AI UX Evaluation Methods** | | | | ● | | | ○ |
| **4-2 AI User Stories & Acceptance Criteria** | | | | ● | ○ | | |
| **4-1 Agent-Ready Handoff** | | | | | ● | | |
| **4-3 Agent-Driven Design** | | | | | ● | | |

*Phases 6–7 carry only ○ marks: AI acceleration there is largely beyond this module's L3 scope — already-learned sub-skills are reused, no new ones introduced.*

##### Cross-cutting skills (apply across all 7 phases)

| Sub-skill                         | Before bootcamp                                            | After bootcamp                                                                                                                       |
| --------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **[3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)**     | Ad-hoc prompts; unpredictable result                            | Structured prompts (Role / Context / Style / Scope / Constraints; named-framework family RTF / RACE / COAST / ROSES / CRISPE); reproducible result; contributes to the team's prompt library     |
| **[3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md)** | Each designer keeps prompts locally or doesn't store them at all | Maintains a project-level prompt library: structures, versions, hands off to new participants; org-wide governance is outside L3 scope    |

##### Phase 1 — FRAME (Kickoff & Setup)

**Classic goal:** alignment of the team and the client around goals/ambitions; project setup for success; user-centric foundation.
**Classic SoW for the designer:** kickoff workshop · evaluation of existing information · journey mapping (as-is) · documentation review · initial design exploration (mood boards) · baseline research.
**AI accelerates exactly these activities (before → after bootcamp):**

| Sub-skill                         | Before bootcamp                                              | After bootcamp                                                                                                                                                                                                  |
| --------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md)** | No systematic approach; "let's add AI" without assessment         | Uses two templates: (1) AI-Product Readiness — whether the project is ready to become AI-augmented; (2) AI Booster Feasibility — client permission, data availability, which parts of the process can be automated |

##### Phase 2 — INVESTIGATE (Research)

**Classic goal:** discovery — inward analysis of as-is + outward exploration of trends and best practices; prioritization of features by impact.
**Classic SoW for the designer:** user research · industry / user / e-commerce trends scan · customer mindset + persona profiles · JTBD definition · experience opportunities based on insights · user testing planning (screener, recruiter brief).
**AI accelerates exactly these activities (before → after bootcamp):**

| Sub-skill                                                            | Before bootcamp                                                                           | After bootcamp                                                                                                                                             |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)**                                    | Proto-personas based on designer's hypotheses; limited parameter set, becomes outdated quickly | Builds detailed personas from large data sets; uses them to validate design decisions, auto-tests, and surface non-obvious insights; kept current automatically |
| **[9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)** (Scenario A — AI as a drafting tool) | Blueprint is created manually or is absent                                                     | Generated quickly by prompt; automatically kept current as functionality or context changes, accounting for all connections and consequences                    |

##### Phase 3 — ENVISION (Concept & Prototype)

**Classic goal:** envision the future experience and customer support strategy; validate the concept through prototypes, testing, iteration.
**Classic SoW for the designer:** envision workshop (playback of findings + prioritization of needs) · wireframes for key journeys · clickable prototypes (high-fidelity or low-fi) · UX / resonance / usability testing.
**AI accelerates exactly these activities (before → after bootcamp):**

| Sub-skill                      | Before bootcamp                                                                              | After bootcamp                                                                                                                          |
| ------------------------------ | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **[2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md)**    | Generates assets (illustrations, icons, copy) ad-hoc; takes the first acceptable output unaudited | Generates + audits assets: brand fit, accessibility, IP risk; recognizes sub-par output before it reaches production                         |
| **[2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md)** | Doesn't use, or uses ad-hoc without a system                                                      | Generates and prototypes full UI / screens in Figma Make / Builder.io / Lovable (Day 1 / greenfield); checks compliance                       |

> **Carryover from Phase 2:** [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md) is applied here as pre-validation of generated variants (catching obvious blockers without a recruitment cycle); [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md) is brought to a full-fledged blueprint that includes the AI swim-lane.

##### Phase 4 — ANALYZE & DEFINE (Synthesis)

**Classic goal:** crystallise target vision; build case for change; recommendations to move forward; comprehensive final report.
**Classic SoW for the designer:** further iterations on design based on testing insights · packaged project wrap-up (final report with journey, discoveries, plan).
**AI accelerates exactly these activities (before → after bootcamp):**

| Sub-skill                                                | Before bootcamp                                                                                                  | After bootcamp                                                                                                                                                                                                                            |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)**                         | Heuristic eval and usability analysis done manually; analysis takes days; evaluation of new screens requires recruiting | AI accelerates eval: AI-assisted heuristic scoring, automated usability analysis, eval on AI-generated UI with synthetic users — without a recruitment cycle                                                                                  |
| **[4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md)** (drafting) | Designer doesn't participate in formulating AC; design requirements are communicated verbally or via Figma             | Designer adds design-specific AC to BA stories: component names, states, token references, visual acceptance gates — in a format that an AI coding agent (Claude Code, CodeMie Claude, or an IDE-hosted agent like Cursor's) can interpret and validate                                    |

> **Collaboration model:** the designer co-authors AI-AC with the BA, typically as a brief Three-Amigos review (designer + BA + QA) before handoff.

##### Phase 5 — DESIGN & DEVELOP (Detailed Design & Handoff)

**Classic goal:** transform actionable plans into tangible products/services; detailed design → functional elements → testing.
**Classic SoW for the designer:** detailed design creation · component variants and design system extension · accessibility audit · NFR negotiation with architecture · build collaboration and development support · handoff annotation.
**AI accelerates exactly these activities (before → after bootcamp):**

| Sub-skill                   | Before bootcamp                                                          | After bootcamp                                                                                                                                              |
| --------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)** | Figma file + verbal explanations; dev spends hours on interpretation          | SPEC.md + CONTEXT.md + design tokens; AI coding agent consumes without follow-up questions                                                                       |
| **[4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md)** | Designs exclusively in Figma; no connection between design and the codebase   | Connects an AI agent (Claude Code; CodeMie Claude; or an IDE's built-in agent like Cursor's) to the Figma library via the Figma MCP Server and to Storybook; iterates design through CLI / IDE — not only in Figma; Day 2 production-connected loop |

> **Carryover from Phase 3:** [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) (Day 1 / greenfield) feeds into Day 2 production. The designer carries forward only the parts of the Day 1 concept that already match the team's production design system + tokens; everything else is rebuilt in Figma against real components before the Day 2 loop starts.
> **Carryover from Phase 4:** [4-2 User Stories & AC](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) transfer into the handoff context together with SPEC.md.

##### Phase 6 — LAUNCH & SCALE (Go-to-Market)

**Classic goal:** market introduction · user acquisition · scaling the product/service to a wider audience.
**Classic SoW for the designer:** launch readiness review · onboarding flow finalization · coordination with marketing/sales · scaling decisions.
**AI acceleration:** primary L3 outcomes of this phase are **outside the module's scope**. Within the module, already-known skills apply — [2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) for launch variants / localization, [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) for copy prompts. Deeper work (A/B variant generation, launch comms automation) falls outside the course's L3 criteria.

##### Phase 7 — OPERATE & OPTIMISE (Post-launch)

**Classic goal:** smooth operation · continuous improvement based on feedback and performance data.
**Classic SoW for the designer:** operations management · user feedback collection · performance optimisation · design system governance · team mentoring · strategic direction.
**AI acceleration:** primary L3 coverage of this phase lives largely in [Skill 7 AI Feedback Loop Design](../_ready_to_levelup/skills/7-ai-feedback-loop-design.md) and [2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md) — **both outside the module's L3 scope**. Within the module, [8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) continues to be used for continuous heuristic evaluation and regression detection.

> **Outside this module's scope:** AI-product-design skills (Practitioner Skills 5–7) and Expert-level systemic skills (information architecture, design-system AI automation, AI-augmented CI/CD, full AI-service blueprinting) — the module builds awareness, not after-bootcamp outcomes.

#### Key Messages / Ideas

1. **The designer is an architect of intent, not a pixel-pusher.** The designer's core job is to architect *intent* — what to build and why — and hand it over as machine-readable context (SPEC.md, CONTEXT.md, design tokens, the Figma library exposed via the Figma MCP Server) that AI agents execute. The primary output is no longer a visual file for human readers; it's the context an AI coding agent compiles from. This is the module's through-line image: *the designer architects intent; the AI executes it.*
2. **AI accelerates production; it does not replace judgment.** Asset generation, UI variants, evaluation cycles speed up substantially. Brand decisions, novel interaction patterns, accessibility from lived experience, and ethical trade-offs stay human-owned. A designer delegating those to AI is an anti-pattern you can flag.
3. **The handoff is no longer a static drop.** It's a live, queryable surface the AI coding agent reads in real time. Quality of that surface determines code quality more than the visual design does. Developers — and their AI agents — no longer *interpret* the design from a picture; they *compile* it from the SPEC, design tokens, and Code Connect mappings. Precision in the handoff now matters more than visual polish.
4. **AI-generated design requires an explicit audit step.** Without it, AI UX Debt accumulates downstream as silent bugs (broken states, hallucinated component names, generic-looking visuals, missing edge cases). When you see AI output reaching production unaudited — escalate.
5. **AI output quality = context quality — garbage in, garbage out, instantly.** The biggest lever on what AI produces is the context it's given: clear goals, hard constraints, business rules. A vague brief yields plausible-but-wrong output the same minute. The context you hand the designer — and the context the designer hands the AI — shapes the result more than the choice of tool does.

#### Outcomes

After this section, you can:

- Place the designer on the EPAM 7-phase delivery framework — name which phases consume designer effort and which don't.
- Identify which classic designer activities AI accelerates (using the per-phase artifact above), and which activities stay manual or human-owned.
- Spot at least three design anti-patterns visible from your role — for example, generic AI imagery in brand-critical contexts, hallucinated component names in the handoff, missing edge-case states in AI-generated UI.
- Articulate to a designer what context they need from you to do AI-augmented work on a feature: business goals, regulatory constraints, brand boundaries, data availability.
- Read a designer's handoff pack (SPEC.md + CONTEXT.md + design tokens) fluently enough to recognise when it is complete enough to support engineering estimation.

---

### 1.2 — Deep Theory (~180 min)

*Audience: designers. Scope: the same L3 perimeter shown in [1.1 Wide Theory](#11--wide-theory-45-min) above.*

#### Why This Matters for You

For a designer who's worked classic engagements for years, AI changes WHAT lands on your plate, WHEN it lands, and WHO consumes your output. A team engagement that used to look like "discovery → research → concept → prototype → handoff" now interleaves AI-augmented activities at every phase: an AI feasibility check; concept generation in Figma Make that takes 20 minutes instead of 4 hours but needs 2 hours of audit; handoff packs that AI coding agents read directly so the SPEC.md becomes load-bearing, not just a reference document.

This section moves you from ad-hoc AI tool use ("you tried it once, output was mixed") to **AI Boost on a classic project**. The practical minimum to run a designer role on a real team engagement, leveraging AI as a multiplier without losing craft control. Not Practitioner-grade depth on AI-native products (that's a separate growth track); enough to deliver with confidence. Throughout, hold the module's through-line image: you are the **architect of intent** — you make intent explicit and machine-readable, then direct AI agents to execute it. AI handles production; you own the intent. (When AI sits inside the product itself — beyond this module's main scope — the same image goes one level deeper: you architect the intent of the AI's *behaviour*, often as an Observe–Orient–Decide–Act loop; see [OODA Loop](#glossary).)

If at any point you want to go deeper than this section allows — each sub-skill below links to its full Novice → Intermediate → Advanced → Expert card in the AI Skill Matrix. This section gives you the practical floor; the matrix gives you the ceiling.

#### Goal · Time · Audience · Prerequisites

- **Goal:** practical minimum AI competency to run a designer role on a team engagement where AI accelerates the process (and possibly appears in the product). After this section, you can decide where AI fits, write AI-aware AC, generate-and-audit visual assets and UI concepts, produce a handoff pack an AI coding agent consumes without follow-up, and evaluate AI features without slowing the team.
- **Time:** ~180 min reading + ~300 min [Deep Kata](#32--deep-kata-300-min).
- **Audience:** UX / Visual / Service / Content designers with ≥ 2 years classic engagement experience. Prerequisite: comfortable with the standard design discovery → delivery flow.
- **Prerequisites:** bootcamp modules 0.1 / 0.2 (Wide foundation) + section [1.1 Wide Theory](#11--wide-theory-45-min) of this module (designer's work per phase + where AI accelerates it).

**EPAM platform anchors** — bookmark these before reading further:

- [CodeMie](https://auth.codemie.lab.epam.com/) — EPAM's agent-based dev environment (full entry in the [Glossary](#glossary)).
- [DIAL](https://chat.lab.epam.com/) — multi-LLM platform; access to Claude / GPT / proprietary models from one interface.
- [LEAP](https://leap.epam.com/) — AI/Run framework portal; SDLC tooling + methodology hub for generative AI delivery.
- [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) — reusable prompts approved for EPAM use.

**Tool tiers** referenced throughout:

- **EPAM-approved:** Figma AI (Make), Cursor, VS Code, Claude Code, CodeMie.
- **Industry alternatives** (use only if your engagement explicitly approves them): Lovable, Builder.io, Midjourney, Adobe Firefly, v0, Perplexity.

Full definitions of each tool live in the [Glossary](#glossary).

The spine of the Deep track is the move from Day 1 (fast greenfield generation) to Day 2 (a production-connected design-to-code loop). The designer is the architect of intent; the AI executes.

```mermaid
flowchart TB
    subgraph D1["Day 1 — generative scaffolding (greenfield)"]
        A1["Structured prompt / Promptframe — 3-1 AI Prompt Engineering"] --> A2["Generate UI in Figma Make / Lovable / v0 — 2-2 AI-Generated UI Design"] --> A3["Audit and bridge into the real design system"]
    end
    subgraph D2["Day 2 — production-connected loop"]
        B1["CONTEXT.md + SPEC.md + design tokens — 4-1 Agent-Ready Handoff"] --> B2["AI agent via Figma MCP + Storybook — 4-3 Agent-Driven Design"] --> B3["Code prototype; change a token to re-generate"]
    end
    A3 -->|"carry only design-system-matching parts"| B1
    classDef d1 fill:#fff3cd,stroke:#e0a800,color:#000;
    classDef d2 fill:#d1ecf1,stroke:#17a2b8,color:#000;
    class A1,A2,A3 d1;
    class B1,B2,B3 d2;
```

#### L3 sub-skills covered

Eleven sub-skills land on your plate as a designer running AI-Boost work on a team engagement. They're organised below in the same order as Phase 1 → Phase 5 of the [Designer's work per phase + where AI accelerates it](#designers-work-per-phase--where-ai-accelerates-it) artifact in 1.1 above. For each: what the practical minimum looks like, the concrete craft moves you must be able to do, the common mistakes that cost teams sprint-time, and when a sub-skill goes beyond this module's L3 scope (with a pointer to the relevant skill card).

##### Cross-cutting

###### [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)

**Practical minimum.** You write structured prompts (Role / Context / Style / Scope / Constraints) for any design task you delegate to AI — never ad-hoc one-line prompts in production work. A structured prompt is reproducible: you can hand it to a colleague and they'll get a similar-quality output. Without this discipline, every prompt is a snowflake and the team can't share velocity.

**Concrete craft moves.**

1. Convert a problem statement ("I need a tone-of-voice for AI Insights summaries") into a four-slot structured prompt (Role / Context / Style / Constraints) in under 5 minutes.
2. Use chat AI to *polish* your draft prompts before running them in a generation tool — this is the single biggest output-quality multiplier.
3. Test the same structured prompt in two different models or tools (e.g. Claude vs GPT, Figma Make vs Lovable) and observe output drift.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude for polishing, [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) for templates. For deeper prompt work (RAG-grounded prompts, agent-orchestration prompt chains), see [Skill 3](../_ready_to_levelup/skills/3-ai-prompt-engineering-for-design.md) for details.

###### [3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md)

**Practical minimum.** Your project has a single prompt library — not five designers each keeping prompts in their own personal notes. The library has structure (one folder per use case), versioning (you can roll back a prompt that started producing bad output after a model upgrade), and a one-line "what this is for" note per prompt. At project scope, that's enough.

**Concrete craft moves.**

1. Create a folder structure in the project's shared workspace on day one (or co-opt the [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) for project-scoped prompts). Folders by use case: discovery, generation, evaluation, handoff.
2. Establish a one-line PR-style review rule: any new prompt that hits production output needs a second designer's eye. Catches half of prompt failures before they reach the AI tool.
3. When a model version changes (Claude 4.6 → 4.7, GPT family rotation) — re-test the top 5 prompts in the library, log drift, update structured prompts if needed.

**Tools + escalation.** EPAM-approved primary: the project's prompt library (in Confluence / [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) — pick one and stick).

##### Phase 1 — FRAME

###### [1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md)

**Practical minimum.** You can run the two-branch feasibility check from [Kata 300.1.1](#kata-30011--feasibility-check-10-min) on any AI-touched engagement: (1) can the team use AI in delivery? (permissions, sensitive data, contractual gates, approved tools); (2) can the product carry AI? (data readiness, regulatory framework, worst-case scenario). You do this once at kickoff and re-check whenever something significant changes (new regulatory finding, new data scope, etc.).

**Concrete craft moves.**

1. Push back on "let's add AI" suggestions from PM / client / your own team that haven't passed the feasibility check. The most common reason an AI feature fails by month 3 is that nobody asked the gate questions at month 1.
2. Distinguish "AI in process" (you using Claude / CodeMie / Figma AI) from "AI in product" (end-users see model output). These are separate decisions with separate permissions, separate constraints, separate risks. Conflating them is a junior mistake.
3. Produce a Yes / Conditional / No verdict per branch with a one-line rationale and an approved-tools list. Hand to PM / engineering lead as the project's AI scope document.
4. Apply an **Input Filter** to what the BA hands you. Garbage in surfaces instantly: a thin brief from Module 200 yields a beautiful but unbuildable concept, so push it back for rework rather than filling the gaps with guesses — name exactly what's missing. Note that AI-model constraints (latency, data availability, hallucination risk) only apply when the feature itself uses AI (AI in product); a classic feature still needs goals, constraints, and success criteria, but not those AI-specific ones.

**Tools + escalation.** EPAM-approved primary: the Kata 300.1.1 questionnaire as your repeatable tool. For an AI-in-product feature that's high-risk-classified (EU AI Act high-risk, financial autonomous decisions, healthcare diagnosis), see [6-2 AI Risk & Compliance Audit](../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md) for deeper analysis.

##### Phase 2 — INVESTIGATE

###### [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)

**Practical minimum.** You can prompt an AI agent to play a persona that matches your real user segment (with caveats and constraints), walk it through your prototype, and capture friction. This catches obvious blockers in 30 minutes that would otherwise need a recruitment cycle. You DO NOT use synthetic personas as a substitute for real users on critical decisions — only as cheap pre-validation.

**Concrete craft moves.**

1. Build a Persona structured prompt with at least these fields: role + tenure, key job, what they know / don't know, attitude to AI, specific worries (regulatory, time pressure, etc.). Vague personas produce vague output.
2. Walk the persona through the prototype turn-by-turn — "you're now on screen X, what's your first action?" — and log every moment of friction. This is structured, not free-form.
3. Tag every finding as either "synthetic-sufficient" (cosmetic, layout, copy clarity) or "needs real user" (trust, edge-case interpretation, ethically sensitive decisions). Never deploy on synthetic-only validation when the second tag fires.

**Where synthetic is *not* enough.** A synthetic persona is grounded only in the model's training data plus the prompt you give it — not in your real users — so its output is a hypothesis to check, never evidence. Don't validate on synthetic-only when the decision turns on value judgments, controversial or persuasive UX patterns, cultural nuance, or sensitive contexts (health, finance, vulnerable users). There, synthetic pre-validation can still narrow the question — but a real-user round is non-negotiable before you ship.

**Tools + escalation.** EPAM-approved primary: an AI agent such as CodeMie Claude for persona simulation. For population-scale modelling (50+ synthetic personas, statistical confidence intervals), see [Skill 8 AI Experience Evaluation](../_ready_to_levelup/skills/8-ai-experience-evaluation.md) for details.

###### [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)

**Practical minimum.** Scenario A only — you use AI as a drafting tool to generate a classic service blueprint (4 swimlanes: User Actions / Frontstage UI / Backstage Systems / Support Processes) from a one-paragraph business description, then audit and correct it. You're not (yet) designing services where AI is a participant with its own swimlane — that's Scenario B, beyond this module's scope.

**Concrete craft moves.**

1. Write a one-paragraph "what this service does, who uses it, what triggers it" — feed it to CodeMie Claude or DIAL with a structured prompt asking for a 4-swimlane blueprint table.
2. Audit the AI's blueprint: is every step in the right swimlane? Are critical handoffs visible? Are dependencies between swimlanes explicit? AI will produce a plausible-looking blueprint that's missing two critical steps — your audit catches them.
3. Use the AI-drafted blueprint as the starting point for a stakeholder review session. The team iterates on a concrete artifact instead of starting from a blank board.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for drafting; Miro / FigJam for the audited final. For Scenario B (AI as a participant with its own swimlane), see the [full 9-1 card](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md) for details.

##### Phase 3 — ENVISION

###### [2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md)

**Practical minimum.** You can generate visual assets (icons, illustrations, mood-board images, dummy copy) using AI image / asset tools and audit each output against four criteria — brand fit, technical quality, accessibility, IP / provenance risk — before it enters a design file. You skip the audit nowhere; "looks fine" is not an audit.

**Concrete craft moves.**

1. Use Figma AI (Make) for in-Figma asset generation when you can — keeps assets inside the design system. For richer image work outside Figma, use industry-tier tools (Adobe Firefly for brand-safe, Midjourney for breadth) only if your engagement explicitly approves them.
2. Run the four-criteria audit on every generated asset before placing it in a design file. Most failures: brand-colour drift (AI added a saturated accent), accessibility fail (low-contrast text inside the asset), IP echo (the asset looks suspiciously like a recognisable mark).
3. Keep a one-row log per asset: prompt used + tool + audit verdict + decision (kept / edited / discarded). Over an engagement this log becomes your provenance trail when the client asks "where did this image come from?"

**Tools + escalation.** EPAM-approved primary: Figma AI (Make). Industry alternatives (only with engagement approval): Adobe Firefly, Midjourney. For a full team asset-governance policy with org-wide review cadence, see [Skill 2](../_ready_to_levelup/skills/2-ai-augmented-production.md) for details.

###### [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md)

**Practical minimum.** Day 1 design — you generate full UI / screens / multi-screen flows in greenfield mode using Figma Make / Lovable / Builder.io / v0, audit the output against design system + accessibility + state coverage + content edge cases, and bridge the bridgeable parts into your real Figma file. You don't yet drive Day 2 production-connected iteration via MCP — that's 4-3 (the next sub-skill), beyond this module's scope for full execution.

**Concrete craft moves.**

1. Write a polished prompt (per 3-1 structured prompt discipline) that includes: user story + AI-AC + tone-of-voice + brand baseline + AI source marker. Generate concept #1.
2. Generate concept #2 and #3 in different tools (Figma Make vs Lovable vs v0) using the same prompt — see how tool aesthetic biases shift output (this is the [Kata 300.1.4](#kata-30014--generate-ui-concepts-30-min) exercise applied in real engagements).
3. Audit each part of the Day 1 concept for **production-DS parity** — does it use the same components and design tokens your team ships in Storybook? Parts that match flow into Day 2 unchanged. Parts built against an external library (Material Design, generic web components) or invented from scratch must be rebuilt in Figma against real production components before MCP handoff — otherwise the Day 2 AI agent will produce code referencing components that don't exist in your codebase.
4. For complex screens with multiple distinct regions, author a **Promptframe** (per [NN/G](https://www.nngroup.com/articles/promptframes/)) instead of a single global prompt: attach a per-element prompt to each wireframe block (header, summary, action bar, footer) describing what should populate that block + the business context. Tools like Figma Make read the attached prompts; the output is more controlled than a one-prompt-fits-all approach.
5. Expect the first generated concept to cost *more* time than a Figma sketch would, not less — AI's first pass is often generic or ignores half the brief. The savings come on iterations 2–4, not iteration 1. Don't ship the first output; iterate by tightening the Promptframe per element (per move 4) rather than re-rolling the whole-screen prompt. Budget concept work as generate-audit-refine cycles, not one-shot generation.

**Tools + escalation.** EPAM-approved primary: Figma AI (Make). Industry alternatives (with engagement approval): Lovable, Builder.io, v0. Day 2 production-connected iteration via MCP / Code Connect / Figma Skills is covered in [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) (next sub-skill).

**Figma-first or agent-driven-first?** Use Day 1 Figma-style generation (this sub-skill) when the screen is greenfield, the design system isn't settled, or you're exploring directions — the disconnected speed is worth it. Go straight to Day 2 agent-driven composition (4-3) when a production design system + Code Connect already exist and the screen is mostly assembled from known components — generating greenfield concepts there just creates bridging work you'll throw away.

##### Phase 4 — ANALYZE & DEFINE

###### [8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)

**Practical minimum.** You can run AI-accelerated heuristic evaluation, AI-assisted usability analysis, and evaluation of AI-generated UI against synthetic users — all without a recruitment cycle. That means evaluation cycles in days, not weeks; you can hit two evaluation rounds where you'd otherwise hit one.

**Concrete craft moves.**

1. Prompt CodeMie Claude / DIAL with the design + the relevant heuristic set (Nielsen, Amershi for AI features) → get a first-pass scorecard. Audit it before sharing with the team; the AI catches obvious violations and misses subtle ones.
2. Use synthetic persona walkthroughs (per 8-2) on the generated UI for cheap pre-real-user validation. Tag findings as synthetic-sufficient vs needs-real-user before deciding what to fix and what to test live.
3. Run AI eval on Day 1 concepts BEFORE bridging them into the design system — catches structural failures cheaply, saves bridging work.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for eval prompting. For continuous post-launch AI UX monitoring infrastructure, see [8-5 Continuous AI UX Evaluation](../_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md) for details.

###### [4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md)

**Practical minimum.** You can extend any user story for an AI feature with six AI-specific AC clauses — confidence, refusal / fallback, latency, disclosure, feedback, negative AC — each testable (specific threshold, observable condition). This is the difference between a working AI feature and a regulatory / reputational incident. You write these alongside the BA, not after the BA hands off.

**Concrete craft moves.**

1. Take any AI feature's base AC and add the six AI-specific layers using the template from [Kata 300.1.2](#kata-30012--draft-user-story--base-ac-25-min) — confidence prefix, fallback message, latency budget + skeleton + timeout, disclosure badge + tooltip, feedback control, must-NOT list.
2. Refine each AI-AC with design specifics (component name, variant, token, placement, visual gate) once the concept is chosen — this is the [Kata 300.1.5](#kata-30015--refine-ac--package-handoff-30-min) refinement step.
3. Run a Three-Amigos review with BA + QA on the AC set before handoff. Designer's AI-specific knowledge usually adds 3–5 clauses the BA missed.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for AC drafting + review. The AC layer is your handoff to engineering; full handoff packaging is 4-1.

##### Phase 5 — DESIGN & DEVELOP

###### [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)

**Practical minimum.** You can produce a handoff pack — CONTEXT.md + SPEC.md + design tokens + asset references — that an AI agent (Claude Code as CLI; CodeMie Claude inside the CodeMie platform; or your IDE's built-in agent like Cursor's) reads directly and uses to generate code without follow-up questions. The handoff is no longer a static drop of a Figma file; it's a live, queryable surface.

**Concrete craft moves.**

1. Write a CONTEXT.md that orients the agent: feature in one sentence, who uses it, technical environment, hard constraints (regulatory + brand + data), out-of-scope items, related artifacts. ≤ 1 page.
2. Write a SPEC.md that lists components + states + design tokens + linked AC + asset references. The agent reads this as the implementation contract.
3. Run the Definition of Handoff Done checklist (per [Kata 300.1.5](#kata-30015--refine-ac--package-handoff-30-min)) before shipping the pack. If any item fails, fix before the dev team starts.
4. Wire the SPEC to maintain itself. A SPEC.md you hand-edit after every Figma change rots within days — designers don't maintain docs, and a stale SPEC is worse than none because the agent trusts it. The only version that survives a sprint is one an AI agent regenerates from the Figma file via the Figma MCP Server. If you can't set up that loop yet, keep the SPEC small and treat MCP-driven regeneration as the target state — flag it to whoever owns the pipeline.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude as the agent that consumes the pack; dev-side environments hosting / acting as agents: Cursor and VS Code (IDEs), Claude Code (CLI agent). If your engagement needs MCP-connected Figma → agent → code real-time sync — that's 4-3 territory.

**Working SPEC vs cargo-cult SPEC.** The failure mode that costs the most sprint time isn't a missing SPEC — it's a SPEC that *looks* like a SPEC but carries no decisions. A junior hands over a user flow that reads "user clicks button → AI generates response": technically a spec, functionally nothing. A working SPEC pins down what an AI coding agent cannot guess. Run the **Definition of SPEC Done** on every screen-level SPEC before handoff:

| Check | Cargo-cult SPEC (looks done) | Working SPEC (is done) |
| --- | --- | --- |
| **State model** | "shows the AI summary" | Every state named — empty / loading / streaming / success / low-confidence / refusal / error — each with its UI |
| **Error & edge states** | happy path only | Timeout, empty data, model refusal, partial response — each with a defined fallback UI |
| **Latency budget** | absent | Explicit ceiling (e.g. p95 ≤ 2 s) + skeleton/loading treatment + timeout behaviour |
| **Fallback contract** | "handle errors gracefully" | The exact fallback message + which component renders it + whether the user can retry |
| **Token & component binding** | "primary button" | Real component name + variant + the design tokens the codebase actually ships |

If any of your answers sit in the middle column, the SPEC is cargo-cult — fix it before the dev team (or their agent) starts. Otherwise you've only moved the ambiguity downstream, where resolving it costs an order of magnitude more.

<details>
<summary><b>Copy-paste prompt — automated SPEC-Done check</b></summary>

Paste your SPEC.md where shown and run it in a chat AI:

```
You are a senior design-engineering reviewer. Audit the SPEC.md below against the Definition of SPEC Done. For each of the five checks, answer PASS or FAIL with one line of evidence quoted from the SPEC (or "missing"):

1. State model — are all states named (empty / loading / streaming / success / low-confidence / refusal / error), each with its UI?
2. Error & edge states — timeout, empty data, model refusal, partial response, each with a defined fallback UI?
3. Latency budget — an explicit ceiling (e.g. p95), a loading treatment, and timeout behaviour?
4. Fallback contract — the exact fallback message, which component renders it, and the retry path?
5. Token & component binding — real component names + variants + design tokens that ship in the codebase (no invented names)?

Then give a verdict — WORKING SPEC (all five pass) or CARGO-CULT SPEC (any fail) — and a bullet list of exactly what to add to reach a working SPEC.

SPEC.md:
<paste your SPEC here>
```
</details>

###### [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md)

**Practical minimum.** You can consume an existing Figma MCP + Code Connect + design tokens pipeline that someone else configured. You direct an **AI agent** (Claude Code as a CLI; CodeMie Claude inside the CodeMie platform; or a built-in IDE agent like Cursor's) against your Figma library via the Figma MCP Server and get production-connected code edits. You don't yet set up the full pipeline from scratch — that's a separate, org-level effort beyond this module. On most team engagements you inherit a pipeline; the practical minimum is using it competently.

**Concrete craft moves.**

1. Day 2 loop: launch an **AI agent** — Claude Code (CLI in the terminal), CodeMie Claude (Claude agent inside the CodeMie platform), or your IDE's built-in agent (e.g., Cursor) — and connect it through the **Figma MCP Server** to the team's Figma library + Storybook. The agent reads the published library — typically as React code (Code Connect mappings / NPM package) — and composes the screen from real production components, returning code, not just design visuals. The alternative greenfield path is Day 1 via **Figma Make** (a built-in Figma AI function that generates design + components inside Figma itself); useful as input to Day 2, but not Day 2 itself, because its output is not wired to production codebase.
2. Tokens update loop: change design tokens in Figma → verify they propagate through the project pipeline (Figma → published library → AI agent) → audit the AI-generated code against the new tokens. This is the Day 2 token-update loop.
3. Document the project's token + MCP + Skills setup for the team (where credentials live, how to onboard a new designer). On any multi-month engagement you'll need to onboard someone — be ready.
4. Carry your Day 1 Promptframes (per [NN/G](https://www.nngroup.com/articles/promptframes/) — wireframe with per-element prompts) into the Day 2 loop: the attached per-element prompts also direct the Day 2 agent when it composes from real Storybook components, not only the Day 1 generator.

**Tools + escalation.** EPAM-approved primary: Claude Code (CLI) / CodeMie Claude (in CodeMie) / Cursor (IDE with agent) / VS Code (IDE hosting Claude Code CLI or other agents) — all connected to Figma via the Figma MCP Server. For full pipeline architecture (token system + MCP infrastructure + Figma Skills library at org scope), see the [full 4-3 card](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) for details.

#### Anti-patterns at depth

Eight failure modes that show up consistently when designers attempt L3 work without practical grounding. Each is a "you've crossed the line" signal — when you see it in your own work or someone else's, intervene.

**1. Prompt-shopping instead of structured prompt authoring.** Designer generates 20 variants of a prompt, picks the one that "feels right," ships it. No structure, no reproducibility, no governance, no learning. The next designer can't reuse the win. *Fix:* always write structured prompts (Role / Context / Style / Constraints); always commit to the project library.

**2. Copy-pasted synthetic personas without re-grounding.** Designer reuses a persona prompt from a previous engagement (different industry, different user segment) on the current case. Output looks plausible but maps to the wrong domain. Findings are subtly wrong; team trusts them. *Fix:* every new engagement, re-write persona structured prompts from the domain brief.

**3. Hallucination-blind UI shipping.** AI generates a UI with components named `PrimaryButton` when your design system has `Button variant="primary"`. Designer doesn't audit the component naming because the visual looks right. Engineering tries to build, can't find the components, spends hours reconciling. *Fix:* audit AI-generated UI against component-name parity with the design system every time. Code Connect mappings are your friend.

**4. Skipping AC-level refinement before handoff.** Designer ships behaviour-level AC ("confidence prefix appears when confidence is low") without the design refinement layer (component, variant, token, placement, visual gate). Engineering implements something that satisfies the AC literally but doesn't look right. Two-week round trip ensues. *Fix:* AC refinement is mandatory before handoff (Kata 300.1.5 discipline).

**5. Treating Day 1 GenUI as ready for Day 2 production.** Designer accepts a Figma Make / Lovable / v0 concept as the handoff baseline without bridging it into the actual design system + MCP pipeline. Engineering can't iterate on the concept because it's a disconnected artifact. *Fix:* explicit Day 1 → Day 2 bridge step — discard the parts that don't fit, rebuild against the production design system, then hand off.

**6. AI eval substituting for real users.** Designer runs AI heuristic eval + synthetic persona walkthrough, declares the feature validated, ships without real-user testing. The first real users hit failure modes synthetic personas didn't predict. *Fix:* AI eval is cheap pre-validation; real-user testing is non-negotiable for critical flows.

**7. Org-wide infrastructure work at L3.** Designer tries to design the company's token system, MCP infrastructure, or org-wide prompt governance from a single engagement seat. Burns weeks producing infrastructure proposals that don't ship because they need cross-team buy-in the designer doesn't have. *Fix:* recognise the boundary — project-scope = L3; org-scope is a separate, org-level effort. Flag and brief, don't own.

**8. Cargo-cult SPEC — a handoff that looks done but isn't.** Designer ships a SPEC.md with all the right headings and no decisions: "user clicks → AI responds", no state model, no error states, no latency budget, no fallback contract. It passes a glance and fails the build — the agent fills the gaps by guessing, and the guesses surface as bugs in QA. *Fix:* run the Definition of SPEC Done (see 4-1 above) before handoff; a SPEC that doesn't remove ambiguity hasn't been written yet.

#### Human-owned decisions

Some design decisions don't delegate to AI — not at L3, not at any level. Recognise the list and protect it. When you see a teammate trying to AI-shortcut any of these, intervene.

**1. Brand judgment.** Whether the AI Insights summary should be "calm professional" or "trustworthy expert" or "approachable advisor" is a brand decision, not a prompt optimisation. AI can help you write copy that fits a chosen voice; it cannot choose the voice for you.

**2. Accessibility from lived experience.** AI catches WCAG-mechanical issues (contrast ratios, ARIA labels, focus order). It does NOT catch experience-of-disability issues — does the screen-reader flow actually make sense to someone who relies on it? Does the cognitive load on a low-vision user under stress hold up? For those, you need real-user research with people who live the constraint.

**3. Ethical tradeoffs.** Whether to ship a feature that auto-suggests trades to portfolio managers in regulated markets is an ethical + regulatory + commercial call. The AI can map the tradeoffs; humans choose which trade to take. Same for surveillance defaults, dark patterns, consent UX, vulnerable-user contexts.

**4. Controversial UX patterns.** Anything where the design might be perceived as manipulative or coercive (urgency timers, hidden costs, opt-out-by-default flows) needs human judgment about context and consent. Don't ask AI "is this a dark pattern?" — ask yourself.

**5. Strategic IA decisions.** How your AI Insights feature relates to the dashboard's overall information hierarchy is a product-strategy decision that ripples across the whole UX. AI can produce IA proposals; the final structure is human-owned because the tradeoffs touch product strategy, not just craft.

**6. Sensitive copy.** Anything where the wrong word could harm a user (medical, financial, legal, mental-health adjacent) needs human composition + review. AI-drafted is fine; AI-final is not.

**7. Saying no.** When the PM / client / engineering lead pushes for an AI feature that fails the feasibility check — the decision to push back is yours. AI doesn't have a stake in the team's reputation; you do.

#### Tool reality-check (2026)

The sub-skills above name tools at face value. On a real 2026 engagement each has a failure mode that bites juniors who trust the demo. Know them before you commit a workflow to one:

- **Figma Make breaks on data-heavy UI.** Fine for marketing pages, simple SaaS forms, and concept exploration; it degrades fast on dense tables, multi-state forms, and data grids. Point it at a data grid expecting magic and you'll lose faith in the tool. Use it where it's strong; switch to hand-craft + components where it isn't.
- **Lovable output resists integration.** Great for standalone prototypes, but the code rarely drops into an existing design system without a rewrite. Treat Lovable output as a throwaway concept, not a head-start on production — otherwise five designers ship five prototypes, none of which join the main product.
- **The Figma MCP Server context window cuts off on large files.** It chokes on files with 200+ frames. Scope the context (one flow, one page) instead of pointing the agent at the whole file; expect to split large libraries.
- **Code Connect bindings go stale.** A component rename without a published migration silently breaks the mapping within about two weeks, so the agent emits code against names that no longer exist. Bindings need a maintenance ritual, not set-and-forget.
- **Token sync breaks on rename.** Rename a token without a published migration and AI generations keep applying the old name. Treat token renames as migrations, not edits.
- **AI-generated accessibility tags are often decorative.** `aria-label="button"` passes a linter and means nothing to a screen reader — a false sense of compliance. Audit accessibility output for *meaning*, not presence.
- **CodeMie vs Claude Code — pick your entry point honestly.** For a designer who isn't a developer, CodeMie (web UI) is usually the gentler start; Claude Code (CLI) gives more control but assumes terminal + git fluency. Start where you'll actually keep going.

#### Outcomes

After this section, you can:

- Run the two-branch feasibility check on any AI-touched engagement and produce a Yes / Conditional / No verdict with an approved-tools list.
- Write structured prompts (Role / Context / Style / Constraints) for any design task you delegate to AI, and commit them to the project's prompt library.
- Generate visual assets and full-UI concepts with AI tools, and audit each output against brand / technical / accessibility / IP criteria before it enters production work.
- Extend any AI feature's user story with the six AI-specific AC layers (confidence / refusal / latency / disclosure / feedback / negative AC), each testable.
- Refine AC with design-specific details (component / variant / token / placement / visual gate) once the concept is chosen.
- Produce a handoff pack (CONTEXT.md + SPEC.md + tokens + asset refs) that an AI coding agent consumes without follow-up questions.
- Consume an existing Figma MCP Server + Code Connect + tokens pipeline to drive Day 2 production iteration via Claude Code (CLI), CodeMie Claude (in CodeMie), or your IDE's built-in agent (e.g., Cursor's).
- Run AI-accelerated heuristic evaluation and synthetic persona walkthroughs as cheap pre-validation — and recognise when a finding needs real-user follow-up instead.
- Recognise and intervene on the eight anti-patterns at depth in your own or others' work.
- Protect the seven human-owned decisions from AI-shortcutting on your engagements.
- Recognise when a sub-skill goes beyond this module's L3 scope — flag it and point to the relevant skill card instead of trying to own infrastructure-scale work from a single seat.

---

## 2 — Materials and Links

Three EPAM repositories anchor everything referenced in this module. Bookmark all three before starting Practice.

- **[AI Design Skill Matrix](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_ready_to_levelup?ref_type=heads)** — the full 9-skill / 45-sub-skill matrix with Novice → Intermediate → Advanced → Expert cards. Every sub-skill linked in 1.2 Deep Theory has its full card here. Go here when you want to push past the L3 floor this module gives you.
- **[Design Outcome Templates](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_documents/06_Design_Outcome_Templates?ref_type=heads)** — canonical templates for every artifact produced in design delivery (SPEC.md, AC, persona cards, audit checklists, handoff packs). Pull these into your engagement instead of inventing format from scratch.
- **[Design Playbooks](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_documents/04_Playbooks?ref_type=heads)** — operational guides for project delivery (first week on an AI project, AI toolset by designer profile, classic / regulated project playbook, AI project discovery questions, requirements-to-artifacts mapping). Read the one that matches your next engagement's shape.

EPAM platform anchors — the bookmarked access links (CodeMie · DIAL · LEAP · EPAM Prompts Library) are listed in [1.2 Deep Theory · Goal](#goal--time--audience--prerequisites-1).

### EPAM internal references

- [Figma Design to Code Process — EPAM ai_playground_uui](https://git.epam.com/epmc-uxd/ai_playground_uui/-/blob/main/README.md) — setup steps for Figma MCP + CodeMie + Storybook; the working reference if you need to wire the Day 2 pipeline yourself rather than inherit it.

### Methodology & articles

- [Mapping the Black Box: How to Use the OODA Loop for an AI Service Blueprint](https://medium.com/design-bootcamp/mapping-the-black-box-how-to-use-the-ooda-loop-for-an-ai-service-blueprint-e6ca914058ce) — K. Hladkov, Design Bootcamp. Reference for OODA-structured AI swimlane in service blueprinting (relevant to 9-1).
- [Event-Driven Service Blueprint: Why Your Diagram Is Not a Time Machine](https://medium.com/design-bootcamp/event-driven-service-blueprint-why-your-diagram-is-not-a-time-machine-1f352707cd6c) — K. Hladkov, Design Bootcamp. Event-driven discipline (trigger→response, no backward arrows, read/write as separate blocks) that keeps a service blueprint readable and scalable; underpins the classic-blueprint prompt in 3.2 (relevant to 9-1).
- [AI Prompt Writing Cheat Sheet](https://medium.com/design-bootcamp/ai-prompt-writing-cheat-sheet-c70d7f0aa5ad) — Design Bootcamp. Source of the 7-block prompt anatomy and the five named frameworks (RTF / RACE / COAST / ROSES / CRISPE); use as your one-page structured prompt reference.
- [NN/G — Promptframes](https://www.nngroup.com/articles/promptframes/) — the canonical article defining the Promptframe (a wireframe with text prompts attached locationally to specific UI elements, replacing placeholder content). Distinct from structured prompts; see Glossary.
- [NN/G — Synthetic Users](https://www.nngroup.com/articles/synthetic-users/) — the canonical NN/G framing for synthetic-persona use (and limits).
- [NN/G — 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — baseline heuristics you load into AI-assisted heuristic evaluation runs.

### Tool & protocol docs

- [Anthropic — Claude Code documentation](https://docs.claude.com/en/docs/claude-code/overview) — agent CLI; one of the two EPAM-approved Day 2 composition workspaces alongside CodeMie.
- [Model Context Protocol (MCP) — official docs](https://modelcontextprotocol.io/) — open protocol that lets AI agents read your live Figma file, repo, and Storybook in real time.
- [Shape of AI — AI UX pattern library](https://www.shapeof.ai/) — pattern reference for confidence states, refusal, attribution, feedback — directly maps to the six AI-AC layers.
- [HAX Toolkit — Microsoft Research](https://www.microsoft.com/en-us/haxtoolkit/) — Human-AI Interaction guidelines + design library; cross-reference when authoring AI-AC and synthesising disclosure / failure patterns.

---

## 3 — Practice

Two kata tracks. Each kata names the sub-skill(s) it practises and the artifact it produces.

```mermaid
flowchart TB
    subgraph WIDE["3.1 Wide Kata (~120 min) — lite execution, for everyone except designers"]
        W1["Kata 300.1.1 — Feasibility check<br/>Sub-skill: 1-1 AI Feasibility Assessment<br/>Output: feasibility verdict + approved-tools list"] --> W2["Kata 300.1.2 — Draft user story + base AC<br/>Sub-skill: 4-2 AI User Stories and Acceptance Criteria<br/>Output: user story + base AI acceptance criteria"] --> W3["Kata 300.1.3 — Generate visual assets + tone-of-voice prompt<br/>Sub-skills: 2-1 AI-Generated Assets · 3-1 AI Prompt Engineering<br/>Output: audited visual assets + reusable tone-of-voice prompt"] --> W4["Kata 300.1.4 — Generate UI concepts<br/>Sub-skill: 2-2 AI-Generated UI Design<br/>Output: Day 1 UI concepts across multiple tools"] --> W5["Kata 300.1.5 — Refine AC + package handoff<br/>Sub-skills: 4-2 AI User Stories and Acceptance Criteria · 4-1 Agent-Ready Handoff<br/>Output: design-specific AC + Design Handoff Pack"]
    end
    subgraph DEEP["3.2 Deep Kata (~300 min) — production depth, for designers"]
        E1["Kata 300.2.1 — Orchestrating the Vision (Cross-discipline Synthesis)<br/>Sub-skills: 1-1 AI Feasibility Assessment · 9-1 AI Service Blueprinting<br/>Output: CONTEXT.md v1 + AI-drafted service blueprint"] --> E2["Kata 300.2.2 — GenUI, Bridging and Prompt Governance<br/>Sub-skills: 2-2 AI-Generated UI Design · 3-3 Prompt Library Governance<br/>Output: bridged Figma mockup + committed structured prompt"] --> E3["Kata 300.2.3 — Systemic Evaluation and Catching Drift<br/>Sub-skills: 8-1 AI UX Evaluation Methods · 8-2 Synthetic Persona Testing<br/>Output: Eval-Report.md with corrective instructions"] --> E4["Kata 300.2.4 — Setting up the Day 2 Continuous Loop<br/>Sub-skills: 4-1 Agent-Ready Handoff · 4-3 Agent-Driven Design<br/>Output: Handoff Pack (CONTEXT.md + SPEC.md) + interactive code prototype"]
    end
    W5 -.->|"designers continue to production depth"| E1
```

### 3.1 — Wide Kata (~120 min)

*Audience: non-designers. The kata gives the Wide audience hands-on exposure to a lite version of the AI-augmented design flow. Useful when there is no designer on the project (BA + Devs can produce a basic concept themselves) and as empathy-building for everyday collaboration — once you've tried the flow, you write better briefs and ask better questions.*

**Modular design:** each kata produces an artifact that becomes the input to the next. Every kata also starts from a pre-built template, so a participant can join mid-kata or recover from a weak earlier output and still finish with a quality deliverable.

#### Kata 300.1.1 — Feasibility check (~10 min)

**Sub-skill:** [1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md).

A feasibility check answers two separate questions about a given engagement:

1. **Can we use AI _in_ our design process** as a productivity boost? (Branch 1 — primary focus of this module: AI Boost on a classic project.)
2. **Can we put AI _into_ the product** as a user-facing capability? (Branch 2 — AI as Material; full execution belongs to AI Practitioner / Skill 6/7 territory, but Wide audience needs to recognise the gate questions.)

##### Step 1 — Read the sample brief (~2 min)

> **Engagement:** Fintech client (UK FCA-regulated, EU GDPR-applicable). Existing web dashboard for portfolio managers. Client wants to add an **"AI Insights" side panel** — short LLM-generated summaries of weekly market changes per holding. Team: 1 BA, 2 developers, **no dedicated designer**, 6-week scope.
>
> **Data on the panel:** non-PII portfolio metadata (holding names, weights, weekly performance). PII (account-holder identity, trade history) sits elsewhere in the system and is NOT sent to any AI.
>
> **Client's AI policy:** internal MS Copilot is used company-wide. Third-party AI (Claude, GPT, Gemini) is permitted for delivery work **with anonymized inputs**. EPAM CodeMie is pre-approved.
>
> **Open regulatory gates:** EU AI Act risk classification not yet performed by client legal; FCA Article 22 (automated-decision) review for the product feature not yet started.

##### Step 2 — Fill the checklist (~6 min)

For each row, mark **one** cell on the right based on the brief above:

- **Yes** — the answer is unambiguously yes for this case.
- **Conditional** — yes, but only if certain conditions are met (anonymization, regulatory clearance, client clarification, etc.).
- **No** — the answer is blocked / not available for this case.

###### Branch 1 — AI _in_ the design process (this module's L3 focus)

| #   | Question                                                                                                                                                          | Yes | Conditional | No  |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-: | :---------: | :-: |
| 1   | Did the client give explicit permission for the delivery team to use AI tools on this engagement?                                                                | [ ] |     [ ]     | [ ] |
| 2   | Does sensitive data (PII, PHI, financial, confidential IP) flow through any AI tools we'd use?                                                                   | [ ] |     [ ]     | [ ] |
| 3   | Does the contractual / legal framework (NDA, MSA, regulatory baseline, client AI policy) permit AI use in delivery?                                              | [ ] |     [ ]     | [ ] |
| 4   | Is in-design-tool AI (Miro AI, Figma AI Make / Agents) approved for this engagement?                                                                              | [ ] |     [ ]     | [ ] |
| 5   | Is standalone AI (client corporate Copilot, EPAM CodeMie, Claude Code, Gemini, GPT / Codex) approved for this engagement?                                         | [ ] |     [ ]     | [ ] |
| 6   | Is research AI (Perplexity, Gemini Deep Research, or equivalent) approved for this engagement?                                                                    | [ ] |     [ ]     | [ ] |

###### Branch 2 — AI _in_ the product (awareness only for Wide audience)

| #   | Question                                                                                                                                         | Yes | Conditional | No  |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------ | :-: | :---------: | :-: |
| 7   | Is the client's data ready for AI consumption (volume, quality, structure, labels, freshness)?                                                   | [ ] |     [ ]     | [ ] |
| 8   | Did the client give explicit permission to integrate AI into the product itself (not just into the process)?                                     | [ ] |     [ ]     | [ ] |
| 9   | Does the regulatory framework allow product-side AI? (EU AI Act risk class, GDPR Article 22, HIPAA, FCA / SEC, industry-specific.)               | [ ] |     [ ]     | [ ] |
| 10  | Is the worst-case failure scenario understood — who is exposed (financial, health, legal, reputational) if the AI hallucinates, leaks, or fails? | [ ] |     [ ]     | [ ] |

##### Step 3 — Compare against the answer key (~1 min)

<details>
<summary><b>Answer key for the sample brief</b> (don't peek before you've filled your own answers)</summary>

###### Branch 1

| #   | Question                                       | Yes | Conditional | No  | Why                                                                                                       |
| --- | ---------------------------------------------- | :-: | :---------: | :-: | --------------------------------------------------------------------------------------------------------- |
| 1   | client permission for AI tools in delivery     |  ✓  |             |     | brief: "Third-party AI is permitted for delivery work"                                                    |
| 2   | sensitive data flows through AI tools          |     |      ✓      |     | panel data is non-PII, but team must enforce anonymization for any AI input touching other systems        |
| 3   | contractual / legal permits                    |  ✓  |             |     | client AI policy explicitly allows it                                                                     |
| 4   | in-design-tool AI (Miro / Figma) approved      |     |      ✓      |     | not mentioned in brief; default to "ask client" before using                                              |
| 5   | standalone AI (Copilot / CodeMie / Claude / …) |  ✓  |             |     | brief: Copilot company-wide, CodeMie pre-approved, Claude / GPT / Gemini permitted with anonymized inputs |
| 6   | research AI (Perplexity / Gemini DR)           |     |      ✓      |     | not mentioned; ask client before using                                                                    |

###### Branch 2

| #   | Question                                      | Yes | Conditional | No  | Why                                                                                                |
| --- | --------------------------------------------- | :-: | :---------: | :-: | -------------------------------------------------------------------------------------------------- |
| 7   | client data ready for AI                      |  ✓  |             |     | portfolio metadata is structured                                                                    |
| 8   | client permission for product-side AI         |  ✓  |             |     | client is the one asking for the AI Insights panel                                                  |
| 9   | regulatory framework permits product AI       |     |      ✓      |     | EU AI Act class unknown; FCA Article 22 review not yet started — both must clear before deployment |
| 10  | worst-case failure scenario understood        |     |      ✓      |     | wrong summary could mislead a trading decision — requires disclosure + audit trail design          |

</details>

##### Step 4 — Write the final verdict (~1 min)

Use this template:

```
Branch 1 (AI in design process): [Yes / Conditional / No]
  Rationale: [one line]
  Approved toolset for next katas: [tool list]

Branch 2 (AI in product): [Yes / Conditional / No]
  Rationale: [one line]
```

<details>
<summary><b>Sample verdict for the sample brief</b></summary>

```
Branch 1 (AI in design process): Conditional
  Rationale: process-AI permitted, but in-design-tool AI (Q4) and research AI (Q6) need
             client clarification before use; sensitive-data scoping (Q2) requires
             anonymization discipline.
  Approved toolset for next katas: MS Copilot, EPAM CodeMie, Claude, GPT, Gemini
                                   (with anonymized inputs).

Branch 2 (AI in product): Conditional
  Rationale: client wants the AI Insights panel and data is ready, but FCA Article 22
             review (Q9) and worst-case failure scenario design (Q10) must clear
             before deployment.
```

</details>

**Where the verdict goes.** At kickoff, the team fills the project's main scope document, which includes an AI Feasibility section. The designer's part in that process is approving the design tools they'll use — Figma AI features, AI agents (Claude Code, CodeMie Claude), and the IDE / workspace those agents run in (Cursor, VS Code, CodeMie platform). AI tool usage happens after approval.

- **Pre-built input:** sample brief above (you can also substitute your own engagement's brief; the methodology applies — only the answer-key contents won't match).
- **Output:** completed checklist + two-branch verdict + approved toolset list for Branch 1 (carries into Katas 300.1.3–300.1.5).

#### Kata 300.1.2 — Draft user story + base AC (~25 min)

**Sub-skill:** [4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) (base layer; design-specific AC come later in Kata 300.1.5).

> **Upstream artifact:** in a real engagement, a BA / PO hands the designer an [AI Feature Request brief](https://git.epam.com/epmc-uxd/ai_design_skills/-/blob/publish/_documents/06_Design_Outcome_Templates/ai-feature-request.md) before this kata — business goal, user segment, regulatory class, data scope, approved-tools verdict, worst-case scenario, success metrics. The case below stands in for that brief.

In this kata you read the case, look at a user story + base AC that have already been written for you, and **fill in the six AI-specific AC clauses** that make the difference between a working AI feature and a regulatory / reputational incident.

##### Step 1 — Read the case (~5 min)

> **Case: AI Insights for portfolio managers (fintech)**
>
> A UK-based wealth management firm runs a web dashboard used by 200+ portfolio managers. Each PM oversees 30–80 client holdings — equities, ETFs, occasionally bonds. Once a week, before the Monday morning client review, every PM spends 2–3 hours scanning market news, fund updates, and analyst notes per holding, then writing a short narrative summary that goes into the client deck.
>
> The client wants to automate that narrative step. They've asked for an **"AI Insights"** side panel on the dashboard: a short LLM-generated summary of the past week's relevant changes per holding — what moved, what to flag, what's noise. PMs would review and edit, not draft from scratch. Target outcome: cut weekly prep time from 2–3 hours to ~30 minutes per PM.
>
> **What the Kata 300.1.1 feasibility check found (carried forward):**
>
> - **Process AI** (delivery team using AI tools) — Conditional. Team can use CodeMie / Claude / GPT / Gemini with anonymized inputs.
> - **Product AI** (the AI Insights panel itself) — Conditional. The client wants the feature; portfolio metadata is ready; but FCA Article 22 (automated-decision) review and EU AI Act risk classification are both **still pending**. Both must clear before deployment.
> - **Worst-case scenario** — a misleading summary could nudge a trading decision. Mitigation must be designed into the feature.
> - **Data on the panel** — non-PII only (holding names, weights, weekly performance). PII (account-holder identity, trade history) lives elsewhere and is never sent to AI.
> - **Team** — 1 BA, 2 developers, no dedicated designer, 6-week scope.

##### Step 2 — Read the pre-drafted user story + base AC (~3 min)

The user story and four classic-style base AC have already been written for you:

```
User story:
  AS a portfolio manager
  I WANT a weekly AI-generated insight per holding
  SO THAT I can spot meaningful market changes without composing summaries manually.

Base AC (pre-drafted):
  AC1. WHEN the user opens the dashboard, THEN an "AI Insights" panel is
       visible to the right of each holding with the latest weekly summary.
  AC2. WHEN no new market activity is detected for a holding, THEN the panel
       shows "No notable changes this week" with no AI-generated narrative.
  AC3. WHEN a holding has been added in the last 7 days, THEN the panel shows
       "Insights will appear after the next weekly run" instead of a summary.
  AC4. WHEN the user clicks the holding header, THEN the AI summary expands
       to show the underlying market signals that informed it.
```

These cover the happy path and a couple of edge states. They do NOT yet cover any of the AI-specific behaviour — that's your task in Step 3.

##### Step 3 — Write the six AI-specific AC clauses (~12 min)

AI features need acceptance criteria that classic features don't. Fill **one testable clause per dimension** below — a specific number, threshold, or observable condition that QA can check.

```
AI-AC1 (confidence): what does the UI show when the AI's confidence is
                     high / low / unknown?
___

AI-AC2 (refusal / fallback): what happens when the AI declines or fails
                             to produce output?
___

AI-AC3 (latency): maximum allowed response time + what the UI shows while
                  waiting + what triggers a timeout.
___

AI-AC4 (disclosure): how the user knows AI is involved — label, badge,
                     source attribution, regulatory marker.
___

AI-AC5 (feedback): how user reactions (thumbs / regenerate / flag-as-wrong)
                   are captured for the AI feedback loop.
___

AI-AC6 (negative AC): what the AI must NOT do (e.g. trading recommendations,
                      price targets, references to identifiable persons).
___
```

##### Step 4 — Compare with the answer key (~5 min)

<details>
<summary><b>Sample AI-specific AC</b> (don't peek before you've drafted your own)</summary>

```
AI-AC1 (confidence): WHEN the AI's confidence score is below 0.7, THEN the
  summary is prefixed with "Tentative —" and the source-signals link is
  expanded by default.

AI-AC2 (refusal/fallback): WHEN the AI service is unavailable OR returns an
  empty / error response, THEN the panel shows "Insight unavailable this
  week; raw signal data still available below" + a link to raw signals.
  Background retry runs silently, no retry UI shown to the user.

AI-AC3 (latency): The AI summary appears within 2 s of panel open (p95).
  WHEN generation takes longer than 2 s, THEN a skeleton loader is shown;
  a 6 s timeout triggers AI-AC2 fallback.

AI-AC4 (disclosure): The "AI Insights" panel header includes a persistent
  "AI-generated" badge. WHEN the user hovers the badge, THEN a tooltip
  shows model name, last generation timestamp, and a link to the EU AI Act
  disclosure page.

AI-AC5 (feedback): Each summary has a "Was this useful?" thumbs-up / down
  control and a "Flag as misleading" link. Both events are logged with
  holding ID, summary text, and timestamp.

AI-AC6 (negative AC): The AI summary MUST NOT contain a buy / sell / hold
  recommendation, a specific price target, or any reference to identifiable
  persons. WHEN any of these are detected, THEN the summary is suppressed
  and the AI-AC2 fallback is shown.
```

</details>

- **Pre-built input:** case description above + pre-drafted user story + 4 base AC.
- **Output:** 6 AI-specific AC clauses (yours). Carries into Kata 300.1.4 (UI concepts will be generated against these AC) and Kata 300.1.5 (AC refinement post-concept).

#### Kata 300.1.3 — Generate visual assets + author tone-of-voice prompt (~25 min)

**Sub-skills:** [2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) + cross-cutting [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).

This kata has two parallel mini-tasks:

1. **Generate an AI-source signature glyph** — a small reusable mark that will appear next to every AI-generated element across the dashboard (inline in the summary panel, in tooltips, in the audit trail). 3 variants, audit, pick one.
2. **Author a tone-of-voice structured prompt** — a short reusable prompt structure (Role / Context / Style / Constraints) that you'll feed into Kata 300.1.4 for UI generation.

##### Step 1 — Read the brand baseline (~3 min)

You already know the case (fintech AI Insights panel — see Kata 300.1.2 case description). The new pre-built input for this kata is the client's brand baseline:

> **Brand baseline:**
>
> - **Industry positioning:** UK wealth management; serious, regulated, trust-driven.
> - **Visual style:** restrained. Muted blues / soft greys / occasional muted green. Light data-viz aesthetic — line charts, sparse iconography. **No** photographs of people, **no** flashy gradients, **no** cartoon illustrations, **no** mascot characters.
> - **Voice in copy:** precise, hedged, formal second-person ("you"). Never imperative ("Buy now!"), never humorous, never casual.
> - **Existing assets:** logo lock-up + 2026 design tokens (colour, type, spacing) live in Figma. You don't need to recreate these here.
> - **AI iconography:** none yet. The AI Insights panel is the firm's first AI-touched feature, so this kata creates the firm's first **AI-source signature** — a small abstract mark used wherever AI authorship needs to be visible.

##### Step 2 — Generate 3 glyph options (~10 min)

Open an AI image tool you have approved access to. EPAM-approved options: **Figma AI / Figma Make** (asset generation features). Common industry alternatives if your engagement permits them: Adobe Firefly, DALL-E, Midjourney. For this learning kata, use whichever is available to you.

Use this **starter prompt** as your first generation, then run it 2 more times with minor variations to get 3 distinct options:

```
A small abstract glyph that marks AI-generated content inline next to
AI-authored text in a wealth-management dashboard. Minimal, geometric,
vector-clean. Muted blue (#2c4870) on transparent background. Designed
for rendering at 64×64 px and scaling down to 16×16 px without losing
meaning. No text, no realistic objects, no human figures, no flashy
effects, no mascot characters — a single mark, not a full illustration.
Acceptable directions: stylised waveform, abstract spark, geometric flow
loop, dot-and-line constellation.
```

After generating, audit each of the 3 outputs against three quick criteria, then pick one:

| Audit criterion    | What to check                                                                                          |
| ------------------ | ------------------------------------------------------------------------------------------------------ |
| Brand fit          | Matches muted palette + restrained aesthetic? Reads as serious / professional, not playful?            |
| Technical & scale  | Clean output, vector-feeling shape? Stays recognisable at both 64×64 px and 16×16 px?                 |
| IP risk            | Not echoing a recognisable corporate logo, trademark, or well-known glyph (Apple, OpenAI, Anthropic)? |

##### Step 3 — Author the tone-of-voice structured prompt (~10 min)

A structured prompt is a short reusable prompt organised into four slots — **Role / Context / Style / Constraints**. Role and Context are already pre-filled for you below; complete **Style** and **Constraints** based on the brand baseline.

```
Structured prompt — AI Insights tone of voice

ROLE: You are the editorial voice of an AI summary panel embedded in a
      wealth-management dashboard. The reader is an experienced portfolio
      manager preparing for the Monday client review.

CONTEXT: Each summary covers one holding's past-week market activity in
         2–5 sentences. The summary is read on screen, then often edited
         by the PM before it goes into the client deck. The product is
         UK FCA-regulated; the EU AI Act risk classification is still
         pending.

STYLE: ___ (fill in: tone, sentence length, vocabulary level, formality,
            level of hedging)

CONSTRAINTS: ___ (fill in: max length, words / formats to avoid, what
                  must never appear, how to handle low-confidence or
                  missing data)
```

##### Step 4 — Compare with the answer key (~2 min)

<details>
<summary><b>Sample completed structured prompt</b> (don't peek before you've drafted your own)</summary>

```
Structured prompt — AI Insights tone of voice

ROLE: You are the editorial voice of an AI summary panel embedded in a
      wealth-management dashboard. The reader is an experienced portfolio
      manager preparing for the Monday client review.

CONTEXT: Each summary covers one holding's past-week market activity in
         2–5 sentences. The summary is read on screen, then often edited
         by the PM before it goes into the client deck. The product is
         UK FCA-regulated; the EU AI Act risk classification is still
         pending.

STYLE: Precise, calm, professional second-person ("you"). Short sentences
       (≤ 20 words each, ≤ 5 sentences total). Domain vocabulary expected
       (basis points, drawdown, sector rotation) but no slang and no
       celebratory language ("crushed it", "skyrocketed"). Hedge any
       interpretation with "appears to", "may reflect", "is consistent
       with" — never assert causality. Active voice preferred but not
       enforced.

CONSTRAINTS:
  - Max 5 sentences, max ~80 words total.
  - MUST NOT contain a buy / sell / hold recommendation, a specific price
    target, or any reference to identifiable people (named CEOs, analysts,
    fund managers).
  - MUST NOT use exclamation marks, emojis, or rhetorical questions.
  - WHEN underlying data is incomplete or signal confidence is low: open
    the summary with "Limited signal this week —" and limit the response
    to ≤ 2 sentences describing what is known.
  - WHEN no notable change is detected: return the literal string
    "No notable changes this week" with no narrative.
```

**On the 3 glyph variants:** there are many valid answers. A "pass" looks like a clean abstract mark in the muted palette — minimal, geometric, scales down cleanly, no literal objects, no recognisable corporate logos. Common acceptable directions: a stylised waveform, an abstract spark, a tilted dot-and-line constellation, a geometric flow loop. The glyph you pick will be referenced across Katas 300.1.4 and 300.1.5 as the "AI-source marker" — pick the one you'd be comfortable seeing next to every AI-generated piece of content in the dashboard.

</details>

- **Pre-built input:** case from Kata 300.1.2 + brand baseline (above) + Step 2 starter prompt + Step 3 structured prompt with Role and Context pre-filled.
- **Output:** chosen AI-source signature glyph + completed tone-of-voice structured prompt.
    - The **glyph** carries into Kata 300.1.4 (UI concepts use it as the AI-source marker next to AI-generated text) and Kata 300.1.5 (the SPEC.md handoff includes a rule: "WHEN content is AI-generated, render the glyph at 16 px to the left of the content block").
    - The **structured prompt** (Step 3 output) carries into Kata 300.1.4 to anchor UI copy generation.

#### Kata 300.1.4 — Generate UI concepts (~30 min)

**Sub-skill:** [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) (cross-cutting [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) practised throughout).

In this kata you write one polished prompt and feed it into three different UI generators — Figma Make, Lovable, v0. **Same prompt, three tools.** The goal isn't to pick the "best" tool — it's to see how the same input produces visibly different outputs across tools, so you know what to expect when your engagement picks one.

##### Step 1 — Gather your inputs + register for the tools (~5 min)

You need four inputs to start. If you did Katas 300.1.2 and 300.1.3, use your outputs. If you skipped them or your outputs felt weak, open the template below and paste it directly — it gives you a clean starting point.

| Input                              | Where it came from                                                                    |
| ---------------------------------- | ------------------------------------------------------------------------------------- |
| User story + base AC + 6 AI-AC     | Kata 300.1.2 — or use the template below.                                             |
| Tone-of-voice structured prompt          | Kata 300.1.3 Step 3 — or use the template below.                                      |
| AI-source signature glyph          | Kata 300.1.3 Step 2 — your chosen glyph, or describe it in words.                     |
| Brand baseline                     | Kata 300.1.3 Step 1 — or use the template below.                                      |

<details>
<summary><b>Pre-built template</b> (paste this if you skipped earlier katas or want a clean fallback)</summary>

```
USER STORY
  AS a portfolio manager
  I WANT a weekly AI-generated insight per holding
  SO THAT I can spot meaningful market changes without composing summaries manually.

BASE AC
  AC1. WHEN the user opens the dashboard, THEN an "AI Insights" panel is visible
       to the right of each holding with the latest weekly summary.
  AC2. WHEN no new market activity is detected for a holding, THEN the panel
       shows "No notable changes this week" with no AI-generated narrative.
  AC3. WHEN a holding has been added in the last 7 days, THEN the panel shows
       "Insights will appear after the next weekly run" instead of a summary.
  AC4. WHEN the user clicks the holding header, THEN the AI summary expands to
       show the underlying market signals that informed it.

AI-SPECIFIC AC
  AI-AC1 (confidence): WHEN the AI's confidence score is below 0.7, prefix the
    summary with "Tentative —" and expand the source-signals link by default.
  AI-AC2 (refusal/fallback): WHEN the AI service is unavailable or empty/error,
    the panel shows "Insight unavailable this week; raw signal data still
    available below" + a link to raw signals. Background retry runs silently.
  AI-AC3 (latency): Summary appears within 2 s (p95). > 2 s shows skeleton
    loader; 6 s timeout triggers AI-AC2 fallback.
  AI-AC4 (disclosure): Panel header shows a persistent "AI-generated" badge.
    Hover the badge → tooltip with model name, last generation timestamp,
    and a link to the EU AI Act disclosure page.
  AI-AC5 (feedback): Each summary has a "Was this useful?" thumbs-up/down
    control and a "Flag as misleading" link.
  AI-AC6 (negative AC): Summary MUST NOT contain buy/sell/hold recommendation,
    a specific price target, or any reference to identifiable persons.

TONE-OF-VOICE PROMPTFRAME
  ROLE: Editorial voice of an AI summary panel in a wealth-management
        dashboard. Reader is an experienced portfolio manager preparing for
        the Monday client review.
  CONTEXT: Each summary covers one holding's past-week market activity in
           2–5 sentences. UK FCA-regulated; EU AI Act risk class pending.
  STYLE: Precise, calm, professional second-person ("you"). ≤ 20 words per
         sentence, ≤ 5 sentences total. Domain vocabulary expected. Hedge
         interpretation with "appears to / may reflect / is consistent with"
         — never assert causality.
  CONSTRAINTS:
    - Max ~80 words total.
    - MUST NOT contain buy/sell/hold recommendation, specific price target,
      or reference to identifiable people.
    - MUST NOT use exclamation marks, emojis, or rhetorical questions.
    - WHEN data incomplete: open with "Limited signal this week —", ≤ 2
      sentences.
    - WHEN no notable change: return literal "No notable changes this week".

AI-SOURCE SIGNATURE GLYPH
  A small abstract waveform mark in muted blue (#2c4870), readable at
  16–64 px. Used inline next to AI-generated content as the AI authorship
  marker.

BRAND BASELINE
  UK wealth management; serious, regulated, trust-driven. Muted blues
  (#2c4870), soft greys, occasional muted green. Restrained data-viz
  aesthetic. NO photographs of people, NO flashy gradients, NO cartoon
  illustrations, NO mascot characters. Voice: precise, hedged, formal
  second-person. Never imperative, never humorous, never casual.
```

</details>

**Tool registration (~2 min each if you don't have accounts):**

- **Figma Make** — likely accessible via your EPAM Figma account.
- **Lovable** — [lovable.dev](https://lovable.dev) — free, sign in with Google or GitHub.
- **v0** — [v0.dev](https://v0.dev) — free, sign in with Vercel or GitHub.

##### Step 2 — Describe + polish the prompt (~5 min)

Write a 2–3 sentence **own-words description** of what you want the AI Insights panel to look like. Plain English, no jargon.

Example for orientation only — write your own:

> "A right-side panel inside a portfolio dashboard. Each holding row gets a 2–5 sentence weekly AI summary with the AI glyph next to it. When confidence is low, prefix the summary with 'Tentative —'. When the AI fails, show a fallback message with a link to raw signals. Add a thumbs-up / thumbs-down feedback control under each summary. Calm professional look."

Open a chat AI (EPAM-approved: **CodeMie**; case-approved: Claude / GPT / Gemini) and paste this polishing instruction along with your inputs:

```
I'm preparing a prompt to feed into a UI generator. Please rewrite my draft
description below as a single clean, structured prompt suitable for that
tool. Use the four inputs as context — anchor the output to the user story,
satisfy every AI-AC, follow the tone-of-voice structured prompt, and respect the
brand baseline.

[paste user story + base AC + 6 AI-AC]
[paste tone-of-voice structured prompt]
[paste glyph description]
[paste brand baseline]

My draft description:
[paste your 2–3 sentences]
```

Review the polished prompt. Check that it: (a) explicitly references the glyph, fallback, confidence prefix, disclosure badge, feedback control; (b) carries the muted palette + restrained aesthetic; (c) doesn't add anything the AC don't ask for.

##### Step 3 — Generate the same prompt in all three tools (~15 min, ~5 min per tool)

Paste your polished prompt into all three generators **without modification between tools**. Save / screenshot each output.

1. **Figma Make** — paste, generate, capture.
2. **Lovable** — paste, generate, capture.
3. **v0** — paste, generate, capture.

Don't try to "fix" the outputs by re-prompting in this step. The point is to see what each tool produces from identical input — not to converge on a perfect UI.

##### Step 4 — Compare, audit, pick one, conclude (~5 min)

Lay the three outputs side by side. Notice where they differ — palette interpretation, layout choice, density, how the AI glyph rendered (or didn't), whether confidence / fallback / disclosure are visible, what each tool **added that wasn't in the prompt** (mascot? gradient? extra section?).

Fill the audit checklist for the strongest concept of the three:

| Audit criterion       | What to check                                                                                                                | Pass? |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------- | :---: |
| Design system fit     | Uses muted palette only; restrained typography; no unauthorised colours, gradients, or decorative patterns.                  |  [ ]  |
| AC coverage           | Glyph visible · confidence prefix present · fallback state shown or noted · disclosure badge present · feedback control present. |  [ ]  |
| Accessibility (quick) | Text colour contrast against background reasonable (not light-grey-on-white); no information conveyed by colour alone.       |  [ ]  |
| Brand fit             | Reads as calm / professional / FCA-regulated. No consumer-app vibes, no playful flourishes, no mascot.                       |  [ ]  |

Write a 2-line conclusion:

1. **Which tool produced your strongest output, and why** (one sentence).
2. **The most striking tool-aesthetic bias you noticed** — what did one tool consistently do that the others didn't (e.g. "Lovable added warm gradients regardless of palette instructions" / "v0 defaulted to shadcn dark mode" / "Figma Make stayed closest to design-system primitives")? One sentence.

- **Pre-built input:** four inputs from Step 1 (template fallback available) + Step 2 polishing-prompt template.
- **Output:** three concept screenshots + completed audit checklist + 2-line conclusion. The chosen concept carries into Kata 300.1.5 (anchors AC refinement and SPEC.md handoff).

#### Kata 300.1.5 — Refine AC + package handoff (~30 min)

**Sub-skills:** [4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) (design-specific refinement) + [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md).

The behaviour-level AI-AC from Kata 300.1.2 told a developer **WHAT** the AI feature should do. Now you tie those behaviours to actual UI components, states, design tokens, and assets — and package the result so an AI agent (Claude Code, CodeMie Claude, or an IDE-hosted agent like Cursor's) can build the feature without follow-up questions.

This is "see-and-do" practice. Wide audience isn't expected to author production-grade handoff packs — but going through it once gives you the empathy and review eye to recognise good handoff from bad.

##### Step 1 — Gather your inputs (~3 min)

| Input                              | Where it came from                                                |
| ---------------------------------- | ----------------------------------------------------------------- |
| Chosen UI concept (screenshot)     | Kata 300.1.4 Step 4 — or pre-built description below              |
| User story + base AC + 6 AI-AC     | Kata 300.1.2 — or pre-built kit below                             |
| AI-source signature glyph          | Kata 300.1.3 — or pre-built kit below                             |
| Brand baseline                     | Kata 300.1.3 Step 1 — or pre-built kit below                      |
| CONTEXT.md + SPEC.md templates     | Steps 3 and 4 below                                               |

<details>
<summary><b>Pre-built kit — all upstream artifacts</b> (use if you skipped any earlier kata, or want a clean starting point)</summary>

**Chosen UI concept description:**

Right-side panel inside each portfolio holding's row. Per-holding components:

- Panel header with title "AI Insights" + persistent "AI-generated" disclosure badge on the right.
- The AI signature glyph inline before the summary text.
- 2–5 sentence summary in the muted-blue / soft-grey palette.
- When confidence is low, an italic "Tentative —" prefix at the start of the summary; the source-signals link is expanded by default.
- When the service is unavailable, the summary is replaced with "Insight unavailable this week; raw signal data still available below" + a link to raw signals (no retry button).
- Below the summary: a small "Was this useful?" thumbs-up / thumbs-down control + a "Flag as misleading" link.

**User story + base AC + 6 AI-AC** (carry over from Kata 300.1.2 answer key):

```
USER STORY
  AS a portfolio manager
  I WANT a weekly AI-generated insight per holding
  SO THAT I can spot meaningful market changes without composing summaries manually.

BASE AC
  AC1. WHEN the user opens the dashboard, THEN an "AI Insights" panel is visible
       to the right of each holding with the latest weekly summary.
  AC2. WHEN no new market activity is detected for a holding, THEN the panel
       shows "No notable changes this week" with no AI-generated narrative.
  AC3. WHEN a holding has been added in the last 7 days, THEN the panel shows
       "Insights will appear after the next weekly run" instead of a summary.
  AC4. WHEN the user clicks the holding header, THEN the AI summary expands to
       show the underlying market signals that informed it.

AI-SPECIFIC AC
  AI-AC1 (confidence): WHEN the AI's confidence score is below 0.7, prefix the
    summary with "Tentative —" and expand the source-signals link by default.
  AI-AC2 (refusal/fallback): WHEN the AI service is unavailable or empty/error,
    the panel shows "Insight unavailable this week; raw signal data still
    available below" + a link to raw signals. Background retry runs silently.
  AI-AC3 (latency): Summary appears within 2 s (p95). > 2 s shows skeleton
    loader; 6 s timeout triggers AI-AC2 fallback.
  AI-AC4 (disclosure): Panel header shows a persistent "AI-generated" badge.
    Hover the badge → tooltip with model name, last generation timestamp,
    and a link to the EU AI Act disclosure page.
  AI-AC5 (feedback): Each summary has a "Was this useful?" thumbs-up/down
    control and a "Flag as misleading" link.
  AI-AC6 (negative AC): Summary MUST NOT contain buy/sell/hold recommendation,
    a specific price target, or any reference to identifiable persons.
```

**AI-source signature glyph:**

A small abstract waveform mark in muted blue (#2c4870), readable at 16–64 px. Used inline next to AI-generated content as the AI authorship marker. (You can describe it in words for SPEC.md if you don't have an image file.)

**Brand baseline:**

UK wealth management; serious, regulated, trust-driven. Muted blues (#2c4870), soft greys, occasional muted green. Restrained data-viz aesthetic. NO photographs of people, NO flashy gradients, NO cartoon illustrations, NO mascot characters. Voice: precise, hedged, formal second-person. Never imperative, never humorous, never casual.

</details>

##### Step 2 — Refine 3 AI-AC with design-specific details (~10 min)

Behaviour-level AI-AC say what should happen. Design-specific AC say HOW it shows up: which component, which state, which token, where it sits.

**Example refinement — done for you (AI-AC1):**

```
AI-AC1 (confidence) — design refinement:
  Component:    Summary.PrefixTag
  Variant:      tentative
  Color token:  color.text.warning-muted
  Typography:   typography.label.s (italic)
  Placement:    inline, before the first word of the Summary text
  Visual gate:  WHEN confidence < 0.7, THEN PrefixTag renders with text
                "Tentative —" AND the SourceSignals.Expander component is
                in `expanded=true` state by default.
```

Now refine **three more AI-AC** of your choice (pick from AI-AC2 / AI-AC3 / AI-AC4 / AI-AC5 / AI-AC6) using the same six-slot template:

```
AI-AC___ (label) — design refinement:
  Component:    ___
  Variant:      ___
  Color token:  ___
  Typography:   ___
  Placement:    ___
  Visual gate:  ___
```

##### Step 3 — Fill the CONTEXT.md (~6 min)

CONTEXT.md is the high-level orientation an AI coding agent reads first. Fill the placeholders based on the case:

```
# CONTEXT.md — AI Insights panel

## Feature in one sentence
The AI Insights panel shows a weekly LLM-generated market-change summary
per holding inside the portfolio-manager dashboard, with built-in
disclosure, confidence prefixing, fallback states, and explicit user
feedback controls.

## Who uses it
___

## Technical environment
___

## Hard constraints
- Regulatory: ___
- Brand:      ___
- Data:       ___

## Out of scope for v1
- ___
- ___
- ___

## Related artifacts
- User story + AC: SPEC.md
- AI-source glyph: assets/ai-glyph.svg
- Design tokens: design-system/tokens.json
```

##### Step 4 — Fill the minimal SPEC.md (~8 min)

SPEC.md is the detailed implementation spec. Fill the template — at minimum 2 components, their states, token references, and links back to AC:

```
# SPEC.md — AI Insights panel

## User story
___

## Components
1. ___ (name) — purpose. States/variants: ___. Props: ___.
2. ___ (name) — purpose. States/variants: ___. Props: ___.

## States covered (across all components)
___

## Acceptance criteria (linked)
- Base AC: AC1, AC2, AC3, AC4 — see refined-ac.md
- AI-specific AC: AI-AC1–AI-AC6 — see refined-ac.md (3 of 6 with design
  refinement from Step 2; remaining 3 still at behaviour level)

## Design tokens used
- ___

## Asset references
- ai-glyph.svg — AI-source marker, used inline before each AI summary
  at 16 px. Hover state: tooltip with model name, last generation
  timestamp, EU AI Act disclosure link.
```

##### Step 5 — Definition-of-Handoff-Done check + answer key (~3 min)

Run this checklist on your assembled handoff pack:

| Definition of Handoff Done                                                                                                       | Pass? |
| -------------------------------------------------------------------------------------------------------------------------------- | :---: |
| User story + base AC present                                                                                                     |  [ ]  |
| ≥ 3 AI-AC refined with component / variant / token / placement / visual gate                                                     |  [ ]  |
| CONTEXT.md covers feature + audience + tech environment + constraints + out-of-scope                                             |  [ ]  |
| SPEC.md lists ≥ 2 components with states + token references                                                                      |  [ ]  |
| Asset reference (AI glyph) explicit and resolvable                                                                               |  [ ]  |
| Negative AC (must NOT) explicitly carried into SPEC.md                                                                           |  [ ]  |
| Accessibility audit run on all AI-state UI (skeleton loader, low-confidence, refusal / fallback, disclosure badge)               |  [ ]  |

If all seven pass — your handoff pack would let an AI coding agent build the feature without follow-up questions. That is the bar.

<details>
<summary><b>Sample answer key</b> (refined AI-AC + filled CONTEXT.md + filled SPEC.md)</summary>

**Sample refinements for AI-AC2, AI-AC4, AI-AC5:**

```
AI-AC2 (refusal/fallback) — design refinement:
  Component:    InsightsPanel.FallbackState
  Variant:      service-unavailable
  Color token:  color.bg.surface-subtle, color.text.tertiary
  Typography:   typography.body.s
  Placement:    full-width inside the panel body, replacing the Summary
                component
  Visual gate:  WHEN AI service unavailable OR empty/error response, THEN
                FallbackState renders with text "Insight unavailable this
                week; raw signal data still available below" + a Link
                component pointing to /signals/{holdingId}/{weekId}. No
                retry button visible.

AI-AC4 (disclosure) — design refinement:
  Component:    DisclosureBadge
  Variant:      ai-generated
  Color token:  color.bg.badge-info, color.text.badge-info
  Typography:   typography.label.xs
  Placement:    InsightsPanel header, right-aligned next to "AI Insights"
                title
  Visual gate:  Badge text "AI-generated". On hover → Tooltip with model
                name (e.g. "claude-sonnet-4-7"), last generation timestamp,
                Link "EU AI Act disclosure" → /disclosures/ai-act.

AI-AC5 (feedback) — design refinement:
  Component:    FeedbackControls
  Sub-components: ThumbsUp, ThumbsDown, FlagLink
  Color token:  color.text.tertiary (idle), color.text.primary (hover)
  Typography:   button.icon.s (thumbs); link.s (FlagLink)
  Placement:    bottom-right of Summary component, inside its container
  Visual gate:  Thumbs are 24×24 icon-buttons. FlagLink text "Flag as
                misleading". All interactions emit event with payload
                {holdingId, weekId, summaryHash, timestamp}.
```

**Sample completed CONTEXT.md:**

```
# CONTEXT.md — AI Insights panel

## Feature in one sentence
The AI Insights panel shows a weekly LLM-generated market-change summary
per holding inside the portfolio-manager dashboard, with built-in
disclosure, confidence prefixing, fallback states, and explicit user
feedback controls.

## Who uses it
UK wealth-management portfolio managers, prepping for the Monday client
review. Each PM holds 30–80 holdings; ~200 PMs total. Used inside the
existing web dashboard, no separate UI surface.

## Technical environment
React + the firm's internal design system (Figma tokens exported as
JSON). AI service: client-hosted LLM (model TBD; behaves like a
Claude/GPT-class chat completion endpoint). Dashboard backend exposes
portfolio + market-signals endpoints; the AI call happens server-side.

## Hard constraints
- Regulatory: UK FCA. EU AI Act risk classification pending — feature
  must not deploy to production until classification clears.
- Brand:      muted blue / soft grey / muted green palette only. No
              mascots, no flashy gradients, no exclamation marks.
- Data:       only non-PII holding metadata (name, weight, weekly
              performance) is sent to AI. PII (account holder identity,
              trade history) never reaches the AI service.

## Out of scope for v1
- Trade recommendations, price targets, or any buy/sell/hold language.
- Per-PM personalisation of the summary tone.
- Cross-holding comparative narrative ("X outperformed Y this week").
- Standalone mobile surface — v1 is dashboard-only.

## Related artifacts
- User story + AC: SPEC.md
- AI-source glyph: assets/ai-glyph.svg
- Design tokens: design-system/tokens.json
```

**Sample completed SPEC.md:**

```
# SPEC.md — AI Insights panel

## User story
AS a portfolio manager, I WANT a weekly AI-generated insight per holding,
SO THAT I can spot meaningful market changes without composing summaries
manually.

## Components
1. **InsightsPanel** — right-side container per holding. States: default,
   loading (skeleton), fallback (error/empty), no-data (recent-holding).
   Props: holdingId, weekId.
2. **Summary** — renders the AI text. Sub-components: PrefixTag (for
   "Tentative —"), Body (LLM text), DisclosureBadge (AI-generated marker
   with hover tooltip), SourceSignalsExpander (link to raw signals),
   FeedbackControls (thumbs + flag link).

## States covered (across all components)
default · low-confidence · no-data-this-week · recent-holding · fallback
(service unavailable) · loading (skeleton).

## Acceptance criteria (linked)
- Base AC: AC1, AC2, AC3, AC4 — see refined-ac.md
- AI-specific AC: AI-AC1–AI-AC6 — see refined-ac.md (AI-AC1 / AI-AC2 /
  AI-AC4 / AI-AC5 refined with components + tokens; AI-AC3 / AI-AC6
  carried as behaviour-level)

## Design tokens used
- color.text.warning-muted (Tentative tag)
- color.bg.surface, color.text.primary, color.text.tertiary (default Summary)
- color.bg.badge-info, color.text.badge-info (DisclosureBadge)
- typography.body.s (summary text), typography.label.s.italic (Tentative)
- typography.label.xs (badge)
- spacing.sm (inline glyph), spacing.md (panel padding)

## Asset references
- ai-glyph.svg — AI-source marker, inline before each AI summary at
  16 px. Hover state: tooltip with model name, last generation
  timestamp, EU AI Act disclosure link.
```

</details>

- **Pre-built input:** all inputs from Kata 300.1.4 Step 1 (template fallback available) + pre-built concept description (above) + CONTEXT.md + SPEC.md skeletons in Steps 3 and 4.
- **Output:** complete handoff pack — refined AI-AC (≥ 3 with design specs) + filled CONTEXT.md + filled SPEC.md. **This is the final carry-forward artifact of the Module 300 Wide track.**

**Total: ~120 min. Five katas, five sub-skills covered (1-1, 4-2, 2-1, 2-2, 4-1) + cross-cutting 3-1 practised in Kata 300.1.3 and reused in 300.1.4.**

---

### 3.2 — Deep Kata (~300 min)

*Audience: designers. These four katas take you from ad-hoc AI tool use to running an **AI Boost** designer role at production depth — the **architect of intent** who turns a brief into machine-readable context and a connected Day 2 design-to-code loop. You move past static handoffs into continuous AI-connected design, audit AI output against the design system and real intent, and synthesize cross-discipline inputs into single-source-of-truth artifacts.*

#### Self-paced guide — Design-to-Code Process (from scratch)

The end-to-end EPAM walkthrough the Deep Katas build on. **Main goal:** produce an interactive prototype **in code** so clients see real interaction, with Figma mockups as the source of truth. **Secondary goal:** speed up the design process by automating routine tasks. Steps 3 ("Vibe Designing") and 5 ("Vibe Coding") map directly to Kata 300.2.2 and Kata 300.2.4.

- **Guide (Figma):** [AI Guides — Design-to-Code Process](https://www.figma.com/design/nNnfxRQiVNCzjv8NUAzNhc/AI-Guides?node-id=114-5869&t=8OeBKiLoCKVjAnih-1)
- **Repository:** [ai_playground_uui — README](https://git.epam.com/epmc-uxd/ai_playground_uui/-/blob/main/README.md)

**Steps:**

1. **General environment setup** — install software.
2. **Design environment setup** — adjust the environment for designing.
3. **Vibe Designing** — make the design in Figma using the Design System via prompts.
4. **Code environment setup** — adjust the environment for coding.
5. **Vibe Coding** — make a coded interactive prototype using Storybook via prompts.

#### Kata 300.2.1 — Orchestrating the Vision (Cross-discipline Synthesis) (~60 min)

**Sub-skills:** [1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md) + [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)

As the **architect of intent**, you don't jump into Figma first; you use AI to synthesize raw inputs into a shared team vision.

- **The Challenge:** You receive a raw, unstructured brief from a BA and technical constraints from an Architect for a new AI feature. The brief is intentionally underspecified.
- **Step 1:** Build a "Broken-brief triage" prompt. Feed the raw inputs to CodeMie Claude and ask it to identify gaps based on the AI Feasibility checklist (from Kata 300.1.1).
- **Step 2:** Use an AI drafting tool to generate a 4-swimlane **Service Blueprint** that aligns the BA's business flow with the Architect's system constraints.
- **Step 3:** Draft the first version of the project's `CONTEXT.md` (the "brain" for all downstream AI agents).
- **Output:** `CONTEXT.md` v1 + an AI-drafted Service Blueprint.

For Step 2, use the **[`service-blueprint` skill](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/claude_skills/service-blueprint?ref_type=heads)** (if installed in your agent) or the copy-paste prompt below — both draft a **classic** 4-swimlane blueprint (no AI swimlane / OODA — that's Scenario B, beyond this module), fold in event-driven discipline so the diagram stays readable and scalable, and end with an audit aid. The skill also covers the Scenario B / OODA path for AI-services.

<details>
<summary><b>Copy-paste prompt — classic service blueprint (Scenario A)</b></summary>

```
Role: Expert Service Designer. Task: from the context below, draft a CLASSIC service
blueprint (no AI participants) as a Markdown table, then flag what I should audit.

Step 1 — Ask me for any of these you're missing (one short list, then wait):
- User scenario: the user's goal + where this journey starts and ends.
- Channels & touchpoints: where the user interacts (web, app, phone, branch…).
- Backstage actors & systems: teams/roles and systems involved (CRM, payments, fulfilment…).
- Key constraints: regulatory, business rules, data, SLA.
- Known pain points: current bottlenecks, drop-offs, complaints.
- Success metrics: how this service is measured today.

Step 2 — Produce the blueprint as a Markdown table with four lanes (rows):
1. User Actions — what the user does, step by step.
2. Frontstage — what the user sees/touches at each step (UI, staff, evidence).
3. Backstage — actions by teams/systems the user doesn't see.
4. Support Processes — infrastructure (databases, third-party services, policies).

Formatting rules (MANDATORY — event-driven, keeps it readable + scalable):
- Columns flow strictly left-to-right in time. No backward arrows: if a later step reuses
  a system, draw it as a NEW column/event, not an arrow back.
- Model each step as a trigger → response pair.
- Show a database/system as a separate block each time it's touched — one for a read,
  one for a write — never one reused block.
- Keep each step autonomous so the blueprint can be extended without rework.

Step 3 — After the table, list: (a) 2–3 places where you assumed something (so I can
verify), and (b) any missing handoffs or dependencies between lanes.
```

</details>

#### Kata 300.2.2 — GenUI, Bridging & Prompt Governance (~60 min)

**Sub-skills:** [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) + [3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md)

AI generators (v0, Figma Make) produce beautiful UI that engineering can't build because it ignores the design system. Your job is to bridge that gap and govern the prompt ecosystem.

- **The Challenge:** Generate a complex UI concept and "land" it onto your project's existing design system.
- **Step 1:** Generate a UI concept (e.g., a data-heavy AI Insights panel) using v0 or Figma Make.
- **Step 2 (Bridging):** Audit the generated screen and rebuild it in Figma, strictly replacing AI-hallucinated components with real components from your team's UI library (e.g., EPAM UUI).
- **Step 3:** Extract the stylistic rules, brand constraints, and tone-of-voice used to achieve this result into a **Structured Prompt**.
- **Step 4:** Commit this prompt to the team's Prompt Library (governance), ensuring future UI generated by other team members adheres to the same logic.
- **Output:** A bridged Figma mockup (100% design-system compliant) + 1 committed Structured Prompt.

#### Kata 300.2.3 — Systemic Evaluation & Catching Drift (~60 min)

**Sub-skills:** [8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) + [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)

Here you audit AI output for "UX drift" — structural issues that hide behind a clean visual, whether they came from your own generation or from another agent or teammate.

- **The Challenge:** You are handed an AI-generated UI from an engineer that "looks fine" visually but has structural UX debt.
- **Step 1:** Define 2–3 specific **Synthetic Personas** with strict behavioral constraints to prevent LLM hallucination.
- **Step 2:** Ask a vision-capable chat AI (CodeMie Claude / DIAL) to evaluate the UI from the perspective of these personas and against Nielsen's 10 Heuristics.
- **Step 3:** Filter the AI's critique. What are valid insights vs. AI false positives?
- **Output:** `Eval-Report.md` capturing the AI UX issues found and explicit corrective instructions for the team.

#### Kata 300.2.4 — Setting up the Day 2 Continuous Loop (~120 min)

**Sub-skills:** [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md) + [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md)

This is the core AI-Boost transition: moving from a static "handoff" to a continuous connection where Figma acts as the source of truth for an AI coding agent.

- **The Challenge:** Complete the [Design to Code Process](https://git.epam.com/epmc-uxd/ai_playground_uui/-/blob/main/README.md) using Figma, Storybook, and an AI agent.
- **Step 1 (Usage Vibe Designing):** Finalize the Figma design using design system primitives and AI prompts.
- **Step 2 (The SPEC):** Write the `SPEC.md`, ensuring every component and state maps perfectly to the codebase tokens. Apply the *Definition of SPEC Done* peer-review pass: each participant runs another participant's SPEC.md against the five-check rubric before it ships.
- **Step 3 (Usage Vibe Coding):** Set up the coding environment and direct an AI agent (e.g., Cursor, Claude Code) to build an interactive code prototype directly from the Figma mockup and Storybook components.
- **Step 4 (The Loop):** Adjust a token or layout in Figma, update the SPEC, and watch the AI agent update the code prototype seamlessly.
- **Output:** A fully connected `Handoff Pack` (`CONTEXT.md` + `SPEC.md`) + an interactive code prototype serving as the Day 2 continuous loop validation.

---

## 4 — Carry-Forward

The artifact this module hands off to the next bootcamp modules (Architecture / Engineering / QA). One artifact per track.

### Wide track — Design Handoff Pack

Produced in [Kata 300.1.5](#kata-30015--refine-ac--package-handoff-30-min).

**Contents:**

- Refined AI-AC (≥ 3 of the 6 AI-AC tied to component / variant / token / typography / placement / visual gate)
- CONTEXT.md (feature in one sentence · audience · technical environment · hard constraints · out-of-scope · related artifacts)
- SPEC.md (user story · components + states · linked AC · design tokens · asset references)
- Asset reference for the AI-source signature glyph

**Consumers:**

- **Module 500 — Engineering** consumes CONTEXT.md + SPEC.md + tokens as the AI-coding-agent input.
- **Module 600 — QA** uses the AI-AC layer to drive test cases for AI-specific behaviour (confidence states, refusal, latency, disclosure, feedback, negative AC).
- **Module 400 — Architecture** uses CONTEXT.md to align technical environment + data-flow constraints.

**Quality bar:** the seven-point Definition of Handoff Done checklist from Kata 300.1.5 — all seven must pass before the pack ships.

### Deep track — Production Handoff Pack

Produced in [Kata 300.2.4](#kata-30024--setting-up-the-day-2-continuous-loop-120-min) and aggregated from previous katas.

**Contents:**
- **`CONTEXT.md`:** The project's synthesized vision, rules, and AI constraints (from Kata 300.2.1).
- **`SPEC.md`:** Machine-readable component and state mappings, passing the Definition of SPEC Done peer review (from Kata 300.2.4).
- **`Eval-Report.md`:** The AI UX evaluation findings and corrective instructions (from Kata 300.2.3).
- **Day 2 Interactive Prototype:** The coded output generated via Storybook + AI agents directly from the Figma source (from Kata 300.2.4).
- **Prompt Library additions:** Structured prompts committed to the team repository (from Kata 300.2.2).

**Consumers:**
- **Module 500 — Engineering** consumes the Day 2 Continuous Loop setup, using the `SPEC.md` and Figma connections to drive real production code.
- **Module 600 — QA** consumes `Eval-Report.md` and `CONTEXT.md` to establish AI-specific test automation.
- **Module 400 — Architecture** consumes the Service Blueprint to validate data flows and system constraints.

**Quality bar:** The setup must successfully propagate a design token change from Figma to the coded interactive prototype via the AI agent without manual human code editing.

---

## 5 — Assessment

A short knowledge check + self-reflection. Run it after you finish reading and practising — it verifies whether the section outcomes landed.

### Wide track assessment (~10 min)

#### Knowledge check (5 questions)

1. Name **2 phases** of the EPAM 7-phase delivery framework where the designer's role intensifies in AI-augmented projects, and **1 phase** where designer effort actually decreases.
2. List **3 designer activities AI accelerates** versus **2 that stay manual / human-owned**.
3. **Spot the anti-pattern:** "A designer presents a beautiful Figma file generated entirely from Figma Make, featuring a friendly cartoon assistant character. The client is a high-net-worth wealth-management firm." What's wrong, and what would you say in the review?
4. You're briefing a designer on a new AI feature on Monday morning. Name **4 inputs** you'd hand them to minimise round-trips.
5. You receive a handoff pack with SPEC.md + CONTEXT.md + design tokens. What's the **first thing you check** to estimate AI-coding effort to first order?

<details>
<summary><b>Answer hints</b></summary>

1. *Intensifies:* FRAME (feasibility decisions), DESIGN & DEVELOP (Day 1 → Day 2 bridging + handoff). *Decreases:* parts of ENVISION (concept generation drops from hours to minutes — but audit time eats some of the savings back).
2. *Accelerates:* asset generation, UI concept generation, heuristic evaluation, synthetic persona walkthroughs, copy drafting. *Stays manual:* brand judgment, accessibility from lived experience, ethical tradeoffs, controversial UX patterns, strategic IA.
3. Brand mismatch (cartoon character ≠ wealth-management restraint), missing audit step, missing AI-source disclosure. Say: "Before we go further, what brand baseline did you generate against? And which of the 6 AI-AC layers does this concept cover?"
4. User need, success criteria, brand / regulatory constraints, AI-tooling expectations (approved tools per feasibility verdict). Bonus: downstream consumer (who reads the handoff).
5. Whether AC are testable (specific numbers / thresholds / observable conditions) and whether negative AC ("must NOT") are present. If both are absent, the effort estimate is impossible.

</details>

#### Self-reflection (2 questions)

- Which of the 3 design anti-patterns you can now spot is most likely to show up on your **current engagement** (or the last one you worked on)?
- What's **one thing you'll do differently** in your next conversation with a designer based on what you learned in this module?

### Deep track assessment (~15 min)

#### Knowledge check (8 questions)

1. Name the **2 branches** of the AI feasibility check + which question each branch answers + at least 2 gate questions per branch.
2. Write a **4-slot structured prompt** (Role / Context / Style / Constraints) for the task "generate a tone-of-voice prompt for an AI summary feature in a regulated fintech dashboard."
3. What **4 audit criteria** do you check on every AI-generated visual asset before it enters a design file?
4. List the **6 AI-specific AC layers** + what dimension each addresses.
5. Pick any AI-AC from a real or sample engagement. Name the **6 design-refinement slots** (the structure from Kata 300.1.5 Step 2) you'd use to convert it from behaviour-level to design-level.
6. **CONTEXT.md vs SPEC.md** — what goes in each? Name at least 3 fields per file.
7. **Day 1 vs Day 2 design** — what defines each, what tools belong to which, and what's the bridge step?
8. Name **3 human-owned decisions** that don't delegate to AI even at Practitioner level — and explain why each resists AI delegation.

<details>
<summary><b>Answer hints</b></summary>

1. *Branch 1:* AI in process (client permission, sensitive data, contractual gates, approved tools). *Branch 2:* AI in product (data readiness, client permission for product-side AI, regulatory framework, worst-case failure scenario).
2. Example: *Role:* editorial voice of an AI summary panel. *Context:* fintech / wealth management / FCA-regulated / portfolio managers reading on a Monday review. *Style:* precise, calm, professional second-person, ≤ 20 words per sentence, hedge interpretations. *Constraints:* no recommendations, no price targets, no personally identifiable references, no exclamation marks.
3. Brand fit · technical quality (artifacts, scalability) · accessibility (contrast, readable scale) · IP / provenance risk.
4. Confidence (high / low / unknown UI states), refusal / fallback (what happens on failure), latency (max response time + UI during wait), disclosure (how user knows AI is involved), feedback (how user reactions are captured), negative AC (what AI must NOT do).
5. Component · Variant · Color token (and other tokens — typography, spacing) · Typography · Placement · Visual gate.
6. *CONTEXT.md:* feature in one sentence · who uses it · technical environment · hard constraints · out-of-scope · related artifacts. *SPEC.md:* user story · components + states + props · linked AC · design tokens used · asset references.
7. *Day 1:* greenfield concept generation in tools like Figma Make / Lovable / v0 / Builder.io — disconnected from production codebase. *Day 2:* production-connected iteration via Figma MCP Server + Code Connect + design tokens + AI agents (Claude Code, CodeMie Claude) running in a CLI or IDE (Cursor, VS Code). *Bridge:* discard the parts of Day 1 output that don't fit the production design system; rebuild against real components; then enter Day 2 loop.
8. Three of: brand judgment / accessibility from lived experience / ethical tradeoffs / controversial UX patterns / strategic IA / sensitive copy / saying no to bad AI feature proposals. Each resists AI because the input isn't bounded craft — it's stake, lived experience, organisational power, or moral judgment that AI can't carry.

</details>

#### Self-reflection (3 questions)

- Pick one anti-pattern from the eight in 1.2. Have you or your team hit it in the past 6 months? What would you do differently now to intervene?
- Of the 11 in-scope sub-skills, which one are you weakest at — and what's a **concrete next step** to push past the L3 floor toward Practitioner depth?
- When was the **last time you said no** to a "let's add AI" suggestion that failed the feasibility check? If never — practice the exact words you'd use next time.

---

## Skill and kata map across the design process

This map ties the module together: which sub-skill the designer applies in each phase of the EPAM delivery framework, which kata practises it, and how the picture changes between a **classic product** (AI as a booster) and an **AI product** (AI inside the product itself).

The taught layer below is the *AI-booster layer* — the 11 sub-skills that accelerate a designer's work on any project, AI-product or not.

| Design phase (EPAM) | AI booster sub-skill(s) — **taught** | Kata(s) |
| --- | --- | --- |
| **1 · FRAME** | 1-1 AI Feasibility Assessment | 300.1.1 · 300.2.1 |
| **2 · INVESTIGATE** | 8-2 Synthetic Persona Testing · 9-1 AI Service Blueprinting (Scenario A) | 300.2.1 · 300.2.3 |
| **3 · ENVISION** | 2-1 AI-Generated Assets · 2-2 AI-Generated UI Design | 300.1.3 · 300.1.4 · 300.2.2 |
| **4 · ANALYZE & DEFINE** | 8-1 AI UX Evaluation Methods · 4-2 AI User Stories & Acceptance Criteria | 300.1.2 · 300.1.5 · 300.2.3 |
| **5 · DESIGN & DEVELOP** | 4-1 Agent-Ready Handoff · 4-3 Agent-Driven Design | 300.1.5 · 300.2.4 |
| **6 · LAUNCH & SCALE** | (2-1, 3-1 reused) — beyond L3 scope | — |
| **7 · OPERATE & OPTIMISE** | 8-1 continues; rest beyond L3 scope | — |
| **Cross-cutting (all phases)** | 3-1 AI Prompt Engineering · 3-3 Prompt Library Governance | woven through all katas |

> **For an AI product** (the product itself contains AI), the same booster layer applies **plus** an AI Product Skills layer this module only builds **awareness** of — no katas: Skill 5 Conversational Design, Skill 6 AI Trust UX Patterns (e.g. 6-2 AI Risk & Compliance Audit for high-risk features), Skill 7 AI Feedback Loop Design; deeper evaluation (8-3 edge-case, 8-4 over-reliance, 8-5 continuous evaluation) and 9-1 Scenario B (AI as a participant / OODA). See the relevant skill cards.

**Legend — three skill groups → two product types:**

```mermaid
flowchart LR
    G1["AI as a tool<br/>1·2·3·4"] --> CL
    G3["AI strategy and evaluation<br/>8·9"] --> CL
    CL["AI boosters layer<br/>Classic products — TAUGHT<br/>11 sub-skills · 9 katas"]
    G2["AI as part of the product<br/>5·6·7"] --> AP
    CL --> AP["+ AI Product layer<br/>AI products — AWARENESS only"]
    classDef taught fill:#d4edda,stroke:#28a745,color:#000;
    classDef aware fill:#f1f1f1,stroke:#aaa,stroke-dasharray:4 3,color:#555;
    class CL taught;
    class AP aware;
```

---

## Glossary

Quick reference for terms used in this module. Skim once before Practice; come back when a term surprises you.

### Foundation AI terminology

**LLM (Large Language Model)** — the model itself: handles text / multimodal input and produces text / structured output. Examples: GPT-4o, Claude 3.5 Sonnet, Llama 3, Gemini 1.5 Pro. An LLM is a model, not an application.

**AI agent** — autonomous software system that uses an LLM as its "brain" to execute tasks and interact with external tools (API, search, code execution, file edit). Runs as a **CLI** (Claude Code, Gemini CLI, Codex CLI, GitHub Copilot CLI), inside an **IDE / agentic workspace** (CodeMie Claude in the CodeMie platform; the native Cursor agent; GitHub Copilot in VS Code), or as a service. Agent ≠ LLM, ≠ workspace; it's the autonomous orchestrator that sits between them.

**IDE (Integrated Development Environment)** — a development environment. Examples: Visual Studio, VS Code, Cursor, Google Antigravity. In Module 300 an IDE is one of the places an AI agent can live (alternative: CLI).

**CLI (Command Line Interface)** — command-line interface. Generic examples: Git CLI, AWS CLI. AI-agent CLIs: Claude Code (Anthropic), Gemini CLI (Google), Codex CLI (OpenAI), GitHub Copilot CLI. The AI-agent CLIs are simultaneously CLI **and** AI agent.

**RAG (Retrieval-Augmented Generation)** — generation augmented by retrieval from external data sources, with the retrieved data injected into the model's context window. Lowers hallucination on domain-specific topics.

**MCP (Model Context Protocol)** — open two-way standard for unified connection between AI models, tools, and data sources. As a standard, it is universal; specific implementations include Figma MCP Server, Anthropic MCP SDK, MCP support in Cursor. Two-way means the agent both reads external data and writes back (e.g., into the Figma canvas via `use_figma` / `generate_figma_design`).

**Figma MCP Server** — Figma's implementation of the MCP protocol. In a typical setup the team publishes its Figma design library as React code (via Code Connect mappings / NPM package), and the AI agent gets live access to those components through the MCP Server. Paired with Storybook, this enables Day 2 composition from real production components — code in, code out.

### Prompting

**Structured prompt** — text prompt organised into named slots (Module 300 default: **Role / Context / Style / Scope / Constraints**, with optional Few-shot examples). Reproducible: hand it to a colleague and they get similar-quality output. Sits between an ad-hoc one-line prompt (too unstructured) and a Promptframe (which embeds prompts into a wireframe). Family of named structures (RTF / RACE / COAST / ROSES / CRISPE) — pick the slot-set that matches your task.

**Promptframe** — design deliverable per [NN/G](https://www.nngroup.com/articles/promptframes/): a wireframe (or other design artifact) with text prompts attached locationally to specific UI elements, replacing placeholder content. Each prompt explains what should populate that element + business context + functional intent. Used as a Day 1 / Day 2 design tool — instead of one global prompt for the whole screen, the designer directs AI generation per element, making the wireframe itself functional and AI-readable. Module 300 references the pattern via the NN/G article in Materials; the practical katas operate one level down at the **structured prompt** layer.

**7-block prompt anatomy** — foundational structure under all named prompt frameworks: (1) Role, (2) Task, (3) Context, (4) Data / Input, (5) Constraints, (6) Output Format, (7) Examples (few-shot). Different frameworks reorder or emphasise different blocks; the anatomy itself is invariant.

**Named prompt frameworks (RTF / RACE / COAST / ROSES / CRISPE)** — five compact frameworks rotating the 7-block emphasis: RTF (Role / Task / Format, daily tasks); RACE (Role / Action / Context / Expectations, business rigour); COAST (Context / Objective / Audience / Style / Tone, copy + voice); ROSES (Role / Objective / Scenario / Expected Solution / Steps, complex problem-solving); CRISPE (Context / Role / Input / Steps / Parameters / Example, technical tasks).

**Few-shot examples** — 1–2 input → output pairs included in a prompt to demonstrate the desired output style. Lowers Day 1 audit cost by showing the AI what "good" looks like rather than only what to avoid.

### Team maturity

**L1 / L2 / L3 team-maturity levels** — three levels describing how the team uses AI, not the individual. **L1 team level**: AI use is ad hoc, by individuals. **L2 team level**: "we use AI" — prompts work but die with the session. **L3 team level**: team has reusable, version-controlled assets (structured prompts, CONTEXT.md, governance) AI agents work within; predictable across people and sprints. Not seniority, not skill proficiency, not HR grade — about the team's working system.

**L3 Design Stack** — the four activities an L3 team-level team performs and the artifacts they produce: (1) Capture intent → structured prompt (optionally extended into a Promptframe per [NN/G](https://www.nngroup.com/articles/promptframes/) — wireframe with attached per-element prompts); (2) Capture system context → CONTEXT.md + SPEC.md; (3) Generate Day 1 scaffolding via Figma Make / Lovable; (4) Compose Day 2 production: AI agent connected via MCP to Figma + Storybook. L3 mastery is knowing which activity is the right next move, not writing bigger prompts.

**AI Boost** — designer running L3 team-level AI usage on a classic (non-AI-product) project. The calibration anchor for this module: AI accelerates the designer's work, but is not a core component of the product itself. Distinct from a full AI Practitioner role on an AI-native product, which carries deeper Tier 1 / Tier 2 scope.

**Classic project / classic process** — shorthand specific to this module (not a standard industry term) for the pre-AI baseline: a project whose product is not an AI product, and a design process that originally ran without AI. "AI Boost on a classic project" means layering AI into the *process* of such a project — the product stays classic. Contrast: AI-native project / AI product, where AI is a component of the product itself (largely outside this module's scope).

### Day 1 / Day 2 design phases

**Day 1 Design** — generative scaffolding phase: prompt-to-UI via Figma Make / Lovable / v0 / Builder.io; fast concept generation with high audit overhead; "blank-canvas overcoming". Disconnected from production codebase. Promptframes (per [NN/G](https://www.nngroup.com/articles/promptframes/)) are the Day 1 tool that localises prompts inside the wireframe — replacing placeholder content with per-element prompts so the generator knows what each block should become.

**Day 2 Design** — productionisation phase: inside an agentic workspace (Claude Code in a terminal, the CodeMie platform, or an IDE like Cursor), an AI agent reads the team's Figma library and Storybook component inventory via the Figma MCP Server, then composes a screen from real production components. Lower audit overhead than Day 1; requires CONTEXT.md to exist. Promptframes carry over from Day 1 — the per-element prompts inside the wireframe also direct the Day 2 agent when it composes from real components.

**Greenfield / brownfield** — engineering-origin metaphor used in design too. *Greenfield* = building from a blank canvas with no inherited code / design system; Day 1 generative work typically starts greenfield. *Brownfield* = adding to / iterating on an existing production codebase + design system; Day 2 work is brownfield by definition.

**CONTEXT.md** — product-level context file for AI build agents: feature in one sentence · who uses it · technical environment · hard constraints · out-of-scope · related artifacts. Written once per feature, reused across all AI sessions. Team artifact.

**SPEC.md** — screen-level specification: user story · components + states + props · linked AC · design tokens used · asset references. Companion to CONTEXT.md.

### AI-specific design instruments

**AI-AC (AI-specific Acceptance Criteria)** — six AC layers that classic Gherkin-style AC do not cover: (1) confidence (UI states for high / low / unknown), (2) refusal / fallback (what happens on failure), (3) latency (max response + waiting UI), (4) disclosure (how the user knows AI is involved), (5) feedback (how reactions are captured), (6) negative AC (what AI must NOT do). Each layer is testable — specific threshold or observable condition.

**Negative AC** — explicit "must NOT" criteria. The most expensive failure mode of AI features is what they do that nobody told them not to; negative AC closes that gap.

**AI Eval Card** — probabilistic acceptance-criteria artifact replacing classic Gherkin (Given / When / Then) for AI features. Captures confidence thresholds, refusal triggers, latency ceilings, fallback contracts. Superset of the AI-AC layers when packaged as a per-feature card.

**Definition of Handoff Done** — seven-item checklist used as the shipping gate for a Design Handoff Pack (Kata 300.1.5). Pack ships only when all seven pass; if any fail, fix before engineering starts.

**Definition of SPEC Done** — completeness rubric for a single screen-level SPEC.md (introduced in 1.2 · 4-1). Five checks separate a working SPEC from a cargo-cult one: state model, error & edge states, latency budget, fallback contract, token & component binding. A SPEC that fails any check pushes ambiguity downstream, where an AI coding agent resolves it by guessing.

**Two-branch feasibility check** — module's feasibility framing for any AI-touched engagement. Branch 1 = AI _in_ the design process (permissions, sensitive data, contractual gates, approved tools). Branch 2 = AI _in_ the product (data readiness, regulatory framework, worst-case failure scenario). Run once at kickoff; re-check when scope changes.

**Design tokens** — atomic design system variables (colour, spacing, typography, motion) packaged in a portable format (W3C Design Tokens, Style Dictionary). Both the human design file and the AI coding agent read tokens by name, not by hard-coded value.

**AI-source signature glyph** — small visual marker (icon / badge / monogram) attached to any AI-generated artifact in the UI, signalling provenance to the end user. Synonyms used in the module: *AI-source marker*, *AI authorship marker*. Authored in Kata 300.1.3; referenced inline in SPEC.md asset references. Brand-fit replaces the cartoon-mascot anti-pattern.

**AI UX Debt** — the accumulated cost of unaudited AI-generated artifacts (assets, copy, UI variants) that shipped without brand / accessibility / IP review. Like technical debt, it compounds silently and surfaces during incidents or audits. Measured per-engagement; mitigation = audit discipline at generation time, not after launch.

### Methods & artifacts

**AI swimlane** — dedicated row in a service blueprint for AI tool actions, distinct from User Actions, Frontstage UI, Backstage Systems, Support Processes. Can decompose into OODA stages.

**OODA Loop** — Observe / Orient / Decide / Act cognitive cycle, applied as the structural method for the AI swimlane in an AI Service Blueprint. Decomposes each AI participant into four stages: Observe (data intake), Orient (synthesis, memory access, intent recognition), Decide (policy / plan selection), Act (execution). "Black box opening."

**Service Blueprint** — service design map with swimlanes for User Actions / Frontstage UI / Backstage Systems / Support Processes (+ AI swimlane in AI-native services). AI-augmented variant uses OODA Loop in the AI swimlane.

**Synthetic persona** — AI agent operationalised as a specific user type (demographics, goal, behaviour pattern), prompted to walk through a prototype and report blockers. Used iteratively across prototype revisions, not authored once. Defined in a fresh session, separate from the design under test.

**Honest README** — kata deliverable documenting where AI was strong, where you had to take over, where the agent struggled. The "honest" qualifier means: name failures as plainly as successes.

### Protocols & metrics

**Code Connect** — Figma feature that maps each design component to its code counterpart, so AI coding agents reading Figma via MCP apply the right tokens and props by default. Closes the Day 2 design–code gap. Part of the Figma MCP Server publication pipeline.

**Edit Distance** — metric for how much rework AI-generated output required before it was production-ready. High Edit Distance = the tool or workflow is creating rework, not saving time. PM-tracked across the engagement.

### Agentic workspaces & tools

**Agentic workspace** — the environment (CLI or IDE / platform) where an AI agent actually runs and where its MCP data-source connections are configured. Workspace and agent are different things: the workspace is the *place*; the agent is the *executor*. CLI-based (workspace + agent collapse into one): Claude Code, Gemini CLI, Codex CLI, GitHub Copilot CLI. IDE / platform that hosts agents: Cursor (third-party IDE with a built-in agent), CodeMie (EPAM internal platform hosting CodeMie Claude and other agents), VS Code (hosts GitHub Copilot, Claude Code in its terminal, and others).

**Claude Code** — Anthropic's official AI agent in CLI form. Runs in the terminal; executes tasks through tools (file edit, bash, MCP data sources). Simultaneously a CLI and an AI agent. One of the EPAM-approved Day 2 agents.

**CodeMie** — EPAM's in-house agentic platform. Hosts multiple LLM-backed agents, Claude included. **CodeMie Claude** = specifically the Claude agent inside CodeMie. Integrates with Git, Jira, Confluence. The Day 2 composition environment in EPAM teams.

**Storybook** — the team's shared library of pre-built UI components that engineers actually ship. The canonical reference for what a "real" component is. AI composition workflows read Storybook (alongside the Figma MCP Server) to compose from real inventory instead of inventing components.

**Figma AI** — the set of built-in AI features inside Figma (the platform's AI tech base). Sub-tools: **Figma Make** (Day 1 generation inside Figma), **Figma Agent** / **Figma Agents** (canvas-level editing + design-system enforcement).

**Figma Make** — built-in Figma AI feature: generates design + components inside Figma from a prompt. Day 1 tool — its output is not wired to a production codebase. Useful as input to Day 2 (where the AI agent rebuilds against real components via the Figma MCP Server).

**Figma Agent** — native canvas-level AI agent (evolution of Figma AI, beta May 2026). Lives in the Figma left rail. Handles bulk editing across screens, parallel exploration of multiple design directions, and design system enforcement via `@`-mentions of tokens, variables, and components. The agent suggests; the designer decides.

**Figma Skills** — short markdown instruction files (for example, `/apply-design-system`) that encode design conventions Figma's AI agents follow when working in the canvas. Figma-vendor-specific.

### QA & testing vocabulary

**Gherkin (Given / When / Then)** — Behaviour-Driven Development syntax for writing acceptance criteria as scenarios: *"Given* [precondition], *When* [user action], *Then* [observable outcome]". Standard format in Cucumber and most BDD tools. Module 300 extends Gherkin AC with six AI-AC layers that classic Gherkin doesn't cover.

**Three-Amigos review** — short cross-role review of acceptance criteria with designer + BA + QA in the room. Each role catches what the other two miss: BA owns the business rule, designer owns the UI behaviour, QA owns testability. Held before handoff; closes most ambiguity that would otherwise become sprint round-trips.

**p95** — 95th-percentile latency: the response time that 95% of requests beat. Standard SLI / SLO metric (95% of users see this latency or better; 5% see slower). When AI-AC writes "p95 ≤ 2 s", the test must measure across a defined window + sample size to be meaningful.

**Skeleton loader** — animated placeholder UI shown during loading, mimicking the shape of the content that will appear (grey blocks where text + images will land). Standard pattern for latency > 200 ms; in AI features it covers the model's generation window.

**Happy path** — the primary user journey through a feature where everything works: valid input, available service, expected output. Contrasted with edge cases and failure paths.

**Edge case** — input or condition at the boundary of supported behaviour (empty data, max-length input, network drop, model timeout). Designer authors UI states for likely edge cases; QA tests them explicitly.

**Regression** — re-emergence of a previously-fixed bug, or new degradation in a previously-working area. In AI features regression risk is amplified by model upgrades (Claude 4.6 → 4.7 may quietly change output shape); regression policy needs to account for this.

### Compliance & regulatory

**PII (Personally Identifiable Information)** — data that can identify an individual: name, email, account ID, IP, biometrics. Treatment requires explicit user consent + minimisation. In Module 300 feasibility checks, PII presence in AI-feature input / output is a gating question for Branch 2 (AI in product) and a constraint that drives anonymisation requirements.

**EU AI Act risk classification** — EU framework (in force 2026) categorising AI systems by risk tier: *unacceptable* (prohibited), *high-risk* (Annex III — credit, employment, biometrics, etc.; strict obligations), *limited risk* (transparency obligations), *minimal risk* (no specific obligations). Most product-side AI features in finance / health / hiring land in *high-risk* and require documentation, human oversight, post-market monitoring.

**FCA Article 22** — UK Financial Conduct Authority rule limiting automated investment advice without human oversight. Cited in Module 300 sample case (fintech AI Insights panel): the AI summary must not contain buy / sell / hold recommendations, because that would constitute automated investment advice triggering FCA Article 22 obligations the team is not licensed to meet.

**GDPR Article 22** — EU General Data Protection Regulation clause giving individuals the right not to be subject to solely-automated decisions producing legal or similarly significant effects. Triggers human-in-the-loop requirements on AI features that drive consequential outcomes (loan approval, hiring screening, automated content moderation with account impact).