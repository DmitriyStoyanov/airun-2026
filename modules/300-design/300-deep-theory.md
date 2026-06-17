### 1.2 — Deep Theory (~180 min)

*Audience: designers. Scope: the same L3 perimeter shown in [1.1 Wide Theory](300-wide-theory.md) above.*

#### Why This Matters for You

For a designer who's worked delivery engagements for years, AI changes WHAT lands on your plate, WHEN it lands, and WHO consumes your output. A team engagement that used to look like "discovery → wireframes → mocks → handoff" now interleaves AI-augmented activities at every phase: feasibility decisions where you have to push back on "let's add AI" suggestions; concept generation in Figma Make / Lovable that takes 20 minutes instead of 4 hours but needs 4 hours of audit; handoff packs that AI coding agents read directly so the SPEC.md becomes load-bearing, not only a reference document.

This section moves you from L1 (you tried AI tools once, output was mixed) to L3 — **AI accelerating the design process**. The practical minimum to run a designer role on a real team engagement, with AI as a multiplier without losing craft control. Not Practitioner-grade depth on AI-native products (that's a separate growth track); enough to deliver with confidence.

If at any point you want to go deeper than this section allows — each sub-skill below has a full Novice → Intermediate → Advanced → Expert card in the [AI Design Skill Matrix](300-materials-links.md#internal-knowledge). This section gives you the practical floor; the matrix gives you the ceiling.

#### Goal

practical minimum AI competency to run a designer role on a team engagement where AI accelerates the process (and possibly appears in the product). After this section, you can decide where AI fits, write AI-aware AC, generate-and-audit visual assets and UI concepts, produce a handoff pack an AI coding agent consumes without follow-up, evaluate AI features without slowing the team, and — when AI ships in the product — **design the trust, confidence, refusal, and human-in-the-loop surface and produce an AI risk register.**

#### Time

~180 min reading + ~180 min [Deep Kata](300-deep-katas.md).

#### Audience

UX / Visual / Service / Content designers with delivery-engagement experience. Prerequisite: comfortable with the standard design discovery → delivery flow.

#### Prerequisites

bootcamp modules 010 / 020 (Wide foundation) + section [1.1 Wide Theory](300-wide-theory.md) of this module (designer's work per phase + where AI accelerates it).

**EPAM platform anchors**

Bookmark these before reading further:

- [CodeMie](https://codemie.lab.epam.com/) — EPAM's agent-based dev environment (e.g. **CodeMie Claude**); the [CodeMie CLI](https://github.com/codemie-ai/codemie-code) (`codemie-claude`) runs Claude Code and other coding agents from the terminal.
- [DIAL](https://chat.lab.epam.com/) — multi-LLM platform; access to Claude / GPT / proprietary models from one interface.
- [LEAP](https://leap.epam.com/) — AI/Run framework portal; SDLC tooling + methodology hub for generative AI delivery.
- [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) — reusable prompts approved for EPAM use.

**Tool tiers** referenced throughout:

- **EPAM-approved:** Figma AI (Make), Cursor, VS Code, Claude Code, CodeMie.
- **Industry alternatives** (use only if your engagement explicitly approves them): Lovable, Builder.io, Midjourney, Adobe Firefly, v0, Perplexity.

#### Must Cover

> **At L3 the designer architects intent and the AI executes it — so the trust surface, the handoff, and the risk register are only as good as the context and the judgment you put into them.**

The practical floor for running a designer role on an AI-accelerated engagement — the twelve sub-skills below, grouped Intermediate → Advanced → Expert, the twelfth being the in-product trust surface for when AI ships inside the product:

- **Prompt discipline & governance** — reproducible Promptframes and a versioned, project-scoped prompt library (3-1, 3-3).
- **Feasibility gating** — the two-branch gate at kickoff, and the input filter you apply to the brief (1-1).
- **Cheap pre-validation** — synthetic-persona walkthroughs, and the line where they stop being enough (8-2).
- **Generation + audit** — service blueprints, visual assets, and full-UI Day 1 concepts, each paired with its audit (9-1, 2-1, 2-2).
- **AI-accelerated evaluation** — heuristic and usability review, Nielsen paired with Amershi (8-1).
- **AI-aware acceptance criteria** — the six testable clauses, refined to design specifics (4-2).
- **Production handoff & pipeline** — a CONTEXT.md + SPEC.md an agent builds from, and the Day-2 agent-driven loop you inherit and run (4-1, 4-3).
- **In-product trust surface** — confidence, citation, refusal, HITL, and error states, plus an owned AI risk register (Skill 6) — the spine of the Deep kata series.

#### Key Messages / Ideas

The ideas this section will prove across the sub-skills below:

- **Context and judgment are the job.** The tool is interchangeable; the context you hand it and the calls you keep are what make the output trustworthy.
- **Every generation step pairs with an audit.** Unaudited AI output enters production as silent UX debt — assets, UI, blueprints, and SPECs each carry their own audit.
- **Trust is designed, not bolted on.** The confidence / refusal / HITL / error surface belongs in the first pass alongside the happy path, never as a post-launch patch.
- **Know your ceiling.** Project scope is L3; org-scale infrastructure is Tier 2 — flag and brief, don't try to own it from one seat.

#### Structure (Intermediate → Advanced → Expert)

Twelve sub-skills land on your plate as a designer running AI-accelerated work on a team engagement. They are grouped here into three maturity tiers — **Intermediate** (the discipline and gating you apply on every AI-touched project), **Advanced** (the generative and analytical depth that produces and validates the work), and **Expert** (the production handoff, agent-driven pipeline, and in-product trust surface). The tiers track the delivery phases they touch: Intermediate spans FRAME and early INVESTIGATE, Advanced runs INVESTIGATE → PRIORITISE & PLAN, and Expert covers DESIGN and DEVELOP plus the trust & interaction layer when AI ships *in the product* — where the twelfth sub-skill, **Skill 6 (AI Trust UX Patterns)**, is the spine of the Deep kata series. For each sub-skill: what the practical minimum looks like, the concrete craft moves you must be able to do, the common mistakes that cost teams sprint-time, and when to escalate beyond your competency to a Practitioner or Tier 2 specialist.

![Deep path — 12 sub-skills across Intermediate / Advanced / Expert tiers](diagrams/deep-skill-map.svg)

##### Intermediate — Prompt discipline, feasibility gating, and cheap validation

The floor you stand on before any AI generation begins: reproducible prompting, a governed prompt library, the two-branch feasibility gate at kickoff, and synthetic-persona pre-validation. Skip these and every later tier inherits unreproducible prompts and ungated features.

###### 3-1 AI Prompt Engineering

**Practical minimum.** You write **Promptframes** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#promptframe`) (Role / Context / Style / Scope / Constraints) for any design task you delegate to AI — never ad-hoc one-line prompts in production work. A Promptframe is reproducible: you can hand it to a colleague and they'll get a similar-quality output. Without this discipline, every prompt is a snowflake and the team can't share velocity.

**Concrete craft moves.**

1. Convert a problem statement ("I need a tone-of-voice for the availability assistant's status messages") into a five-slot Promptframe (Role / Context / Style / Scope / Constraints) in under 5 minutes.
2. Use an AI chat (DIAL, or CodeMie Claude used conversationally, or Claude direct) to *polish* your draft prompts before running them in a generation tool — this is the single biggest output-quality multiplier.
3. Test the same Promptframe in two different models or tools (e.g. Claude vs GPT, Figma Make vs Lovable) and observe output drift. Document the tool's bias in a one-line note attached to the Promptframe.

**Common mistakes.** Treating prompt-shopping ("generate 30 options, pick one") as a strategy — it's not. Writing prompts that describe the *output* but not the *constraints* — the AI fills the gaps with generic defaults that drift away from your brand. Keeping Promptframes in personal notes instead of the team library (see 3-3).

**Tools + escalation.** EPAM-approved primary: CodeMie Claude for polishing, [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) for templates. If you find yourself reverse-engineering RAG-grounded prompts or building agent-orchestration prompt chains — that's Practitioner / Skill 3 Expert territory, escalate.

> **L2 method of work:** Promptframes are committed to the project's shared prompt library (Confluence / Notion / [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts)) with a one-line review before any prompt enters production use. All team members start from the same Promptframe templates; personal prompt notes don't exist in the team workflow. The library is referenced in onboarding.
>
> **L3 method of work:** A prompt-governance agent watches the model-version field in the team repo's `config.yaml`. When the field changes (Claude Sonnet 4.6 → 4.7), the agent re-tests the top-5 prompts automatically, diffs the outputs against the last approved run, and opens a PR with the results. Designer reviews the diff, decides what to update, merges. No prompt degrades silently after a model upgrade.

###### 3-3 Prompt Library Governance

**Practical minimum.** Your project has a single prompt library — not five designers each keeping prompts in personal Notion pages. The library has structure (one folder per use case), versioning (you can roll back a prompt that started producing bad output after a model upgrade), and a one-line "what this is for" note per prompt. At project scope, that's enough.

**Concrete craft moves.**

1. Create a folder structure in the project's shared workspace on day one (or co-opt the [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) for project-scoped prompts). Folders by use case: discovery, generation, evaluation, handoff.
2. Establish a one-line PR-style review rule: any new prompt that hits production output needs a second designer's eye. Catches half of prompt failures before they reach the AI tool.
3. When a model version changes (Claude 4.6 → 4.7, GPT family rotation) — re-test the top 5 prompts in the library, log drift, update Promptframes if needed.

**Common mistakes.** "It works on my machine" — designer keeps prompts locally, never commits to the library. New designer joins, has no starting point, generates worse output for two weeks. Or: library exists but nobody versions; a model upgrade silently breaks production output and the team can't roll back.

**Tools + escalation.** EPAM-approved primary: the project's prompt library (in Confluence / Notion / [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) — pick one and stick). Org-wide governance — versioning policies, deprecation rules, cross-team reuse — is Tier 2 DesignOps territory; you flag and brief, you don't own.

> **L2 method of work:** The project prompt library is structured by use case (discovery / generation / evaluation / handoff), versioned in the repo, with a required "what this is for" note per file. New entries need one other designer's review before merging — the same lightweight PR gate used for code. The library is the single source; personal Notion pages don't replace it.
>
> **L3 method of work:** Library structure is enforced by CI (YAML schema check on each prompt file at commit time). When a model version changes, an agent re-runs all prompts against the new model, diffs the outputs, and opens a PR with a pass/fail per prompt. Designer's job: review the diff, decide what needs updating, merge. Prompt drift is detected in hours, not discovered months later in production output.

###### 1-1 AI Feasibility Assessment

**Practical minimum.** You can run the two-branch feasibility check from [Kata K 3.W.1](300-wide-katas.md) on any AI-touched engagement: (1) can the team use AI in delivery? (permissions, sensitive data, contractual gates, approved tools); (2) can the product carry AI? (data readiness, regulatory framework, worst-case scenario). You do this once at kickoff and re-check whenever something significant changes (new regulatory finding, new data scope, etc.).

**Concrete craft moves.**

1. Push back on "let's add AI" suggestions from PM / client / your own team that haven't passed the feasibility check. The most common reason an AI feature fails by month 3 is that nobody asked the gate questions at month 1.
2. Distinguish "AI in process" (you using Claude / CodeMie / Figma AI) from "AI in product" (end-users see model output). These are separate decisions with separate permissions, separate constraints, separate risks. Conflating them is a junior mistake.
3. Produce a Yes / Conditional / No verdict per branch with a one-line rationale and an approved-tools list. Hand to PM / engineering lead as the project's AI scope document.
4. Apply an **Input Filter** to the brief the BA hands you. A thin or contradictory brief produces a confident, plausible, wrong design the same minute — output quality tracks context quality. Name exactly what's missing (goal, hard constraints, success metric; for an AI-in-product feature, also data freshness and the worst-case cost) and push it back for rework rather than filling the gaps with guesses.

**Common mistakes.** Skipping feasibility because "the client already decided" — you still have to check, the client may not have asked the gate questions. Treating "permission granted" as final without re-checking when scope changes mid-engagement.

**Tools + escalation.** EPAM-approved primary: the Kata K 3.W.1 questionnaire as your repeatable tool. If the case is high-risk under the EU AI Act (e.g. credit scoring of natural persons — Annex III; AI diagnosis, regulated as a medical device — Annex I) — escalate to AI Practitioner / 6-2 AI Risk & Compliance Audit for deeper analysis.

> **L2 method of work:** Team maintains a shared feasibility questionnaire template in the repo — both branches (AI in process / AI in product), pre-filled with the project's standard constraints (GDPR/CCPA flags, approved toolset, known data-freshness limits). Any new AI feature request generates a feasibility draft from the template in under 10 minutes. Verdicts are documented and linked from the feature brief.
>
> **L3 method of work:** An agent reads the `feature-brief.md` and produces a completed two-branch feasibility checklist as a PR, inferring constraints from the project's `constraints.yaml`. If a branch returns Conditional or No, the agent annotates the specific gate that failed and the minimum condition to flip it. Designer reviews the reasoning, approves or edits the verdict, merges. Feature briefs with missing feasibility gates are blocked by CI.

###### 8-2 Synthetic Persona Testing

**Practical minimum.** You can prompt an AI chat (DIAL, or CodeMie Claude used conversationally) to play a persona that matches your real user segment (with caveats and constraints), walk it through your prototype, and capture friction. This catches obvious blockers in 30 minutes that would otherwise need a recruitment cycle. You DO NOT use synthetic personas as a substitute for real users on critical decisions — only as cheap pre-validation.

**Concrete craft moves.**

1. Build a Persona Promptframe with at least these fields: role + tenure, key job, what they know / don't know, attitude to AI, specific worries (regulatory, time pressure, etc.). Vague personas produce vague output.
2. Walk the persona through the prototype turn-by-turn — "you're now on screen X, what's your first action?" — and log every moment of friction. This is structured, not free-form.
3. Tag every finding as either "synthetic-sufficient" (cosmetic, layout, copy clarity) or "needs real user" (trust, edge-case interpretation, ethically sensitive decisions). Never deploy on synthetic-only validation when the second tag fires.

**Where synthetic is *not* enough.** A synthetic persona is grounded only in the model's training data plus the prompt you give it — never in your real users — so its output is a hypothesis to check, not evidence. When the decision turns on value judgments, persuasive or controversial UX patterns, cultural nuance, or sensitive contexts (health, finance, vulnerable users), a real-user round is non-negotiable; synthetic pre-validation only narrows the question first.

**Common mistakes.** Copy-pasting persona prompts between projects without re-grounding to the new domain. Treating "synthetic users approved this design" as equivalent to "real users approved." Sampling one persona instead of 3–5 variations across the segment.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for persona simulation. If you need population-scale modelling (50+ synthetic personas, statistical confidence intervals) — that's Practitioner / Tier 2 Skill 8 AI Experience Evaluation territory.

> **L2 method of work:** Team maintains shared Persona Promptframe templates per user segment (grounded to the project's research brief, not carried over from prior projects). All persona walkthroughs use the same three-tag tagging protocol (synthetic-sufficient / needs-real-user / blocked). Findings from synthetic walkthroughs are logged to the shared research repo alongside real-user findings, clearly labelled as synthetic.
>
> **L3 method of work:** A persona simulation agent reads the segment definition from `research-brief.md` and runs a structured walkthrough against the prototype, generating a tagged finding list as a PR. CI validates that every finding is tagged and that any "needs-real-user" tag blocks automatic acceptance. Designer reviews the list, triages by tag, and schedules real-user sessions only for the findings that require them.

##### Advanced — Generation, blueprinting, evaluation, and AI-aware AC

The generative and analytical depth: drafting service blueprints, generating assets and full-UI concepts, AI-accelerated evaluation, and the six-clause AI-aware acceptance criteria — each paired with the audit that keeps AI output honest before it enters production work.

###### 9-1 AI Service Blueprinting

**Practical minimum.** Scenario A only — you use AI as a drafting tool to generate a standard **service blueprint** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#service-blueprint`) (4 swimlanes: User Actions / Frontstage UI / Backstage Systems / Support Processes) from a one-paragraph business description, then audit and correct it. You're not (yet) designing services where AI is a participant with its own swimlane — that's Scenario B and Practitioner territory.

**Concrete craft moves.**

1. Write a one-paragraph "what this service does, who uses it, what triggers it" — feed it to CodeMie Claude or DIAL with a Promptframe asking for a 4-swimlane blueprint table.
2. Audit the AI's blueprint: is every step in the right swimlane? Are critical handoffs visible? Are dependencies between swimlanes explicit? AI will produce a plausible-looking blueprint that's missing two critical steps — your audit catches them.
3. Use the AI-drafted blueprint as the starting point for a stakeholder review session. The team iterates on a concrete artifact instead of starting from a blank board.

**Common mistakes.** Accepting the AI's blueprint as-is and presenting it to the client without audit — exposes you when stakeholders spot the missing steps. Trying Scenario B (AI as service participant with OODA-structured swimlane) without the Practitioner-level grounding — produces beautiful but unbuildable diagrams.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for drafting; Miro / FigJam for the audited final. Scenario B (AI as participant) — escalate to Practitioner / full 9-1 card.

> **L2 method of work:** Team maintains a proven blueprint Promptframe (4-swimlane structure, business-description input format, audit checklist) in the prompt library. Any new service blueprint starts from the AI draft — never a blank board. The swimlane audit checklist is documented in team onboarding: every blueprint passes the "is every step in the right swimlane?" and "are critical handoffs visible?" checks before stakeholder presentation.
>
> **L3 method of work:** A blueprinting agent reads a `service-description.md` and generates the 4-swimlane blueprint as a Mermaid diagram in a PR. An audit agent runs the checklist (swimlane correctness, handoff visibility, dependency explicitness) automatically. Audit failures block the PR. Designer reviews the structure for business correctness — not the formatting or swimlane mechanics.

###### 2-1 AI-Generated Assets

**Practical minimum.** You can generate visual assets (icons, illustrations, mood-board images, dummy copy) using AI image / asset tools and audit each output against four criteria — brand fit, technical quality, accessibility, IP / provenance risk — before it enters a design file. You skip the audit nowhere; "looks fine" is not an audit.

**Concrete craft moves.**

1. Use Figma AI (Make) for in-Figma asset generation when you can — keeps assets inside the design system. For richer image work outside Figma, use industry-tier tools (Adobe Firefly for commercially safe output, Midjourney for breadth) only if your engagement explicitly approves them.
2. Run the four-criteria audit on every generated asset before placing it in a design file. Most failures: brand-colour drift (AI added a saturated accent), accessibility fail (low-contrast text inside the asset), IP echo (the asset looks suspiciously like a recognisable mark).
3. Keep a one-row log per asset: prompt used + tool + audit verdict + decision (kept / edited / discarded). Over an engagement this log becomes your provenance trail when the client asks "where did this image come from?"

**Common mistakes.** Generating 50 variants, picking the prettiest, no audit — the prettiest is often the most generic and the least brand-fitting. Treating Midjourney output as commercial-safe — it isn't by default; check licensing.

**Tools + escalation.** EPAM-approved primary: Figma AI (Make). Industry alternatives (only with engagement approval): Adobe Firefly, Midjourney. If you need a full team asset-governance policy with org-wide review cadence — that's Tier 2 DesignOps / Skill 2 Expert level.

> **L2 method of work:** Team maintains shared asset-generation Promptframe templates (one folder per asset type: icons, illustrations, copy) with brand baseline and constraint fields pre-filled for the project. The four-criteria audit (brand fit, accessibility, IP risk, technical quality) is documented in team onboarding — no AI asset enters a design file without a logged audit verdict. Asset provenance log is maintained per project.
>
> **L3 method of work:** An asset review agent receives each generated asset, runs automated accessibility checks (contrast ratio, ARIA-compatible SVG structure) and an IP-echo check against a known-marks database, and returns a pass/fail per criterion. Designer reviews brand-fit and technical quality manually; the agent handles the mechanical criteria. Asset + audit verdict are committed together — provenance is automatic.

###### 2-2 AI-Generated UI Design

**Practical minimum.** Day 1 design — you generate full UI / screens / multi-screen flows in greenfield mode using Figma Make / Lovable / Builder.io / v0, audit the output against design system + accessibility + state coverage + content edge cases, and bridge the bridgeable parts into your real Figma file. You don't yet drive Day 2 production-connected iteration via MCP — that's 4-3 (escalation territory at Practitioner level for full execution).

**Concrete craft moves.**

1. Write a polished prompt (per 3-1 Promptframe discipline) that includes: user story + AI-AC + tone-of-voice + brand baseline + AI source marker. Generate concept #1.
2. Generate concept #2 and #3 in different tools (Figma Make vs Lovable vs v0) using the same prompt — see how tool aesthetic biases shift output (an extension of the [Kata K 3.W.6](300-wide-katas.md) prototype-build, run across tools in real engagements).
3. Audit the chosen concept against four criteria: design system fit, AC coverage, accessibility, brand fit. Bridge only the parts that pass — discard the rest and rebuild manually.
4. Audit each part of the Day 1 concept for **production-DS parity** — does it use the exact components and design tokens your team ships in Storybook? Parts that match flow into Day 2 unchanged; parts built against an external library (Material, generic web components) or invented names must be rebuilt against real production components before MCP handoff, or the Day 2 agent emits code referencing components that don't exist.
5. Expect the **first generated concept to cost *more* time than a Figma sketch**, not less — the first pass is often generic or ignores half the brief. The savings come on iterations 2–4. Budget concept work as generate-audit-refine cycles, not one-shot generation.

**Common mistakes.** "Final" UI directly from the generator — production UI always needs designer composition after generation. Skipping the audit because the visual "looks great." Treating Day 1 concepts as ready for Day 2 handoff without bridging into the real design system.

**Tools + escalation.** EPAM-approved primary: Figma AI (Make). Industry alternatives (with engagement approval): Lovable, Builder.io, v0. Day 2 production-connected iteration via MCP / Code Connect / Figma Skills — Practitioner / 4-3 Agent-Driven Design territory; you flag the need but don't own the full pipeline at L3.

> **L2 method of work:** Team keeps a shared Figma AI Promptframe per component type (one prompt per: card, list, form, confirmation screen). >70% of initial UI concept screens are AI-generated before designer composition. The four-criteria audit (design system fit, AC coverage, accessibility, brand fit) is a documented gate in team onboarding — concepts that don't pass aren't bridged into the production Figma file.
>
> **L3 method of work:** A UI generation agent reads the SPEC.md and generates component candidates; CI runs a component-name parity check against Code Connect mappings. Designer audits against the four criteria, marks passed components for bridging, and triggers the handoff. No initial component screens are designed manually from scratch — the agent drafts, the designer judges and corrects.

###### 8-1 AI UX Evaluation Methods

**Practical minimum.** You can run AI-accelerated heuristic evaluation, AI-assisted usability analysis, and evaluation of AI-generated UI against synthetic users — all without a recruitment cycle. That means evaluation cycles in days, not weeks; you can hit two evaluation rounds where you'd otherwise hit one.

**Concrete craft moves.**

1. Prompt CodeMie Claude / DIAL with the design + the relevant heuristic set (Nielsen, Amershi for AI features) → get a first-pass scorecard. Audit it before sharing with the team; the AI catches obvious violations and misses subtle ones.
2. Use synthetic persona walkthroughs (per 8-2) on the generated UI for cheap pre-real-user validation. Tag findings as synthetic-sufficient vs needs-real-user before deciding what to fix and what to test live.
3. Run AI eval on Day 1 concepts BEFORE bridging them into the design system — catches structural failures cheaply, saves bridging work.
4. Score every finding on a **1–4 severity scale calibrated by worst plausible outcome** — (1) cosmetic · (2) minor (user recovers) · (3) major (task failure or trust erosion) · (4) critical (harm / data loss) — a house adaptation of [NN/g's 0–4 severity ratings](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/), which also weigh frequency and persistence. Pair Nielsen's 10 heuristics with **Amershi et al.'s 18 Guidelines for Human-AI Interaction** (the Initially / During / When-wrong / Over-time phases): Nielsen catches generic usability, Amershi catches the AI-specific failures it misses.

**Common mistakes.** Trusting AI heuristic eval without human audit — it produces confident-looking false positives and silent false negatives. Using AI eval as a substitute for real user testing on critical flows — it isn't.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for eval prompting. If you need continuous post-launch AI UX monitoring infrastructure — that's Tier 2 DesignOps / 8-5 Continuous AI UX Evaluation.

> **L2 method of work:** Team maintains shared eval Promptframes for Nielsen heuristics and Amershi's AI-specific guidelines. All evaluation runs use the same prompt structure; findings are tagged with the heuristic violated AND the screen element (findings that fail this test are discarded, per team norm). AI eval is run as a required step before real-user testing — not as a replacement, as a filter.
>
> **L3 method of work:** A UX eval agent runs heuristic review on every new design release and opens a PR with a structured scorecard (heuristic ID, severity, element, screenshot crop). CI validates that every finding includes the heuristic ID and element reference — vague findings fail the gate. Designer reviews findings, tags each as confirmed or discarded, and schedules real-user sessions only for confirmed critical findings.

###### 4-2 AI User Stories & Acceptance Criteria

**Practical minimum.** You can extend any user story for an AI feature with six AI-specific AC clauses — confidence, refusal / fallback, latency, disclosure, feedback, negative AC — each testable (specific threshold, observable condition). This is the difference between a working AI feature and a regulatory / reputational incident. You write these alongside the BA, not after the BA hands off.

**Concrete craft moves.**

1. Take any AI feature's base AC and add the six AI-specific layers using the template from [Kata K 3.W.5](300-wide-katas.md) — confidence prefix, fallback message, latency budget + skeleton + timeout, disclosure badge + tooltip, feedback control, must-NOT list.
2. Refine each AI-AC with design specifics (component name, variant, token, placement, visual gate) once the concept is chosen — this is the [Kata K 3.W.7](300-wide-katas.md) refinement step.
3. Run a Three-Amigos review with BA + QA on the AC set before handoff. Designer's AI-specific knowledge usually adds 3–5 clauses the BA missed.

**Common mistakes.** Behaviour-level AC without design refinement — engineering implements something that satisfies the AC literally but doesn't look right. Skipping negative AC (must NOT do X) — the most expensive failure mode of AI features is what they DO that nobody told them not to.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude / DIAL for AC drafting + review. The AC layer is your handoff to engineering; full handoff packaging is 4-1.

> **L2 method of work:** Team maintains a shared six-clause AI-AC template in the repo. Every AI feature story receives an AI-AC draft generated from the user story before Three-Amigos review. The template enforces structure (clause ID + dimension + threshold/observable condition) — clauses without a testable signal are flagged in the team's PR checklist. Designer, BA, and QA sign off on the AC set together.
>
> **L3 method of work:** An AC generation agent reads the user story and decided change, generates the six AI-specific clauses with thresholds, and opens a PR against the design spec. CI validates that each clause contains a measurable threshold or observable condition — missing thresholds block the merge. QA's job is to review testability, not to draft from scratch.

##### Expert — Agent-ready handoff, production pipeline, and in-product trust

Production depth and the trust surface: a handoff pack an AI coding agent consumes without follow-up, the Day-2 agent-driven pipeline you inherit and run, and — when AI ships in the product — the confidence / refusal / HITL / error surface and AI risk register that the Deep kata series builds.

###### 4-1 Agent-Ready Handoff

**Practical minimum.** You can produce a handoff pack — CONTEXT.md + SPEC.md + design tokens + asset references — that an AI coding agent (Cursor, Claude Code, CodeMie Claude) reads directly and uses to generate code without follow-up questions. The handoff is no longer a static drop of a Figma file; it's a live, queryable surface.

**Concrete craft moves.**

1. Write a CONTEXT.md that orients the agent: feature in one sentence, who uses it, technical environment, hard constraints (regulatory + brand + data), out-of-scope items, related artifacts. ≤ 1 page.
2. Write a SPEC.md that lists components + states + design tokens + linked AC + asset references. The agent reads this as the implementation contract.
3. Run the Definition of Handoff Done checklist (per [Kata K 3.W.7](300-wide-katas.md)) before shipping the pack. If any item fails, fix before the dev team starts.

**Common mistakes.** Writing for human readers, not for the AI agent — natural-language nuance is lost on the agent; structured fields aren't. Skipping the negative AC carry-forward — the agent does what's written; if "must not" isn't there, it might do it.

**Tools + escalation.** EPAM-approved primary: CodeMie Claude as the agent that consumes the pack; Cursor / Claude Code / VS Code as the dev-side editors. If your engagement needs MCP-connected Figma → agent → code real-time sync — that's 4-3 territory.

> **L2 method of work:** Team maintains shared CONTEXT.md and SPEC.md templates in the repo. Every handoff follows the same structure; the Definition-of-Handoff-Done checklist is a documented gate in team onboarding. Design tokens are versioned in a machine-readable format in the repo. >70% of CONTEXT.md and SPEC.md content is AI-generated from the design spec before designer review — no handoff starts from a blank document.
>
> **L3 method of work:** A handoff agent reads the design spec and tokens, generates CONTEXT.md + SPEC.md as a PR, and runs a completeness check (all required fields, no missing token references, negative AC carried verbatim, CONTEXT.md ≤ 1 page). Completeness failures block the merge. AI coding agents (Cursor, Claude Code, CodeMie Claude) are triggered from the PR and consume the handoff directly. Designer's job: review and approve, not produce.

###### 4-3 Agent-Driven Design

**Practical minimum.** You can consume an existing Figma MCP + Code Connect + design tokens pipeline that someone else configured. You direct Claude Code / CodeMie Claude / Cursor against your Figma file via MCP and get production-connected code edits. You don't yet set up the full pipeline from scratch — that's Practitioner / Tier 2 DesignOps. On most team engagements you inherit a pipeline; the practical minimum is using it competently.

![Day 1 → Day 2 — the bridge step most teams skip](diagrams/day1-day2-bridge.svg)

**Concrete craft moves.**

1. Run an AI agent (Claude Code / CodeMie Claude / Cursor) against a Figma frame via MCP to generate React code; verify the output uses your design tokens (not hardcoded values) and that components reference Code Connect mappings.
2. Update tokens in Figma → verify they propagate through the project's pipeline → audit AI-generated UI against the updated tokens. This is the Day 2 loop.
3. Document the project's token + MCP + Skills setup for the team (where credentials live, how to onboard a new designer). On any multi-month engagement you'll need to onboard someone — be ready.

**Common mistakes.** Treating Day 1 (Figma Make / Lovable greenfield concepts) and Day 2 (MCP-connected production iteration) as the same thing — they're not. The Day 1 → Day 2 bridge is where most teams lose velocity. Trying to design org-wide MCP infrastructure at L3 — escalate.

**Tools + escalation.** EPAM-approved primary: Claude Code / CodeMie Claude + Cursor + VS Code, connected to Figma via MCP. Full pipeline architecture (token system + MCP infrastructure + Figma Skills library at org scope) — Tier 2 DesignOps / full 4-3 card Expert level.

> **L2 method of work:** The project's Figma MCP + Code Connect + token pipeline is documented in onboarding materials (credentials, how to onboard a new designer, how to verify token propagation). The Day 2 loop (tokens update → verify propagation → audit AI output) is a documented ritual, not ad-hoc. All team members know the boundary between Day 1 (greenfield generation) and Day 2 (production-connected iteration).
>
> **L3 method of work:** Token changes in Figma trigger a CI job that invokes the agent to verify propagation across all MCP-connected components and opens a PR with a diff of the affected surfaces. Designer reviews the diff and approves or reverts. No token change silently breaks production components — propagation is automated and verified before merge.

###### Skill 6 — AI Trust UX Patterns

**Practical minimum.** When AI ships *in the product* (not only in your process), you design the surface that lets a user calibrate trust: a confidence indicator, a source / citation, a refusal or "I'm not sure" state, a human-in-the-loop (HITL) checkpoint, and an error state for each way the model fails. This is the L3 designer floor for Skill 6 — enough to design the trust surface of one AI feature competently. It is the spine of the Deep kata series (K 3.D.1 → K 3.D.6).

**Concrete craft moves.**

1. **Run a mental-model audit (K 3.D.1).** Name five concrete gaps between what the user *assumes* the AI can do and what it *actually* does — each as a sentence the user would say ("It said *in stock* so I assumed it was held for me"). Rank by user-disappointment impact.
2. **Design trust artifacts that differ in strategy, not styling (K 3.D.2).** For each pattern — confidence, citation/source, refusal — sketch three variations that differ in placement, prominence, and copy strategy (e.g. always-on confidence vs only-when-low), and annotate when each is best.
3. **Classify actions for HITL (K 3.D.3).** Tag every AI action as agent-led / confirm-then-act / human-only; design the confirmation surface for confirm-then-act; name reversibility + what's logged. Classifying *everything* as confirm-then-act defeats the AI — reserve confirmation for costly or irreversible actions and compensate agent-led actions with logging.
4. **Design the four error states (K 3.D.4).** model-wrong / model-slow / model-refusing / model-gibberish — each names the issue in plain language and offers a next step ("We can't confirm stock here — call the store, or reserve where we can confirm"), never "something went wrong."
5. **Emit testable AC from the trust surface.** Each HITL checkpoint and error state should produce an AI-AC clause in the [4-2](#4-2-ai-user-stories--acceptance-criteria) format (`WHEN stock-confidence < 0.7, THEN label "Likely in stock"…`) so the Quality module can test it.
6. **Compile the AI risk register (K 3.D.6).** Derive the rows from the artefacts the series already produced — every mental-model gap, agent-led action, and error state is a candidate risk. Classify each as ethical (the confident false promise), usability (a confidence cue the user can't interpret), or accessibility (an error state a screen reader can't surface); score likelihood × impact (1–5 each); write a mitigation and a **single owner role** per row — never "the team"; flag the top 3 by score for escalation to product / legal (at L3 the CI gate flags any row scoring ≥ 15).

![HITL — classify each AI action by stakes; reserve confirmation for the costly ones](diagrams/hitl-classification.svg)

**The four trust-UI families to work deliberately.** *Disclosure / labelling* (an "AI-estimated" badge so the user knows the source). *Provenance / citation* — a source needs title + source + date + a one-line excerpt; recency is mandatory, stale provenance is worse than none. *Consent / transparency* — what data the AI sees, and an opt-out. *Confidence calibration* — translate the raw score into language ("Likely", "based on limited data"), never a bare `0.62`; a simple cue at a glance, detail on demand.

**Common mistakes.** Three trust variations that differ only in colour (must differ in *strategy*). "Users will be confused" passed off as a mental-model gap (name the sentence the user would say). A prototype that demos only the happy path — an interactive AI demo that omits error states is half the value. Treating a confident wrong answer as a visual problem rather than a trust-and-liability one.

**Tools + escalation.** EPAM-approved primary: Figma AI (Make) / Figma (free) for trust artifacts / error states; CodeMie Claude / DIAL for the mental-model audit and AC drafting. Industry alternatives (with engagement approval): v0 / Lovable for the stitched prototype. Multimodal trust systems, org-wide trust-pattern libraries, and trust telemetry are Practitioner / Tier 2 — flag and brief, don't own.

![AI trust surface — components every AI feature needs](diagrams/trust-surface-components.svg)

> **L2 method of work:** Team maintains shared trust-surface Promptframes (one per pattern: confidence, refusal, HITL, error state) and the Amershi heuristic checklist for AI features. All trust surface designs go through the mental-model audit and the four error-state review before the design is handed off. AC clauses from trust checkpoints are committed to the AC set alongside functional AC.
>
> **L3 method of work:** A trust-surface review agent runs Amershi's AI-specific heuristics on the trust surface prototype, generates a scorecard as a PR, and validates that every HITL checkpoint has an emitted AI-AC clause. Missing clauses block the merge. Designer reviews the heuristic findings and the AC mapping — audit is automated, judgment stays human.

#### Production-grade SPEC discipline — the cargo-cult test

Behaviour-level AC tell a developer *what*; a production SPEC pins down what an AI coding agent **cannot guess**. The failure mode that costs the most sprint time is not a missing SPEC — it's one that *looks* done and carries no decisions ("user clicks → AI responds"). Run the **Definition of SPEC Done** on every screen-level SPEC before handoff; if any answer sits in the middle column, the SPEC is cargo-cult — fix it before the dev team (or its agent) starts, or you have only moved the ambiguity downstream where it costs an order of magnitude more.

| Check | Cargo-cult SPEC (looks done) | Working SPEC (is done) |
|---|---|---|
| **State model** | "shows the AI summary" | Every state named — empty / loading / streaming / success / low-confidence / refusal / error — each with its UI |
| **Error & edge states** | happy path only | Timeout, empty data, model refusal, partial response — each with a defined fallback UI |
| **Latency budget** | absent | Explicit ceiling (e.g. p95 ≤ 2 s) + skeleton treatment + timeout behaviour |
| **Fallback contract** | "handle errors gracefully" | The exact fallback message + which component renders it + whether the user can retry |
| **Token & component binding** | "primary button" | Real component name + variant + the design tokens the codebase actually ships |

Audit any SPEC against the five checks with this prompt (run it in CodeMie Claude / DIAL):

```
You are a senior design-engineering reviewer. Audit the SPEC.md below against the
Definition of SPEC Done. For each of the five checks, answer PASS or FAIL with one line
of evidence quoted from the SPEC (or "missing"):
1. State model — all states named (empty/loading/streaming/success/low-confidence/refusal/error), each with its UI?
2. Error & edge states — timeout, empty data, model refusal, partial response, each with a defined fallback UI?
3. Latency budget — an explicit ceiling (e.g. p95), a loading treatment, and timeout behaviour?
4. Fallback contract — the exact fallback message, which component renders it, and the retry path?
5. Token & component binding — real component names + variants + tokens that ship in the codebase (no invented names)?
Then give a verdict — WORKING SPEC (all five pass) or CARGO-CULT SPEC (any fail) — and
a bullet list of exactly what to add to reach a working SPEC.

SPEC.md:
<paste your SPEC here>
```

This is the depth behind K 3.W.7's six-point Definition of Handoff Done and K 3.D.5's production SPEC slice.

#### Confidence bands — calibrating the trust surface

A confidence cue earns its place only when the band drives a concrete UI treatment. A workable default for an estimate-style feature:

| Confidence | UI treatment |
|---|---|
| **≥ 0.85** | Show the result plainly; no hedge |
| **0.65–0.84** | Show it with a calibrated label ("Likely…") + a freshness / last-confirmed cue |
| **0.40–0.64** | Lead with the caveat; offer the manual path ("check with the store") alongside |
| **< 0.40** | Suppress the confident state; show the fallback only |

Translate the raw score into language — never surface a bare `0.62`. Tune the thresholds per feature against the worst-case cost of a confident wrong answer; the bands are a starting point, not a constant. The Wide series' single 0.7 cutoff (`WHEN stock-confidence < 0.7 → "Likely in stock"`) is the two-band simplification of this table — if you adopt all four bands in the SPEC slice, update the thresholds in `04-ai-ac.md` to match, so the Deep artefacts and the Wide AC don't disagree.

#### Tool reality-check (2026)

The sub-skills above name tools at face value. On a real 2026 engagement each has a failure mode that bites anyone who trusts the demo — know them before you commit a workflow to one:

- **Figma Make degrades on data-heavy UI.** Fine for marketing pages, simple forms, and concept exploration; it falls apart on dense tables, multi-state forms, and data grids. Use it where it's strong; hand-craft from components where it isn't.
- **Lovable output resists integration.** Great for standalone prototypes, but the code rarely drops into an existing design system without a rewrite. Treat it as a throwaway concept, not a production head-start.
- **The Figma MCP Server context cuts off on large files.** In practice it chokes past ~200 frames. Scope the agent to one flow / one page; expect to split large libraries.
- **Code Connect bindings go stale.** A component rename without a published migration silently breaks the mapping within ~two weeks, so the agent emits code against names that no longer exist. Bindings need a maintenance ritual, not set-and-forget.
- **Token sync breaks on rename.** Rename a token without a published migration and generations keep applying the old name. Treat token renames as migrations, not edits.
- **AI-generated accessibility tags are often decorative.** `aria-label="button"` passes a linter and means nothing to a screen reader. Audit accessibility output for *meaning*, not presence.
- **CodeMie vs Claude Code — pick your entry point honestly.** For a designer who isn't a developer, CodeMie (web UI) is the gentler start; Claude Code (CLI) gives more control but assumes terminal + git fluency. Start where you'll actually keep going.

#### Anti-Patterns at Depth

Ten failure modes that show up consistently when designers attempt L3 work without practical grounding. Each is a "you've crossed the line" signal — when you see it in your own work or someone else's, intervene.

**1. Prompt-shopping instead of Promptframe authoring.**

*Wrongdoing:* Designer generates 20 variants of a prompt, picks the one that "feels right," ships it. No structure, no reproducibility, no governance, no learning. The next designer can't reuse the win. Next sprint, the same task takes the same time from scratch

*Cost:* 2–3 hours of rework per recurrence; inconsistent output quality that QA catches late

*Done right:* the team's prompt library is structured on engagement day one with one folder per use case. Any prompt that produces a production design artifact is committed as a Promptframe — Role, Context, Style, Scope, Constraints — before the sprint ends. The review rule: a new Promptframe needs a second designer's eye before merging, the same lightweight gate as code. When a model version changes, the team re-tests the top-5 prompts in the library and logs any drift. The next designer starts from the library; personal prompt notes don't accumulate in Notion

**2. Copy-pasted synthetic personas without re-grounding.**

*Wrongdoing:* Designer reuses a persona prompt from a previous engagement — different industry, different user segment, different stakes. The output looks plausible because language models are good at sounding confident about domains they don't know. Findings are subtly wrong; the team trusts them anyway

*Cost:* design decisions anchored to the wrong user segment ship and fail in real usability testing

*Done right:* every new engagement, the persona Promptframe is re-written from the current domain brief. The Promptframe includes at minimum: role and tenure in this domain, key job they're trying to do, what they know and don't know about AI, attitude toward the specific feature, and the specific constraints that matter in this context (time pressure, regulatory awareness, risk tolerance). A persona copied from a prior project is deleted from the working folder and archived. If the domain has changed, the persona has changed

**3. Hallucination-blind UI shipping.**

*Wrongdoing:* AI generates a UI with components named `PrimaryButton`, `CardSurface`, and `ActionChip`. The designer's production design system has `Button variant="primary"`, `Card`, and `Chip`. Visual output looks correct. No component-name parity audit is run. Engineering tries to build, spends hours asking "where is CardSurface in Storybook?", escalates, gets a two-week reconciliation sprint

*Cost:* a gap between generated component names and design-system names typically costs 8–16 engineering hours per screen to reconcile, plus a delayed handoff

*Done right:* every AI-generated screen goes through a component-name parity audit before entering the design file. The audit is a checklist: list every UI element in the generated output, find it in Code Connect by its exact identifier, mark it as matched or unmatched. Unmatched elements are rebuilt from the design system — not renamed to match. The audit takes 15–30 minutes per screen; reconciling it post-handoff takes days

**4. Skipping AC-level refinement before handoff.**

*Wrongdoing:* Designer ships behaviour-level AC ("confidence prefix appears when confidence is low") without the design refinement layer (component name, variant, token reference, placement, visual gate threshold). Engineering implements something that satisfies the clause literally — a label, somewhere, somehow — but it doesn't match the design intent

*Cost:* two-week round-trip of reviews, mark-ups, and rebuilds

*Done right:* before any AI feature handoff, every AI-AC clause has four fields completed: component name (design-system identifier), variant, threshold or trigger condition, and a testable visual gate ("the label `Likely in stock` appears, in `caption-muted` variant, at 14px below the price, when `stock-confidence < 0.7`"). The Definition-of-Handoff-Done checklist includes an AC-refinement gate. A SPEC.md that references "the confidence prefix" without the component name and variant is returned for completion

**5. Treating Day 1 GenUI as ready for Day 2 production.**

*Wrongdoing:* Designer accepts a Figma Make / Lovable / v0 concept as the handoff baseline without bridging it into the actual design system and MCP pipeline. Components are named wrong, tokens are hardcoded, and the concept is a disconnected artifact. Engineering can't iterate on it

*Cost:* loss of the entire Day 2 velocity benefit — the concept can't be connected to the production pipeline without a rebuild

*Done right:* after every concept generation session, the designer runs an explicit Day 1 → Day 2 bridge step. Each generated component is evaluated against the production design system: does it exist by name in Code Connect? Does it use the correct tokens? If no: either rebuild it from the system before bridging, or discard it and design from the system directly. The bridge step is documented in the design handoff notes with a list of bridged, rebuilt, and discarded components

**6. AI eval substituting for real users.**

*Wrongdoing:* Designer runs AI heuristic eval and synthetic persona walkthrough, logs findings, and declares the feature validated. Real-user testing is scheduled for "a later sprint" that never happens. The first real users hit failure modes synthetic personas didn't predict — especially around trust, error recovery, and low-confidence AI output

*Cost:* failures caught in real-user testing before ship cost 1×; failures caught post-launch cost 5–10× and damage user trust in ways that are hard to reverse

*Done right:* AI heuristic eval and synthetic persona walkthroughs are used as a pre-validation filter — they reduce the set of unknowns before real-user testing, they do not replace it. Every finding from AI eval is tagged: "synthetic-sufficient" (layout, copy clarity, navigation logic) or "needs real-user validation" (trust, error recovery, consequence). Real-user testing sessions are scheduled for the "needs real-user" findings before the feature ships. The AI eval produces the test plan; real users validate it

**7. Org-wide infrastructure work at L3.**

*Wrongdoing:* Designer tries to architect the company's token system, design the org-wide MCP infrastructure, or own the prompt governance policy from a single engagement seat. Burns weeks producing proposals that don't ship because they require cross-team buy-in, procurement decisions, and DesignOps resourcing the designer doesn't have authority over

*Cost:* weeks of design time on work that doesn't ship; the actual engagement work falls behind

*Done right:* the designer recognises the boundary — project-scope = L3; org-scope = Tier 2 DesignOps. When infrastructure questions arise (token system architecture, org-wide MCP pipeline, cross-team prompt governance), the designer writes a one-page flag-and-brief: what the gap is, why it matters, what the downstream impact is if not addressed. The brief goes to DesignOps leadership. The designer does not own the solution; they surface the need and move on

**8. Delegating the mental-model audit to AI.**

*Wrongdoing:* Designer asks Claude or a similar tool to identify the gaps between user expectations and AI system behavior. The AI produces a list of generic trust issues — "users may not understand AI limitations," "confidence thresholds may confuse users" — that don't map to the specific feature's actual failure modes. The availability assistant tells a customer an item is "likely in stock" and the customer drives to the store and it isn't there. That specific promise/capability gap never appeared in the AI-generated audit

*Cost:* the mental-model audit is the foundation of the trust surface design. A generic audit produces a generic trust surface that misses the moments that matter

*Done right:* the mental-model audit is grounded in two sources the designer brings together: what this specific AI system actually does (from the technical spec, the model card, and conversations with engineering), and what this specific user segment actually assumes (from user research, support tickets, and prior usability findings). AI can structure the output as a gap table — "users assume X, system does Y, gap is Z" — but the content requires a human who knows both sides. The audit is reviewed by engineering for accuracy before the trust surface is designed

**9. SPEC.md written for human readers.**

*Wrongdoing:* Designer writes SPEC.md with prose descriptions instead of structured fields. "The confidence indicator should be prominent but not alarming." "The button should feel responsive." "The error state should reassure the user." These are intentions, not specifications

*Cost:* the AI coding agent (Cursor, Claude Code, CodeMie Claude) cannot parse intent from prose. "Prominent" maps to whatever default styling the agent was trained on — usually a large font size and primary brand color, which may be exactly wrong for a confidence indicator that should be subtle. The generated code doesn't match the design

*Done right:* SPEC.md is structured data. Every component entry has: exact design-system identifier, variant, design token references by token name (not hex value), state trigger conditions written as observable conditions (not prose descriptions), and the linked AI-AC ID. The description field is used for one thing: edge cases and constraints that don't fit a structured field. If an entry reads like a paragraph of intent, it's rewritten into fields. The AI coding agent reads structured fields; prose descriptions are interpreted or ignored

**10. AI risk register with no named owners.**

*Wrongdoing:* Designer produces an AI risk register for the Meridian availability assistant: risks like "model may surface biased stock availability," "low-confidence responses may erode trust," "HITL checkpoint may frustrate power users." Each risk has a mitigation. The owner column says "team" or "TBD." Nobody acts on mitigations. At launch, an edge case the register flagged — low-confidence responses with no confidence indicator — produces a surge in customer service contacts. The retrospective asks who was responsible for mitigating it. "The team" means nobody acted

*Cost:* a risk register where every risk is owned by "the team" is a documentation exercise, not a risk management tool. The mitigations don't happen

*Done right:* every row in the AI risk register has a single named role-owner — one person, not a team. The owner is the person who can be asked "is the mitigation done?" at project end. The top 3 risks by likelihood × impact are escalated to product and legal before launch, with a named escalation contact for each. The risk register is reviewed in the sprint before go-live; any risk without a completed mitigation and a named owner blocks the launch sign-off
> **L2 method of work:** These anti-patterns are documented in a team onboarding checklist, not a wiki page nobody reads. Each has a brief "how we catch it" column: component-name parity check in the PR review, mandatory AC-refinement gate before handoff, explicit synthetic-vs-real labelling rule in the research template, single-owner requirement in the risk-register template. New team members review the checklist in their first week. Code reviewers reference it during design review.
>
> **L3 method of work:** The high-frequency, automatable patterns are enforced by CI: a component-name parity check runs on every SPEC.md commit and fails if any component name doesn't exist in the Code Connect mapping; AC clauses without a measurable threshold block the PR; the risk register template enforces a non-empty owner field per row. The judgment-dependent patterns — mental-model audit quality, Promptframe completeness, Day 1 → Day 2 bridge decisions — are enforced through the peer-review gate, not through automation.

#### Human-Owned Decisions (non-negotiable)

Some design decisions don't delegate to AI — not at L3, not at Practitioner, not at any level. Recognise the list and protect it. When you see a teammate trying to AI-shortcut any of these, intervene.

**1. Brand judgment.** Whether the availability assistant should sound "calm and factual" or "reassuring" or "briskly helpful" is a brand decision, not a prompt optimisation. AI can help you write copy that fits a chosen voice; it cannot choose the voice for you.

**2. Accessibility from lived experience.** AI catches WCAG-mechanical issues (contrast ratios, ARIA labels, focus order). It does NOT catch experience-of-disability issues — does the screen-reader flow actually make sense to someone who relies on it? Does the cognitive load on a low-vision user under stress hold up? For those, you need real-user research with people who live the constraint.

**3. Ethical tradeoffs.** Whether to show a confident in-stock estimate that sends a customer driving to a store on stale data — or to nudge them toward a higher-margin store — is an ethical + commercial call. The AI can map the tradeoffs; humans choose which to take. Same for surveillance defaults, dark patterns, consent UX, vulnerable-user contexts.

**4. Controversial UX patterns.** Anything where the design might be perceived as manipulative or coercive (urgency timers, hidden costs, opt-out-by-default flows) needs human judgment about context and consent. Don't ask AI "is this a dark pattern?" — ask yourself.

**5. Strategic IA decisions.** How the availability assistant relates to the product page's overall information hierarchy — does it sit above price? compete with the "add to cart" call to action? — is a product-strategy decision that ripples across the whole UX. AI can produce IA proposals; the final structure is human-owned because the tradeoffs touch product strategy, not only craft.

**6. Sensitive copy.** Anything where the wrong word could harm a user (medical, financial, legal, mental-health adjacent) needs human composition + review. AI-drafted is fine; AI-final is not.

**7. Saying no.** When the PM / client / engineering lead pushes for an AI feature that fails the feasibility check — the decision to push back is yours. AI doesn't have a stake in the team's reputation; you do.

#### Real Delivery Examples to Reference

Concrete artefacts shipped inside this module — real outputs a specialist produces during the Deep kata series. These serve as calibration: if your version of these artefacts looks structurally different, review the kata and check the acceptance criteria.

- **Mental-model audit (`00-mental-model.md`)** — five gaps written as user sentences ("it said *in stock* so I assumed it was held for me"), ranked by user-disappointment impact, with the top 2 the trust surface must close marked. Lives in the Deep kata series, K 3.D.1.
- **Trust-artifact variations (`01-trust-artifacts.fig`)** — three strategy-distinct variations of confidence indicator, source/citation, and refusal state for the availability assistant. Annotated with when each variation is best. Lives in K 3.D.2.
- **HITL classification table (`02-hitl-flow.md`)** — every AI action classified as agent-led / confirm-then-act / human-only, with reversibility, logging, and one emitted `WHEN…THEN…` AI-AC per checkpoint. Lives in K 3.D.3.
- **Error state designs (`03-error-states.fig`)** — four failure-mode screens (model-wrong / model-slow / model-refusing / model-gibberish), each with copy naming the issue and offering a path, a next-step affordance, and a trigger annotation. Lives in K 3.D.4.
- **Trust/HITL prototype (`04-prototype.fig` or URL)** — a clickable flow stitching the happy path, the chosen trust artifact, one HITL checkpoint, and two error states into one click-path a stakeholder can feel. Lives in K 3.D.5.
- **Production SPEC.md slice (`04-spec-slice.md`)** — a production-grade component spec for one trust component (all states, token references, props, linked AI-AC, negative AC carried verbatim). This is the depth K 3.W.7 leaves to the specialist. Also lives in K 3.D.5.
- **AI risk register (`05-risk-register.xlsx`)** — ethical / usability / accessibility risks scored likelihood × impact, each with a mitigation, a single owner role, and the top 3 flagged for escalation to product/legal. Lives in K 3.D.6.

#### Key Messages / Ideas

These are the specialist takeaways — distinct from the Wide list. A designer who has read this section and done the Deep katas should be able to defend each one.

- **Trust fails at the gap between assumed and actual capability.** The mental-model audit is not a UX exercise — it's a liability mapping exercise. The sentence "it said *in stock* so I assumed it was held for me" is a churn event waiting to happen. Name it before a customer says it.
- **Three trust variations must differ in strategy, not styling.** Placement, prominence, and copy approach are three different strategies; colour palette is not. A confidence cue that only appears when confidence is *low* teaches the user a different mental model than one that is always-on — and both are valid, for different contexts.
- **Classifying everything as "confirm-then-act" defeats the AI.** The value of an agent is that it acts. Reserve confirmation for costly or irreversible actions and compensate agent-led actions with logging — that is the design of trust, not the removal of it.
- **Every AI error state needs a path, not an apology.** "Something went wrong" is a dead end. "We can't confirm stock at this store right now — call the store, or reserve where we *can* confirm" is a recoverable moment. The copy pattern: name the issue plainly → offer a next step → never use technical jargon.
- **The production SPEC.md slice is load-bearing, not decorative.** When the SPEC lists component states, token references, and the negative AC verbatim, the AI coding agent builds it once. When it doesn't, engineering iterates for a week. The trust surface is the most likely surface to be specced loosely — because it's the one that feels "soft."
- **An AI risk register with no named owner is a wish list.** "The team" owns nothing. Every ethical, usability, and accessibility risk must have a single role-owner who can be asked "is the mitigation done?" The top 3 escalate to product/legal — not to "the team," not to "everyone."

#### Outcomes

After this section, you can:

- Run the two-branch feasibility check on any AI-touched engagement and produce a Yes / Conditional / No verdict with an approved-tools list.
- Write Promptframes (Role / Context / Style / Scope / Constraints) for any design task you delegate to AI, and commit them to the project's prompt library.
- Generate visual assets and full-UI concepts with AI tools, and audit each output against brand / technical / accessibility / IP criteria before it enters production work.
- Extend any AI feature's user story with the six AI-specific AC layers (confidence / refusal / latency / disclosure / feedback / negative AC), each testable.
- Refine AC with design-specific details (component / variant / token / placement / visual gate) once the concept is chosen.
- Design the trust surface of an AI feature — mental-model audit, trust artifacts (confidence / citations / refusal), a human-in-the-loop flow, and the four error states — and emit a testable AC clause from each, and produce a 1-page AI risk register with a single owner per risk.
- Produce a handoff pack (CONTEXT.md + SPEC.md + tokens + asset refs) that an AI coding agent consumes without follow-up questions.
- Consume an existing Figma MCP + Code Connect + tokens pipeline to drive Day 2 production iteration via Claude Code / CodeMie Claude / Cursor.
- Run AI-accelerated heuristic evaluation and synthetic persona walkthroughs as cheap pre-validation — and recognise when a finding needs real-user follow-up instead.
- Recognise and intervene on the ten anti-patterns at depth in your own or others' work.
- Protect the seven human-owned decisions from AI-shortcutting on your engagements.
- Recognise the L3 → Practitioner / Tier 2 escalation boundary on each sub-skill — flag and brief instead of trying to own infrastructure-scale work from a single seat.

