---
type: module-summary
module: 400-arch
track: deep
prerequisites: [10, 20, 100, 200, 300]
time_minutes: 180
last_reviewed: 2026-06-15
---

# Module 400 — Architecture (Deep) — Summary

## What this Deep track is about

For Solution, Software, Technical, and Enterprise architects, the L3 shift is twofold: decisions stop being PDFs and become agent-readable constraints downstream coding agents read on every invocation, and the architect stops producing one-off reports and starts shipping automation that runs the role's recurring work. This Deep track is the specialist playbook for both — three sections that build from the day-one moves (governance handoffs and agent contracts), through the validation and knowledge-transfer workflows that keep architecture honest, into the dominant block: designing the AI-native architecture layer itself, where the product *contains* AI features and the architect owns the runtime, MCP boundaries, fitness functions, orchestration choice, knowledge layer, evaluation, cost routing, design patterns, and security-as-defense-in-depth. The durable anchor: *deliverables become agent-readable artefacts and shippable automation; the superpower is choosing the simplest pattern that fits, not the most sophisticated*. Audience: architects on AI-native delivery teams and the most senior engineers who fill that seat when no architect is on the project.

## What you'll learn

- Produce governance handoffs as one-paragraph markdown in the repo that downstream Engineer, QA, and DevOps agents read as constraints, not as a 12-page SharePoint PDF nobody opens.
- Specify an agent contract with the six sections (purpose, inputs, outputs, constraints, observability, dependencies) and write the cost ceiling, scope boundary, and alert lines that reviews most often miss.
- Run a 30-minute Mini-ATAM and emit a trade-off matrix plus an accept / accept-with-mitigations / reject recommendation before a change lands.
- Generate Arc42 sections §1, 3, 5, 8, 9 from C4 diagrams, a placed pattern catalog, and ADRs, and identify the sections (4 and 6) that always need human authorship.
- Design an agent runtime with explicit checkpoints, HITL triggers, idempotency requirements, failure budget, and cost ceiling.
- Scope a custom MCP server using the six boundary criteria, choose between OAuth 2.1 delegated identity and workload identity per server, and decide between an Agent Skill, an MCP server, and prompt content as the right packaging primitive.
- Encode NFR budgets as fitness functions (atomic / holistic / triggered / continuous) with a measurement query, threshold, breach consequence, and named owner.
- Architect a knowledge layer as a platform capability with provenance, refresh strategy, and quality metrics — owning *what to decide*, deferring chunking and retrieval *implementation* to Module 700.
- Design an evaluation architecture across four modes — offline, online, in-flight, replay — including the seven replay-store fields without which a trace is a log entry, not a reproducible failure.
- Architect an AI Gateway with model routing as the dominant cost lever and three caching tiers (exact, prompt-prefix, semantic) chosen by their correctness model.
- Apply the three baseline AI design patterns (Pipe-and-Filter, Circuit Breaker with three trip conditions, Output Validator) and the OWASP LLM01 defense-in-depth controls (data/instruction separation, least-privilege scopes, egress filter, content-safety pipelines, HITL gate) as architectural patterns, not as prompt-wording fixes.
- Build four architecture-automation agent contracts (impact analysis, governance conformance, handoff-pack generator, documentation-from-models) plus an end-to-end AI-system architecture pack for an LLM personalization feature.

## Key concepts & vocabulary

| Term | One-line meaning |
|------|--------------------------|
| **[Governance Handoff](../000-glossary.md#governance-handoff)** | A one-paragraph markdown constraint addressed to a specific downstream agent (Engineer, QA, DevOps, BA, Security) and read on every invocation — the AI-native replacement for the 47-page governance PDF. |
| **Agent contract** | A six-section component spec (purpose, inputs, outputs, constraints, observability, dependencies) that treats an agent as a microservice with variable cost and non-deterministic output. |
| **Cost ceiling** | The max-spend-per-invocation line in an agent's constraints; without it, a single run can produce an unbounded bill a deterministic service never would. |
| **Scope boundary** | The "MUST NOT do" line in an agent contract; without it, the agent eventually does something irreversible "through ignorance, not malice." |
| **ATAM / Mini-ATAM** | A structured trade-off analysis (30-minute, sprint-scale variant) that asks "what does this change trade away?" and emits a trade-off matrix, sensitivity points, and a recommendation. |
| **Utility tree** | The decomposition of quality goals into measurable scenarios rated by priority and difficulty — high-priority + high-difficulty cells are where analysis time goes first. |
| **Arc42** | The 12-section structured architecture-documentation template; for a pack with discovery context, C4 L1+L2, a placed pattern catalog, and ADRs, sections §1, 3, 5, 8, 9 are reliably AI-generatable. |
| **[Agent Runtime](../000-glossary.md#agent-runtime)** | A long-lived, checkpointed process with low determinism, variable cost, thought traces, and human-in-the-loop placement — fundamentally different from a REST API or an event-driven service. |
| **[HITL gate](../000-glossary.md#hitl-gate)** | A human-in-the-loop trigger wired to *categories of action* (irreversible writes, external sends, financial actions above a threshold, confidential-or-higher data) — not to specific tools. |
| **[MCP Server](../000-glossary.md#mcp-server) boundary** | A scoping decision driven by six criteria (domain, security, lifecycle, scale, team ownership, data source) — never by org chart. |
| **Delegated vs [workload identity](../000-glossary.md#workload-identity)** | The OAuth 2.1 + PKCE choice per MCP server — delegated when the action needs user consent and per-user audit, workload when a background agent acts as a service principal. |
| **[Agent Skill](../000-glossary.md#agent-skill) (vs MCP server vs prompt)** | The three-way packaging choice — capabilities + data go in an MCP server, procedures + instructions go in a Skill, one-off framing goes in prompt content; the architect owns the call. |
| **[Fitness Function](../000-glossary.md#fitness-function)** | A CI-enforced or runtime-monitored check that an architectural property still holds; an NFR without one is an aspiration, not a constraint. |
| **Orchestration levels** | The four-rung escalation — single agent + tools (1× cost), single agent + workflow (1–2×), orchestrator + workers (3–5×), multi-agent collaboration (5–20×) — climbed only when the level below demonstrably fails. |
| **[Knowledge Layer](../000-glossary.md#knowledge-layer)** | A platform-grade capability owning sources, schema, refresh strategy, provenance, and quality metrics for retrieval; centralised once instead of three teams building three RAG systems. |
| **Evaluation modes** | The four-mode split — offline, online, in-flight, replay — with only in-flight adding latency and only replay reproducing a specific failure. |
| **[Replay store](../000-glossary.md#replay-store)** | The seven-field trace store (model id, decode params, full input, retrieved-context hash, system-prompt + skill-version hash, tool calls + results, timestamps + trace IDs) that makes a production failure reproducible in CI. |
| **[AI Gateway](../000-glossary.md#ai-gateway)** | The platform boundary that centralises routing, caching tiers, fallback, per-tenant rate limits, key vaulting, cost attribution, audit logging, and guardrails — the alternative to scattering them across every feature. |
| **[Model Routing](../000-glossary.md#model-routing)** | A classifier-then-tier pattern (small / medium / large) that's the biggest cost lever in L3 architecture; reasoning models cost 30–100× a small model. |
| **Caching tiers** | The three correctness-distinct patterns — exact (lossless, hash-keyed), prompt-prefix (lossless, provider-keyed, requires stable-first prompt structure), semantic (lossy, embedding-keyed, needs partitioning + staleness signal). |
| **[Pipe-and-Filter](../000-glossary.md#pipe-and-filter)** | The canonical LLM request pipeline (Input Guard → Retriever → Assembler → LLM → Output Validator → Output Guard) with per-stage metrics and bypass logic — non-optional for production. |
| **LLM Circuit Breaker** | A circuit breaker with three trip conditions — HTTP 5xx/timeout, 429 with wait > SLA, and content-validation failure (HTTP 200 garbage). |
| **[Indirect prompt injection](../000-glossary.md#indirect-prompt-injection)** | The OWASP LLM01 attack where untrusted content the agent reads (a RAG document, a tool output, an email, a screenshot) carries instructions — the EchoLeak pattern, and the highest-impact attack class. |
| **Defense-in-depth controls (LLM01)** | Five layered architectural controls — data/instruction separation, MCP tool least-privilege, output egress filter, content-safety pipelines, HITL gate on high-impact actions — replacing the single-prompt-suffix anti-pattern. |

## Core claims

1. **Architecture deliverables become agent-readable artefacts and shippable automation at L3.** Context packs, governance handoffs, and agent contracts replace slide decks; impact-analysis, conformance-check, handoff-pack, and documentation-from-models agents replace one-off reports.
2. **An agent is a component with a contract.** Same discipline as a microservice and harder consequences when ignored — the cost ceiling, the scope boundary, and the alert conditions are the three lines reviews most often miss.
3. **Multi-agent is a last resort, not a starting point.** The escalation ladder runs single agent + tools (1× cost) → single agent + workflow (1–2×) → orchestrator + workers (3–5×) → multi-agent (5–20×); climb only when the level below demonstrably fails.
4. **An NFR budget that isn't enforced as a fitness function is an aspiration, not a constraint.** The transformation chain runs prose → measurable budget → executable check; without the third step, the budget is fiction.
5. **Knowledge-layer quality determines agent quality.** Architecture that treats knowledge as a platform capability with sources, provenance, refresh, and metrics owned in one place wins; three teams building three independent RAG systems is the loss condition.
6. **A trace store that can't replay a failure is a logging system, not a debugging system.** Without model id, decode params, retrieved-context hash, system-prompt hash, and tool-call records, root-cause analysis stops at "the model hallucinated."
7. **Model routing is the biggest cost lever in L3 architecture.** Reasoning models cost 30–100× small models; using one for every interaction is the most common cost pathology in production AI, and the AI Gateway is where routing, caching, fallback, rate limits, and cost attribution centralise.
8. **"The cache" is three architectural decisions, not one box.** Exact, prompt-prefix (lossless, requires stable-first prompt structure), and semantic (lossy, requires partitioning and a staleness signal) demand different reviews and different correctness contracts.
9. **Security is an architectural pattern, not a prompt suffix.** OWASP LLM01 is defended in depth: data/instruction separation, MCP least-privilege scopes, output egress filter, content-safety pipelines, and a HITL gate on high-impact actions — and the EchoLeak case shows that any one of the upper four would have blocked the exfiltration the system prompt did not.
10. **Three baseline patterns are non-optional for production AI.** Pipe-and-Filter (so you can instrument, test, and bypass per stage), Circuit Breaker with all three trip conditions (so HTTP-200 garbage doesn't reach users), and Output Validator (so the LLM stage's output is checked before it leaves the pipeline).
