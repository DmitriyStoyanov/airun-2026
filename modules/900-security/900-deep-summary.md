---
type: module-summary
module: 900-security
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-07-12
---

# Module 900 — Security · Deep summary

## In a nutshell

At L2, the security artefact is a document a person writes per feature with AI help — and nothing it drafts ships without a human reading every line. This Deep track is for the security owner on an AI delivery team. The durable anchor: **at L3, security is a system you engineer — agents, evals, and policies that run continuously — not a document you write per feature.** It takes the Wide threat-model-to-evidence loop and rebuilds it at specialist depth: the threat class a model adds to any feature, the seven-layer AI Factory surface, AI-augmented STRIDE, layered controls, policy-as-code, supply-chain provenance, agentic guardrails, autonomous security agents, governance building blocks, and the Security Champion model. Ten disciplines, on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Security engineers, security champions, DevSecOps engineers, security architects, AI governance leads, and GRC analysts owning AI security on a delivery team.
- **What the role does.** Models the system as a data-flow diagram with explicit trust boundaries; enumerates threats with STRIDE and maps the AI subset to the OWASP LLM and Agentic Top 10; scores each on Likelihood × Impact; designs preventive/detective/responsive control triples and writes the residual-risk contract; verifies that a shipped control closes the gap and compiles the evidence pack; governs access scope, kill-switch ownership, framework alignment, and autonomy-tier classification.
- **Where it sits.** Pre-AI, security sat near the end of the pipeline — a pen-test before release, a checklist at a design gate. This track consumes from Product/BA (200), Engineering (500), and Infrastructure & Operations (800), and carries forward to Delivery & Project Management (1000) and the Assembly Line (1111).
- **The L2 → L3 shift.** From "the human owns the artefact and AI copilots the drafting" to a workflow restructured around agents and policy-as-code: the threat model is regenerated on every architecture change, checks run as a CI gate, guardrails and access scopes are declared as code, and a scoped agent triages findings within a fixed boundary. Your work shifts to specifying the agent, defining what "pass" means, setting the guardrails and kill-switch, and accepting residual risk.

## Why this matters for you

At L3 the security work is no longer a document a person writes per feature — it is a set of agents, evals, and policies that run continuously. As the security owner you specify those systems, set their guardrails, and accept the residual risk. This theory gives you the depth to do that for a Tier 3 agentic system without missing a layer.

![Security as a document per feature vs. security as a system you engineer — the same feature compared across threat model, controls, security evals, audit trail, and what runs in production.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track runs in ten disciplines on an Intermediate → Advanced → Expert arc — here is each in brief.

- **The AI-feature threat class (D1).** A model adds a threat class classical AppSec does not cover: input is natural language, retrieved content becomes instructions, and agents take irreversible actions without per-step approval. Cross-check every AI feature against the OWASP LLM Top 10 — LLM01 (prompt injection), LLM06 (excessive agency), and LLM02 (sensitive disclosure) account for most findings — and apply the lethal-trifecta test: private data, untrusted content, and external comms live at once maximise blast radius. Responsible AI — fairness, transparency, accountability, privacy — is the role's concern, not a separate team's.
- **AI Factory threat surface (D2).** Stop treating the feature as one box — decompose it into seven layers (model, prompt, context, agent, tools, data, HITL), each with its own trust boundary and primary threats. Which layer an attack targets determines which control closes it, and each OWASP LLM category maps to a layer. Once the feature is an agent, the OWASP Agentic Top 10 (ASI01–ASI10) names the ten risks that exist only at that layer — three of them (insecure inter-agent comms, cascading failures, rogue agents) have no LLM-era ancestor.
- **AI-augmented STRIDE (D3).** Six steps — scope, draw the DFD, apply STRIDE per trust boundary, score Likelihood × Impact, identify mitigations and residual risk, document and sign off. AI accelerates the enumeration and first-pass scoring; a named human scores and accepts, always. The V1–V15 attack-vector catalog (intrinsic / adversarial / exploitation tiers) is the red-team test menu — a defensible session runs ≥6 distinct vectors across ≥4 controls, and an agentic system must include ≥1 of {V11, V13, V14}.
- **Layered controls (D4).** No single control secures an AI system; defense in depth needs controls at every layer — input, context, model, output, tool, agent, monitoring, response — and each costs latency, friction, and overhead. Design the stack for the system's real constraints, prioritising by blast radius rather than uniformly. Every agentic system needs a human-owned, out-of-band, named-owner kill switch tested on the project’s risk-based cadence and documented in the charter.
- **Policy-as-code and security evals in CI (D5).** A policy in prose is aspiration; expressed as code it is enforceable. Policy-as-code operates at three levels — infrastructure (OPA, Sentinel, SCPs), model/data (approved-model and dataset lists), and runtime behaviour (guardrail prompts, validators, scope constraints). Security eval rubrics extend it to model behaviour — criteria, scoring, adversarial test cases, threshold — wired into CI on every PR touching model config, prompts, or tools, run against the production model version, and failing closed when the pipeline itself errors.
- **AI supply-chain security (D6).** Six component categories — foundation models, datasets, prompt libraries, agent frameworks, MCP tools, third-party APIs — each a supply-chain entry point that undermines every control built on top of it. Track provenance (where it came from, under what terms) and integrity (changed since approval), pin versions, sign and verify artefacts, and re-evaluate the affected threat-model entries on any version bump. Legal touchpoints — model licensing, dataset usage rights, IP provenance, GDPR/DPA — sit alongside the technical controls.
- **Guardrails for agentic systems (D7).** Four guardrail categories applied in sequence — input, context, action, output — with the agent's scope defined as a positive allowlist, never a blocklist. Residual risk for an agent is chain risk: individually low-risk actions combine to high impact, blast radius grows as the agent accumulates context over time, and guardrail effectiveness is probabilistic — state the confidence interval explicitly and never claim a risk is eliminated.
- **Autonomous security agents (D8).** Five non-negotiable constraints: read-before-write asymmetry, human ownership of all sign-offs, an immutable audit trail, an out-of-band kill-switch, and explicit allowlist scope. Scope what it monitors, what it can create, what it must escalate, who it reports to, and how it is tested — and back it with a safety case covering failure modes, adversarial scenarios, and degraded operation. An autonomous security agent is a Tier 3 system under any governance regime.
- **AI governance building blocks (D9).** The minimum viable set that makes autonomy governable: an AI system register (named owner, autonomy tier, models/versions, kill-switch owner), the three autonomy tiers (Assisted / Augmented / Agentic, each driving its own control requirements), and framework alignment — SOC 2, ISO 27001, GDPR, the EU AI Act, NIST AI RMF, ISO/IEC 42001. Tier classification is a human decision; under-classifying a Tier 3 system to dodge governance overhead is a critical failure, not a design choice.
- **AI Security Champion model (D10).** Technical controls do not scale without security capability inside the delivery team. A Champion is a team member with enough security knowledge to triage and escalate and enough delivery credibility to be heard — bridging to central Security and driving the team L1 → L2 → L3 (intake form → eval rubric + guardrail pack → governance charter). Four metrics track effectiveness: intake submission rate, time-to-decision, escalation accuracy, and governance-charter coverage.

![Ten AI-security disciplines on the Intermediate → Advanced → Expert arc — name the threat class and map the surface, make the controls run themselves, then govern autonomy at production scale.](diagrams/deep-summary-arc.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [STRIDE](../000-glossary.md#stride) | The six-category threat taxonomy: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege. |
| DFD (data-flow diagram) | A map of a system's components and the trust boundaries data crosses between them. |
| [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) | Ten prioritised critical AI-application risk categories used as a checklist, not a complete threat taxonomy. |
| OWASP Agentic Top 10 (ASI01–ASI10) | The ten risks that exist only once a feature is an agent with tools, memory, and autonomy. |
| [Lethal trifecta](../000-glossary.md#lethal-trifecta) | Private data + exposure to untrusted content + external communication ability present at once. |
| Confused deputy | A component tricked into using its own privilege to act on an attacker's behalf. |
| AIBOM / SBOM | A signed inventory of the models, datasets, tools, and dependencies a system is built from. |
| HITL | Human-in-the-loop — an approval or review gate a human must clear before an action proceeds. |
| [Policy-as-code](../000-glossary.md#policy-as-code) | Governance rules expressed as machine-checkable code that runs in CI. |
| [Autonomy tier (T1/T2/T3)](../000-glossary.md#autonomy-tier-t1--t2--t3) | A system's classification by how much human oversight it requires. |
| [AI system register](../000-glossary.md#ai-system-register) | The central inventory of production AI systems, their owners, tiers, and kill-switches. |
| Kill-switch | An out-of-band mechanism that stops all agent action without the agent's cooperation. |

## Key takeaways

1. A model is a threat class, not a bigger web service — name which of the three properties (natural-language input, retrieved-content-as-instructions, irreversible actions) are live before the threat model opens; a finding with no OWASP LLM or Agentic home is a classical finding, not an AI one.
2. Which layer of the seven-layer surface an attack targets decides which control closes it — single-layer defense fails because indirect injection rides in on retrieved content, bypassing input-only filters.
3. STRIDE still does the enumerating; AI accelerates the pass, but a named human scores and accepts — AI never makes a risk-acceptance decision.
4. A control in prose is aspiration — only policy-as-code and adversarial evals in CI make it enforceable, and the pipeline must fail closed when it cannot run.
5. An agent's blast radius is a property of the full action sequence, not any single step — guardrails reduce risk probabilistically, so state the residual with a confidence interval and never claim elimination.
6. Autonomy is governable only with the building blocks in place — register entry, the correct tier, named owners, and a tested out-of-band kill-switch; under-classifying a tier to dodge governance is a failure, not a design choice.
7. Controls do not scale without a Champion carrying the practice from L1 to L3, and the boundary stays human — tier classification, residual-risk acceptance, kill-switch ownership, and EU AI Act classification are people's to own.
