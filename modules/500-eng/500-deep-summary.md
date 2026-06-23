---
type: module-summary
module: 500-eng
track: deep
prerequisites: [10, 20, 100, 200, 300, 400]
time_minutes: 265
page_budget: 1.5-a4
last_reviewed: 2026-06-18
---

# Module 500 — Engineering · Deep summary

## In a nutshell

The L2 engineer uses an AI tool inside the IDE — real individual velocity, no team-level reliability. This Deep track is for the engineers who write, modify, or ship code as their primary product (software, backend, frontend, full-stack, platform). The durable anchor: **at L3 the AI workflow is a system you version, not a tool you reach for** — layered context that stays fresh, agents-as-code primitives any engineer can load, specs that stay living contracts, verification that is genuinely independent, and PRs that carry enough evidence for any downstream role to act without reconstructing the session. It sits where Consulting → Product → Design → Architecture (modules 100–400) become running code: you implement against the Architecture Context Pack you carried forward. Ten disciplines, on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Software engineers, full-stack developers, backend developers, frontend developers.
- **What the role does (plain verbs).** Builds the layered context bundle; specifies before implementing (greenfield spec or brownfield delta); implements supervised or async with a session log; generates independent tests from the spec; reviews with seven lenses plus an adversarial pass; enforces at the CI layer; ships PRs with a provenance block; packages workflows as portable Skills.
- **Where it sits.** Downstream of Architecture and Design, upstream of Quality. You receive the Spec Package, the design handoff, and the Architecture Context Pack; you hand back code, independent tests, seven-lens findings, a CI gate, and a provenance block tracing any sensitive decision.
- **What you do not own.** Product scope (PROD/BA owns the spec), the architecture record (Architects own the ADRs), QA sign-off, and deployment scheduling.
- **The L2 → L3 shift.** From "accept the output when tests turn green" to owning the evidence. A change you typed carries implicit provenance; a change the agent generated has none unless you build it — spec, context, session log, review, and a PR that links them all.

## Why this matters for you

Individual velocity inside an IDE is not the same thing as a workflow your team can rely on, hand off, and audit. Every discipline in this track exists because something specific breaks when it is absent: context drifts from repo reality, specs go stale, tests inherit the implementation's blind spots, reviews rubber-stamp green tests, controls live in hooks that not every workstation runs, and provenance evaporates the moment the session closes. The Deep theory is the playbook to prevent each of those breaks before it reaches production.

![AI as a tool vs. the AI workflow as a system — the same tool used at L2 and L3, compared across context, spec, tests, review, enforcement, and evidence.](diagrams/deep-summary-tool-vs-system.svg)

## Topic recap

The track runs in ten disciplines on an Intermediate → Advanced → Expert arc — here is each in brief.

- **Setup & onboarding (5.1).** The hot / warm / cold layered context bundle. Hot is the always-loaded rule file (kept small — over-specification is the failure mode); warm is the stack, architecture, and pattern reference that does the most work, loaded by relevance; cold is the on-demand ADR and incident archive. Each layer has a distinct staleness risk and refresh trigger, and you bootstrap the bundle from a supervised codebase-exploration pass.
- **Agents-as-code harnesses (5.2).** Six toolchain layers — rule file, Skill, MCP server, slash-command, hook, CI required check — each version-controlled alongside the code and chosen by the scope at which the control must apply. A Skill travels with the engineer, a rule file with the repo, an accelerator with the team; conflating any two produces an artefact that breaks on transfer. Also covers session observability and the human-owned decision boundary.
- **Feature development & prototyping (5.3).** Spec-Driven Development: a spec the agent implements against, not a ticket it interprets — the single source of truth review checks against. Three approach families: four-phase greenfield, delta-spec brownfield (detailed in 5.5), and multi-agent orchestration. A living spec is one a reviewer who was not in the session can use to judge the PR.
- **Code quality & review (5.4).** AI-generated code has specific failure patterns, and the seven lenses make them visible: behaviour preservation, hidden assumptions, spec/ADR drift, test independence, edge cases, security and tool-call surface, over-engineering. Adds a pre-implementation business-requirements review, adversarial pre-mortem and edge-case-hunter passes, and multi-agent debate for genuine architectural forks.
- **Modernization & reverse engineering (5.5).** Most engineering work is brownfield; AI accelerates reading, refactoring, and migration but silently destroys behaviour the engineer did not know existed. The delta-spec's ADDED / MODIFIED / REMOVED accounting is the structural defense — REMOVED is the section automated generators consistently miss and where teams quietly lose behaviour.
- **Engineering testing (5.6).** The three test-quality disciplines AI-assisted teams most commonly get wrong: TDD's red-green-refactor as a design instrument rather than a retrospective check, test-data synthesis that exercises the real invariants at the right model tier, and independent test generation from the spec alone in a context that never saw the implementation.
- **Build, integration & dependencies (5.7).** Hooks give local, deterministic, out-of-band guardrails; CI required checks are the server-side enforcement floor that survives a tool change. The property the team actually requires belongs in a required check, not a workstation hook. MCP servers provide audited integration between the agent and the team's build infrastructure.
- **Database engineering (5.8).** The cost-blindness trap: agent SQL is correct for the test fixture in front of it, not for the production query plan. Four review lenses — cost, index, cardinality, locking — plus the irreversibility boundary and a validation protocol (run `EXPLAIN ANALYZE` at production scale) before any DDL runs against non-test data.
- **Application knowledge & log mining (5.9).** Six techniques (documentation generation, dependency mapping, impact analysis, defect localisation, release-risk scoring) share one shape: the agent reads a body of evidence and produces an authoritative-looking inference. Treat every output as a hypothesis built from untrusted inputs, and verify against runtime before acting on it.
- **Maintenance & support (5.10).** The supervised → async spectrum: as you watch less, review shifts from per-step to per-result and the PR must carry more evidence. Covers session checkpointing, per-task model-tier choice, the PR provenance block, and the five-element replay packet that makes a failing run reproducible in under ten minutes.

![The L3 AI-assisted delivery loop — layered context, spec or delta, supervised or async implementation, independent tests, seven-lens review, and PR-provenance evidence, with a merged change looping back to update the context.](diagrams/ai-delivery-loop.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [Acceptance criteria (AC)](../000-glossary.md#acceptance-criteria) | The conditions a feature must meet to be accepted as done. |
| [NFR](../000-glossary.md#nfr) | Non-functional requirement — a budget for latency, throughput, security, or similar. |
| [ADR](../000-glossary.md#adr-architecture-decision-record) | Architecture Decision Record — the written record of a design choice and its reasoning. |
| [Spec Package](../000-glossary.md#spec-package) | The contract PROD/BA hands Engineering: acceptance criteria, eval rubric, NFRs. |
| [PR provenance block](../000-glossary.md#pr-provenance-block) | The PR field linking spec, tests, review, and session log so a change can be audited cold. |
| CLAUDE.md / AGENTS.md | Hot rule-file formats an AI tool loads automatically at session start. |
| [MCP server](../000-glossary.md#mcp-server) | A tool server that exposes a live external capability (tracker, database, CI) to the agent. |
| CI required check | A server-side check that blocks merge — enforcement that survives a tool change. |
| DDL | Data-definition language — schema-changing SQL (`CREATE`, `ALTER`, `DROP`). |
| Model tier | The capability/cost level of the model picked for a task (e.g. `/model` switching). |
| [Subagent](../000-glossary.md#subagent) | A scoped agent dispatched for an isolated sub-task within a session. |

## Key takeaways

1. The AI workflow is infrastructure you version, not a habit you keep — context bundles, Skills, rule files, and CI checks are repo artefacts reviewed at the standard of service code; drift in any one is drift in agent behaviour.
2. Separate the scopes that travel differently — a Skill travels with the engineer, a rule file with the repo, an accelerator with the team; conflate any two and the artefact breaks on transfer.
3. Verification counts only when it is independent — tests, reviews, and adversarial passes run in the implementation's own session inherit its blind spots; the value comes from a separate context, not a different framework.
4. The brownfield REMOVED section is where behaviour is silently lost — delta-spec accounting is the structural defense, and no modernization ships without a verified REMOVED list the team has authorised.
5. Enforce server-side — hooks help locally, but the property the team actually requires belongs in a CI required check that survives a workstation or tool change.
6. Evidence is the deliverable, not the code alone — session logs, provenance blocks, and the five-element replay packet let a downstream role or the opposite-shift engineer act without reconstructing the session; async runs need more evidence, not less.
7. The boundary stays human — merge and release, security paths, irreversible migrations, the REMOVED call, architectural forks, and gate overrides are the engineer's to own; agent confidence is not accountability.
