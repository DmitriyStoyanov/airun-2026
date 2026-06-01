### 1.2 — Deep Theory

#### Why This Matters for You

For consultants and SMEs, this is the module where your role's L3 shape becomes concrete. Wide Theory gave the four risk gates and the commodity-vs-novel distinction; Deep Theory gives the playbook — designing AI-assisted research workflows with explicit human gates, authoring industry context packs that survive past one engagement, running multi-source synthesis with source tracking, and producing opportunity briefs PROD/BA can act on without re-doing the discovery. The output is **discovery-as-asset**: knowledge that compounds across engagements instead of decaying with each slide deck.

The 2026 backdrop sharpens the stakes. Consulting's bottom of the pyramid — research, framework population, deck production — is exactly the work LLMs are competent at, and the firms still selling those deliverables are watching margins compress quickly. The work that survives is **judgement**, **calibration**, **context curation**, and **the artefacts that make the next engagement start at a higher baseline than the last one**. Everything in this block puts a specialist on the right side of that line.

#### Goal

Enable Consulting/SME specialists to run real AI-native discovery as an ongoing capability — producing reusable, version-controlled artefacts that compound across engagements, with the **ATX** framework as the spine for transformation work.

#### Time

~180 min.

#### Audience

Consultants, SMEs, principal consultants, solution architects in discovery roles.

#### Prerequisites

Wide Theory completed; familiarity with at least one discovery framework (Continuous Discovery, Jobs to be Done (JTBD), Design Thinking, Wardley Mapping, or equivalent).

#### Must Cover

> **The output of L3 discovery is a reusable, version-controlled asset that compounds across engagements — not a slide deck that decays.**

Deep Theory is one capability taught at three depths, with the **Agentic Transformation Framework (ATX)** as the spine running through all three. Intermediate is the execution chain you run on every engagement; Advanced turns those one-off outputs into assets that compound and adds the build side; Expert makes both a single brief and a whole transformation programme defensible. Read the layer that matches your current practice — Intermediate is the mandatory core.

This section covers three layers:

- **Intermediate — AI-native execution** — the execution chain in order: ATX vocabulary, context-engineered prompts, planned multi-source research, synthesis into findings, the current-state baseline, the 14-field opportunity brief, and the six-gate risk evaluation.
- **Advanced — reusable workflows and validation** — discovery-as-asset (context packs, Decision Memory, the Discovery → Backlog pipeline, cross-engagement retrieval) plus the build side (Forward Deployed prototyping and the six agent-mapping artefacts).
- **Expert — production readiness and governance** — what makes a single brief *and* a whole ATX programme defensible: provenance, eval rubrics, named Responsible-AI frames, governance, cost control, and the self-financing economics.

If your team has no consultant or SME, this is the depth that lets you *produce* — not only recognise — the reusable, version-controlled discovery assets the rest of the SDLC builds against.

#### Key Messages / Ideas

- **The output of L3 discovery is a reusable, version-controlled asset — not a slide deck that decays.** Every layer below serves this.
- **ATX is the vocabulary inside discovery-as-asset work.** It converts one function's cognitive work into safe, costed, governed digital labour; the Deep katas walk its Blueprint end-to-end.
- **Six risk gates, not four.** Model risk and data/ethical risk are gates, not appendices.
- **The hardest L3 skill is deciding what stays human.** AI runs the breadth; the consultant owns problem selection, ethics, and the final framing.

#### Structure (Intermediate → Advanced → Expert)

##### Intermediate — AI-native execution

*The thread — fix the vocabulary (ATX) → ground every prompt → run planned research → synthesise into findings → establish the current-state baseline → package the opportunity brief → evaluate it against the six gates.*

The Intermediate layer is the execution chain in the order you run it: fix a shared vocabulary (ATX) so the team names work the same way → ground every prompt in real context → run planned research that gathers material → synthesise that material into findings → establish the current-state baseline → package the findings as the opportunity brief → evaluate the brief against the six gates. Each topic below is a link in that chain, not a standalone technique.

**1. The Agentic Transformation Framework (ATX) — foundational vocabulary.**

ATX is EPAM's structured methodology for converting cognitive work into safe, reliable, cost-effective **digital labour**. The Deep series of this module walks the ATX Blueprint end-to-end; the vocabulary below is the substrate every Deep kata uses.

- **Digital labour as the third production factor.** Enterprises historically scale through (1) deterministic software and (2) human labour scaling. Agents are the third factor — they absorb cognitive load, reason over unstructured inputs, and act with a degree of autonomy. They scale like software but must be governed like a workforce. Critically, agents are **statistical, not deterministic** — reliability is engineered through design, testing, and guardrails, not assumed from code.
- **Cognitive work vs processes.** Traditional automation (ERP, RPA, BPM) targets *processes* — sequences of activities with stable inputs and outputs. Cognitive work lives in the spaces between processes: interpretation, judgment, exception handling, reconciliation of partial truths, translation between what systems record and what humans mean. ATX changes the unit of analysis: don't automate processes, decompose and recompose cognitive work.
- **Lived work vs documented work.** Every enterprise has two versions of operations: *documented* (SOPs, swimlane diagrams, compliance manuals) and *lived* (how work actually happens when systems are slow, data is missing, customers behave unexpectedly). **Agentic value lives in the gap between these.** Agents built from documentation are built for an imaginary organisation. ATX requires explicit elicitation of lived processes through interviews, shadowing, and case walk-throughs — not SOP reading.
- **Jobs to be Done (JtD) as cognitive contracts.** A JtD — ATX's atomic unit of delegation, distinct from the JTBD discovery framework named above — is not a task. It is a *cognitive contract* between an actor and an outcome: *"resolve a billing dispute"* is not *"update an invoice"* — it includes understanding intent, validating identity, reconciling data, applying policy, choosing a resolution path, and communicating a decision. JtDs decompose work into: what must be *decided* vs what must be *executed* · which parts are *knowledge-bound* / *rule-bound* / *exception-bound* · which systems and data sources participate. JtDs are the atomic units of delegation.
- **Cognitive Zones and Cognitive Breakpoints.** Within a single JtD, cognitive effort is not uniform. **Cognitive Zones** cluster similar cognitive activity (intent recognition · authentication · diagnosis · resolution · documentation). Each zone has its own data dependencies, error tolerance, latency constraints. **Cognitive Breakpoints** are points where control must be handed off — customer→agent, system→human, rule→judgment. These are where agents create disproportionate value *or* disproportionate risk. Mapping zones and breakpoints turns vague *"complexity"* into a precise cognitive topology.
- **Cognitive Load Map (8 dimensions per micro-task)** — the canonical pre-classification artefact. For each micro-task in a JtD, score H/M/L on: *Cognitive Load · Input Structure · Decision Determinism · Exception Frequency · Turn-Taking Degree · Latency Constraint · Compliance/Risk Sensitivity · Tool/API Availability*. Built before any archetype assignment — it's how *"complexity"* turns into a defensible classification.
- **The five canonical delegation archetypes.** Stable operating modes — *design choices, not maturity levels*: **Human Only** (tacit knowledge, ethics, irreversibility) · **Human-led + Automation Support** (rule-bound tasks; tools accelerate; judgment stays human) · **Human-led + Agent Support** (agent provides synthesis and recommendations; human decides) · **Agent-led + Human Oversight** (execution delegated; supervision mandatory) · **Fully Agentic** (autonomous within defined bounds). The L3 specialist runs all five; collapsing to three (agent-led / agent-assisted / human-only) hides the most useful intermediate states.
- **Anti-pattern check.** If a task can be fully solved with static rules, RPA, or a script — **do not build an agent**. Agents are for non-determinism, not for engineering overhead. Five anti-pattern criteria from the canonical Suitability Gate: (1) fully solvable with deterministic rules → use rules; (2) requires tacit human judgment with no structure → not yet delegatable; (3) critical data or integrations unavailable → blocked; (4) extreme compliance risk with no HITL design → escalate to governance first; (5) anything that doesn't pass the volume-and-value floor → don't automate at all.

**2. → Context engineering for discovery: prompts grounded in client/industry context, not generic.**

With the vocabulary fixed, the next move is to ground it: every prompt the discovery runs should carry real client and industry context, not generic framing. Context engineering is the breakout AI capability of 2026 — Gartner has declared *"context engineering is in, prompt engineering is out"* and predicted it will appear in 80% of tools for building AI applications by 2028. The context that matters for discovery:

- **Client context** — strategic priorities, constraints, political map, recent history, named decision-makers.
- **Industry context** — value drivers, regulatory regime, segment definitions, competitive landscape, terminology, canonical workflows and KPIs.
- **Engagement context** — what's already been decided, what's explicitly out of scope, success criteria.
- **Source curation** — the trusted source list and *anti-sources* (vendor blogs treated as sales material).

Practical pattern: a Claude Project / NotebookLM workspace per engagement, pre-loaded with the industry context pack, client context, and engagement charter. Every prompt within the workspace inherits the context; the team stops writing the same scaffolding into every chat.

**3. → AI-assisted research workflows: planned phases, parallel queries, explicit synthesis stages.**

Grounded prompts are the input to a planned research workflow, not a substitute for one. The L2 pattern is *"open a chat, ask the model your question, copy the answer."* The L3 pattern is a planned workflow with explicit phases, each producing artefacts the next phase consumes:

1. **Frame the research question** — written in human language *before* any prompt. Specifies what decision the research informs, what would change the decision, what's already known, what would be a credible answer. If the team cannot write this in 5–10 minutes, the question is not yet ready for AI assistance.
2. **Decompose into parallel searches** — three to five distinct angles run in parallel rather than one omnibus query. Parallel queries surface contradictions that an omnibus query smooths over.
3. **Choose the right tool per angle** — Deep Research (OpenAI / Perplexity / Gemini / Claude) for cited, multi-source synthesis where provenance matters; tactical search for date-sensitive facts; NotebookLM / Claude Projects for internal-document synthesis; agentic crawlers for monitoring jobs.
4. **Triangulate before synthesising** — review the citations, not the summary. The summary is a draft hypothesis; the citations are the actual material.
5. **Synthesise with three passes** — themes (with verbatim quotes), tensions/contradictions, *what is missing or unrepresented*. Do not conflate the passes.
6. **Validate with a human reader** — a domain SME reviews the synthesis, not the raw inputs; their disagreement is the load-bearing signal.

The L3 cut is that this workflow is *named, repeatable, and versioned* — not improvised per engagement.

**4. → Synthesis patterns: clustering, theme extraction, contradiction surfacing, source triangulation.**

The research workflow produces a corpus; synthesis is what turns the corpus into findings. Four distinct techniques, often run in sequence on the same source corpus:

- **Clustering** — group sources by stance, segment, or claim. The clustering itself is a finding (*"three sources say A, twelve say B, the three that say A are all from one vendor"*).
- **Theme extraction** — recurring patterns *across* clusters, with verbatim quotes attached. Every theme carries 2–3 source quotes that produced it, not only the theme name.
- **Contradiction surfacing** — explicit pass on *where do these sources disagree, and why*. The disagreement is usually where the strategic insight lives. Most AI synthesis averages contradictions out; the L3 move is to preserve and resolve them.
- **Source triangulation** — for each load-bearing claim, ask: *do I have three independent sources that confirm this, or one source repeated across three citations?* Many AI-cited claims chain back to a single original source.

Diagnostic: pick any sentence in the output, ask the model *which sources support this and where do they disagree*, and judge the answer. If the model can't trace the sentence back to specific sources, the sentence is a hypothesis, not a finding.

**5. → Current-state assessment: the baseline the brief measures against.**

Findings tell you what's true; they don't tell you what it costs to leave it alone. Before the brief can claim *"+30% on time-to-resolution,"* someone has to write down what time-to-resolution is today — the as-is process, the volume, the FTEs, and the baseline KPIs the opportunity proposes to move. That is the **current-state assessment (CSA)**: a structured snapshot of the function as it runs now, with each pain point and gap tied to a *named KPI deficit* — which KPI sits below benchmark, by how much, costing how much per quarter. The CSA runs *before* the opportunity is framed, not after: it is the discovery activity that turns *"things feel slow"* into a measured baseline the rest of the brief is accountable to.

Skip it and two of the fourteen brief fields lose their footing. The value hypothesis (field 3) and ROI hypothesis (field 5) float free of any baseline — *"move the outcome by [amount]"* from what starting number? — and the no-AI baseline (field 12) has nothing concrete to compare against. Deep kata K 1.D.2 builds the 2-page version: process map · pain points cross-checked against industry benchmarks · tooling / data / org gaps · a named KPI deficit per gap. The L3 discipline is that deficit number — a CSA whose gaps read *"low automation"* tells no one what to fix; a CSA whose gaps read *"no auto-categorisation → AHT 18 min vs benchmark 11 min → ~€350k/quarter"* hands the brief its baseline, its target, and its measurement method in one line.

**6. → The opportunity brief as the canonical discovery artefact (14 fields).**

Findings are not a deliverable until they are packaged. The brief is the package — it closes out discovery and opens PROD/BA. One page (sometimes two), version-controlled, structured so each downstream role can find what they need:

1. **One-line vision** — what the world looks like when this works.
2. **Problem framing** — the specific pain, the affected segment, current workarounds, what's explicitly out of scope.
3. **Value hypothesis** — *"For [segment], we believe that [solution] will move [outcome] by [amount] within [horizon] because [mechanism]. We will know we are wrong if [signal]."*
4. **Value-hypothesis blind spots** — what was validated, what was assumed, which user groups were not consulted, what evidence would invalidate this later.
5. **ROI hypothesis** — named business outcome (revenue / cost / risk / time-to-X / NPS) with baseline, target, horizon, sensitivity assumptions.
6. **Change-management dependencies** — who must change behaviour, what training is required, whether change management is funded, who owns adoption after delivery.
7. **Six-gate risk evaluation** — for each gate: dominant question, evidence we have, cheapest test that would resolve the residual risk, pre-defined pass/fail threshold.
8. **Feasibility tier** — explicit verdict (demo / POC / operationally feasible) and the conditions that produced it.
9. **Legal & procurement timeline** — review timeline, contracting, data-sharing approvals, procurement constraints, whether the planned delivery date is realistic.
10. **Commodity-vs-novel positioning** — which components are commodity (consume), product (buy/configure), custom-built (build where differentiating), or novel (build, accept risk).
11. **Responsible-AI section** — opportunity-specific bias / contestability / traceability / environmental-cost / displacement risks, with mitigations named.
12. **No-AI baseline** — explicit statement of the do-it-without-AI alternative and why it is worse.
13. **Source trail** — provenance for load-bearing claims; AI-synthesised vs human-validated marked.
14. **Decision Memory link** — the entry that records the decision to pursue, who agreed, what was deferred, what triggers reopening.

**Eval criteria for the brief itself — the L3 quality bar.** Could a PROD/BA write acceptance criteria from this without re-doing discovery? Could Architecture defend its build-vs-buy call against the no-AI baseline? Could Compliance find the EU AI Act risk-tier classification without asking? Could Finance pressure-test the ROI hypothesis using the assumptions named? Could a stakeholder who wasn't in the room understand the trade-offs? Does the brief name what was *not* validated on the value gate? Does the feasibility verdict name its tier? Does the viability section name the legal & procurement timeline? Does the usability section name change-management dependencies? If any answer is *no*, the brief is not done.

**7. → Six-gate risk evaluation with AI assistance.**

A packaged brief is a claim, not a verdict — the six-gate evaluation is the last Intermediate step, the one that decides whether the claim survives. The AI-assisted pattern per gate: feed the AI the opportunity, the available evidence, and a prompt that takes the role of a sceptical reviewer — *"What's the strongest case that this opportunity fails [gate]? What evidence would I need to be convinced? What's the cheapest test that produces that evidence?"* The AI generates challenges; the human decides which are real, which tests to run, what the pass/fail threshold is.

In AI-native discovery, extend the canonical four with two more. Each gate carries a concrete checklist of what the brief must answer, not a generic principle.

- **Model Risk** — drift monitoring plan (input distribution, output quality, fairness drift, cadence, alert thresholds) · hallucination tolerance threshold for *this* use case · human review workflow (sampling rate, reviewer, escalation, feedback loop) · gold-set evaluation (owner, refresh cadence, retirement criteria, treatment-vs-control method) · edge-case testing (the 5% that breaks naive systems, versioned test suite) · fallback behaviour (refuse / hand-off / degrade to non-AI) · **criteria for when AI should *not* be used at all** — named conditions disabling the AI path. A brief that does not name a *no-AI* boundary is implying there isn't one, which is almost never true. *Diagnostic: if the model is wrong, how do we know, how quickly, what's the cost, and what stops it from happening again?*
- **Data / Ethical Risk** — provenance, consent basis, licence terms · representativeness across population the system will act on · who could be harmed by errors, framed by specific group not *"users"* · contestability and recourse (can people understand decisions, challenge them, seek human review) · what data *cannot* be used (the exclusion list) · ethical risks specific to *this* opportunity (not generic fairness language).

One-line discipline applies to both gates: **generic compliance paragraphs do not pass the gate; opportunity-specific named risks with named mitigations or named deferrals do.** A brief that does not examine all six is incomplete for L3.

##### Advanced — Reusable workflows and validation

*The thread — two halves. **Asset half** (knowledge that compounds): context packs → Decision Memory → their pipeline → lightweight versions → metrics → rigour bar → storytelling → retrieval. **Build half**: forward-deployed prototype → why pilots fail → control planes → agent mapping → the five agent elements.*

The Advanced layer has two halves. The first is *discovery-as-asset*: the artefacts that make knowledge compound across engagements rather than decay — context packs, Decision Memory, the pipeline that connects them, the validation that keeps them honest, and the retrieval layer that makes them findable. The second turns to the build side — Forward Deployed Engineering, and the ATX agent-mapping vocabulary a transformation pack is specified in. Take the asset half first.

**A1. Discovery-as-asset: building reusable industry context packs.**

An industry context pack is the SME's compounding asset. The L2 SME holds the knowledge in their head; the L3 SME has codified it into a queryable, version-controlled bundle. Anatomy of a vertical pack:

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
- **Consequences** — what we expect to be true if this works, if it fails, what becomes harder, what becomes easier.
- **Confidence level** — low / medium / high, with reasoning.
- **Reopening triggers** — what would make us revisit this (market shift, eval failure, regulatory change).
- **Named downstream consumers** — who needs to know, in what form, by when.
- **Sources** — the evidence that produced the decision, with links.

The append-only discipline matters: when a decision changes, write a *new* entry that supersedes the original and link them. Never edit an accepted entry. The 2026 evolution worth tracking: AI-facing ADRs (sometimes called AGENTS.md) that encode constraints agents must respect.

**A3. → Discovery → Decision Memory → Actions → Backlog as a continuous pipeline.**

Decision Memory does not sit on its own; it is one stage of a pipeline that carries an opportunity from signal to backlog item.

1. Discovery surfaces an opportunity — draft brief with canonical fields.
2. The brief is evaluated against the six gates — opportunities that fail the dominant gate are recorded as *deferred* or *withdrawn* Decision Memory entries, never silently dropped.
3. Survivors become Decision Memory entries with named downstream consumers.
4. Each entry maps to named actions — *validate* (test the dominant residual risk) · *prototype* (build a thin Forward-Deployed prototype on real data) · *defer* (revisit when X is true) · *drop* (with rationale).
5. Only validated opportunities become backlog items, with traceability back through the action, the Decision Memory entry, the brief, and the original signal.

The whole chain is auditable end-to-end.

**A4. → Lightweight artefact versions — minimum viable shapes for smaller engagements.**

That full pipeline is the ceiling, and not every engagement has the full downstream team or runway. The L3 move is not to skip artefacts when budget is tight; it is to produce the **minimum viable version** of each and **document what was deliberately lightened**:

- **Opportunity brief, lightweight** — one page, four mandatory fields: problem framing, value hypothesis with blind spots, four-gate scan with binding gate, Responsible-AI one-liner. Drops the ROI metric tree (replaced with one named outcome and a rough magnitude), the full six-gate evaluation, the structured source trail, the no-AI baseline (assumed obvious). Decision Memory records the omissions.
- **Decision Memory, lightweight** — one entry per binding decision: context, decision, one rejected alternative, reopening trigger.
- **Context pack, lightweight** — terminology and ontology + 3–5 known failure modes + one named SME contact for follow-up.
- **Continuous-discovery loop, lightweight** — one scheduled discovery checkpoint per cycle, no production-signal triggers.

**The discipline that makes lightweight work**: every dropped field is recorded as a Decision Memory entry — never silently skipped, never silently re-introduced. Downstream readers can see at a glance what is missing because it was deliberately lightened versus what is missing because it was overlooked. That distinction is the difference between *fit-for-purpose* and *incomplete*.

**A5. → Business metrics analysis and metric trees.**

Whatever you lighten, the business metric is not one of the things you drop. Every brief carries a *baseline*, a *target*, and a *measurement method* for at least one business KPI — not *"this should help"*. KPI options: revenue per segment · cost-to-serve · time-to-X · NPS / retention · regulatory-exposure score · cycle-time variance.

**Metric trees and driver maps** are the deep-work vocabulary. A metric tree decomposes the top-line KPI into the drivers that move it; a driver map identifies which drivers are AI-addressable. The L3 brief names the specific driver the AI capability is moving, not the top-line KPI — because top-line attribution is rarely defensible and almost never causal.

**Where ROI work stops here and resumes in Module 1000.** The ROI work this module owns is *decision-grade, not accounting-grade*: the opportunity-level ROI sketch (Wide kata K 1.W.6) and the discovery-stage transformation business case (Deep kata K 1.D.8) exist to answer *"is this worth pursuing, and on what evidence?"* — back-of-envelope ranges, sensitivity, eval-shaped measurement, payback. The **ongoing commercial and portfolio finance** — actuals tracking, budget reconciliation, multi-initiative portfolio ROI rollup — belongs to Module 1000 (Delivery & Management) §10.7 Financial & Commercial. The brief's ROI hypothesis is the input that side consumes; it is not a substitute for it. Keep the discovery case lightweight enough to throw away if the bet dies at a gate.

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

That closes the asset half of Advanced work. The build half starts with the most direct way to resolve a residual risk — stop describing the opportunity and put a working version of it in front of the client.

**B1. Forward Deployed Engineering as discovery.**

**The prototype is the discovery artefact, not a slide about one.** Engineer-consultants embed in the client's data and platforms. The pattern: a small team (Palantir's model: paired *Echo* — deployment strategist; *Delta* — full-stack engineer) deployed against the client's real workflows. The prototype targets the dominant residual risk identified by the brief — usually feasibility or value. The prototype lives in the client's environment, on the client's data, integrated into the client's workflow. Findings feed back into the brief and Decision Memory: validated assumptions, falsified assumptions, new edge cases.

The 2025–2026 enterprise adoption pattern is decisive: Palantir's 85% YoY revenue growth (Q1 2026), OpenAI's Frontier Alliances with BCG/McKinsey/Accenture/Capgemini (Feb 2026), Anthropic's ~$1.5B joint venture with Blackstone, Goldman Sachs and Hellman & Friedman (May 2026), and a sharp rise in FDE-style job postings together mean **the role-shape is the AI-native default for delivery, not a Palantir-only curiosity.**

*Rapid prototyping / vibe coding — what the consultant owns, what they hand off.* The forward-deployed prototype is the L3 instance of *rapid prototyping* (sometimes called *vibe coding* when the prototype is generated end-to-end by an AI coding agent in days). **Consulting/SME owns the framing**: which dominant residual risk the prototype tests, on what real data, against what falsification criterion, with what Responsible-AI guardrails, in what timebox. **Design (Module 300) and Engineering (Module 500) own the build** — the consultant is not the engineer on the keyboard. The cross-role pattern: consulting writes a one-page `prototype-brief.md` (claim, data, platform, minimum behaviour, falsification, timebox, guardrails); design or engineering executes; the result feeds back into the brief and Decision Memory as validated / falsified / inconclusive evidence on the named gate.

**B2. → Spray-and-pray failure modes — what the ATX framework is built to avoid.**

A prototype de-risks one opportunity; the failure rate shows up when teams try to scale from one prototype to a portfolio of agents. The canonical industry-failure numbers underpin every ATX design decision: **~95% of GenAI pilots** deliver no measurable P&L impact (MIT *State of AI in Business 2025*); **46% of PoCs** are abandoned before production; **80%+ of organisations** see no tangible EBIT impact (McKinsey 2025); **88% of pilots** fail to make it from PoC to production (Capgemini). The six structural causes:

1. **No clear business problem** — misidentified or miscommunicated goals.
2. **Poor data quality** — fragmented, inconsistent, concentrated in individuals.
3. **Pilot paralysis** — no clear path from PoC to production.
4. **Resource underestimation** — especially data preparation and token economics.
5. **Organisational disconnect** — technical teams and business leaders misaligned; a large share of workers report change fatigue.
6. **Technology-first approach** — model fetishism; optimising technical metrics while integration sits in backlog.

ATX addresses all six structurally: starts with business rationale (not technology) · grounds every decision in economics · builds a platform that compounds rather than stacks isolated pilots.

**B3. → Control planes — who controls the agent controls the value.**

ATX avoids those six failures with structure, and the first structural choice is where the agent runs. Every agent runs on a control plane. Three canonical categories:

| Type | Examples | Use when |
|------|----------|----------|
| **SaaS ecosystem** | Salesforce, ServiceNow, SAP | Cognitive work is fully contained within one platform |
| **Hyperscaler platform** | Azure AI Foundry, AWS AgentCore, Google AgentSpace | Need cloud infra + model access + data services |
| **Independent agentic platform** | Cross-system orchestration platforms | Cross-system, cross-channel work requiring owned orchestration |

**Rule of thumb: if the cognitive work spans more than one system, the agent belongs to the enterprise, not the vendor.** Pre-built agents from SaaS or hyperscaler "agent products" create *hidden outsourcing* — sourcing risk · lock-in · limited control · no compounding (each vendor's agents are siloed). Enterprises cap human outsourcing at ~30% to preserve control, resilience, competitiveness; the same logic applies to digital labour. **Agents must be hired and trained, not rented.**

**B4. → Six artefacts of agent mapping — the mandatory pre-development set.**

With the control plane chosen, the agent itself has to be specified before anyone builds it. Agent mapping translates a prioritised use case into a fully specified agent design. Six artefacts must exist before development begins; a team that starts without all six will scope-creep, miss integrations, and produce an agent that works in demos but fails in production.

1. **Agent Purpose Document** — the Job to be Done; business context; primary objectives; KPIs (accuracy / coverage / throughput / cost-per-case / HITL rate); failure modes; delegation archetype with rationale; escalation triggers.
2. **Agent Activity Catalog** — every micro-task the agent performs, with type (Reasoning · Retrieval · Decision · Action · Generation), delegation level (one of the five archetypes), data required, tool required, risk level.
3. **Autonomy Matrix (Decision Authority Matrix)** — the operational contract between agent and organisation. Four bands: *agent decides alone* · *agent acts then notifies human after* · *agent proposes then human approves before action* · *human takes over (agent supports)*. Each band lists the specific decisions and triggers.
4. **System and Data Inventory** — every data source and system the agent touches, with data needed · access type (read / read-write) · availability · gaps and risks. Shared sources annotated for compounding.
5. **Context Engineering Design** — memory architecture (in-context · episodic · semantic · procedural) · retrieval strategy · prompt and context engineering principles.
6. **Compounding Roadmap with Integration Reuse Matrix** — wave sequencing (foundation → compounding → multi-agent workflows); explicit table of integrations × agents × build-or-reuse markers. *Maximising this matrix is the compounding strategy.*

**B5. → The five elements of an enterprise agent.** Across all six artefacts above, every agent has the same five elements: **Purpose · Scope · Context · Tools · Governance**. An agent missing any of these is not an enterprise agent — it is a model invocation. (This is the canonical frame the Final Kata role-agent uses; see §3.3.)

##### Expert — Production readiness and governance

*The thread — two halves and a coda. **Defensible brief** (D1–D6): context discipline → provenance → eval rubrics → Responsible-AI frames → governance → cost. **Defensible programme** (P1–P6): the ATX Blueprint spine → compounding → calibration → self-financing → token levers → AI-native operating model. **Coda (↻):** put discovery on a cadence.*

The Expert layer has two halves and a coda. The first half makes a single brief *defensible* — context discipline, provenance, eval rubrics, named Responsible-AI frames, governance, and cost control an auditor or a CFO can interrogate. The second half zooms out from the brief to the *programme*: the ATX Blueprint and the economics — compounding, calibration, self-financing, token levers — that decide whether a transformation pays for itself. Continuous Discovery operations closes the layer by putting the whole thing on a cadence.

**D1. Context engineering as engineering discipline.**

At expert level, context engineering is engineered, not crafted. The operating principles:

- **The context window is a finite, contested resource** — irrelevant context dilutes attention and degrades output. The L3 move is *curated context*, not *maximum context*.
- **Tiered context** — base layer (firm principles, Responsible-AI red lines, glossary) · engagement layer (client context, charter) · task layer (specific source bundle for this prompt). Each tier has a named owner and refresh discipline.
- **Context staleness is a real failure mode** — a pack with a 2024 regulatory map will confidently produce 2026-relevant-looking outputs that miss shifting EU AI Act deadlines (the high-risk obligations once fixed at 2 August 2026 were politically agreed for delay in May 2026 — the kind of moving target a stale pack gets wrong). Tag each entry with a *valid-as-of* date and a refresh trigger.
- **Anti-context** — explicit content that should *not* be used (deprecated frameworks, vendor materials treated as sales, client-confidential data that must not leak). Naming what's excluded is as load-bearing as naming what's included.
- **Context update cadence** — quarterly minimum for industry packs; immediate for regulatory changes; engagement-end for engagement context.

**D2. → Provenance and source-tracking — defensibility.**

Curated context is only trustworthy if its claims can be traced. Every load-bearing claim has at least one source, with date, owner, and direct link. Claims marked as *AI-synthesised* are visibly distinct from claims marked as *human-validated*. Source quality is graded — verified internal data > trusted analyst > industry publication > vendor whitepaper > public chatter — and the grade appears next to the citation. Where synthesis depends on a chain of sources, the chain is preserved.

Expert diagnostic: *if a regulator, auditor, or sceptical board member asked for the basis of any single claim in this brief, could the team produce it in five minutes?* If no, the brief is not yet a defensible artefact.

**D3. → Eval rubrics for opportunity briefs.**

Traceable claims are what make the brief itself gradeable. The L3 firm runs eval rubrics on its own briefs the same way it runs evals on the AI capabilities the briefs propose. A candidate rubric:

- Problem framing clarity · Value hypothesis falsifiability · ROI hypothesis specificity · Risk-gate coverage (all six gates evaluated, dominant residual risk identified, cheapest test with pre-defined pass/fail) · Responsible-AI specificity · No-AI baseline · Source trail · Commodity-vs-novel positioning · Downstream actionability · Decision Memory link.

A score of 8/10 or better goes to PROD/BA; below that, the brief comes back.

**D4. → Responsible AI deep dive — named frames so audits are reproducible.**

One rubric line — Responsible-AI specificity — is gradeable only against named frames, not against good intentions:

- **NIST AI Risk Management Framework (AI RMF 1.0) and GenAI Profile (NIST.AI.600-1)** — the operating spine. *Govern* (roles, policy, accountability) · *Map* (context, intended use, affected groups) · *Measure* (eval sets, fairness probes, drift detection, hallucination rates) · *Manage* (mitigations, incident response, decommissioning). Each opportunity brief answers all four.
- **EU AI Act (Regulation 2024/1689)** — regulatory floor for EU-touching systems. Applies in phases (prohibitions Feb 2025, GPAI obligations Aug 2025); the high-risk obligations originally set for 2 August 2026 were politically agreed for delay (12–16 months) in May 2026 — confirm the current deadline before relying on a date. Risk tiers: prohibited / high-risk / limited-risk / minimal-risk. A brief that doesn't name the risk tier is missing a load-bearing constraint. Penalties go up to €35M or 7% of global annual turnover.
- **ISO/IEC 42001:2023** — AI management-system standard; useful when the engagement promises a long-running capability. NIST as method, ISO as structure, EU AI Act as compliance ceiling.
- **Singapore IMDA Model AI Governance Framework for Agentic AI (January 2026)** — four dimensions: risk assessment & bounding · human accountability · technical/organisational safeguards · end-user responsibility; plus agent identity management (a traceable identity per agent, linked to an accountable human). Reach for it on agent-heavy briefs.
- **Sector-specific guidance** — SR 11-7 for US banking model risk; FDA guidance on AI/ML in medical devices; ICO guidance on AI and data protection (UK); NIS2 and DORA for EU critical infrastructure and finance.

**The brief carries a Responsible-AI section, not an appendix.** Weave Responsible AI into the risk-gate evaluation itself (Model Risk and Data/Ethical Risk gates), not bolted on at the end.

**D5. → Governance: confidentiality, IP, regulated industry constraints.**

Named frames say what to comply with; governance says who owns the controls and how they survive consultant turnover:

- **Confidentiality** — client data, prompts, outputs, traces all live within the client's data perimeter; AI tooling deployed in client environments or zero-data-retention modes.
- **IP** — the contract names the boundary explicitly; artefacts carry IP-tier markings (firm-IP / client-IP / public).
- **Regulated industry constraints** — sectoral controls owned by the SME with the sectoral knowledge.
- **Defensible audit trail** — every claim, decision, recommendation is traceable; the trail survives consultant turnover; an auditor can reconstruct the chain.

The trap to avoid: treating governance as a Compliance check at the end. The expert position is that governance is *baked into the discovery workflow* — source tracking, Decision Memory, eval rubric on the brief itself, IP-tier markings on every artefact.

**D6. → Cost-aware discovery.**

Defensibility has a price, and the last defensibility discipline keeps it affordable. Model selection is a real cost lever. Inference cost has fallen ~10× per year since 2023, but the gap between frontier and commodity models is still significant (sometimes 100× per task):

- **Deep-reasoning models** for *judgement-heavy* tasks — risk-gate evaluation, contradiction surfacing, executive narrative drafting, ambiguous synthesis.
- **Mid-tier models** for *structured synthesis* — theme extraction with verbatim quotes, document summarisation, draft-then-edit workflows.
- **Commodity / smaller models** for *high-volume mechanical tasks* — translation, format conversion, basic extraction.
- **Parallel-research economics** — 3–5 variant passes synthesised is often cheaper *and* better than one deep pass.
- **Caching, prompt-caching, batch APIs** — the operational levers that move cost the other direction.

Every named research workflow has a target cost envelope. *"How much should this brief cost to produce in compute?"* is now a question the expert practitioner can answer.

Those six disciplines make a single brief defensible. ATX makes a whole *programme* defensible — and it has a spine that the rest of this layer hangs from.

**P1. ATX as the spine for transformation-pack work — the canonical Blueprint progression.**

The Agentic Transformation Framework (ATX) is the L3 frame for Deep work in this module. The seven Deep katas walk the canonical ATX Blueprint end-to-end on a real bounded function:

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

This module's Deep katas implement the first half of this progression (Cognitive Load Mapping → TCO → Agent Mapping → Economics → Calibration → Roadmap → Business Case). Downstream modules carry forward into Platform Strategy and Governed Operations.

**P2. → Backward and forward compounding — the economic engine of ATX.**

The *Platform Strategy* stage of the Blueprint is where this engine lives. Platform assets (system integrations, tool interfaces, retrieval patterns, evaluation harnesses, governance controls) make every new agent cheaper and faster:

- **Backward compounding** — new integrations improve existing agents automatically (when Agent #3 builds a CRM read API, Agents #1 and #2 immediately benefit).
- **Forward compounding** — existing infrastructure reduces the cost of future agents (each subsequent wave inherits all shared assets, so marginal build cost falls).

This is the divergence between AI leaders and laggards. *By 2030, companies that compound effectively are projected to be 10× ahead of those that run isolated pilots.* The compounding thesis is what makes ATX a *programme strategy*, not a project pattern.

**P3. → Sigma engineering / Calibration — agents produce distributions, not deterministic outputs.**

The *Calibration* stage is the production gate, and it exists because agents produce a **distribution** of outputs across many invocations. Calibration is the process of tuning that distribution:

- **Wide sigma** — creative, variable output — acceptable for low-stakes generation tasks.
- **Narrow sigma** — consistent, predictable output — required for regulated decisions, high-volume structured tasks.

Tuning levers: model selection · temperature · retrieval precision · prompt constraints · output validation · post-processing rules.

**Mock-environment testing as a hard production gate.** Before production release: set up a mock environment with realistic data volumes and realistic edge cases; run the agent against test cases; measure task accuracy · tokens per case · tool call patterns · HITL trigger rate; compare measured costs to business case assumptions; adjust model selection · context engineering · HITL thresholds until the operating point matches. *Only release to production when the measured operating point matches the business case on the five calibration metrics (task accuracy · tokens per case · HITL rate · latency · exception rate).*

**P4. → Self-financing roadmap — the funding structure that makes ATX defensible to a CFO.**

The *Economics* stage is what answers the CFO: sequence use cases so early ROI funds subsequent waves and platform assets compound:

- **Wave 1 — self-funding foundation** (months 0–6): highest ROI · lowest integration complexity · builds 2–3 foundational integrations that will be reused. Target payback ≤ 12 months. Establishes governance, testing, monitoring infrastructure.
- **Wave 2 — compounding** (months 6–12): inherits Wave 1 integrations and platform assets · higher cognitive complexity or wider cross-system scope · lower marginal build cost due to reuse · funded by Wave 1 savings plus the Wave 1 cost reduction.
- **Wave 3+ — AI-native operations**: multi-agent workflows · agents coordinating with each other · platform-level optimisation (model routing · cost management).

**The self-financing model is the key sales argument: each wave pays for the next.** The client is not betting a large budget on a single outcome.

**P5. → Token economics as a governance instrument — the 6 canonical levers.**

Calibration needs levers to tune, and these are them. Token consumption isn't only a cost measure — it's a governance instrument. The six canonical levers affect cost *and* reliability simultaneously, so each is a design choice with explicit trade-offs:

1. **Context window size** — larger = more accurate · more tokens = higher cost.
2. **Model selection** — frontier (Opus / GPT-5) vs mid-tier (Sonnet) vs cheap (Haiku) vs reasoning (o1/o3) — more capable = more reliable, more expensive.
3. **Caching** — repeated context costs once · requires stable context patterns.
4. **Retrieval precision** — better retrieval = fewer tokens needed · requires well-structured knowledge bases.
5. **Prompt compression** — shorter prompts = lower cost · risk of losing critical instructions.
6. **Reasoning strategy** — Chain-of-Thought / extended thinking = more accurate · higher latency + token cost.

Calibrating these levers during mock testing is how you find the optimal operating point (accuracy at cost). Kata K 1.D.8 exercises this calibration explicitly.

**P6. → AI-Native Operating Model — the ATX end state.**

This is the last box in the Blueprint diagram — where the programme lands if the economics hold. An AI-native enterprise is not one that uses many models. It is one whose **operating model assumes the existence of digital labour**. Key characteristics:

- Agents continuously produced, upgraded, and retired on a shared platform.
- **New roles**: **Agent Product Manager** (defines purpose, KPIs, autonomy level) · **Agent Operations** (supervises, monitors, triages incidents) · **Risk / Compliance** (governs autonomy boundaries, audit trail, regulatory posture).
- Institutional learning compounds faster than any single team.
- Competitive advantage: lower marginal cost of cognition, faster response, greater scale.

The end state is a **hybrid organisation** where humans and agents collaborate under a single operating model. **Humans are placed where judgment is actually required, not where process friction has historically placed them.**

**↻ Coda — Continuous Discovery operations: cadence by engagement type.**

The programme stays an asset only if discovery keeps running after the first brief ships — so the layer closes by putting discovery on a cadence matched to the engagement:

- **Short fixed-scope (≤ 6 wks)** — lightweight discovery with explicit assumptions documented; one scheduled checkpoint per cycle; no production-signal triggers.
- **Medium (1–3 mo)** — periodic checkpoints every ~2 weeks; production-signal triggers on the highest-risk opportunities only.
- **Long-term (3+ mo)** — full continuous loop: weekly customer-contact rhythm, monthly opportunity-backlog review, quarterly context-pack refresh, annual framework revisit.
- **Product / platform partnership** — telemetry-driven ongoing discovery; cadence is event-driven (eval drift, support spike, agent-trace anomaly) rather than calendar-driven.

**Triggers that interrupt the cadence** — production signal · market shifts · internal shifts. **Opportunity backlog maintenance** — each opportunity carries last-touched date, next-action owner, and status (new / under evaluation / validated / in development / shipped / retired); opportunities not touched in 90 days are reviewed for retirement, not silently dropped. **Retirement of stale briefs** — an opportunity that didn't survive its dominant risk gate is recorded as a *learning*, not deleted.

#### Anti-Patterns at Depth

- **One giant synthesis prompt instead of decomposed research → cluster → triangulate → frame.** The fix is decomposition with explicit synthesis stages.
- **Treating context packs as static** — without a named owner and a refresh cadence, the pack becomes a wiki nobody opens.
- **Letting AI propose framings without challenging them through the six gates.** Every AI-proposed framing gets the six-gate treatment.
- **Mistaking opportunity volume for opportunity quality.** AI lowers the cost of generating opportunities; it does not lower the cost of evaluating them.
- **Failing to mark AI-synthesised vs human-validated** in the brief. Downstream readers should see at a glance which claims have been pressure-tested.
- **Context packs that include client-confidential material without IP/NDA boundaries.** A reusable horizontal pack contaminated with one client's confidential data is a contract violation waiting to happen.
- **Confusing fluency with accuracy.** AI-generated briefs read polished and smuggle confident wrong claims past readers who weren't asked to verify. Provenance and evals on the brief itself, not better prose.
- **Adoption metrics dressed as outcome metrics.** Token spend, query volume, daily active users, satisfaction surveys rise without P&L movement.
- **The Responsible-AI section as boilerplate.** Generic statements (*"we will ensure fairness"*) instead of opportunity-specific risks with named mitigations.
- **The no-AI baseline omitted or strawman-ed.** Comparing the AI option only to *doing nothing* is not the same as comparing it to the best human-only workflow.
- **Discovery deliverable theatre** — polished narrative with no underlying queryable artefacts.
- **One source masquerading as three citations.** Many AI-cited claims chain back to a single original source. The expert traces the chain.
- **Full L3 ceremony on a four-week project.** Methodology becomes the deliverable. Right-size to the engagement tier and record omissions in Decision Memory.
- **Lightweight versions chosen silently.** Without recording omissions, downstream readers cannot tell what was deliberately lightened versus overlooked.
- **Context pack indexed only by client folder.** The asset exists but is unreachable from any other engagement. The fix is the published tagging schema and a retrieval layer that searches across engagements without exposing client-confidential material.

#### Human-Owned Decisions (non-negotiable)

- **Problem selection.** What's worth solving here, given everything else going on. AI can enumerate; humans choose.
- **Ethical boundaries — what we will not build, even if asked.** The line drawn at discovery is the one that holds when commercial pressure builds later.
- **Go/no-go on opportunities** at stage gates with ambiguous evidence and high stakes.
- **Stakeholder commitments and trust.** The relational work cannot be drafted.
- **Final framing of the value hypothesis.** AI can draft; the consultant signs.

#### Real Delivery Examples to Reference

- **McKinsey Lilli** — internal consulting AI grounded on 100k+ proprietary documents, ~500k monthly prompts, ~30% time savings on synthesis-heavy work. The instructive cut: the *context layer* is the asset; the model is the commodity.
- **Palantir Forward Deployed Engineering** — the canonical AI-native delivery shape. Engineer-consultants embedded against real client data; the prototype is the discovery artefact. Q1 2026: 85% YoY revenue growth, US commercial revenue +133%. Now copied explicitly by OpenAI (Frontier Alliances) and Anthropic (Blackstone JV).
- **John Deere See & Spray AI-powered weed targeting** — up to ~70% herbicide reduction (≈50–65% on average) for participating farms. Vertical SME (agronomy) paired with prototype-as-discovery on real field data. Without the vertical SME, false-positive recommendations; without the prototype, the value hypothesis would have been a deck.
- **Reference Cases (this module's runnable examples)** — Case A (Meridian / omnichannel retail) and Case B (Kepler / cloud-to-cloud migration). See §2 → Reference Cases for the role-specific task menu.
- **Industry context pack lifecycle** (build → use → refresh → retire) — the canonical L3 cadence.
- **Decision Memory format** (ADR-shaped) that downstream PROD/BA can read and act on.

#### Key Messages / Ideas

- **The output of L3 discovery is a reusable, version-controlled asset — not a slide deck that decays.**
- **Context packs are the consulting equivalent of a rule file: they make every future agent run smarter.**
- **The hardest L3 skill is not automating discovery — it is deciding what must stay human.**
- **Six risk gates, not four.** Model risk and data/ethical risk are not appendices; they are gates.
- **The prototype is the discovery artefact, not a slide about one.**
- **Eval-shaped metrics measure value; adoption-shaped metrics measure usage.** Both go up in successful pilots; only the first justifies continued investment.
- **Provenance is the foundation of defensibility.** Every load-bearing claim has a source trail.
- **Governance is baked into the workflow, not bolted on at the end.**
- **ATX is the vocabulary inside discovery-as-asset work.** The agent-led / agent-assisted / human-only classification is what makes the transformation pack actionable.

#### Outcomes

By the end of Deep Theory, the Consulting/SME specialist can:

- **Design an AI-assisted discovery workflow** with explicit human gates and named Responsible-AI checks; decompose research into parallel queries with explicit synthesis stages.
- **Author an industry context pack** (vertical or horizontal) the team can reuse across engagements, with named owner, refresh cadence, and retirement criteria.
- **Define eval rubrics for opportunity briefs** and apply them consistently across the firm.
- **Articulate which discovery decisions remain human-owned** and defend the boundaries against pressure to automate.
- **Run multi-source synthesis** with source tracking, contradiction surfacing, freshness metadata; survive *"trace this claim to its source."*
- **Build the *Discovery → Decision Memory → Actions → Backlog* pipeline** so each opportunity has named actions and traceable backlog entries.
- **Tie each surviving opportunity to one or more business metrics** with baseline, target, eval-shaped measurement method.
- **Produce an executive narrative** (rich-media storytelling) for the opportunity that holds up in front of sponsors without sliding into deck-theatre.
- **Apply the six-gate risk evaluation** to any AI-native opportunity, identify the dominant residual risk, design the cheapest test.
- **Structure the Responsible-AI section** around named frames (NIST AI RMF, EU AI Act risk tier, ISO/IEC 42001, IMDA where relevant, sectoral overlays).
- **Choose models, prompts, and workflows cost-aware** — deep reasoning where judgement is at stake, commodity inference where mechanical, parallel-research where contradictions are the signal.
- **Operate Continuous Discovery as an ongoing rhythm** scaled to engagement type.
- **Apply ATX to a real bounded function** — classify tasks agent-led / agent-assisted / human-only with defensible rationale.
- **Right-size the discovery operating shape to the engagement** — full L3 for strategic / regulated / long-running; lightweight floor for short fixed-scope work, with omissions documented as Decision Memory entries.
- **Build a cross-engagement retrieval layer** — published tagging schema, IP-aware search, explicit reuse boundaries.

---
