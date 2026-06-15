---
type: module-summary
module: 500-eng
track: deep
prerequisites: [10, 20, 100, 200, 300, 400]
time_minutes: 180
last_reviewed: 2026-06-15
---

## What this Deep track is about

The L2 engineer can use an AI tool inside an IDE — that produces individual velocity, but not team-level reliability. The L3 engineer treats the AI workflow as a system: layered context that stays fresh, agents-as-code primitives any engineer on the team can load, specs that remain living contracts through the delivery lifecycle, modernization changes that account explicitly for what they add and remove, verification that is genuinely independent, review that applies adversarial lenses rather than rubber-stamping green tests, and PRs that carry enough evidence for downstream roles — QA, Security, Infrastructure, Delivery — to pick up the work without asking the engineer to reconstruct the session. The one durable anchor: *the AI workflow is infrastructure you version, not a habit you keep.* This track is for software engineers, backend developers, frontend developers, full-stack developers, and platform engineers — anyone whose primary work product is shipped code.

## What you'll learn

- Build and maintain a layered hot/warm/cold context bundle versioned alongside the code, with refresh triggers coupled to the engineering events that change repo reality.
- Author agents-as-code primitives at the right scope — rule file (repo), Skill (engineer), MCP server, accelerator (team), slash-command — without leaking repo-specific facts into portable assets.
- Write a greenfield spec that survives a fresh-session audit, or a brownfield delta with honest ADDED / MODIFIED / REMOVED accounting (the section automated generators consistently miss).
- Decompose a spec into independently reviewable tasks, then run a supervised implementation with 15-minute checkpoints and a session log that captures rejected alternatives.
- Generate independent tests in a context that has not seen the implementation — using one of three isolation tiers — so the test surface does not share the implementation's blind spots.
- Apply seven structured review lenses to an AI diff and run a pre-mortem and edge-case-hunter adversarial pass before opening a PR.
- Configure server-side CI required checks that survive a tool change, and identify what belongs in a hook versus what belongs in a gate.
- Assemble a PR provenance block that links the spec, plan, tasks, session log, independent tests, seven-lens review, adversarial findings, and CI gate config — the full ten-artefact evidence chain.
- Apply the irreversibility boundary to schema migrations and validate any DDL before it runs against non-test data.
- Draft a replay packet that makes a failing agent run reproducible long after the session ends.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [Layered context bundle](../000-glossary.md#layered-context) | Hot (always-loaded rule file), warm (`docs/context/stack.md`, architecture, pattern catalog), cold (ADR archive, incident notes) — each owned, versioned, and refreshed by different triggers. |
| [Context drift](../000-glossary.md#context-drift) | The systematic risk where context stays accurate when written, then drifts from repo reality as the code changes; defended by coupling updates to engineering events, not periodic review. |
| [Trusted instructions vs untrusted data](../000-glossary.md#trusted-vs-untrusted) | Rule files, Skills, and reviewed specs are policy; issue text, logs, third-party docs, and MCP outputs are data the engineer interprets — the prompt-injection boundary. |
| [Agents-as-code](../000-glossary.md#agents-as-code) | Treating rule files, Skills, MCP servers, slash-commands, and observability as versioned repo assets reviewed at the standard of service code. |
| [Skill](../000-glossary.md#skill) | A packaged, portable procedure (e.g. a Claude Skill or Cursor rule pack) — describes the steps; lives in warm context. |
| [Accelerator](../000-glossary.md#accelerator) | A reusable building block a workflow uses (retrieval helper, schema pack, scaffolder) — distinct from a Skill, which describes the procedure. |
| [Spec-driven development](../000-glossary.md#spec-driven-development) | Four-phase greenfield flow (spec → plan → tasks → implementation) with the spec as the living contract the review checks against. |
| [Brownfield delta](../000-glossary.md#brownfield-delta) | A change description with explicit ADDED / MODIFIED / REMOVED accounting; the REMOVED audit is where teams silently lose behaviour. |
| [Independent test generation](../000-glossary.md#independent-test-generation) | Tests produced in a session that has not seen the implementation, from the spec alone — a structurally different starting point from "same agent writes code and tests." |
| [Context isolation tiers (A/B/C)](../000-glossary.md#context-isolation) | Tier A different client or model family; Tier B same client, different account or profile; Tier C same client, fresh conversation with memory disabled — required for tests, audits, reviews, and adversarial passes. |
| [Seven-lens review](../000-glossary.md#seven-lens-review) | Seven structured passes over an AI diff — behaviour preservation, hidden assumptions, spec drift, test independence, edge cases, security, over-engineering. |
| [Adversarial review](../000-glossary.md#adversarial-review) | Pre-mortem and edge-case-hunter passes that try to refute the implementation rather than confirm it. |
| [CI required check](../000-glossary.md#ci-required-check) | A server-side gate that blocks merge regardless of tool or workstation — distinct from a workstation hook, which is convenience, not enforcement. |
| [Session log](../000-glossary.md#session-log) | A per-task record of context loaded, ordered actions, rejected alternatives, verification gates run, and outcome — the basis of provenance. |
| [PR provenance block](../000-glossary.md#pr-provenance) | The PR-body section linking spec/delta, plan, tasks, session log, independent tests, review, adversarial findings, and CI gate — the evidence package downstream roles consume. |
| [Replay packet](../000-glossary.md#replay-packet) | The artefact that makes a failing agent run reproducible: task, context snapshot, model and client metadata, ordered action log, output, redactions, triage note. |
| [Human-owned decision boundary](../000-glossary.md#human-owned-decisions) | The catalog of decisions the engineer owns by name regardless of agent confidence — architecture approvals, security paths, irreversible migrations, gate overrides, the merge button. |
| [Irreversibility boundary](../000-glossary.md#irreversibility-boundary) | The line database changes cross into human-owned territory — any DDL that runs against non-test data, any migration without a rollback. |

## Core claims

1. The AI workflow is infrastructure you version, not a habit you keep — context bundles, Skills, rule files, and CI checks are repo artefacts reviewed at the standard of service code, and drift in any of them is drift in agent behaviour.
2. Separate the scopes that travel differently — a Skill travels with the engineer, a rule file travels with the repo, an accelerator travels with the team; conflating any two produces an artefact that breaks on transfer.
3. The spec is a living contract, not a one-time brief — greenfield specs and brownfield delta-specs both exist so the review has something independent to check against, and the brownfield REMOVED section is where teams silently lose behaviour.
4. Verification only counts when it is independent — tests, reviews, and adversarial passes run in the implementation's own session inherit its blind spots; the value comes from a separate context, not a different framework.
5. Enforce server-side, not on the workstation — hooks help locally, the property the team actually requires belongs in a CI required check that survives a tool change.
6. Evidence is the deliverable, not the code alone — session logs, PR provenance blocks, and replay packets are what let a downstream role, or the engineer on the opposite shift, act on an agent-assisted change without reconstructing the session.
7. The boundary stays human — merge decisions, security paths, irreversible migrations, and gate overrides are the engineer's to own; agent confidence is not accountability.
