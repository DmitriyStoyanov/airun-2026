---
type: module-summary
module: 400-arch
track: deep
prerequisites: [10, 20, 100, 200, 300]
time_minutes: 180
page_budget: 1.5-a4
last_reviewed: 2026-06-18
---

# Module 400 — Architecture · Deep summary

## In a nutshell

At L2 the architect uses AI as a diagram generator — real materials, no team-level reach. This Deep track is for the architects who own the shape of a system and the decisions that are expensive to reverse. The durable anchor: **at L3 the architect's core skill is mining and structuring the four contexts — Business, Product, Architecture, Engineering — so every downstream AI agent produces accurate output; the deliverables become agent-readable constraints plus working automation, and the craft is choosing the simplest pattern that fits, not the most advanced one.** It sits where the Design handoff and the requirements become a build contract: you structure what Engineering, QA, DevOps, and Security agents run against. The theory runs across three sections — Governance (4.5), Architecture Handoff & Support (4.6), and the AI Architecture focus block (4.7) — on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Solution, Software, Technical, and Enterprise architects on AI-native delivery teams — anyone who owns the shape of a system, its boundaries, and the decisions that are expensive to reverse.
- **What the role does (plain verbs).** Mines four contexts and structures each as a repo artefact an agent can read; generates options and records decisions as ADRs that survive a fresh AI session; structures the solution (C4, integration contracts, patterns); budgets the non-functionals and encodes them as fitness functions; stress-tests with a fresh-session pre-mortem; and ships automation — impact-analysis, conformance, handoff, and documentation agents — plus an AI-native architecture layer designed with fallbacks.
- **Where it sits.** Downstream of Design and PROD/BA, upstream of Engineering. You receive the redesigned journey, the agent-ready handoff, and the requirements; you hand back C4 + ADRs + NFR budgets + governance handoffs an AI coding agent can build against, plus the automation agents and the AI-native pack.
- **What you do not own.** Final ownership of the production code, the sprint backlog, and production sign-off — those sit downstream in Engineering. The carve-out is about where accountability lands, not about staying out of the codebase.
- **The L2 → L3 shift.** From AI as a diagram generator to AI-native architecture: decisions become agent-readable constraints that stop a coding agent quietly reversing them, the architect ships role-agents instead of one-off reports, and — when AI ships inside the product — designs the architecture layer (component map, request flow, fallback, cost, observability, security) with failure-mode design as first-class.

## Why this matters for you

This is where delivery decisions become concrete. The through-line is context: you mine four contexts, structure each as an artefact an agent can read, and hand each to the agents that depend on it. Every section produces a reusable deliverable — context packs, governance handoffs, agent contracts, MCP boundary specs, fitness-function specs, orchestration decisions, trade-off matrices, documentation pipelines — context-as-artefact that scales across the team, plus a Fast PoC skill that turns unstructured requirements into a Spec-Driven Development starter in about 40 minutes. A missing or stale context shows up as a weak agent downstream: a QA agent writing thin tests is usually missing the Business and Product context the architect never structured.

![AI as a diagram generator (L2) versus AI-native architecture (L3) — the same role compared across deliverable, the day's work, automation, the AI architecture layer, and how constraints are enforced.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track runs across three sections on an Intermediate → Advanced → Expert arc — Governance (4.5), Handoff & Support (4.6), and the AI Architecture focus block (4.7). Here is each block in brief.

- **Governance & Standards (4.5).** Turn architecture decisions into operational constraints that land in a downstream agent's rule file (`CLAUDE.md`), not a SharePoint PDF — a one-paragraph markdown constraint is read on every agent run; a PDF is read by nobody. One handoff per downstream agent (Engineer, QA, DevOps required; BA, Security optional); standards definition and design review stay human-led.
- **Agent contracts (4.6.1).** An agent is a component with a contract — same discipline as a microservice, harder consequences when ignored. Six sections (Purpose, Inputs, Outputs, Constraints, Observability, Dependencies); the cost ceiling and the scope boundary are the two lines teams forget and regret.
- **Validation during delivery (4.6.2).** A 30-minute Mini-ATAM answers "what does this change trade away?", not only "does it work?" — a utility tree, a trade-off matrix, and a recommendation before a change lands. Fitness functions are the automated form; a PII/trust-boundary regression is a hard gate, not a trade-off you accept in a review.
- **Knowledge transfer (4.6.3).** Generate Arc42 documentation continuously from the C4 diagrams, ADRs, NFRs, and placed pattern catalog you already maintain. Five sections generate reliably (§1, §3, §5, §8, §9); §4 and §6 always need human judgment — plan for a review pass, not only generation.
- **The four contexts and the handoff matrix (4.7.1).** The spine of the role: each context is mined once from distinct sources, structured as repo markdown, and read by named agents — Business and Product feed BA and QA; Product + Architecture + Engineering feed the Engineer; Architecture feeds DevOps; Security reads all four. If it isn't in the repo, it isn't real; an ownerless context goes stale and teaches every downstream agent the wrong patterns.
- **Agent runtime model (4.7.2).** An agent is a long-lived, checkpointed, low-determinism process, not an API call — so the architect specifies checkpoint placement, the resumability contract, HITL triggers, the failure budget, idempotency, the observability contract, and a cost ceiling.
- **MCP boundaries as integration contracts (4.7.3).** Scope MCP servers by architectural concern (domain, security, lifecycle, scale, ownership, data source) — never by org chart. Lock identity per server (OAuth 2.1 delegated for consent-bearing actions, workload identity for background services) with one revocable token per agent-MCP pair, and choose the right packaging primitive: capabilities + data → MCP server, procedures → Agent Skill, one-off framing → prompt content.
- **NFR encoding and fitness functions (4.7.4).** An NFR budget that isn't enforced as a fitness function is an aspiration, not a constraint. Encode each as what-is-checked / when-it-fires / threshold / breach-consequence / owner; types run atomic, holistic, triggered, continuous.
- **Orchestration patterns (4.7.5).** Multi-agent is a last resort, not a starting point — start at single-agent-plus-tools and escalate only when a named failure mode appears. Cost climbs 1× → 5–20× across the ladder, and the cheapest, most-skipped option is no agent at all.
- **Knowledge layer architecture (4.7.6).** RAG is an architectural decision, not the data team's problem: own sources, schema, refresh, provenance, quality metrics, and locus. Default to a platform capability so three teams don't build three RAG systems; go per-team only when one consumer and sharp freshness differences make it the simplest fit.
- **Evaluation architecture (4.7.7).** Decide where evaluators live, when they fire, and what a low score triggers — across four modes (offline, online, in-flight, replay). Replay is the separate mode that reproduces a *specific* failure; without the seven replay-store fields a trace is a log entry, not a replayable artefact.
- **Cost-aware orchestration (4.7.8).** The biggest cost lever is model routing — a reasoning model runs 30–100× a small model per task, so route simple traffic to the cheap tier. Centralise routing, the three caching tiers (exact, prompt-prefix lossless, semantic lossy), budgets, fallback, and audit logging behind one AI Gateway rather than scattering them per feature.
- **Design patterns in AI-native systems (4.7.9).** Classic patterns mutate: the Circuit Breaker gains a content-validation trip condition (LLMs return HTTP 200 for garbage), Pipe-and-Filter becomes the standard request pipeline, Event Sourcing is the decision audit trail. Three are non-optional for any user-facing or side-effecting feature: Pipe-and-Filter, Circuit Breaker (all three trips), and an output validator.
- **Security & safety architecture (4.7.10).** Prompt injection is OWASP LLM01; the defense is structural — five layered controls (data/instruction separation, least-privilege MCP scopes, output egress filter, content-safety pipelines, HITL gate on high-impact actions), not a system-prompt wording fix. Indirect injection has the highest impact because the agent lends the attacker its permissions (the EchoLeak pattern).
- **The AI SDLC pipeline as architecture (4.7.11).** The pipeline has a portable shape (discovery → spec → design → architecture → implementation → quality → deploy → operate → feedback) over the four shared contexts; tool choice is implementation. Architecture and production sign-off are almost always human-gated; design around the stage shape, not one vendor's features, or pay a migration tax.
- **Production-readiness & reusable AI-Factory components (4.7.12).** A shipped AI feature must be debuggable at 3am, stable under 10× load, and affordable at peak — a six-line sign-off gate (telemetry, replay, cost, fallback, security, governance) where a "no" on any line is a blocker. Build each capability once as a platform component (role agents, MCP servers, knowledge layers, evaluators, gateway) instead of per project.
- **Fast PoC (4.7.13).** The L3 velocity test: turn a raw RFP or transcript into a Spec-Driven Development starter — four contexts, draft ADRs, governance handoffs, agent-ready bundle — in about 40 minutes. It produces a *starter*, not a finished architecture; the architect reviews and commits the drafted contexts and ADRs before the bundle runs.

![The four-context handoff matrix — the spine of the role: each context is mined once and read by named downstream agents, with Security reading all four.](diagrams/deep-summary-context-handoff.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [Governance handoff](../000-glossary.md#governance-handoff) | A one-paragraph constraint written into a downstream agent's rule file so it is read on every run. |
| Rule file | A repo markdown file (`CLAUDE.md`, `.cursorrules`) an agentic tool loads automatically every run. |
| Agent contract | The spec for an agent — purpose, I/O, constraints, observability, dependencies — the architect authors. |
| [Mini-ATAM](../000-glossary.md#adr-architecture-decision-record) | A 30-minute trade-off analysis producing a matrix and an accept/reject recommendation before a change lands. |
| Arc42 | The 12-section structured architecture-documentation template; five sections generate from the pack. |
| [Fitness function](../000-glossary.md#fitness-function) | An automated check that fails when an architectural property (latency, cost, quality) stops holding. |
| [MCP server](../000-glossary.md#mcp-server) | A service that exposes tools, resources, and prompts to an agent over the Model Context Protocol. |
| OAuth 2.1 / workload identity | The two identity modes for an MCP server: delegated user consent vs the agent as a service principal. |
| [Agent Skill](../000-glossary.md#agent-skill) | A `SKILL.md` folder packaging a reusable procedure, loaded by name then body on demand. |
| [Model routing](../000-glossary.md#model-routing) | Classifying a request to send it to the cheapest model tier that can handle it. |
| [AI Gateway](../000-glossary.md#ai-gateway) | The one proxy that centralises routing, caching, budgets, fallback, and audit logging. |
| [Replay store](../000-glossary.md#replay-store) | The trace store holding the seven fields needed to reproduce a production failure in CI. |

## Key takeaways

1. Context is the deliverable — mine the four contexts (Business, Product, Architecture, Engineering) once, structure each as repo markdown a named agent reads, and assign an owner; if it isn't in the repo it isn't real, and a stale or ownerless context is worse than none.
2. The L3 deliverables are agent-readable artefacts and automation, not slide decks — governance lands in a rule file read every run; a PDF in SharePoint has zero operational effect.
3. Choose the simplest pattern that fits — multi-agent is a last resort, a per-team knowledge layer beats a platform when one team consumes it, and the cheapest agent is often no agent at all.
4. An agent is a component with a contract — the cost ceiling and the scope boundary are the two lines teams forget and the ones that turn into incident reports.
5. Unenforced budgets are aspirations — an NFR is a constraint only when it is a fitness function with a threshold, a breach consequence, and an owner.
6. Cost is an architectural property — model routing is the biggest lever (30–100× per task), and routing, caching tiers, budgets, and audit logging belong behind one AI Gateway, not scattered per feature.
7. Security is defense-in-depth, not a prompt suffix — layer data/instruction separation, least-privilege scopes, egress filters, content-safety pipelines, and HITL gates; indirect injection lends the attacker the agent's permissions.
8. The boundary stays human — irreversible architectural decisions, trust-boundary placement, trade-off arbitration, HITL placement, and final acceptance of a pack or a Fast PoC are the architect's to commit; the tool drafts, the human signs.
