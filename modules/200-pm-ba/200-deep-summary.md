---
type: module-summary
module: 200-pm-ba
track: deep
prerequisites: [10, 20, 100]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-06-18
---

# Module 200 — Product Management & BA · Deep summary

## In a nutshell

At L2 the PROD/BA still owns the spec by hand; AI is a copilot that drafts stories and matrices faster. This Deep track is for the specialists who turn a validated opportunity into the executable spec the whole SDLC builds against — Product Managers, Product Owners, and Business Analysts. The durable anchor: **the four-block operating model — Context Engineering → Spec Co-Creation → Agentic Prototyping → Outcome Auditing — is the spine, and every framework is vocabulary inside one block; the L3 hinge is evaluator-driven requirement definition, where you write the eval before the feature so "working" is a number a release can be gated on.** It sits downstream of Consulting/SME and upstream of every build role: you receive the Opportunity Brief and hand back the spec package. The theory is one workflow taught at three depths — Intermediate (mandatory), Advanced, and Expert (both selective by maturity).

## Role Context

- **Who it's for.** Product Managers, Product Owners, Business Analysts (and the expanded BA roles).
- **What the role does (plain verbs).** Frames the product and solution; specifies the executable spec — stories, acceptance criteria, embedded eval criteria, business rules, NFRs; validates against synthetic and real signal before engineering invests; prioritises the backlog and maintains the traceability matrix; records scope decisions and rationale in Decision Memory.
- **Where it sits.** Downstream of Consulting/SME, upstream of every build role. You receive the Opportunity Brief (value hypothesis, ROI, risk-gate verdict); you hand back JTBD and scope to Design, the behavioural spec and NFRs to Architecture, LLM-judgeable acceptance criteria to Engineering, and the embedded eval rubric to QA.
- **What you do not own.** Implementation, the UI visual design (Design owns the pixels; you own the usability *requirements*), the technical architecture (you state the requirements *of* it), and production sign-off.
- **The L2 → L3 shift.** At L2 the human owns the spec and AI assists with drafting; what stays human is scope, prioritisation, ethics, and "good enough to ship." At L3 the work restructures around reusable assets and a continuous loop — spec libraries, the eval written before the feature, continuous discovery, and a shared context repo every agent reads — and the role gains reach without disappearing.

## Why this matters for you

You are the highest-impact role in an L3 SDLC: spec quality compounds downstream, and AI amplifies whatever clarity — or ambiguity — you ship. A falsifiable acceptance criterion downstreams cleanly into a design, a test, and an eval; an ambiguous one downstreams into three different guesses, built fast and confidently. This track teaches you what an L3 spec looks like and how to produce specs as a reusable *team capability*, not one-off documents.

![AI as spec copilot at L2 versus spec-as-contract at L3 — the same PROD/BA role compared across the spec, what "working" means, eval timing, discovery cadence, and where decision rationale lives.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track is one workflow taught at three depths — Intermediate (mandatory, ~90 min) → Advanced (~60 min) → Expert (~30 min), both selective by maturity. Here is each discipline in brief, in theory order.

- **The 4-block operating model (Intermediate).** The spine: Context Engineering (curate the inputs that make spec-drafting agents accurate) → Spec Co-Creation (draft executable specs with AI as a synthesis-and-challenge partner, not a ghost-writer) → Agentic Prototyping (throwaway prototypes that validate the spec before engineering invests) → Outcome Auditing (close the loop from production signal back to spec). Every framework below is vocabulary inside one of these four blocks.
- **Writing specs that can be tested and graded (Intermediate).** An agent reads a spec literally, so specify *behaviour* — distributions and contracts — not exact outputs. The eval-pack vocabulary is gates vs monitors (2–3 release-blocking gates, many non-blocking monitors), a bucketed golden set (6 happy / 6 edge / 4 adversarial / 2 multilingual / 2 sensitive, storing expected behaviour not exact strings), and an anchored rubric (an observable property per level — when two graders disagree, fix the rubric, not the grader).
- **Prioritisation and product sensing (Intermediate).** RICE / ICE / Opportunity Scoring rank a backlog but never make the call — the framework informs, the PM decides. Data literacy is reading the AARRR funnel for the biggest drop and a North-Star-plus-guardrails set; UX literacy is a 20-minute Nielsen heuristic pass that turns into usability ACs.
- **Before the spec — elicit, confirm, formalize (Intermediate).** Elicitation as a three-phase discipline (prepare / conduct / confirm) with a defined AI/BA split per phase, the prior-art passes (documentation analysis + technical analysis of the existing solution) most teams skip, and formalising the 1–2 riskiest business rules as decision tables before engineering inherits them.
- **Closing the silent handoff gap (Intermediate).** When both PM and BA are on a project the risk isn't duplication — it's a silent gap; the per-phase ownership split names who owns what across framing, discovery, validation, spec, and carry-forward. When only one role is present, you run the other's challenge against your own draft.
- **PM strategic discipline (Intermediate).** OKRs as a decision filter (outcome KRs not output KRs; ≤3–4 per quarter), naming the 3–5 explicit exclusions you will *not* build, the vision hierarchy that paces change, and Decision Memory classified by reversibility (2-way vs 1-way door, with a pre-mortem on any 3+ month bet).
- **Sprint cadence — decompose, refine, hand off (Intermediate).** Work decomposition (epic → INVEST story → task, split by user or workflow, never by technical layer), the BA-owned "ready for sprint" checklist as the Definition of Ready, estimation the team owns (AI suggests ranges from *your* past velocity; AI does not estimate), and dependency mapping that finds the critical path before the sprint, not after.
- **Write the eval before the spec (Advanced).** Evaluator-driven requirement definition is the L3 hinge: author the eval rubric first, then structure the spec so the rubric applies — the eval *is* the acceptance criterion for a non-deterministic feature, and the whole Deep kata series practises it end-to-end.
- **Validation discipline (Advanced).** The three-stage loop — synthetic pre-validation → prototype plus 3–5 real user sessions → live metrics — kills weak hypotheses in hours instead of a six-week build. Assumption mapping ranks unproven claims by impact-if-wrong × uncertainty; synthetic research has hard boundaries (it confirms your prompt's biases if you let it, and never replaces real interviews).
- **Discovery workflows, traceability, legacy code (Advanced).** Reusable discovery workflows (interview synthesis, competitive review mining, the weekly rhythm), forward and backward traceability with no orphaned requirements, reverse-engineering legacy code into *intent* (not a line-by-line transcription — the highest-ROI workflow most teams overlook), and current → future → gap as the engine that produces transformation requirements.
- **Strategy, roadmapping and release (Advanced).** Falsifiable strategic bets and an outcome roadmap (NOW / NEXT / LATER as behavioural changes, not features), the four-part release-comms contract (scope confirmation, two-audience split, traceable release notes, spec update), and ATX to scope which requirements activities go agent-first.
- **Specify, assess options, recommend (Advanced).** The BA solution-design work between "spec is ready" and "Architecture takes over": specify the requirements *of* the architecture (not the architecture), score at least three options in a weighted decision matrix with weights agreed before scoring, and produce a recommendation artefact with falsifiable financial assumptions.
- **Spec quality infrastructure (Expert).** A spec doesn't reach engineering without passing a spec-quality eval — LLM-as-judge on the spec itself is real and useful. Eval-gated handoff sends a failing spec back, not forward, paired with spec versioning / drift detection and operational metrics for PROD/BA work (spec-to-merge time, rework rate, eval pass rate).
- **Context architecture (Expert).** The PM Context Pack becomes a reusable system prompt (product · discovery · delivery · constraints), and the version-controlled team context repo (`/context`, `/specs`, `/decisions`, `/design`, `/research`) has named owners — the PM is the editorial gate, publishing only validated hypotheses so agents don't cite half-baked ones as decisions.
- **From episodic to continuous discovery (Expert).** The biggest L2→L3 gap is whether discovery runs continuously or restarts each project. A minimal Discovery Agent batches app-store reviews, support tickets, NPS/CSAT, and usage data into a weekly 30-minute signal review that tells you where to point interview capacity — a filter, not a replacement for interviews.
- **Owning the system beyond the features (Expert).** Killing unused features with evidence and a migration path, designing the discovery-to-delivery system itself (artifact-chain, AI-handoff, and feedback-loop design), and holding spec coherence *across* products, not only within one feature.

![The four-block PROD/BA operating model — Context Engineering, Spec Co-Creation, Agentic Prototyping, Outcome Auditing — as a loop, with the evaluator-driven hinge (write the eval before the feature) feeding Spec Co-Creation and production signal reopening the spec.](diagrams/deep-summary-operating-model.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [AI Eval Card](../000-glossary.md#ai-eval-card) | The canonical artefact carrying the eval criteria for a probabilistic acceptance criterion. |
| [SVPG four-risks](../000-glossary.md#risk-gates) | The four product risks — value, usability, feasibility, viability — every spec must address. |
| [LLM-as-judge](../000-glossary.md#llm-as-judge) | A model used to score an output (or a spec) against a rubric. |
| [JTBD](../000-glossary.md#jobs-to-be-done) | Jobs to be Done — the outcome a user hires the product to achieve. |
| [INVEST](../000-glossary.md#invest) | The six-property test (Independent, Negotiable, Valuable, Estimable, Small, Testable) for a good user story. |
| [MoSCoW](../000-glossary.md#moscow) | A scope-boundary framework: Must / Should / Could / Won't have. |
| [RICE](../000-glossary.md#rice) | A prioritisation score — Reach × Impact × Confidence ÷ Effort. |
| [OKR](../000-glossary.md#okr) | Objective + Key Result — a goal-setting frame used as a decision filter. |
| [RACI](../000-glossary.md#raci) | A responsibility matrix — Responsible, Accountable, Consulted, Informed. |
| Decision table | A grid that externalises complex business rules: condition rows, rule-path columns, action cells. |
| [DoR / DoD](../000-glossary.md#definition-of-ready) | Definition of Ready / Definition of Done — the entry and exit contracts for a story. |
| [ATX](../000-glossary.md#atx) | The Agentic Transformation framework for scoping which activities go agent-first. |

## Key takeaways

1. A bad spec produces fast garbage — AI amplifies clarity and ambiguity equally, and the PROD/BA station amplifies hardest because everything downstream builds on it.
2. Make "working" a number, not a vibe — for a non-deterministic feature, gates, monitors, a bucketed golden set, and an anchored rubric turn "works well" into something a release can be gated on.
3. Write the eval before the feature — the eval is the acceptance criterion, so the rubric precedes the spec; an evaluator loop that grades output but not the *spec* produces reliably bad output.
4. The framework ranks; the human decides — prioritisation, scope, ethics, and what a metric movement *means* stay human-owned, and the reasoning goes in Decision Memory so it compounds instead of evaporating.
5. Reverse-engineering legacy code into requirements is the highest-ROI workflow most teams skip — extract intent and business rules, never a line-by-line transcription.
6. Spec libraries are to PROD/BA what rule files are to engineers — the asset that turns one person's spec skill into team capability, alongside a shared context repo every agent reads from.
7. The Expert move is from doing the work well to designing the system that does it — spec-quality gates, continuous discovery, and cross-product coherence, not only better individual artefacts.
