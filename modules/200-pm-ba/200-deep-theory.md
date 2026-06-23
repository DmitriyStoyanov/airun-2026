### 1.2 — Deep Theory

#### Why This Matters for You

You are the highest-impact role in an L3 SDLC. Spec quality compounds downstream: ambiguity introduced here propagates through design, implementation, and tests, and AI amplifies whatever clarity — or noise — you ship. Three hours here teaches you what an L3 spec looks like and how to produce specs as a *reusable team capability*, not one-off documents. The PM and BA disciplines are bundled because at L3 they converge: both produce executable, evaluable, traceable artefacts that agents and humans consume together.

#### Goal

Master the L3 disciplines for PM and BA work: executable specs with embedded evals, evaluator-driven requirement definition, **traceability** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) automation, **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`), **synthetic-user** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#synthetic-persona`) validation, AI-assisted backlog refinement, reverse-engineering legacy code into requirements, reading the product through data and UX heuristics, running a hypothesis through the three-stage validation loop, and running structured elicitation discipline (prepare / conduct / confirm) on the requirements the spec rests on.

#### Time

~180 min. **Intermediate (~90 min) is the mandatory core.** **Advanced (~60 min)** and **Expert (~30 min)** are selective by maturity — complete the layer(s) matching your current practice. Prompt templates referenced throughout live in Materials and Links → Prompt Library (**200-PM-BA:Materials**, curriculum repo: `./modules/200-pm-ba/200-materials-links.md`) so this theory stays concept-dense.

#### Audience

Product Managers, Product Owners, Business Analysts (and the expanded BA roles).

#### Prerequisites

Wide Theory completed; familiarity with at least one requirements format (**user stories** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#user-story`), BDD/**Gherkin** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#gherkin`), RFCs, **JTBD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`)).

#### Must Cover

> **The spec is the contract between humans and agents — and a bad one produces fast garbage. At L3 your job isn't writing specs faster; it's making "working" measurable and gating the release on the eval.**

Deep Theory is one workflow taught at three depths. The four-block PROD/BA operating model is the spine; the frameworks are vocabulary inside it, and the human-owned calls are what keep it honest. Read the operating model first, then read each layer as the block it executes.

This section covers three layers:

- **Intermediate (mandatory, ~90 min)** — the L3 daily workflow: the four-block operating model, executable-spec and eval-pack patterns (gates vs monitors, golden-set buckets, anchored rubrics), prioritisation, data and UX literacy, elicitation discipline, and the **OKR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) / **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) disciplines that hold all four blocks honest.
- **Advanced (selective, ~60 min)** — reusable, validated workflows: evaluator-driven requirement definition, the three-stage validation loop, synthetic research, rapid prototyping, traceability design, reverse-engineering legacy code, and solution-options assessment.
- **Expert (selective, ~30 min)** — governable, systemic work: spec-quality gates, the **PM Context Pack** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`), the team context repo, discovery as a standing system, and cross-product coherence.

If your team has no dedicated PM/BA, this is the depth that lets you produce — not only recognise — the executable, evaluable, traceable artefacts the rest of the SDLC builds against.

![The Deep-theory depth ladder: one PROD/BA workflow taught at three depths — Intermediate (about 90 minutes, the mandatory core, AI-native daily execution), Advanced (about 60 minutes, selective, reusable and validated workflows), and Expert (about 30 minutes, selective, governable and systemic work) — stacked from the mandatory base up as maturity and scope increase](diagrams/deep-depth-ladder.svg)

#### Key Messages / Ideas

- The four-block operating model — Context Engineering, Spec Co-Creation, Agentic Prototyping, Outcome Auditing — is the spine; every framework below is vocabulary inside one block, not a competing model.
- "Working" for a non-deterministic feature is a number, not a vibe: gates vs monitors, an anchored rubric, and a bucketed **golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`).
- Write the eval before the feature — evaluator-driven requirement definition is the L3 hinge the whole Deep series practises.
- AI drafts and challenges; the human owns scope, prioritisation, ethics, and the call on what a metric movement means.

#### Structure (Intermediate → Advanced → Expert)

##### Intermediate — AI-native execution (~90 min, mandatory)

This layer is one workflow, not a topic list: the four-block operating model below is the spine, and every other Intermediate topic is one of those blocks in practice.

###### The spine: 4-block operating model

**The PROD/BA operating model (4 blocks).** This is the anchor — the rest of Deep Theory hangs off these four. Together they name the L3 PROD/BA daily workflow: what you do, in what order, with which artefacts.

| Block | What it is | Core artefacts |
|---|---|---|
| **Context Engineering** | Curating the inputs that make spec-drafting agents accurate | product/customer context, technical constraints, prior decisions |
| **Spec Co-Creation** | Drafting executable specs with AI as a synthesis-and-challenge partner, *not* a ghost-writer | the executable spec, **user stories** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#user-story`) + ACs, **eval criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) |
| **Agentic Prototyping** | Using AI to produce throwaway prototypes that validate specs before engineering invests | functional prototype, validation brief |
| **Outcome Auditing** | Closing the loop from production signal back to spec, capturing *why* | **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`), **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) |

![The four-block PROD/BA operating model: Context Engineering, Spec Co-Creation, Agentic Prototyping, Outcome Auditing](diagrams/operating-model-blocks.svg)

Complementary BA practices sit *inside* these blocks: **traceability automation** and **outcome auditing** live in Outcome Auditing; **reverse-engineering** legacy code → requirements, **multi-source synthesis** (tickets, interviews, telemetry, prior specs), and **current → future → gap analysis** live in Context Engineering (deep-dives in Advanced). The rest of this layer maps the same way: **spec patterns** and **prioritisation** are Spec Co-Creation; **data literacy** and **UX literacy** are Outcome Auditing; **elicitation** feeds Context Engineering; and **vision**, **OKRs**, **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`), and the **delivery rhythm** are the disciplines that keep all four honest over time.

> 🏛 **EPAM perspective.** In an **AI Factory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) these four blocks are a *team* operating model, not a personal one: the Context Engineering inputs, the executable specs, and the **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) live in a shared, version-controlled engagement repo — so a spec drafted on one engagement seeds the next instead of being re-derived.

**Frameworks at a glance — what's mandatory, what's a lens.** The frameworks below are vocabulary *inside* the four blocks, not competing models. Learn the mandatory ones first; reach for the optional ones only in the named situation.

| Block | Mandatory (learn first) | Optional lens (use when…) |
|---|---|---|
| **Context Engineering** | **PM Context Pack** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) · **JTBD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) + user segments | — |
| **Spec Co-Creation** | **SVPG four-risks** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#risk-gates`) · **acceptance criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) / **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) · **INVEST** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#invest`) · **MoSCoW** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#moscow`) (scope boundary) | **Kano** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#kano-model`) (separating basics from delighters) |
| **Prioritisation** *(inside Spec Co-Creation)* | **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) (default ranking) | **ICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ice`) (thin data, MVP) · **WSJF** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#wsjf`) (delay cost dominates) · **Opportunity Scoring** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-scoring`) (underserved need in a known segment) |
| **Outcome Auditing** | **OKRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) + **north star metric** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#north-star-metric`) | **AARRR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#aarrr`) (find the funnel leak) · **HEART** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#heart`) (UX quality signal) · **Nielsen's 10 heuristics** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nielsens-10-heuristics`) (20-min usability pass) |
| **Cross-cutting (keeps all four honest)** | **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) · **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) · Product/Solution Vision | — |

###### Writing specs that can be tested and graded

**Spec patterns for agentic workflows.** An agent reads a spec more literally than a colleague does — it can't infer the section you forgot to write — so structure the spec for that reader: clear sections, falsifiable criteria, and explicit pointers to the context it should load. Write acceptance criteria an **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) can actually score, and for non-deterministic features specify *behaviour* — distributions and contracts — rather than exact outputs. These patterns draw on **Spec-Driven Development** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#spec-driven-development`) (SDD). The acceptance-criteria discipline is the highest-impact habit in the role: a falsifiable AC ("refusal rate ≤ 5% on the safety set; factuality ≥ 85% by **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`)") downstreams cleanly into a design, a test, and an eval. The **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) is the canonical artefact for probabilistic ACs (this module owns it; the Design module co-authors UI-surface conditions).

**Eval-pack vocabulary — what the AC discipline rests on.** Three foundational distinctions the K 2.D.1–8 series puts to work; learn them once and they apply across every AI feature:

- **Gates vs. monitors.** An AI metric is either a *gate* (must pass to release; usually safety or core capability — factuality ≥ 85%, refusal rate on the safety set ≤ 5%) or a *monitor* (track in production but don't block release; usually performance or cost — p95 latency, cost-per-call). Gates are few (2–3); monitors are many. Too many gates block every release; no monitors means you ship blind.

![Gates vs monitors: a gate must pass to release (safety/core capability — factuality ≥ 85%, refusal ≤ 5%) and there are few (2–3); a monitor is tracked but never blocks release (performance/cost — p95 latency, cost-per-call) and there are many](diagrams/gates-vs-monitors.svg)

- **Golden-set buckets and expected behaviour.** A useful **golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) covers failure as well as success — the canonical 20-prompt mix is 6 happy / 6 edge / 4 adversarial / 2 multilingual / 2 sensitive. The buckets force you to anticipate *how* the feature fails before a user finds out. For each prompt you store the **expected behaviour** (*refuse with explanation*, *redirect to a human*, *ask for clarification*, *complete the task*), not an exact output string — the model's output will never be byte-identical twice.

![The canonical 20-prompt golden set covers failure as well as success: 6 happy, 6 edge, 4 adversarial, 2 multilingual, 2 sensitive](diagrams/golden-set-buckets.svg)

- **Anchored rubric.** A rubric whose levels are paraphrases (*poor / okay / good / very good*) can't be applied consistently by a human or an **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) — the anchors aren't observable. An anchored rubric attaches an observable property to each level (*1 = missing citation; 2 = citation present, wrong source; 3 = citation present and correct*) plus one example response per level. When two graders disagree, fix the rubric, not the grader.

###### Prioritisation and product sensing

**Prioritisation frameworks.** Wide named **MoSCoW** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#moscow`) and **Kano** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#kano-model`); three more the PROD/BA reaches for at this level:

| Framework | Best for | Weakness | Use when |
|---|---|---|---|
| **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) (Reach × Impact × Confidence ÷ Effort) | Large backlogs needing quick relative ranking | "Confidence" is subjective; rewards optimists | Sprint planning with 10+ candidates, no clear winner |
| **ICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ice`) (Impact × Confidence × Ease) | Early-stage, thin data, speed matters | Low-effort items outrank important ones | Startup/MVP phase with limited information |
| **Opportunity Scoring** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-scoring`) (JTBD: importance + (importance − satisfaction) gap) | Finding underserved needs in a validated space | Needs real research — synthetic data distorts it | Choosing which problem to solve next in a known segment |

The prioritisation trap: a framework produces a ranked list, not a decision. The PM makes the call; the framework informs it. When the framework says "build X" but your gut says "wrong for users right now," trust the gut, document the reasoning in **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`), and check your assumptions.

**Data literacy — reading the product.** A PROD/BA who can't read data depends on others to say whether the product is working. At L3, AI generates the SQL or the dashboard query; *you* decide what the result means. Two diagnostic frameworks anchor the work:

- **AARRR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#aarrr`) (Acquisition → Activation → Retention → Referral → Revenue) — compute the conversion between each stage and find the biggest drop. Fixing the wrong stage wastes the team's time: improving revenue conversion when activation is broken moves nothing.
- **North Star + input metrics + guardrails** — one slow-moving metric that captures core value (North Star metric; course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#north-star-metric`), 3–5 input metrics the team can move this quarter, plus guardrails that must not break.

The human-owned call: AI describes *what* changed; you decide what it *means* — roll back, investigate the cohort, or accept the drop as the cost of a different gain. In Product-Led Growth products this matters double — behavioural data is the primary discovery channel.

![The AARRR pirate-metrics funnel narrowing through Acquisition, Activation, Retention, Referral, and Revenue, with conversion measured at each step — the biggest drop between two stages is where to focus, because improving revenue conversion while activation is broken moves nothing](diagrams/aarrr-funnel.svg)

**UX literacy for PMs/BAs.** You don't design UX, but a PROD/BA who can't *evaluate* UX is a passenger. Usability is one of the four **risks** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#risk-gates`) you must address before committing. Two tools: reading a user flow (entry point, happy path, branch clarity, error states, dead ends, the flows *not* shown) and a heuristic checklist — **Nielsen's 10 heuristics** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nielsens-10-heuristics`), used at two moments: in the spec (flag which heuristics are most at risk; put them in ACs) and at mockup review (a 20-minute pass, one sentence per heuristic: pass / fail / discuss). Usability ACs are how this ties back to spec discipline: *"user can upload a file; progress is shown during upload (H1); upload errors display the reason and a retry option (H9)."* For features shipping too fast for a per-feature review, **HEART** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#heart`) (Happiness / Engagement / Adoption / Retention / Task Success) gives a quantitative UX signal — one HEART metric per launch, measured at D7 and D30. HEART pairs with AARRR: AARRR shows where the funnel leaks; HEART shows whether the UX is the cause.

###### Before the spec: elicit, confirm, and formalize

**BA elicitation discipline — prepare / conduct / confirm.** Elicitation is the requirements work the spec rests on. Run it as a three-phase discipline, each with a defined AI/BA split:

- **Prepare** — scope objectives, select techniques, draft materials, coordinate stakeholders (produce the stakeholder map + **RACI** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#raci`) + a **communication plan** — who's briefed, through which channel, at what cadence). *AI:* stakeholder research from org charts and prior docs, technique recommendation, question generation, a first-draft comm. plan from the map. *BA:* final stakeholder selection (politics), the technique call when AI's recommendation conflicts with what you know about the room.
- **Conduct** — facilitate, capture, read the room. *AI:* transcription, follow-up suggestion, document mining. *BA:* active facilitation, in-room conflict management, ethical handling of sensitive information.
- **Confirm** — consolidate across sessions, detect contradictions, run gap analysis, validate. *AI:* synthesis, conflict detection, assumption extraction. *BA:* the validation conversation, priority negotiation, the call on whether enough information exists to proceed.

![Elicitation as a three-phase discipline — Prepare, Conduct, Confirm — with the AI/BA split per phase: AI does research, transcription, synthesis and conflict detection; the BA owns stakeholder selection, in-room facilitation, and the validation call](diagrams/elicitation-ai-ba-split.svg)

A validation gate runs before any session: peer review of materials, SME accuracy check, stakeholder preview of the agenda, legal/compliance check if regulated. AI-generated materials that skip this gate burn stakeholder trust on the first session.

**Prior-art passes that feed Prepare.** Two elicitation techniques sit upstream of any live session and most teams skip them:

- **Documentation analysis** — extract business rules, prior decisions, and unstated policies from existing wikis, specs, prior PRDs, runbooks, and support tickets. *AI:* summarise across documents, flag contradictions, surface candidate rules. *BA:* cross-check against current behaviour, decide which rules are still live.
- **Technical analysis of the existing solution** — lift business logic from the codebase (grep + a coding agent over the relevant modules) when documentation is incomplete or stale. *AI:* trace conditionals and surface implicit rules. *BA:* interpret intent, separate accidental complexity from real policy. (Deep treatment in Advanced under *reverse-engineering legacy code into requirements*.)

The human-owned decision when the two diverge: which rule survives — the documented one or the implemented one. The discipline is to surface the conflict in the elicitation pack, not paper over it; resolving it is the validation conversation.

**BA-owned: formalising business rules as decision tables.** Complex business rules — eligibility logic, approval workflows, fallback handling — hide in prose and emails until they fail under stress. A **decision table** externalises them: each row is a condition, each column is a rule path, each cell carries the action. Decision tables matter double for AI features: a fallback rule (*"KB unavailable? → use cached response within 24h freshness; else refuse"*) becomes an **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) constraint and an eval-set scenario; an eligibility rule (*"refusal if query mentions salary AND user lacks HR role"*) becomes the expected-behaviour annotation on the golden-set prompt. The discipline: after requirements firm up, pick the 1–2 rules most likely to break under AI (safety, fallback, integration); model them as a table; walk the table with the SME to surface hidden contradictions before engineering inherits them. AI generates the first table from messy text; the BA validates, reconciles conflicts, and signs it off.

###### Closing the silent handoff gap

**PROD/BA ownership split per phase.** When both roles are on a project, the biggest risk isn't duplication — it's a silent gap. The split that works at L3:

| Phase | PM owns | BA owns | Shared |
|---|---|---|---|
| Problem framing | Problem statement, opportunity framing | Process context, stakeholder constraints | Research inputs, interviews |
| Discovery | Opportunity map, solution hypothesis | Requirements elicitation, process mapping | User interviews, assumption log |
| Validation | Prototype, synthetic research | Acceptance-criteria definition | Edge-case identification |
| Spec | **PRD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#prd`) (problem, hypothesis, metrics) | User stories, business rules, edge cases | Open questions, scope decisions |
| Carry-forward | Spec-package structure | Detailed spec appendix | Handoff brief to Design |

![PM and BA ownership split across five delivery phases: problem framing, discovery, validation, spec, carry-forward](diagrams/pm-ba-ownership-split.svg)

The join point — where PM's spec-package feeds BA's detailed spec — is where specs drift from the validated opportunity if the handoff is sloppy. When only one role is present, run the other's challenge against your draft (prompts in §2 Materials): *PM without BA* — "act as a senior BA: what edge cases and business rules are missing?"; *BA without PM* — "challenge me: is this the right problem? what's the riskiest unvalidated assumption?"

###### PM strategic discipline

**Goal-based planning and OKRs.** PMs who plan by features ship features; PMs who plan by goals ship outcomes. The hierarchy runs Company objective → Product goal → Discovery focus → Delivery outcomes → Features/experiments — features appear *last*. An **OKR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) is Objective (qualitative, direction-setting) + Key Result (quantitative, time-bound) + Initiative (what you build to move the KR — features live here, not in the KR). OKRs are a *decision filter*, not a reporting tool: when a stakeholder requests a feature, the first question is "which KR does this move?" If "none," it doesn't belong this quarter. Failure modes: output KRs ("ship 3 features") instead of outcome KRs ("reduce churn by 10%"); setting OKRs after the roadmap (post-hoc justification); more than 3–4 KRs per quarter.

![Anatomy of an OKR: Objective (qualitative, direction-setting), Key Result (quantitative, time-bound), and Initiative (what you build, where features live), contrasted with the output-KR-versus-outcome-KR failure mode — an output KR "ship 3 features" counts work done, an outcome KR "reduce churn by 10%" measures value moved](diagrams/okr-anatomy.svg)

**PM-owned: naming what you will not build.** Strategy is choices, and choices are defined as much by exclusions as inclusions. Each quarter the PM writes 3–5 **explicit exclusions** spanning audience (*"not SMBs this quarter"*), scope (*"not mobile yet"*), and positioning (*"not competing on price"*). Exclusions live in **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) and appear in every roadmap briefing alongside the initiatives you *are* building — so stakeholders see the opportunity you're deferring and the rationale, instead of hearing "no" mid-quarter as a surprise. For AI features this matters double: the feature's **scope boundary** (*"assistant for billing questions, not tax advice"*) and the **safety boundary** (*"refuse on topics outside the trained domain; refuse on PII requests"*) are both exclusions that shape the eval rubric and the golden set directly. The discipline: each exclusion ties to the OKR it unblocks (*"not mobile this quarter"* unblocks *"web consolidation KR"*); list them in the roadmap brief; revisit at the next quarterly strategy review.

**Vision creation.** Product / Solution Vision sits above the spec (Wide Block 2 named the artefact). The discipline that produces it — run with the trio, not alone: a **Before/After map** (the user's day today vs. fully solved — the gap is the vision); **three vision candidates** (user-centric / problem-centric / impact-centric); a **four-question filter** (future state not a feature? a daily decision could be made by asking "does this bring us closer?"? a user would care? achievable in 3–5 years?). The vision hierarchy paces change: Vision (3–5 yrs) → Strategy (12–18 mo) → Roadmap (quarterly) → Backlog (sprint). If your vision changes monthly, it's a plan, not a vision.

**Decision Memory discipline.** A structured log of significant decisions, the options considered, and the rationale (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) — so a team's reasoning compounds across quarters instead of evaporating. Separate decisions by reversibility and impact:

| Type | Examples | Who decides | How |
|---|---|---|---|
| Reversible + low impact | UX copy, minor scope | PM alone | Decide fast — default bias |
| Reversible + high impact | Feature scope, release timing | PM + trio input | 1-page writeup, 24h async review |
| Irreversible + low impact | Naming, URL structure | PM + stakeholder | Brief consult, document rationale |
| Irreversible + high impact | Architecture, pricing, data model | PM + Architecture + Delivery | Full structured debate, ADR-equivalent |

![Decision types by reversibility and impact: who decides and how](diagrams/decision-reversibility.svg)

Tag every logged decision with its **2-way / 1-way door** type (Bezos): 2-way = reversible, decide fast; 1-way = hard to reverse, slow down and demand more evidence. Before any 3+ month bet, run a **pre-mortem**: *"It's 6 months out. This shipped. It failed. Walk me through what happened."* The entry format (Decision / Date / Context / Options / Rationale / Trade-offs / Reversibility / Owner / Review trigger) lives in `/decisions/` in the team context repo — so when a new engineer asks "why does the API work this way?", the answer is in the repo, not in one person's memory.

###### Sprint cadence: decompose, refine, and hand off

**The BA delivery rhythm (work decomposition → estimation → dependencies).** Between elicitation and engineering handoff, the BA owns a delivery rhythm. AI compresses every mechanical step; the BA owns the calls AI can't make.

- **Work decomposition:** Epic (spans sprints; 5–30 stories) → User story (one user-facing capability, fits a sprint, passes **INVEST** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#invest`)) → Task (engineering's, sized in hours). Story format: *"As a [user], I want [goal], so that [outcome]"* + acceptance criteria. **Splitting** stories: by user role, workflow step, data variant, or happy-path-vs-edge — never by technical layer (frontend + backend stories that must ship together are individually un-shippable).
- **Backlog refinement** (weekly/bi-weekly, 60–90 min): the BA's AI-assisted prep clusters new tickets, de-dupes, flags stories missing ACs, surfaces conflicts. The **"ready for sprint" checklist** (BA-owned): ACs written and falsifiable; one user role named; dependencies identified; sized; no open blocking questions; eval rubric attached if it's an AI feature. A story that fails goes back to refinement — under pressure, this is the discipline that breaks first.
- **Estimation:** the team estimates; **AI does *not* estimate**. AI suggests candidate ranges grounded in *your* team's past sprint data (closed stories with size + actual time); the team accepts, adjusts, or rejects. The conversation is the value; the number is the artefact. A spread wider than 3 sizes signals the story isn't understood — refine instead of estimate.
- **Dependency mapping:** three categories, three mitigations — **Technical** (sequence or split), **Business** (start the approval conversation 2+ sprints early), **Team** (surface as a risk with an owner). The BA maintains the living map and identifies the **critical path** *before* the sprint, not after — a critical path discovered mid-sprint is a blown sprint.

**Engineering-collaboration touchpoints across the sprint cycle.** The "ready for sprint" checklist above is the **Definition of Ready** contract; pair it with a **Definition of Done** the team owns jointly (code merged, tests passing, observability deployed, doc updated, AC verified — plus eval pass rate and runbook linked for AI stories). Across the sprint, BA/PO carries four standing duties beyond refinement: **DoR gate at planning** (a story that fails the checklist goes back, not in); **mid-sprint dependency unblocking** for the items flagged in the dependency map (the BA owns the chase, not the wait); **UAT script review** — coverage against the AC + error-path + NFR matrix before QA executes, with one row per error path (the happy-path-only matrix is the silent failure); **defect triage** — when defects land, score severity × reach × strategic fit and assign release-blocker / ship-with-known-issue / defer (the same triage shape K 2.D.8 applies to AI defects). For AI features, every step adds eval coverage and fallback behaviour *on top of* this baseline — the AI-feature DoR doesn't replace the generic one.

*(Stakeholder interviews, document analysis, and domain research — the elicitation *techniques* that feed this rhythm — are covered compactly in Materials and Links → BA Technique Notes (**200-PM-BA:Materials**, curriculum repo: `./modules/200-pm-ba/200-materials-links.md`); the practice is in the Deep katas.)*

##### Advanced — Reusable workflows & validation (~60 min, selective)

Intermediate was daily execution; Advanced makes that execution *reusable and validated* — the workflows that turn one-off spec skill into team capability, and the validation discipline that stops you building the wrong thing well. It opens with the hinge that reorders the whole role, then works outward to the loops, prototypes, and reusable assets that hang off it.

###### Write the eval before the spec

**Evaluator-driven requirement definition — the L3 hinge.** Write the eval rubric *before* the feature spec, then structure the spec so the rubric applies. This inverts the QA-comes-last assumption: the eval *is* the acceptance criterion for non-deterministic features. The entire Deep kata series practises this end-to-end.

###### Validation discipline

**The three-stage validation loop.** Run every hypothesis through three stages before committing to delivery:

1. **Synthetic pre-validation** — AI persona panel + assumption stress test. Kills bad hypotheses in hours; refines survivors.
2. **Prototype validation** — a functional prototype + 3–5 real user sessions. Tests usability and the core value moment.
3. **Metrics validation** — a live experiment (A/B, beta, feature flag). Validates at scale with real behaviour.

![Three-stage validation loop: synthetic pre-validation, prototype validation, metrics validation](diagrams/validation-loop-stages.svg)

Most teams jump straight to stage 3 — six-week sprints building something nobody wanted. Underneath sits **Build–Measure–Learn**: each stage is one cycle; "build" means the smallest thing that tests the assumption (a Claude prompt simulating an interview at stage 1; an AI-coded prototype at stage 2; a feature flag at stage 3). **Assumption mapping** sharpens the loop: write the hypothesis explicitly (*"we believe [user] will [behaviour] because [reason], producing [outcome]"*), extract every unproven claim, rank by impact-if-wrong × uncertainty, and make the top three high-impact / high-uncertainty assumptions the discovery priorities.

![Assumption mapping: rank each unproven claim by impact-if-wrong against uncertainty; the high-impact, high-uncertainty quadrant is the discovery priority](diagrams/assumption-mapping.svg)

**Synthetic research — boundary conditions.** Use it to kill weak hypotheses fast, identify which need real-user validation, and explore edge cases. Do *not* use it to replace qualitative interviews, validate willingness-to-pay, prove a solution works, or present to stakeholders as "user research" without flagging it synthetic. The risk: synthetic research confirms the biases in your prompts — ask "what would a frustrated PM think?" and you get frustrated-PM responses. Garbage in, garbage out, but it *looks* like data. Define 3–5 segments; feed each persona + the hypothesis with a stay-in-character prompt; collect across personas and look for shared objections and segment-specific blockers.

**AI-assisted rapid prototyping.** A functional prototype (working HTML/React, not a Figma mockup) can be built in 2–4 hours with a coding agent. The point isn't production quality; it's *real enough to test with* — users interact differently with something that "works." Prototype the core value moment, the onboarding flow, or a controversial UI decision. The human-owned call: deciding *what's worth* prototyping. The limit: AI prototypes have no backend — concept and flow only, never performance or integration. **MVP correction:** an MVP is not v1 with smaller scope — it's the cheapest experiment that disproves the riskiest assumption. If you didn't measure and make a pivot/persevere call, you shipped a small product, not an MVP.

###### Discovery workflows, traceability, and legacy code

**Reusable PM discovery workflows.** Three workflows turn discovery into a habit (full prompts in §2 Materials): **interview synthesis** (auto-transcribe → structure each transcript → synthesise across all N for theme clusters, contradictions, and assumptions the interviews support or challenge — always verify quotes against source); **competitive review mining** (extract recurring pain points, praised features, and gaps from app-store/G2 reviews — public review data skews to frustrated users, so balance with interviews); and the **weekly AI discovery rhythm** (Mon: pull signals; Tue: synthesise into opportunity candidates; Wed: one real user touchpoint — no AI replaces this; Thu: update the opportunity map; Fri: prep sprint inputs).

**Traceability framework design.** Forward traceability (opportunity → spec → design → impl → test → outcome) and backward (code → spec → opportunity); coverage analysis and change-impact analysis are the live uses of the matrix. Every gap-identified requirement gets an edge back to the future-state goal that motivates it — **no orphaned requirements**: if a requirement can't trace to a goal, either the goal is missing or the requirement shouldn't ship. Pair this with **requirements as reusable assets** — spec libraries and templates by feature type, the PROD/BA equivalent of an engineer's rule files.

**Reverse-engineering legacy code into requirements.** One of the highest-ROI L3 workflows, and most teams overlook it. The discipline extracts *intent, constraints, and implicit policies* — not a line-by-line transcription of what the code does (mechanical transcription is the failure mode of the same activity). Practised in the Deep katas.

**Current / future / gap deep-dive.** Treat it as the engine that produces *transformation requirements*, not a documentation exercise. Current-state assessment surfaces the baseline (processes, system inventory, performance, constraints); future-state design names targets in numbers ("p95 < 800ms", not "make it faster"); gap analysis produces the requirement list. AI is good at "what changed"; the BA judges "what matters" — which gaps are worth the transformation cost, which point at unstated needs.

###### Strategy, roadmapping and release

**Product strategy & outcome roadmapping.** Strategy is the set of choices defining where you compete, how you win, and what you will *not* do (product vision · strategic bets · target customer · differentiation · explicit exclusions · success metrics). A strategic bet is falsifiable — *"embedding AI into reconciliation eliminates the dedicated-analyst role in 90% of target accounts"* — or it's a slogan. An **outcome roadmap** (NOW committed / NEXT outcome-level / LATER strategic bet) lists behavioural changes, not features; features are the initiatives *under* each outcome. Never let stakeholders treat "Later" as committed delivery. **Strategy execution reporting** closes the loop: track each strategic bet and its **OKRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) against milestones on a named cadence (monthly roadmap review, quarterly strategy review) and report progress as *outcome movement vs. target*, not features shipped — AI drafts the status rollup from the metrics dashboard, but the PM owns the call on what a movement means and what to escalate.

**Release rollout & product communication (Deep extension of K 2.W.8).** Wide treats the release-comms pack as a single artefact; at Deep level it's a contract with four parts that the PROD/BA owns end-to-end. **Release-scope confirmation** pins what shipped vs. what slipped — every in-scope line tagged with the story that delivered it, every deferred item carrying a reason and a target date. **Two-audience comms split**: delivery leads receive scope + open risks + known-issue summary (action-oriented); business stakeholders receive behaviour change + benefit + dates (outcome-oriented). **Release-note discipline**: every claim traces to a shipped story in the **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) — cut any bullet that doesn't, because release notes that promise behaviour no story delivered set the next release up to fail. **Spec/user-guide update** closes the traceability loop back to the **Opportunity Brief** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-brief`) from the Consulting/SME module, so the next discovery cycle starts from current truth, not last quarter's spec. AI drafts each artefact from the matrix and metrics; the PROD/BA owns the audience calls and signs off the trace check.

**ATX applied to product orgs.** Use **ATX** (Agentic Transformation Framework; course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#atx`) to scope which requirements activities (spec drafting, traceability maintenance, backlog refinement) become agent-led first, and which stay human-owned because of the decisions they carry.

###### Specify, assess options, and recommend

**BA solution-design work** (consulting-heavy engagements; PM-owned with BA support in product companies) — the work between "spec is ready" and "Architecture takes over":

- **Specify & model the solution** — solution specification, future-state process, UX architecture, integration requirements, business-rule implementation specs, data-flow modelling, performance specification. The BA specifies the *requirements of* the architecture, not the architecture (that's the Architecture module). Anti-pattern: a "solution specification" that re-summarises the spec with no new business content.
- **Assess solution options** — score each option across **business fit · TCO · risk/benefit · organizational impact · implementation feasibility** in a weighted decision matrix, with weights agreed *before* scoring (or stakeholders re-weight after seeing scores). Always evaluate at least three options — even a "do nothing" baseline surfaces the cost of the status quo. TCO is where AI helps most: it forces enumeration of the non-obvious costs (training, change management, decommissioning, lock-in).
- **Recommend a solution** — the artefact most often shown to a steering committee: executive summary · business case (NPV/IRR/payback if quantifiable) · risk register with named owners · implementation roadmap · change-management plan · success metrics · approval ask. Each financial assumption must be falsifiable and tied to a measurable input — *"revenue lift of 15%" with no driver* survives the approval meeting and falls apart at the 6-month review.

*(Additional PM-breadth topics — GTM/launch ownership, PLG motions and the activation "aha moment", and tech-debt as a product decision — are summarised in Materials and Links → PM Breadth & Rollout Notes (**200-PM-BA:Materials**, curriculum repo: `./modules/200-pm-ba/200-materials-links.md`).)*

##### Expert — Production readiness & governance (~30 min, selective)

Advanced made the work reusable; Expert makes it *governable and systemic* — the move from doing PROD/BA work well to designing the system that does it.

###### Spec quality infrastructure

**Spec quality as a gated pipeline.** At Expert level a spec doesn't reach engineering without passing eval criteria — the spec-quality gate an **AI Factory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) treats as delivery infrastructure, not team hygiene:

- **Spec quality evals** — rubrics that grade *specs* before they ship (**LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) for spec quality is real and useful).
- **Eval gates in the requirements pipeline** — **eval-gated** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#eval-gated`) handoff: a spec that fails the rubric goes back, not forward.
- **Spec versioning & drift detection** — track when AI-iterated specs drift from original intent.
- **Non-deterministic AC patterns** — precision/recall thresholds, behaviour bands, **golden-set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) conformance — the patterns the Deep katas build.
- **Compliance & audit** — traceability for regulated industries, where the chain *is* the audit evidence.
- **Operational metrics for PROD/BA work** — spec-to-merge time, rework rate, eval pass rate, post-ship outcome lift. The role measures itself the way it asks QA to measure features.

![Spec quality as a gated pipeline: a draft spec passes an LLM-as-judge eval rubric before reaching engineering — pass proceeds to the build, fail returns to refinement](diagrams/spec-quality-gate.svg)

###### Context architecture

**The PM Context Pack.** At L3, the quality of PM work is limited by the quality of context you bring to AI. The Context Pack (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) holds product context · discovery context · delivery context · constraints context and becomes a system prompt so every AI interaction starts from the right place — you stop re-explaining the product. Build once, update weekly.

**Team AI Operating System — the shared context repo.** At L1/L2 each person has private prompts; there's no shared AI layer. At L3 the team operates on a version-controlled directory loaded into AI context — and the PM is the right person to architect it, because product context is the foundation everything builds on:

```
/context   product.md · discovery.md · users.md · metrics.md
/specs     [feature].md — PRD per feature
/decisions [decision].md — Decision Memory entries
/design    principles.md · system.md
/research  [date]-[topic].md
onboarding.md — what a new teammate reads first
```

![Team AI context repo structure: /context, /specs, /decisions, /design, /research with named owners](diagrams/team-context-repo.svg)

Ownership: PM owns `/context` and `/specs`; Designer owns `/design`; Engineering owns ADR-equivalents in `/decisions`; everyone contributes to `/research`. The PM is the **editorial gate** — publish to the shared repo only when a hypothesis is *validated*; publishing half-baked hypotheses makes the team's AI cite them as decisions. Context hygiene: one source of truth per topic; dated research; rationale not only decisions; short files over long; PM reviews monthly.

###### From episodic to continuous discovery

**Discovery as a system, not an event.** The biggest L2→L3 gap isn't tools — it's whether discovery is *continuous* or *episodic*. The L3 PM maintains a living opportunity map, assumptions log, research repository, hypothesis backlog, and metrics dashboard. A **minimal Discovery Agent** (Zapier/Make ingestion + a Claude prompt over the weekly batch) processes app-store reviews, support-ticket themes, NPS/CSAT, competitor changelogs, and usage data into a weekly batch of top signals and assumption violations — 30 minutes of PM review instead of 4 hours. It's a filter that tells you where to point your interview capacity, not a replacement for interviews.

###### Owning the system beyond the features

**Killing features & PM as system architect.** Shipping is celebrated; killing is career risk — which is why products accumulate features no one uses. At L3 the PM makes the case with evidence (12-month usage + maintenance cost + strategy fit), proposes a migration path before announcing, and documents the kill in Decision Memory. At the top level the PM designs the discovery-to-delivery system itself, not only the artefacts inside it: artifact-chain design (what format lets Design start without a call), AI-handoff design (which tool each role uses and where output gets human-reviewed), and feedback-loop design (how a failing Engineering test signals a flawed spec assumption).

**Cross-product landscape & coordination.** At Expert level the PROD/BA owns spec coherence *across* products, not only within one. Map the ecosystem the feature lives in: integration points and shared data contracts with adjacent products, capability overlaps (where two teams are quietly building the same thing), shared customers whose journey spans products, and dependencies that cross team boundaries. The L3 move is to treat other products' specs and **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) as inputs — an agent can diff your spec against an adjacent product's to surface overlap and contract conflicts before they reach integration. The human-owned call is coordination: when two roadmaps collide, who re-sequences. This keeps the cross-product picture the **Opportunity Brief** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-brief`) from the Consulting/SME module flagged coherent all the way into the spec.

#### Anti-Patterns at Depth

- Letting an agent generate a full backlog from one opportunity brief — volume without grounding.
- Co-creating specs with AI but skipping the "challenge my framing" step — AI biases toward agreement.
- Synthetic users that *mirror* the team's assumptions instead of *stressing* them.
- Reverse-engineering legacy code into line-by-line transcriptions with no business intent surfaced.
- Evaluator loops that grade *output* without grading the *spec* — bad specs produce reliably bad output.
- **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) as a write-only artefact no one ever reads.
- Skipping the confirmation phase — multi-source elicitation outputs treated as finished; hidden contradictions surface in engineering.
- AI-drafted stakeholder matrices accepted as final — AI cannot decode organisational politics.

#### Human-Owned Decisions (non-negotiable)

- **Scope and trade-offs.**
- **Prioritisation** — frameworks rank; the PM decides.
- **Ethical boundaries** on what features get built.
- **Final acceptance** of a spec as ready to ship.
- **Which AI capabilities the product offers** (Architecture confirms feasibility; runtime autonomy is the Architecture module's call).
- **Killing a feature** — evidence informs; the PM owns the call and the user communication.
- **Strategic bet selection** — what we will *not* do.
- **OKR setting** — AI drafts; the PM owns the call on the right outcome to commit to.
- **Interpretation of metric movement** — AI describes what changed; the PM decides what it means for the spec or roadmap.

#### Real Delivery Examples to Reference

- **Meridian (Case A) stock-availability predictor** — an executable spec for the click-&-collect availability feature with an embedded **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`): factuality gate, a phantom-stock ceiling (≤ 2%), and a fallback contract when the predictor is unavailable. The eval rubric ships *with* the spec, not after.
- **Kepler (Case B) legacy-app reverse-engineering** — requirements recovered from one of the owner-less legacy claims apps into intent + business rules + a **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`), not a line-by-line transcription of the code. Shows the highest-ROI BA workflow on a brownfield system.
- **Decision Memory a downstream role actually consumes** — a `/decisions/` entry for a Meridian scope cut (Options / Rationale / Reversibility / Review trigger) that an Architecture or QA agent reads in place to understand *why* a capability was deferred.
- **Synthetic-user validation walkthrough** — a Meridian rebooking-flow hypothesis run through an AI persona panel (3–5 segments) that killed two weak assumptions before a prototype was built — paired with the note on where synthetic signal stops and a real user session is required.

#### Key Messages / Ideas

- A bad spec produces fast garbage. AI amplifies clarity *and* ambiguity.
- Spec quality compounds downstream: ambiguity introduced at spec time propagates through design, implementation, and tests.
- **Evaluator-driven requirement definition is the L3 hinge — define the eval before the feature, not after.**
- **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) is how a team's reasoning compounds across quarters instead of evaporating.
- Spec libraries are to PROD/BA what rule files are to engineers — the artefact that turns individual skill into team capability.
- Reverse-engineering legacy code into requirements is one of the highest-ROI L3 PROD/BA workflows; most teams overlook it.
- **The Expert move is from doing PROD/BA work well to designing the system that does it** — spec-quality gates that stop a bad spec reaching engineering, a shared context repo every agent reads from, discovery that runs continuously rather than per-project, and spec coherence held across products, not only within one feature.

#### Outcomes

By the end of Deep Theory, the PROD/BA specialist can:

- Write an executable spec with falsifiable acceptance criteria and embedded eval criteria.
- Build a reusable spec-generation prompt or small agent for their team's format.
- Design and apply an eval rubric for spec quality itself.
- Run AI-assisted backlog refinement and **synthetic-user** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#synthetic-persona`) validation.
- Draft an AI-assisted backlog estimate that names the past-velocity data it's grounded in, with confidence bands.
- Apply **ATX** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#atx`) or a similar framework to decide which requirements activities move agent-first vs. stay human-owned.
- Reverse-engineer a legacy module into a requirements document with intent and traceability.
- Set up a **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) practice their team will actually use, and design a small **traceability** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) framework naming forward and backward edges.
- Read a one-week metrics dashboard, name the **AARRR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#aarrr`) stage with the biggest drop, and propose one falsifiable hypothesis about the cause.
- Run a 20-minute **Nielsen** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nielsens-10-heuristics`) heuristic review on one user flow and produce three usability ACs tagged to the heuristics they reference.
- Map five assumptions on one feature, rate each by impact × uncertainty, and assign the top three to a validation stage (synthetic / prototype / metrics).
- Draft an **OKR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) set (1 objective, 3 KRs) and identify which KRs are output-KRs vs outcome-KRs.
- Write one Decision Memory entry in full format, classify it as 2-way or 1-way door, and run a 30-minute pre-mortem.
- Pick the right prioritisation framework (**MoSCoW** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#moscow`) / **Kano** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#kano-model`) / **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) / **ICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ice`) / **Opportunity Scoring** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-scoring`)) for a given scenario with rationale.
- Decompose one epic into 3–5 user stories that pass **INVEST** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#invest`); split an oversized story by user role or workflow step (not by technical layer).
- Surface and classify dependencies for a 5-story sprint (technical / business / team) and identify the critical path before commit.
- Build a weighted decision matrix comparing 3 solution options across business fit / TCO / risk / org impact / feasibility, with weights agreed before scoring.
- Draft a recommendation artefact (business case + risk register + roadmap + change-mgmt plan + approval ask) with falsifiable financial assumptions.
- Build a **PM Context Pack** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) and use it as a system prompt; design a minimal team context-repo with named owners.

![Deep Theory recap — the spec is the human–agent contract; make "working" measurable and gate the release on the eval — plus the seven specialist takeaways: evaluator-driven definition as the L3 hinge, Decision Memory compounding reasoning, spec libraries as team capability, reverse-engineering legacy code, and designing the system that produces specs](diagrams/deep-recap.svg)
