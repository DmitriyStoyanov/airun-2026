# Stage 3 — Business Analysis
## AI-Native Elicitation, Requirements Engineering, and Spec

**Prerequisites:** 0.1 Introduction and Onboarding completed (tooling verified, running case committed to sandbox repo); 0.2 AI-Native SDLC Fundamentals completed; Stage 2 — Product Management module completed or concurrent.

**Total learner time:** ~14h actual (~45 min Wide Theory + ~420 min Deep Theory + ~120 min Wide Kata + ~300 min Deep Kata)
> Time budget note: Deep Theory exceeds the original 180 min cap. Intermediate layer (I.0–I.15) is mandatory (~180 min). Advanced (A.1–A.8) and Expert (E.1–E.7) are selective — complete the layer matching your maturity level. A learner doing Intermediate only hits ~8h total, within the 40h bootcamp budget.

**Carry-forward chain (bootcamp):** PDM Discovery Pack → **[BA]** → Spec Pack → Engineering
**Real-world note:** In live projects the BA works alongside or after the PDM, translating validated opportunities into executable specifications. In some configurations BA IS the PDM (BA-as-PO). In this bootcamp, the Discovery Pack from Stage 2 is the BA's primary input — treat every assumption in it as a hypothesis to verify before speccing, not a fact to document.

---

# MODULE OUTLINE

## THEORY WIDE (~45 min) — for everyone
1. What BA Does — ownership table, what BA doesn't do
2. How BA Work Changes at L3 — comparison table, what AI accelerates vs. what it doesn't replace
3. The Four Spec Risks — completeness/clarity/feasibility/traceability — what each means for every other role
4. Value Stream — what flows in and out, full source table
5. Project Configurations + BA Expanded Roles — 4 configs, BA as PO/Feature Owner/Data Analyst
6. Collaboration Interfaces — what to send by role, what to expect back
7. Anti-patterns — 7 most damaging

## THEORY DEEP (~420 min total) — for BA specialists
> Intermediate (I.0–I.15) is mandatory (~180 min). Advanced (A.1–A.8) and Expert (E.1–E.7) are selective by maturity level.

### Intermediate — AI-Accelerated BA Core Practice
- I.0 Foundations — L1/L2 vs. L3 BA, BABOK vs. AI-native mindset, 6 L3 principles
- I.1 BA tool stack at L3 (DIAL, ELITEA, CodeMie, Miro AI, Claude)
- I.2 AI-assisted elicitation — stakeholder prep, interview synthesis, workshop facilitation
- I.3 AI-powered user story and AC writing (INVEST + BDD + AI co-writing workflow)
- I.4 Current/future state analysis with AI (process gaps, transformation requirements)
- I.5 Business rules formalization and process modeling
- I.6 Requirements validation and verification (completeness, consistency, testability)
- I.7 Prioritization and backlog management — BA's role
- I.8 Requirements traceability — matrix, impact analysis, change management
- I.9 BA + PDM collaboration (co-discovery, handoff, join point, solo coverage)
- I.10 BA + Design collaboration (UX requirements, design handoff, AC for UX)
- I.11 BA + Engineering collaboration (backlog refinement, clarification, change control)
- I.12 BA + QA collaboration (test coverage, UAT preparation, defect triage)
- I.13 BA data literacy (KPI translation, metrics requirements, OKR connection)
- I.14 Requirements Decision Log (decision memory for BA)
- I.15 BA delivery rhythm and cadence (sprint participation, planning, refinement, release)

### Advanced — Validation, Strategy, and Complexity
- A.1 Synthetic requirements validation — AI stress-testing before Engineering
- A.2 Assumption mapping for requirements
- A.3 Non-functional requirements for AI features — non-deterministic behavior specs
- A.4 Requirements strategy under scope pressure — minimum viable spec, scope defense
- A.5 BA in consulting context — client-owned backlog, BA-as-PO reality, scope management
- A.6 Process redesign and transformation — requirements that change the process, not just specify it
- A.7 Stakeholder conflict and requirements negotiation
- A.8 Requirements for data and analytics products

### Expert — Building a BA AI Factory
- E.1 Requirements as a system (continuous spec, not phase events)
- E.2 Context architecture for BA artifacts (requirements context pack)
- E.3 AI-native spec patterns — writing specs for probabilistic systems
- E.4 Evaluator loops — BA defines eval criteria for AI features
- E.5 Killing stale requirements and spec debt management
- E.6 Building a BA AI factory (automated traceability, gap detection, living specs)
- E.7 BA in enterprise complexity (multi-program, governance, compliance)

## PRACTICE

### Wide Kata (~120 min) — for non-BAs
- Review a Discovery Pack from your role's perspective
- Identify requirements gaps and missing business rules
- Produce: BA Collaboration Contract (what you send, what you expect back, red flags)

### Deep Kata (~300 min) — for BA specialists
- Phase 1: Elicitation Planning + Stakeholder Mapping (45 min)
- Phase 2: AI-Assisted Elicitation + Synthesis (60 min)
- Phase 3: Requirements Writing + Business Rules (75 min)
- Phase 4: Validation + Traceability (60 min)
- Phase 5: Spec Pack Assembly (60 min)

## CARRY-FORWARD
Spec Pack → consumed by Stage 5 (Engineering)
Contains: User Stories + Acceptance Criteria (BDD) + Business Rules + Process Models + NFRs + Traceability Matrix + Requirements Decision Log
Format: markdown, committed to sandbox repo, same running case as onboarding.md

## ASSESSMENT
- 8 knowledge-check questions (spec risks, synthetic validation, traceability, BA-as-PO, NFRs for AI, consulting context, continuous spec, eval criteria)
- 3 self-reflection questions (current practice gaps, BA/PDM ownership confusion, where AI output misled you)

---

# 1 — THEORY

---

## BLOCK 1.1 — Theory: Wide
**For cross-functional audience (non-BAs)**
**Goal:** Know what BAs do in L3 AI delivery, what they produce, how to work with them, and what breaks when you don't.
**Time:** ~45 min

---

### 1.1.1 What BA Does

**BA** owns one question: are we building it completely and correctly? Requirements specification, business rules, edge cases, acceptance criteria, traceability. Carries an executable Spec Pack to Engineering.

| BA owns | BA does NOT own |
|---|---|
| Is the requirement complete and unambiguous? | Is this the right problem to solve? (PDM) |
| What exactly does the system do in every scenario? | Product strategy and roadmap |
| Business rules and decision logic | UI design |
| Edge cases, exceptions, integration behavior | Test execution |
| Traceability from business goal to spec | Code |
| Acceptance criteria — what "done" looks like | Project schedule |

The BA does not set strategy. The BA does not run user research (though they participate). The BA does not tell Engineering how to build it — only what the system must do and when it's done.

**The separation from PDM:** PDM validates the opportunity and defines the solution hypothesis. BA translates that hypothesis into a buildable, verifiable specification. The Discovery Pack from PDM is the BA's starting point — not a finished spec.

---

### 1.1.2 How BA Work Changes at L3

This table calibrates expectations. If you're used to traditional BAs, L3 behavior looks faster and less document-heavy — but it's not less rigorous. The rigor moved earlier.

| Dimension | L1/L2 | L3 |
|---|---|---|
| Requirements process | Phase-based: gather → document → sign-off → hand off | Continuous: living requirements evolve alongside design and code |
| User stories | Written manually from meeting notes, reviewed in sprint | Co-drafted with AI, iterated in real-time with team |
| Validation | Stakeholder sign-off as primary quality check | AI stress-testing + stakeholder confirmation + automated gap detection |
| Traceability | Static matrix updated at project milestones | Semi-automated, linked to living docs, updated on every change |
| Business rules discovery | Surfaced gradually, often too late | Proactively extracted from domain documents, validated before Engineering starts |
| Handoff to Engineering | Doc-heavy spec delivered at phase end | Living spec refined continuously — Engineering pulls, not BA pushes |
| Response to change | Change request process, often slow | BA assesses impact in minutes with AI, routes to scope control or update |

**What AI accelerates:** synthesis, story drafting, AC generation, gap detection, traceability updates, impact analysis.
**What AI does NOT replace:** stakeholder relationship management, political navigation, business context judgment, conflict resolution, sign-off accountability.

If your BA is "still writing specs" when Engineering is already in sprint — ask what's blocking the spec. The answer tells you whether the BA is doing real work or process theater.

---

### 1.1.3 The Four Spec Risks — Why Every Other Role Cares

Before anything enters Engineering, a BA must address four risks. These are not internal BA process steps. They are the four ways your work gets wasted or broken if BA skips them.

| Risk | Question | What it means for your role |
|---|---|---|
| **Completeness** | Are all requirements captured? | If missed: Engineering hits undocumented edge cases mid-sprint. QA finds gaps during testing, not planning. Scope creep appears as "surprise" requirements. |
| **Clarity** | Are requirements unambiguous and testable? | If missed: Engineers interpret the same story two different ways. Tests pass but behavior is wrong. Demo fails because "we had a different understanding." |
| **Feasibility** | Is what's specified actually buildable as written? | If missed: Architecture finds a constraint that makes the spec impossible. Engineering reworks a feature. Timeline collapses. Architect should catch this — BA should ask first. |
| **Traceability** | Can we prove the solution meets the business need? | If missed: Compliance fails audit. Stakeholders can't verify delivery. A requirement changes and nobody knows what else is affected. |

**What to do with this:** when a BA asks you for input during requirements — give it. Feasibility signal from Engineering, usability signal from Design, testability signal from QA — these cost nothing in requirements and cost sprints in development.

---

### 1.1.4 Value Stream — What Flows In and Out

```
PDM Discovery Pack
        ↓ (validated opportunity, problem statement, metrics, hypothesis)
      [BA]  ←── BA also works directly with stakeholders to fill gaps
        ↓ (Spec Pack: user stories, ACs, business rules, process models, NFRs)
     Design → Engineering → Quality
```

**What BA receives — and from whom:**

| Source | What BA extracts |
|---|---|
| PDM Discovery Pack | Problem statement, solution hypothesis, success metrics, design constraints |
| Client / business stakeholders | Business rules, domain knowledge, edge cases, process details |
| End users | Actual workflows, workarounds, pain points not in the brief |
| Engineering / Architecture | Technical constraints, integration limitations, non-negotiables |
| Design | UX requirements, interaction patterns, accessibility constraints |
| QA | Testability constraints, historical defect patterns, test data needs |
| SMEs | Domain-specific rules, regulatory requirements, professional norms |

**What BA produces:**
- User Stories (structured, INVEST-compliant, carrying business context)
- Acceptance Criteria (BDD format: Given/When/Then, covering happy path and edge cases)
- Business Rules catalog (decision tables, condition/action logic)
- Process models (current state, future state, gap analysis)
- Non-functional requirements (performance, security, reliability, compliance)
- Traceability matrix (business objective → requirement → story → test case)
- Requirements Decision Log (what was decided, why, by whom)

**If BA hands you a list of features without acceptance criteria — ask why.** Requirements analysis wasn't done.

---

### 1.1.5 Project Configurations + BA Expanded Roles

**BA/PDM split — know which configuration you're working in:**

| Config | Context | Risk |
|---|---|---|
| BA only | IT delivery, enterprise implementations, ERP rollouts | Discovery gap — BA must surface "are we solving the right problem?" even if it's not their job |
| PDM only | Product companies, startups | Spec completeness suffers — PDM covers BA with AI tools but misses edge cases and traceability |
| PDM + BA | Large enterprise, complex programs | Coordination risk — must agree on who owns the carry-forward artifact and where PDM ends |
| Neither | Dev-led, no named role | No one owns requirements completeness — Engineering makes decisions that should be BA's |

**The BA's expanded roles in L3 delivery:**

| Role | When | What changes |
|---|---|---|
| Feature Owner | Large product split by feature area | BA owns one feature end-to-end — requirements + delivery + metrics for that scope |
| Product Owner (Scrum) | BA acts as PO; no PDM on the team | BA manages backlog priority, not just spec completeness — requires PDM skills |
| Data Analyst | BA owns metrics and usage analysis | BA adds data requirements, dashboard specs, reporting requirements to the spec |

Expanded roles add accountability. They don't replace core BA work — they stack on top of it. A BA acting as PO needs to manage scope, priority, and stakeholder expectations, not just write stories.

---

### 1.1.6 Collaboration Interfaces — What to Give, What to Expect

| Role | What to give BA | What to expect back |
|---|---|---|
| **PDM** | Discovery Pack with validated opportunity, hypothesis, metrics, and design constraints | User stories, ACs, functional requirements — testable, traceable, complete |
| **Designer** | UX flows, interaction patterns, accessibility requirements, design system constraints | ACs that cover UX behavior; functional requirements that reflect design decisions |
| **Engineer** | Technical constraints, integration limitations, non-functional requirements from architecture | Clarified stories during development; impact analysis on change requests within 24h |
| **Architect** | Architecture decisions, integration landscape, technology constraints | NFRs aligned to architecture; feasibility flags before stories enter sprint |
| **QA** | Test coverage requirements, historical defect areas, test data needs | ACs in testable BDD format; business rules for test case design; UAT scripts |
| **Delivery Manager** | Sprint capacity, release constraints, project timeline | Story readiness status; requirements risk register; spec completion forecast |
| **Client / Business Stakeholder** | Domain knowledge, business rules, process details, edge cases | Structured requirements for review and sign-off; impact analysis when scope changes |

**The BA's quality gate:** a story that hasn't cleared BA review is not ready for sprint planning. If Engineering starts building on an unreviewed story, the BA lost scope control.

---

### 1.1.7 Anti-patterns — What Breaks Collaboration

| Anti-pattern | What it looks like | Why it damages delivery |
|---|---|---|
| Requirements as a deliverable, not a service | BA writes a document and disappears | Engineering interprets ambiguous requirements; defects discovered in testing instead of requirements |
| Spec theater | Heavy documentation with no validation | Stakeholders sign off on paper; reality is different. Engineering builds what BA wrote, not what business needed |
| BABOK process over delivery | BA follows phase gates when team is in sprints | Stories arrive late; Engineering idles; team works around BA instead of with them |
| Perfectionist paralysis | BA won't release a story until it's 100% complete | Sprint starts late; team writes their own requirements to move forward |
| PDM-BA handoff gap | BA waits for a finished Discovery Pack | BA starts spec work too late; no time for validation before Engineering |
| Missing engineering context | BA writes specs without technical input | Stories fail feasibility in sprint; rework adds sprint debt |
| Traceability as an afterthought | Requirements exist but aren't linked to objectives | Change impact invisible; compliance fails; "why did we build this?" question unanswerable |

---

## BLOCK 1.2 — Theory: Deep
**For BA specialists**
**Goal:** Master AI-accelerated BA practice across elicitation, specification, validation, collaboration, and delivery rhythm.

---

### Intermediate — AI-Accelerated BA Core Practice
**Mandatory ~180 min**

---

#### I.0 Foundations — L1/L2 vs. L3, BABOK vs. AI-Native, 6 L3 Principles

**The problem this solves:** most BAs entering L3 environments apply L1/L2 mental models to L3 tools. Result: AI accelerates the wrong things. The mental model must change before the tools become useful.

**Three maturity levels for BA practice:**

| Dimension | L1 (Traditional) | L2 (Agile-Adapted) | L3 (AI-Native) |
|---|---|---|---|
| Structure | BABOK phase gates | Sprint ceremonies, user stories | Continuous requirements, living context |
| AI role | None or spell-check | Templates, AC generation, ticket creation | Synthesis partner, stress-tester, gap detector |
| Primary artifact | Requirements document | Backlog of stories | Requirements context pack + living spec |
| Validation | Stakeholder sign-off | Sprint review | Synthetic pre-validation + stakeholder confirmation |
| Traceability | Static matrix at milestones | Implicit (linked tickets) | Semi-automated, always current |
| Response to change | Change request process | Backlog re-prioritization | Impact analysis in minutes, BA decides route |
| Business rules | Discovered gradually | Documented per story | Extracted proactively, catalogued, reusable |

**The mental model shift:** from "document what stakeholders said" to "maintain a single source of truth for executable behavior." The spec is not a deliverable you hand over. It's a shared context that Engineering, QA, and Design query continuously.

**Six L3 Principles for BA:**

1. **Requirements are hypotheses until validated** — not facts until proven wrong. Every requirement rests on assumptions. Surface them early.
2. **Speed comes from precision, not skipping steps** — an ambiguous story takes 3x longer in Engineering than a crisp one takes in requirements. Time invested in spec is time saved in rework.
3. **AI accelerates synthesis and drafting; BA validates and contextualizes** — AI generates plausible requirements, not correct ones. The BA's domain judgment is the quality layer.
4. **Every requirement needs an owner** — someone who can clarify, approve changes, and resolve conflicts. A requirement with no owner is a requirement that will be misinterpreted.
5. **Traceability is continuous, not a project-end checklist** — requirements not linked to business objectives at creation are never linked. The effort compounds.
6. **The spec serves Engineering, not the process** — if your spec isn't making it faster for Engineering to build the right thing, it's the wrong spec.

---

#### I.1 BA Tool Stack at L3

**The problem this solves:** BAs default to Word or Confluence and miss the productivity that AI tools enable. Wrong tool selection creates bottlenecks in spec production.

**EPAM primary tools:**

| Tool | Primary BA use cases | When to use |
|---|---|---|
| **EPAM DIAL** | General AI assistant — synthesis, drafting, analysis, gap detection | Daily work: drafting stories, generating ACs, analyzing requirements for completeness |
| **ELITEA** | Requirements documentation, user story management, AC generation in BDD, test case generation, Confluence integration | When you need structured requirements with direct Confluence/Jira output |
| **CodeMie** | Code understanding, Jira issue creation, reverse-engineering business rules from existing code, backlog management | When working with existing systems, legacy code, or automating Jira story creation |
| **Miro AI** | Process flow diagramming, workshop facilitation, visual requirements modeling | Workshops, current/future state maps, stakeholder alignment sessions |

**General AI tools:**

| Tool | BA use case |
|---|---|
| **Claude (Sonnet/Opus)** | Deep analysis of complex requirements, conflicting stakeholder positions, long-context synthesis |
| **ChatGPT/GPT-4** | Rapid drafting, iteration, general-purpose requirements work |
| **MS Copilot** | Office 365 integration — drafting in Word, Excel-based traceability matrices, PowerPoint for stakeholder presentations |
| **Perplexity** | Research — regulatory requirements, industry standards, domain knowledge gaps |

**Selection heuristic:**
- Need to draft a story fast? DIAL or Claude
- Need it in Jira with ACs? ELITEA or CodeMie
- Need to understand existing code for requirements? CodeMie
- Need to run a workshop with visual output? Miro AI
- Need to research a domain or regulation? Perplexity

**What AI tools can't do:** understand organizational politics, interpret unstated business context, make sign-off decisions, navigate stakeholder relationships.

---

#### I.2 AI-Assisted Elicitation — Prep, Synthesis, Facilitation

**The problem this solves:** elicitation sessions are expensive (stakeholder time, coordination, setup). Poor preparation produces raw data, not requirements. AI dramatically accelerates prep and post-session synthesis.

**Three phases where AI helps:**

**Before the session — preparation:**
- Stakeholder profiling: feed org chart + project scope → AI identifies likely stakeholders, their interests, and potential conflicts
- Question generation: describe the topic → AI generates a comprehensive interview guide tailored to stakeholder role
- Session agenda: describe objectives → AI drafts facilitation guide with timing

**Reusable prompt — interview guide generation:**
```
You are helping a Business Analyst prepare for a requirements elicitation session.
Context:
- Project: [project type and brief description]
- Session topic: [specific area, e.g. user registration flow / approval workflow]
- Stakeholder role: [e.g. Operations Manager, end user, IT sponsor]
- What we already know: [any existing requirements or context]
- Known gaps: [what we're trying to discover]

Generate:
1. A 10-question interview guide for this stakeholder, ordered from open to specific
2. 5 follow-up probes for answers that might be vague
3. 3 "what if" scenarios to surface edge cases
4. Warning flags: areas where this stakeholder's answers might conflict with [other role]
```

**During the session:**
- Use Otter.ai or MS Copilot for transcription
- Don't try to take notes and facilitate at the same time — let AI capture, BA focuses on listening and probing
- Flag key moments with a timestamp note ("requirement candidate") for post-processing

**After the session — synthesis:**
Feed transcript → AI extracts: requirements candidates, assumptions, open questions, stakeholder positions, potential conflicts.

**Reusable prompt — elicitation synthesis:**
```
Below is a transcript from a requirements elicitation session with [stakeholder role].
Project context: [brief description]

From this transcript, extract:
1. Explicit requirements (numbered list, "The system shall..." format)
2. Implicit requirements (things stated as assumed, not explicit)
3. Business rules mentioned (decision logic, conditions, exceptions)
4. Open questions requiring follow-up
5. Assumptions made by the stakeholder
6. Potential conflicts with [other stakeholder/requirement area]

Flag anything ambiguous or contradictory. Do not invent requirements not in the transcript.

[TRANSCRIPT]
```

**What BA must own:** final judgment on which extracted items are real requirements vs. preferences; stakeholder relationship; conflict resolution; follow-up scheduling.

**Anti-patterns:**
- Running sessions without an objective — "let's see what comes up" produces unusable output
- Trusting AI synthesis without reading the full transcript — AI misses tone, hesitation, political subtext
- Over-documenting everything in the session — synthesis later is faster than capturing every word live

---

#### I.3 AI-Powered User Story and Acceptance Criteria Writing

**The problem this solves:** poorly written stories are the single largest source of sprint rework. Most BAs write stories that pass review but fail in Engineering. AI accelerates story writing and improves structure — but BA must validate the output.

**The INVEST criteria — use as a quality gate, not a template:**

| Criterion | What it means | Common failure |
|---|---|---|
| **Independent** | Can be delivered without depending on another story | Story chains that must be done in sequence but aren't labeled as such |
| **Negotiable** | Scope can be adjusted in conversation with PDM | Stories written as locked specs with no flexibility |
| **Valuable** | Clear business value — "so that..." clause is real | "As a user I want to see a list so that I can see a list" |
| **Estimable** | Engineering can estimate effort | Too vague ("improve performance") or too large ("rebuild the module") |
| **Small** | Can be completed in one sprint | Multi-week stories that hide complexity |
| **Testable** | ACs define pass/fail unambiguously | "The system should be user-friendly" |

**BDD format for acceptance criteria:**
```
Given [precondition — what state the system/user is in]
When [action — what the user or system does]
Then [expected outcome — what happens as a result]
And [additional outcome if needed]
```

Every story needs: at least one happy-path AC, at least one edge case AC, at least one negative AC (what happens when input is wrong or precondition fails).

**AI co-writing workflow:**
1. BA writes a rough story in plain language (1-2 sentences)
2. Feed to AI with context prompt → AI generates structured story + 5-8 ACs
3. BA reviews: adds missing edge cases, removes ACs that are implementation details (not behavior), adds domain-specific rules AI missed
4. Send to Engineer for feasibility check before committing to sprint

**Reusable prompt — story + AC generation:**
```
You are helping a Business Analyst write a user story and acceptance criteria.
Project context: [brief description]
Domain: [e.g. healthcare, e-commerce, finance]
Existing requirements context: [any relevant constraints or related stories]

Rough story: [BA's draft in plain language]

Generate:
1. A properly formatted user story: "As a [role], I want [action] so that [value]"
2. 6-8 acceptance criteria in Given/When/Then BDD format covering:
   - The main happy path
   - At least 2 edge cases
   - At least 1 error/negative case
   - Any data validation rules
3. A list of business rules this story implies (to be confirmed with stakeholder)
4. Open questions that need BA to resolve before this story is sprint-ready

Do not add requirements not implied by the rough story. Flag assumptions explicitly.
```

**What AI gets wrong consistently:** business rules specific to the domain that weren't in the context, political constraints ("the client won't accept X"), implicit rules from organizational culture, edge cases that require domain expertise.

**Anti-patterns:**
- Using AI-generated ACs without domain review — they'll be structurally correct but contextually wrong
- Writing ACs that test implementation instead of behavior ("Given the API is called with POST")
- Missing the negative path — most defects happen in error handling, not the happy path
- Stories written so large that AC count exceeds 15 — split the story

---

#### I.4 Current/Future State Analysis with AI

**The problem this solves:** BA can't specify the future state without understanding the current state. Manual current state documentation is slow and often incomplete. AI accelerates mapping and gap analysis.

**Three layers of current state analysis:**

1. **Process layer** — how work flows today (BPMN-style mapping)
2. **System layer** — what systems support the process and how
3. **Data layer** — what data exists, where it lives, how it flows

**AI-assisted current state mapping:**
- Feed existing documentation (process docs, SOPs, system manuals) → AI extracts process steps, decision points, actors
- Feed interview transcripts → AI identifies process variations ("some users do it this way, others do it that way")
- Gap: AI misses undocumented workarounds — always supplement with observation or direct user questions

**Reusable prompt — current state process extraction:**
```
Below is documentation describing [process name] at [organization/system].
Extract:
1. Process actors (who does what)
2. Main process steps in sequence
3. Decision points (where the process branches)
4. Handoffs between actors
5. Known pain points or exceptions mentioned
6. Systems or tools referenced at each step
7. Data inputs and outputs per step

Format as a numbered process flow. Flag anything contradictory or unclear.

[DOCUMENTATION]
```

**Future state definition:** BA's job is not to design the future state — that's PDM + Design. BA's job is to specify the future state in enough detail that Engineering can build it. The future state comes from the Discovery Pack; BA translates it into actionable requirements.

**Gap analysis:** current state → future state → gap = requirements. AI can systematically compare the two and generate a requirements list from the delta.

**Anti-patterns:**
- Skipping current state documentation because "everyone knows how it works" — undocumented processes produce undocumented requirements
- Documenting current state as the future state — just writing down what exists isn't requirements analysis
- Gap analysis without prioritization — not every gap is a requirement; some are out of scope

---

#### I.5 Business Rules Formalization and Process Modeling

**The problem this solves:** business rules live in people's heads, legacy systems, and unstated assumptions. When Engineering doesn't have explicit rules, they make them up. Wrong business rules = defects that look like requirements gaps.

**Business rule types:**

| Type | Example | Format |
|---|---|---|
| Constraint | "A user cannot submit a form if balance is below $0" | Condition + prohibition |
| Computation | "Discount = 15% if order > $500 and customer tier = Gold" | Formula or decision table |
| Process flow | "If applicant age < 18, route to guardian approval workflow" | Condition + action |
| Data validation | "Phone number must be 10 digits, numeric only" | Format rule |
| Authorization | "Only Finance role can approve expenses > $10,000" | Role + threshold |

**Decision tables** are the most effective format for complex rules with multiple conditions. They force completeness — every combination of conditions must have a defined outcome.

**AI-assisted business rule extraction:**
```
You are helping a Business Analyst extract and formalize business rules.
Context: [process or feature area]
Source: [interview transcript / process document / legacy system description]

From the source below, extract all implied and explicit business rules.
For each rule:
1. State the rule in plain language
2. Identify the rule type (constraint / computation / process flow / validation / authorization)
3. Flag any conditions that are ambiguous or unstated
4. Identify where this rule might conflict with other known rules: [list known rules if any]

Format as a numbered catalog. Do not invent rules not present in the source.

[SOURCE TEXT]
```

**Process modeling:** BA doesn't need to be a BPMN expert, but must produce process models clear enough for Engineering to understand the flow. Miro AI + DIAL can generate initial diagrams from text descriptions — BA refines them.

**Anti-patterns:**
- Business rules buried in story descriptions instead of catalogued separately — causes duplication and inconsistency
- Relying on Engineering to interpret business rules from vague AC — they'll always interpret the easy path
- Rules that depend on other rules not explicitly linked — creates hidden dependencies

---

#### I.6 Requirements Validation and Verification

**The problem this solves:** requirements that survive stakeholder sign-off but fail in Engineering or QA. Validation checks correctness (did we capture the right thing?). Verification checks quality (is it well-formed?).

**Quality dimensions — check every requirement against these:**

| Dimension | Question | Common failure |
|---|---|---|
| **Complete** | Does this cover all scenarios and edge cases? | Happy path only, no error handling |
| **Consistent** | Does this contradict another requirement? | Two stories with conflicting business rules |
| **Unambiguous** | Does every reader interpret this the same way? | "The system should be fast" / "as soon as possible" |
| **Testable** | Can QA write a test that passes or fails? | "User-friendly interface" |
| **Traceable** | Does this link to a business objective? | Requirements that exist for no stated reason |
| **Feasible** | Has Engineering confirmed this is buildable? | Specs that assume capabilities the system doesn't have |

**AI-assisted quality check:**
```
Review the following requirements for quality. For each requirement, score it on:
- Completeness (1-3: missing scenarios / partial / complete)
- Clarity (1-3: ambiguous / partially clear / unambiguous)
- Testability (1-3: untestable / partially testable / clearly testable)
- Traceability (1-3: no link / implicit link / explicit link to objective)

For any requirement scoring below 3, provide a specific correction or the question that needs to be answered.

Requirements:
[LIST OF REQUIREMENTS]
```

**Stakeholder validation vs. AI validation:** AI checks structure and consistency. Stakeholder validation checks correctness — does this reflect what was actually intended? Both are necessary. Neither is sufficient alone.

**Anti-patterns:**
- Treating stakeholder approval as a quality gate — stakeholders approve what they understand, not what's complete
- Running AI validation as the final check — AI validates form, not business truth
- Validating in isolation — requirements need cross-role review (Engineer checks feasibility, QA checks testability)

---

#### I.7 Prioritization and Backlog Management — BA's Role

**The problem this solves:** BAs who don't understand prioritization produce equal-weight stories, leaving PDM and Engineering to decide what to build first. BA's role in prioritization is readiness-gating, not strategy.

**BA's prioritization lens is readiness, not value:**
- PDM decides priority by business value
- BA decides readiness — which stories are well-enough defined to enter a sprint
- A high-priority story that isn't ready should not enter sprint. BA owns the gate.

**Definition of Ready checklist (BA's gate):**
- [ ] Story has a clear "so that" clause (value is stated)
- [ ] All ACs are in BDD format and cover happy path + edge cases
- [ ] Business rules referenced in ACs are catalogued
- [ ] Dependencies on other stories are documented
- [ ] NFRs referenced (performance, security, accessibility if applicable)
- [ ] No open questions marked critical
- [ ] Engineering has confirmed feasibility (or the story is exploratory by design)

**MoSCoW for BA — applied to spec completeness, not feature priority:**
- **Must:** requirements without which the feature is unusable or fails compliance
- **Should:** requirements that complete the feature for the primary use case
- **Could:** edge cases that improve quality but aren't blockers
- **Won't (this sprint):** explicitly deferred — documented so they don't become surprises

**Reusable prompt — backlog readiness review:**
```
Review the following user stories for sprint readiness.
Project context: [brief description]
Sprint goal: [what this sprint is trying to deliver]

For each story, assess:
1. Is the value statement clear and real?
2. Are ACs testable (Given/When/Then format)?
3. Are there obvious missing edge cases?
4. Are dependencies documented?
5. Readiness rating: Ready / Needs AC work / Needs stakeholder input / Not ready

Stories:
[LIST OF STORIES]
```

**Anti-patterns:**
- BA approving stories for sprint to avoid conflict — creates sprint surprises and Engineering frustration
- Treating all stories as equal priority — forces Engineering to make scope decisions they shouldn't
- Refining stories during sprint when they should have been refined before — disrupts Engineering focus

---

#### I.8 Requirements Traceability — Matrix, Impact Analysis, Change Management

**The problem this solves:** when requirements change (and they always do), teams without traceability don't know what breaks. Compliance audits fail. Scope creep is invisible. Traceability is the BA's tool for managing change safely.

**Traceability chain:**
```
Business Objective → Feature → User Story → Acceptance Criteria → Test Case
```

Every link in the chain must be explicit. A test case that can't be traced to a business objective is either testing the wrong thing or revealing an undocumented requirement.

**Minimum viable traceability matrix structure:**

| Business Objective | Feature | Story ID | AC count | Test Cases | Status |
|---|---|---|---|---|---|
| Reduce approval time by 40% | Automated approval routing | US-042 | 6 | TC-087, TC-088 | In Dev |

**AI-assisted impact analysis — when a requirement changes:**
```
A requirement has changed. Analyze the impact.

Changed requirement: [old text → new text]
Reason for change: [stakeholder request / technical constraint / scope refinement]

Given this change, identify:
1. User stories directly affected (by ID): [list]
2. Acceptance criteria that must be rewritten
3. Business rules affected
4. Test cases that must be updated
5. Other requirements that might now conflict
6. Downstream artifacts affected (designs, architecture decisions, data models)

Source material:
[REQUIREMENTS CATALOG / STORY LIST]
```

**Change control — BA's role:**
- Changes during Discovery/Requirements phase: update the spec, no formal process needed
- Changes after story enters sprint: impact analysis → PDM decision (scope this sprint vs. defer vs. create new story)
- Changes after feature ships: change request with full impact analysis, PDM prioritization

**Anti-patterns:**
- Traceability as a compliance artifact instead of a working tool — static matrices nobody consults
- Accepting scope changes without impact analysis — "yes, we can add that" without knowing what it breaks
- Not logging rejected requirements — "why don't we have X?" question becomes unanswerable

---

#### I.9 BA + PDM Collaboration

**The problem this solves:** BA and PDM working in silos produces a Discovery Pack that's too vague to spec and a Spec that drifts from the validated opportunity. The join point is where most value is created or destroyed.

**The collaboration model:**

| Phase | PDM owns | BA contributes | BA owns | PDM contributes |
|---|---|---|---|---|
| Discovery | Problem framing, opportunity, hypothesis | Domain constraints, feasibility signals, business rules discovered | — | — |
| Solution definition | What to build and why | What's buildable, edge cases, rule extraction | Requirements completeness | Success metric clarity |
| Spec writing | — | Review for strategic alignment | User stories, ACs, business rules | Clarification of intent |
| Delivery | — | — | Requirements clarification during build | Feature scope decisions |

**The join point:** PDM delivers a validated Discovery Pack → BA reviews it for specability. Questions BA asks at the join point:
- Which user segments does this story apply to? (may require separate stories per segment)
- What are the failure modes? (what happens when the user does X wrong?)
- What are the business rules governing this behavior? (who decides, what thresholds, what exceptions?)
- What are the performance expectations? (the NFR conversation PDM often skips)

**When there's no PDM:** BA must cover the "right problem?" question before speccing. Don't write requirements for a solution that hasn't been validated. Surface the question explicitly to the client or delivery manager.

**Reusable prompt — Discovery Pack review for specability:**
```
Review the following Discovery Pack from a Business Analysis perspective.
Identify:
1. Opportunities that are clear enough to spec immediately
2. Opportunities that need clarification before spec work can begin (list the specific questions)
3. Missing information: business rules not addressed, edge cases not considered, NFRs not mentioned
4. Conflicts between stated opportunities and known technical or domain constraints: [add context]
5. Assumptions that must be validated before Engineering starts

[DISCOVERY PACK TEXT]
```

**Anti-patterns:**
- BA waits for a "finished" Discovery Pack — there's no such thing; BA should engage during discovery
- PDM writes user stories instead of BA — PDM is optimizing for value, not completeness; stories drift
- BA specs what PDM wrote without questioning — BA must push back on incomplete opportunities
- No explicit handoff meeting — assumptions accumulate

---

#### I.10 BA + Design Collaboration

**The problem this solves:** Design and BA often work in parallel with no coordination. Result: Design produces wireframes with implied requirements BA didn't write; BA writes functional requirements Design never read. Engineering gets contradictory inputs.

**What BA specifies, what Design specifies:**

| BA specifies | Design specifies |
|---|---|
| What the system does functionally | How the UI looks and behaves visually |
| Business rules governing the UI (when button is disabled, what validation triggers) | Layout, color, typography, interaction patterns |
| ACs that define correct functional behavior | Usability standards, accessibility, design system adherence |
| Data fields, validations, labels (functional names) | Label copy, microcopy, error message wording |
| State machine (all states a UI element can be in) | Visual treatment of each state |

**The overlap zone:** error messages, empty states, loading states, and edge cases. BA defines the conditions that trigger them. Design defines how they look. Both need to agree they exist.

**Collaboration touchpoints:**
- **Before Design starts:** BA shares functional requirements and business rules so Design isn't inventing behavior
- **During Design:** BA reviews wireframes/prototypes for functional completeness — do all required states exist?
- **After Design:** BA updates ACs to reflect Design decisions (button placement changes what "click" means in the AC)

**Reusable prompt — wireframe review for functional completeness:**
```
Review the following wireframe description/prototype for functional completeness.
Context: [feature/flow being designed]
Known business rules: [list key rules]
Required user states: [e.g. logged in / guest / admin]

Check for:
1. Missing UI states (loading, empty, error, disabled, success)
2. Business rules not reflected in the design (what triggers should be visible)
3. Edge cases not designed for
4. Data displayed without validation rules specified
5. Navigation paths not covered
6. Accessibility considerations missed

[WIREFRAME DESCRIPTION OR SCREENSHOT]
```

**Anti-patterns:**
- BA not involved in Design review — Design makes functional decisions without BA; ACs become wrong
- Design handed off without functional review — Engineering implements Design literally, ignoring business rules
- ACs written before Design is available — must be updated after; if not, they conflict with Design
- "The design is the spec" — Design documents appearance, not behavior

---

#### I.11 BA + Engineering Collaboration

**The problem this solves:** Engineering's biggest complaint about BAs is ambiguous requirements. BA's biggest complaint about Engineering is building something different from what was specified. Both are caused by the same thing: unclear handoffs and no feedback loop.

**The three core collaboration moments:**

**1. Backlog refinement (BA's primary delivery event):**
- BA walks the team through upcoming stories
- Engineers ask feasibility questions — BA captures and resolves or escalates
- Goal: every story entering next sprint is understood by the team that will build it
- BA owns: story clarity, AC completeness
- Engineer owns: effort estimate, technical approach

**2. Clarification during sprint:**
- Engineers will always find something the BA didn't specify
- BA must be available for same-day clarification — not next sprint
- Clarification → immediate update to the story (not verbal; written)
- Rule: if it needed clarification, the AC was insufficient — fix it for future stories

**3. Change requests during development:**
- Scope creep often arrives as "just a small clarification"
- BA's gate: is this a clarification of what was already in scope, or a new requirement?
- New requirement → PDM decision before BA specs it
- BA documents the decision — rejection is as important to log as acceptance

**Reusable prompt — clarification handling:**
```
A developer has asked the following clarification question about a user story:
Story: [story text and ACs]
Developer question: [question]

Analyze:
1. Is this a clarification of existing scope or a new requirement?
2. If clarification: suggest the precise AC addition/update that answers the question
3. If new requirement: identify which business rule or stakeholder decision is needed to resolve it
4. What is the risk if Engineering proceeds without this clarification?
```

**Anti-patterns:**
- BA not available during sprint — Engineers make requirement decisions themselves
- Verbal clarifications not written down — the same question asked again next sprint
- "Just add it to the story" without impact analysis — scope creep disguised as clarification
- BA re-writing stories mid-sprint without communication — Engineering doesn't know the spec changed

---

#### I.12 BA + QA Collaboration

**The problem this solves:** QA finds requirements gaps during testing that BA should have closed during specification. Every defect logged as "unexpected behavior" is a missing or ambiguous AC.

**How BA enables QA:**
- BDD-format ACs are directly convertible to test cases — QA shouldn't need to interpret them
- Business rules catalog lets QA build test matrices systematically
- UAT scripts are BA's responsibility, not QA's — business users need business language, not technical test steps

**Coverage check — BA reviews test plan against requirements:**
```
Compare the following test cases against the requirements and identify:
1. Requirements with no test coverage
2. ACs not represented in any test case
3. Business rules not validated by any test
4. Edge cases in the requirements not reflected in testing
5. Test cases that don't trace to any requirement (may indicate undocumented requirements)

Requirements: [list]
Test cases: [list]
```

**UAT preparation:**
- BA defines UAT scope (which stories, which business scenarios)
- BA writes UAT scripts in business language: "Log in as a Finance manager. Navigate to approval queue. Find an expense submitted by [test user]. Approve it. Verify the status changes to Approved and the submitter receives a notification."
- BA coordinates UAT stakeholders and resolves defects vs. change requests during UAT

**Defect triage — BA's classification role:**
| Defect classification | What it means | BA action |
|---|---|---|
| True defect | System doesn't meet AC | Accept defect, priority to fix |
| Missing requirement | Behavior correct but AC didn't cover this case | Add AC, assess priority |
| Change request | New behavior not in original scope | Route to PDM for prioritization |
| Data issue | Test data problem, not a system problem | Fix test data, retest |
| Training issue | User error, not a system error | Document in user guide |

**Anti-patterns:**
- QA not involved in requirements review — testability problems discovered in test phase, not spec phase
- BA-written UAT scripts that are technical, not business-language — business users can't execute them
- "Works as designed" without investigating if the design was wrong — defects closed on technicality
- BA unavailable during testing — engineers and QA make requirements decisions

---

#### I.13 BA Data Literacy

**The problem this solves:** requirements that don't specify measurable outcomes can't be validated. BAs who don't understand metrics write ACs that pass functionally but fail business validation. "The system should show a dashboard" is not a requirement.

**Three data skill areas for BA:**

**1. Translating OKRs to measurable ACs:**
OKR: "Increase user activation rate by 20%"
→ BA must ask: what system behavior affects activation? What event marks "activated"?
→ Requirement: "The system shall send a welcome email within 5 minutes of account verification. The email shall link to the first-run tutorial. Completion of the tutorial is logged as the activation event."
→ AC: "Given a user has verified their email, when 5 minutes have passed, then the user receives a welcome email containing a link to the tutorial."

**2. KPI requirements — converting vague performance into testable specs:**
| Vague requirement | Testable requirement |
|---|---|
| "The system should be fast" | "Page load time under 2 seconds at 95th percentile under 1,000 concurrent users" |
| "Reports should be accurate" | "Report totals must match source data within ±0.01% margin" |
| "The system should scale" | "System must handle 10,000 concurrent users with <5% error rate" |

**3. Analytics and reporting requirements:**
- What questions must the system answer? (not "what dashboards do we need?")
- Data sources: which systems feed the analytics? At what frequency?
- Data freshness: how current must the data be? (real-time / hourly / daily)
- Data quality: what validation must pass before data is displayed?
- Access: who sees what? Row-level security requirements?

**Reusable prompt — metric to AC translation:**
```
A product success metric is: [metric statement]
The feature being built: [feature description]

Generate:
1. The system events that contribute to or measure this metric
2. Data capture requirements (what must be logged, when, with what attributes)
3. Acceptance criteria that validate the metric can be measured
4. NFRs related to data freshness and accuracy
5. Questions that need PDM to clarify before the requirements are complete
```

**Anti-patterns:**
- Requirements without measurable outcomes — "the system should improve user experience" can never be tested
- Specifying reports without defining data sources — Engineering builds a report with no data to populate it
- Data requirements as afterthought — "oh, we also need to track X" discovered after Engineering built the feature without logging it

---

#### I.14 Requirements Decision Log

**The problem this solves:** requirements decisions get made in conversations, Slack threads, and sprint demos — and then forgotten. When the same question comes up 3 months later, nobody knows why the requirement was written the way it was. Rework follows.

**What belongs in the Requirements Decision Log:**

Every decision that isn't obvious from the requirement itself. If someone reading the spec 6 months from now would ask "why does it work this way?" — it belongs in the log.

**Decision log entry structure:**

| Field | Content |
|---|---|
| Decision ID | DEC-[number] |
| Date | Date decided |
| Requirement | Which requirement or story this applies to |
| Question / Issue | What was uncertain or contested |
| Decision | What was decided |
| Rationale | Why — the specific reason, not "stakeholders agreed" |
| Alternatives rejected | What else was considered and why rejected |
| Owner | Who made the decision (can be overruled by whom?) |
| Expiry condition | When this decision should be revisited |

**AI assistance for the Decision Log:**
```
Based on this requirements discussion, extract all decision points.
For each decision:
1. What was the question?
2. What was decided?
3. What rationale was given?
4. What alternatives were mentioned but rejected?
5. Who decided?

Format as Decision Log entries.

[DISCUSSION TRANSCRIPT / EMAIL THREAD / SLACK EXPORT]
```

**What the Decision Log enables:**
- New team member onboarding: "read the Decision Log for context on why requirements are written this way"
- Change requests: "this request conflicts with DEC-014 — here's why we decided against it originally"
- Audit: traceable record of why the system does what it does
- Post-mortem: "we should have logged DEC-008 as reversible — it cost us 3 sprints to undo"

**Anti-patterns:**
- Decision Log maintained only by BA — it should be shared and queried by the whole team
- Logging decisions without rationale — "we decided X" is useless without "because Y"
- Not logging rejected alternatives — the same bad idea will be proposed again in 3 months
- Log as a compliance artifact nobody reads — integrate it into onboarding and change request workflows

---

#### I.15 BA Delivery Rhythm and Cadence

**The problem this solves:** BAs who don't participate in sprint ceremonies get bypassed. Engineers go directly to stakeholders for requirements. BAs become document producers instead of delivery partners.

**What BA does in each ceremony:**

| Ceremony | BA's role | What BA must deliver |
|---|---|---|
| Sprint Planning | Gate-keep story readiness — nothing enters sprint without BA sign-off | Confirm all planned stories meet Definition of Ready |
| Backlog Refinement | Primary BA delivery event — walk team through upcoming stories | Stories reviewed, ACs confirmed, dependencies documented |
| Sprint Review / Demo | Validate delivered features against ACs — BA gives go/no-go on business behavior | List of what meets AC vs. what doesn't — not just pass/fail |
| Retrospective | Surface requirements-related impediments | Specific examples of where spec quality caused sprint problems |
| Sprint | Available for same-day clarification | Written updates to stories when clarifications arise |

**Quarterly and release cadence:**

| Event | BA's contribution |
|---|---|
| Quarterly planning | Requirements backlog health — what's ready vs. needs work |
| Release planning | Requirements coverage check — is every planned feature fully specced? |
| Release go/no-go | BA's checklist: all ACs verified, all open requirements resolved, Decision Log current |
| Post-release | Update Requirements Decision Log with production learnings |

**The BA's weekly rhythm (L3 practice):**
- Monday: review sprint backlog, flag stories that lost readiness (ACs outdated, dependencies changed)
- Tuesday-Wednesday: refinement and clarification — write new stories, update ACs from sprint learnings
- Thursday: cross-team collaboration — sync with Design on upcoming features, sync with QA on test coverage
- Friday: requirements backlog hygiene — archive resolved items, flag items at risk, update traceability

**Anti-patterns:**
- BA not in sprint planning — stories enter sprint without readiness gate
- BA only in refinement, not in demo/review — can't validate delivery against requirements
- BA responds to clarification questions next sprint — Engineering proceeds with wrong interpretation

---

### Advanced — Validation, Strategy, and Complexity
**Selective ~90 min**

---

#### A.1 Synthetic Requirements Validation — AI Stress-Testing Before Engineering

**The problem this solves:** requirements that look complete to the BA and stakeholders but break under load, edge cases, or adversarial use. Traditional validation is slow (stakeholder sessions) and expensive (Engineering spikes). Synthetic validation runs in minutes and catches 60-70% of spec gaps.

**What synthetic validation is:** using AI as a skeptical adversarial reviewer — asking "how does this break?" before Engineering does.

**Three synthetic validation passes:**

**Pass 1 — Completeness stress test:**
```
You are a senior QA engineer reviewing requirements before Engineering starts.
Be adversarial — your goal is to find every gap.

For each requirement below, identify:
1. Scenarios not covered by the ACs
2. Edge cases the ACs ignore
3. Business rules that should exist but aren't stated
4. States the system can be in that no AC addresses
5. User behavior the spec assumes won't happen (but will)

Requirements:
[LIST OF REQUIREMENTS AND ACS]
```

**Pass 2 — Consistency check:**
```
Review the following requirements set for internal consistency.
Identify:
1. Requirements that contradict each other
2. Business rules that produce conflicting outcomes in the same scenario
3. ACs that would require the same state to be two things simultaneously
4. Requirements that assume a capability not established elsewhere

[REQUIREMENTS CATALOG]
```

**Pass 3 — Adversarial user simulation:**
```
You are a user trying to break this feature or exploit edge cases.
Feature: [description]
ACs: [list]
Business rules: [list]

What would you try that:
1. The requirements don't explicitly forbid
2. Falls between two ACs in an undefined state
3. Exploits a business rule to achieve an unintended outcome
4. Causes the system to reach an undefined state

For each finding, suggest the AC or business rule that should cover it.
```

**What synthetic validation doesn't catch:** domain-specific correctness (AI doesn't know your regulatory environment), stakeholder political context (some requirements are "correct" because of power dynamics), performance under real system conditions.

---

#### A.2 Assumption Mapping for Requirements

**The problem this solves:** every requirement rests on assumptions. Unvalidated assumptions cause sprint-level rework when they turn out to be wrong. The higher the assumption's impact, the earlier it must be validated.

**Assumption extraction:**
```
For each of the following requirements, extract every assumption the requirement makes.
Categorize by:
- Type: about user behavior / about system capability / about data / about business process / about external systems
- Impact if wrong (High/Medium/Low)
- Validateability: can be validated by BA now / requires Engineering spike / requires user test

Requirements: [LIST]
```

**Assumption prioritization matrix:**

| Impact if wrong | Can validate now | Priority |
|---|---|---|
| High | Yes | Validate before sprint |
| High | No | Flag as risk; Engineering spike in Sprint 1 |
| Medium | Yes | Validate during refinement |
| Medium | No | Document as assumption; revisit at mid-sprint |
| Low | Either | Document and monitor |

**What to do with high-impact assumptions:** don't spec around them. Call them out. Take them to PDM. If they can't be validated before Engineering starts, make the assumption explicit in the story: "This story assumes [X]. If X is false, the behavior in [scenario] is undefined."

**Anti-patterns:**
- Treating assumptions as facts in requirements — "the user will always be logged in when they reach this page" as an AC precondition when it hasn't been validated
- Not surfacing assumptions to PDM — PDM thinks the spec is clean; BA knows it has holes
- Assumption register as a document nobody reads — integrate assumptions into story descriptions and AC preconditions

---

#### A.3 Non-Functional Requirements for AI Features

**The problem this solves:** AI features are probabilistic. They don't have deterministic pass/fail behavior. Traditional ACs ("Given input X, Then output Y") don't work. BAs who write AI feature specs the same way they write CRUD feature specs create untestable, unverifiable requirements.

**The core problem with AI NFRs:** you can't test for a specific output. You test for output distributions, quality ranges, and failure modes.

**Writing NFRs for AI features — by category:**

**Accuracy requirements:**
```
The [AI feature] shall achieve [metric] of ≥ [threshold] when evaluated against [test set].
Example: "The sentiment classifier shall achieve precision ≥ 0.85 and recall ≥ 0.80 on the production validation set."
```

**Latency requirements:**
```
The [AI feature] shall return results within [time] at the [percentile] for [load condition].
Example: "The recommendation engine shall respond within 300ms at P95 under 1,000 concurrent requests."
```

**Degradation behavior (what happens when confidence is low?):**
```
When [AI feature] confidence score is below [threshold], the system shall [fallback behavior].
Example: "When the document classifier confidence is below 0.7, the document shall be routed to human review queue."
```

**Transparency requirements:**
```
The [AI feature] shall provide [type of explanation] for [user role] to enable [action].
Example: "The loan risk model shall display the top 3 contributing factors to the risk score to the loan officer."
```

**Monitoring requirements (BA specifies, Engineering builds):**
- Model drift detection: when does performance degradation trigger an alert?
- Input distribution monitoring: alert when inputs deviate significantly from training distribution
- Output monitoring: alert when output distribution shifts beyond acceptable bounds

**Anti-patterns:**
- ACs that assert exact AI outputs — "Given document X, the classifier shall return label 'Invoice'" — true for one document, meaningless as a spec
- No degradation path — spec only covers happy path; AI failure mode is unspecified
- NFRs without baselines — "the model shall be accurate" with no metric or threshold

---

#### A.4 Requirements Strategy Under Scope Pressure

**The problem this solves:** clients, PDMs, and sponsors push for more scope, faster delivery. BAs who can't hold the requirements line enable scope creep that kills delivery quality. BAs who hold too hard become bottlenecks. The skill is knowing what to defend and what to defer.

**The minimum viable spec — what can you defer safely?**

For each feature, identify 3 layers:
1. **Core behavior** — without this, the feature doesn't work. Non-negotiable.
2. **Complete behavior** — covers all user scenarios and edge cases. High value, can sometimes defer edge cases.
3. **Polished behavior** — handles rare scenarios, improves UX for power users. First candidate for deferral.

**Scope pressure decision tree:**

| Request | Analysis | BA response |
|---|---|---|
| "Can we skip the error state ACs?" | Error states are tested. Bugs filed as defects, not requirements gaps. | "We can defer AC for low-probability errors. These 3 must stay — they affect payment flow." |
| "Engineering says the business rule is too complex — simplify it" | Is the simplified version correct business behavior? | "I'll validate the simplified version with [stakeholder]. If it's acceptable behavior, I'll update the AC." |
| "Just add X to this story, it's a small thing" | Impact analysis first. Always. | "Let me check impact on [related story]. I'll have the answer in an hour." |
| "We need this feature in half the time" | What's the minimum spec that ships something real? | "Here's a phased approach: Phase 1 is specable now and delivers [X value]. Phase 2 defers [Y] to next quarter." |

**The scope freeze line:** once Engineering starts building a story, new requirements are change requests — not clarifications. BA enforces this. It protects Engineering, QA, and the delivery timeline.

---

#### A.5 BA in Consulting Context

**The problem this solves:** enterprise consulting environments impose constraints on BA that don't exist in product companies. The client owns the backlog. Discovery is often sold separately or not at all. BA-as-PO is common and unacknowledged. These constraints require specific adaptations.

**Seven consulting realities for BA:**

**1. Client-owned backlog means client can override the spec.** BA's job: document every override decision with rationale and risk. "The client changed this requirement. Risk: [specific risk]. BA recommendation: [recommendation]. Client decision: [decision]."

**2. BA-as-PO is common and unacknowledged.** When there's no PDM, BA is making product decisions without the title. Recognize it. Accept the accountability it carries. Or surface the gap explicitly to the engagement manager.

**3. Discovery is usually compressed or skipped.** BA's response is not to skip requirements — it's to run minimum viable discovery within the spec phase. Surface the "right problem?" question early even in delivery phases.

**4. Scope pressure is structural, not interpersonal.** Clients pay for features, not requirements quality. BA must make the business case for spec quality: "incomplete ACs produce defects; defects produce rework; rework costs more than the spec time."

**5. When the client's requirements are wrong:** BA can't override client decisions, but can document the risk and create a paper trail. "AC as specified will produce [behavior]. My recommendation is [alternative]. Client confirmed proceeding with original specification. Risk: [risk]. Recorded as DEC-[N]."

**6. Pre-sales integrity:** don't spec what can't be built. If Engineering's assessment post-sale reveals that the sold scope is impossible, BA surfaces it immediately — not after sprint 3. BA is the earliest point where reality meets the sales promise.

**7. "Requirements as a billable" trap:** in some consulting engagements, BA time is billed to specific phase gates. Requirements work that extends past the gate may not be billable. BA must negotiate scope of requirements work explicitly at engagement start — not discover the constraint mid-project.

**Anti-patterns:**
- Pretending consulting constraints don't exist — then being surprised when client overrides the spec
- Not documenting client overrides — creates liability and unanswerable questions at project end
- Waiting for a clean PDM handoff that will never come — adapt to the environment, don't wait for ideal conditions

---

#### A.6 Process Redesign and Transformation

**The problem this solves:** BAs sometimes discover that the right solution isn't a new system feature — it's changing the business process. Speccing a system that automates a broken process creates an automated broken process. BA must know when to spec the process change, not just the system change.

**When requirements reveal a process problem:**
- Users work around the system instead of using it — the process is wrong, not the system
- Multiple handoffs for simple decisions — the approval chain needs redesign, not a new approval feature
- Data entered manually that could be captured automatically — the process is inefficient, the system request is a symptom

**BA's role in process redesign:**
1. Document current state with pain points
2. Identify process changes that eliminate the pain (separate from system changes)
3. Spec system support for the new process, not the old one
4. Write change management requirements: training, transition support, communication

**AI-assisted process gap analysis:**
```
Compare the following current-state process with the stated problem/objective.
Current state: [process description]
Objective: [what the project is trying to achieve]

Identify:
1. Steps in the current process that don't contribute to the objective
2. Handoffs that add latency without adding value
3. Manual steps that could be eliminated or automated
4. Decisions that could be made earlier in the process
5. Requirements that address symptoms rather than root causes

Format as: Current Step → Issue → Recommended Change → BA implication (spec the change, or flag for process owner)
```

**What BA can't do:** enforce process change. That requires organizational change management, which is beyond BA's remit. BA's job is to specify the process requirements clearly enough that the change management team knows what needs to change.

---

#### A.7 Stakeholder Conflict and Requirements Negotiation

**The problem this solves:** two stakeholders with conflicting requirements. Both are right from their perspective. BA must resolve the conflict before Engineering starts — not after.

**Conflict resolution hierarchy:**
1. Is this a genuine conflict or a misunderstanding? (AI can help identify — often what looks like a conflict is two people describing the same need differently)
2. Is one stakeholder's need subordinate to the other's? (regulatory requirements override preference requirements)
3. Can both needs be met by splitting the requirement? (different behavior per user role)
4. Does this require PDM/sponsor escalation? (business priority decision, not requirements decision)

**AI-assisted conflict analysis:**
```
Two stakeholders have conflicting requirements. Analyze.
Stakeholder A requirement: [text]
Stakeholder A context/role: [context]

Stakeholder B requirement: [text]
Stakeholder B context/role: [context]

Analyze:
1. Are these genuinely contradictory or describing the same need differently?
2. Can both be satisfied with a single solution? How?
3. If genuinely conflicting: which serves the primary project objective better? Why?
4. What decision criteria would you recommend for escalation to a sponsor?
5. What's the risk of each option if implemented without the other?
```

**Documentation first:** log every unresolved conflict in the Requirements Decision Log with both positions before escalating. "We had two stakeholder positions on X. Here are the options and implications. We need a decision by [date] or Sprint [N] slips."

---

#### A.8 Requirements for Data and Analytics Products

**The problem this solves:** data products have different requirement types than application features. BAs without data literacy write requirements that miss data provenance, quality, freshness, and lineage — all of which matter more in data products than in CRUD applications.

**Data product requirement categories:**

| Category | What to specify | Example |
|---|---|---|
| Data sources | Where does the data come from? At what frequency? | "Order data sourced from OMS API. Refresh every 15 minutes." |
| Data quality | What's acceptable data quality? | "Records with missing customer_id are rejected. Records with missing amount trigger alert." |
| Data freshness | How current must data be for the use case? | "Dashboard revenue figures must be no more than 1 hour old." |
| Data lineage | Can we trace a figure back to its source? | "Every KPI on the executive dashboard must be traceable to source transaction records." |
| Access control | Who sees what data? At what grain? | "Sales reps see only their own territory data. Regional managers see their region." |
| Retention | How long is data kept? | "Transaction records retained 7 years per compliance requirement." |

**Analytics requirements — start from questions, not reports:**
- Wrong: "Build a sales dashboard"
- Right: "Sales managers must be able to answer: which reps are below quota this month? What's the trend vs. last month? Which accounts are at risk?"

**ML model requirements:**
- Training data requirements: size, recency, labeling quality
- Feature requirements: which input features, how computed, what latency
- Output requirements: format, confidence scores, explanations
- Monitoring requirements: drift detection, retraining triggers

---

### Expert — Building a BA AI Factory
**Selective ~90 min**

---

#### E.1 Requirements as a System — Continuous Spec, Not Phase Events

**The problem this solves:** phase-based requirements work produces requirements that are accurate at the moment of writing and increasingly wrong as the project progresses. L3 delivery requires requirements to evolve as fast as the code does.

**The continuous spec model:**

| Traditional spec | Continuous spec |
|---|---|
| Written once, maintained reluctantly | Living document, versioned, maintained alongside code |
| Delivered at a phase gate | Available always — Engineering pulls, BA doesn't push |
| Validated at kick-off and sign-off | Validated continuously — new requirements trigger immediate peer review |
| Traceability as project-end compliance | Traceability maintained on every change |
| Requirements rot over time | Requirements are archived, not abandoned — "deprecated" not "lost" |

**Building continuous spec infrastructure:**
1. Requirements in version-controlled files (not in email threads or static PDFs)
2. Every story links to its requirements source
3. Change to a requirement triggers a review of all linked stories
4. Requirements status tracked: Draft / In Review / Active / Deprecated
5. Deprecated requirements archived with date and reason — never deleted

**BA's role shifts from document producer to requirements curator.** The artifact is the system, not the document.

---

#### E.2 Context Architecture for BA Artifacts

**The problem this solves:** AI-assisted BA work is only as good as the context provided. BAs who paste a single story into AI get generic output. BAs who provide full requirements context get high-quality, domain-specific output. Context architecture is the skill of structuring BA artifacts so AI can use them effectively.

**The BA Context Pack — what to maintain and how:**

```
BA Context Pack — [Project Name]

## Project Context
[3-5 sentences: what the product does, who uses it, what problem it solves]

## Domain Rules (always-loaded)
[Core business rules that apply across all features — 10-20 rules max]

## Active Requirements Catalog
[Current user stories with status: Active / In Dev / Done / Deprecated]

## Business Glossary
[Terms specific to this domain: what does "activation" mean here? What's a "transaction"?]

## Known Constraints
[Technical: what the system can't do. Business: what the client won't approve. Compliance: what regulations apply]

## Decision Log Summary
[10 most recent decisions with one-line rationale]

## Open Questions
[Unresolved issues blocking spec completion]
```

**Context hygiene rules:**
- Domain rules stay current — outdated rules poison AI output
- Business glossary is non-negotiable — undefined terms produce hallucinated requirements
- Deprecated requirements are flagged, not removed — AI needs to know "we considered X and rejected it"
- Context pack size ceiling: what fits in one AI context window (~20-30KB). More than that means the project needs a context architecture strategy (see E.5 for Enterprise).

---

#### E.3 AI-Native Spec Patterns — Writing Specs for Probabilistic Systems

**The problem this solves:** BAs default to deterministic spec patterns ("Given X, Then Y") for AI features that produce probabilistic outputs. The result: specifications that can't be verified, tests that always pass or always fail depending on the day, and Engineering that doesn't know what "done" looks like.

**Four AI-native spec patterns:**

**Pattern 1 — Behavioral range spec:**
Instead of: "The classifier shall return 'Approved'"
Write: "The classifier shall achieve precision ≥ 0.85 and recall ≥ 0.80 on the production validation set, evaluated monthly."

**Pattern 2 — Confidence threshold spec:**
"When the model confidence score falls below [threshold], the system shall [explicit fallback behavior], and the case shall be flagged for human review."

**Pattern 3 — Failure mode spec:**
"When the AI feature returns an unexpected output type (null, error, or out-of-range), the system shall [recovery behavior]. Under no circumstances shall [catastrophic failure mode] occur."

**Pattern 4 — Eval criteria as requirements:**
"The feature shall be validated using [eval method] against [test set]. Validation passes when [metric] meets [threshold] with [confidence interval]." This becomes an executable requirement — QA runs the eval, not a human judgment call.

**The evaluator loop as a spec requirement:**
BA specifies not just what the AI does, but how correctness is measured. This is new territory for most BAs — and the most important L3 skill for AI product work. See E.4 for more.

---

#### E.4 Evaluator Loops — BA Defines Eval Criteria for AI Features

**The problem this solves:** AI features ship without defined correctness criteria. Teams argue about whether the model is "good enough" because nobody wrote down what "good enough" means. BA's job is to define eval criteria before Engineering builds, not after QA tests.

**What BA must specify for every AI feature:**

**1. The eval question:** what specific question does this eval answer? "Is the sentiment analysis accurate enough for use in the customer service routing system?" is better than "Is the AI good?"

**2. The eval set:** what test data validates the claim? BA specifies the composition, not just the size. "1,000 customer service tickets, balanced across 5 sentiment categories, sampled from last 6 months of production data."

**3. The eval method:** how is correctness measured?

| Method | When to use | BA specifies |
|---|---|---|
| Human eval | Gold standard for subtle quality (tone, appropriateness) | Rater count, rubric, inter-rater agreement threshold |
| Automated/programmatic | Objective correctness (classification, extraction) | Metric (F1, precision, recall), threshold, test set |
| LLM-as-judge | Comparative quality (which response is better?) | Judge model, rubric, known failure modes to guard against |
| A/B eval | User behavior impact (click-through, task completion) | Sample size, duration, primary metric, guardrail metrics |

**4. The threshold:** what score constitutes "done"? Not "better than baseline." A specific number with a specific confidence interval.

**5. Ongoing eval requirements:** AI features degrade. BA specifies the monitoring requirement: "The eval shall be re-run monthly. If [metric] drops below [threshold], an incident shall be triggered and the feature owner notified within 24 hours."

**BA's ownership boundary:** BA specifies the eval criteria and owns the definition of "correct." Engineering implements the eval infrastructure. Data/MLOps runs the evals. PDM decides whether to ship given the eval results. Nobody else specifies what "correct" means — that's requirements work.

---

#### E.5 Killing Stale Requirements and Spec Debt

**The problem this solves:** requirements accumulate. Scope changes, priorities shift, features get cut — but the old requirements stay in the backlog, confusing Engineering, polluting search results, and creating false signals in traceability. Spec debt is real and expensive.

**Spec debt sources:**
- Features descoped mid-project but requirements not removed
- Requirements superseded by new requirements but not linked/marked
- Discovery-phase requirements that never made it to stories
- Deprecated business rules from old processes still referenced in ACs

**Kill criteria for a requirement:**
- Older than 2 sprints and never prioritized into a sprint
- References a business rule that no longer exists
- Linked to a feature that was cut from scope
- Superseded by a more detailed requirement covering the same scope
- Represents a workaround for a problem that's since been solved differently

**Kill process:**
1. Identify candidates (AI can help scan: "which requirements have no linked stories, are older than X weeks, or reference deprecated rules?")
2. Confirm kill with PDM — never unilaterally kill
3. Archive with kill date, kill reason, and link to replacement if one exists
4. Update traceability matrix
5. Log in Requirements Decision Log: "Requirement [ID] deprecated. Reason: [reason]. Archived at [location]."

**Requirements migration:** some killed requirements spawn new ones. "We're not building the approval workflow per the original spec — we're using an off-the-shelf tool. These 5 requirements are replaced by these 2 integration requirements."

---

#### E.6 Building a BA AI Factory

**The problem this solves:** BA time is finite. Backlog grows faster than BA can spec. A BA AI factory is a set of automated workflows that handle repetitive requirements tasks — freeing BA to focus on judgment, validation, and stakeholder work.

**Four components of a BA AI Factory:**

**1. Requirements generation pipeline:**
PDM posts an opportunity → AI generates draft stories + ACs → BA reviews, edits, approves → pushed to Jira
Tools: ELITEA, CodeMie, DIAL with a configured prompt library

**2. Continuous gap detection:**
On every sprint planning cycle, AI reviews the planned stories against the requirements catalog and flags: missing ACs, business rules not covered in any story, NFRs referenced but not tested, stories with no traceability link
Tool: custom DIAL agent, or ELITEA's validation workflow

**3. Traceability maintenance agent:**
When a story status changes (to Done), AI checks: are all linked ACs covered by test cases? Are all linked business rules validated? Flags gaps.
Tool: CodeMie + Jira integration, ELITEA

**4. Requirements quality monitor:**
Weekly scan of active requirements for quality decay: ACs that reference deprecated business rules, stories with no Definition of Ready approval date, requirements with no linked business objective
Tools: ELITEA validation + DIAL report generation

**BA's role with the factory:** BA is the oversight layer — reviewing AI-generated outputs, handling edge cases the factory doesn't cover, making judgment calls the factory can't. The factory handles volume. BA handles judgment.

---

#### E.7 BA in Enterprise Complexity

**The problem this solves:** multi-program enterprise environments have requirements governance structures that don't exist in single-team delivery. BAs who don't navigate these structures create conflicting specs across programs.

**Enterprise BA challenges:**

**1. Cross-program requirements consistency:**
When two programs share the same platform or data, their requirements must be consistent. One program's NFR for "payment processing latency" affects the other. BA must maintain cross-program requirements visibility.

**2. Compliance requirements as first-class requirements:**
GDPR, HIPAA, SOX, PCI-DSS — these are not "later concerns." They must be requirements from day one. BA is responsible for identifying applicable regulations, speccing compliance requirements, and linking them to stories.

**Compliance requirement template:**
```
Regulation: [e.g., GDPR Article 17]
Requirement: The system shall [specific behavior required by regulation]
Validation: [how compliance is verified — audit log, data deletion confirmation, etc.]
Owner: [who is accountable for compliance with this requirement]
Review date: [when this requirement should be re-evaluated against regulatory changes]
```

**3. Architecture Decision Records as requirements:**
In enterprise contexts, architectural decisions constrain requirements. BA must read and reference ADRs (Architecture Decision Records) when speccing features that touch the architecture. A requirement that violates an ADR is a conflict, not a spec — BA resolves with Architecture before Engineering starts.

**4. Requirements governance:**
Large programs have requirements review boards, change control processes, and formal sign-off workflows. BA navigates these as a feature of the engagement, not bureaucracy to avoid. Knowing the governance process faster than the client does is a BA competitive advantage.

---

# 2 — PRACTICE

---

## Wide Kata (~120 min)
**For non-BA learners (engineers, designers, QA, architects, PMs)**

**Goal:** Understand what a BA needs to produce a usable spec, what a bad spec looks like from your role's perspective, and what you owe the BA for their work to succeed.

---

### Steps

**Step 1 — Review a Discovery Pack as a BA would (40 min)**

Take the Discovery Pack produced in the PDM kata (or the sample pack from Materials). Read it through the lens of the four spec risks:
- **Completeness:** what requirements would a BA need to write that aren't in this pack?
- **Clarity:** which opportunities are described too vaguely to spec?
- **Feasibility:** which solution hypotheses assume technical capabilities that may not exist?
- **Traceability:** can you draw a line from each opportunity to the stated business objectives?

Produce: a list of 5-10 specific questions you would need answered before writing a user story for this pack.

**Step 2 — Write one user story from your role's perspective (30 min)**

Choose one opportunity from the Discovery Pack. Write a user story that specifies behavior relevant to your role:
- **Engineer:** write the story with NFRs (performance, security, scalability)
- **Designer:** write the story with UX acceptance criteria (interaction, state, accessibility)
- **QA:** write the story with test coverage ACs (edge cases, negative paths, data validation)
- **Architect:** write the story with integration and constraint ACs

Use BDD format for all ACs. Run an AI review of your story using the completeness prompt from I.6.

**Step 3 — Produce the BA Collaboration Contract (50 min)**

Using the template below, document how you will collaborate with BA on this project:

**BA Collaboration Contract — [Your Role]**

| Area | What I will give BA | What I expect from BA | Red flags if these don't happen |
|---|---|---|---|
| My role's requirements input | | | |
| My review of BA outputs | | | |
| Clarification during sprint | | | |
| Change requests | | | |
| Acceptance / sign-off | | | |

**Mandatory output: BA Collaboration Contract**
This document must be usable by a BA starting work on a new project with you. A colleague should be able to read it and know exactly what to expect from your role.

**Submission checklist:**
- [ ] Discovery Pack gap list includes at least 5 specific questions (not generic concerns)
- [ ] User story follows "As a [role], I want [action] so that [value]" format
- [ ] At least 4 ACs in Given/When/Then format, including at least one edge case and one negative case
- [ ] BA Collaboration Contract covers all 4 areas with specifics, not platitudes
- [ ] Contract would make sense to a BA who has never worked with you before

---

## Deep Kata (~300 min)
**For BA specialists**

**Goal:** Run a complete requirements cycle for the running case — from Discovery Pack to Spec Pack — using L3 AI-native methods.

**Running case anchor:** This kata uses the running case from `onboarding.md`. Before starting, confirm: your sandbox repo is committed, your running case is set up, and the PDM Discovery Pack from Stage 2 (or the sample pack) is available.

---

### Phase 1 — Elicitation Planning + Stakeholder Mapping (45 min)

**Input:** Discovery Pack from Stage 2

Using AI assistance (DIAL or Claude):
1. Identify the stakeholder groups for the running case. For each group: role, what they know that BA needs, potential conflicting interests
2. Generate an interview guide for the most critical stakeholder group (the one most likely to have business rules not in the Discovery Pack)
3. Map the BA's requirements risks: what's most likely to be missing or wrong in the current Discovery Pack?

Use the elicitation prep prompt from I.2.

**Output:** Stakeholder map + interview guide + requirements risk register

---

### Phase 2 — AI-Assisted Elicitation + Synthesis (60 min)

**Simulate elicitation using AI:**

1. Use AI to simulate a stakeholder interview: "You are [stakeholder role] at [running case company]. I am the BA. I will ask you questions about [feature area]. Answer based on what a realistic stakeholder in this role would know." Run the interview guide from Phase 1.

2. Feed the "transcript" to the elicitation synthesis prompt from I.2. Extract: requirements candidates, business rules, open questions, assumptions.

3. Run the consistency check: do the extracted requirements conflict with anything in the Discovery Pack?

**Output:** Elicitation synthesis document — requirements candidates, business rules list, open questions, conflict flags

---

### Phase 3 — Requirements Writing + Business Rules (75 min)

For the top 3-4 features from the Discovery Pack:

1. Write user stories using the AI co-writing workflow from I.3. For each story:
   - Draft in plain language
   - AI-generate initial ACs
   - BA review: add domain-specific edge cases, fix incorrect rules, add negative paths
   - Check against INVEST criteria

2. Extract and formalize business rules using the prompt from I.5. Produce a business rules catalog.

3. Run the completeness stress test from A.1 on your requirements set. Address the gaps found.

**Output:** 6-10 user stories with full ACs + business rules catalog

---

### Phase 4 — Validation + Traceability (60 min)

1. Run the requirements quality check from I.6 on your stories. Score each dimension. Fix any story scoring below 3 on Clarity or Testability.

2. Run assumption mapping from A.2 on your requirements set. Identify 3-5 high-impact assumptions. Document them in the story with explicit assumption statements.

3. Build the traceability matrix: link each story to the business objective from the Discovery Pack it supports. Flag any story with no clear traceability link.

4. Create the Requirements Decision Log for decisions made during this kata: what did you choose not to spec? What business rules did you simplify? What assumptions did you make?

**Output:** Quality-validated stories + traceability matrix + Requirements Decision Log (3+ entries)

---

### Phase 5 — Spec Pack Assembly (60 min)

Assemble the carry-forward artifact: the Spec Pack.

**Spec Pack structure:**
```
# Spec Pack — [Running Case Name]
## Version: 1.0 | Date: [date] | BA: [name]

## 1. Overview
[2-3 sentences: what this spec covers and what it enables Engineering to build]

## 2. User Stories
[All stories from Phase 3, formatted and numbered]

## 3. Business Rules Catalog
[All extracted and formalized rules]

## 4. Non-Functional Requirements
[Performance, security, accessibility — at minimum]

## 5. Traceability Matrix
[Story ID → Business Objective link]

## 6. Open Questions
[Unresolved items that Engineering should not start on without BA decision]

## 7. Requirements Decision Log
[All decisions from Phase 4]

## 8. Assumptions
[High-impact assumptions from Phase 4 — explicit and flagged]
```

Run the artifact quality 6-check:
- [ ] **Reusable:** another BA can pick this up and continue without asking you
- [ ] **Understandable without context:** Engineering can read this without having attended any meetings
- [ ] **Reproducible:** if you ran this process again with the same Discovery Pack, you'd produce equivalent output
- [ ] **Usable by another role:** Design can use this for UI specifications; QA can use this for test planning
- [ ] **Contributes to the pipeline:** this feeds Engineering directly, with no missing layer
- [ ] **Embeddable in AI Factory:** the structure and format can be consumed by an automated requirements review agent

**Commit the Spec Pack to your sandbox repo as:** `spec-pack-[running-case-slug].md`

---

# 3 — CARRY-FORWARD

**Artifact Name:** Spec Pack

**What it contains:**
- User Stories (INVEST-compliant, BDD acceptance criteria, edge cases and negative paths)
- Business Rules Catalog (formalized, typed, conflict-checked)
- Non-Functional Requirements (performance, security, accessibility, compliance)
- Traceability Matrix (Story → Business Objective)
- Requirements Decision Log (what was decided, why, by whom)
- Open Questions (items Engineering should not start on without resolution)
- Assumptions (high-impact assumptions explicit and flagged)

**Consuming stage:** Stage 5 — Engineering

**What Engineering does with it:**
- Engineers read the Spec Pack to understand what to build before sprint planning
- Architects use NFRs to validate technical approach against requirements
- Tech leads use the business rules catalog to design data models and service logic
- Engineering uses open questions and assumptions to flag blockers before development starts — not during

**Format:** Markdown, committed to sandbox repo

**Filename convention:** `spec-pack-[running-case-slug].md`

**Running case link:** same running case as `onboarding.md`

---

# 4 — ASSESSMENT

## Knowledge Check Questions

**1.** A PDM hands you a Discovery Pack stating "Users want a one-click reorder feature." You identify 7 business rules governing eligibility, 3 edge cases in the order flow, and 2 NFRs around order processing time. You raise these with the PDM, who says "just write the simple version first and we'll add edge cases later." What do you do, and what risk does "the simple version" create?

**2.** An Engineer comes to you mid-sprint and says: "The business rule on line 3 of story US-042 doesn't work for enterprise accounts — they have a different approval flow." Is this a clarification, a missing requirement, or a change request? Walk through how you determine which it is and what you do in each case.

**3.** You're speccing an AI document classification feature. The PDM asks for an AC that says "The classifier shall correctly identify all invoice documents." Why is this AC untestable, and what would you write instead?

**4.** You have 40 user stories. AI stress-testing found gaps in 12 of them. Stakeholders want Engineering to start next sprint. You can fix 6 stories before sprint planning. How do you decide which 6, and what do you communicate about the remaining 6?

**5.** A client in a consulting engagement tells you they want to add 3 new features "by end of sprint." You're already at capacity. They say: "these are simple changes, just add them to existing stories." What's your process for evaluating and responding to this request?

**6.** Two stakeholders have conflicting requirements for the same feature. Stakeholder A (Finance) says approvals should require dual sign-off above $10,000. Stakeholder B (Operations) says this will create bottlenecks and wants single sign-off with an audit log. How do you resolve this, and what do you document?

**7.** You inherit a project mid-delivery with 150 user stories. 40 of them have no acceptance criteria. 25 reference business rules that aren't in the catalog. 15 have no traceability link to any business objective. You have 3 sprints to delivery. What's your BA recovery plan, in priority order?

**8.** A new regulation comes into effect mid-project that requires all financial transactions to be logged with user consent confirmation. How do you handle this as a requirements impact, and what does your compliance requirement entry look like?

---

## Self-Reflection Questions

**1.** In your current project, when did Engineering last build something different from what you intended? What was the gap — missing AC, ambiguous business rule, or something else? What would you change in your spec process to catch it earlier?

**2.** Think of the last time a stakeholder's stated requirement turned out not to be what they actually needed. At what point did you realize the gap? How far into delivery were you? What elicitation or validation technique would have surfaced it earlier?

**3.** If you could only improve one thing about how your team handles requirements — the process, the tools, the collaboration, or the artifacts — what would it be? What's blocking that improvement, and what would you need to change it?

---

# 5 — MATERIALS AND LINKS

## Frameworks Reference

| Framework | What it is | Tier | Module section |
|---|---|---|---|
| INVEST criteria | Quality standard for user stories | T1 | I.3 |
| BDD / Given-When-Then | Acceptance criteria format | T1 | I.3 |
| MoSCoW | Requirements prioritization | T1 | I.7 |
| Traceability matrix | Requirements-to-objective linking | T1 | I.8 |
| Definition of Ready | Sprint entry gate for stories | T1 | I.7, I.15 |
| Requirements Decision Log | Decision memory for BA artifacts | T1 | I.14 |
| BABOK v3 | Business Analysis Body of Knowledge — reference framework | T2 | I.0 |
| Decision tables | Business rules formalization | T2 | I.5 |
| BPMN | Process modeling notation | T2 | I.4, I.5 |
| Use cases / use case diagrams | Functional scope documentation | T2 | I.5 |
| RACI matrix | Stakeholder responsibility model | T2 | I.9 |
| Power/interest matrix | Stakeholder prioritization | T2 | I.2 |
| LLM-as-judge | AI eval method for probabilistic features | T2 | A.3, E.4 |
| Architecture Decision Records (ADR) | Engineering decisions with BA implications | T2 | E.7 |
| GDPR / HIPAA / SOX compliance reqs | Regulatory requirement frameworks | T3 | E.7 |
| Kano model | Requirements classification by user value | T3 | I.7 |
| Event storming | Domain-driven requirements elicitation | T3 | I.2, I.5 |
| Impact mapping | Outcome-driven requirements scoping | T3 | I.7 |

**Tier guide:** T1 = use on every project / T2 = use on most projects, context-dependent / T3 = use when project specifically demands it

---

## Required Reading

**1. "Writing Effective Use Cases" — Alistair Cockburn**
The foundational text on use case specification. Read for the mental model of goal-level requirements, not the specific format. Cockburn's "casual use case" format is faster than formal UML for most L3 contexts.

**2. "User Story Mapping" — Jeff Patton**
The best practical guide to building a shared requirements understanding across roles. Story mapping is a collaboration technique, not just a documentation format — particularly valuable for L3 teams doing continuous discovery alongside development.

**3. "Continuous Discovery Habits" — Teresa Torres**
Required context for BA-PDM collaboration at L3. The BA who understands how PDMs do continuous discovery can spec requirements that serve that model, not fight it.

**4. "A Guide to the Business Analysis Body of Knowledge (BABOK v3)" — IIBA**
Reference framework — not a how-to guide for L3 delivery, but the vocabulary and concepts underpin BA practice globally. Know it well enough to adapt it, not follow it.

**5. "The Inmates Are Running the Asylum" — Alan Cooper**
Goal-directed design and the origin of personas. BA who understands the design perspective on user goals writes better user stories. The chapter on "bridging the gap" between business goals and user goals is particularly relevant.

---

## AI Tools Used in This Module

| Tool | Primary use in this module | EPAM availability |
|---|---|---|
| EPAM DIAL | Elicitation synthesis, requirements drafting, gap analysis, stress testing | EPAM internal |
| ELITEA | User story creation with BDD ACs, Confluence/Jira integration, requirements validation | EPAM internal |
| CodeMie | Code-to-requirements reverse engineering, Jira automation, backlog management | EPAM internal |
| Miro AI | Process flow generation, workshop facilitation, visual requirements modeling | License required |
| Claude (Sonnet/Opus) | Long-context analysis, complex requirements synthesis, conflict resolution | Via DIAL or direct |
| Otter.ai / MS Copilot | Elicitation transcription | MS license / separate subscription |

---

## Templates to Attach

- Stakeholder map template
- Elicitation session guide template
- User story template with INVEST checklist
- Acceptance criteria template (BDD format)
- Business rules catalog template
- Traceability matrix template
- Requirements Decision Log template
- BA Collaboration Contract template
- Spec Pack template
- Requirements quality scorecard

---

## Companion Reference

**PM Frameworks — The Honest Cheat Sheet (Rich) v3**
Available in the course materials. Sections relevant to BA work: prioritization frameworks (RICE/ICE/MoSCoW), OKR structure, JTBD framework, stakeholder mapping. BA uses these to understand what PDM is optimizing for — enabling better BA/PDM handoff.

---
