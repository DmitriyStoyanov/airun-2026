---
type: module-summary
module: 900-security
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800]
time_minutes: 195
last_reviewed: 2026-06-15
---

## What this Deep track is about

At L2, security is a document a person writes per feature — a threat model reviewed in a design meeting, an evidence pack assembled by hand before an audit. This Deep track rebuilds that loop for the specialist who owns security on an AI delivery team and shows what changes when the system has a model in it that acts on its own. You stop treating an AI feature as "a web service with a model attached" and start decomposing it into a seven-layer threat surface, running AI-augmented STRIDE against each layer, designing a layered control stack that deploys as code, and assembling the governance charter that gates a Tier 3 agentic system. The durable anchor: at L3, security is a system you engineer — agents, evals, and policies that run continuously — not a document you write per feature. It's for security engineers, security champions, DevSecOps engineers, security architects, AI governance leads, and GRC analysts; no STRIDE background is assumed.

## What you'll learn

- Name the threat class a model adds to a feature — natural-language input, retrieved-content-as-instructions, irreversible agent actions — and apply the lethal-trifecta test to flag escalation.
- Decompose an AI feature into the seven-layer threat surface (model, prompt, context, agent, tools, data, HITL) and map each OWASP LLM and Agentic Top 10 category to the layer whose control closes it.
- Run AI-augmented STRIDE-per-element from a data-flow diagram, scoring on a 3-point scale where ≥4 = Must Mitigate, with a named human owning every acceptance.
- Design a layered control stack with explicit latency, false-positive, and approval-friction trade-offs, and specify an out-of-band, named-owner, quarterly-tested kill switch.
- Translate policy into policy-as-code and wire a security eval rubric into CI that fails closed, and secure the AI supply chain with provenance, integrity verification, and an SBOM.
- Engineer four-layer guardrails for an agentic system, scope its tools as a positive allowlist, and quantify residual risk as a probabilistic chain over the full action sequence.
- Classify a system against autonomy tiers 1–3, complete an AI system register entry, and assemble a governance charter that aligns to SOC 2, ISO 27001, GDPR, and the EU AI Act.
- Produce a **complete, production-grade governance pack** for one L3 agentic system — decomposition, AI-feature threat model, scored register, eval rubric, a guardrail context pack with a runnable evaluator, a signed charter, and an agent-run vulnerability analysis.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [Lethal trifecta](../000-glossary.md#lethal-trifecta) | Access to private data + exposure to untrusted content + external communication ability; remove any one leg and a successful injection's blast radius is contained. |
| AI Factory threat surface | The seven layers an AI system decomposes into — model, prompt, context, agent, tools, data, HITL — each with its own trust boundary and primary threats. |
| [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) | The ten most common LLM-application exploits, drawn from documented incidents; each maps to one or more surface layers. |
| OWASP Agentic Top 10 | The ten risks (ASI01–ASI10) that exist only once a feature is an agent — seven evolve an LLM Top 10 category, three (inter-agent comms, cascading failures, rogue agents) are agentic-only. |
| [STRIDE](../000-glossary.md#stride) | The threat taxonomy — Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege — applied per trust boundary, with AI-specific extensions. |
| V1–V15 attack-vector catalog | A named, runnable red-team test menu tiered INT/ADV/EXP; a defensible session runs ≥6 vectors across ≥4 controls, and an agentic system must include ≥1 of {V11, V13, V14}. |
| [Policy-as-code](../000-glossary.md#policy-as-code) | Governance decisions (approved models, permitted data, acceptable outputs) expressed as machine-readable rules that run in CI, so a policy can fail a build. |
| Security eval rubric | Measurable, adversarial pass/fail criteria for model behaviour, run automatically on every change to model config, prompts, or tool definitions. |
| Guardrails (4-layer) | Input, context, action, and output constraints applied in sequence; designed by blast radius, never uniformly, and never eliminating a risk — only reducing it probabilistically. |
| Scope constraint (allowlist) | An agent's permitted tools, actions, and data defined as a positive allowlist; anything not listed is blocked by default. |
| Chain risk | Individually low-risk agent actions that combine to high impact across a sequence; blast radius is a property of the full action chain, not any single step. |
| AI supply chain | The six component categories an AI system depends on but did not build (models, datasets, prompts, frameworks, MCP tools, third-party APIs), each needing provenance and integrity verification. |
| [Autonomy tiers 1–3](../000-glossary.md#autonomy-tier-t1--t2--t3) | Tier 1 Assisted, Tier 2 Augmented, Tier 3 Agentic — the classification that drives governance requirements; under-classifying a Tier 3 system is a critical failure. |
| [AI system register](../000-glossary.md#ai-system-register) | A living inventory of every production AI system — owner, autonomy tier, data classification, models, tools, last review, kill-switch location. |
| Safety case | A structured argument that an autonomous agent is safe enough for its use, addressing failure modes, adversarial scenarios, and degraded operation. |

## Core claims

1. An AI feature is a threat class of its own, not a bigger web service — its three distinguishing properties change which boundaries you model, and treating the model as a trusted component ships the wrong controls.
2. Which layer of the seven-layer surface an attack targets determines which control closes it; a finding you cannot place under an OWASP LLM or Agentic category is a classical finding, not an AI one.
3. STRIDE still does the enumerating and AI only accelerates it — a named human scores and accepts every threat, and AI never makes an acceptance decision.
4. A control described in prose is aspiration; only policy-as-code plus a security eval suite that fails closed in CI makes it enforceable, and only provenance over models, datasets, prompts, and MCP tools makes it trustworthy.
5. An agent's blast radius is a property of the full action sequence, not a single step, and guardrails reduce residual risk probabilistically — a guardrail blocking 95% of attempts leaves a stated 5% residual, never zero.
6. Autonomy is governable only with the building blocks in place — register entry, autonomy tier, named owners, a tested out-of-band kill switch, framework alignment, and a Champion inside the team — and EU AI Act classification is a legal determination AI may assist but not make.
