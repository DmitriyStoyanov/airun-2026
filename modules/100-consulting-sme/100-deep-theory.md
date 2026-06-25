### 1.2 — Deep Theory

#### Why This Matters for You

This is how the L3 role works for a consultant or SME. Wide Theory established the basic concepts: the four risk gates and the distinction between commodity and novel opportunities. Deep Theory turns those concepts into an actionable playbook. You stop writing slides that decay the moment they are presented and start building **discovery-as-asset** — codified, version-controlled knowledge that compounds across engagements and retains its value long after you've closed the project.

The bottom of the consulting pyramid — rote research, template-filling, slide-deck production — is exactly what large language models do well. If your business model relies on selling those commoditized deliverables, your margins compress quickly. The value that survives is human-in-the-loop: **judgement**, **calibration**, **context curation**, and **building artefacts that ensure the next engagement starts at a higher baseline**. This Deep path trains you on the surviving side of that line.

#### Goal

After this Deep Theory you can run AI-native discovery as a repeatable capability, produce reusable version-controlled artefacts, and use the **Agentic Transformation Framework (ATX)** as the structural spine when the engagement model supports it.

#### Time

~180 min.

#### Audience

Consultants, SMEs, principal consultants, and solution architects in discovery roles.

#### Prerequisites

Completion of Wide Theory and a working familiarity with at least one discovery framework (such as Continuous Discovery, Jobs to be Done (JTBD), Design Thinking, or Wardley Mapping).

#### Must Cover

> **Key Principle:** The output of L3 discovery is a reusable, version-controlled asset that compounds across engagements. It is not a slide deck that decays.

Deep Theory teaches a single capability at three distinct depths, using the **Agentic Transformation Framework (ATX)** as the spine running through all of them.
- **Intermediate** is the mandatory core. It defines the execution chain you always consider, then scales the depth by engagement type, duration, access, team structure, and SME capacity.
- **Advanced** elevates those one-off outputs into compounding assets and introduces the build side.
- **Expert** provides the tools to make both a single brief and an entire transformation programme defensible.

Read the layer that matches your current practice — but remember that Intermediate is the baseline everyone must master.

This section covers:
- **Intermediate — AI-native execution:** The sequential execution chain: ATX vocabulary, context-engineered prompts, planned multi-source research, synthesis, current-state baselines, the 14-field opportunity brief, and tiered six-gate risk evaluation.
- **Advanced — reusable workflows and validation:** Discovery-as-asset (context packs, Decision Memory, the Discovery-to-Backlog pipeline, and cross-engagement retrieval) along with the build side (Forward Deployed prototyping and the six agent-mapping artefacts).
- **Expert — production readiness and governance:** What makes a brief and a transformation programme defensible (provenance, eval rubrics, Responsible-AI frameworks, governance, cost control, and self-financing economics).

This is the depth that takes you from *recognizing* good discovery to *producing* it — the reusable, version-controlled assets the rest of the SDLC builds against, at a grade a CIO can act on.

![Deep Theory taught at three depths — Intermediate is the mandatory core (the execution chain scaled by engagement type and constraint), Advanced turns one-off outputs into compounding assets and adds the build side, and Expert makes a single brief and a whole programme defensible; read the layer matching your practice but master Intermediate first](diagrams/atx-depth-layers.svg)

#### Key Messages / Ideas

- **Discovery as a compounding asset:** version-controlled assets that compound across engagements, not slide decks that decay. Every tool and technique below serves this goal.
- **ATX is the vocabulary of discovery:** It converts cognitive work into safe, costed, and governed digital labour. The Deep katas will walk you through its Blueprint end-to-end.
- **Six risk gates, not four:** model risk and data/ethical risk are first-class gates, not optional appendices.
- **Scale the operating model deliberately:** full L3 belongs on strategic, regulated, AI-heavy, or long-running work; smaller engagements get a documented floor, not silent omissions.
- **The human-owned core:** Deciding what stays human is the hardest L3 skill. AI can handle the breadth, but you must own problem selection, ethics, and final framing.

#### Structure (Intermediate → Advanced → Expert)

##### Intermediate — AI-native execution

*The Thread — **Execution chain** (I1–I7): Establish vocabulary → Ground prompts → Run planned research → Synthesise into findings → Define the current-state baseline → Package the opportunity brief → Evaluate against the right-sized gate set.*

The Intermediate layer is a sequential chain. The order matters; the depth changes. On short fixed-scope work, run the same chain as a lean pass. On strategic, regulated, AI-heavy, or long-running work, run the full artefact set. The failure mode is skipping links silently because onboarding, system access, or stakeholder availability consumed the discovery runway.

![The seven-link Intermediate execution chain, run in order — ATX vocabulary, context-grounded prompts, planned research, synthesis, current-state baseline, the 14-field brief, and the six-gate evaluation; each link feeds the next and skipping one leaves the next with nothing to stand on](diagrams/intermediate-execution-chain.svg)

**I1. The Agentic Transformation Framework (ATX) — foundational vocabulary.**

ATX is EPAM's structured methodology for converting cognitive work into safe, reliable, and cost-effective **digital labour**. This module walks you through the ATX Blueprint end-to-end. The vocabulary below is the substrate you will use in every Deep kata:

- **Digital labour (the third factor of production):** Historically, enterprises scaled through deterministic software and human labour. Agents represent a third factor: they absorb cognitive load, reason over unstructured inputs, and act with a degree of autonomy. They scale like software, but you govern them like a workforce. Crucially, agents are **statistical, not deterministic**: you engineer their reliability through design, testing, and guardrails, rather than assuming it from code.
- **Cognitive work vs processes:** Traditional automation (ERP, RPA, BPM) targets *processes* — sequences of activities with stable inputs and outputs. Cognitive work lives in the gaps: interpretation, judgment, exception handling, reconciling partial truths, and translating between system records and human intent. ATX changes the unit of analysis: it doesn't automate processes, it decomposes and recomposes cognitive work.
- **Lived work vs documented work:** Every enterprise operates in two modes: *documented* (SOPs, swimlane diagrams) and *lived* (how work actually happens when systems are slow, data is missing, or customers behave unexpectedly). **Agentic value lives in the gap between the two.** If you build agents from documentation alone, you are building them for an imaginary organization. ATX requires you to elicit lived processes through interviews, shadowing, and case walk-throughs.
- **Jobs to be Done (JTBD):** This is ATX's atomic unit of delegation — a *cognitive contract*, not a simple task. For example, "resolve a billing dispute" is not "update an invoice." It involves understanding intent, validating identity, reconciling data, applying policy, choosing a resolution path, and communicating a decision. A JTBD decomposes work by asking: what must be decided vs executed? What is knowledge-bound, rule-bound, or exception-bound? Which systems and data sources participate?
- **Cognitive Zones and Cognitive Breakpoints:** Within a single JTBD, cognitive effort is not uniform. **Cognitive Zones** cluster similar activities (e.g., intent recognition, authentication, diagnosis, resolution, documentation). Each zone has its own data dependencies, error tolerances, and latency constraints. **Cognitive Breakpoints** are the handoff points (user-to-agent, system-to-human, rule-to-judgment) where agents create either disproportionate value or disproportionate risk. Mapping these zones and breakpoints converts vague "complexity" into a precise cognitive topology.
- **Cognitive Load Map:** An 8-dimension pre-classification sheet. For each micro-task in a JTBD, you score High, Medium, or Low on: *Cognitive Load, Input Structure, Decision Determinism, Exception Frequency, Turn-Taking Degree, Latency Constraint, Compliance/Risk Sensitivity,* and *Tool/API Availability*. You build this map before assigning any agent archetype; it provides a defensible classification of complexity.
- **Five canonical delegation archetypes:** These are design choices, not maturity levels. You will run these stable operating modes in parallel:
  1. *Human Only:* Required for tacit knowledge, ethical decisions, or irreversible actions.
  2. *Human-led + Automation Support:* Rule-bound tasks where tools accelerate the work, but judgment remains human.
  3. *Human-led + Agent Support:* The agent provides synthesis and recommendations, but the human makes the final decision.
  4. *Agent-led + Human Oversight:* Execution is delegated to the agent, but human supervision is mandatory.
  5. *Fully Agentic:* Autonomous execution within strictly defined bounds.
  
  *Note:* Collapsing this to three tiers (agent-led, agent-assisted, human-only) hides the most useful intermediate states.
- **Suitability Gate:** This is your anti-pattern check. If a task can be solved completely with static rules, RPA, or a script, **do not build an agent**. Agents are for non-deterministic work, not for adding engineering overhead. Disqualify a task if: (1) it is fully solvable with deterministic rules, (2) it requires tacit human judgment with no structure, (3) critical data or integrations are unavailable, (4) it carries extreme compliance risk with no human-in-the-loop (HITL) design, or (5) it fails to meet the volume-and-value floor.

![ATX task classification — score each task on the eight cognitive-load dimensions (cognitive load, input structure, decision determinism, exception frequency, turn-taking degree, latency constraint, compliance/risk sensitivity, tool/API availability), then assign one of five delegation archetypes from Human Only to Fully Agentic — design choices, not maturity levels](diagrams/atx-task-classification.svg)

**I2. → Context engineering for discovery: prompts grounded in client/industry context, not generic.**

With the vocabulary fixed, the next move is to ground it: every prompt the discovery runs should carry real client and industry context, not generic framing. Context engineering is the breakout AI capability of 2026 — Gartner has declared *"context engineering is in, prompt engineering is out"* and predicted it will appear in 80% of tools for building AI applications by 2028. The context that matters for discovery:

- **Client context** — strategic priorities, constraints, political map, recent history, named decision-makers.
- **Industry context** — value drivers, regulatory regime, segment definitions, competitive landscape, terminology, canonical workflows and KPIs.
- **Engagement context** — what's already been decided, what's explicitly out of scope, success criteria.
- **Source curation** — the trusted source list and *anti-sources* (vendor blogs treated as sales material).

Practical pattern: a Claude Project / NotebookLM workspace per engagement, pre-loaded with the industry context pack, client context, and engagement charter. Every prompt within the workspace inherits the context; the team stops writing the same scaffolding into every chat.

**I3. → AI-assisted research workflows: planned phases, parallel queries, explicit synthesis stages.**

Grounded prompts are the input to a planned research workflow, not a substitute for one. The L2 pattern is *"open a chat, ask the model your question, copy the answer."* The L3 pattern is a planned workflow with explicit phases, each producing artefacts the next phase consumes:

1. **Frame the research question** — written in human language *before* any prompt. Specifies what decision the research informs, what would change the decision, what's already known, what would be a credible answer. If the team cannot write this in 5–10 minutes, the question is not yet ready for AI assistance.
2. **Decompose into parallel searches** — three to five distinct angles run in parallel rather than one omnibus query. Parallel queries surface contradictions that an omnibus query smooths over.
3. **Choose the right tool per angle** — Deep Research (OpenAI / Perplexity / Gemini / Claude) for cited, multi-source synthesis where provenance matters; tactical search for date-sensitive facts; NotebookLM / Claude Projects for internal-document synthesis; agentic crawlers for monitoring jobs.
4. **Triangulate before synthesising** — review the citations, not the summary. The summary is a draft hypothesis; the citations are the actual material.
5. **Synthesise with three passes** — themes (with verbatim quotes), tensions/contradictions, *what is missing or unrepresented*. Do not conflate the passes.
6. **Validate with a human reader** — a domain SME reviews the synthesis, not the raw inputs; their disagreement is the load-bearing signal.

The L3 cut is that this workflow is *named, repeatable, and versioned* — not improvised per engagement.

**I4. → Synthesis patterns: clustering, theme extraction, contradiction surfacing, source triangulation.**

The research workflow produces a corpus; synthesis is what turns the corpus into findings. Four distinct techniques, often run in sequence on the same source corpus:

- **Clustering** — group sources by stance, segment, or claim. The clustering itself is a finding (*"three sources say A, twelve say B, the three that say A are all from one vendor"*).
- **Theme extraction** — recurring patterns *across* clusters, with verbatim quotes attached. Every theme carries 2–3 source quotes that produced it, not only the theme name.
- **Contradiction surfacing** — explicit pass on *where do these sources disagree, and why*. The disagreement is usually where the strategic insight lives. Most AI synthesis averages contradictions out; the L3 move is to preserve and resolve them.
- **Source triangulation** — for each load-bearing claim, ask: *do I have three independent sources that confirm this, or one source repeated across three citations?* Many AI-cited claims chain back to a single original source.

Diagnostic: pick any sentence in the output, ask the model *which sources support this and where do they disagree*, and judge the answer. If the model can't trace the sentence back to specific sources, the sentence is a hypothesis, not a finding.

**I5. → Current-state assessment: the baseline the brief measures against.**

Findings tell you what's true; they don't tell you what it costs to leave it alone. Before the brief can claim *"+30% on time-to-resolution,"* someone has to write down what time-to-resolution is today — the as-is process, the volume, the FTEs, and the baseline KPIs the opportunity proposes to move. That is the **current-state assessment (CSA)**: a structured snapshot of the function as it runs now, with each pain point and gap tied to a *named KPI deficit* — which KPI sits below benchmark, by how much, costing how much per quarter. The CSA runs *before* the opportunity is framed, not after: it is the discovery activity that turns *"things feel slow"* into a measured baseline the rest of the brief is accountable to.

Skip it and two of the fourteen brief fields lose their footing. The value hypothesis (field 3) and ROI hypothesis (field 5) float free of any baseline — *"move the outcome by [amount]"* from what starting number? — and the no-AI baseline (field 12) has nothing concrete to compare against. Deep kata K 1.D.2 builds the compact version: process map · pain points cross-checked against industry benchmarks · tooling / data / org gaps · a named KPI deficit per gap. The L3 discipline is that deficit number — a CSA whose gaps read *"low automation"* tells no one what to fix; a CSA whose gaps read *"no auto-categorisation → AHT 18 min vs benchmark 11 min → ~€350k/quarter"* hands the brief its baseline, its target, and its measurement method in one line.

**I6. → The opportunity brief as the canonical discovery artefact (14 fields).**

Findings are not a deliverable until they are packaged. The brief is the package — it closes out discovery and opens PROD/BA. One page (sometimes two), version-controlled, structured so each downstream role can find what they need:

1. **One-line vision** — what the world looks like when this works.
2. **Problem framing** — the specific pain, the affected segment, current workarounds, what's explicitly out of scope.
3. **Value hypothesis** — *"For [segment], we believe that [solution] will move [outcome] by [amount] within [horizon] because [mechanism]. We will know we are wrong if [signal]."*
4. **Value-hypothesis blind spots** — what was validated, what was assumed, which user groups were not consulted, what evidence would invalidate this later.
5. **ROI hypothesis** — named business outcome (revenue / cost / risk / time-to-X / NPS) with baseline, target, horizon, sensitivity assumptions.
6. **Change-management dependencies** — who must change behaviour, what training is required, whether change management is funded, who owns adoption after delivery.
7. **Six-gate risk evaluation** — for each gate: dominant question, evidence on hand, cheapest test that would resolve the residual risk, pre-defined pass/fail threshold.
8. **Feasibility tier** — explicit verdict (demo / POC / operationally feasible) and the conditions that produced it.
9. **Legal & procurement timeline** — review timeline, contracting, data-sharing approvals, procurement constraints, whether the planned delivery date is realistic.
10. **Commodity-vs-novel positioning** — which components are commodity (consume), product (buy/configure), custom-built (build where differentiating), or novel (build, accept risk).
11. **Responsible-AI section** — opportunity-specific bias / contestability / traceability / environmental-cost / displacement risks, with mitigations named.
12. **No-AI baseline** — explicit statement of the do-it-without-AI alternative and why it is worse.
13. **Source trail** — provenance for load-bearing claims; AI-synthesised vs human-validated marked.
14. **Decision Memory link** — the entry that records the decision to pursue, who agreed, what was deferred, what triggers reopening.

![The 14-field opportunity brief grouped into five clusters — frame the problem, quantify the value, pressure-test the risk, position and bound, and make it traceable; the canonical discovery artefact a downstream stage can act on without re-running discovery](diagrams/opportunity-brief-anatomy.svg)

The brief starts from one standard template. Do not let ten similar teams create ten local variants and then try to reconcile them after delivery. The starter template needs enough fixed structure to support retrieval and comparison, and enough extension space to fit different project types: required fields, optional-depth fields, engagement-tier notes, and a place to record what was not validated.

**Eval criteria for the brief itself — the L3 quality bar.** Could a PROD/BA write acceptance criteria from this without re-doing discovery? Could Architecture defend its build-vs-buy call against the no-AI baseline? Could Compliance find the EU AI Act risk-tier classification without asking? Could Finance pressure-test the ROI hypothesis using the assumptions named? Could a stakeholder who wasn't in the room understand the trade-offs? Does the brief name what was *not* validated on the value gate? Does the feasibility verdict name its tier? Does the viability section name the legal & procurement timeline? Does the usability section name change-management dependencies? If any answer is *no*, the brief is not done.

**I7. → Six-gate risk evaluation with AI assistance.**

A packaged brief is a claim, not a verdict — the six-gate evaluation is the last Intermediate step, the one that decides whether the claim survives. In practice, the review is tiered. Full six-gate evaluation belongs on strategic, regulated, AI-heavy, high-investment, or long-running engagements. Shorter engagements run a prioritised gate review: identify the binding gate, pressure-test the 1–2 gates most likely to kill the opportunity, scan the others for red flags, and record what was not validated because of time, access, or scope.

Use the gate-depth floor below when time or access is compressed:

| # | Gate | Lightweight floor | Full L3 depth |
|---|---|---|---|
| 1 | **Value** | Mandatory: name the target segment, the outcome, the blind spots, and the evidence that would invalidate the bet. | Quantified value hypothesis with baseline, target, horizon, user evidence, excluded segments, and falsification signal. |
| 2 | **Usability** | Mandatory when user behaviour changes; otherwise scan for adoption, trust, and training risks. | Journey / workflow evidence, trust-calibration risks, recovery paths, training needs, and adoption owner. |
| 3 | **Feasibility** | Mandatory when data, integration, latency, or model quality is uncertain. | Feasibility tier (demo / POC / operational), technical spike plan, data access proof, integration path, and fallback. |
| 4 | **Viability** | Mandatory when legal, procurement, budget, or timeline can kill the work. | Legal and procurement timeline, budget route, contracting constraints, unit economics, and delivery-date realism. |
| 5 | **Model Risk** | Mandatory for every AI-native opportunity: name the no-AI boundary, human review point, and cheapest evaluation test. | Drift plan, hallucination threshold, gold-set owner, edge-case suite, fallback behaviour, and retirement criteria. |
| 6 | **Data / Ethical Risk** | Mandatory for every AI-native opportunity using client, personal, regulated, or decision-affecting data. | Provenance, consent / licence basis, representativeness, affected groups, contestability, exclusion list, and mitigations. |

The AI-assisted pattern per gate stays the same: feed the AI the opportunity, the available evidence, and a prompt that takes the role of a sceptical reviewer — *"What's the strongest case that this opportunity fails [gate]? What evidence would I need to be convinced? What's the cheapest test that produces that evidence?"* The AI generates challenges; the human decides which are real, which tests to run, what the pass/fail threshold is.

In AI-native discovery, extend the canonical four with two more. Each gate carries a concrete checklist of what the brief must answer, not a generic principle.

- **Model Risk** — drift monitoring plan (input distribution, output quality, fairness drift, cadence, alert thresholds) · hallucination tolerance threshold for *this* use case · human review workflow (sampling rate, reviewer, escalation, feedback loop) · gold-set evaluation (owner, refresh cadence, retirement criteria, treatment-vs-control method) · edge-case testing (the 5% that breaks naive systems, versioned test suite) · fallback behaviour (refuse / hand-off / degrade to non-AI) · **criteria for when AI should *not* be used at all** — named conditions disabling the AI path. Even the lean review must name this no-AI boundary. *Diagnostic: if the model is wrong, how do we know, how quickly, what's the cost, and what stops it from happening again?*
- **Data / Ethical Risk** — provenance, consent basis, licence terms · representativeness across population the system will act on · who could be harmed by errors, framed by specific group not *"users"* · contestability and recourse (can people understand decisions, challenge them, seek human review) · what data *cannot* be used (the exclusion list) · ethical risks specific to *this* opportunity (not generic fairness language).

One-line discipline applies to both gates: **generic compliance paragraphs do not pass the gate; opportunity-specific named risks with named mitigations or named deferrals do.** A full L3 brief examines all six gates. A lightweight brief can scan some gates at lower depth, but it is incomplete unless it names the gate depth, the unvalidated assumptions, and the reason for the omission.

##### Advanced — Reusable workflows and validation

*The thread — two halves. **Asset half** (knowledge that compounds): context packs → Decision Memory → their pipeline → lightweight versions → metrics → rigour bar → storytelling → retrieval. **Build half**: forward-deployed prototype → why pilots fail → control planes → agent mapping → the five agent elements.*

The Advanced layer has two halves. The first is *discovery-as-asset*: the artefacts that make knowledge compound across engagements rather than decay — context packs, Decision Memory, the pipeline that connects them, the validation that keeps them honest, and the retrieval layer that makes them findable. The second turns to the build side — Forward Deployed Engineering, and the ATX agent-mapping vocabulary a transformation pack is specified in. Take the asset half first.

**A1. Discovery-as-asset: building reusable industry context packs.**

An industry context pack is the SME's compounding asset. The L2 SME holds the knowledge in their head; the L3 SME has codified it into a queryable, version-controlled bundle. Anatomy of a vertical pack:

Start from one published starter template. The template is the control point that prevents ten engagement teams from creating ten incompatible pack formats. It should carry a stable core — terminology, workflows, KPIs, failure modes, source trail, owner, refresh trigger — plus extension sections for regulated domains, data-heavy work, or unusual client constraints. Too much template turns into ceremony; too little invites local invention. The right shape lets teams shorten sections without changing the underlying structure.

![A standard discovery starter template with a stable core, optional-depth fields, extension sections, and a place to record what was not validated so teams can right-size without creating incompatible variants](diagrams/starter-template-anatomy.svg)

- **Regulatory map** — regulators, rules, enforcement patterns, recent precedents (with effective dates and refresh triggers).
- **Canonical workflows and KPIs** — the 20–30 workflows that define how value is created, with KPIs each workflow moves and integration points each touches.
- **Terminology and ontology** — the vocabulary practitioners use, so AI tools speak the domain language; 1–2 sentence entries with a worked example.
- **Integration map** — typical systems-of-record (SAPs, Epics, Murex installations), data sources, data-quality gotchas, common ETL failure modes.
- **Known failure modes and edge cases** — the 5% of situations that break naive systems, with concrete examples.
- **Recent customer research** — synthesised into JTBD / OST shape; refreshed on cadence.
- **Reference analysis** — analogous solutions and industry examples this segment has seen before (what worked, what failed, what was learned). Maintained as a named field in the pack, refreshed on engagement entry.
- **Decision rules for recurring edge cases** — the heuristics the SME would apply, captured so a model can apply them under SME oversight.
- **Anti-sources** — vendor whitepapers and analyst reports the firm treats as marketing rather than research.

Horizontal context packs are structured similarly but cut across industries — accessibility patterns, security threat models for AI systems, design system primitives, financial modelling templates, change management playbooks. Horizontal packs travel; vertical packs deepen.

L3 cadence: each pack has a named owner, a quarterly refresh schedule, an explicit retirement criterion for stale entries, and a usage log. Without these, the pack decays into a wiki nobody opens.

**A2. → Decision Memory mechanics: ADR-shaped, append-only, named consumers.**

A context pack records what the team *knows*; Decision Memory records what the team *decided* — the second compounding artefact, and the one that keeps the first honest. The shape borrows directly from **Architecture Decision Records** (Michael Nygard, 2011): *context → decision → alternatives considered → consequences*. Adapted for discovery decisions and versioned in the repo. Entry contains:

- **Title** — one line, present tense.
- **Status** — Proposed / Accepted / Superseded / Deferred / Withdrawn.
- **Context** — what's true at the moment of the decision.
- **Decision** — what was decided.
- **Alternatives considered** — at least two, with the reason each was rejected; if there's only one option, the decision is not yet a decision.
- **Consequences** — what to expect if this works and if it fails; what becomes harder, what becomes easier.
- **Confidence level** — low / medium / high, with reasoning.
- **Reopening triggers** — what would force a revisit (market shift, eval failure, regulatory change).
- **Named downstream consumers** — who needs to know, in what form, by when.
- **Sources** — the evidence that produced the decision, with links.

The append-only discipline matters: when a decision changes, write a *new* entry that supersedes the original and link them. Never edit an accepted entry. The 2026 evolution worth tracking: AI-facing ADRs (sometimes called AGENTS.md) that encode constraints agents must respect.

![A Decision Memory entry — ADR-shaped and append-only, with fields for title, status, context, decision, alternatives considered, consequences, confidence, reopening triggers, downstream consumers, and sources; a changed decision is never edited but superseded by a new linked entry](diagrams/decision-memory-anatomy.svg)

**A3. → Discovery → Decision Memory → Actions → Backlog as a traceable pipeline.**

Decision Memory does not sit on its own; it is one stage of a pipeline that carries an opportunity from signal to backlog item.

1. Discovery surfaces an opportunity — draft brief with canonical fields.
2. The brief is evaluated against the six gates — opportunities that fail the dominant gate are recorded as *deferred* or *withdrawn* Decision Memory entries, never silently dropped.
3. Survivors become Decision Memory entries with named downstream consumers.
4. Each entry maps to named actions — *validate* (test the dominant residual risk) · *prototype* (build a thin Forward-Deployed prototype on real data) · *defer* (revisit when X is true) · *drop* (with rationale).
5. Only validated opportunities become backlog items, with traceability back through the action, the Decision Memory entry, the brief, and the original signal.

The whole chain is auditable end-to-end.

Handoff quality depends on who continues into implementation. When the same vendor or team carries discovery into delivery, the pipeline can transfer smoothly into design, technical planning, and roadmap work. When a separate implementation RFP brings in a different vendor, some context loss is structural. The pipeline still helps because another team can consume the brief, Decision Memory, source trail, and unresolved assumptions; it does not pretend that written artefacts replace the tacit context of the discovery team.

![The Discovery → Decision Memory → Actions → Backlog pipeline — discovery drafts a brief, the six-gate evaluation passes survivors to Decision Memory (failures recorded as deferred or withdrawn, never silently dropped), each entry maps to named actions (validate, prototype, defer, drop), and only validated opportunities become backlog items traceable back to the original signal](diagrams/discovery-to-backlog-pipeline.svg)

**A4. → Engagement tiers — minimum viable shapes for smaller engagements.**

That full pipeline is the ceiling, and not every engagement has the full downstream team, system access, or runway. The L3 move is not to skip artefacts when budget is tight; it is to produce the **minimum viable version** of each and **document what was deliberately lightened**.

Choose the tier before the work starts, not after the calendar has already collapsed. The decision uses five constraints: engagement duration, client access, team continuity into implementation, available SME capacity, and AI / regulatory risk.

![Decision tree for choosing the discovery operating model from engagement duration, client access, team continuity, SME capacity, and AI or regulatory risk](diagrams/engagement-tier-decision.svg)

| # | Engagement shape | Use this operating model | Minimum artefact set |
|---|---|---|---|
| 1 | **Short fixed-scope / limited access** | Lean pass through the chain; full review only on the binding gate. | One-page brief · value hypothesis with blind spots · prioritised gate scan · Decision Memory entry for omissions · one named KPI baseline or proxy. |
| 2 | **Medium engagement with delivery path** | Full brief for the highest-risk opportunity; lightweight context pack; 1–2 validation checkpoints if scoped. | 14-field brief with tier notes · source trail for load-bearing claims · Decision Memory entries for go/no-go and deferrals · handoff note for the active delivery owner. |
| 3 | **Strategic, regulated, AI-heavy, or long-running** | Full L3 discovery-as-asset. | Full six-gate evaluation · versioned context pack · Decision Memory corpus · retrieval tags · eval-shaped metrics · continuous-discovery owner and cadence. |

**The discipline that makes lightweight work**: every dropped field is recorded as a Decision Memory entry — never silently skipped, never silently re-introduced. Downstream readers can see at a glance what is missing because it was deliberately lightened versus what is missing because it was overlooked. That distinction is the difference between *fit-for-purpose* and *incomplete*.

**A5. → Business metrics analysis and metric trees.**

Whatever you lighten, the business metric is not one of the things you drop. Every brief carries a *baseline*, a *target*, and a *measurement method* for at least one business KPI — not *"this should help"*. KPI options: revenue per segment · cost-to-serve · time-to-X · NPS / retention · regulatory-exposure score · cycle-time variance.

**Metric trees and driver maps** are the deep-work vocabulary. A metric tree decomposes the top-line KPI into the drivers that move it; a driver map identifies which drivers are AI-addressable. The L3 brief names the specific driver the AI capability is moving, not the top-line KPI — because top-line attribution is rarely defensible and almost never causal.

![A metric tree decomposing a top-line KPI such as cost-to-serve into its drivers, with a driver map flagging which are AI-addressable (handle time, rework rate) versus structural (ticket volume, escalation rate); the L3 brief names the specific AI-addressable driver, not the top-line KPI, because top-line attribution is rarely causal](diagrams/metric-tree-driver-map.svg)

**Where ROI work stops here and resumes in Delivery & Management.** The ROI work this module owns is *decision-grade, not accounting-grade*: the opportunity-level ROI sketch (Wide kata K 1.W.7) and the discovery-stage transformation business case (Deep kata K 1.D.8) exist to answer *"is this worth pursuing, and on what evidence?"* — back-of-envelope ranges, sensitivity, eval-shaped measurement, payback. The **ongoing commercial and portfolio finance** — actuals tracking, budget reconciliation, multi-initiative portfolio ROI rollup — belongs to the Delivery & Management module's Financial & Commercial section. The brief's ROI hypothesis is the input that side consumes; it is not a substitute for it. Keep the discovery case lightweight enough to throw away if the bet dies at a gate.

**A6. → Rigour bar — eval-shaped, not adoption-shaped.**

Naming the metric is not the same as measuring it credibly; the rigour bar is what makes the number defensible:

- **Versioned ground truth** — a labelled gold set the SME owns, refreshed on cadence, used to score model performance against the named business outcome.
- **Treatment/control comparison** — with-AI versus without-AI on comparable units of work, randomised at the relevant unit; if randomisation is impossible, a defended quasi-experimental design with named confounders.
- **Sampled human review** — on a defined cadence, a sampled subset reviewed by the SME for accuracy, fairness, edge-case behaviour; the review feeds back into the ground truth.

**The brief never substitutes adoption metrics for eval-shaped numbers.** This is the single most important rigour move a Consulting/SME specialist makes in 2026.

**A7. → Advanced storytelling — rich media, data, and prototype demos.**

A defensible number still has to land with sponsors who will never open the eval harness. The L3 storytelling output combines before/after diagrams (concrete user or business situations, not abstract process maps) · embedded metric visualisations (sparklines, KPI tiles, treatment/control charts) · short prototype videos or interactive sandboxes (60–90 second clip on real data) · one-page stakeholder briefs generated from the same artefact (Finance gets ROI tree; Compliance gets Responsible-AI section; Engineering gets architecture sketch).

**AI is used as a co-author for the visualisation and narrative — not for the data or the strategic claim.** The data is the SME's; the strategic claim is the consultant's; the AI's job is rendering, drafting alternative phrasings, producing variant cuts.

**A8. → Cross-engagement retrieval and reuse — the asset is bounded by whether the next team can find it.**

Context packs, Decision Memory, metrics, and narratives are only assets if the next engagement can reach them — which makes retrieval the capstone of the asset half, not an afterthought. The most common failure of *discovery-as-asset* is not that artefacts aren't produced; it is that they're produced and then **never reached by the next engagement**. The L3 retrieval discipline:

- **Standard tagging schema, published once.** Every artefact carries fixed tags: industry vertical · horizontal domain · risk types · solution patterns · AI maturity tier.
- **Cross-client search that respects IP boundaries.** Tags, problem-shape summaries, framework-level findings, horizontal patterns are searchable; client data, ontology overlays, named stakeholder maps are not.
- **Explicit reuse boundaries.** *Travels across clients*: frameworks, rubrics, prompt libraries, horizontal context packs, generic failure-mode catalogues, role-agent specs. *Stays client-specific*: data, ontology overlays, named stakeholder maps, performance benchmarks against the client's systems.
- **Retrieval as a first-class workflow.** Before a new engagement, the team runs a *prior-art search* against the firm's retrieval layer: have we faced this industry × horizontal × risk combination before, what did we decide, what worked, what failed.

**The value of a context pack is bounded by whether the next engagement can find it. If retrieval depends on knowing the right person to ask, the asset has not compounded — it has been stored.**

![Cross-engagement reuse boundaries — what travels across clients (frameworks, rubrics, prompt libraries, horizontal context packs, failure-mode catalogues, role-agent specs) versus what stays client-specific (data, ontology overlays, named stakeholder maps, client-system benchmarks) — the IP boundary that lets retrieval compound without leaking confidential material](diagrams/reuse-boundaries.svg)

That closes the asset half of Advanced work. The build half starts with the most direct way to resolve a residual risk — stop describing the opportunity and put a working version of it in front of the client.

**A9. Forward Deployed Engineering as discovery.**

**The prototype is the discovery artefact, not a slide about one.** Engineer-consultants embed in the client's data and platforms. The pattern: a small team (Palantir's model: paired *Echo* — deployment strategist; *Delta* — full-stack engineer) deployed against the client's real workflows. The prototype targets the dominant residual risk identified by the brief — usually feasibility or value. The prototype lives in the client's environment, on the client's data, integrated into the client's workflow. Findings feed back into the brief and Decision Memory: validated assumptions, falsified assumptions, new edge cases.

The 2025–2026 enterprise adoption pattern is decisive: Palantir's 85% YoY revenue growth (Q1 2026), OpenAI's Frontier Alliances with BCG/McKinsey/Accenture/Capgemini (Feb 2026), Anthropic's ~$1.5B joint venture with Blackstone, Goldman Sachs and Hellman & Friedman (May 2026), and a sharp rise in FDE-style job postings together mean **the role-shape is the AI-native default for delivery, not a Palantir-only curiosity.**

*Rapid prototyping / vibe coding — what the consultant owns, what they hand off.* The forward-deployed prototype is the L3 instance of *rapid prototyping* (sometimes called *vibe coding* when the prototype is generated end-to-end by an AI coding agent in days). **Consulting/SME owns the framing**: which dominant residual risk the prototype tests, on what real data, against what falsification criterion, with what Responsible-AI guardrails, in what timebox. **Design and Engineering own the build** — the consultant is not the engineer on the keyboard. The cross-role pattern: consulting writes a one-page `prototype-brief.md` (claim, data, platform, minimum behaviour, falsification, timebox, guardrails); design or engineering executes; the result feeds back into the brief and Decision Memory as validated / falsified / inconclusive evidence on the named gate.

**A10. → Spray-and-pray failure modes — what the ATX framework is built to avoid.**

A prototype de-risks one opportunity; the failure rate shows up when teams try to scale from one prototype to a portfolio of agents. The canonical industry-failure numbers underpin every ATX design decision: **~95% of GenAI pilots** deliver no measurable P&L impact (MIT *State of AI in Business 2025*); **46% of PoCs** are abandoned before production; **80%+ of organisations** see no tangible EBIT impact (McKinsey 2025); **88% of pilots** fail to make it from PoC to production (Capgemini).

![Stat panel of the GenAI-pilot failure numbers ATX is built to beat — about 95% of pilots show no measurable P&L impact (MIT State of AI in Business 2025), 46% of PoCs are abandoned before production, 80%+ of organisations see no tangible EBIT impact (McKinsey 2025), and 88% of pilots fail to reach production (Capgemini)](diagrams/pilot-failure-stats.svg)

The six structural causes:

1. **No clear business problem** — misidentified or miscommunicated goals.
2. **Poor data quality** — fragmented, inconsistent, concentrated in individuals.
3. **Pilot paralysis** — no clear path from PoC to production.
4. **Resource underestimation** — especially data preparation and token economics.
5. **Organisational disconnect** — technical teams and business leaders misaligned; a large share of workers report change fatigue.
6. **Technology-first approach** — model fetishism; optimising technical metrics while integration sits in backlog.

ATX addresses all six structurally: starts with business rationale (not technology) · grounds every decision in economics · builds a platform that compounds rather than stacks isolated pilots.

**A11. → Control planes — who controls the agent controls the value.**

If your agent is going to execute tasks, it needs an environment to live and run in — the control plane. Control planes fall into four distinct categories:

| Type | Examples | Use when |
|------|----------|----------|
| **SaaS ecosystem** | Salesforce Agentforce, ServiceNow, SAP | Cognitive work is fully contained within one platform |
| **Hyperscaler platform** | Azure AI Foundry, AWS AgentCore, Google AgentSpace | You need cloud infrastructure, raw model access, and cloud data services |
| **Independent agentic platform** | LangStream, CrewAI, AutoGen | You are orchestrating cross-system, cross-channel agentic workflows |
| **AI Gateway / Proxy** | EPAM DIAL, Portkey, LiteLLM | You need a unified, governed front door to manage access, audit trails, and token cost caps |

**Rule of thumb: if the cognitive work spans more than one system, the agent must belong to the enterprise, not to a specific vendor.** Relying on pre-built agents from SaaS or hyperscaler "agent products" leads to *hidden outsourcing*. This creates sourcing risk, vendor lock-in, limited control, and siloed agents that cannot compound value. An enterprise typically caps human outsourcing at around 30% to preserve resilience and competitiveness. The same logic applies to digital labour: **you hire and train your agents; you don't rent them.**

**A12. → Six artefacts of agent mapping — the mandatory pre-development set.**

Before anyone writes a single line of code, you must specify how the agent will behave. Six distinct artefacts translate a prioritized use case into a formal agent design. Start development without all six and you get scope creep, missed system integrations, and an agent that works in a sandbox demo but fails in production:

1. **Agent Purpose Document:** The foundational contract. It defines the Job to be Done (JTBD), business context, primary objectives, key performance indicators (accuracy, coverage, throughput, cost-per-case, and human-in-the-loop rate), failure modes, the chosen delegation archetype with rationale, and explicit escalation triggers.
2. **Agent Activity Catalog:** A breakdown of every micro-task the agent performs. Each entry specifies the type of activity (Reasoning, Retrieval, Decision, Action, or Generation), the delegation archetype, required data, required tools, and risk level.
3. **Autonomy Matrix (Decision Authority Matrix):** The operational contract between the agent and the organization. It defines four clear bands of authority: *agent decides alone*, *agent acts and notifies a human*, *agent proposes and awaits human approval*, and *human takes over (agent supports)*.
4. **System and Data Inventory:** A detailed map of every system and data source the agent touches. It specifies the required data, access type (read vs read-write), availability, and gaps or risks.
5. **Context Engineering Design:** The agent's memory architecture (in-context, episodic, semantic, or procedural), its retrieval strategy, and the prompt engineering principles it must follow.
6. **Compounding Roadmap with Integration Reuse Matrix:** A plan sequencing the agent waves (foundation → compounding → multi-agent workflows), featuring an explicit table that cross-references integrations against agents with build-or-reuse markers.

![The six mandatory agent-mapping artefacts produced before any code — Agent Purpose Document, Agent Activity Catalog, Autonomy Matrix, System and Data Inventory, Context Engineering Design, and Compounding Roadmap with Integration Reuse Matrix; skipping any one invites scope creep, missed integrations, and agents that pass the demo but fail in production](diagrams/agent-mapping-artefacts.svg)

**A13. → The five elements of an enterprise agent.** Across all six artefacts, every enterprise agent contains the same five core elements: **Purpose, Scope, Context, Tools,** and **Governance**. If an agent lacks any of these elements, it isn't an enterprise agent — it is a naked model invocation.

![The five elements every enterprise agent must carry — Purpose, Scope, Context, Tools, and Governance around a central hub; an agent missing any one is a naked model invocation, not an enterprise agent](diagrams/enterprise-agent-elements.svg)

##### Expert — Production readiness and governance

*The Thread — Two halves and a coda. **Defensible brief** (E1–E6): Context discipline → Provenance → Eval rubrics → Responsible-AI frames → Governance → Cost. **Defensible programme** (E7–E12): ATX Blueprint spine → Compounding → Calibration → Self-financing → Token levers → AI-native operating model. **Coda (↻):** Put discovery on a cadence only when ownership and scope support it.*

The Expert layer focuses on defensibility. The first half makes a single brief defensible to an auditor or a CFO. The second half zooms out to the entire programme: the ATX Blueprint and the economics that decide whether a transformation pays for itself. The layer closes by deciding whether discovery should keep running, who owns it, and how the owner stays close enough to the engagement to be useful.

**E1. Context engineering as engineering discipline.**

At the expert level, context engineering is a rigorous engineering discipline rather than a trial-and-error craft. The core operating principles:

- **The context window is a finite, contested resource:** Sending irrelevant context dilutes the model's attention and degrades the quality of its output. The discipline is *curated context*, not *maximum context*.
- **Tiered context:** structure context into three layers: a base layer (firm principles, Responsible-AI boundaries, and glossaries), an engagement layer (client context and project charter), and a task layer (the specific source bundle for the active prompt).
- **Context staleness is a critical failure mode:** A context pack with a stale regulatory map will confidently produce outdated outputs. For example, the EU AI Act high-risk obligations originally set for 2 August 2026 were politically agreed for a 12–16 month delay in May 2026. Stale context will miss this shift entirely. Tag every entry with a *valid-as-of* date and a refresh trigger.
- **Anti-context:** Explicitly list what the model should *not* use (such as deprecated frameworks, marketing brochures, or confidential client data).
- **Context update cadence:** Refresh industry packs quarterly at a minimum, update regulatory maps immediately upon changes, and archive engagement context when the project closes.

**E2. → Provenance and source-tracking — defensibility.**

Curated context is only as good as its audit trail. Every load-bearing claim in your brief must have at least one source with a date, owner, and direct link. You must clearly distinguish between *AI-synthesised* claims and *human-validated* claims. Grade your sources by quality (e.g., verified internal data > trusted analyst > industry publication > vendor whitepaper), and display that grade next to the citation.

*Diagnostic:* If a regulator or a board member asks for the basis of any claim in your brief, can you produce the source documents in five minutes? If the answer is no, your brief is not defensible.

**E3. → Eval rubrics for opportunity briefs.**

The brief gets the same eval rigour as the AI capabilities it proposes. A candidate rubric evaluates:
- Problem framing clarity, value hypothesis falsifiability, ROI hypothesis specificity, risk-gate coverage (full brief: all six gates evaluated; lightweight brief: dominant gates tested, remaining gates scanned, omissions named), Responsible-AI specificity, presence of a no-AI baseline or recorded deferral, source trail provenance, commodity-vs-novel positioning, downstream actionability, and Decision Memory link.

A score of 8/10 or better is required to proceed to the PROD/BA stage; anything lower goes back for rework.

**E4. → Responsible AI deep dive — named frames so audits are reproducible.**

You cannot evaluate Responsible-AI compliance with vague intentions. You must use named, industry-standard frameworks:

- **NIST AI Risk Management Framework (AI RMF 1.0) and GenAI Profile (NIST.AI.600-1):** The operational spine. It decomposes compliance into *Govern* (roles, policy, accountability), *Map* (context, intended use, affected groups), *Measure* (eval sets, fairness probes, drift detection), and *Manage* (mitigations, incident response, decommissioning).
- **EU AI Act (Regulation 2024/1689):** The regulatory floor for EU-touching systems. It applies in phases (prohibitions in Feb 2025, GPAI obligations in Aug 2025). The high-risk obligations (originally set for 2 August 2026) were politically agreed for a 12–16 month delay in May 2026 (pushing them to late 2027) — be sure to verify the active deadlines. Classify your system into one of the four risk tiers: prohibited, high-risk, limited-risk, or minimal-risk.
- **ISO/IEC 42001:2023:** The international standard for AI management systems. Use NIST as your method, ISO as your organizational structure, and the EU AI Act as your compliance ceiling.
- **Singapore IMDA Model AI Governance Framework for Agentic AI (v1.0 January 2026; v1.5 May 2026):** Decomposes agentic risk into four dimensions — assess and bound the risks, make humans meaningfully accountable, implement technical controls and processes, and enable end-user responsibility. The deployer stays accountable for the agent's actions; agent identity is treated as a core, still-evolving control rather than a finished standard.
- **Sector-specific guidance:** Such as SR 11-7 for US banking model risk, FDA guidance for medical devices, or DORA for EU financial systems.

![Responsible-AI frames layered as method, structure, and ceiling — the EU AI Act (2024/1689) as the compliance ceiling with four risk tiers, NIST AI RMF 1.0 plus GenAI Profile as the operational method (Govern, Map, Measure, Manage), and ISO/IEC 42001:2023 as the organisational structure, with the Singapore IMDA agentic-AI framework and sectoral overlays alongside](diagrams/responsible-ai-frames.svg)

**The brief carries a Responsible-AI section, not an appendix.** Weave Responsible AI into the risk-gate evaluation itself (Model Risk and Data/Ethical Risk gates), not bolted on at the end.

**E5. → Governance: confidentiality, IP, regulated industry constraints.**

Governance policies must specify who owns the controls and how they survive team changes:
- **Confidentiality:** Prompts, data, and traces must live within the client's secure perimeter, using zero-data-retention model APIs.
- **IP boundaries:** Clearly tag all artefacts as firm-IP, client-IP, or public-domain.
- **Audit trail:** Record every claim, decision, and recommendation in an append-only log so an external auditor can reconstruct the project's lineage.

Do not treat governance as a compliance check at the very end of the project. It must be baked directly into your discovery workflow.

**E6. → Cost-aware discovery.**

Defensibility has a price, and the last defensibility discipline keeps it affordable. Model selection is a real cost lever. Inference cost has fallen ~10× per year since 2023, but the gap between frontier and commodity models is still significant (sometimes 100× per task):

- **Deep-reasoning models** for *judgement-heavy* tasks — risk-gate evaluation, contradiction surfacing, executive narrative drafting, ambiguous synthesis.
- **Mid-tier models** for *structured synthesis* — theme extraction with verbatim quotes, document summarisation, draft-then-edit workflows.
- **Commodity / smaller models** for *high-volume mechanical tasks* — translation, format conversion, basic extraction.
- **Parallel-research economics** — 3–5 variant passes synthesised is often cheaper *and* better than one deep pass.
- **Caching, prompt-caching, batch APIs** — the operational levers that move cost the other direction.

Every named research workflow has a target cost envelope. *"How much should this brief cost to produce in compute?"* is now a question the expert practitioner can answer.

Those six disciplines make a single brief defensible. ATX makes a whole *programme* defensible — and it has a spine that the rest of this layer hangs from.

**E7. ATX as the spine for transformation-pack work — the canonical Blueprint progression.**

The Agentic Transformation Framework (ATX) is the L3 frame for Deep work in this module. The eight Deep katas walk the canonical ATX Blueprint end-to-end on a real bounded function:

```
Cognitive Load Mapping
  → Identify lived (not documented) processes
  → Decompose into Jobs to be Done
  → Map Cognitive Zones and Breakpoints
  → Build micro-task inventory with 8 cognitive-load dimensions

Delegation Suitability
  → Score tasks across the 8 dimensions
  → Assign one of the 5 canonical Delegation Archetypes:
    Human Only | Human-led + Automation Support | Human-led + Agent Support
    | Agent-led + Human Oversight | Fully Agentic

Volume × Value analysis
  → High volume + non-deterministic decision effort = agentic value
  → High volume + deterministic = rules / RPA (not agents)
  → Low volume = don't automate

TCO check (the hard economic gate)
  → Compare total cost of autonomy vs value realised
  → Only proceed if economics closes

Agent Mapping
  → Six canonical artefacts: Purpose Doc · Activity Catalog · Autonomy Matrix
    · System Inventory · Context Engineering Design · Compounding Roadmap

Control Plane Selection
  → SaaS ecosystem | Hyperscaler platform | Independent agentic platform

Platform Strategy
  → Shared integrations, tool registry, orchestration, eval harnesses
  → Backward and forward compounding

Economics
  → Token + tool + infrastructure + HITL cost per case
  → ROI = (baseline cost saved) / (agent cost + build cost)
  → Self-financing roadmap: Wave 1 funds Wave 2

Calibration (Sigma engineering)
  → Mock environments with realistic data
  → Tune accuracy vs cost operating point
  → Only release to production when economics survives reality

Governed Operations
  → Auditability: every agent action traceable
  → HITL: mandatory where delegation archetype requires it
  → EU AI Act / GDPR readiness built into the platform

AI-Native Operating Model
  → Agents as portfolio assets with KPIs and owners
  → New roles: Agent Product Manager · Agent Operations · Risk/Compliance
  → Continuous improvement loop
```

![The canonical ATX Blueprint as a vertical progression — Cognitive Load Mapping, Delegation Suitability, Volume × Value, the TCO economic gate, Agent Mapping, Control Plane Selection, Platform Strategy, Economics, Calibration, Governed Operations, and the AI-Native Operating Model; this module's Deep katas walk the first half, through Calibration](diagrams/atx-blueprint-progression.svg)

This module's Deep katas implement the first half of this progression (Cognitive Load Mapping → TCO → Agent Mapping → Economics → Calibration → Roadmap → Business Case). Downstream modules carry forward into Platform Strategy and Governed Operations.

**E8. → Backward and forward compounding — the economic engine of ATX.**

The *Platform Strategy* stage of the Blueprint is where this engine lives. Platform assets (system integrations, tool interfaces, retrieval patterns, evaluation harnesses, governance controls) make every new agent cheaper and faster:

- **Backward compounding** — new integrations improve existing agents automatically (when Agent #3 builds a CRM read API, Agents #1 and #2 immediately benefit).
- **Forward compounding** — existing infrastructure reduces the cost of future agents (each subsequent wave inherits all shared assets, so marginal build cost falls).

This is the divergence between AI leaders and laggards. *By 2030, companies that compound effectively are projected to be 10× ahead of those that run isolated pilots.* The compounding thesis is what makes ATX a *programme strategy*, not a project pattern.

![Backward and forward compounding — backward: a new integration built for one agent immediately improves the existing agents; forward: shared platform assets lower the marginal build cost of every future agent — the economic engine projected to put compounding firms 10× ahead of isolated-pilot laggards by 2030](diagrams/compounding-backward-forward.svg)

**E9. → Sigma engineering / Calibration — agents produce distributions, not deterministic outputs.**

The *Calibration* stage is the production gate, and it exists because agents produce a **distribution** of outputs across many invocations. Calibration is the process of tuning that distribution:

- **Wide sigma** — creative, variable output — acceptable for low-stakes generation tasks.
- **Narrow sigma** — consistent, predictable output — required for regulated decisions, high-volume structured tasks.

Tuning levers: model selection · temperature · retrieval precision · prompt constraints · output validation · post-processing rules.

**Mock-environment testing as a hard production gate.** Before production release: set up a mock environment with realistic data volumes and realistic edge cases; run the agent against test cases; measure task accuracy · tokens per case · tool call patterns · HITL trigger rate; compare measured costs to business case assumptions; adjust model selection · context engineering · HITL thresholds until the operating point matches. *Only release to production when the measured operating point matches the business case on the five calibration metrics (task accuracy · tokens per case · HITL rate · latency · exception rate).*

![Sigma engineering — wide sigma (creative, variable) for low-stakes generation versus narrow sigma (consistent, predictable) for regulated, high-volume structured work, tuned with levers like model selection and retrieval precision; the mock-environment test is the hard production gate, releasing only when measured task accuracy, tokens per case, HITL rate, latency, and exception rate match the business case](diagrams/sigma-calibration.svg)

**E10. → Self-financing roadmap — the funding structure that makes ATX defensible to a CFO.**

The *Economics* stage is what answers the CFO: sequence use cases so early ROI funds subsequent waves and platform assets compound:

- **Wave 1 — self-funding foundation** (months 0–6): highest ROI · lowest integration complexity · builds 2–3 foundational integrations that will be reused. Target payback ≤ 12 months. Establishes governance, testing, monitoring infrastructure.
- **Wave 2 — compounding** (months 6–12): inherits Wave 1 integrations and platform assets · higher cognitive complexity or wider cross-system scope · lower marginal build cost due to reuse · funded by Wave 1 savings plus the Wave 1 cost reduction.
- **Wave 3+ — AI-native operations**: multi-agent workflows · agents coordinating with each other · platform-level optimisation (model routing · cost management).

![The self-financing roadmap — Wave 1 (self-funding foundation, months 0–6, payback within 12 months) funds Wave 2 (compounding, months 6–12, inheriting Wave 1 integrations at lower marginal cost), which funds Wave 3+ (AI-native operations with multi-agent workflows); each wave pays for the next](diagrams/self-financing-waves.svg)

**The self-financing model is the CFO argument: each wave pays for the next.** The client is not betting a large budget on a single outcome.

**E11. → Token economics as a governance instrument — the 6 canonical levers.**

Calibration needs levers to tune, and these are them. Token consumption isn't only a cost measure — it's a governance instrument. The six canonical levers affect cost *and* reliability simultaneously, so each is a design choice with explicit trade-offs:

1. **Context window size** — larger = more accurate · more tokens = higher cost.
2. **Model selection** — frontier (Opus / GPT-5) vs mid-tier (Sonnet) vs cheap (Haiku) vs reasoning (o1/o3) — more capable = more reliable, more expensive.
3. **Caching** — repeated context costs once · requires stable context patterns.
4. **Retrieval precision** — better retrieval = fewer tokens needed · requires well-structured knowledge bases.
5. **Prompt compression** — shorter prompts = lower cost · risk of losing critical instructions.
6. **Reasoning strategy** — Chain-of-Thought / extended thinking = more accurate · higher latency + token cost.

![Token economics as six levers, each trading cost against reliability — context window size, model selection, caching, retrieval precision, prompt compression, and reasoning strategy; calibrate them during mock testing to find the accuracy-at-cost operating point](diagrams/cost-reliability-levers.svg)

Calibrating these levers during mock testing is how you find the optimal operating point (accuracy at cost). Kata K 1.D.8 exercises this calibration explicitly.

**E12. → AI-Native Operating Model — the ATX end state.**

This is the last box in the Blueprint diagram — where the programme lands if the economics hold. An AI-native enterprise is not one that uses many models. It is one whose **operating model assumes the existence of digital labour**. Key characteristics:

- Agents continuously produced, upgraded, and retired on a shared platform.
- **New roles**: **Agent Product Manager** (defines purpose, KPIs, autonomy level) · **Agent Operations** (supervises, monitors, triages incidents) · **Risk / Compliance** (governs autonomy boundaries, audit trail, regulatory posture).
- Institutional learning compounds faster than any single team.
- Competitive advantage: lower marginal cost of cognition, faster response, greater scale.

The end state is a **hybrid organisation** where humans and agents collaborate under a single operating model. **Humans are placed where judgment is actually required, not where process friction has historically placed them.**

**↻ Coda — Continuous Discovery operations: cadence by engagement type.**

Continuous Discovery is useful only when the operating model can support it. A six-week discovery project usually needs clear assumptions and a clean handoff more than a standing discovery loop. A long product or platform engagement may need ongoing revalidation, but only if ownership, billability, cadence, and context continuity are explicit. A consultant who returns cold after three months is more likely to create friction than insight.

- **Short fixed-scope (≤ 6 wks)** — lightweight discovery with explicit assumptions and risks documented; no Continuous Discovery expectation unless it is scoped; one closeout checkpoint may capture late evidence and handoff gaps.
- **Medium (1–3 mo)** — 1–2 structured validation checkpoints if funded; production-signal triggers only on the highest-risk opportunities; one named owner keeps the brief current.
- **Long-term (3+ mo)** — continuous loop works when someone stays contextually current: weekly customer-contact rhythm, monthly opportunity-backlog review, quarterly context-pack refresh, annual framework revisit.
- **Implementation phase** — the active product or delivery team owns revalidation against delivery signal. The original discovery SME advises only when they remain close to the engagement or have been re-onboarded with updated context.
- **Product / platform partnership** — telemetry-driven ongoing discovery; cadence is event-driven (eval drift, support spike, agent-trace anomaly) rather than calendar-driven.

![Continuous Discovery cadence by engagement type, from short fixed-scope work with no standing loop to long-term and product-platform work with explicit owners, funded checkpoints, and event-driven revalidation](diagrams/continuous-discovery-cadence.svg)

**Triggers that interrupt the cadence** — production signal · market shifts · internal shifts. **Opportunity backlog maintenance** — each opportunity carries last-touched date, next-action owner, and status (new / under evaluation / validated / in development / shipped / retired); opportunities not touched in 90 days are reviewed for retirement, not silently dropped. **Retirement of stale briefs** — an opportunity that didn't survive its dominant risk gate is recorded as a *learning*, not deleted.

#### Anti-Patterns at Depth

- **One giant synthesis prompt** — Wrongdoing: replace decomposed research, clustering, triangulation, and framing with one omnibus ask. Cost: the brief loses contradictions and source shape. Done right: decompose the workflow and keep explicit synthesis stages.
- **Static context pack** — Wrongdoing: publish the pack without a named owner or refresh cadence. Cost: the pack becomes a wiki nobody opens. Done right: assign ownership, refresh triggers, and retirement criteria.
- **AI-proposed framing accepted unchallenged** — Wrongdoing: let the model's first opportunity frame pass without gate pressure. Cost: fluent but weak opportunities enter downstream work. Done right: run every AI-proposed framing through the six gates.
- **Opportunity volume mistaken for quality** — Wrongdoing: count generated opportunities as progress. Cost: the team spends calendar on triage without placing a defensible bet. Done right: evaluate fewer opportunities against the dominant risk.
- **AI-synthesised and human-validated claims mixed together** — Wrongdoing: leave the brief without clear validation markings. Cost: downstream readers cannot tell which claims have been pressure-tested. Done right: mark AI-synthesised vs human-validated claims in the source trail.
- **Client-confidential context pack contamination** — Wrongdoing: include client-confidential material in a reusable horizontal pack. Cost: the reusable asset becomes a contract risk. Done right: separate firm-IP, client-IP, and public-domain content before reuse.
- **Fluency mistaken for accuracy** — Wrongdoing: treat polished AI prose as validated discovery. Cost: confident wrong claims pass review. Done right: evaluate the brief against provenance, source quality, and explicit eval criteria.
- **Adoption metrics dressed as outcome metrics** — Wrongdoing: report token spend, query volume, daily active users, or satisfaction as business value. Cost: usage rises without P&L movement. Done right: pair adoption signal with eval-shaped outcome metrics.
- **Responsible-AI boilerplate** — Wrongdoing: write generic statements such as *"we will ensure fairness"* without opportunity-specific risks. Cost: bias, contestability, and traceability gaps surface too late. Done right: name the specific risk, affected group, mitigation, and owner.
- **No-AI baseline omitted or strawman-ed** — Wrongdoing: compare the AI option only to doing nothing. Cost: the opportunity avoids the strongest human-only alternative. Done right: state the best no-AI workflow and why the AI path is better.
- **Discovery deliverable theatre** — Wrongdoing: ship a polished narrative with no queryable artefacts underneath. Cost: the next team has to re-run discovery. Done right: attach the brief, context pack, source trail, and Decision Memory.
- **One source masquerading as three citations** — Wrongdoing: accept multiple citations that trace back to one original source. Cost: the evidence looks triangulated but is not. Done right: trace load-bearing claims back to independent sources.
- **Full L3 ceremony on a four-week project** — Wrongdoing: make the methodology heavier than the engagement. Cost: process becomes the deliverable. Done right: right-size to the engagement tier and record omissions in Decision Memory.
- **Silent lightweight version** — Wrongdoing: lighten the method without naming what changed. Cost: downstream readers cannot tell deliberate omissions from oversights. Done right: record which gates and fields were scanned, omitted, or deferred.
- **Ten starter templates for one artefact** — Wrongdoing: let each team invent its own pack or brief format. Cost: local flexibility becomes firm-level incompatibility. Done right: publish one starter template with required fields, optional-depth fields, and extension sections.
- **Cold quarterly revalidation by a detached SME** — Wrongdoing: bring a consultant back after months away and ask them to revalidate the project cold. Cost: the client has to re-explain the engagement and trust drops. Done right: assign revalidation to the active product or delivery owner unless the SME remains close to the work.
- **Context pack indexed only by client folder** — Wrongdoing: store the asset where only the original team can find it. Cost: cross-engagement learning never compounds. Done right: publish tagging and retrieval rules that search across engagements without exposing client-confidential material.

#### Human-Owned Decisions (non-negotiable)

- **Problem selection.** What's worth solving here, given everything else going on. AI can enumerate; humans choose.
- **Ethical boundaries — what we will not build, even if asked.** The line drawn at discovery is the one that holds when commercial pressure builds later.
- **Go/no-go on opportunities** at stage gates with ambiguous evidence and high stakes.
- **Right-sizing the discovery model.** Which gates receive full depth, which are scanned, and which omissions are acceptable for this engagement.
- **Post-discovery ownership.** Who keeps the brief, context pack, and Decision Memory current after the discovery team rolls off.
- **Stakeholder commitments and trust.** The relational work cannot be drafted.
- **Final framing of the value hypothesis.** AI can draft; the consultant signs.

#### Real Delivery Examples to Reference

- **McKinsey Lilli** — internal consulting AI grounded on 100k+ proprietary documents, ~500k monthly prompts, ~30% time savings on synthesis-heavy work. The instructive cut: the *context layer* is the asset; the model is the commodity.
- **Palantir Forward Deployed Engineering** — the canonical AI-native delivery shape. Engineer-consultants embedded against real client data; the prototype is the discovery artefact. Q1 2026: 85% YoY revenue growth, US commercial revenue +133%. Now copied explicitly by OpenAI (Frontier Alliances) and Anthropic (Blackstone JV).
- **John Deere See & Spray AI-powered weed targeting** — up to ~70% herbicide reduction (≈50–65% on average) for participating farms. Vertical SME (agronomy) paired with prototype-as-discovery on real field data. Without the vertical SME, false-positive recommendations; without the prototype, the value hypothesis would have been a deck.
- **Reference Cases (this module's runnable examples)** — Case A (Meridian / omnichannel retail) and Case B (Kepler / cloud-to-cloud migration). The role-specific task menu lives in Materials and Links → Reference Cases and task menu (**100-CONSULTING-SME:Materials**, curriculum repo: `./modules/100-consulting-sme/100-materials-links.md`).
- **Industry context pack lifecycle** (build → use → refresh → retire) — the canonical L3 cadence.
- **Decision Memory format** (ADR-shaped) that downstream PROD/BA can read and act on.

#### Key Messages / Ideas

- **The output of L3 discovery is a reusable, version-controlled asset — not a slide deck that decays.**
- **Context packs are the consulting equivalent of a rule file: they make every future agent run smarter.**
- **The hardest L3 skill is not automating discovery — it is deciding what must stay human.**
- **Six risk gates, not four.** Model risk and data/ethical risk are gates; the depth of review depends on engagement tier and must be recorded.
- **One starter template beats ten local variants.** Reuse needs common structure before it needs more content.
- **The prototype is the discovery artefact, not a slide about one.**
- **Eval-shaped metrics measure value; adoption-shaped metrics measure usage.** Both go up in successful pilots; only the first justifies continued investment.
- **Provenance is the foundation of defensibility.** Every load-bearing claim has a source trail.
- **Governance is baked into the workflow, not bolted on at the end.**
- **ATX is the vocabulary inside discovery-as-asset work.** The five delegation archetypes are what make the transformation pack actionable.

#### Outcomes

By the end of Deep Theory, the Consulting/SME specialist can:

- **Design an AI-assisted discovery workflow** with explicit human gates and named Responsible-AI checks; decompose research into parallel queries with explicit synthesis stages.
- **Author an industry context pack** (vertical or horizontal) the team can reuse across engagements, with named owner, refresh cadence, and retirement criteria.
- **Define eval rubrics for opportunity briefs** and apply them consistently across the firm.
- **Articulate which discovery decisions remain human-owned** and defend the boundaries against pressure to automate.
- **Run multi-source synthesis** with source tracking, contradiction surfacing, freshness metadata; survive *"trace this claim to its source."*
- **Build the *Discovery → Decision Memory → Actions → Backlog* pipeline** so each opportunity has named actions, traceable backlog entries, and a handoff shape that reflects team continuity.
- **Tie each surviving opportunity to one or more business metrics** with baseline, target, eval-shaped measurement method.
- **Produce an executive narrative** (rich-media storytelling) for the opportunity that holds up in front of sponsors without sliding into deck-theatre.
- **Apply a tiered six-gate risk evaluation** to any AI-native opportunity; identify the dominant residual risk, design the cheapest test, and record unvalidated gates.
- **Structure the Responsible-AI section** around named frames (NIST AI RMF, EU AI Act risk tier, ISO/IEC 42001, IMDA where relevant, sectoral overlays).
- **Choose models, prompts, and workflows cost-aware** — deep reasoning where judgement is at stake, commodity inference where mechanical, parallel-research where contradictions are the signal.
- **Decide when Continuous Discovery is in scope** and assign ownership, cadence, billability, and context-continuity rules when it is.
- **Apply ATX to a real bounded function** — classify tasks across the five delegation archetypes with defensible rationale.
- **Right-size the discovery operating shape to the engagement** — full L3 for strategic / regulated / long-running; lightweight floor for short fixed-scope work, with omissions documented as Decision Memory entries.
- **Build a cross-engagement retrieval layer** — published tagging schema, IP-aware search, explicit reuse boundaries.

![Consulting/SME Deep Theory recap — the discovery-as-asset mental model with ATX as its spine, consolidated with the section's ten key messages: reusable versioned assets, context packs, what stays human, six risk gates, one starter template, prototype-as-artefact, eval-shaped metrics, provenance, baked-in governance, and ATX as the vocabulary of discovery-as-asset work](diagrams/deep-theory-recap.svg)

---
