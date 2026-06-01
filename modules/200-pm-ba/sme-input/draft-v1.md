
Module 200 — Product Management & BA
Focus: Product Management & BA Powered by AI Agents (in the AI Factory) — Product and Solution framing, AI-native requirements (behaviour over output, non-determinism), spec co-creation with embedded evals and AI capability selection, value-driven improvement loops from production signal back to spec, and traceability across the full delivery chain. Applies on every SDLC project (classic delivery, GenAI delivery, strategy engagements alike); spec discipline gains new dimensions when the system contains AI.
Deep for: Product Managers, Product Owners, Business Analysts.
Total time per learner:

Wide path: 50 min Wide Theory + 30 min Wide Katas + 120 min Wide Practical = ~3.5h
Deep path (own role): + 540 min Deep Theory + 90 min Deep Katas + 300 min Deep Practical = +15.5h
Time-budget note: Deep Theory exceeds the original 180 min cap. Intermediate (~360 min) is mandatory; Advanced (~120 min) and Expert (~60 min) are selective by maturity — complete the layer(s) matching your current level. A learner doing Intermediate only lands at ~10.5h total, within the bootcamp budget.
This is where opportunity becomes executable. If the spec is bad, the agents downstream produce fast garbage. PM/BA is the highest-leverage station in an L3 SDLC because everything downstream amplifies what happens here.


1 — Theory
1.1 — Wide Theory
Why This Matters for You
In the AI Factory, the PM/BA role changes on two ends.
Shift 1 — AI agents accelerate the requirements work itself. Story drafting from transcripts, requirements synthesis, spec evaluation, traceability matrix generation, stakeholder summary, Decision Memory authoring. This applies on every project — classic delivery, GenAI delivery, strategy engagements alike. The PM/BA's day shifts from typing requirements to supervising AI drafts and holding the line on quality.
Shift 2 — when the system being specified contains AI features, spec discipline takes on new dimensions: eval criteria embedded in the spec (not produced later by QA), AI capability selection (which capabilities the product offers and at what autonomy — Architecture confirms feasibility), and behavioural acceptance criteria (no exact-string ACs for non-deterministic outputs).
You don't write specs — but you live in their consequences. When the spec is ambiguous, engineers produce code that doesn't match what you needed; QA writes tests for behaviours nobody actually wanted; design prototypes the wrong problem. At L3 the spec is the contract between humans and agents, which makes spec quality matter more, not less. Fifty minutes here gives you the vocabulary to read a spec critically, push back constructively, recognise when a PM/BA handoff will silently corrupt your downstream work, and name the four risks every spec must address before delivery starts.
Goal
Build literacy with what L3 PM/BA work produces — executable specs, embedded eval criteria, traceability chains, Decision Memory — and how to consume those artifacts as a downstream role.
Time
~50 min.
Audience
Anyone not specializing in PM/BA — consultants, designers, engineers, QAs, architects, data, infra, security, management.
Prerequisites
Modules 010, 020, and 100 completed; opportunity brief from Module 100 in hand.
Must Cover
Block 1 — Discovery & context (inputs inherited from M100)

Organizational context awareness: you carry forward the org's goals, capabilities (team skills, platforms, data assets, partnerships), drivers (market, regulatory, competitive, internal mandates), and policies (compliance, brand, internal governance). M100 surfaces these; you turn them into delivery constraints inside the spec.
Tech-landscape brief from M100: AI-vs-classical option framing and AI-readiness signals are produced upstream. Consume them; don't redo them.
Stakeholder mapping & validation (RACI, power/interest grids): name who decides, who's consulted, who's affected; present findings back before the spec firms up. PM/BA owns the relationship calls; AI drafts the matrix from inputs (depth in Deep).
Where AI helps vs. where it doesn't: synthesis, multi-source aggregation, prior-art lookup, stakeholder summary — AI accelerates. Problem selection, ethical judgment, stakeholder trust, organisational politics, relationship dynamics — human-owned. AI cannot decode them.
Block 2 — Product (PM core)

PM/BA is where opportunity becomes executable: the moment intent gets translated into something agents and humans can act on
Product framing vs solution framing: M100 owns problem framing; PM picks what kind of product this is (assistant, agent, automation, decision-support) and what shape the solution takes
Product / Solution Vision: a one-paragraph PM artefact that grounds the spec in what we're building and why — not just what behaviours it must have. Sits above the spec; survives across iterations
AI capabilities of the product: PM proposes which AI capabilities the product offers (chat, classification, retrieval, generation, agentic action) and at what level of autonomy; Architecture (M400) confirms feasibility, cost, and runtime guarantees
Business goal → delivery bridge: PM/BA inherits the ROI hypothesis from Consulting; validates and refines it as the spec firms up — not inherit and forget
SMART goal grounding: PM/BA checks the inherited goals are Specific, Measurable, Achievable, Relevant, Time-bound; reframes any that aren't. Feeds the Product / Solution Vision
Outcome-driven delivery vs feature-driven delivery: L3 PM measures outcome lift, not feature count
Block 3 — BA core: requirements

The shift from "requirements as command" to "requirements as context": agents work better with reasoning behind the ask, not just the ask
The executable spec is the contract between humans and agents; rationale and rejected alternatives live in the Decision Memory section, not in a separate PRD
AI-native requirements: behavior over output, with non-determinism explicitly accounted for in acceptance criteria
Requirements as reusable delivery assets: spec libraries, requirement templates by feature type — turning individual spec-writing skill into team capability (depth in Deep)
Current state → future state → gap analysis as a triad: document current workflows (BPMN-style), design the target state, name the gaps the spec must close (depth in Deep)
Information consolidation: turning multi-source elicitation outputs (transcripts, workshop notes, surveys, observations, tickets) into one unified structured input before the spec draft (depth in Deep)
Conflict detection in requirements: an explicit step that catches contradictions between sources before they reach engineering. AI surfaces candidates; humans resolve (depth in Deep)
Patterns and anti-patterns in AI-native requirement definition (see the Anti-Patterns section below)
Evaluator loops as part of requirements: every AI feature ships with the evals that define "working." Evaluators catch three things in a spec — gaps (something the spec doesn't say), ambiguity (something the spec says two ways), and compliance failures (something the spec says that breaks a policy)
AI-assisted backlog refinement & prioritisation: clustering, de-duplication, and prioritisation of stories with AI as draft partner; humans own the prioritisation call. Frameworks: MoSCoW (Must/Should/Could/Won't) for release scoping; Kano (basic/performance/excitement) for capability differentiation (depth in Deep)
Acceptance criteria validated with prototypes: small mockups or interactive prototypes used to confirm ACs with end users before engineering invests (depth in Deep)
Synthetic users for validation: AI-generated personas used to stress-test the spec before engineering invests (depth in Deep — covers the stressing vs mirroring failure mode)
AI-based estimation of backlog & roadmap: AI proposes story sizes and roadmap dates; you ground them in your team's past-velocity data (depth in Deep)
Decision Memory: capturing why scope decisions were made, what was deferred, what alternatives were rejected
Traceability: a continuous chain opportunity → spec → design → implementation → tests → production signal → back to opportunity
Human-owned (non-negotiable): scope, prioritization, trade-offs, ethics, "good enough to ship," any decision that carries irreversible business consequences
Outputs PM/BA produces: executable specs, user stories with acceptance criteria, eval criteria, Decision Memory, traceability matrices. Consumers: Design (prototypes), Architecture (NFRs), Engineering (impl), QA (tests/evals), Management (portfolio rollup)
Block 4 — Cross-functional fluency (who works with whom, and how)

SVPG Four Risks — every spec must address Value (is the problem real and worth solving?), Usability (will users adopt and figure it out?), Feasibility (can we build it with this team and tech?), and Viability (does this work for the business — revenue, compliance, support cost?). Skipping any one is the single most common cause of "shipped but failed" features. The most-skipped risks in practice are viability ("legal will figure it out") and feasibility ("engineering will say if it's too hard").
PM/BA project configurations — every project runs in one of four configurations, each with a named risk:

Configuration	When it applies	Named risk
PM only (no BA)	Product companies, startups, early-stage digital products	Spec completeness suffers — PMs under-specify edge cases and business rules
BA only (no PM)	IT delivery, consulting, enterprise system implementations	Team builds what the client asked for, not what the client needs
PM + BA (both)	Large enterprise programs, complex multi-stakeholder products	Coordination breaks — PM and BA produce conflicting artifacts and slow delivery
Neither	Dev-led projects, consulting where "PM" isn't a named role	No one owns "right problem" or spec completeness; assumptions compound

L3 changes the operational picture: AI compresses discovery synthesis AND spec drafting, so solo coverage (one role doing both jobs) is feasible in a way it wasn't at L1/L2. A strong L3 PM can cover BA-level spec work on small products; a strong L3 BA can surface "is this the right problem?" using AI-assisted opportunity mapping. Neither is ideal, but both are operationally viable.

BA expanded roles — three patterns beyond classic requirements work:Feature Owner — owns one feature end-to-end (requirements, acceptance criteria, traceability, sign-off) when the product splits by feature area. PM owns product-level direction; BA owns everything inside the feature boundary.
Product Owner (Scrum) — owns the backlog when there's no embedded client PM. Risk: BA-as-PO under sprint pressure defaults to pure intake — "writing stories for whatever comes in." That's L1 behaviour in an L3 role.
Data Analyst — owns the metrics layer when there's no dedicated analyst. AI dramatically lowers the bar: SQL generation, cohort analysis, NPS synthesis. A BA who couldn't write SQL at L1 can produce meaningful analysis at L3.
Expanded roles add to BA accountability — they don't replace traceability and spec completeness.
The Product Trio — PM + Designer + Engineer collaborate from the problem statement forward, not sequentially. The classic failure mode is waterfall in disguise: PM discovers → hands to Designer → hands to Engineer. Engineer and Designer constraints that would have changed the PM's hypothesis only surface at the end, when the cost to change is highest.

Trio configuration	When it applies
PM + Designer + Engineer	Product company or engagement with embedded client PM
BA + Designer + Engineer	Consulting delivery where BA acts as PO; no PM on the team
PM + BA + Designer + Engineer	Complex program — PM owns strategy, BA owns feature detail
BA (Feature Owner) + Designer + Engineer	Product split by feature area; BA owns one area end-to-end

When BA sits in the PM seat, they carry the same discovery responsibilities: bring the problem, not just the spec. When PM and BA are both in the trio, agree explicitly on who makes the call when the trio disagrees.

PM + commercial stakeholders (Marketing / Sales / Pre-sales) — PM is not delivery-isolated. The interface is two-way:PM sends: value proposition, target segment, deal-blocking gap visibility, demo-ready feature list, "do not promise" boundaries, launch timing, messaging pillars
PM receives: win/loss patterns, deal-blocker themes (with revenue context), market positioning signals, ICP refinement, pre-sales gap analysis from real customer conversations
In EPAM consulting context: the PM participates in pre-sales reviews, solution shaping, and client discovery workshops before the contract — to protect delivery from commitments that can't be kept.
Red flag — spec-by-demo: sales promises a feature in a demo before PM has seen the request. Forces bad spec decisions downstream.
PM Interfaces — what to send and what to expect back (this module's central audience contract):

From your role	You send PM	You expect back from PM
Consulting/SME (M100)	Opportunity brief, business context, stakeholder map	Validated problem, opportunity prioritization
Design (M300)	Usability signals, pattern reuse, prior research	JTBD, user segments, scope boundaries, success metrics
Architecture (M400)	Technical non-negotiables, existing systems	Behavioural spec + proposed AI capabilities + open questions
Engineering (M500)	Feasibility signals, what's already built	Acceptance criteria evaluable by LLM-as-judge
Quality (M600)	Test-signal availability, "done" definition shape	Eval rubrics embedded at spec time, not after
Data (M700)	Behavioural data inventory, what's measurable	Spec-stated metrics + data dependencies
Infra (M800)	NFR constraints, operational reality	Spec-stated operational requirements
Security (M900)	Threat-model implications, compliance constraints	AI capability scope + trust requirements
Management (M1000)	Velocity and capacity signals	Portfolio-rollup spec + eval criteria for tracking

If a PM hands you a feature list instead of a problem statement — ask why. That's a sign discovery wasn't done.

L1/L2 vs L3 PM work — what AI-native maturity actually changes:

Dimension	L1/L2 (traditional)	L3 (AI-native)
Research	Monthly user interviews, quarterly surveys	Continuous — weekly synthetic + monthly real
Synthesis	Manual notes → doc (days)	AI synthesis in hours; PM validates
Validation	Run test → wait 2 weeks for data	Synthetic → prototype → live, staged
Prototyping	Designer mockup → dev spike (weeks)	PM builds functional prototype with AI tools (hours)
Spec writing	PRD over 3 days	Co-written with AI; iterates real-time with team
Discovery cadence	Event-based (project start)	Continuous — opportunity signals never stop

A PM who uses AI only for spec-writing is operating at L2. A PM who runs a discovery cycle in a week using AI research, synthetic validation, and a functional prototype is operating at L3.

PM vs SME vs user — these are three different sources of input. SMEs are domain specialists (clinical, legal, financial, logistics) — they tell you how the problem space works. Users are the people with lived experience — they tell you what their day is like. PMs need SMEs to calibrate domain constraints and PMs need users to validate problem framing. Failure mode: outsourcing discovery to the SME — produces a technically accurate spec for the wrong user problem.
Stakeholder mapping — beyond the immediate sponsor, the PM maintains a living map covering:Stakeholder types to map every time: business sponsor (budget, priority), client business owner (domain authority), end users (adoption), IT/architecture (technical access), legal/compliance (risk approval), procurement/finance (contract path), internal champions (advocacy)
Power/interest grid — high-power + high-interest = manage closely; high-power + low-interest = keep satisfied (the most dangerous quadrant — they don't show up to meetings, then veto at the last review); low-power + high-interest = keep informed; low/low = monitor only
Hidden stakeholders PMs most often miss: legal/compliance (owns the "no" on data handling, AI outputs, user consent), customer success/support (deals with user problems daily — richest behavioural signal), finance (pricing/packaging always has finance implications), future users (the segment you're acquiring, not just the current one)
BA delivery & ceremony work — beyond elicitation, the BA owns a delivery rhythm: epic/story/task decomposition, backlog refinement, story sizing, sprint planning, dependency mapping. AI compresses the mechanical work (drafting stories from notes, sizing from past-velocity history, surfacing dependencies); the BA owns the calls (which dependency is fatal, which story to split, what "ready for sprint" means). When you see a BA producing stories without acceptance criteria, sprinting without a dependency map, or estimating without team-velocity grounding — that's L1/L2 behaviour in a role that should be L3.
Key Messages / Ideas

The spec is the contract between humans and agents. A bad spec produces fast garbage.
Product / Solution Vision and product/solution framing sit above the spec — they survive iterations while specs change underneath them.
PM proposes the AI capabilities; Architecture confirms feasibility. Capability decisions land in the spec; runtime auto-vs-human-approval is Architecture's call (M400).
Acceptance criteria are the highest-leverage AI artifact in PM/BA work — they downstream into designs, code, and tests.
AI doesn't change what makes a good story (clear, testable, valuable). It changes how often you can produce one — and how dangerous a bad one becomes.
An AI feature's eval criteria are part of its definition, not a QA afterthought.
Outcome-driven delivery means the spec includes how you'll know it worked in production, not just how you'll know it was built.
The PM/BA's new skill is eval design for requirements — knowing when an AI-generated story is good enough to hand off.
Discovery happens as a three-stage filter — synthetic pre-validation, prototype validation, metrics validation — not as a single "go talk to users" event. Most teams skip the first two stages and spend six-week sprints building features no one wanted. Wide learners need to recognise the loop in delivery conversations; Deep specialists practise it end-to-end.
Every spec must address all four SVPG risks (Value, Usability, Feasibility, Viability). Most "shipped but failed" features skipped one — usually viability or feasibility.
The Product Trio means discovery is collaborative from week one — Designer and Engineer constraints surface while the PM hypothesis is still cheap to change. Sequential hand-offs surface those constraints only when changes are expensive.
The most dangerous stakeholder is high-power / low-interest — they don't show up to meetings, then veto the outcome at the last review.
PM/BA project configuration changes what breaks, not whether something breaks. Know which config you're in before the project starts.
Anti-Patterns
Spec-level (the PM/BA's own work):

Specs that are polished prose but lack falsifiable acceptance criteria — they pass syntax but fail semantics
Acceptance criteria like "the output should be accurate" — an LLM-as-judge couldn't evaluate them
Treating AI-generated stories as finished without grounding in real user signal
"Throw the spec over the wall" — no traceability back to the opportunity brief, no eval criteria forward to QA
Hidden assumptions baked into prompts but not in the spec
Specifying how (implementation) instead of what (behavior) — strips downstream of design space
Skipping Decision Memory because "we'll remember why we made that call"
Letting requirements drift across iterations without versioning the spec
Cross-role (visible to other teams from outside PM/BA):

Feature factory mode — PM sends a feature list, not a problem statement. Design and Eng solve the wrong problem faster.
Discovery theater — interviews happen, but the output is a feature list anyway. Discovery didn't change anything; it was a checkbox.
PM as proxy — PM "represents" users without talking to them in months. Decisions made on assumptions, not evidence.
Scope creep via AI — PM generates 50 user stories with AI and adds them all. Engineering load explodes; nothing ships.
Trio by name only — three people exist but never meet until sprint planning. No shared context.
SME as requirements source — PM outsources discovery to the SME. Produces a technically accurate spec for the wrong user problem.
Sales drives roadmap directly — roadmap becomes a collection of individual deals, not a product strategy.
Spec-by-demo — sales promises a feature in a demo before PM has seen the request. Forces bad spec decisions downstream.
Stakeholder map done once at kick-off, never updated — landscape shifts; PM operates on outdated map.
Outcomes
By the end of Wide Theory, the non-specialist can:

Name the four elements of organizational context (goals, capabilities, drivers, policies) PM/BA carries from M100 into a spec
Distinguish problem framing (M100), product framing, and solution framing; name which role owns which
Explain how the Product / Solution Vision sits above the spec and what it grounds
Identify which AI capability decisions PM proposes and which Architecture (M400) confirms
Explain why rationale and rejected alternatives belong in Decision Memory rather than in a separate PRD
Recognize falsifiable acceptance criteria vs. aspirational ones, and describe what an eval criterion is
Name the three things an evaluator loop catches in a spec — gaps, ambiguity, compliance failures — and give one example of each
Recognize when a synthetic user is stressing the spec vs. mirroring team assumptions
Name what an AI-assisted backlog estimate must be grounded in to be trustworthy
Name the three stages of analysis (current state → future state → gap) and what's documented at each
Distinguish MoSCoW from Kano in one sentence each; pick which fits a given scenario
Identify what PM/BA hands off to their own role and what good handoff looks like
Name the SVPG four risks (Value / Usability / Feasibility / Viability) and identify which risk a spec is missing
Name the four PM/BA project configurations and the named risk in each
Name the four Product Trio configurations and identify when BA sits in the PM seat
Describe the two-way PM ↔ Commercial interface and recognise one red flag (e.g., spec-by-demo)
Locate a high-power / low-interest stakeholder on the grid and name the failure mode they create
Distinguish SME, user, and PM as three different sources of input; name the failure mode of conflating them


1.2 — Deep Theory
Why This Matters for You
You are the highest-leverage role in an L3 SDLC. Spec quality compounds downstream: ambiguity introduced here propagates through design, implementation, and tests, and AI amplifies whatever clarity (or noise) you ship. Three hours of theory here teaches you what an L3 spec actually looks like — and how to produce specs as a reusable team capability rather than as one-off documents. The PM and BA disciplines are bundled here because at L3 they converge: both produce executable, evaluable, traceable artifacts that agents and humans consume together.
Goal
Master the L3 disciplines for PM and BA work: executable specs with embedded evals, evaluator-driven requirements definition, traceability automation, Decision Memory, synthetic-user validation, AI-assisted backlog refinement, reverse-engineering legacy code into requirements, reading the product through data and UX heuristics, running hypotheses through a three-stage validation loop, and running structured elicitation discipline (prepare / conduct / confirm) on the requirements work the spec rests on.
Time
~540 min total (Intermediate ~360 min mandatory; Advanced ~120 min and Expert ~60 min are selective by maturity level — pick the layer matching your current practice).
Audience
Product Managers, Product Owners, Business Analysts.
Prerequisites
Wide Theory completed; familiarity with at least one requirements format (user stories, BDD, RFCs, JTBD).
Structure (Intermediate → Advanced → Expert)
Intermediate — AI-native execution
PM/BA operating model (4 blocks). This is the anchor for the module — the rest of the Deep Theory hangs off these four. Context Engineering, Spec Co-Creation, Agentic Prototyping, and Outcome Auditing together name the L3 PM/BA daily workflow — what you actually do, in what order, with which artefacts.

Context Engineering — curating the inputs that make spec-drafting agents accurate (product context, customer context, technical constraints, prior decisions)
Spec Co-Creation — drafting executable specs with AI as a synthesis and challenge partner, not a ghost-writer
Agentic Prototyping — using AI to produce throwaway prototypes that validate specs before engineering invests
Outcome Auditing & Decision Memory — closing the loop from production signal back to spec, capturing why decisions were made
Complementary BA practices (techniques that sit inside the 4 blocks above):

Traceability automation — opportunity ↔ spec ↔ design ↔ implementation ↔ tests, with AI maintaining the links (lives in Outcome Auditing)
Reverse engineering — legacy code → requirements documentation as a first-class AI use case (lives in Context Engineering)
Multi-source requirements synthesis — tickets, interviews, telemetry, prior specs, competitor analysis (lives in Context Engineering)
Current state / future state / gap analysis — BPMN-style process mapping and systematic gap identification by scope area (functional, non-functional, integration, stakeholder coverage) (lives in Context Engineering)
Spec patterns for agentic workflows:

Specs structured for agent consumption (clear sections, falsifiable criteria, explicit context references)
Acceptance criteria written for LLM-as-judge evaluation
Behavior specifications for non-deterministic features (distributions, not exact outputs)
Spec patterns inspired by SDD (Spec-Driven Development) frameworks
Prioritisation frameworks for spec-driven backlogs: MoSCoW for release scoping (Must/Should/Could/Won't); Kano for which capabilities differentiate the product vs. are table-stakes (basic/performance/excitement)
Data literacy — reading the product. A PM/BA who can't read data depends on others to tell them whether the product is working. At L3, AI lowers the barrier so the PM/BA owns it directly: AI generates the SQL or the dashboard query, you decide what the result means. The minimum skill set:

Read a feature adoption report, a retention curve, an A/B test result (significance, effect size, guardrail metrics)
Identify a spike or drop in a key metric and form three hypotheses about the cause
Distinguish what to handle yourself (single-segment reads, funnel diagnostics, headline experiment results) from what to escalate to a data analyst (statistical model design for complex experiments, cohort intersections across multiple segments, attribution modelling)
Two diagnostic frameworks anchor the work:

AARRR (Acquisition → Activation → Retention → Referral → Revenue) — calculate the conversion rate between each stage and find the biggest drop. Fixing the wrong stage wastes the team's time: improving revenue conversion when activation is broken moves nothing.
North Star + input metrics + guardrails — one slow-moving metric that captures core value (Spotify: time listening; Slack: messages sent per active team), 3–5 input metrics the team can move this quarter that predictably move the North Star, plus guardrails that must not break ("grow activation, but not at the cost of support ticket volume above X").
The human-owned call: interpreting what a metric movement means. AI describes what changed; you decide what it means for the spec, the roadmap, and the team. A model that says "D7 retention dropped 4 points" can suggest correlated changes; only the PM/BA decides whether to roll back, investigate the cohort, or accept the drop as the cost of a different gain.
Prompt template for AI-assisted metric interpretation:

Here are last week's product metrics: [paste dashboard data or export]
Context: we shipped [feature] on [date] and ran [experiment] since [date].
Identify: (1) any metrics that changed meaningfully post-ship,
(2) whether the changes are consistent with our hypothesis,
(3) any unexpected movements I should investigate,
(4) what I should report to stakeholders and what I should investigate further first.


In Product-Led Growth (PLG) products this matters double: behavioural data is the primary discovery channel. A PM/BA who can read it continuously has a permanent discovery loop that doesn't require scheduling interviews.
UX literacy for PMs/BAs. A PM/BA doesn't design UX — but a PM/BA who can't evaluate UX is a passenger who accepts whatever Design produces because they have no framework to push back. Usability risk is one of the four risks the PM must address before committing to delivery; the tools for that are reading user flows and applying a heuristic checklist.
Reading a user flow means asking, for each diagram Design hands you: where is the entry point (is it where the user actually is, or where Design assumed they'd be?); does the happy path make sense step by step; at every branch, is it clear what the user is deciding and are the options labelled in user language; what happens when something goes wrong (are error states defined or blank?); where does the flow end (good state, or stranded?); are there dead ends with no clear next action; and what flows aren't shown (empty states, first-run vs. returning, mobile vs. desktop, low-data conditions).
The checklist is Nielsen's 10 heuristics, used at two moments in a feature's life:

Before design starts — in the spec, flag which heuristics are most at risk for this feature and put them in acceptance criteria. Complex state changes → heuristic 1 (visibility of system status) is critical. Destructive actions → heuristic 5 (error prevention) is critical.
When reviewing the mockup — 20-minute pass. For each of the 10, write one sentence: pass, fail, or "needs discussion." Each fail goes back to Design with a specific question, not a vague "this doesn't feel right."
The 10 heuristics, scanned through a PM/BA lens: visibility of system status, match between system and real world, user control and freedom, consistency and standards, error prevention, recognition rather than recall, flexibility and efficiency, aesthetic and minimalist design, help users recognise and recover from errors, help and documentation.
Usability ACs are how this ties back to spec discipline. "User can upload a file" is functional. "User can upload a file; progress is shown during upload (H1); upload errors display the reason and a retry option (H9)" is functional plus usable. The heuristic numbers in parentheses are shorthand for Design and QA — not for the user.
Prompt template for AI-assisted heuristic review (run before the design review meeting; go in with a prepared list, not a vague feeling):

Here is a description of the user flow for [feature]: [paste flow or mockup description]
Evaluate it against Nielsen's 10 usability heuristics.
For each heuristic: pass, fail, or flag.
For each fail or flag: describe the specific problem and suggest one fix.
Output as a table: Heuristic | Status | Issue | Suggested fix


For features shipping too fast for a heuristic review on each, the HEART framework (Happiness / Engagement / Adoption / Retention / Task Success) gives a quantitative UX signal. Define one HEART metric per launch, measure at D7 and D30. HEART pairs with AARRR: AARRR tells you where the funnel leaks; HEART tells you whether the UX is the cause. If retention drops and Task Success also drops, the UX broke; if retention drops but Task Success holds, look elsewhere.
BA elicitation discipline — prepare / conduct / confirm. Elicitation is the requirements work the spec rests on. Run it as a three-phase discipline, not as "go talk to stakeholders." Each phase has a defined AI/BA split: AI handles mechanical work and synthesis, the BA owns relationship management and organisational politics.

Prepare — scope objectives, select techniques, draft materials, coordinate stakeholders. AI: stakeholder research from org charts and prior docs, technique recommendation, question generation, agenda drafting. BA: final stakeholder selection (politics), the technique choice when AI's recommendation conflicts with what you know about the room.
Conduct — facilitate, capture, read the room. AI: transcription, follow-up question suggestion, document mining, translation. BA: active facilitation, in-room conflict management, ethical handling of sensitive information.
Confirm — consolidate across sessions, detect contradictions, run gap analysis, validate with stakeholders. AI: synthesis, conflict detection, assumption extraction, validation-template generation. BA: the actual validation conversation, priority negotiation, the call on whether enough information exists to proceed.
Required inputs before the BA enters: project charter, scope, stakeholder list, timeline, prior docs, org structure. Validation gate before any session runs: peer review of materials, SME accuracy check, stakeholder preview of the agenda, legal/compliance check if regulated. AI-generated materials that skip this gate burn stakeholder trust on the first session.
Condensed prompt for the Prepare phase (full prompt library lives in Materials):

I'm preparing elicitation for a [project type] project.
Scope: [description]. Known stakeholders: [list]. Timeline: [duration].
Org type: [industry/size]. Geographic distribution: [locations].
Help me: (1) identify missing stakeholder categories;
(2) recommend elicitation techniques per stakeholder group with rationale;
(3) flag likely stakeholder conflicts or organisational sensitivities.
Output as a stakeholder analysis framework + technique selection matrix.


PM/BA ownership split per phase. When both roles are on a project, the biggest risk isn't duplication — it's a silent gap. The split that works in L3 delivery:

Phase	PM owns	BA owns	Shared
Problem framing	Problem Statement, opportunity framing	Process context, stakeholder constraints	Research inputs, interviews
Discovery	Opportunity map, solution hypothesis	Requirements elicitation, process mapping	User interviews, assumption log
Validation	Prototype, synthetic research	Acceptance criteria definition	Edge case identification
Spec	PRD (problem, hypothesis, metrics)	User stories, business rules, edge cases	Open questions, scope decisions
Carry-forward	Spec-package structure	Detailed spec appendix	Handoff brief to Design

The join point is where PM's spec-package feeds into BA's detailed spec. If this handoff is sloppy, the spec drifts from the validated opportunity. Run a Claude check on the handoff: feed both documents and ask "Identify contradictions, scope conflicts, or unstated assumptions between these two documents."
When only one role is present:

PM without BA — after drafting the spec, run: "Act as a senior BA reviewing this spec. What edge cases are missing? What business rules are underspecified? What would cause an engineer to ask a question before they can build this?" Iterate until the spec survives that challenge.
BA without PM — before writing requirements, run: "Challenge me: Is this the right problem? Who validated that users actually have this problem? What's the riskiest unvalidated assumption?" If those questions don't have answers, surface them — don't silently spec an unvalidated problem.
BA in an expanded role (Feature Owner / PO / Data Analyst — see Wide Block 4) shifts the split. BA-as-PO owns the backlog and must protect continuous discovery against intake mode; BA-as-Feature-Owner owns the full spec lifecycle within their area; BA-as-Analyst owns the metrics layer in the team context repo and feeds data signals into the opportunity map.
Goal-based planning and OKRs. PMs who plan by features ship features. PMs who plan by goals ship outcomes. The hierarchy:

Company objective       — the bet the business is making
    ↓
Product goal            — what the product must achieve to support that bet
    ↓
Discovery focus         — what user problem, if solved, moves the product goal
    ↓
Delivery outcomes       — what behavioural change confirms we solved it
    ↓
Features / experiments  — the bets on how to create that change


Features appear last. Everything above is the context that makes feature decisions defensible.
OKR structure: Objective (qualitative, direction-setting) + Key Result (quantitative, time-bound, measurable) + Initiative (what you'll build to move the KR — features appear here, not in the KR itself).
OKRs are a decision filter, not a reporting tool. When a stakeholder requests a feature, the first question is: which KR does this move? If "none," the feature doesn't belong this quarter.
Failure modes: writing output KRs ("ship 3 features") instead of outcome KRs ("reduce churn by 10%"); setting OKRs after the roadmap is decided (post-hoc justification); more than 3–4 KRs per quarter (no real prioritisation happened).
Decision Memory discipline. Module 200 references Decision Memory throughout. The discipline itself: a structured log of significant product decisions, the options considered, and the rationale for the choice made — so a product team's reasoning compounds across quarters instead of evaporating.
Decision types matrix:

Type	Examples	Who decides	How
Reversible + low impact	UX copy, minor scope	PM alone	Default bias — just decide
Reversible + high impact	Feature scope, release timing	PM + trio input	1-page writeup, 24h async review
Irreversible + low impact	Naming, URL structure	PM + stakeholder	Brief consult, document rationale
Irreversible + high impact	Architecture, pricing, data model	PM + Architecture + Delivery	Full structured debate, ADR-equivalent

Most PMs over-index on consensus for reversible decisions (slow) and under-invest in process for irreversible ones (dangerous). Separate the two.
2-way vs 1-way door test (Bezos): before any significant decision, ask "is this reversible?" 2-way = walk back through it; decide fast. 1-way = once through, hard to reverse; slow down, bring more people, demand more evidence. Tag every logged decision with its door type — patterns in your 1-way door decisions are your biggest career risk.
Pre-mortem — before any 3+ month bet: "It's 6 months from now. This shipped. It failed. Walk me through what happened." Every person names one failure mode they've been afraid to say. Real risks get mitigations and owners. 30 minutes regularly prevents 6-month mistakes. Run before: major launch, irreversible architecture decision, entering a new market, killing a feature.
Decision Memory entry format:

Decision: [What was decided]
Date: [YYYY-MM-DD]
Context: [What situation forced this decision]
Options considered: [List with 1-line pros/cons each]
Rationale: [Why this option, what evidence supported it]
Trade-offs accepted: [What we're giving up]
Reversibility: [Easy / Hard / Irreversible]
Owner: [PM name]
Review trigger: [What would cause us to revisit this]


Lives in /decisions/ in the team context repo. When a new engineer asks "why does the API work this way?", the answer is in the repo — not locked in one person's memory.
Prioritization frameworks — RICE / ICE / Opportunity Scoring. Wide Theory named MoSCoW and Kano; three more PMs reach for at Intermediate level:

Framework	Best for	Weakness	Use when
RICE (Reach × Impact × Confidence / Effort)	Large backlogs needing quick relative ranking	"Confidence" is subjective; rewards optimistic scorers	Sprint planning with 10+ candidates and no clear winner
ICE (Impact × Confidence × Ease)	Early-stage when data is thin and speed matters	Easy things get prioritized over important things	Startup or MVP phase with limited information
Opportunity Scoring (JTBD: importance × satisfaction gap)	Identifying underserved needs in a validated problem space	Requires real user research — synthetic data distorts the output	Deciding which problem to solve next within a known segment

The prioritization trap: frameworks produce a ranked list, not a decision. The PM makes the call; the framework informs it. When the framework says "build X" but your gut says "wrong for users right now," trust the gut, document the reasoning in Decision Memory, and check your assumptions.
AI-assisted prioritization prompt:

Here is our backlog of [N] items with RICE scores: [paste]
Here are our current OKRs: [paste]
1. Identify items that don't map to any active KR — candidates to cut or defer
2. Flag items where Confidence scores look inconsistent with available evidence
3. Identify dependencies that the RICE ranking ignores
4. Suggest the top 5 for this sprint with rationale


PM + Designer co-discovery. The failure mode: PM writes a spec → Designer designs it → PM reviews the mockup. Sequential, not collaborative. Produces usability surprises at the end of each cycle and trains both roles to work in silos. The L3 model: PM and Designer are co-discoverers — discovery continues through design.

Stage	PM owns	Designer contributes
Before spec	Problem statement, early research	Existing UX research, pattern reuse, early reaction to framing
During spec	Solution hypothesis, scope, metrics	Reviews for missing usability context, implicit UX assumptions
Prototyping	Defines what to test + success	Shapes the prototype or co-builds with PM using AI tools
Delivery	Decides whether scope drift is acceptable	Flags when implementation drifts from design intent

PM should never hand to Designer without: named user segment, JTBD, success metric, scope boundary, open questions flagged. Designer should never accept from PM: a spec describing a UI ("add a button here") instead of an outcome; empty/error/edge states unspecified; a solution hypothesis not tested with any users before design started.
AI-assisted handoff check (before handing to Engineering): feed spec + design to Claude with "What questions will an engineer have that aren't answered here?"
AI-assisted interview synthesis + competitive research. Two reusable PM Intermediate workflows.
Interview synthesis — auto-transcribe sessions (Otter, Fireflies, Zoom) → structure each transcript with a consistent template (problem, current behavior, pain, desired outcome, alternatives) → feed all transcripts to Claude with the synthesis prompt:

You are analyzing [N] user interview transcripts. Context: [problem domain + target segment].
For each transcript identify: primary JTBD (functional + emotional), key pain points with direct quotes, current workarounds, signals of willingness to change.
Then across all [N]: top 3 theme clusters with supporting quotes, contradictions or segment splits, assumptions the team has that interviews support or challenge.
Output: structured markdown, 1 page max, no padding.


AI will hallucinate quotes if transcripts are unclear — always verify citations against the source.
Competitive review mining — pull competitor app store reviews or G2/Capterra threads → paste with the extraction prompt:

Here are [N] user reviews for [competitor product] from [source]. I'm a PM evaluating the market for [problem space].
Extract: top 5 recurring pain points (with frequency estimate and quotes); top 3 features users praise; top 3 gaps users mention; signals of users switching to/from and why.
Output: structured list, direct quotes where possible, no summaries of summaries.


Limitation: public review data skews toward frustrated users. Balance with direct user interviews for a complete picture.
Weekly AI discovery rhythm. The difference between occasional AI use and L3 AI-native PM work is a structured habit, not just knowing the tools. The cadence:

Monday: pull automated signals (review spikes, support-ticket themes, competitor activity) — AI-processed overnight
Tuesday: synthesize signals into opportunity candidates (30 min with Claude)
Wednesday: one real user touchpoint (call, session, Slack message) — no AI can replace this
Thursday: update the opportunity map and the assumptions log
Friday: prepare inputs for next week's sprint planning (specs, metrics, open questions)
The PM who doesn't run this rhythm builds from assumptions that compound into expensive mistakes. The PM who does ships fewer features and has more impact.
Vision creation. Product / Solution Vision sits above the spec — Wide Block 2 named the artefact. The discipline that produces it is a 3-step exercise — run with the founding team or trio, not alone.

Before/After map (15 min) — for your target user, describe their day today around the problem; describe their day if the problem is fully solved. The gap is the core of your vision.
Three vision candidates (15 min) — write three versions from different angles: user-centric ("A world where [user] can [do X they can't today]…"), problem-centric ("Eliminate [friction] for [segment]…"), impact-centric ("When [product is successful], [this changes in the world]…").
Four-question filter (10 min) — for each candidate: (a) Does it describe a future state, not a feature? (b) Could the team make a daily decision by asking "does this bring us closer?" (c) Would a user care about this future? (d) Is it achievable in 3–5 years with significant effort? Pick the one that survives all four. Rewrite until it's one sentence.
Vision hierarchy:

Vision     "What future are we creating?"           3-5 years, qualitative
Strategy   "What bets are we making to get there?"  12-18 months
Roadmap    "What outcomes this quarter?"            3-month horizons, measurable
Backlog    "What are we building?"                  Sprint-level


Vision doesn't change every quarter. Strategy changes annually. Roadmap changes monthly. Backlog changes weekly. If your vision is changing monthly, it's not a vision — it's a plan.
BA delivery & ceremony work. The elicitation block above covers how requirements come in. The eight sub-blocks below cover what the BA does between elicitation and engineering hand-off: how requirements become epics, stories, tasks, sprints, and dependency maps. AI compresses every one of these activities; the BA owns the calls AI can't make.
1. Stakeholder interviews — technique (deepens the elicitation block above for the interview format specifically).
A stakeholder interview is not a user interview. Different goals (calibrate constraints vs. validate problem framing), different questions (open-ended on workflow + politics vs. open-ended on lived experience), different validation (cross-checked with other stakeholders vs. cross-checked with behavioural data). Three-phase discipline:

Pre-interview brief — objective (one sentence), 6–10 questions ranked by priority, recording consent, time box. The brief gets reviewed before the session (peer check or AI cross-check against the project's stakeholder map).
Conducting — open-ended questions, follow the energy when the stakeholder pulls you off-script, capture quotes verbatim (not paraphrased), end with "what didn't I ask that I should have?"
Post-interview — 24-hour synthesis window before memory fades. Re-listen if possible; AI transcription gets the words but misses the emphasis. Output: structured findings doc with verified direct quotes.
AI assist — real-time interview support prompt (mid-conversation):

I'm interviewing [stakeholder role] about [topic]. They just said: "[quote]".
Context: interview objective is [objective]. Time remaining: [minutes].
Suggest: (1) 2–3 follow-up questions to dig deeper, (2) clarifications needed,
(3) areas I might be missing, (4) a transition to the next topic if appropriate.
Keep questions open-ended.


Post-interview analysis prompt: feed transcript + project context → extract themes, flag contradictions with prior interviews, surface implicit requirements.
Anti-patterns: outsourcing synthesis to AI without re-listening (AI hallucinates quotes when transcripts are unclear); asking the stakeholder yes/no questions (you learn nothing the survey couldn't have told you); skipping the post-interview synthesis window (week-later notes are 30% accurate).
2. Document analysis — the BA technique.
Analyzing legacy specs, prior project docs, RFPs, contracts, regulatory documents, policy manuals. Distinct from competitive review mining (which already lives in Intermediate): document analysis is internal artefact mining, often before the project formally starts. What to extract:

Explicit requirements or business rules (stated outright)
Implicit requirements that can be inferred (the document assumes them)
Gaps or inconsistencies (the document contradicts itself or another doc)
Questions for stakeholder clarification (what the document doesn't tell you)
Related processes or dependencies (what this document implies about other work)
Output: a structured findings doc with evidence references — not a re-summary of the source. Re-summarising is the most common AI failure mode here.
AI assist (from modules/drafts-from-sme/pm-ba/ba_module.md §2.2.4):

Analyze this document for requirements elicitation.
Document type: [policy / procedure / specification / contract / RFP / regulation]
Section: [paste text or describe]
Analysis focus: [business rules / processes / requirements / constraints]
Extract: (1) explicit requirements/rules, (2) implicit requirements inferred,
(3) gaps or inconsistencies, (4) stakeholder questions, (5) related processes/dependencies.
Format as structured findings with evidence references (quoted line + location).


Watch for: AI confidence with old, contradictory documents (presents both as equally valid — you need to date-rank); regulatory documents where wording matters (AI paraphrases away the legal precision — verify by quoting); domain-specific jargon (AI fills gaps with plausible-sounding inventions when the document uses terms it doesn't fully recognise).
When to do it: at project kick-off (understand what's already been decided), before stakeholder interviews (so you don't ask what's documented), during current-state assessment (the Advanced layer's deep-dive uses this output).
3. Domain research.
Distinct from competitive/market research (already in Intermediate) and user research (discovery). Domain research = industry context, regulatory landscape, terminology mapping, professional norms, prior art at scale. A PM/BA going into a domain they don't know (insurance claims, clinical trials, freight forwarding, financial reconciliation) has to compress 5+ years of domain learning into ~2 weeks.
The 4 axes to research:

Axis	What to capture	Why it matters
Industry structure	Key players, value chain, business models, typical org structures	Determines who the stakeholders likely are and what motivates them
Regulation	Compliance load, recent changes, enforcement patterns, jurisdictional differences	Constrains the spec — features that violate this can't ship
Terminology	Technical terms, role titles, what jargon means in this domain vs. another	Wrong terminology in the spec destroys stakeholder trust
Domain norms	What's "table stakes" vs. "premium," workflow conventions, professional ethics	Determines the unstated spec assumptions

AI assist: domain glossary generation from a few seed terms; industry overview from a handful of authoritative URLs; regulation summary with citation requirements. Anti-pattern: trusting AI domain output without SME validation. The model assembles plausible-sounding industry knowledge from internet text — sometimes outdated, sometimes wrong in load-bearing ways (regulatory thresholds, jurisdictional carve-outs, recent legal precedent).
Domain research is the PM/BA's homework before they engage SMEs (Wide Block 4 named the PM/SME/user distinction). The SME conversation should be calibration and edge cases, not 101-level domain teaching. Showing up to an SME interview with a documented glossary, a regulatory overview, and a list of specific questions earns you the SME's trust and unlocks a different conversation than "tell me about your industry."
4. Work decomposition: epic → user story → task.
The hierarchy:

Epic                A coherent goal that spans sprints (weeks-months); decomposes into 5-30 stories
  ↓
User story          One user-facing capability that fits in a sprint; follows INVEST
  ↓
Task                Engineering work item under a story; sized in hours; not the BA's to write


User story format — "As a [user], I want [goal], so that [outcome]." Plus acceptance criteria (already a deep theme of this module).
INVEST — the checklist a user story must pass before it's "ready":

Independent — can be built without waiting on other stories in the same sprint (when violated, the dependency belongs in the dependency map)
Negotiable — the story is a conversation starter, not a contract; scope can flex
Valuable — delivers something a user or stakeholder would notice (no infrastructure-only stories without a user-facing rationale)
Estimable — the team can size it (if not, it needs refinement, not estimation)
Small — fits in one sprint; if it doesn't, split it
Testable — acceptance criteria can be evaluated pass/fail
Splitting stories: by user role (admin path vs. user path), by workflow step (browse → add → checkout), by data variant (US vs. EU compliance), by happy-path vs. edge-case (core flow first, error states next), by CRUD operation. Anti-pattern: splitting by technical layer (frontend story + backend story that have to ship together to deliver value). Splitting by layer creates two stories that are individually un-shippable.
Task breakdown — engineering owns the actual tasks (hours-sized work items under a story). The BA's job is to make sure the story is ready for task breakdown: acceptance criteria written and falsifiable, one user role named, dependencies surfaced, edge cases listed, no open blocking questions.
AI assist (from ba_module.md §3.3.2): turning requirements into user-story drafts with acceptance criteria; splitting an oversized story into 2–4 right-sized ones; flagging stories that violate INVEST. Anti-pattern: accepting AI-generated user stories without grounding in real user signal — produces a backlog of plausible-sounding stories that don't match what users actually need.
5. Backlog refinement ceremony. (deepens the AI-assisted backlog refinement bullet in the operating-model block above)
The ceremony itself: weekly or bi-weekly, 60–90 min, attended by PM, BA, tech lead, and (ideally) one engineer rep. The BA's prep before the meeting (AI-assisted): cluster new tickets by theme, de-dupe against existing stories, flag stories missing acceptance criteria, surface conflicts between new and existing stories.
Pre-refinement prep prompt:

Here is our current backlog with priority + status: [paste]
Here are new tickets from the last week: [paste]
1. Cluster the new tickets by theme; map each to an existing story or flag as new
2. Identify duplicates (within new tickets and against existing backlog)
3. Flag any story missing falsifiable acceptance criteria
4. Surface conflicts between new tickets and existing committed stories
5. Suggest a candidate "top 10 to review" for refinement, with rationale


The meeting agenda: review top 10–15 stories, confirm "ready for sprint" definition, re-prioritise based on the week's signal. Post-meeting: decisions logged into Decision Memory.
"Ready for sprint" checklist (BA-owned):

Acceptance criteria written and falsifiable (evaluable by LLM-as-judge or deterministic check)
One user role named
Dependencies identified (and the relevant rows in the dependency map updated)
Sized (story points, T-shirt, or confidence range — whatever the team uses)
No open blocking questions
Eval rubric attached if the story involves an AI feature
A story that doesn't pass this checklist is not "ready for sprint" — it goes back to refinement. The BA enforces this; under pressure, this is the discipline that breaks first.
6. Estimation — story sizing techniques. (deepens the AI-based estimation bullet)
Techniques the team picks one of:

Technique	What it produces	Best for
Planning Poker (Fibonacci 1/2/3/5/8/13)	Relative story points, team-velocity-grounded	Steady teams with comparable past stories
T-shirt sizes (XS/S/M/L/XL)	Coarse-grained relative size	New teams, fast triage
Story Points (Fibonacci)	Relative effort, not time	Established Scrum teams
Confidence intervals (P50 / P90)	Forecasted finish range	Roadmap-level commitments

The L3 estimation discipline: the team estimates; AI does NOT estimate. AI suggests candidate ranges grounded in your team's past sprint data (closed stories with size + actual time). The team accepts, adjusts, or rejects. The output is the team's number, not the AI's. The conversation during estimation is the value — the number is the artefact.
AI assist for candidate-range generation:

Here are 50 closed stories from the last 6 sprints with their size + actual time: [paste]
Here is a new story: [paste with AC]
Based on the historical comparables, suggest a size range and confidence band.
Flag the 3 most similar past stories and the 3 most divergent.
Show your reasoning so the team can challenge it.


Anti-patterns:

Trusting AI estimates not grounded in your team's past-velocity data (the model averages industry, not your team)
Using "AI says 8 points" as a debate-ender (it removes the calibration conversation that's the point of estimation)
Estimating in hours instead of relative effort (drives precision theater — engineers gaming the system)
One person dominates the room (re-estimate; lack of independent thinking is the failure mode)
Spread wider than 3 sizes (signals the story isn't well-understood — refine instead of estimate)
7. Sprint planning — PM/BA role.
Sprint planning meeting (Scrum): the engineering team commits to a set of stories for the sprint. The PM/BA's job is not to drive the commitment (that's the team's), but to make sure the team has what they need to commit confidently.
What PM/BA brings to sprint planning:

Refined and ready stories (passing the "ready for sprint" checklist above)
Current product priorities (which OKR each candidate story moves)
Open business questions (anything blocking on a stakeholder decision)
Dependency map for the candidate stories (technical + business + team — see next sub-block)
Role split during the meeting:

BA's specific role — surface anything that would cause a story to fail acceptance after engineering finishes it (missing edge case, ambiguous AC, unresolved business rule). The BA is the team's last line of defence against committing to under-specified work.
PM's specific role — protect the sprint from scope creep (new requests get added to the backlog, not the sprint). Make the call when the team wants to defer a high-priority story for a low-priority easier one.
AI assist — pre-planning prep prompt:

Here is our backlog (top 30, with size and priority): [paste]
Here is the team's velocity from the last 4 sprints: [paste]
Here are open dependencies: [paste]
Suggest a candidate sprint scope (target velocity, mix of priorities,
respect for dependencies). Show your reasoning. Flag anything the team should
push back on. The team makes the actual commitment.


Anti-pattern: PM/BA absent from sprint planning — the team commits without the business context, gets blocked on day 2 when a question comes up nobody can answer.
8. Dependency mapping.
Three categories of dependency — each with a different mitigation pattern:

Category	Example	Mitigation pattern
Technical	Story B needs an API from story A	Sequence A before B in the same sprint, or split B to defer the dependent part
Business	Story B needs legal sign-off before it can ship	Identify the approver and start the conversation 2+ sprints before commit
Team	Story B needs work from a team you don't control	Surface to PM and Delivery Manager; treat as a risk with an owner

The dependency map — rows = stories/features, columns = dependency type + dependency owner + status (blocked / in-progress / unblocked) + risk if unresolved. Maintained by the BA as a living document. Reviewed at every backlog refinement.
Critical path — the chain of dependencies that gates the longest delivery. The BA's job is to identify it before the sprint starts, not after. A critical path discovered mid-sprint is a blown sprint.
AI assist (from ba_module.md §3.3.4):

Here is the backlog with brief descriptions for the next 2 sprints: [paste]
Here are known technical dependencies: [paste]
1. Identify likely additional dependencies (technical / business / team)
2. Build a candidate dependency map
3. Identify the critical path
4. Suggest mitigations for the 3 highest-risk dependencies
Output is candidates only — the BA confirms with the team.


Anti-pattern: treating dependencies as an Eng-only concern. The BA owns the surfacing; Eng owns the resolution; the PM owns the priority call when a dependency forces a re-sequence. When the dependency map doesn't exist (or hasn't been reviewed in 2+ sprints), the team is sprinting blind.
BA solution-design work. The eight delivery sub-blocks above cover the sprint-cycle work between requirements and engineering. The three sub-blocks below cover what the BA does between "the spec is ready" and "Architecture takes over" — translating requirements into solution specifications, evaluating alternatives, recommending one with a business case. In consulting-heavy engagements, this is contracted BA work; in product-company engagements, it can be PM-owned with BA support.
1. Specify and model the solution. Translates validated requirements into solution specifications that bridge business requirements and technical implementation. Distinct from PM spec drafting (which is product-level) — this is the BA's deeper solution-shape work, sitting between the PRD and the architecture.
What the BA produces:

Artefact	What it names
Solution specification	How the spec is realized (process / system / integration / data / UI)
Future-state business process	The how of the future state (current/future/gap analysis already lives in Advanced — this is the operational design)
UX architecture	User journeys, interaction patterns, experience requirements (BA contributes the structure; Designer takes the visual/UI from here)
Integration requirements	Which systems, what data flows, what constraints
Business-rule implementation specs	Translating policy-level rules into rules a system can execute
Data flow modeling	How information moves through the solution
Performance specification	Response time, throughput, accuracy expectations tied to business volume

AI assist (from modules/drafts-from-sme/pm-ba/ba_module.md §4.3.1): solution architecture assistant (Microsoft Copilot for Architecture, AWS Well-Architected AI), UX design AI (Figma AI, Uizard), process optimization (Celonis AI, Signavio AI), integration pattern generator (MuleSoft AI, Logic Apps AI). AI produces candidate models; the BA validates business fit before handing to Architecture (M400).
Anti-patterns:

BA writes architecture (that's M400's job — the BA specifies the requirements of the architecture, not the architecture itself)
"Solution specification" becomes a re-summary of the spec with no new business content (no UX architecture, no integration requirements, no data flow) — fails to add value
AI-generated UX flows accepted as final without Designer review
2. Assess solution options. Evaluate alternative solution approaches to identify the optimal balance of business value, feasibility, cost, and risk. Distinct from Decision Memory (which logs decisions and rationale) — this is the structured comparison that feeds the recommendation in the next sub-block. Distinct from prioritization frameworks (which rank requirements, not solutions).
Five axes to assess for each option:

Axis	What to evaluate
Business fit	Alignment with requirements, process, organizational culture
Total Cost of Ownership (TCO)	Licensing + implementation + training + maintenance + opportunity cost
Risk / benefit	Risks and benefits across business, technical, operational dimensions
Organizational impact	Change-management requirements, organizational readiness
Implementation feasibility	Capacity, timeline, resource requirements

Build / buy / hybrid is the most common option set in consulting contexts. Always evaluate at least three options — even a forced "do nothing" baseline beats single-option assessments because it surfaces the cost of the status quo.
The weighted decision matrix: options as rows, criteria as columns, weights agreed with stakeholders before scoring (otherwise stakeholders re-weight after seeing the score and bias toward their preferred option). Output: a scored comparison the recommendation can cite.
AI assist (from ba_module.md §4.3.3): solution comparison matrix generator (Excel AI, Smartsheet AI), TCO calculator (custom + Power BI AI), risk assessment engine (Risk Lens AI), vendor analysis (Gartner AI, Forrester AI, G2 AI). AI fills the matrix; the BA validates inputs and challenges the weighting.
Prompt template:

Here are three solution options for [problem]: [Option A / Option B / Option C].
Score each across: Business fit, TCO (3-year), Risk/benefit, Organizational impact,
Implementation feasibility. Use the agreed weights: [paste weights].
For each cell, show your reasoning. Flag any score that's based on
assumption rather than evidence — the BA will validate before stakeholder review.


Anti-patterns:

Single-option assessment dressed up as comparison (you already picked the option; the matrix is theater)
Weights set after seeing scores
Ignoring TCO non-obvious costs (training, change management, decommissioning the old system, vendor lock-in) — TCO is where AI helps most because it forces a structured enumeration
AI-generated vendor analysis cited without recency check — vendor capabilities change quarterly; cached AI training data is stale
3. Recommend a solution. Synthesize analysis into a recommendation that secures stakeholder approval. This is where the PM/BA delivery loop meets executive decision-making — the artefact most often shown to a steering committee or sponsor.
The recommendation artefact contains:

Executive summary — the recommendation in one paragraph
Business case — value proposition, investment requirements, expected returns (NPV / IRR / payback period if quantifiable)
Risk assessment + mitigations — the top 3–5 risks with named owners
Implementation roadmap — high-level phases, milestones, resource requirements (not a detailed plan — Architecture and Engineering own that)
Change-management plan — how affected stakeholders will be brought along
Success metrics — how solution success will be measured post-implementation (ties to the Outcome Auditing block in the operating model)
Approval ask — what specifically is being approved (scope, budget, timeline, headcount)
AI assist (from ba_module.md §4.3.4): business case generator (Microsoft Copilot, ChatGPT Enterprise), ROI / financial modeling (Excel AI, custom financial tools), presentation builder (Gamma AI, Beautiful.ai, Tome), implementation roadmap generator (Microsoft Project AI). AI accelerates the artefact by ~80%; the BA owns the financial assumptions and the recommendation call.
Pre-recommendation checklist (BA-owned):

Solution options assessed with weighted matrix (sub-block above)
Business case has falsifiable assumptions — each tied to a measurable input
Risk register has named owners and mitigation triggers
Decision Memory entry drafted (Decision / Options / Rationale / Trade-offs / Reversibility — format defined earlier in Intermediate)
Stakeholder-impact map shows who is affected and how they were consulted
Anti-patterns:

Business case with no falsifiable assumptions ("revenue lift of 15%" with no input that drives the 15%) — survives the approval meeting, falls apart at the 6-month review
AI-generated business case accepted without challenging the financial assumptions — the AI extrapolates from generic ratios, not your team's data
Recommendation that hides the rejected options — the executive sees only the chosen path and can't challenge the framing
Skipping the change-management plan — the solution gets approved but never adopted
Advanced — Advanced delivery practices

Evaluator-driven requirement definition: write the eval rubric before the feature spec, then structure the spec so that rubric is applicable. Inverts the QA-comes-last assumption — the eval is the AC for non-deterministic features.
AI-assisted backlog refinement: clustering, prioritization, de-duplication of stories
AI-based estimation of backlog and roadmap (Wide introduces; Deep practises): using AI for story sizing (point distributions, T-shirt sizes, confidence intervals) and roadmap-level date hypotheses. Anti-pattern: trusting AI estimates that aren't grounded in your team's past-velocity data — the model averages industry, not your team
Prototyping-driven research: use generated prototypes as conversation starters in user research, not as final designs
Agentic Transformation Framework (ATX, Antonio DiMarzo) applied to product orgs: a structured way to assess how much of the product-org's work moves from human-led to agent-led, by capability. PM/BA use ATX to scope which requirements activities (spec drafting, traceability maintenance, backlog refinement) become agent-leveraged first, and which stay human-owned because of the decisions they carry
Requirements as reusable delivery assets: spec libraries, pattern catalogs, requirement templates by feature type
Traceability framework design: forward traceability (opportunity → spec → design → impl → test → outcome) and backward traceability (code → spec → opportunity); coverage analysis and change-impact analysis as live uses of the matrix
Business Process Design for the solution environment: not just what the solution does but how the business operates with it in place — adoption pathways, training touchpoints, process re-routing
Business case mechanics for AI features: TCO including token cost vs. labour displacement; sensitivity analysis on adoption assumptions; financial justification framing that survives a 6-month post-ship review
Synthetic research — boundary conditions. Synthetic research uses AI to simulate user responses, validate hypotheses, or generate behavioural data before running real experiments. It is a filter, not a replacement.
Use it to kill weak hypotheses fast (before spending budget on real tests), identify which hypotheses are worth real-user validation, explore edge cases your team didn't think of, and generate a broad set of personas to check coverage before recruiting. Do not use it to replace real qualitative interviews (AI doesn't know what it doesn't know), validate pricing or willingness-to-pay (synthetic users have no real economic stakes), prove that a solution works (proof requires real behaviour), or present to stakeholders as "user research" without flagging it as synthetic.
The risk: synthetic research confirms the biases in your prompts. Ask "what would a frustrated project manager think of this feature?" and you'll get frustrated project manager responses. Garbage in, garbage out — but it looks like data.
Synthetic user panels stress-test a solution hypothesis across user types before recruiting real users. Define 3–5 target segments (more is over-engineering); for each, write a brief covering role, JTBD, current tools, risk tolerance, technical sophistication. Feed each persona + the solution hypothesis to the model with a stay-in-character prompt that asks for immediate reaction, what problem this solves (if any), what would make them try it vs. stop them, what they're currently using, and what's missing. Collect responses across personas and look for shared objections, segment-specific blockers, missing use cases. Output: a one-page synthetic validation brief per hypothesis showing which personas reacted how, what objections surfaced, and what changed as a result.
The three-stage validation loop. A disciplined L3 PM/BA runs every hypothesis through three stages before committing to delivery:

Synthetic pre-validation — AI persona panel + assumption stress test. Kills bad hypotheses in hours, not days. Refines survivors.
Prototype validation — functional prototype + 3–5 real user sessions. Tests usability and the core value moment. Validates or invalidates the top two risky assumptions.
Metrics validation — live experiment (A/B, beta, feature flag). Validates at scale with real behaviour. Confirms or rejects the outcome hypothesis.
Most teams jump from hypothesis straight to stage 3 — six-week sprints building something nobody wanted. The L3 PM/BA uses stage 1 to kill the majority of hypotheses in a week, stage 2 to validate survivors with real users in another week, and only then commits to stage 3.
Underneath this sits Build–Measure–Learn (Eric Ries / Lean Startup). Each stage is one BML cycle: build the smallest thing that tests the assumption → measure whether behaviour matched the hypothesis → pivot (wrong hypothesis) or persevere (right hypothesis, keep going). "Build" doesn't mean production code. At stage 1, "build" is a Claude prompt simulating a user interview; at stage 2, it's an AI-coded prototype; at stage 3, it's a feature flag behind a real release.
Assumption mapping is what makes the loop sharp. Write the solution hypothesis explicitly — "We believe [user] will [do X behaviour] because [reason], producing [outcome]" — then extract every claim that isn't proven, rank by impact (if wrong, how bad?) × uncertainty (how confident are we?), and treat the top three high-impact / high-uncertainty assumptions as the discovery priorities. AI assist: feed the hypothesis and the evidence base; ask for explicit + implicit assumptions, each rated for impact-if-wrong and current evidence; ask for one fast experiment per top-three assumption. The output replaces "let's run some more interviews" with "we need to test assumption X because it's the thing most likely to kill this product."
MVP — the misuse to correct. MVP is not v1 with smaller scope. MVP = the cheapest experiment that disproves the riskiest assumption. If you didn't measure and make a pivot/persevere call, you shipped a small product, not an MVP. A landing page, a Figma prototype, or a concierge service can all be MVPs — the medium doesn't matter, the learning does. The moment "MVP" becomes synonymous with "initial release," the team has stopped learning and started shipping; those are different modes.
AI-assisted rapid prototyping. A functional prototype — working HTML/React, not a Figma mockup — can be built by a PM/BA in 2–4 hours with a coding agent. The point is not production quality; it's real enough to test with. Users interact differently with something that "works" vs. something that looks like it might work, and that difference exposes feasibility and usability risks no mockup can.
The workflow: identify the one core interaction to test (one flow, not the whole product); write a one-paragraph brief for the prototype (what it does, what the user should be able to do, what you're testing); use a coding agent to generate the working HTML/JS prototype; test with 3–5 real users — observe, don't explain; document what worked, what failed, what surprised you; update the hypothesis and spec.
What's worth prototyping: the core value moment (the "aha" interaction), the onboarding flow (where most products lose users), a controversial UI decision before investing in full design, a data-heavy view to check if the data model makes sense to users.
The human-owned call: deciding what's worth prototyping. The agent builds the prototype; the PM/BA frames the question. The limit: AI-generated prototypes look real but have no backend — don't use them to test performance, scale, or integration. Concept and flow only.
Requirements analysis discipline — current/future/gap deep-dive. The Intermediate layer names current-state / future-state / gap analysis as a BA technique. At Advanced level, treat it as the engine that produces transformation requirements, not as a documentation exercise.
Current-state assessment surfaces the baseline — existing processes, system inventory, performance metrics (efficiency, quality, cost, user satisfaction), and the constraints already in play. Future-state design names the desired end state with specific performance targets, not directional language ("p95 < 800ms" not "make it faster"). Gap analysis is the systematic comparison that produces the requirement list: for each delta between current and future, one or more requirements emerge with an explicit motivation.
The human-owned judgement: opportunity identification. AI-assisted gap analysis is good at "what changed" — comparing two state descriptions and listing the deltas. The BA judges "what matters": which gaps are worth the transformation cost, which point at unstated stakeholder needs, which expose constraints the team hasn't faced yet. Stakeholders rarely ask for the things they need most.
Every gap-identified requirement gets a traceability edge back to the future-state goal that motivates it. No orphaned requirements: if a requirement can't be traced to a goal, either the goal is missing or the requirement shouldn't ship.
Outcome roadmapping. A feature roadmap is a list of things to build. An outcome roadmap is a list of behavioural changes you're betting on. The difference determines whether the team is a feature factory or a product team.

NOW (this quarter)        High confidence; detailed spec; committed
  Outcome / Hypothesis / Success signal

NEXT (next quarter)       Medium confidence; outcome-level commitment
  Features are directional

LATER (6+ months)         Low confidence; strategic signals
  Features are placeholder bets


Features are the initiatives under each outcome — not the roadmap itself. Stakeholders debate features; the PM defends outcomes. Never let stakeholders treat "Later" items as committed delivery — "Later" means "we think this matters; we haven't validated it yet."
Anti-patterns: feature roadmap presented as outcome roadmap; "Later" items treated as commitments; no success signal per outcome (can't declare done); roadmap never changes (discovery is happening but not informing strategy).
Product strategy. Strategy is not a vision statement. It's the set of choices that define where you compete, how you win, and what you will not do. A PM without strategy is a feature dispatcher — every request looks equally valid, prioritization becomes political. The structure:

Product vision — the future you're working toward
Strategic bets — 3–5 specific hypotheses about how the product wins over 1–2 years
Target customer — precise segment (not "enterprise" — "ops managers at Series B logistics companies with 50–200 employees")
Differentiation — what you do that alternatives don't, and why that matters to the target customer
What you will NOT do — explicit trade-offs. Strategy without exclusions is not strategy.
Success metrics — how you'll know the strategy is working (market metrics, not just product metrics)
A strategic bet is falsifiable: "We believe embedding AI into the reconciliation workflow eliminates the dedicated analyst role in 90% of our target accounts. If true, we become the default tool for finance teams under 10 people." If your strategy can't be falsified, it's a slogan.
Strategy ≠ roadmap. The strategy explains why the roadmap looks the way it does. If you can't explain your roadmap in terms of your strategy, either the strategy is wrong or the roadmap is.
GTM and launch — the PM's role. GTM is not Marketing's job with PM sign-off. It's a product responsibility that Marketing executes. The PM owns: what problem the product solves, for whom, why now, why us. Marketing translates that into campaigns; Sales translates it into deals. If the PM doesn't own the core framing, no one does.

Phase	PM owns
Pre-launch	Define target segment precisely enough for marketing to reach them; write the value proposition from validated research (not internal positioning); identify top 3 deal-blockers from sales conversations; define "launch success" measurably
Launch	Brief sales/pre-sales on what the feature does, doesn't do, and expected objections; review marketing materials for accuracy (marketing often oversells what's not built); define the launch metric — what user behavior in the first 30 days confirms the launch worked
Post-launch	Win/loss analysis at 30 and 90 days; feed marketing what's resonating (not what PM assumed); kill or adjust messaging that isn't landing

The most common GTM failure mode: launching a feature with no distribution plan. Feature ships → blog post goes out → usage is flat → team concludes "users don't want it." The real failure was no one reached the right users with the right message at the right moment.
The PM/Commercial red flag (also surfaced in Wide Block 4 as "spec-by-demo"): sales promises a feature in a demo before PM has seen the request. Discipline: PM commits only to what the current product does + what's on the validated roadmap. Anything else needs team input before commitment.
PLG — Product-Led Growth. A growth model where the product itself drives acquisition, activation, conversion, and expansion — rather than a sales team or marketing funnel. Not just a B2C pattern: Slack, Figma, Notion, Linear, Vercel run PLG in B2B. In enterprise AI products, PLG is increasingly the first wedge — one team adopts, gets value, expands to the department, then the organisation.

Motion	How it works	PM's job
Self-serve acquisition	Users sign up and start without talking to sales	Remove friction from activation; minimize time-to-first-value
Viral / collaborative	Product creates invitations or shared artifacts that pull others in	Design sharing moments; collaboration as native, not add-on
Freemium → paid	Free tier demonstrates value; users hit a limit and upgrade	Define the right limit — too tight kills adoption, too loose kills conversion
Expansion revenue	Users/teams expand usage over time	Identify natural expansion triggers; build in-product upgrade paths

PLG metrics stack: Acquisition → Activation (% reaching "aha moment" within N days — define the moment) → Retention (D7/D30/D90 curves by cohort) → Engagement (DAU/MAU, feature adoption depth) → Conversion (free → paid rate) → Expansion (NRR, seat expansion) → Referral (viral coefficient).
The North Star in PLG is almost always an activation metric — the moment the user first gets real value. If you can't name your activation event, you don't have a PLG motion yet.
The aha moment is empirical, not assumed: compare retention curves between users who did X in their first session vs. those who didn't. If users who do X retain at 2× the rate of those who don't, X is a candidate aha moment. Then engineer onboarding to get every new user to X as fast as possible.
PLG in enterprise/consulting context: pure self-serve PLG is hard in regulated enterprise. The mindset still applies — design for immediate value, reduce activation friction, build expansion paths, use product data as the primary signal. Pairs with the data literacy block in Intermediate.
Tech debt management — the PM's role. Tech debt is not an Engineering problem; it's a product problem that Engineering reports on. Every tech debt item represents a previous decision where speed was prioritized over quality — made by the PM ("just ship it") or made without PM knowledge. Either way, the PM owns the consequences.
PM's job:

Make it visible. Require Engineering to maintain a tech debt register: description, affected components, delivery impact ("how much slower does this make us?"), remediation cost estimate.
Translate to business impact. "400 hours of tech debt" means nothing to a stakeholder. "This debt causes 30% of our bug reports and adds 2 weeks to every API integration" means something.
Reserve capacity. Every sprint, allocate 15–20% to tech debt. Non-negotiable. Sustainable velocity is a PM responsibility, not just an Engineering one.
Make the trade-off explicit. When pressure cuts tech debt work from a sprint, document the decision in Decision Memory: "Deferring X for Y. Expected consequence: [specific impact]. Revisit: [date/trigger]."
Prioritization model:

High delivery impact + low remediation cost  → fix now
High delivery impact + high remediation cost → schedule as project, not sprint item
Low delivery impact + low remediation cost   → batch with related work
Low delivery impact + high remediation cost  → deprioritize, document, revisit


Red line: never let tech debt become invisible. The moment Engineering stops reporting it and starts silently working around it, you've lost control of the delivery system.
Ship to Learn — validating without a team or a user panel. Traditional validation: define hypothesis → recruit users → run test → wait → decide. 2–4 weeks minimum. AI coding tools have made a different approach viable: build a functional thing → put it in front of real people with real stakes → let actual behavior tell you if the hypothesis is right.
The indie-founder loop: identify one hypothesis (one value moment, not a full product) → build a minimal functional version in 2–8 hours with AI coding tools → put it where real people will find it (Product Hunt, Reddit, Slack community, LinkedIn, cold email to 20) → measure: do they sign up, come back, pay, share? → read behavior, not survey responses. A PM running this can test 5 hypotheses per month instead of 1.
Enterprise adaptation:

Indie/consumer	Enterprise equivalent
Ship to Product Hunt	Deploy an internal tool to one team or one client
Measure signups	Measure adoption by a pilot group
Read Reddit comments	Structured demo with 3 real users; watch them use it
Charge $5 to test willingness-to-pay	Ask for a signed letter of intent or small budget commitment
Iterate based on public feedback	Iterate based on pilot team usage data

Limits enterprise PMs must respect: data security (no real client data in prototypes on personal AI accounts); compliance (regulated industries have controls on what can be tested even internally); expectation management (a prototype in a demo can become a commitment if stakeholders don't understand it's a learning artifact); engineering trust (PMs shipping "real" code without engineering review creates technical debt before the product exists).
Use it when: hypothesis about a core value moment + you want real behavioural signal fast, before committing a sprint. Don't use it when: the concept requires integration with production systems, involves sensitive data, or the user population is too small to give clean signal.
Expert — Production readiness and governance

Spec quality evals: rubrics that grade specs before they go to engineering (LLM-as-judge for spec quality is real and useful)
Spec versioning and drift detection: tracking when AI-iterated specs drift from original intent
Compliance and audit in AI-native requirements: traceability for regulated industries
Eval gates in the requirements pipeline: a spec doesn't ship to engineering without passing eval criteria
Patterns for non-deterministic acceptance criteria: precision/recall thresholds, behavior bands, golden-set conformance
Operational metrics for PM/BA work: spec-to-merge time, rework rate, eval pass rate, post-ship outcome lift
PM Context Pack — the artifact your AI interactions need. At L3 the quality of PM work is limited by the quality of context you bring to AI. The Context Pack:

1. Product context
   - Product vision (1 sentence)
   - Current strategy (the bet for next 6 months)
   - Target user segment (primary + secondary)
   - Top 3 user JTBD (with evidence sources)
   - Current North Star metric + why

2. Discovery context
   - Active opportunity (the problem you're working on now)
   - Current hypothesis (the solution bet)
   - Top 3 validated insights (with evidence)
   - Top 3 unvalidated assumptions (with risk rating)
   - What's been tried and failed (anti-hypothesis log)

3. Delivery context
   - What's in development now (1 sentence per item)
   - Definition of done for current sprint
   - Open questions blocking progress

4. Constraints context
   - Technical non-negotiables
   - Compliance/legal constraints
   - Business model constraints (pricing, packaging, support)


With this as a system prompt, every AI interaction starts from the right place. You stop re-explaining the product; you start getting useful outputs from the first prompt. Build once, update weekly.
Team AI Operating System — the shared context repo. At L1/L2 each person has their own AI prompts; there is no shared AI layer. At L3 the team operates on a shared AI operating system — a structured, version-controlled directory of markdown files designed to be loaded into AI context. The PM is usually the right person to architect this, because the product context (vision, strategy, user research, metrics) is the foundation everything else builds on.
Repository structure:

/context
  product.md      — vision, strategy, target segments, JTBD, North Star
  discovery.md    — current opportunity, active hypothesis, validated insights, assumption log
  users.md        — persona briefs, behavioral patterns, key quotes
  metrics.md      — success metrics, guardrails, current performance

/specs
  [feature-name].md   — PRD per feature: problem, hypothesis, scope, stories, AC

/decisions
  [decision-name].md  — Decision Memory entries (format defined in Intermediate)

/design
  principles.md   — design principles, UX patterns, interaction constraints
  system.md       — design system reference

/research
  [date]-[topic].md   — research synthesis outputs

onboarding.md     — what a new team member reads first


Who maintains what: PM owns /context/, /specs/. Designer owns /design/. Engineering owns ADR-equivalents in /decisions/. Everyone contributes to /research/.
PM personal repo vs team repo: two different things. Personal repo = discovery work in progress, hypothesis drafts, pre-validated material, prompt libraries. Team repo = only validated, team-relevant artifacts. The PM is the editorial gate — publishing to the shared repo only when a hypothesis is validated. Publishing too early creates noise; team members' AI starts citing half-baked hypotheses as decisions.
How team members use the shared context (Engineer starting on a feature):

Read /context/product.md, /context/discovery.md, /specs/[feature].md.
You are a senior engineer on this product team.
Based on this context, [specific engineering task].


Context hygiene — rules that keep the system working:

One source of truth per topic. If product.md and an old slide deck disagree, AI cites both. Delete or archive the old one.
Dated research outputs. Tag every research file with a date. Stale research produces stale AI outputs.
Decision rationale, not just decisions. "We chose X" is less useful than "We chose X because Y — we considered Z and rejected it for W."
Short files over long files. Context windows are finite. A 5-page product.md beats a 50-page one.
PM reviews shared context monthly. Old hypotheses become unchallenged assumptions. The PM is the context gardener.
Discovery as a system, not an event. The biggest gap between L2 and L3 PM practice is not the tools — it's whether discovery is continuous or episodic.
Episodic (L2): discovery happens at project kick-off; PRD is written; team goes into delivery mode. Discovery restarts when the next project begins.
Continuous (L3): discovery runs as a parallel track alongside delivery. Every week, there is some form of user contact, signal processing, or hypothesis testing. The PM always has an active opportunity map.
The infrastructure a L3 PM maintains (lives in /context/ and /research/):

Opportunity map — living document of problems worth solving, ranked by evidence and strategic fit
Assumptions log — current bets, evidence level, validation status
Research repository — synthesized insights from all interviews, reviews, experiments, searchable
Hypothesis backlog — solution ideas linked to specific opportunities (not a feature wish list)
Metrics dashboard — current product performance against committed outcomes
Discovery Agent — a minimal version. An automated system that processes opportunity signals weekly. Monitors: app store reviews (yours + competitors), support ticket themes (volume + sentiment shifts), NPS/CSAT, competitor changelogs, social signals (Reddit, LinkedIn, Slack communities), internal usage data. Produces a weekly batch: top 5 emerging signals with evidence, assumption violations (things contradicting current hypotheses), competitor moves that affect strategy. Build with Zapier/Make for ingestion + a Claude prompt that processes the weekly batch into structured signals. PM reviews in 30 min instead of spending 4h manually. Not a replacement for user interviews — a filter that tells you where to focus your interview capacity.
Killing features. Shipping features is celebrated; killing them is career risk. That's why most products accumulate features no one uses until the product is too complex to navigate and too expensive to maintain. At L3 the PM has the tools to make the case for killing with evidence — and the obligation to do so.
When to kill:

Adoption below threshold for 6+ months with no growth trend
Maintenance cost exceeds value delivered (measured, not estimated)
Feature contradicts current strategy (built for a segment you've since deprioritized)
Better solution exists in the product that renders this one redundant
Security or compliance liability not worth the usage
Kill analysis process: pull 12-month usage data (DAU/MAU, segment breakdown, trend) → pull maintenance cost (bug volume, support tickets, engineering time) → identify affected users (who, how often, for what job) → identify alternatives (what will those users do? can we migrate them?) → calculate: is maintenance cost worth the remaining value?
How to make the case internally: never frame it as "no one uses this" — frame it as "this is costing us X and delivering Y, here's the trade-off." Propose a migration path before announcing the kill. Give users advance notice with an alternative. Document the kill in Decision Memory with full rationale.
AI-assisted kill analysis prompt:

Here is 12 months of usage data for [feature]: [paste]
Here is the maintenance history (bugs, support tickets, eng time): [paste]
Here is our current product strategy: [paste]
Build the case for killing this feature:
- Quantify the cost vs. value
- Identify which user segment would be most affected
- Suggest a migration path
- Write the user communication (announcement + alternative)
Flag anything that would change the recommendation if I'm wrong.


The emotional reality: someone built this feature. They're still on the team. Killing it feels personal. The PM's job is to make the decision on evidence, communicate it with respect for the work that went into the feature, and move fast once the decision is made.
PM as system architect. At Expert level, the PM is not just using AI tools — they are designing the discovery-to-delivery system for their team. Three design surfaces:

Artifact chain design — what format does your problem brief take so Design can start without a call? What does your spec look like so Engineering can start without ambiguity? What does your metrics dashboard look like so stakeholders don't need status updates?
AI handoff design — which AI tools does each team member use? What context does each tool need to produce useful output? Where does AI output get reviewed by a human before it moves downstream?
Feedback loop design — how does qualitative insight from Design make it back into your opportunity map? How does a failing Engineering test signal a flawed assumption in your spec? How does post-launch data update your hypothesis log?
The PM AI Factory is a system where discovery feeds delivery, delivery feeds learning, and learning feeds discovery — continuously, with AI accelerating each loop. A PM who has built this can onboard a new team member in hours (give them the Context Pack), hand off to another PM with full continuity (all artifacts maintained), and demonstrate impact through metrics that existed before the feature shipped — because you defined them in discovery, not after launch.
Anti-patterns at depth

Letting an agent generate a full backlog from one opportunity brief — volume without grounding
Co-creating specs with AI but skipping the "challenge my framing" step — AI biases toward agreement
Synthetic users that mirror the team's assumptions instead of stressing them
Reverse-engineering legacy code into "requirements" that are line-by-line transcriptions of what the code does, with no business intent surfaced. The discipline (taught in Deep Katas) extracts intent, constraints, and implicit policies; mechanical transcription is the failure mode of the same activity.
Evaluator loops that grade output without grading the spec — bad specs produce reliably bad output
Decision Memory as a write-only artifact no one ever reads
Skipping the confirmation phase — multi-source elicitation outputs treated as finished without consolidation. Hidden contradictions surface in engineering
AI-drafted stakeholder matrices accepted as final — AI cannot decode organisational politics; the matrix needs a human pass before it's used to drive scope
Human-owned decisions (non-negotiable)

Scope and trade-offs
Prioritization (frameworks rank; the PM decides)
Ethical boundaries on what features get built
Final acceptance of a spec as ready to ship
Which AI capabilities the product offers (Architecture confirms feasibility; runtime autonomy is M400's call)
Killing a feature (evidence informs; the PM owns the call and the user communication)
Strategic bet selection — what we will NOT do
OKR setting (AI can draft; PM owns the call on what's the right outcome to commit to)
Interpretation of metric movement — AI describes what changed; the PM decides what it means for the spec or roadmap
Real delivery examples to reference

Executable spec template for an AI feature with embedded eval rubric
Decision Memory format that downstream roles actually consume
Traceability matrix maintained by an agent, audited by a human
Synthetic-user validation walkthrough on a real spec
Key Messages / Ideas

A bad spec produces fast garbage. AI amplifies clarity and ambiguity.
Spec quality compounds downstream: ambiguity introduced at spec time propagates through design, implementation, and tests.
Evaluator-driven requirement definition is the L3 hinge. Define the eval before the feature, not after.
Decision Memory is how a product team's reasoning compounds across quarters instead of evaporating.
Spec libraries are to PM/BA what rule files are to engineers — the artifact that turns individual skill into team capability.
Reverse-engineering legacy code into requirements is one of the highest-ROI L3 PM/BA workflows. Most teams overlook it.
Outcomes
By the end of Deep Theory, the PM/BA specialist can:

Write an executable spec with falsifiable acceptance criteria and embedded eval criteria
Build a reusable spec-generation prompt or small agent for their team's format
Design and apply an eval rubric for spec quality itself
Run AI-assisted backlog refinement and synthetic-user validation
Draft an AI-assisted backlog estimate that names the past-velocity data it's grounded in, with confidence bands
Apply ATX (or a similar framework) to decide which requirements activities in their team move agent-first vs. stay human-owned
Articulate which requirements decisions remain human-owned
Reverse-engineer a legacy module into a requirements document with intent and traceability
Set up a Decision Memory practice their team will actually use
Design a traceability framework for a small project, naming the forward and backward edges and what each enables (impact analysis, coverage analysis)
Run a stakeholder validation loop on a draft spec: present findings, capture corrections, name one conflict surfaced and the resolution path
Read a one-week product metrics dashboard, name the AARRR stage with the biggest drop, and propose one falsifiable hypothesis about the cause
Run a 20-minute Nielsen heuristic review on one user flow and produce three usability acceptance criteria tagged to the heuristics they reference
Map five assumptions on one feature, rate each by impact × uncertainty, and assign the top three to a validation stage (synthetic / prototype / metrics)
Operate the PM/BA ownership split (PM owns / BA owns / Shared) across all five phases for one feature in their running case
Draft an OKR set (1 objective, 3 KRs) for one product goal and identify which KRs are output-KRs vs outcome-KRs
Write one Decision Memory entry in the full format, classify it as 2-way or 1-way door, and run a 30-minute pre-mortem on a 3+ month bet
Pick the right prioritisation framework (MoSCoW / Kano / RICE / ICE / Opportunity Scoring) for a given scenario with rationale
Draft a Now/Next/Later outcome roadmap with success signals per outcome; identify a "Later" item that's being treated as committed delivery
Articulate a falsifiable strategic bet and an explicit "what we will NOT do" trade-off
Identify the activation aha moment for a PLG product by comparing retention curves; name the four PLG motions
Translate one tech debt item from engineering language into business impact a stakeholder would act on
Decide when to use the Ship-to-Learn loop and when to refuse it in enterprise context
Build a PM Context Pack and use it as a system prompt; design a minimal team context-repo structure with named owners
Run a kill analysis on one feature with usage data + maintenance cost; produce a migration path before announcing
Run a stakeholder interview (prep / conduct / synthesise) with AI assist; produce a structured findings doc with verified direct quotes
Analyse one legacy document and extract explicit requirements, implicit requirements, gaps, and stakeholder questions in 30 min
Frame a domain research plan covering the 4 axes (industry structure / regulation / terminology / norms) before SME engagement
Decompose one epic into 3–5 INVEST-passing user stories; split one oversized story by user role or workflow step (not by technical layer)
Run a backlog refinement ceremony with AI-pre-prepared inputs; classify each story as "ready for sprint" or "needs refinement" against a published checklist
Estimate 5 stories using planning poker grounded in past-velocity; identify when the spread signals refinement instead of estimation
Surface and classify dependencies for a 5-story sprint (technical / business / team) and identify the critical path before commit
Produce a solution specification for one feature naming UX architecture, integration requirements, business-rule implementation, and data flow — distinct from the PM-level spec
Build a weighted decision matrix comparing 3 solution options across business fit / TCO / risk / org impact / feasibility, with weights agreed before scoring
Draft a recommendation artefact (business case + risk register + roadmap + change-mgmt plan + approval ask) with falsifiable financial assumptions tied to measurable inputs


2 — Materials and Links
Required Materials

Executable spec template (with sections for behavior, acceptance criteria, eval criteria, non-functional, traceability)
Spec-quality evaluation rubric
Decision Memory format reference
Traceability matrix template (opportunity → spec → design → impl → tests → outcome)
Eval criteria pattern catalog (for AI features specifically)
Module 100's opportunity brief carry-forward (as input)
Elicitation prompts library — reusable prompt templates for the three elicitation sub-phases (Prepare / Conduct / Confirm), covering stakeholder analysis, technique selection, interview support, workshop facilitation, document analysis, pattern recognition, information consolidation, gap analysis, conflict resolution, quality assessment. Source: modules/drafts-from-sme/pm-ba/ba_module.md §2.1.4, §2.2.4, §2.3.4. [Interim location — these prompts will migrate to a dedicated module-templates file in a later round; cited path is the SME consolidation produced during module authoring, not the long-term home.]
Conflict detection & resolution prompts — two prompt templates (conflict detection across elicitation sessions + facilitated resolution support) for surfacing contradictory requirements and structuring resolution discussions. Source: modules/drafts-from-sme/pm-ba/ba_module.md §2.3.4 ("For Conflict Resolution Support"). Pair with the validation loop in the Deep Theory Advanced layer. [Interim location — these prompts will migrate to a dedicated module-templates file in a later round; cited path is the SME consolidation produced during module authoring, not the long-term home.]
Traceability tooling reference — when the team needs automated requirement-to-artifact traceability at scale, dedicated requirements platforms (Jama Connect, IBM DOORS Next, Azure DevOps Boards, Polarion) support forward + backward traceability matrices with AI-assisted link maintenance. The choice depends on regulatory load and integration with the team's spec store, not on tool brand. Principle: traceability that requires manual upkeep gets stale within one sprint. [Interim location — this tooling reference will migrate to a dedicated module-templates file in a later round.]
PM Context Pack template (markdown) — Product / Discovery / Delivery / Constraints sections, loaded as a system prompt so AI interactions start from the right place. Format defined in Deep Theory Expert.
Decision Memory entry template — Decision / Date / Context / Options / Rationale / Trade-offs / Reversibility / Owner / Review trigger. Format defined in Deep Theory Intermediate.
Problem Statement template — Target user segment / Primary JTBD / Friction (current state) / Consequence (cost) / Opportunity (future state). One page max.
Assumption Log template — one row per assumption with Impact (if wrong) / Current evidence level / Validation stage assigned (synthetic / prototype / metrics) / Owner / Status.
User-story template — As a [user], I want [goal], so that [outcome] + acceptance criteria + INVEST checklist (Independent / Negotiable / Valuable / Estimable / Small / Testable).
Dependency map template — rows = stories/features, columns = type (technical / business / team) / owner / status / risk if unresolved.
Sprint-planning readiness checklist (BA-owned) — AC falsifiable, user role named, dependencies identified, sized, no open blocking questions, eval rubric attached if AI feature.
Solution-options weighted decision matrix template — options × criteria × weights × scored value, with explicit TCO row breakdown (licensing + implementation + training + maintenance + opportunity cost).
Business-case template — exec summary / value proposition / financial model (NPV/IRR/payback) / risk register with named owners / implementation roadmap / change-management plan / approval ask.
Frameworks Reference (tiered)
Frameworks named across this module, tiered by how often a Staff+ PM/BA reaches for them. T1 = must know cold | T2 = strong to have | T3 = situational. Full usage guidance lives inside the linked section.

Tier	Framework	What it's for	Where covered
T1	SVPG Four Risks (Value/Usability/Feasibility/Viability)	Risk checklist every spec must address	Wide Block 4
T1	JTBD	The unit of user thinking — people hire products to do a job	Wide Block 2, Deep Intermediate
T1	North Star + Input Metrics	One orienting metric + 3–5 leading indicators	Deep Intermediate (data literacy)
T1	OKRs	Outcome-driven goal setting	Deep Intermediate
T1	RICE / ICE	Backlog prioritisation with a defensible score	Deep Intermediate
T1	AARRR (Pirate Metrics)	Funnel diagnostic — find which stage is leaking	Deep Intermediate (data literacy)
T1	Build–Measure–Learn / MVP	Lean loop — smallest test of riskiest assumption	Deep Advanced (validation loop)
T1	Pre-mortem	Surface failure modes before committing	Deep Intermediate (Decision Memory)
T1	2-way vs 1-way door	Reversibility test for decision speed	Deep Intermediate (Decision Memory)
T1	Decision Memory	Structured log of decisions with rationale	Throughout
T1	INVEST criteria	User-story quality checklist (Independent / Negotiable / Valuable / Estimable / Small / Testable)	Deep Intermediate (Work decomposition)
T2	Kano Model	Must-have / Performance / Delight classification	Wide Block 3, Deep Intermediate
T2	HEART (Google)	UX quality metrics	Deep Intermediate (UX literacy)
T2	Nielsen's 10 Heuristics	Usability evaluation checklist	Deep Intermediate (UX literacy)
T2	Continuous Discovery (Torres)	Weekly discovery cadence	Deep Expert
T2	Product Trio	PM + Designer + Engineer co-discovery	Wide Block 4
T2	3-Horizon Roadmap (Now/Next/Later)	Outcome-based roadmap planning	Deep Advanced
T2	PLG (Product-Led Growth)	Acquisition/activation/expansion via the product	Deep Advanced
T2	MoSCoW	Scope negotiation, release scoping	Wide Block 3, Deep Intermediate
T2	BPMN-style process mapping	Current/future-state workflow documentation	Deep Intermediate (BA elicitation), Deep Advanced (requirements analysis)
T2	SMART criteria	Goal grounding (Specific/Measurable/Achievable/Relevant/Time-bound)	Wide Block 2
T2	TCO (Total Cost of Ownership)	Comprehensive cost comparison for solution options including non-obvious costs (training, change mgmt, vendor lock-in)	Deep Intermediate (BA solution-design work)
T3	Power/Interest Map	Stakeholder prioritisation	Wide Block 4
T3	RACI matrix	Role accountability on a project	Wide Block 1, Deep Intermediate (BA elicitation)
T3	Opportunity Scoring	JTBD-based prioritisation when problem is validated	Deep Intermediate
T3	BMAD Method	AI-native agentic PRD pipeline	External References
T3	Team AI Operating System	Shared context repo for AI-native teams	Deep Expert
T3	ATX (Agentic Transformation Framework)	Mapping which activities move agent-first	Deep Advanced

Required Reading

Teresa Torres — Continuous Discovery Habits
Marty Cagan — Inspired
Eric Ries — The Lean Startup (Build–Measure–Learn, MVP)
Ash Maurya — Running Lean
Rob Fitzpatrick — The Mom Test
Alberto Savoia — The Right It (pretotyping)
Wes Bush — Product-Led Growth
Internal Knowledge

Examples of mature executable specs from past engagements
PM Guidebook (referenced by EPAM playbook)
BA accelerator pack (if available)
AI capability selection checklist (PM's call) — paired with M400's feasibility-confirmation rubric
Examples of running evaluator loops in production
External References (Optional)

Spec-Kit, Kiro, Blitzy — current SDD frameworks (survey-level)
BDD / Gherkin primer for behavior specs
Antonio DiMarzo — Agentic Transformation Framework (ATX) writeup
Teresa Torres — outcome-driven approaches (continuity with Module 100)
Anthropic evals cookbook
Public examples of LLM-as-judge eval rubrics
Karpathy — LLM-wiki format — Markdown + YAML frontmatter shape used for spec-packages in this module
BABOK Guide (IIBA) — canonical references for the named BA frameworks (MoSCoW, Kano, RACI, BPMN, SMART, stakeholder mapping)
Nielsen Norman Group — the 10 Usability Heuristics (the canonical reference for the heuristic checklist used in the UX literacy block)
Google HEART framework — UX measurement at scale (Happiness / Engagement / Adoption / Retention / Task Success)
Eric Ries, The Lean Startup — Build–Measure–Learn loop and the correct definition of MVP referenced in the validation-loop block
Dave McClure — AARRR / Pirate Metrics framework
BMAD Method — open-source agentic PRD workflow (BA agent → PM agent → Architect agent → Developer agent). Use as a reference for structuring AI-native PM/BA workflows, not as a mandatory tool.


3 — Practice
3.1 — Katas (muscle memory)
Eleven kata candidates total — pending a pruning pass back to the v2 standard (2 Wide + 3 Deep). The original 5 katas (200.1.1–200.1.2 + 200.2.1–200.2.3) stay stable; six new ones (200.1.3–200.1.5 + 200.2.4–200.2.6) are marked candidate and survive, merge, or drop in the next pass.
Wide katas cover: reading specs critically, writing one falsifiable AC, stakeholder mapping (RACI / power-interest), MoSCoW prioritisation, SMART goal rewrite. Deep katas cover: drafting one executable spec section, embedding an eval rubric, reverse-engineering one function, running a stakeholder validation loop, current/future/gap analysis triad, information consolidation from three sources. Kata artifacts do not feed the portfolio — they build the muscle memory the Practical Parts draw on.
Wide Katas (all learners)
Kata 200.1.1 — Reading a spec and finding the ambiguities
Time: ~15 min | Difficulty: Beginner | Audience: all learners Micro-skill: Identifying three categories of ambiguity in a written spec without writing a better one.
Tools, cost, and access:

Primary tool: any text editor or paper — free
If you don't have access: this kata is fully offline.
Challenge. Every role downstream of PM/BA spends real hours guessing what an ambiguous spec actually meant. Engineers guess implementation; QA guesses test cases; design guesses the user. Reading a spec critically — finding three categories of ambiguity in 15 minutes — is the most leveraged consumption skill in an L3 SDLC. It also makes you a better collaborator: you push back on ambiguity at the spec stage instead of compensating for it at your stage.
Input. A real spec from your team or this sample:

Feature: Smart Email Categorization

The system shall use AI to categorize incoming customer support emails 
into priority levels. The system should be accurate and respond quickly. 
Users should be able to override the AI's decision if needed. The system 
should learn from corrections over time and improve its accuracy.

Acceptance criteria:
- Emails are categorized within a reasonable time
- High-priority emails are routed appropriately
- The user interface is intuitive
- The system handles edge cases gracefully


Goal. A one-page ambiguity audit naming three categories of ambiguity in the spec with one specific example of each, plus one sentence per category on what a downstream role would have to guess.
Steps.

Read the spec slowly. Note your first impression.
Category 1 — Measurable ambiguity: what claims can't be measured? ("Accurate" — how accurate? "Quickly" — how quickly?) List two.
Category 2 — Behavioral ambiguity: what behaviors aren't specified? ("Learn from corrections" — learn how? With what frequency? What happens to old data?) List two.
Category 3 — Boundary ambiguity: what's not in scope? ("Edge cases" — which edge cases? "Override" — under what conditions?) List two.
For each category, write one sentence on what a downstream role (engineer, QA, designer) would have to guess to do their work.
Tips: failure modes I've actually seen.

If your ambiguities are all in one category, you're reading with one lens. Push for variety — every spec has measurable, behavioral, and boundary gaps.
If you say "the spec is fine, just needs more detail," you've missed the exercise. Detail is the cure; identifying where it's missing is the skill.
If you can't say what a downstream role would guess, you don't yet understand what that role needs. That's data — the gap is yours, not the spec's.
If you find more than six ambiguities, you've found the right number but should stop at three categories with two each. The discipline is categorical, not exhaustive.
Outcome. You can read a spec and identify three categories of ambiguity that will cause downstream guesswork.
Links.

INVEST in user stories
BDD by example — concrete acceptance criteria
Behavior-driven development primer


Kata 200.1.2 — Writing one falsifiable acceptance criterion for an AI feature
Time: ~15 min | Difficulty: Beginner | Audience: all learners Micro-skill: Converting an aspirational acceptance criterion into one that an LLM-as-judge could evaluate.
Tools, cost, and access:

Primary tool: any text editor — free
If you don't have access: this kata is fully offline.
Challenge. The single biggest difference between an L2 spec and an L3 spec is whether the acceptance criteria can be evaluated automatically. "The output should be accurate" is unjudgeable; "for 90% of inputs in category X, the output must satisfy Y" is judgeable. Writing one falsifiable criterion in 15 minutes teaches you what L3 PM/BA discipline actually feels like, even if you're not the one normally writing specs.
Input. One of these aspirational acceptance criteria (pick one or use your own):

"The chatbot should give helpful answers."
"The summarization feature should produce good summaries."
"The AI assistant should match the user's tone."
"The recommendation system should suggest relevant products."
Goal. A revised acceptance criterion (~3-5 sentences), written as an [[LLM-wiki page]] — one Markdown file with YAML frontmatter (title, feature_id, tags, date) and one section per AC, so it can be linked into an index.md catalogue and an append-only log.md. The criterion itself must:

Name a specific behavior or output property
Define a measurable threshold (percentage, range, count)
Specify how the criterion would be checked (LLM-as-judge with prompt; deterministic check; human review at threshold)
Name at least one edge case the criterion explicitly handles
Steps.

Pick one aspirational criterion. Write it down.
Identify the slippery word ("helpful," "good," "relevant," "matches tone"). What does it mean concretely?
Pick a measurable property. For "helpful answers" — does the answer address the question asked? Does it provide actionable next steps? Does it cite a source?
Set a threshold. "For 90% of test queries, the answer must address the question asked and provide at least one actionable next step." Don't pick "100%" — non-deterministic systems break on perfection.
Specify the check. "Evaluated by an LLM-as-judge with the following prompt: 'Does this answer address the user's question? Does it provide at least one actionable next step?' Both must be yes for the answer to pass."
Name one edge case. "If the user's question is ambiguous, the answer should ask a clarifying question instead of guessing; this passes the criterion."
Tips: failure modes I've actually seen.

If your threshold is 100%, you've designed for a deterministic world. Non-deterministic AI features need bands; 95% is a more honest ceiling for most production features.
If your check is "human review," you've avoided the L3 discipline. Human review is fine as a backstop, but the criterion should also be auto-evaluable.
If your "specific behavior" is itself fuzzy ("the answer is high-quality"), you've moved the ambiguity, not removed it. Push for concrete properties (length, structure, citation presence, factual claims).
If you can't name an edge case, you haven't thought about how the feature could fail. Every AI feature has failure modes; name one.
Outcome. You can convert an aspirational acceptance criterion into one that an LLM-as-judge or a structured check could evaluate, written as an LLM-wiki page that an agent could read, index, and update later.
Links.

Anthropic — building evals
G-Eval — LLM-as-judge with reasoning
INVEST criteria — testable user stories
Karpathy — LLM-wiki format


Kata 200.1.3 (candidate) — Stakeholder mapping with RACI / power-interest grid
Time: ~15 min | Difficulty: Beginner | Audience: all learners Micro-skill: Building one stakeholder matrix (RACI or power/interest) from 5–7 named stakeholders on a sample project.
Tools, cost, and access:

Primary tool: any text editor or paper — free
If you don't have access: this kata is fully offline.
Challenge. PM/BAs who can't name who decides, who's consulted, and who's affected ship specs that miss the people who'll block them at acceptance. A 15-minute mapping is the smallest unit of stakeholder discipline — and the artifact you can hand back to M100 to confirm coverage.
Input. A sample stakeholder list (or one from your running case):

VP Customer Support (sponsor)
Customer Support Lead (daily user)
IT Director (security gate)
Compliance Officer (regulatory gate)
Engineering Manager (build owner)
Two senior support agents (end users)
Goal. One stakeholder matrix in LLM-wiki shape (YAML frontmatter + a table). One sentence per stakeholder on relationship risk.
Steps.

Pick the format: RACI (Responsible / Accountable / Consulted / Informed) for tactical projects; power/interest grid for politically loaded ones.
List the 5–7 stakeholders down the rows; the matrix axes across the columns.
Fill the cells. For RACI, exactly one "A" per row.
For each stakeholder, write one sentence on relationship risk (what they could block, when).
Save as Markdown with YAML frontmatter (project_id, date, tags: [stakeholders, mapping]).
Tips: failure modes I've actually seen.

If everyone is "R" (responsible), no one is. Force one R and one A per row.
If your power/interest grid puts everyone in the high/high quadrant, you haven't calibrated — anchor each placement with one specific example.
Don't ask AI to invent stakeholders. Stakeholders are real names from project context; AI fills the matrix, not the list.
If "relationship risk" reads as "they might disagree," sharpen it: which decision, which call, what happens then.
Outcome. A stakeholder matrix that names who you need in the loop, the rhythm of engagement, and one named risk per relationship.
Links.

RACI matrix overview (PMI)
Mendelow power/interest grid


Kata 200.1.4 (candidate) — MoSCoW prioritisation on 5 user stories
Time: ~15 min | Difficulty: Beginner | Audience: all learners Micro-skill: Classifying 5 user stories as Must / Should / Could / Won't, with one-sentence rationale each and a target release.
Tools, cost, and access:

Primary tool: any text editor — free
If you don't have access: this kata is fully offline.
Challenge. Most teams "prioritise" by gut feel and end up with an undifferentiated backlog where everything is urgent. MoSCoW is the cheapest framework that forces hard choices: Must means the release fails without it; Won't means we're not building it this release. Producing a defensible MoSCoW table in 15 minutes teaches the discipline at scale.
Input. 5 user stories — use these or from your running case:

As a support agent, I want the AI to pre-load order history when a ticket opens, so I can respond faster.
As a support agent, I want to override the AI's category suggestion with one click.
As a customer, I want a chat assistant to answer my question without waiting for an agent.
As a manager, I want a weekly report on AI-suggestion accuracy by category.
As an engineer, I want the AI to escalate to me when confidence is below 70%.
Goal. One Markdown table classifying each story as M/S/C/W, with one-sentence rationale and the target release.
Steps.

Pick a target release date or sprint — Must/Won't only mean something against a fixed horizon.
For each story, apply the test: "does the release fail without it?" → Must.
Apply "is this what differentiates the product?" → Should.
Apply "nice to have, release still ships without it?" → Could.
Everything else is Won't (this release).
Write one-sentence rationale per story.
Tips: failure modes I've actually seen.

If all 5 are Must, you haven't prioritised. Force at least one of each category.
If your rationale is "the user wants it," you've described demand, not value. Tie to outcome lift, risk reduction, or release dependency.
Don't classify in the abstract — pick a release date so Must/Won't become concrete.
"Won't (this release)" is the most valuable column — it tells your team what they don't have to build.
Outcome. A MoSCoW table for 5 stories that you could defend to a stakeholder, with a named release horizon.
Links.

MoSCoW method (DSDM)
Atlassian — prioritisation frameworks (MoSCoW + Kano)


Kata 200.1.5 (candidate) — Converting a vague business goal into SMART
Time: ~15 min | Difficulty: Beginner | Audience: all learners Micro-skill: Rewriting one fuzzy business goal as Specific/Measurable/Achievable/Relevant/Time-bound, paired with one falsifiable success metric.
Tools, cost, and access:

Primary tool: any text editor — free
If you don't have access: this kata is fully offline.
Challenge. M100 hands PMs goals like "improve customer support efficiency." Without a SMART rewrite, the spec can't be measured against the goal and teams end up arguing about whether the feature "worked." Fifteen minutes here gives you the rewrite muscle for any inherited goal.
Input. One vague goal (pick or use your own):

"Improve customer support efficiency."
"Make the product feel smarter."
"Reduce churn."
"Increase agent productivity."
Goal. A one-line SMART goal + one falsifiable success metric (LLM-as-judge or deterministic check).
Steps.

Write the vague goal at the top.
Specific — which exact process, which scope?
Measurable — name the metric (number, percentage, time).
Achievable — realistic given current capacity? Reference past velocity or known constraints.
Relevant — ties to which business outcome from M100?
Time-bound — by when?
Write the rewritten goal as one sentence.
Pair it with one falsifiable success metric ("Measured by X reaching Y by Z").
Tips: failure modes I've actually seen.

If your metric is "user satisfaction" (vague), you've moved the ambiguity. Pick CSAT score, NPS lift, ticket resolution time — something countable.
If Time-bound is "ASAP," you've avoided the question. Pick a date or sprint.
If Achievable is "yes, because we want to," you haven't checked. Reference past velocity or a known constraint.
One SMART rewrite that survives stakeholder scrutiny beats five that sound good but can't be measured.
Outcome. A SMART goal and falsifiable success metric that downstream roles can build against.
Links.

SMART criteria — original Doran 1981
Teresa Torres — outcome wording (continuity with M100)


Deep Katas (PM/BA specialists only)
Kata 200.2.1 — Drafting one executable spec section from an opportunity brief
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Translating one opportunity brief paragraph into one executable spec section with traceability.
Tools, cost, and access:

Primary tool: any chat assistant (Claude, ChatGPT, Gemini) — free / freemium
Alternative tools: text editor with no AI
If you don't have access: do this kata as a text-only exercise.
Challenge. The hand-shape from opportunity to spec is the L3 PM/BA's most-repeated daily move. AI accelerates the drafting but doesn't change what makes a spec section executable: explicit behavior, falsifiable criteria, named consumers, traceability back to the opportunity. This kata practices the hand-shape once at small scale, so you can do it at speed for real specs.
Input. One paragraph from your Module 100 opportunity brief (or use this sample):

"Customer support agents spend ~40% of their time looking up account history across three systems before responding to a ticket. An AI assistant that pre-loads the relevant account context when a ticket is opened — order history from Commerce, support history from Zendesk, contact preferences from CRM — would save ~15 minutes per ticket and reduce average first-response time. Value hypothesis: AI-pre-loaded context reduces agent ramp-up time by 50% without reducing response quality."


Plus your sandbox repo.
Goal. One executable spec section (~one page) for the feature implied by the opportunity paragraph, written as an LLM-wiki page (YAML frontmatter at top — feature_id, traces_to, tags, date — then named sections). Contains: behavior description, 3 falsifiable acceptance criteria, 1 embedded eval criterion, explicit traceability back to the opportunity.
Steps.

Read the opportunity paragraph. Name the feature in one sentence at the top of your spec file; add YAML frontmatter (feature_id, traces_to, tags, date).
Use a chat assistant to draft a first version. Prompt:

Convert this opportunity brief paragraph into one executable spec section.Include: behavior description, 3 falsifiable acceptance criteria, and 1eval criterion suitable for LLM-as-judge. Use Markdown with H2 sections.Opportunity: [paste paragraph]



Read the draft critically. Find one place where the AI hedged ("the system should reasonably support…"). Rewrite that line to be falsifiable.
Verify each acceptance criterion against the test: "Could an LLM-as-judge evaluate this pass/fail?" Rewrite any that fail the test.
Add the traceability line: "Traces to opportunity brief paragraph: [quote first 10 words]." Make it explicit.
Commit to version control with a message naming the spec section and its source opportunity.
Tips: failure modes I've actually seen.

If the AI's first draft has 8 acceptance criteria, you've let it run wide. Cap at 3-5 for one spec section; if you need more, the section is doing too much.
If your eval criterion grades fluency or surface quality ("the output is well-formatted"), you've graded the wrong thing. Eval criteria for AI features grade task success: did the agent do what the user actually needed?
If you find yourself writing "the agent auto-does X; human approves Y," stop — that's an architecture call (M400 owns runtime boundaries). Your spec names what the product does; runtime auto-vs-human-approval is downstream.
If your spec section is more than one page, you're trying to do more than one section. Split.
Outcome. You can translate one opportunity brief paragraph into one executable spec section with traceability, in 30 minutes, using AI as a drafting partner.
Links.

Spec-Kit — example executable spec templates
BDD by example — Gherkin patterns for acceptance criteria
Anthropic — prompting for structured output (use XML tags)


Kata 200.2.2 — Embedding an eval rubric in a spec
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Co-authoring one eval rubric at spec time that QA can adopt directly.
Tools, cost, and access:

Primary tool: any text editor — free
Alternative tools: any chat assistant for prompt drafting
If you don't have access: this kata works fully offline.
Challenge. Most teams treat evals as a QA artifact, produced after the spec, often after the implementation. The L3 move is co-authoring evals at spec time, embedded directly in the spec. This eliminates the "what did the PM actually want?" round-trip and gives engineers an unambiguous target. Producing one eval rubric in 30 minutes — even for a feature that doesn't exist yet — teaches you what the eval-at-spec-time discipline feels like.
Input. One AI feature from your running case (or the customer-support pre-loader from Kata 200.2.1). Plus your existing spec section if you completed 200.2.1, or a fresh feature description.
Goal. An eval rubric embedded in the spec, with: 3 quantitative metrics (with thresholds), 2 qualitative metrics with LLM-as-judge prompts, 1 behavior-band metric (percentage of inputs satisfying a property), 3 golden examples (input + expected behavior), and a "judge validation" note.
Steps.

Open the spec section (yours from 200.2.1 or a fresh one). Add a new section: ## Eval Rubric.
Write 3 quantitative metrics. Each is: Name (e.g., "First-response latency")
Definition (e.g., "time from ticket open to first AI suggestion")
Threshold (e.g., "< 3 seconds at P95")
Measurement source (e.g., "platform telemetry")
Write 2 qualitative metrics. Each is: Name
LLM-as-judge prompt (one paragraph; the judge will read the AI's output and answer pass/fail with a reason)
Threshold (e.g., "≥ 90% pass rate over 100 production samples")
Write 1 behavior-band metric: "For 95% of tickets where the customer has a recent order, the pre-loaded context includes the order details."
Write 3 golden examples: Example 1: a happy-path ticket where the feature works
Example 2: an edge case the feature must handle (e.g., new customer with no history)
Example 3: a "should fail / should escalate" case (e.g., ambiguous customer identity) For each, name input, expected behavior, and how to grade it.
Add a one-sentence judge-validation note: "Before relying on the LLM-as-judge in production, grade 5 examples by hand and confirm the judge agrees on at least 4/5."
Commit the embedded rubric to version control alongside the spec.
Tips: failure modes I've actually seen.

If your three quantitative metrics are all latency/cost/error rate, you've reproduced traditional service metrics. AI features need at least one metric on task success — did the agent do what the user actually needed?
If your LLM-as-judge prompts are vague ("rate the quality"), the judge will be inconsistent. Specific prompts produce consistent grading: "Does this pre-loaded context include all three: recent order, recent support ticket, and contact preferences? Reply yes/no with a one-sentence reason."
If your behavior-band metric is 100%, you've designed for a deterministic world. Use 90-95% bands for L3 features.
If your three golden examples are all happy-path, you've designed for the demo, not for production. The "should fail / should escalate" case is the most important — it's what catches model regressions.
If you skip the judge-validation note, you're trusting an unvalidated judge, which is L2 thinking. The note is the link to QA's Module 600 discipline.
Outcome. You can embed an eval rubric in a spec that QA can adopt directly, with quantitative, qualitative, and behavior-band metrics plus judge-validation guidance.
Links.

Anthropic — building evals
G-Eval — LLM-as-judge frameworks
Hugging Face — dataset cards as provenance for golden datasets


Kata 200.2.3 — Reverse-engineering one function into a requirements doc
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Translating one piece of legacy code into a requirements doc with intent and traceability, using AI assistance.
Tools, cost, and access:

Primary tool: any chat assistant or AI coding tool — free / paid
Alternative tools: text editor with no AI (manual reverse-engineering)
If you don't have access: do this kata with a chat assistant in browser.
Challenge. One of the highest-ROI L3 PM/BA workflows is reverse-engineering legacy code into requirements: turning "what the code does" into "what the users actually need." Most teams skip this because it's unglamorous; the ones that do it well unlock huge migration and modernization wins. Producing one reverse-engineered requirements doc in 30 minutes — for a small function — teaches you the discipline at scale.
Input. One legacy function from your running case (or use this sample Python function):

def calculate_shipping_cost(weight_kg, destination_country, customer_tier):
    base = 5.0
    if destination_country in ['US', 'CA', 'MX']:
        rate = 1.2
    elif destination_country in ['UK', 'DE', 'FR', 'ES', 'IT']:
        rate = 2.5
    else:
        rate = 4.0
    
    cost = base + (weight_kg * rate)
    
    if customer_tier == 'gold':
        cost *= 0.8
    elif customer_tier == 'silver':
        cost *= 0.9
    
    if weight_kg > 30 and destination_country not in ['US', 'CA']:
        cost += 15.0
    
    return round(cost, 2)


Plus a chat assistant.
Goal. A requirements doc (~half a page) that names: the business intent (why this code exists), the rules (what it does, in domain language), the user-facing behavior (what users experience), the implicit policies (what the code assumes about pricing), and three questions for stakeholders (things the code doesn't tell you).
Steps.

Read the code. Don't translate it line-by-line yet.
Use a chat assistant to draft a first-pass requirements doc. Prompt:

I'm reverse-engineering legacy code into requirements. Read this function and produce a requirements doc with:- Business intent (why does this code exist?)- Rules (what does it do, in domain language?)- User-facing behavior (what does the user experience?)- Implicit policies (what assumptions does the code make?)- Three questions for stakeholders (what does the code NOT tell us?)Function:[paste code]



Read the AI's draft critically. Identify one rule it stated mechanically ("if customer_tier is 'gold', multiply by 0.8") and rewrite in domain language ("gold-tier customers receive a 20% shipping discount").
Identify one implicit policy: something the code does that isn't documented. Example: "shipping cost for international heavy items (>30kg) includes a $15 surcharge — but not for US/CA destinations. Why?" Write it as a question.
Sharpen the three stakeholder questions. Each should be one a real PM/BA would ask the business owner — not "why is the rate 1.2?" but "are the country tiers (NA, EU, RoW) deliberate, or accidental from incremental additions?"
Add a traceability note: "Reverse-engineered from [file path]::calculate_shipping_cost. Doc reflects code as of [date]. Future changes to the function should be reflected here OR justify removing this doc."
Commit to version control.
Tips: failure modes I've actually seen.

If your requirements doc is a literal English translation of the code ("if the country is US, CA, or MX, set rate to 1.2"), you've transcribed, not reverse-engineered. The intent is the question "why these three countries grouped together?"
If your stakeholder questions are all technical ("why round to 2 decimals?"), you've missed the business layer. Real reverse-engineering surfaces decisions like "is silver-tier still a thing we offer? Did we ever promise gold-tier 25%?"
If you can't name an implicit policy, look at the code's conditionals. Every branch encodes a policy decision someone made and forgot to document.
If your doc is two pages, you've gone too detailed. Half a page is enough for one function; the discipline scales.
If you skip the traceability note, the doc will silently drift from the code. The note is what keeps it honest.
Outcome. You can reverse-engineer one legacy function into a requirements doc with business intent, domain rules, implicit policies, and stakeholder questions — in 30 minutes, using AI assistance.
Links.

Working effectively with legacy code (Feathers) — the foundational text
Strangler Fig pattern for legacy modernization
Anthropic — code understanding with Claude (Claude Code overview)


Kata 200.2.4 (candidate) — Stakeholder validation loop on one draft spec
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Running a synthetic validation cycle — draft → "stakeholder" feedback → corrections → conflict log.
Tools, cost, and access:

Primary tool: any chat assistant — free / freemium
Alternative tools: text editor with no AI (write the feedback yourself in a peer's voice)
If you don't have access: do this kata with a colleague playing stakeholder.
Challenge. Specs that go to engineering without a validation loop produce surprise rework — engineers build the wrong thing because the stakeholder never confirmed the right one. A 30-minute simulated loop teaches the rhythm you'll need with real stakeholders, in the safe environment of a synthetic one.
Input. One draft spec section (from Kata 200.2.1 or fresh) plus a chat assistant. If you don't have a spec yet, draft a quick one for "AI pre-loads customer context when a support ticket opens."
Goal. A spec section, a "feedback round" transcript, a captured-corrections list, one named conflict, and a resolution path.
Steps.

Open your spec section (or draft a fresh one in ~10 min).
Use a chat assistant in stakeholder persona: "You are a customer support team lead with 5 years' tenure who owns escalation policy. Read this spec. Tell me what's missing, what's wrong, and what you'd push back on. Be skeptical — push back if anything is vague." Save the response.
Read the feedback critically. Identify 2–3 corrections worth applying.
Apply the corrections to the spec.
Generate a second pass: "Now read the revised version. What's still missing or contradictory?"
Identify one conflict (where the stakeholder's correction contradicts another input, e.g., the opportunity brief). Write a resolution path: "We chose X over Y because Z; deferred decision on W to Architecture."
Save the spec, both feedback rounds, and the conflict log.
Tips: failure modes I've actually seen.

If the AI stakeholder always agrees, you've under-prompted. Add: "Be skeptical. Push back if anything is vague. Cite the spec line you're objecting to."
If your conflict log says "we'll figure it out," you've avoided the work. Name the call, who makes it, and when.
Don't let the AI persona drift — re-anchor in role and tenure between rounds.
One thorough validation loop beats three superficial ones.
Outcome. You can run a stakeholder validation loop on a real spec, with corrections logged and one conflict surfaced with a resolution path.
Links.

Internal: DEEP_Elicitation. Confirm Elicitation Results (BA accelerator pack — see modules/v2/pm-ba-drafts/)
Stakeholder validation patterns (BABOK §10)


Kata 200.2.5 (candidate) — Current-state → future-state → gap analysis triad
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Producing a current-state diagram, future-state diagram, and named gap list for one workflow.
Tools, cost, and access:

Primary tool: any chat assistant + text editor (or PlantUML for BPMN-style diagrams)
Alternative tools: paper and pen — BPMN polish doesn't matter; specificity does
If you don't have access: do this kata text-only with bulleted process steps.
Challenge. A spec that doesn't name the gap is a spec that's solving the wrong problem. Producing the triad in 30 minutes for one workflow teaches the discipline at scale — the rhythm you'll repeat for every meaningful feature.
Input. One workflow from your running case (e.g., the customer-support ticket flow). Plus the opportunity brief from M100.
Goal. Three artifacts in one Markdown doc: (1) current-state diagram (BPMN-style text or PlantUML), (2) future-state diagram with the AI feature in place, (3) named gap list with priority.
Steps.

Describe the current workflow in 5–7 steps (actors, hand-offs, decisions).
Identify pain points in current state (3–5 named issues).
Design the future state: where does the AI feature plug in? What changes for each actor?
List the gaps: capability gap (what the system can't do today), process gap (what the workflow doesn't support), data gap (what information isn't available), skill gap (what people don't yet know).
Prioritise the gaps (which 2–3 must be closed for the spec to ship?).
Save all three as one Markdown doc with YAML frontmatter (workflow_id, date, tags: [gap-analysis]).
Tips: failure modes I've actually seen.

If your current state is "we have problems," you haven't documented it. Name actual steps, actors, hand-offs, decision points.
If your future state is "the AI does it," you haven't designed it. Name what changes about the human workflow.
"Gap" means what's not there that needs to be there to enable the future — not just "what's wrong now."
Pen-and-paper BPMN is fine. The format isn't the discipline; the named gaps are.
Outcome. A current/future/gap triad that becomes direct input to the spec.
Links.

BPMN 2.0 quick reference
Process mining tools survey — Celonis / Signavio / UiPath


Kata 200.2.6 (candidate) — Information consolidation from three sources
Time: ~30 min | Difficulty: Intermediate | Audience: PM/BA specialists Micro-skill: Synthesising three sources (transcript snippet, survey output, ticket sample) into one unified findings doc with conflict callouts and a quality scorecard.
Tools, cost, and access:

Primary tool: any chat assistant — free / freemium
Alternative tools: text editor with no AI (slower but works)
If you don't have access: do this kata with the chat assistant in browser.
Challenge. Real elicitation produces noise. Most teams advance to specs without consolidating sources, hiding contradictions until engineering surfaces them. The discipline of synthesising 3 sources in 30 minutes teaches what an L3 BA does daily.
Input. Three synthetic sources (use these or build from running case):

Interview snippet (one quote): "Agents already know the customer's history by the time they read the ticket — what they need is the answer suggestion, not more context."
Survey output (5 responses): 3 of 5 agents ranked "context pre-loading" as the top need; 2 of 5 ranked "answer suggestion" first.
Ticket sample (3 tickets): All three required agents to look up purchase history before responding; none referenced an existing answer template.
Goal. One unified findings doc in LLM-wiki shape, with: sections per theme, conflict callouts (where sources disagree), a quality scorecard (clarity / actionability / completeness / consistency / traceability, 1–5 each with one-sentence justification).
Steps.

Read all three sources slowly. Note your first impression of the disagreements.
Use a chat assistant to draft a thematic synthesis. Prompt:

Consolidate these three sources into one findings doc. Structure by theme,not by source. Where sources disagree, write a "Conflict" callout with whateach source says, why they might differ, and a resolution path.[paste sources]



Read the AI draft critically. Restructure if it's source-by-source (a common AI failure).
Add a ## Conflicts section listing each disagreement explicitly.
Write a ## Quality scorecard at the bottom: 5 axes, 1–5 each, one-sentence justification each.
Save as Markdown with YAML frontmatter (sources: [interview, survey, tickets], date, conflicts_open: N).
Tips: failure modes I've actually seen.

If your findings doc is structured "Interview said… Survey said… Tickets said…", you've transcribed not consolidated. Restructure by theme.
If you find zero conflicts, you're not looking. Real sources always disagree somewhere; in the sample, the interview and the tickets disagree about whether context is pre-loaded.
If your quality scorecard is all 5s, you didn't grade honestly. Pick the lowest axis and justify why.
One thoroughly consolidated source beats five "summarised" ones.
Outcome. A consolidated findings doc you'd hand to the next phase as direct spec input, with conflicts named and quality graded.
Links.

Internal: DEEP_Elicitation. Confirm Elicitation Results (BA accelerator pack — see modules/v2/pm-ba-drafts/)
Information synthesis patterns (BABOK §10)


3.2 — Practical Part (integration → portfolio carry-forward)
Wide Practical Part
Why This Matters for You
You're not writing the production spec — but you're producing a structured requirements document for one AI feature in the running case, with falsifiable acceptance criteria and eval criteria. After two hours you'll have an artifact that your role's later katas can consume: engineers can implement it, QA can test it, designers can prototype against it. The skills you practiced in the Wide Katas (200.1.1 reading specs critically and 200.1.2 writing falsifiable criteria) come together here.
Goal
Produce one requirements document with acceptance criteria and eval criteria for one AI feature from the running case, suitable for downstream consumption.
Time
~120 min.
Audience
Non-specialists.
Prerequisites
Wide Theory + both Wide Katas completed; opportunity brief from Module 100 in hand.
Tools, Cost, and Access

Primary tool: any chat assistant — free / freemium
If you don't have access: text editor only; the kata still works at a slower pace.
Skills bundled here

From Kata 200.1.1: identifying ambiguity in specs
From Kata 200.1.2: writing falsifiable acceptance criteria
New in this Practical Part: embedding eval criteria, packaging the spec in LLM-wiki shape (frontmatter + sections), surfacing one ambiguity for resolution
Mandatory Output
A requirements + acceptance criteria document for one AI feature from the running case, written as an LLM-wiki page (Markdown with YAML frontmatter and named sections, suitable for inclusion in a team index.md catalogue). Contains:

YAML frontmatter: feature_id, traces_to, tags, date, evaluators
Feature name and one-paragraph description grounded in the opportunity brief
3–5 user stories or behavioral specifications
Falsifiable acceptance criteria per story (must be testable by a human OR an LLM-as-judge)
Eval criteria for the AI behavior — at least one quantitative and one qualitative measure
Traceability line: which opportunity (from the brief) this addresses
One open question or ambiguity surfaced and called out
Optional starter scaffold
If you've never written a spec, use this skeleton:

---
feature_id: [short-kebab-case-id]
traces_to: [opportunity-brief paragraph or section ID]
tags: [domain-tag, capability-tag]
date: YYYY-MM-DD
evaluators: [llm-judge, deterministic-check]
---

# [Feature Name]

## Description
One paragraph grounded in the opportunity brief: what problem this solves, 
for whom, with what value.

## User Stories
- As a [user], I want to [goal], so that [outcome].
- ...

## Acceptance Criteria
For each story:
- [Specific, testable behavior]
- [Specific, testable behavior]

## Eval Criteria
- Quantitative: [metric, threshold, measurement source]
- Qualitative: [metric, LLM-as-judge prompt, pass threshold]

## Traceability
Traces to opportunity: [quote first 10 words of the relevant paragraph]

## Open Question
[One thing you didn't have enough information to specify]


Kata Expectations

Use a chat assistant to draft, then deliberately challenge its first output
Each acceptance criterion should pass the test: "could an LLM-as-judge evaluate this against an output and produce a pass/fail?"
Commit to version control next to the opportunity brief
One feature, fully specified, beats five features half-specified
Outcomes
By the end of the Wide Practical, the non-specialist:

Has produced a real spec with embedded eval criteria
Has experienced first-hand the difficulty of writing falsifiable behavior criteria for AI
Has a spec their own role's later katas can consume as input
Can describe the PM/BA → downstream handoff weaknesses from the consumer's side


Deep Practical Part
Why This Matters for You
This is where the three Deep Katas converge into one piece of real PM/BA work. You'll produce a spec-package for one feature from the running case — executable, evaluable, traceable — plus a reusable spec-drafting prompt or agent that your team could adopt. This artifact is the most-consumed carry-forward in the course: Design, Architecture, Engineering, and QA all build on what you produce here. Five hours sounds like a lot until you realize three of those hours are disciplines you already practiced in the katas.
Goal
Produce a reusable spec-package — a Spec-Driven Development asset built around the running case — that demonstrates L3 PM/BA discipline: executable, evaluable, traceable, reusable. Plus a reusable spec-drafting workflow.
Time
~300 min.
Audience
PM/BA role specialists.
Prerequisites
Deep Theory + all 3 Deep Katas completed; opportunity brief from Module 100 in hand.
Tools, Cost, and Access

Primary tools: chat assistant or AI agent with prompt persistence — free / paid (varies)
If you don't have access: the spec is producible; the reusable prompt artifact requires AI tooling. Honest README must say so if you can only produce the static spec.
Skills bundled here

From Kata 200.2.1: drafting one executable spec section with traceability
From Kata 200.2.2: embedding eval criteria at spec time
From Kata 200.2.3: reverse-engineering as a discipline (used if your running case has existing code)
New in this Practical Part: assembling spec sections into a full spec-package; building a reusable spec-drafting prompt; adding Decision Memory at the spec level
Mandatory Output
A reusable AI Factory building block, consisting of:

A spec-package (mini one-pager) for one feature from the running case, written as an executable Spec in LLM-wiki shape (YAML frontmatter + named sections, linkable from an index.md) with:Product / Solution Vision — one paragraph above the behavioural spec naming what we're building and why. Sits above implementation detail; survives spec iteration.
Proposed AI Capabilities — a 2–4 row table (Capability | Autonomy proposal | M400 confirmation needed?) naming which AI capabilities the product offers and at what autonomy. PM proposes; Architecture (M400) confirms feasibility.
Behavioral specification (non-deterministic where appropriate)
Acceptance criteria, each evaluable by LLM-as-judge or deterministic test
Embedded eval rubric (at least 3 metrics: quality, behavior, cost or latency)
Explicit traceability: opportunity-ID → spec-ID, plus placeholders for design-ID, impl-ID, test-ID
Decision Memory section: scope decisions made, alternatives rejected, deferrals noted
(Runtime auto-vs-human-approval is not authored here — that's M400 Architecture's call. If you need to express constraints on autonomy, do it in Decision Memory as a deferral to Architecture.)
A reusable spec-drafting prompt or small agent (version-controlled):Takes an opportunity brief as input
Produces a structured spec following the team's format
Includes a self-evaluation step against a spec-quality rubric
Is rerunnable: different opportunity briefs produce structurally consistent specs
A short Honest README explaining how to use the prompt/agent, what context it needs, how it's evaluated, and how it fits into the team's existing requirements flow.
Kata Expectations

The spec must be hand-offable: a competent engineer, designer, and QA could each begin work from it without further clarification
The prompt/agent must be rerunnable and produce consistent structure
The eval rubric must be specific enough that two different evaluators (human or AI) would agree on a pass/fail for the same output
Decision Memory must be real — not "we chose option A" but "we chose A over B because C, deferred D until E"
Version-control everything as a discoverable directory
Tips: failure modes I've actually seen

If your spec is more than 3 pages, it's doing too much. Real executable specs are tight; long specs hide ambiguity in volume.
If your reusable prompt produces wildly different output structure on different briefs, you haven't constrained it enough. Add an output template the agent must follow.
If your eval rubric grades the spec's prose quality ("the spec is well-written"), you've graded the wrong thing. Spec rubrics grade structure, completeness, and falsifiability.
If your Decision Memory has only positive decisions ("we chose A"), it's not memory — it's a press release. Real Decision Memory includes "we considered B but rejected because…" and "we deferred C because we didn't yet know D."
If your Honest README says the spec-package is "production-ready," it isn't honest. Every spec has gaps; name where downstream roles will have to come back with questions.
Outcomes
By the end of the Deep Practical, the PM/BA specialist has:

A real, reusable spec-package ready for the bootcamp
A reusable spec-drafting artifact that scales personal skill into team capability
Practiced embedding evals at spec time, not after
Validated the artifact against the "could a colleague use this without me?" test
An asset that subsequent role modules (Design, Architecture, Engineering, QA) will consume directly


4 — Carry-Forward

Artefact name: Spec-package — LLM-wiki-shaped executable spec with embedded eval criteria, AI capability selection, and traceability. Plus (for specialists) the reusable spec-drafting prompt and Honest README.
Consuming stage(s): Multiple downstream modules in parallel — this is the most-consumed carry-forward in the course: Module 300 (Design) — prototypes from the spec; personas grounded in the value hypothesis.
Module 400 (Architecture) — NFRs, architectural constraints, and proposed AI capabilities from the spec. Architecture confirms feasibility and owns runtime boundaries (auto vs human-approval).
Module 500 (Engineering) — implementation against the spec; eval criteria become CI gates.
Module 600 (Quality) — test cases and evals from the embedded eval rubric; capability scope tells QA what behaviours to cover.
Module 700 (Data) — spec-stated data dependencies and knowledge-layer requirements.
Module 800 (Infrastructure) — NFRs become operational requirements.
Module 900 (Security) — proposed AI capabilities and spec-stated trust requirements scope threat modelling and security agent work.
Module 1000 (Delivery & Project Management) — spec quality is the highest-leverage L3 management move; embedded eval criteria seed performance tracking.
Module 1111 (Final Assembly Line) — the spec-package is the central document the rest of the workflow builds on.
Format: Markdown, version-controlled. For specialists, lives alongside the spec-drafting prompt/agent and Honest README in a discoverable directory.


5 — Practical Application
In the next 48 hours:
For non-specialists (Wide path):

Open the most recent spec your team produced. Apply Kata 200.1.1's three-category ambiguity audit. You'll find at least one ambiguity that's about to cost you guesswork.
Pick one acceptance criterion from your current sprint. Ask Kata 200.1.2's test: "Could an LLM-as-judge evaluate this?" If not, propose a rewrite.
For specialists (Deep path):

Open your team's most recent spec. Check whether it has embedded eval criteria. If not, add one for one user story based on Kata 200.2.2.
Pick one legacy function your team has been meaning to migrate. Try Kata 200.2.3's reverse-engineering pass on it. Notice if the requirements doc surfaces decisions nobody wrote down.
Commit a spec-drafting prompt to version control today — even a draft. Notice if anyone on your team uses it.
The next time you draft a spec with AI, embed the eval criteria during drafting, not after. Notice how the constraint changes the draft.


6 — Assessment
Knowledge Check (Retrieval Practice)

What does "behavior over output" mean for acceptance criteria of an AI feature? Give one example.
Why are eval criteria part of the spec rather than a QA artifact produced later?
What is Decision Memory and what does a useful Decision Memory entry contain?
Self-Reflection (Falsifiable)

In my team's last sprint, would any of the user stories pass the "could an LLM-as-judge evaluate this?" test? Name one that would and one that wouldn't.
What domain knowledge sits in my head (or my Slack DMs) that should be in a Decision Memory or spec library? Pick one decision from last quarter and ask: would my successor know why?
Do my team's AI features have eval criteria written at spec time, or are they added later by QA (or never)? What would change if the next spec required them at spec time?
