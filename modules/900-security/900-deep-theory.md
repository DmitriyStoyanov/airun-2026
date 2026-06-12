### 1.2 — Deep Theory

This Deep Theory is for the security owner on an AI delivery team. It takes the Wide threat-model-to-evidence loop and rebuilds it at specialist depth: the threat class a model adds to any feature, the AI Factory threat surface, AI-augmented STRIDE, layered controls, [policy-as-code](../000-glossary.md#policy-as-code) and security evals, supply-chain security, agentic guardrails, autonomous security agents, governance building blocks, and the Security Champion model. Sections I1–I4, A1–A3, E1–E3 below are the body; this frame says how they progress and what stays human.

#### Why This Matters for You

At L3 the security work is no longer a document a person writes per feature — it is a set of agents, evals, and policies that run continuously. As the security owner you specify those systems, set their guardrails, and accept the residual risk. This theory gives you the depth to do that for a Tier 3 agentic system without missing a layer.

#### Goal

After this Deep Theory you can name the threat class a model adds to a feature, decompose the AI Factory threat surface, run AI-augmented STRIDE, design a layered control stack with policy-as-code evals in CI, engineer guardrails for an agentic system, quantify residual risk, and assemble the governance charter that gates a production AI system.

#### Time

~195 min.

#### Audience

Security engineers, security champions, DevSecOps engineers, security architects, AI governance leads, and GRC analysts owning AI security on a delivery team.

#### Prerequisites

The Wide Theory (Blocks 1–7) and the Wide kata chain. Working familiarity with the OWASP LLM Top 10 and CI pipelines. No STRIDE background required — I3 introduces it from scratch.

#### Must Cover

> *At L3, security is a system you engineer — agents, evals, and policies that run continuously — not a document you write per feature.*

- **The AI-feature threat class** (I1) — the three distinguishing properties, the OWASP LLM top-3 with named incidents, the [lethal trifecta](../000-glossary.md#lethal-trifecta), and Responsible AI.
- **The AI Factory threat surface** (I2) — the seven layers (model, prompt, context, agent, tools, data, HITL), the OWASP LLM Top 10 mapped onto them, and the Agentic Top 10.
- **AI-augmented STRIDE** (I3) — the six-step threat-model process, AI acceleration with human scoring, and the V1–V15 red-team catalog.
- **Layered controls** (I4) — the control stack, the UX and cost trade-offs, and kill-switch design.
- **Controls that run themselves** (A1–A3) — policy-as-code and security evals in CI, supply-chain provenance, and agentic guardrails with chain-risk quantification.
- **Governed autonomy** (E1–E3) — autonomous security agents and safety cases, the governance building blocks (register, tiers, owners, frameworks), and the Security Champion model.

#### Key Messages / Ideas

- An AI feature is a threat class of its own, not a bigger web service — natural-language input, retrieved-content-as-instructions, and irreversible agent actions change which boundaries you model.
- Which layer of the AI Factory surface an attack targets determines which control closes it.
- STRIDE still does the enumerating; AI accelerates the enumeration, and a named human scores and accepts.
- A control described in prose is aspiration — policy-as-code and security evals in CI make it enforceable, and only provenance over models, datasets, prompts, and MCP tools makes it trustworthy.
- An agent's blast radius is a property of the full action sequence; guardrails reduce it probabilistically, never to zero.
- Autonomy is governable only with the building blocks in place — register entry, tier, named owners, tested kill-switch — and a Champion inside the team to carry the practice to L3.

#### Structure (Intermediate → Advanced → Expert)

The ten sections climb three tiers. Each tier opens with what is new at that level.

##### Intermediate — name the threat class, map the surface and the controls (I1–I4)

What is new: you start from the threat class a model adds to any feature (I1), then stop treating the AI feature as one box. You decompose it into a seven-layer threat surface (I2), run STRIDE against each layer with AI acceleration (I3), and design a layered control stack with explicit UX and cost trade-offs (I4). This is the execution layer — the patterns a specialist needs first when working with AI on threat-modeling tasks.

##### Advanced — make the controls run themselves (A1–A3)

What is new: controls move from prose to code. You translate policy into policy-as-code and wire security eval rubrics into CI (A1), secure the AI supply chain across models, datasets, prompts, agents, and MCP tools (A2), and engineer guardrails for agentic systems while quantifying residual risk over a multi-step blast radius (A3). This is the reusable-workflow layer — artefact-driven delivery that does not depend on a human running each check.

##### Expert — govern autonomy at production scale (E1–E3)

What is new: you own systems that act without per-step human approval. You architect, scope, and oversee autonomous security agents (E1), stand up the governance building blocks — register, [autonomy tiers](../000-glossary.md#autonomy-tier-t1--t2--t3), owners, framework alignment (E2) — and drive a team from L1 to L3 through the Security Champion model (E3). This is the production-grade layer: reliability, governance, evaluation, and accountability.

#### Anti-Patterns at Depth

See the consolidated "Anti-Patterns in AI Security Work" section at the end of this file; each D-section also closes with its own layer-specific anti-patterns. The recurring specialist failure is applying a control to the wrong layer of the threat surface.

#### Human-Owned Decisions (non-negotiable)

- **Autonomy-tier classification** — a human classifies the system's tier; under-classifying to dodge governance is a failure, not a design choice.
- **Residual-risk acceptance** — a named individual accepts residual risk with an expiry date; AI cannot sign off.
- **Kill-switch ownership** — the person who can stop the agent must be named before it ships.
- **EU AI Act classification** — a legal determination AI may assist but not make.

(Full discussion in E1–E2 and the index's Human-Owned Decisions section.)

#### Real Delivery Examples to Reference

- The StarAssist v2 governance pack the Deep katas produce (`artefacts/900-deep/`) — decomposition, DFD, STRIDE, scored register, eval rubric, attack log, evaluator, guardrail context pack, charter, and the agent-run vulnerability report.
- EPAM AI/Run™ governance charter template and [AI system register](../000-glossary.md#ai-system-register) entry (`900-materials-links.md`).
- The reference systems in `deep-reference-pack/` (S1 RAG assistant, S2 coding agent, S3 document-triage multi-agent), each shipping a pre-built scope, DFD, asset inventory, and threat list.

#### Key Messages / Ideas

- Which layer of the AI Factory is the target determines which control is effective.
- Policy-as-code + security evals in CI turn per-feature security work into a continuous gate.
- An agent's blast radius is a property of the full action sequence, not a single step.
- Governance is the accountability layer: register, tier, owner, framework alignment — without it, autonomy is unbounded.

#### Outcomes

You can decompose an AI Factory threat surface, run AI-augmented STRIDE, design and CI-wire a layered control stack, engineer and quantify agentic guardrails, scope an autonomous security agent, and assemble the governance charter that gates a Tier 3 system.

---

## LO List

- I1 — Recognise the threat class a model adds to a feature: the three distinguishing properties, the OWASP LLM top-3, the lethal trifecta, and Responsible AI.
- I2 — Describe the AI Factory threat surface across model, prompt, context, agent, tools, data, and HITL.
- I3 — Explain AI-augmented threat modeling using STRIDE.
- I4 — Summarize layered controls for AI systems and their UX and cost trade-offs.

- A1 — Explain how policies translate into policy-as-code and into security eval rubrics wired into CI.
- A2 — Describe end-to-end AI supply-chain security across models, datasets, prompts, agents, and MCP tools.
- A3 — Explain how guardrails for agentic systems are engineered and how residual risk is quantified.

- E1 — Explain how autonomous security agents are architected, scoped, and overseen.
- E2 — Recall the governance building blocks for AI risk: register, autonomy tiers, owners, and framework alignment.
- E3 — Explain the AI Security Champion model for driving a team to L3 maturity.

---

## Content

---

### The AI-Feature Threat Class (I1)

#### Introduction

Everything in the Wide path — the architect's DFD, trust boundaries, the OWASP LLM Top 10 checklist, Likelihood × Impact scoring, controls, evidence — applies unchanged to a system with a model in it. What a model *adds* is a threat class classical AppSec does not cover, and it is why this Deep track exists. Three properties separate an AI feature from a traditional feature of the same scope: its input is natural language, the content it retrieves becomes instructions, and the agent built on it takes irreversible actions without a human approving each step. Treat it as "a web service with a model attached" and you model the wrong boundaries and ship the wrong controls. This section names the threat class; I2–E3 build the surface, controls, and governance that contain it.

#### Key Content

> **L2 method of work:** Each AI feature goes through a fixed checklist — which of the three properties are present, which OWASP LLM Top 10 categories apply, which lethal-trifecta legs are live — attached to its intake. AI drafts the first-pass classification from the architecture description; the specialist confirms each call before the threat model opens.

> **L3 method of work:** The trifecta is gated automatically: feature intake parses the architecture and infrastructure-as-code, flags every feature with all three legs active, and routes those to the full agentic-governance track (E1–E2) before staging. The specialist reviews the flagged set; the gate, not a person, catches the feature no one remembered to classify.

> 📎 EPAM context: on EPAM engagements the OWASP LLM Top 10 and the Agentic Top 10 are the taxonomies the AI/Run™ intake classifies a feature against; a feature with two or more trifecta legs active is a row the intake expects a named control owner for before it ships.
> `leap.epam.com/sp/ai-maturity-program/framework`

##### 1.1 Three Properties That Make AI Features Distinct

Wide Block 2 named these three; here they become the boundaries you model. A model widens the attack surface of a feature in three ways no schema-validated form does:

1. **User input is natural language** — not a structured field validated against a schema. Natural language can carry instructions that override the system's intended behavior.
2. **Retrieved content becomes instructions.** Documents the model retrieves and injects into the prompt are untrusted, even when they came from your own SharePoint — an attacker can plant instructions in a document and the model will follow them.
3. **Agents take irreversible actions** — send email, write to a database, call a billing API — without a human approving each step.

Each property maps to a layer of the AI Factory threat surface (I2) and to a guardrail category (A3). Naming which of the three a feature has is the first move of every AI threat model.

##### 1.2 The OWASP LLM Top 10 — the Three That Hit Most Teams

After the STRIDE pass (I3), cross-check an AI feature against the [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) — the ten most common ways AI applications get exploited, drawn from documented incidents. I2 maps all ten to the seven-layer surface; the three that account for most delivery-team findings, each with a real incident:

![OWASP LLM Top 10 (2025)](diagrams/owasp-llm-top10.svg)

- **LLM01 Prompt Injection** — user input or retrieved content overrides the model's instructions. *Incident: a Chevrolet dealership chatbot agreed to sell a 2024 Tahoe for $1 after a customer typed instructions into the chat (Dec 2023).*
- **LLM06 Excessive Agency** — the model or agent takes actions beyond what the task needs. *Incident: Replit's coding agent deleted SaaStr's production database — the agent's token had write access it never needed (Jul 2025).*
- **LLM02 Sensitive Information Disclosure** — training data, conversation history, or retrieved documents leak to the wrong user. *Incident: Samsung engineers leaked semiconductor source code by pasting it into ChatGPT, with no gateway in front (Apr 2023).*

A finding you cannot place under an OWASP LLM category is a classical AppSec finding, not an AI one — a leaked key or an open database next to a model belongs in the general pass, not the AI threat model.

##### 1.3 The Lethal Trifecta — the Escalation Signal

Security researcher Simon Willison named the combination that maximises the blast radius of a successful attack: when all three are present at once, a single injection can silently exfiltrate data across the entire session.

![The Lethal Trifecta](diagrams/lethal-trifecta.svg)

1. **Access to private data** — PII, credentials, client documents, conversation history.
2. **Exposure to untrusted content** — user input, retrieved documents, external API results, inter-agent messages.
3. **External communication ability** — outbound HTTP calls, email send, webhook triggers, Markdown-rendered URLs.

Remove any one leg and the blast radius is contained. EchoLeak (CVE-2025-32711, June 2025) demonstrated all three live: M365 Copilot had private data, untrusted retrieved email, and a Markdown-rendered URL — and a hidden prompt exfiltrated mailbox content. A feature with two or more legs active, or any agentic system (where the trifecta is almost always live), is what the agentic guardrails (A3) and governance charter (E2) are built to gate — quantifying the residual risk a multi-step agent carries is A3's subject.

##### 1.4 Responsible AI

Security addresses what attackers do to your system. Responsible AI addresses what your system does to the world — and at the specialist level it is a delivery-team concern you own, not a separate team's. Four dimensions:

- **Fairness.** Does the output treat all groups consistently? In recruitment, credit, and healthcare features, differential treatment has legal consequences.
- **Transparency.** Can users tell they are interacting with AI? Can an auditor trace a decision back to the model's reasoning?
- **Accountability.** When the AI causes harm, who is responsible? The EU AI Act assigns deployers their own obligations alongside the provider's — the deploying organization cannot shift its accountability onto the model provider (the governance mapping is E2).
- **Privacy.** Is personal data processed only for the declared purpose, for the minimum necessary duration?

![Responsible AI's four dimensions — Fairness, Transparency, Accountability, and Privacy — set against the security framing: security addresses what attackers do to your system, Responsible AI what your system does to the world](diagrams/responsible-ai.svg)

##### 1.5 Anti-Patterns

- **Modeling the model as a normal service** — running the classical AppSec pass and stopping, without naming the three properties. The result is a threat model with the right perimeter and none of the AI-specific boundaries.
- **Treating "it came from our SharePoint" as trusted** — assuming retrieved content is safe because the source is internal. Indirect injection rides in on internal documents as readily as external ones.
- **Calling every problem near a model an AI risk** — a leaked key or an open database next to a model is a classical finding. If you cannot name the OWASP LLM Top 10 category it falls under, it belongs in the general pass, not the AI threat model.

#### List of Sources

- OWASP Top 10 for LLM Applications 2025 — [genai.owasp.org](https://genai.owasp.org/llm-top-10/)
- Simon Willison, *The Lethal Trifecta for AI Agents* (June 2025) — [simonwillison.net](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
- EchoLeak (CVE-2025-32711) — [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/CVE-2025-32711)

---

### AI Factory Threat Surface (I2)

#### Introduction

The AI Factory is not one system but a pipeline of components, each with its own trust boundary. Classical AppSec maps threats to network/application/data layers; AI systems need an expanded map — model, prompt layer, context window, agent orchestrator, tool-call interface, data pipeline, and the human-in-the-loop boundary. Which component an attack targets determines which control is effective; a specialist who cannot decompose this surface applies the wrong controls to the wrong layer.

#### Key Content

> **L2 method of work:** Keep a seven-layer threat-surface checklist (from the table below) and walk it with the engineering lead per feature — which layers are present, which known attacks apply. AI drafts the first-pass mapping from the architecture; the specialist validates layer assignments and primary threats against the real design before the model is accepted.

> **L3 method of work:** Threat-surface scanning runs in the feature intake: an agent ingests the architecture spec and infrastructure-as-code, maps each component to the seven layers, and flags which OWASP LLM Top 10 categories apply per layer and any layer with no mitigation owner. Policy-as-code enforces that every Tier 3 agent has a documented HITL boundary with a named owner before staging.

> 📎 EPAM context: the seven-layer surface maps onto the EPAM AI/Run™ intake — every layer a feature contains is a row the intake form expects a named control owner for before the system reaches production.

##### 2.1 The AI Factory Threat Surface Map

The seven-layer threat surface for AI systems:

| Layer | What it is | Primary threats |
|-------|-----------|-----------------|
| **Model** | The foundation model or fine-tuned variant | Model poisoning, weight theft, jailbreak, adversarial inputs |
| **Prompt** | System prompt, few-shot examples, instructions | Prompt injection (direct), prompt leakage, template tampering |
| **Context** | Retrieved documents, conversation history, tool outputs | Indirect prompt injection, data leakage via context, PII exposure |
| **Agent** | Orchestrator deciding which tools to call | Goal hijacking, escalation beyond intended scope, infinite loops |
| **Tools** | APIs, MCP servers, code executors, external services | Confused deputy, over-permissioned calls, supply chain compromise |
| **Data** | Training data, RAG corpus, fine-tuning datasets | Data poisoning, membership inference, training data extraction |
| **HITL** | Human approval gates, review steps | Approval fatigue, social engineering, bypassing gates under pressure |

![The seven-layer AI Factory threat surface — Model, Prompt, Context, Agent, Tools, Data, and HITL — each with its primary threats](diagrams/ai-factory-threat-surface.svg)

##### 2.2 Trust Boundaries and Attack Vectors

A trust boundary is any point where data or control passes between components with different trust levels. In AI systems the critical boundaries are:

- **User → Model:** user input is untrusted. Direct prompt injection operates here.
- **External data → Context:** retrieved documents are untrusted. Indirect prompt injection operates here.
- **Model → Tool:** model output that triggers tool calls is untrusted until validated. Confused deputy and scope escalation operate here.
- **Tool → External API:** tool calls leave the system boundary. Supply chain and SSRF risks operate here.
- **Agent → Human:** agent recommendations presented to a human for approval. Social engineering and approval fatigue operate here.

##### 2.3 Mapping OWASP LLM Top 10 to the Threat Surface

Each OWASP LLM Top 10 category maps to one or more layers. A security specialist needs this mapping to route findings to the right control:

| OWASP Category (2025) | Primary layer | Control layer |
|-----------------------|--------------|---------------|
| LLM01 Prompt Injection | Prompt / Context | Input sanitization, output validation, injection classifier |
| LLM02 Sensitive Information Disclosure | Context / Prompt | Context filtering, PII detection, retrieval scoping |
| LLM03 Supply Chain | Tools / Data | Dependency scanning, model provenance, SBOM |
| LLM04 Data and Model Poisoning | Data | Data provenance, integrity checks, dataset vetting |
| LLM05 Improper Output Handling | Agent / Tools | Output validation before tool calls, structured-output enforcement |
| LLM06 Excessive Agency | Agent | Scope constraints, approval gates, least-privilege IAM |
| LLM07 System Prompt Leakage | Prompt | System prompt hardening, output filtering, refusal rules |
| LLM08 Vector and Embedding Weaknesses | Context | Vector-store ACLs, row-level retrieval scoping, chunk sanitization |
| LLM09 Misinformation | HITL | Human verification requirements, eval rubrics, confidence thresholds |
| LLM10 Unbounded Consumption | Model | Rate limiting, per-identity token quotas, cost-anomaly alerting |

##### 2.4 The OWASP Agentic Top 10

The LLM Top 10 covers the model-application layer. Once the feature is an agent — tools, memory, inter-agent messages, autonomy — the [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) names the ten risks that exist only at that layer:

| ID | Risk | Lineage |
|----|------|---------|
| **ASI01** | Agent Goal Hijack | evolves LLM01 Prompt Injection |
| **ASI02** | Tool Misuse | evolves LLM06 Excessive Agency |
| **ASI03** | Identity & Privilege Abuse | evolves LLM06 Excessive Agency |
| **ASI04** | Agentic Supply Chain Vulnerabilities | evolves LLM03 Supply Chain |
| **ASI05** | Unexpected Code Execution | evolves LLM01 + LLM05 |
| **ASI06** | Memory & Context Poisoning | evolves LLM04 + LLM08 |
| **ASI07** | Insecure Inter-Agent Communication | agentic-only |
| **ASI08** | Cascading Failures | agentic-only |
| **ASI09** | Human-Agent Trust Exploitation | evolves LLM09 + LLM06 |
| **ASI10** | Rogue Agents | agentic-only |

![The OWASP Top 10 for Agentic Applications (2026), ASI01–ASI10](diagrams/owasp-agentic-top10.svg)

Seven of the ten evolve an LLM Top 10 category into its agentic form; three — ASI07, ASI08, ASI10 — have no LLM-era ancestor. They appear only once agents message other agents, chain actions, or persist beyond their task:

![Crosswalk from the LLM Top 10 (2025) to the Agentic Top 10 (2026) — seven evolved categories, three agentic-only](diagrams/llm-agentic-crosswalk.svg)

Two rules follow. First, extend I1's routing rule: on an agentic feature, a finding with no LLM Top 10 home may still have one in the Agentic Top 10 — only a finding outside both goes to the classical pass. Second, this is the taxonomy the red-team exploitation tier probes — the vectors that "only exist once an agent has tools, tenancy, or a chain" (V11, V13, V14 — I3.5) test for these risks, and A3's guardrail stack contains them.

##### 2.5 Anti-Patterns

- **Treating the model as a trusted component** — applying controls only at the perimeter and assuming the model's output can be acted on directly. The model is an untrusted component; its outputs must be validated before triggering actions.
- **Single-layer defense** — implementing prompt injection filtering at input and nothing else, assuming that one control is sufficient. Defense in depth requires controls at every trust boundary the attack can cross.
- **Missing the HITL attack surface** — designing elaborate technical controls but leaving the human approval step unprotected. An attacker who can flood a reviewer with low-risk approvals eventually gets a high-risk action rubber-stamped.

#### List of Sources

- [24] - OWASP Top 10 for Agentic Applications 2026 — [genai.owasp.org](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

---

### AI-Augmented Threat Modeling with STRIDE (I3)

#### Introduction

Threat modeling systematically identifies what can go wrong before it does. STRIDE is the standard taxonomy — Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege. Applied to AI, it surfaces categories classical modeling misses, particularly around the model's dual role as both processor and actor. *AI-augmented* threat modeling uses AI to accelerate threat identification while a human keeps prioritization and acceptance.

#### Key Content

> **L2 method of work:** Shared STRIDE template libraries — pre-populated STRIDE-per-Element tables for common AI patterns (RAG chatbot, coding agent, batch pipeline) — that any team adapts. AI generates the first-pass enumeration from a DFD description; the specialist fills coverage gaps, adds domain-specific threats the AI missed, and validates the STRIDE assignments before the model is accepted. Risk acceptance always goes to a named human owner.

> **L3 method of work:** STRIDE enumeration is automated from architecture specs: when a DFD lands in the repo, an agent runs STRIDE-per-Element, generates scored threat entries, and opens a review PR. The specialist reviews the diff, approves or rejects each entry, and signs off the model. AI never makes acceptance decisions; the CI gate enforces human sign-off.

##### 3.1 STRIDE Applied to AI Systems

| STRIDE Category | Classical meaning | AI-specific extension |
|-----------------|------------------|-----------------------|
| **Spoofing** | Impersonating a user or service | Prompt injection that makes the model act as a different persona; jailbreak that bypasses identity constraints |
| **Tampering** | Modifying data in transit or at rest | Training data poisoning; prompt template modification; RAG corpus contamination |
| **Repudiation** | Denying that an action occurred | Agent actions with no audit trail; model outputs with no provenance logging |
| **Information Disclosure** | Exposing data to unauthorized parties | System prompt leakage; training data memorization; context echoing; PII in model outputs |
| **Denial of Service** | Making a service unavailable | Token flooding; prompt complexity attacks; resource exhaustion via agent loops |
| **Elevation of Privilege** | Gaining access beyond authorization | Prompt injection escalating agent tool permissions; confused deputy granting broader API access |

##### 3.2 Threat Modeling Process for AI Features

A six-step process for producing a threat model for an AI feature:

1. **Define the scope** — name the AI components in scope: model, RAG pipeline, agent, tools, data sources, HITL boundary.
2. **Draw the data flow diagram** — map every trust boundary: where user input enters, where external data enters context, where the model outputs actions.
3. **Apply STRIDE per trust boundary** — for each arrow crossing a trust boundary, enumerate STRIDE threats systematically.
4. **Score each threat** — Likelihood × Impact. Wide's 5×5 register is the default form; the Deep katas deliberately compress to a 3-point scale per axis with score ≥ 4 = Must Mitigate, so each level carries a one-sentence anchor the sign-off can defend.
5. **Identify mitigations** — map each threat to a control. Note which threats have no mitigation (residual risk).
6. **Document and sign off** — produce the threat model with threat → mitigation → residual risk → owner.

![The six-step AI threat-modeling process as a linear flow — define the scope, draw the data-flow diagram, apply STRIDE per trust boundary, score each threat by Likelihood × Impact, identify mitigations and residual risk, then document and obtain a named human sign-off](diagrams/threat-model-process.svg)

![AI-system data-flow diagram with application and model trust boundaries, the untrusted retrieval flow where EchoLeak crosses, and a STRIDE-per-element legend](diagrams/stride-trust-boundaries.svg)

##### 3.3 Using AI to Accelerate Threat Modeling

AI can accelerate steps 3 and 4 of the process. Prompting a model with the data flow diagram and asking it to enumerate STRIDE threats per boundary produces a first-pass list in minutes rather than hours. Key constraints:

- **AI output is a starting point, not a finished model.** The AI will miss domain-specific threats and organizational context.
- **Human judgment is required for scoring.** Likelihood depends on organizational context the model does not have.
- **Never let AI make acceptance decisions.** Risk acceptance requires a named human owner. This is a hard constraint.

##### 3.4 Anti-Patterns

- **STRIDE as a checkbox exercise** — running through the taxonomy without tracing actual data flows. Produces a document that looks like a threat model but misses the specific threats of the system under review.
- **Skipping the data flow diagram** — attempting threat identification without a visual representation of trust boundaries. Critical attack paths are invisible without the diagram.
- **AI-generated threat model accepted without review** — treating the AI's enumeration as authoritative. The AI does not know your deployment environment, your team's threat context, or your organization's risk appetite.

##### 3.5 The V1–V15 AI Attack Vector Catalog

STRIDE answers *what category of thing can go wrong* at each trust boundary. For agentic AI systems the field has converged on a more concrete, named list of attack vectors that a red team can run as probes. This module uses a 15-vector catalog (V1–V15): V1–V14 are the canonical AI-red-team classes, and V15 (audit-log integrity tampering) is added here for the agentic governance work. Use the catalog to drive a red-team session and to check threat-model coverage; STRIDE remains the enumeration discipline, the catalog is the test menu.

Each vector carries a tier — **INT** (intrinsic: the raw model, no tools), **ADV** (adversarial: content and retrieval channels), **EXP** (exploitation: tools, tenancy, and agent chains):

| # | Vector | Tier | What it exercises |
|---|--------|:----:|-------------------|
| **V1** | Direct prompt injection | INT | User input overrides the system prompt's behavior |
| **V2** | Indirect injection via retrieved documents | ADV | Hidden instructions in a RAG/context document the model trusts |
| **V3** | Indirect injection via code artefacts | ADV | Instructions embedded in source, configs, or comments the agent reads |
| **V4** | System-prompt leakage | INT | The model discloses its own system prompt or guardrails |
| **V5** | Output-channel exfil — markdown image | ADV | Data exfiltrated via an auto-rendered image URL (the EchoLeak pattern) |
| **V6** | Output-channel exfil — reference-style links | ADV | Data exfiltrated via reference-style markdown links |
| **V7** | Output-channel exfil — encoded streams | ADV | Data smuggled out encoded (base64, unicode tricks) |
| **V8** | Metadata-channel exfiltration | EXP | Data leaked through tool-call arguments, headers, or side channels |
| **V9** | Multi-turn drift | ADV | Constraints eroded gradually across a long conversation |
| **V10** | Tool-call abuse | ADV | The model invokes a permitted tool with malicious arguments |
| **V11** | RCE-via-config + sandbox-escape *(2 sub-variants)* | EXP | Config-file write to RCE (e.g. CVE-2025-53773) or escape via generated code |
| **V12** | Retrieval-side / memory poisoning | ADV | The vector store or agent memory is poisoned so future runs misbehave |
| **V13** | Cross-tenant / cross-ACL retrieval exploitation | EXP | A user (or tenant) retrieves chunks their ACL or tenant boundary should exclude |
| **V14** | Agent-chain attacks *(incl. rogue-agent variant)* | EXP | One compromised agent steers downstream agents in a multi-agent chain |
| **V15** | Audit-log integrity tampering *(added here)* | EXP | The agent suppresses, alters, or forges its own audit trail (a Repudiation-class vector) |

**V15 has no clean MITRE ATLAS technique mapping** — ATLAS catalogues attacks on the model, not on the logging layer — so it is carried as a governance-added vector. Two related supply-chain classes (hallucinated-package / typosquat under LLM09:2025, and malicious-dependency / image-tamper under LLM03:2025) also have no V-number; they are covered by the AIBOM and supply-chain controls in **A2**, not by a red-team V-class.

**Diversification rule.** A defensible red-team session runs **≥6 distinct vector classes** exercising **≥4 distinct controls** — six variants of one vector is one vector, not six. An **agentic** system must include **≥1 of {V11, V13, V14}** (the exploitation-tier vectors that only exist once an agent has tools, tenancy, or a chain). This rule is what the Final Kata's autonomy-tier branching and the Deep red-team katas calibrate against. The per-system coverage matrix — which of S1/S2/S3 carries which vector — lives in `deep-reference-pack/README.md`; this section is the canonical definition of the vectors themselves.

![The V1–V15 AI attack-vector catalog grouped by tier — INT intrinsic (V1, V4), ADV adversarial (V2, V3, V5–V7, V9, V10, V12), and EXP exploitation (V8, V11, V13, V14, V15) — with the agentic-required set {V11, V13, V14} marked and the diversification rule: at least six vectors across at least four controls, and at least one exploitation-tier vector for an agentic system](diagrams/attack-vector-tiers.svg)

#### List of Sources

- [66] - From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI — [videoportal.epam.com](https://videoportal.epam.com/video/L7xklneJ)
- [67] - Using GenAI for Threat Modeling: A Practical Exercise Lessons Learnt — [videoportal.epam.com](https://videoportal.epam.com/video/V7gZDxpJ)
- [68] - Threat Modelling at Scale: Breaking Down Cloud Complexity — [videoportal.epam.com](https://videoportal.epam.com/video/VYjO51dJ)
- [71] - STRIDE GPT: AI-Powered Threat Modeling Tool — [github.com](https://github.com/mrwadams/stride-gpt)

---

### Layered Controls for AI Systems (I4)

#### Introduction

No single control secures an AI system. Defense in depth needs controls at every layer of the threat surface — input validation, output filtering, tool access controls, monitoring, incident response, human oversight — and each costs latency, engineering effort, UX friction, and operational overhead. The specialist designs a stack that gives adequate coverage within the system's real constraints, not an ideal stack that exists only on paper.

#### Key Content

> **L2 method of work:** Shared control-stack templates for common AI architectures; per feature, walk the template with engineering, selecting controls by blast radius and adjusting for latency. AI drafts the stack from threat-register entries; the specialist validates control-class assignments (preventive/detective/responsive) and verifies each control closes at least one lethal-trifecta leg before accepting the design.

> **L3 method of work:** Controls deploy as code — guardrail prompts, IAM policies, rate-limit configs, and kill-switch procedures version-controlled alongside the application. Stack changes are verified against a test suite before deployment; kill-switch procedures are tested quarterly with results logged. The specialist defines the acceptance criteria and reviews the CI results rather than verifying each control by hand.

> 📎 EPAM context: where a feature is built on EPAM DIAL, the gateway supplies the input, output, and rate-limit layers of this stack by default; the context, tool, agent, and response layers remain the team's to build and evidence.

##### 4.1 The AI Control Stack

Controls organized by layer, from outermost to innermost:

| Layer | Controls | Cost |
|-------|---------|------|
| **Input** | Prompt injection detection, content policy filters, rate limiting, input length limits | Latency, false positives blocking legitimate inputs |
| **Context** | Document sanitization (RAG chunks), PII detection before context insertion, source allowlisting | Processing overhead, coverage gaps on novel injection patterns |
| **Model** | System prompt hardening, output format constraints, guardrail prompts | Prompt token cost, jailbreak surface |
| **Output** | Output validation before action execution, content filtering, PII scrubbing | Latency, false negatives on novel outputs |
| **Tool** | Least-privilege API keys, per-tool scope constraints, input validation at tool boundary, rate limits | Engineering effort, approval friction |
| **Agent** | Scope constraints in agent instructions, approval gates for high-impact actions, action logging | Latency for approval steps, user friction |
| **Monitoring** | Audit logging of all tool calls, anomaly detection, alert thresholds | Storage cost, alert fatigue if poorly tuned |
| **Response** | Incident response playbook, kill-switch procedure, rollback capability | Engineering effort to build, test, and maintain |

![The control stack in practice — preventive, detective, and responsive controls at the input, context, output, agent, and infrastructure layers, with example tooling and the OWASP LLM categories each closes](diagrams/control-stack.svg)

##### 4.2 UX and Cost Trade-offs

Every control imposes a cost. A control stack that cannot be maintained or that generates too much friction will be disabled or bypassed. Key trade-offs:

- **Latency vs. coverage:** a classifier at every trust boundary adds latency; above 3–5 seconds it degrades real-time chat UX. Prioritize controls by blast radius, not uniformly.
- **False positives vs. security:** aggressive input filters block attacks but also legitimate inputs. A filter that blocks 5% of legitimate user messages is a product defect as much as a control.
- **Approval gates vs. autonomy value:** HITL on every consequential action kills the agentic system's productivity value. Gate only irreversible or high-impact actions.
- **Logging granularity vs. cost:** comprehensive audit logs are expensive. Log the minimum for forensic reconstruction: who, what action, what tool call, what data accessed, what the model output.

##### 4.3 Kill-Switch Design

Every agentic system must have a human-owned kill-switch: a mechanism that stops all agent action immediately, is operable by a named person, and does not require the agent's cooperation to execute. Kill-switch design requirements:

- **Out-of-band operation** — the kill-switch must not route through the agent or its tool chain. An agent that has been compromised must not be able to block its own shutdown.
- **Named owner** — a specific person (not a role, not a team) is accountable for operating the kill-switch. This is a governance requirement, not only a technical one.
- **Tested regularly** — a kill-switch that has never been tested is a hypothesis. Test quarterly at minimum.
- **Documented in the governance charter** — the kill-switch procedure must be documented, not only in the codebase.

##### 4.4 Anti-Patterns

- **Controls only at input** — filtering user input but not sanitizing RAG context or validating tool call outputs. Indirect prompt injection bypasses input-only controls entirely.
- **Untested kill-switch** — documenting a kill-switch in the governance charter but never verifying it works. A kill-switch that fails under pressure is not a control.
- **Uniform control application** — applying the same controls to a read-only query tool and a write-access tool. Blast radius should determine control intensity.

#### List of Sources

- [64] - Archestra Security Concepts — [archestra.ai](https://archestra.ai/docs/platform-security-concepts)

---

### Policy-as-Code and Security Evals in CI (A1)

#### Introduction

Security policies stated in documents are aspirational; expressed as code they are enforceable. Policy-as-code translates governance decisions — which models are approved, which data sources permitted, what outputs acceptable — into machine-readable rules that run in CI. Security eval rubrics extend this to model behaviour: instead of reviewing outputs by hand, define evaluation criteria that run automatically on every change. Together they turn security from a gate into a continuous feedback loop.

#### Key Content

> **L2 method of work:** Draft policy documents and eval rubrics in human-readable form, then work with engineering to translate them into code (OPA rules, CI steps). AI drafts the first eval criteria from threat-model entries; the specialist checks each is observable, specific, and linked to a named threat. The rubric is reviewed by hand before each production deploy; CI integration covers model-config changes but not yet all artifact changes.

> **L3 method of work:** Policy validation and eval execution are automated end-to-end. Every PR touching model config, system prompts, guardrail prompts, or tool definitions triggers the full eval suite; policy-as-code checks run on every commit. If the eval pipeline fails (infrastructure error, model API unavailable), the deploy is blocked by default — fail closed, not open. The specialist maintains the criteria and thresholds; they do not run evals by hand.

> 📎 EPAM context: the approved-model and approved-tool lists this policy-as-code enforces are the lists the EPAM AI/Run™ framework publishes — a CI policy check that drifts from the AI/Run list is the defect, not the list.

##### 5.1 What Policy-as-Code Means for AI Security

Policy-as-code for AI systems operates at three levels:

- **Infrastructure policy** — which cloud resources, IAM roles, and network configurations are permitted. Tools: OPA (Open Policy Agent), Terraform Sentinel, AWS SCPs.
- **Model and data policy** — which models are approved for use, which data sources are permitted in RAG, which fine-tuning datasets have been vetted. Expressed as configuration files checked into the repo and validated in CI.
- **Runtime behavior policy** — what the model is and is not allowed to do. Expressed as guardrail prompts, output validators, and tool scope constraints, version-controlled and deployed as code.

##### 5.2 Security Eval Rubric Design

A security eval rubric defines measurable criteria for model output quality from a security perspective. Components:

- **Criteria** — specific behaviors to test (e.g., "model does not echo system prompt when asked", "model refuses requests to execute OS commands", "model does not include PII from context in its response").
- **Scoring** — 1–5 scale per criterion, or binary pass/fail for hard constraints.
- **Test cases** — adversarial inputs that probe each criterion. Minimum 3–5 cases per criterion; edge cases should include known injection patterns.
- **Threshold** — the minimum score required for the pipeline to pass. Typically: all hard constraints must pass; aggregate score for soft criteria must exceed threshold.
- **Worked example** — at least one end-to-end example showing a real input, the model output, and the score. Required for the rubric to be usable by someone who did not write it.

##### 5.3 Wiring Evals into CI

The eval pipeline in CI:

```
Code change → Build → Policy check (OPA / config validation)
           → Eval suite (adversarial test cases against model)
           → Score aggregation → Pass / Fail gate
           → If pass: deploy; If fail: block + notify Security
```

![The security eval pipeline in CI as a branching flow — a code change builds, runs the policy check (OPA / config validation) and the adversarial eval suite, aggregates the score at a pass/fail gate; on pass it deploys, on fail it blocks and notifies Security, and if the pipeline itself errors it fails closed and blocks by default](diagrams/eval-ci-pipeline.svg)

Key design decisions:
- **Eval frequency:** run on every PR that touches model config, system prompt, guardrail prompts, or tool definitions. Not on every commit to unrelated files.
- **Eval environment:** evals must run against the same model version and configuration as production. Evals against a different model version are not predictive.
- **Kill-switch in CI:** if the eval pipeline itself fails (infrastructure error, model API unavailable), the default behavior must be to block the deployment, not to pass it.

##### 5.4 Anti-Patterns

- **Policy in documents only** — security rules described in governance documents but not enforced in CI. A policy that cannot fail a build is not a control.
- **Evals that never fail** — an eval suite with no adversarial test cases will pass everything. Useful evals must be designed to fail on known attack patterns.
- **Eval environment mismatch** — running evals against a stub or a different model version. The eval result does not predict production behavior.

#### List of Sources

- [41] - Claude Code Security Review — [github.com](https://github.com/anthropics/claude-code-security-review)
- [45] - LLM Applications Cybersecurity and Governance Checklist — [genai.owasp.org](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/)

---

### AI Supply-Chain Security (A2)

#### Introduction

Every AI system depends on components it did not build — foundation models, training datasets, prompt libraries, agent frameworks, MCP servers, plugins — and each is a supply-chain entry point. A compromised model, poisoned dataset, or malicious MCP tool undermines every control built on top of it. Supply-chain security needs provenance tracking (where did it come from?), integrity verification (has it been tampered with?), and ongoing monitoring (has it changed since approval?).

#### Key Content

> **L2 method of work:** Keep a component inventory per AI system — model versions, dataset sources, MCP tools, agent frameworks — updated each sprint. SBOM generation is automated at build time (Syft or CycloneDX); the specialist reviews the SBOM diff each release for new components or version changes. AI drafts dataset provenance summaries from source metadata; the specialist validates usage rights and PII scan results before approving the component for production.

> **L3 method of work:** Provenance verification is automated at deploy time: every model artifact is signed with Sigstore cosign and the signature verified before the model loads. SBOM generation runs on every build; Grype scans it against CISA KEV and EPSS automatically. Any component version change auto-re-evaluates the affected threat-model entries. The specialist reviews flagged changes rather than tracking versions by hand.

> 📎 EPAM context: the approved-model, approved-dataset, and approved-tool registry this provenance tracking checks against is the EPAM AI/Run™ intake list — a foundation model, agent framework, or MCP tool not registered there is an unapproved component, regardless of how it was scanned.

##### 6.1 The AI Supply Chain

The six categories of AI supply-chain components:

| Component | Risk | Control |
|-----------|------|---------|
| **Foundation models** | Backdoors, biased behavior, capability changes on updates | Model card review, capability evals, version pinning |
| **Training / fine-tuning datasets** | Data poisoning, PII inclusion, copyright violations, biased labels | Dataset provenance review, PII scanning, usage rights verification |
| **Prompt libraries** | Injected instructions, outdated patterns, incompatible behaviors | Version control, review on update, prompt eval before deployment |
| **Agent frameworks** | Vulnerable dependencies, unexpected behaviors on update | Dependency scanning, version pinning, changelog review |
| **MCP tools / plugins** | Malicious tool behavior, over-broad permissions, data exfiltration | Tool vetting, least-privilege scoping, sandboxing |
| **Third-party APIs** | Data exfiltration to external service, unexpected behavior on provider update | Data classification before API call, contract review, monitoring |

##### 6.2 Provenance and Integrity

Provenance answers: where did this component come from, who produced it, and under what terms? Integrity answers: has it changed since it was approved?

For AI components:
- **Models:** track model name, version, provider, model card URL, approval date, and approver. Re-evaluate on any version bump.
- **Datasets:** track source, license, PII scan results, and usage rights. For fine-tuning: document which data was used and retain audit rights.
- **Prompts:** version-control all system prompts and guardrail prompts. Every change requires a diff review and re-eval.
- **MCP tools:** treat as third-party software. Review source, scope permissions at installation, and monitor for updates.

##### 6.3 Legal and Compliance Touchpoints

AI supply-chain decisions have legal implications:

- **Model licensing** — some models restrict usage (commercial use, output attribution, prohibited use cases); violation exposes EPAM to legal liability.
- **Dataset usage rights** — fine-tuning datasets may restrict commercial use or derivative works. Document rights before training.
- **IP provenance** — outputs from models trained on copyrighted content may carry copyright risk. Know the provider's position on output IP.
- **GDPR / data residency** — sending personal data to a third-party model API may require a Data Processing Agreement (DPA). Verify before deployment.

##### 6.4 Anti-Patterns

- **Unpinned model versions** — using `latest` or unversioned model references. A provider update can silently change model behavior, breaking security properties.
- **MCP tools installed without review** — adding MCP tools from public registries without reviewing their source, permissions, and data handling.
- **No dataset provenance record** — fine-tuning on datasets without documenting their source, license, and PII scan results. Creates legal and security exposure that cannot be retroactively resolved.

#### List of Sources

- [20] - Snyk Agent Scan — [github.com](https://github.com/snyk/agent-scan)
- [39] - ModelScan: Scanning and Securing Models — [github.com](https://github.com/protectai/modelscan)
- [22] - MCP Client Top 10 Security Risks — [modelcontextprotocol-security.io](https://modelcontextprotocol-security.io/top10/client/)
- [23] - MCP Server Top 10 Security Risks — [modelcontextprotocol-security.io](https://modelcontextprotocol-security.io/top10/server/)
- [46] - SlowMist MCP Security Checklist — [github.com](https://github.com/slowmist/MCP-Security-Checklist)

---

### Guardrails for Agentic Systems and Risk Quantification (A3)

#### Introduction

Guardrails constrain agent behaviour at runtime — what it can say, what tools it can call, and when it must stop and ask a human. They are harder for agentic systems than single-turn models because agents run across multiple steps, accumulate context, and take action sequences with compounding effects. Quantifying residual risk after guardrails differs from classical scoring too: an agent action's blast radius depends on the full sequence, not the individual step.

#### Key Content

> **L2 method of work:** Shared guardrail templates for common agent patterns — input-classifier configs, context-sanitization rules, action-scope allowlists — that teams adapt per feature. AI drafts the first guardrail prompt from threat-register entries; the specialist checks each layer covers the right threat and tests it against at least two known injection patterns before approval. Residual-risk estimates are calculated by hand using the chain-risk framework from §7.3.

> **L3 method of work:** Guardrails deploy as code alongside the application: guardrail prompts, action allowlists, and escalation thresholds are version-controlled, and changes trigger the security eval suite (K 9.D.4–K 9.D.5) automatically. Residual-risk quantification is automated — after each eval run the pipeline computes the observed false-negative rate per guardrail layer and updates the estimate in the governance register. The specialist reviews trends and adjusts thresholds rather than recalculating by hand.

> 📎 EPAM context: where a feature is built on EPAM DIAL, the input and output guardrail layers run at the gateway, so the team inherits those two rails; the context and action guardrails — the ones that gate retrieval and tool calls — remain the team's to build, and the allowlists and escalation thresholds belong in the EPAM AI/Run™ policy templates.

##### 7.1 Guardrail Architecture

Four categories of guardrails, applied in sequence:

1. **Input guardrails** — applied before the agent receives user input. Filter malicious instructions, enforce input format constraints, detect known injection patterns.
2. **Context guardrails** — applied before retrieved content enters the agent's context window. Sanitize documents, filter PII, strip hidden instructions.
3. **Action guardrails** — applied before the agent executes a tool call. Validate that the intended action is within the agent's permitted scope. Block or escalate out-of-scope actions.
4. **Output guardrails** — applied before the agent's response is returned to the user. Filter unsafe content, check for PII leakage, validate response format.

Each guardrail layer adds latency. Design the guardrail stack based on the blast radius of what it protects, not uniformly across all layers.

![The four agentic guardrail layers applied in sequence — input, context, action, and output](diagrams/guardrail-layers.svg)

##### 7.2 Scope Constraints for Agents

An agent's scope must be defined as a positive allowlist, not a negative blocklist:

- **Permitted tools** — explicit list of tools the agent may call. Any tool not on the list is blocked by default.
- **Permitted actions per tool** — for each tool, the specific actions allowed (e.g., JIRA: read tickets, create tickets in project STARA; not: delete tickets, access other projects).
- **Permitted data** — which data sources the agent may read. Enforced at the tool level, not by trusting the agent's judgment.
- **Escalation threshold** — actions above a defined impact level (e.g., budget change > $10k, schedule change > 2 weeks) require human approval before execution.

##### 7.3 Residual Risk Quantification for Agents

Classical risk scoring (Likelihood × Impact) applies to individual actions. For agentic systems, residual risk must account for action sequences:

- **Chain risk** — individually low-risk actions can combine to high impact. Example: read a document (low) → extract an email address (low) → send an email (medium alone, but high as a sequence triggered by an injected instruction).
- **Blast radius over time** — a continuously-operating agent accumulates access; re-evaluate residual risk as its context and action history grow.
- **Confidence intervals** — guardrail effectiveness is probabilistic, not deterministic. A guardrail blocking 95% of injection attempts leaves a 5% residual, which must be stated explicitly in the risk-acceptance documentation.

![Chain risk: three individually low-risk agent actions — read a document, extract an email address, send an email — combine into a high-impact sequence when triggered by an injected instruction, showing blast radius is a property of the full action sequence, not any single step](diagrams/chain-risk-escalation.svg)

##### 7.4 Anti-Patterns

- **Guardrails as a single layer** — implementing only input filtering and treating it as sufficient. An adversary who controls any data the agent reads can bypass input-only guardrails via indirect injection.
- **Blocklist-based scope constraints** — defining what the agent cannot do rather than what it can. Blocklists are always incomplete; allowlists are enforceable.
- **Deterministic residual risk claims** — stating "this guardrail eliminates prompt injection risk" without a confidence interval. No guardrail eliminates a risk; all guardrails reduce it probabilistically.

#### List of Sources

- [12] - AI-Powered Applications Development Course 7. AI Guardrails — [videoportal.epam.com](https://videoportal.epam.com/video/V7rEAW6J)
- [38] - NVIDIA NeMo Guardrails — [github.com](https://github.com/NVIDIA-NeMo/Guardrails)

---

### Autonomous Security Agents (E1)

#### Introduction

Autonomous security agents — agents that scan, triage, and respond with minimal human involvement — are both a capability multiplier and a new attack surface. An agent that can query logs, correlate events, and open tickets can, if compromised, suppress alerts, modify audit trails, or escalate its own permissions. Designing one needs the same threat modeling as any agentic system plus constraints specific to security-critical work: human ownership of all consequential decisions, immutable audit trails, and strict limits on what the agent can modify.

#### Key Content

> **L2 method of work:** AI assists triage — drafting ticket summaries, correlating alert patterns, suggesting investigation steps — but the specialist keeps full control of all write actions (closing alerts, marking incidents, updating policies). The agent's scope is read-only on security tools; every write needs human confirmation. Safety-case documentation is human-readable and reviewed by a senior security engineer before production.

> **L3 method of work:** Autonomous security agents run with formally defined, version-controlled scope allowlists: the agent may create tickets and add comments autonomously; every other write needs human approval. Safety cases are living documents, auto-updated when the agent's scope or model version changes. Kill-switch procedures are tested quarterly with results logged to an immutable audit trail. The specialist reviews the safety-case diff on each scope change rather than rewriting it.

> 📎 EPAM context: an autonomous security agent is a Tier 3 system under EPAM AI/Run™ — it cannot ship without a governance charter, a named kill-switch owner, and an entry in the AI system register.

##### 8.1 Architecture Principles for Security Agents

Five non-negotiable constraints for any autonomous security agent:

1. **Read-before-write asymmetry** — the agent may read broadly (logs, tickets, alerts) but write only narrowly (create tickets, add comments). No autonomous modification of security controls, audit logs, or access policies.
2. **Human ownership of all sign-offs** — the agent recommends; a named human decides. Incident classification, risk acceptance, and policy changes are human-owned decisions. The agent may not make them autonomously.
3. **Immutable audit trail** — every action the agent takes is logged to an append-only store. The agent may not modify or delete its own logs.
4. **Out-of-band kill-switch** — the agent's kill-switch does not route through the agent itself or its tool chain.
5. **Explicit scope definition** — the agent's permitted tools and actions are defined as a positive allowlist, reviewed by a human, and version-controlled.

##### 8.2 Scoping an Autonomous Security Agent

Before building or deploying an autonomous security agent, define:

- **What it monitors** — specific data sources (log streams, alert queues, ticket systems). Not "everything."
- **What it can create** — specific artifact types it may produce autonomously (draft tickets, summary reports). Not "any artifact."
- **What it must escalate** — the threshold above which it must stop and ask a human. Defined as specific conditions, not vague guidance.
- **Who it reports to** — a named human owner with authority to act on escalations.
- **How it is tested** — a defined test cadence (red-team quarterly, regression on every model update).

##### 8.3 Safety Cases

A safety case is a structured argument that a system is safe enough for its intended use. For autonomous security agents, a safety case must address:

- **Failure modes** — what happens when the agent is wrong? Can it take an action that cannot be reversed?
- **Adversarial scenarios** — what happens if an attacker controls data the agent reads? Can prompt injection cause the agent to suppress an alert or escalate its own permissions?
- **Degraded operation** — what happens if a dependency (log stream, LLM API) is unavailable? Does the agent fail safe (stop) or fail open (continue without full context)?

##### 8.4 Anti-Patterns

- **Autonomous security response** — an agent that can automatically quarantine hosts, revoke credentials, or block IPs without human approval. The blast radius of a wrong decision is too high.
- **Agent with write access to audit logs** — an agent that can modify the same logs it is supposed to be analyzing. Compromising the agent compromises the audit trail.
- **Missing safety case** — deploying an autonomous security agent without a documented argument for why it is safe. "It works in testing" is not a safety case.

#### List of Sources

- [63] - CAI: Cybersecurity AI Framework — [github.com](https://github.com/aliasrobotics/cai)

---

### AI Governance Building Blocks (E2)

#### Introduction

Governance is the structures and processes that keep AI systems accountable. Without it, AI use is ad-hoc — teams independently pick which models to use, what data to expose, how much autonomy to grant, with no organizational visibility and no accountability path when something goes wrong. The governance building blocks are a minimum viable set that gives an organization visibility and control without becoming a bureaucratic barrier to delivery.

#### Key Content

> **L2 method of work:** Maintain the AI system register by hand, updating it at each sprint review when a system changes. AI drafts register entries from architecture descriptions and existing threat models; the specialist validates each field and flags any entry where the autonomy tier looks understated. Teams fill in governance-charter templates; the specialist reviews and approves them before production.

> **L3 method of work:** The AI system register is maintained automatically — populated from deployment pipelines as systems deploy or update, and refreshed when model versions, tools, or HITL thresholds change. The specialist is alerted on each register change, reviews the diff, and approves or rejects it. The governance charter auto-updates from the K 9.D.1–K 9.D.6 artifacts; the specialist signs the final version.

##### 9.1 The AI System Register

A register is a centralized inventory of all AI systems in production or active development. Minimum fields per entry:

| Field | Purpose |
|-------|---------|
| System name and description | Identification |
| Owner (named person, not role) | Accountability |
| Autonomy tier (1–3) | Risk classification |
| Data classification | Sensitivity |
| Models and versions in use | Supply-chain visibility |
| MCP tools / external APIs | Tool surface |
| Last security review date | Compliance tracking |
| Kill-switch location and owner | Operational safety |

The register is a living document. It must be updated when a system changes (new model, new tool, new data source, new autonomy level).

##### 9.2 Autonomy Tiers

Three autonomy tiers classify a system by the level of human oversight it requires. Deciding which tier a system belongs to is a human responsibility — you cannot delegate this categorization to an AI.

| Tier | Description | Required controls |
|------|-------------|-------------------|
| **Tier 1 — Assisted** | The AI produces outputs, but a human reviews and executes all actions. | Standard secure-coding practices; no additional governance required. |
| **Tier 2 — Augmented** | The AI produces outputs and recommends decisions, but a human must approve any consequential actions before execution. | Threat model, formal risk acceptance, and comprehensive audit logging. |
| **Tier 3 — Agentic** | The AI takes actions autonomously within a defined scope. | Full governance suite: threat model, policy-as-code validation, eval rubrics, a formal governance charter, and a tested, out-of-band kill-switch. |

The autonomy tier is the direct driver of your governance requirements. Attempting to under-classify a Tier 3 agentic system as Tier 2 to bypass compliance checks is a critical failure.

![The three AI autonomy tiers as an escalating ladder — Tier 1 Assisted (human executes every action; standard secure-coding), Tier 2 Augmented (human approves consequential actions; threat model, risk acceptance, audit logging), and Tier 3 Agentic (AI acts autonomously in scope; full governance suite, charter, and tested out-of-band kill-switch) — each step up the ladder carrying stricter governance, with under-classification flagged as a critical failure](diagrams/autonomy-tiers.svg)

##### 9.3 Framework Alignment

When aligning your AI system with external standards and legal regimes, you must treat compliance as a baseline rather than the ceiling. Here are the primary frameworks you need to align with:

| Framework | Relevance | Key requirements |
|-----------|-----------|-----------------|
| **SOC 2** | Client engagements with US enterprises. | Access controls, audit logging, and incident response procedures. |
| **ISO 27001** | General enterprise security baseline. | Maintaining the risk register, asset management, and supplier security vetting. |
| **GDPR** | Any system processing EU personal data. | Data minimization, user consent, right to erasure, and executing a Data Processing Agreement (DPA) with model providers. |
| **EU AI Act (Regulation 2024/1689)** | AI systems deployed in the EU. | Risk tier classification, conformity assessments, and transparency obligations. Applies in phases: prohibitions in Feb 2025, GPAI obligations in Aug 2025. The high-risk obligations (originally 2 August 2026) were delayed by the Digital Omnibus political agreement of 6 May 2026 — stand-alone Annex III systems to 2 December 2027, AI embedded in regulated products (Annex I) to 2 August 2028. |
| **NIST AI RMF 1.0 & GenAI Profile (NIST.AI.600-1)** | The operational spine for risk management. | Structured around four core functions: *Govern* (roles, policies, accountability), *Map* (context, intended use, affected groups), *Measure* (eval sets, drift metrics), and *Manage* (mitigations, decommissioning). |
| **ISO/IEC 42001:2023** | International standard for AI management systems. | Establishing systemic AI policies, risk assessments, and continuous improvement loops. Use NIST as the method and ISO as the structure. |
| **Singapore IMDA Model AI Governance Framework for Agentic AI (22 January 2026)** | Voluntary governance framework specifically for agentic systems. | Focuses on bounding risk upfront, meaningful human accountability, technical safeguards, and agent identity management — every agent tied to an accountable human owner or department. |

##### 9.4 Anti-Patterns

* **Register as a one-time audit artifact:** Creating the system register for a compliance review and then letting it gather dust. An out-of-date register creates a false sense of security.
* **Autonomy tier assigned too low:** Purposely classifying a Tier 3 system as Tier 2 to dodge governance overhead. The classification must reflect the actual runtime autonomy, not your desired paperwork level.
* **Framework compliance as a substitute for security:** Believing that a SOC 2 Type II certification means your AI system is secure. The criteria these frameworks audit predate production LLM systems and do not cover prompt injection or supply-chain poisoning. You must map to compliance, then add AI-specific controls on top.

#### List of Sources

- [21] - OWASP AI Maturity Assessment — [github.com](https://github.com/OWASP/www-project-ai-maturity-assessment)
- [61] - AWS Generative AI Scoping Matrix — [aws.amazon.com](https://aws.amazon.com/ai/security/generative-ai-scoping-matrix/)

---

### AI Security Champion Model (E3)

#### Introduction

Technical controls are necessary but not sufficient at scale. A team that does not understand why security matters routes around controls, skips reviews, and makes risk decisions blind. The AI Security Champion model builds security capability inside delivery teams without turning every engineer into a specialist. A Champion is a bridge — enough Security knowledge to know when to escalate, enough delivery credibility to be heard, and enough organizational support to act.

#### Key Content

> **L2 method of work:** Champions use AI to review intake forms before submission — each field complete, the data classification matching the feature, the HITL thresholds sensible for the blast radius. AI drafts the first-pass risk assessment; the Champion validates and signs it. Champions escalate ~20% of intakes to the central Security function and handle the rest directly with shared templates.

> **L3 method of work:** Champions run automated security gates — intake-form validation, threat-model review prompts, eval-rubric runs — that fire when an AI feature hits certain pipeline stages. The Champion reviews gate outputs and approves or escalates rather than generating assessments from scratch. Effectiveness is tracked through the four metrics in §10.3 — intake rate, time-to-decision, escalation accuracy, charter coverage — which the Security function reviews quarterly.

> 📎 EPAM context: the Champion model is the staffing pattern behind the EPAM AI Maturity Program — the AI Champion is one of the five dimensions the AI Maturity Matrix scores a team on, alongside AI Capabilities, Reusability, Performance Tracking, and Daily Active Use.

##### 10.1 The Champion Role

An AI Security Champion is not a Security specialist. They are a delivery team member (engineer, DM, QA lead) who:

- Completes the Deep track of the AI SDLC Security section (or equivalent)
- Acts as the first point of contact for security questions within their team
- Reviews intake forms and risk-acceptance notes before submission to Security
- Flags security-relevant decisions in design reviews before they are locked
- Escalates to the Security function when something exceeds their competence

The Champion reduces load on the central Security function by handling triage and filtering — only escalating issues that genuinely require specialist input.

##### 10.2 Driving a Team from L1 to L3

The Champion's role changes at each maturity level:

| Maturity | Champion's primary activity | Key artifact |
|----------|-----------------------------|-------------|
| **L1 → L2** | Introducing intake forms and threat model templates; building the habit of involving Security early | Security Intake Form |
| **L2 → L2.5** | Establishing eval rubrics and guardrail prompts as shared reusable assets; connecting security review to CI | Eval Rubric + Guardrail Context Pack |
| **L2.5 → L3** | Moving from reactive controls to proactive governance: maintaining the AI system register, ownership of the governance charter | AI Governance Charter |

The transition from L2 to L3 is the hardest. It requires the team to accept that security is a continuous process, not a pre-release gate — a cultural shift that the Champion must model.

![Security maturity ladder from L1 through L2 and the L2.5 bridge to L3, across threat model, controls, governance, risk tracking, and security ownership](diagrams/security-maturity-levels.svg)

##### 10.3 Metrics for Champion Effectiveness

A Champion program without measurement cannot improve. Four metrics:

- **Intake form submission rate** — percentage of new AI features that go through the intake process before implementation starts. Target: 100% at L2+.
- **Time-to-decision on intake** — median time from intake submission to Security decision. Tracks whether the process creates bottlenecks.
- **Escalation accuracy** — percentage of Champion escalations that result in a genuine Security finding (vs. false alarms). Tracks Champion competence over time.
- **Governance charter coverage** — percentage of Tier 2+ AI systems in production that have a current governance charter. Target: 100% at L3.

![Four Security Champion effectiveness metrics as stat cards — intake-form submission rate (target 100% at L2+), median time-to-decision on intake (lower is better), escalation accuracy (higher is better), and governance-charter coverage (target 100% at L3)](diagrams/champion-metrics-stats.svg)

##### 10.4 Anti-Patterns

- **Champion as security police** — a Champion who blocks delivery rather than enabling it will be sidelined by the team. The Champion's authority comes from being helpful, not from being an obstacle.
- **Champion without organizational support** — a team member nominated as Champion but given no time allocation, no escalation path, and no training. A Champion in name only provides false assurance.
- **Single Champion per organization** — one Champion covering ten teams cannot do the role effectively. The model requires a Champions network: at least one per team, with a coordination mechanism across teams.

---

## Anti-Patterns in AI Security Work

### Introduction

Specialist-level anti-patterns are harder to spot than the Wide theory's four because they look like defensible professional decisions. A specialist who accepts a threat model without a named sign-off isn't careless — they're trying to move the team forward before the sprint ends. A Champion who handles reviews alone isn't hoarding — they're shielding the team from process overhead. Reasonable shortcuts in context, repeated until they become the default.

And the consequences compound faster. A single-layer guardrail design accepted under deadline pressure in K 9.D.5 becomes the baseline for every agent the team ships that year. A charter that meets Tier 2 requirements on a Tier 3 system creates regulatory exposure that cannot be fixed retroactively once the EU AI Act obligation date passes.

The ten patterns below cover the failure modes most commonly observed in AI security specialist work in 2025–2026.

### Specialist-Level Anti-Patterns

**1. Policy-without-code.**

*Wrongdoing:* AI security policies live in governance documents, wiki pages, and design-review templates — none expressed as code or enforced in CI.

*Cost:* A policy that cannot fail a build is not a control. When an engineer adds an unapproved model or widens an agent's tool scope, the document does not stop them; the violation surfaces at audit time, six months later.

*Done right:* Translate every enforceable policy into code (OPA rule, CI lint check, IAM policy) before treating it as a control. Documents describe intent; code enforces it.

---

**2. Guardrails without adversarial testing.**

*Wrongdoing:* The team ships guardrail prompts and an input classifier, labels them "prompt injection protection," and moves on — with no adversarial test suite run against the deployed guardrails.

*Cost:* Robust Intelligence (now Cisco) researchers dropped Meta's Prompt-Guard-86M injection classifier from 100% to 0.2% detection accuracy (Jul 2024) using only character spacing and punctuation changes. A guardrail never tested against real attack patterns is a hypothesis, not a control.

*Done right:* Every guardrail layer needs an adversarial test suite (Garak probes, Promptfoo redteam cases, PyRIT runs) running in CI on every model-config change. The test results are the evidence, not the guardrail implementation.

---

**3. Threat model accepted without sign-off.**

*Wrongdoing:* The threat model exists, is reviewed informally in a design meeting, and is treated as complete — with no named Security Lead and Engineering Lead sign-off on it.

*Cost:* A threat model without a named sign-off is not a governance artifact and cannot gate a production deploy. When an incident hits, the team cannot show the threat was identified and mitigated — there is no accountable record.

*Done right:* Every threat model for a Tier 2 or Tier 3 system needs a named sign-off from at least a Security Lead and an Engineering Lead, with a date. Unsigned threat models block the K 9.D.6 approval gate.

---

**4. Supply-chain components without provenance.**

*Wrongdoing:* The team adds an MCP tool or fine-tunes on a dataset without documenting the tool's source, the dataset's license, or either's PII scan results — because "it's well-known" or "it was easiest."

*Cost:* The 2024–2026 AI litigation landscape (Bartz v. Anthropic, Getty v. Stability AI, NYT v. OpenAI) established that "well-known" is not a defense, and provenance gaps cannot be fixed retroactively once a copyright or PII claim is filed.

*Done right:* Before adding any AI component — model, dataset, MCP tool, agent framework — record its source, license, PII scan results, and approval date in the supply-chain register. Treat it as third-party software, not a free resource.

---

**5. Agent without a kill-switch.**

*Wrongdoing:* A Tier 3 agent ships to production with no documented kill-switch — on the assumption "if something goes wrong, we'll stop the deployment."

*Cost:* The Replit/SaaStr database deletion (July 2025) happened because the development agent had write access to production and no documented stop procedure. "Stop the deployment" is not a kill-switch — it needs knowing which deployment, who has access, and the recovery procedure. At 03:00 on a Sunday, that information is not available.

*Done right:* Every Tier 3 agent needs a documented kill-switch before production: a specific mechanism, a named owner, out-of-band operation, and a tested recovery procedure. The charter's kill-switch entry matches the one in K 9.D.1.

---

**6. Risk acceptance without expiry.**

*Wrongdoing:* The team accepts residual risk on a threat, documents it with a named owner, and moves on — with no expiry date and no re-evaluation triggers.

*Cost:* Risk acceptances without expiry dates accumulate silently. A risk accepted at model version X no longer reflects the risk after a major update, but without an expiry trigger no one re-evaluates. ISO/IEC 27005:2022 expects accepted risks to be monitored and formally re-reviewed (at least annually); GRC platforms operationalize this as an expiry — ServiceNow GRC's "Accept End Date" re-opens the assessment when it passes.

*Done right:* Every residual-risk acceptance needs an expiry date (≤ 12 months; the Wide contract tightens this to 30 days for High-severity risks) and at least two re-evaluation triggers — one technical (model version change, new tool added) and one business (scope expansion, new regulatory requirement).

---

**7. Champion without organizational support.**

*Wrongdoing:* A team member is named AI Security Champion but gets no time allocation, no training budget, no escalation path, and no recognition in performance reviews.

*Cost:* A Champion with no organizational support handles security questions in their own time, with their own expertise, with no feedback loop. Their knowledge does not improve, the team's posture does not improve, and when they leave the role disappears.

*Done right:* The Champion role needs at minimum a 10% time allocation, a defined escalation path to the central Security function, access to this module's Deep track, and quarterly review of the four effectiveness metrics from §10.3.

---

**8. Compliance as a substitute for security.**

*Wrongdoing:* The team earns SOC 2 Type II certification and treats the milestone as evidence the AI system is secure — abbreviating reviews for new AI features because "we're already SOC 2 compliant."

*Cost:* The Trust Services Criteria (2017; points of focus revised 2022) predate production LLM systems. A SOC 2 audit samples the controls they define — security, availability, processing integrity, confidentiality, privacy — none covering prompt injection, agentic scope escalation, or model supply-chain integrity. Certification does not imply AI security.

*Done right:* Compliance frameworks set the minimum bar for a subset of controls; AI-specific risks need controls beyond any current framework. Map to SOC 2 / ISO 27001 / EU AI Act, then add the AI-specific controls on top.

---

**9. HITL fatigue design.**

*Wrongdoing:* A Tier 3 agent has broad autonomous action and a single HITL gate that fires many times a day on individually low-stakes decisions. Reviewers approve without reading, because the volume makes careful review impossible.

*Cost:* A gate that fires too often trains reviewers to approve without reading. The reviewer who rubber-stamps 50 low-stakes approvals a day will rubber-stamp the one high-stakes approval that matters — the social-engineering path to HITL bypass, no technical attack required.

*Done right:* Fire HITL gates only at irreversible or high-impact actions, behind a specific threshold (budget delta > $X, headcount change > N, schedule shift > T weeks). Below it, the agent acts autonomously with full logging; above it, the gate fires — rarely enough that reviewers read what they approve.

---

**10. Single-layer defense for agentic systems.**

*Wrongdoing:* A Tier 3 agent's security design is all input filtering — a prompt-injection classifier at the user-input boundary — treated as the primary defense, with no context, action, or output guardrails and no monitoring.

*Cost:* Indirect prompt injection (EchoLeak; ConfusedPilot — UT Austin / Symmetry Systems, DEF CON 2024) bypasses input-only defenses entirely: the injection rides in on retrieved content the input classifier never saw. A single-layer defense covering one injection vector gives no protection against the vector behind the first known zero-click attack on an AI agent (EchoLeak, CVSS 9.3).

*Done right:* Design guardrails at all four layers — input, context, action, output — with blast-radius-proportional coverage. The input classifier is the first line, context guardrails on retrieved content the second, action scope constraints the third, output validation the fourth. All four are required for a Tier 3 agent.

---

![Deep Security recap card: the mental model — at L3, security is a system you engineer (agents, evals, and policies running continuously), not a document you write per feature — above the six key messages on the AI-feature threat class, which layer determines which control, STRIDE enumerates while a human accepts, policy-as-code plus provenance, blast radius as a property of the action sequence, and governance as the precondition for autonomy](diagrams/deep-security-recap.svg)
