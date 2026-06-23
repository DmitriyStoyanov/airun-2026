---
type: module-summary
module: 100-consulting-sme
track: deep
prerequisites: [10, 20]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-06-18
---

# Module 100 — Consulting & SME · Deep summary

## In a nutshell

At L2 the consultant still owns the brief and AI is a copilot that drafts decks and synthesises research faster. This Deep track is for the specialists who turn ambiguous business intent into the decision-grade brief the rest of the SDLC builds against — consultants, vertical and horizontal SMEs, principal consultants, and discovery-stage solution architects. The durable anchor: **the output of L3 discovery is a reusable, version-controlled asset that compounds across engagements — not a slide deck that decays — and the Agentic Transformation Framework (ATX) is the spine running through it; discovery now evaluates six risk gates, not four, and the hardest skill is deciding what stays human.** It sits at the gateway of the SDLC — downstream only of onboarding (010) and AI fundamentals (020), upstream of PROD/BA, Design, Architecture, and Delivery. The theory is one capability taught at three depths: Intermediate (mandatory), Advanced, and Expert.

## Role Context

- **Who it's for.** Consultants, SMEs, principal consultants, and solution architects in discovery roles.
- **What the role does (plain verbs).** Frames the strategic problem in the client's language and surfaces what is worth solving; validates the value, ROI, and risk picture against multiple sources before downstream commitments; produces the Opportunity Brief, the Industry Context Pack, and the Decision Memory trail; advises delivery on whether it is still the right problem; reviews shipped outcomes against the original brief and feeds the gaps back.
- **Where it sits.** Upstream of PROD/BA, at the engagement entry point. You receive client goals, regulatory context, prior learnings, and production signal; you hand the brief, context pack, and Decision Memory to PROD/BA, the target segment and binding-gate verdict to Design, the commodity-vs-novel positioning and no-AI baseline to Architecture, and the Decision Memory and opportunity backlog to Delivery & Management.
- **What you do not own.** Implementation, active-sprint prioritisation, UI design, and production sign-off — those belong downstream. You are also the one role positioned to say "this isn't the right problem."
- **The L2 → L3 shift.** At L2 the human owns the brief and AI assists with aggregation, first-pass theme extraction, ROI sketches, and pre-mortems; what stays human is problem selection, value-hypothesis design, ROI rigour, ethics, trust, and calibration. At L3 the work restructures around agents and reusable assets — SME-as-platform, discovery agents watching production signal between engagements, and ATX applied to the discovery function itself — and the role gains reach without disappearing.

## Why this matters for you

The bottom of the consulting pyramid — rote research, template-filling, deck production — is exactly what large language models do well, and if your value rests on those deliverables your margins compress fast. What survives the cut is the human-in-the-loop work: judgement, calibration, context curation, and building artefacts that start the next engagement at a higher baseline. This Deep path trains you on the surviving side of that line — running discovery as a repeatable capability that produces queryable, version-controlled assets rather than a one-off deck.

![AI as a discovery copilot at L2 versus discovery-as-asset at L3 — the same consultant/SME role compared across deliverable, the SME's form, risk gates, discovery cadence, evidence, and the framework spine.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

Deep Theory teaches one capability — AI-native discovery-as-asset — at three depths, with ATX as the spine running through all of them. Intermediate is the mandatory core; Advanced and Expert are read by current practice. Here is each section in the Intermediate → Advanced → Expert arc.

**Intermediate — the seven-link execution chain (I1–I7).**

- **ATX vocabulary (I1).** The substrate for every Deep kata: digital labour as the third factor of production, cognitive work vs processes, lived vs documented work, JTBD as the atomic unit of delegation, Cognitive Zones and Breakpoints, the 8-dimension Cognitive Load Map, the five delegation archetypes, and the Suitability Gate that disqualifies anything solvable with static rules.
- **Grounded research and synthesis (I2–I4).** Context-engineer every prompt with client, industry, and engagement context plus curated sources; run research as planned parallel passes (three to five angles, not one omnibus query) with explicit synthesis stages — clustering, theme extraction with verbatim quotes, contradiction surfacing, and source triangulation. The diagnostic: any sentence you can't trace to specific sources is a hypothesis, not a finding.
- **Current-state assessment (I5).** The measured baseline the brief is accountable to — as-is process, volume, FTEs, and a named KPI deficit per gap ("no auto-categorisation → AHT 18 min vs benchmark 11 → ~€350k/quarter"). Skip it and the value hypothesis, ROI hypothesis, and no-AI baseline all float free.
- **The 14-field opportunity brief (I6).** The canonical discovery artefact that closes discovery and opens PROD/BA — one or two pages, version-controlled, built from one starter template rather than ten local variants, and held to its own eval bar: could a PROD/BA write acceptance criteria from it without re-running discovery?
- **Tiered six-gate risk evaluation (I7).** Value, usability, feasibility, viability, plus model risk and data/ethical risk as first-class gates. Full depth on strategic, regulated, or AI-heavy work; a prioritised binding-gate scan elsewhere — but even the lean review names the no-AI boundary and records what it did not validate.

**Advanced — asset half (A1–A8).**

- **Industry context packs (A1).** The SME's compounding asset, codified into a queryable, version-controlled bundle (regulatory map, canonical workflows and KPIs, ontology, integration map, failure modes, anti-sources) from one starter template, with a named owner, quarterly refresh, and retirement criteria. Horizontal packs travel; vertical packs deepen.
- **Decision Memory + the pipeline (A2–A3).** ADR-shaped, append-only entries (context → decision → alternatives → consequences, plus confidence, reopening triggers, named consumers, sources) that supersede rather than edit, wired into the Discovery → Decision Memory → Actions → Backlog pipeline — so every opportunity is auditable from backlog item back to original signal, and gate failures are recorded as deferred or withdrawn, never silently dropped.
- **Engagement tiers (A4).** Right-size the operating model before the work starts, from five constraints — engagement duration, client access, team continuity, SME capacity, and AI/regulatory risk. The discipline that makes lightweight legitimate: every dropped field is a Decision Memory entry, never a silent omission.
- **Metrics and the rigour bar (A5–A6).** Every brief carries a baseline, target, and measurement method for at least one KPI, named at the AI-addressable driver rather than the top-line metric; the number is made defensible with versioned ground truth, a treatment/control comparison, and sampled human review — eval-shaped, never adoption-shaped. Discovery ROI here is decision-grade; accounting-grade ROI belongs to Delivery & Management.
- **Storytelling and retrieval (A7–A8).** Executive narrative as before/after, embedded metric visuals, and short prototype clips — AI co-authors the rendering, not the data or the strategic claim; and a cross-engagement retrieval layer (published tagging schema, IP-aware search, explicit reuse boundaries), because an asset the next team can't find has been stored, not compounded.

**Advanced — build half (A9–A13).**

- **Forward Deployed Engineering + why pilots fail (A9–A10).** The prototype is the discovery artefact, not a slide about one — built on the client's real data against the dominant residual gate. Consulting owns the framing (which risk, what data, what falsification, what guardrails, what timebox); Design and Engineering own the build. It exists to beat the industry failure numbers (~95% of GenAI pilots show no P&L impact, 88% never reach production) and their six structural causes.
- **Control planes (A11).** The environment the agent runs in — SaaS ecosystem, hyperscaler platform, independent agentic platform, or AI gateway. Rule of thumb: if cognitive work spans more than one system, the agent must belong to the enterprise, not a vendor — you hire and train your agents, you don't rent them.
- **Agent mapping (A12–A13).** The six mandatory pre-development artefacts (Purpose Document, Activity Catalog, Autonomy Matrix, System & Data Inventory, Context Engineering Design, Compounding Roadmap) and the five elements every enterprise agent carries — Purpose, Scope, Context, Tools, Governance. Missing any one and it is a naked model invocation, not an agent.

**Expert — defensible brief (E1–E6).**

- **Context, provenance, and eval rubrics (E1–E3).** Context engineering as an engineering discipline — curated not maximal, tiered (base / engagement / task), with valid-as-of dates and explicit anti-context; a provenance trail that survives "produce the source in five minutes"; and an eval rubric on the brief itself, where 8/10 is the bar to proceed to PROD/BA.
- **Responsible-AI frames, governance, and cost (E4–E6).** Named frames so audits reproduce — NIST AI RMF (Govern / Map / Measure / Manage), EU AI Act risk tier (verify the delayed high-risk deadlines), ISO/IEC 42001, IMDA, sectoral overlays — woven into the risk gates, not appended; governance (confidentiality, IP tagging, append-only audit trail) baked into the workflow; and cost-aware model selection — deep reasoning where judgement is at stake, commodity inference where mechanical.

**Expert — defensible programme (E7–E12) + coda.**

- **The ATX Blueprint and its economics (E7–E8, E10–E11).** ATX is the spine for transformation-pack work; the Deep katas walk the Blueprint from Cognitive Load Mapping through the TCO gate, Agent Mapping, Economics, and Calibration. Backward and forward compounding is the engine — shared platform assets make each agent wave cheaper; the self-financing roadmap (Wave 1 funds Wave 2) is the CFO argument; the six token-economics levers tune cost against reliability.
- **Calibration and the AI-native operating model (E9, E12).** Agents produce distributions, not deterministic outputs — Sigma calibration tunes that distribution in a mock environment with realistic data and releases only when the operating point matches the business case on five metrics. The end state is a hybrid organisation whose operating model assumes digital labour, with new roles: Agent Product Manager, Agent Operations, Risk/Compliance.
- **Continuous Discovery cadence (↻).** A standing discovery loop only where ownership, scope, and billability support it — weekly / monthly / quarterly rhythms on long engagements, event-driven revalidation on product partnerships, and the active delivery owner (not a cold-returning SME) owning revalidation through implementation.

![One capability taught at three depths with ATX as the spine — Intermediate as the mandatory seven-link execution chain, Advanced turning one-off outputs into compounding assets and adding the build side, and Expert making a brief and a whole programme defensible.](diagrams/deep-summary-atx-arc.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [ATX](../000-glossary.md#atx) | The EPAM Agentic Transformation Framework — the spine that converts cognitive work into governed digital labour. |
| [Digital labour](../000-glossary.md#digital-labour) | Agents as a third factor of production — they scale like software but are governed like a workforce. |
| [JTBD](../000-glossary.md#jobs-to-be-done) | Jobs to be Done — ATX's atomic unit of delegation: a cognitive contract, not a simple task. |
| [Delegation archetypes](../000-glossary.md#delegation-archetypes) | The five operating modes from Human Only to Fully Agentic — design choices, not maturity levels. |
| Suitability Gate | The anti-pattern check: if static rules, RPA, or a script solve it, do not build an agent. |
| [Opportunity Brief](../000-glossary.md#opportunity-brief) | The canonical 14-field discovery artefact that closes discovery and opens PROD/BA. |
| [Decision Memory](../000-glossary.md#decision-memory) | An ADR-shaped, append-only record of what the team decided, why, and what reopens it. |
| [ADR](../000-glossary.md#adr-architecture-decision-record) | Architecture Decision Record — the context → decision → alternatives → consequences shape Decision Memory borrows. |
| [Six risk gates](../000-glossary.md#risk-gates) | Value, usability, feasibility, viability, plus model risk and data/ethical risk. |
| [Context pack](../000-glossary.md#context-pack) | A queryable, version-controlled bundle of an SME's domain knowledge with a named owner and refresh cadence. |
| [Forward Deployed Engineering](../000-glossary.md#forward-deployed-engineering) | Embedding engineer-consultants against the client's real data so the prototype is the discovery artefact. |
| [Sigma calibration](../000-glossary.md#sigma-calibration) | Tuning an agent's output distribution (wide vs narrow) to the stakes before production release. |

## Key takeaways

1. Commoditised deliverables compress margins — what survives is judgement, calibration, and artefacts that raise the next engagement's baseline; you sell the asset, not the deck.
2. Six gates, not four — model risk and data/ethical risk are first-class, depth is tiered by engagement, and the gate you scanned or skipped is named, never silently dropped.
3. The hardest L3 skill is deciding what stays human — problem selection, ethical go/no-go, final framing of the value hypothesis, and right-sizing the method are non-negotiably human; AI enumerates, humans choose.
4. Lightweight is legitimate only when it's documented — every dropped field or scanned gate becomes a Decision Memory entry, so downstream readers can tell a deliberate omission from an oversight.
5. Eval-shaped metrics measure value; adoption-shaped metrics measure usage — both rise in a successful pilot, only the first justifies continued investment, and the brief never substitutes one for the other.
6. Provenance is the foundation of defensibility — every load-bearing claim carries a dated, graded source, and AI-synthesised claims are marked apart from human-validated ones, so the brief survives an auditor cold.
7. One starter template beats ten local variants — reuse needs common structure before more content, and an asset the next engagement can't find has been stored, not compounded.
