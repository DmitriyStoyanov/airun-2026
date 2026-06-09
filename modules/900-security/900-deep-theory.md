# Theory: Deep (~195 min)

*For Security specialists — progressive skill-building from Intermediate to Expert tier.*

---

### 1.2 — Deep Theory

This Deep Theory is for the security owner on an AI delivery team. It takes the Wide threat-model-to-evidence loop and rebuilds it at specialist depth: the threat class a model adds to any feature, the AI Factory threat surface, AI-augmented STRIDE, layered controls, policy-as-code and security evals, supply-chain security, agentic guardrails, autonomous security agents, governance building blocks, and the Security Champion model. Sections I1–I4, A1–A3, E1–E3 below are the body; this frame says how they progress and what stays human.

#### Why This Matters for You

At L3 the security work is no longer a document a person writes per feature — it is a set of agents, evals, and policies that run continuously. As the security owner you specify those systems, set their guardrails, and accept the residual risk. This theory gives you the depth to do that for a Tier 3 agentic system without missing a layer.

#### Goal

After this Deep Theory you can name the threat class a model adds to a feature, decompose the AI Factory threat surface, run AI-augmented STRIDE, design a layered control stack with policy-as-code evals in CI, engineer guardrails for an agentic system, quantify residual risk, and assemble the governance charter that gates a production AI system.

#### Time

~195 min.

#### Audience

Security engineers, security champions, DevSecOps engineers, security architects, AI governance leads, and GRC analysts owning AI security on a delivery team.

#### Prerequisites

The Wide Theory (Blocks 1–7) and the Wide kata chain. Working familiarity with STRIDE, the OWASP LLM Top 10, and CI pipelines.

#### Structure (Intermediate → Advanced → Expert)

The ten sections climb three tiers. Each tier opens with what is new at that level.

##### Intermediate — name the threat class, map the surface and the controls (I1–I4)

What is new: you start from the threat class a model adds to any feature (I1), then stop treating the AI feature as one box. You decompose it into a seven-layer threat surface (I2), run STRIDE against each layer with AI acceleration (I3), and design a layered control stack with explicit UX and cost trade-offs (I4). This is the execution layer — the patterns a specialist needs first when working with AI on threat-modeling tasks.

##### Advanced — make the controls run themselves (A1–A3)

What is new: controls move from prose to code. You translate policy into policy-as-code and wire security eval rubrics into CI (A1), secure the AI supply chain across models, datasets, prompts, agents, and MCP tools (A2), and engineer guardrails for agentic systems while quantifying residual risk over a multi-step blast radius (A3). This is the reusable-workflow layer — artefact-driven delivery that does not depend on a human running each check.

##### Expert — govern autonomy at production scale (E1–E3)

What is new: you own systems that act without per-step human approval. You architect, scope, and oversee autonomous security agents (E1), stand up the governance building blocks — register, autonomy tiers, owners, framework alignment (E2) — and drive a team from L1 to L3 through the Security Champion model (E3). This is the production-grade layer: reliability, governance, evaluation, and accountability.

#### Anti-Patterns at Depth

See the consolidated "Anti-Patterns in AI Security Work" section at the end of this file; each D-section also closes with its own layer-specific anti-patterns. The recurring specialist failure is applying a control to the wrong layer of the threat surface.

#### Human-Owned Decisions (non-negotiable)

- **Autonomy-tier classification** — a human classifies the system's tier; under-classifying to dodge governance is a failure, not a design choice.
- **Residual-risk acceptance** — a named individual accepts residual risk with an expiry date; AI cannot sign off.
- **Kill-switch ownership** — the person who can stop the agent must be named before it ships.
- **EU AI Act classification** — a legal determination AI may assist but not make.

(Full discussion in E1–E2 and the index's Human-Owned Decisions section.)

#### Real Delivery Examples to Reference

- The StarAssist v2 governance pack the Deep katas produce (`artefacts/900-deep/`) — decomposition, DFD, STRIDE, scored register, eval rubric, guardrail context pack, and charter.
- EPAM AI Run governance charter template and AI system register entry (`900-materials-links.md`).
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

Everything in the Wide path — DFD, trust boundaries, STRIDE, scoring, controls, evidence — applies unchanged to a system with a model in it. What a model adds is a threat class classical AppSec does not cover, and it is the reason the rest of this Deep track exists. Three properties separate an AI feature from a traditional feature of the same scope: its input is natural language, the content it retrieves becomes instructions, and the agent built on it can take irreversible actions without a human approving each step. A specialist who treats an AI feature as "a web service with a model attached" models the wrong boundaries and ships the wrong controls. This section names the threat class; I2–E3 build the surface, the controls, and the governance that contain it.

#### Key Content

> **L2 method of work:** L2 specialists run each AI feature through a fixed checklist — which of the three properties are present, which OWASP LLM Top 10 categories apply, which legs of the lethal trifecta are live — and attach the answers to the feature's intake. AI tools draft the first-pass classification from the architecture description; the specialist confirms each call before the threat model opens.

> **L3 method of work:** L3 teams gate on the trifecta automatically: feature intake parses the architecture and infrastructure-as-code, flags every feature where all three trifecta legs are active, and routes those to the full agentic-governance track (E1–E2) before they reach staging. The specialist reviews the flagged set; the gate, not a person, catches the feature no one remembered to classify.

> 📎 EPAM context: on EPAM engagements the OWASP LLM Top 10 and the Agentic Top 10 are the taxonomies the AI/Run™ intake classifies a feature against; a feature with two or more trifecta legs active is a row the intake expects a named control owner for before it ships.
> `leap.epam.com/sp/ai-maturity-program/framework`

##### 1.1 Three Properties That Make AI Features Distinct

A model widens the attack surface of a feature in three ways no schema-validated form does:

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
- **Accountability.** When the AI causes harm, who is responsible? The EU AI Act places legal accountability on the deploying organization, not the model provider (the governance mapping is E2).
- **Privacy.** Is personal data processed only for the declared purpose, for the minimum necessary duration?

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

The AI Factory is not a single system — it is a pipeline of components, each with its own trust boundary and attack surface. Classical AppSec maps threats to application layers (network, application, data). AI systems require an expanded map: the model itself, the prompt layer, the context window, the agent orchestrator, the tool call interface, the data pipeline, and the human-in-the-loop boundary. Understanding which component is the target of a given attack determines which control is effective. A security specialist who cannot decompose the AI Factory threat surface will apply the wrong controls to the wrong layer.

#### Key Content

> **L2 method of work:** L2 security specialists maintain a seven-layer threat surface checklist derived from the table below. For each new AI feature, they walk through the checklist with the engineering lead, identifying which layers are present and which known attacks apply. AI tools draft the first-pass threat surface mapping from the architecture description; the specialist validates layer assignments and primary threats against the actual system design before the threat model is accepted.

> **L3 method of work:** L3 teams run automated threat surface scanning as part of the feature intake process. An agent ingests the architecture spec and infrastructure-as-code, maps each component to the seven-layer model, identifies which OWASP LLM Top 10 categories apply to each layer, and flags layers with no mitigation owner. Policy-as-code enforces that every Tier 3 agent has a documented HITL boundary with a named owner before it reaches staging.

> 📎 EPAM context: the seven-layer surface maps onto the EPAM AI Run intake — every layer a feature contains is a row the intake form expects a named control owner for before the system reaches production.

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

##### 2.4 Anti-Patterns

- **Treating the model as a trusted component** — applying controls only at the perimeter and assuming the model's output can be acted on directly. The model is an untrusted component; its outputs must be validated before triggering actions.
- **Single-layer defense** — implementing prompt injection filtering at input and nothing else, assuming that one control is sufficient. Defense in depth requires controls at every trust boundary the attack can cross.
- **Missing the HITL attack surface** — designing elaborate technical controls but leaving the human approval step unprotected. An attacker who can flood a reviewer with low-risk approvals eventually gets a high-risk action rubber-stamped.

#### List of Sources

- [24] - OWASP Top 10 for Agentic Applications 2026 — [genai.owasp.org](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

---

### AI-Augmented Threat Modeling with STRIDE (I3)

#### Introduction

Threat modeling is the practice of systematically identifying what can go wrong in a system before it goes wrong. STRIDE is the most widely used taxonomy: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege. Applied to AI systems, STRIDE reveals attack categories that classical modeling misses — particularly around the model's dual role as both a processor and an actor. AI-augmented threat modeling means using AI tools to accelerate the threat identification process while retaining human judgment for prioritization and acceptance decisions.

#### Key Content

> **L2 method of work:** L2 security specialists use shared STRIDE template libraries — pre-populated STRIDE-per-Element tables for common AI system patterns (RAG chatbot, coding agent, batch pipeline) — that any team can adapt. AI tools generate the first-pass threat enumeration from a DFD description; the specialist reviews the output for coverage gaps, adds domain-specific threats the AI missed, and validates the STRIDE category assignments before the threat model is accepted. Risk acceptance decisions always go to a named human owner.

> **L3 method of work:** L3 teams automate STRIDE enumeration from architecture specifications. When a DFD is committed to the repo, an agent runs STRIDE-per-Element automatically, generates scored threat entries, and opens a review PR. The security specialist reviews the diff, approves or rejects each threat entry, and signs off on the completed threat model. AI never makes acceptance decisions; human sign-off is enforced by the CI gate.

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
4. **Score each threat** — Likelihood × Impact.
5. **Identify mitigations** — map each threat to a control. Note which threats have no mitigation (residual risk).
6. **Document and sign off** — produce the threat model with threat → mitigation → residual risk → owner.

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

#### List of Sources

- [66] - From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI — [videoportal.epam.com](https://videoportal.epam.com/video/L7xklneJ)
- [67] - Using GenAI for Threat Modeling: A Practical Exercise Lessons Learnt — [videoportal.epam.com](https://videoportal.epam.com/video/V7gZDxpJ)
- [68] - Threat Modelling at Scale: Breaking Down Cloud Complexity — [videoportal.epam.com](https://videoportal.epam.com/video/VYjO51dJ)
- [71] - STRIDE GPT: AI-Powered Threat Modeling Tool — [github.com](https://github.com/mrwadams/stride-gpt)

---

### Layered Controls for AI Systems (I4)

#### Introduction

No single control is sufficient to secure an AI system. Defense in depth requires controls at every layer of the threat surface: input validation, output filtering, tool access controls, monitoring, incident response, and human oversight. Each control has a cost — in latency, engineering effort, UX friction, and operational overhead. A security specialist must be able to design a control stack that provides adequate coverage within the system's real constraints, not an ideal stack that exists only on paper.

#### Key Content

> **L2 method of work:** L2 security specialists maintain shared control-stack templates for common AI architectures. For each new feature, they walk through the template with the engineering team, selecting controls appropriate to the blast radius and adjusting for latency constraints. AI tools help draft the control stack from threat register entries; the specialist validates control-class assignments (preventive/detective/responsive) and verifies that each control closes at least one lethal-trifecta leg before the design is accepted.

> **L3 method of work:** L3 teams deploy controls as code — guardrail prompts, IAM policies, rate-limit configs, and kill-switch procedures all version-controlled alongside application code. Control stack changes are automatically verified against a test suite before deployment. Kill-switch procedures are tested on a quarterly schedule with results logged. The security specialist's role is to define the acceptance criteria and review the CI test results, not to manually verify each control.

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

##### 4.2 UX and Cost Trade-offs

Every control imposes a cost. A control stack that cannot be maintained or that generates too much friction will be disabled or bypassed. Key trade-offs:

- **Latency vs. coverage:** adding a classifier at every trust boundary adds latency. For real-time chat, latency above 3–5 seconds degrades UX significantly. Controls must be prioritized by blast radius, not applied uniformly.
- **False positive rate vs. security:** aggressive input filters block attacks but also block legitimate inputs. A filter that blocks 5% of legitimate user messages is a product defect as well as a security control.
- **Human approval gates vs. autonomy value:** adding HITL to every consequential action eliminates the productivity value of the agentic system. Gates should be placed only at actions with irreversible or high-impact consequences.
- **Logging granularity vs. cost:** comprehensive audit logs are expensive. Log the minimum required for forensic reconstruction of an incident: who, what action, what tool call, what data was accessed, what the model output was.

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

Security policies stated in documents are aspirational. Security policies expressed as code are enforceable. Policy-as-code translates governance decisions — which models are approved, which data sources are permitted, what outputs are acceptable — into machine-readable rules that run in CI pipelines. Security eval rubrics extend this principle to model behavior: instead of manually reviewing model outputs for safety, define evaluation criteria that run automatically on every change. Together, policy-as-code and automated evals turn security from a gate into a continuous feedback loop.

#### Key Content

> **L2 method of work:** L2 security specialists draft policy documents and eval rubrics in human-readable form, then work with engineering to translate them into code (OPA rules, CI steps). AI tools help generate the first draft of eval criteria from threat-model entries; the specialist validates that each criterion is observable, specific, and linked to a named threat. The rubric is reviewed manually before each production deployment; CI integration is present for model config changes but not yet for all artifact changes.

> **L3 method of work:** L3 teams automate policy validation and eval execution end-to-end. Every PR touching model config, system prompts, guardrail prompts, or tool definitions triggers the full eval suite. Policy-as-code checks run on every commit. If the eval pipeline fails (infrastructure error, model API unavailable), the deployment is blocked by default — fail closed, not fail open. The security specialist maintains the eval criteria and acceptance thresholds; they do not run the evals manually.

> 📎 EPAM context: the approved-model and approved-tool lists this policy-as-code enforces are the lists the EPAM AI Run framework publishes — a CI policy check that drifts from the AI Run list is the defect, not the list.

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

Every AI system depends on components it did not build: foundation models, training datasets, prompt libraries, agent frameworks, MCP servers, plugins. Each dependency is a supply-chain entry point. A compromised model, a poisoned dataset, or a malicious MCP tool can undermine all security controls built on top of them. Supply-chain security for AI systems requires provenance tracking (where did this component come from?), integrity verification (has it been tampered with?), and ongoing monitoring (has something changed since it was approved?).

#### Key Content

> **L2 method of work:** L2 security specialists maintain a component inventory for each AI system — model versions, dataset sources, MCP tools, agent frameworks — updated manually each sprint. SBOM generation is automated at build time using Syft or CycloneDX; the specialist reviews the SBOM diff on each release for new components or version changes. AI tools help draft dataset provenance summaries from source metadata; the specialist validates usage rights and PII scan results before the component is approved for production.

> **L3 method of work:** L3 teams automate provenance verification at deploy time. Every model artifact is signed with Sigstore cosign; the signature is verified in the deployment pipeline before the model is loaded. SBOM generation runs on every build; Grype scans the SBOM against CISA KEV and EPSS data automatically. Any component version change triggers an automatic re-evaluation of the affected threat model entries. The security specialist reviews flagged changes; they do not manually track component versions.

> 📎 EPAM context: the approved-model, approved-dataset, and approved-tool registry this provenance tracking checks against is the EPAM AI Run intake list — a foundation model, agent framework, or MCP tool not registered there is an unapproved component, regardless of how it was scanned.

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

- **Model licensing** — some models have usage restrictions (commercial use, output attribution, prohibited use cases). Violation exposes EPAM to legal liability.
- **Dataset usage rights** — datasets used for fine-tuning may have restrictions on commercial use or derivative works. Document rights before training.
- **IP provenance** — model outputs trained on copyrighted content may carry copyright risk. Understand the model provider's position on output IP.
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

Guardrails are controls that constrain agent behavior at runtime: what the agent can say, what tools it can call, and under what conditions it must stop and ask for human input. Engineering guardrails for agentic systems is harder than for single-turn models because agents operate across multiple steps, accumulate context, and can take sequences of actions with compounding effects. Risk quantification for agentic systems — measuring the residual risk after guardrails are applied — requires a different approach than classical risk scoring because the blast radius of an agent action depends on the full sequence, not only the individual step.

#### Key Content

> **L2 method of work:** L2 security specialists maintain shared guardrail templates for common agent patterns — input classifier configs, context sanitization rules, action scope allowlists — that engineering teams adapt for each feature. AI tools help generate the first-draft guardrail prompt from threat register entries; the specialist validates that each guardrail layer covers the correct threat and tests it against at least two known injection patterns before approval. Residual risk estimates are calculated manually using the chain-risk framework from §7.3.

> **L3 method of work:** L3 teams deploy guardrails as code alongside the application. Guardrail prompts, action allowlists, and escalation thresholds are all version-controlled; changes trigger the security eval suite (K 9.D.4–K 9.D.5) automatically. Residual risk quantification is automated: after each eval run, the pipeline calculates the observed false-negative rate for each guardrail layer and updates the residual risk estimate in the governance register. The security specialist reviews trend data and adjusts thresholds; they do not recalculate by hand.

> 📎 EPAM context: where a feature is built on EPAM DIAL, the input and output guardrail layers run at the gateway, so the team inherits those two rails; the context and action guardrails — the ones that gate retrieval and tool calls — remain the team's to build, and the allowlists and escalation thresholds belong in the EPAM AI Run policy templates.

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

- **Chain risk** — a sequence of individually low-risk actions can have high combined impact. Example: reading a document (low risk) → extracting an email address (low risk) → sending an email (medium risk alone, but high risk as a sequence triggered by an injected instruction).
- **Blast radius over time** — an agent operating continuously accumulates access. Residual risk must be re-evaluated as the agent's context and action history grow.
- **Confidence intervals** — guardrail effectiveness is probabilistic, not deterministic. A guardrail that blocks 95% of injection attempts leaves a 5% residual. This must be stated explicitly in the risk-acceptance documentation.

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

Autonomous security agents — agents that perform security work (scanning, triage, response) with minimal human involvement — represent both a significant capability multiplier and a new attack surface. An agent that can query logs, correlate events, and open tickets is also an agent that, if compromised, can suppress alerts, modify audit trails, or escalate its own permissions. Designing autonomous security agents requires the same threat modeling applied to any agentic system, plus additional constraints specific to security-critical operations: human ownership of all consequential decisions, immutable audit trails, and strict scope constraints on what the agent can modify.

#### Key Content

> **L2 method of work:** L2 security specialists use AI tools to assist triage — drafting ticket summaries, correlating alert patterns, suggesting investigation steps — but retain full control over all write actions (closing alerts, marking incidents, updating policies). The agent's permitted scope is read-only on security tools; write actions require human confirmation for every instance. Safety case documentation exists in human-readable form and is reviewed by a senior security engineer before the agent goes to production.

> **L3 method of work:** L3 teams operate autonomous security agents with formally defined, version-controlled scope allowlists. The agent may create tickets and add comments autonomously; all other write actions require human approval. Safety cases are living documents updated automatically when the agent's scope or model version changes. Kill-switch procedures are tested quarterly; test results are logged to an immutable audit trail. The security specialist reviews the safety case update diff on each scope change; they do not rewrite it from scratch.

> 📎 EPAM context: an autonomous security agent is a Tier 3 system under EPAM AI Run — it cannot ship without a governance charter, a named kill-switch owner, and an entry in the AI system register.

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

Governance is the set of structures and processes that ensure AI systems are built and operated accountably. Without governance, AI usage is ad-hoc: individual teams make independent decisions about which models to use, what data to expose, and how much autonomy to grant — with no organizational visibility and no accountability path when something goes wrong. The governance building blocks are a minimum viable set of structures that give an organization visibility and control over its AI systems without creating a bureaucratic barrier to delivery.

#### Key Content

> **L2 method of work:** L2 security specialists maintain the AI system register manually, updating it at each sprint review when a system changes. AI tools help draft register entries from architecture descriptions and existing threat models; the specialist validates each field and flags any entry where the autonomy tier seems understated. Governance charter templates are filled in by teams; the specialist reviews and approves them before production deployment.

> **L3 method of work:** L3 teams maintain the AI system register automatically — it is populated from deployment pipelines when a new AI system is deployed or updated. Register entries are updated automatically when model versions change, new tools are added, or HITL thresholds change. The security specialist receives an alert when a register entry changes; they review the diff and approve or reject the change. The governance charter is auto-updated from the K 9.D.1–K 9.D.6 artifacts; the specialist signs the final version.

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

Let's define the three autonomy tiers we use to classify systems by the level of human oversight they require. Deciding which tier a system belongs to is a human responsibility—you cannot delegate this categorization to an AI.

| Tier | Description | Required controls |
|------|-------------|-------------------|
| **Tier 1 — Assisted** | The AI produces outputs, but a human reviews and executes all actions. | Standard secure-coding practices; no additional governance required. |
| **Tier 2 — Augmented** | The AI produces outputs and recommends decisions, but a human must approve any consequential actions before execution. | Threat model, formal risk acceptance, and comprehensive audit logging. |
| **Tier 3 — Agentic** | The AI takes actions autonomously within a defined scope. | Full governance suite: threat model, policy-as-code validation, eval rubrics, a formal governance charter, and a tested, out-of-band kill-switch. |

The autonomy tier is the direct driver of your governance requirements. Attempting to under-classify a Tier 3 agentic system as Tier 2 to bypass compliance checks is a critical failure.

##### 9.3 Framework Alignment

When aligning your AI system with external standards and legal regimes, you must treat compliance as a baseline rather than the ceiling. Here are the primary frameworks you need to align with:

| Framework | Relevance | Key requirements |
|-----------|-----------|-----------------|
| **SOC 2** | Client engagements with US enterprises. | Access controls, audit logging, and incident response procedures. |
| **ISO 27001** | General enterprise security baseline. | Maintaining the risk register, asset management, and supplier security vetting. |
| **GDPR** | Any system processing EU personal data. | Data minimization, user consent, right to erasure, and executing a Data Processing Agreement (DPA) with model providers. |
| **EU AI Act (Regulation 2024/1689)** | AI systems deployed in the EU. | Risk tier classification, conformity assessments, and transparency obligations. Applies in phases: prohibitions in Feb 2025, GPAI obligations in Aug 2025. Note that the high-risk obligations (originally set for 2 August 2026) were politically agreed for a 12–16 month delay in May 2026 (pushing them to late 2027). |
| **NIST AI RMF 1.0 & GenAI Profile (NIST.AI.600-1)** | The operational spine for risk management. | Structured around four core functions: *Govern* (roles, policies, accountability), *Map* (context, intended use, affected groups), *Measure* (eval sets, drift metrics), and *Manage* (mitigations, decommissioning). |
| **ISO/IEC 42001:2023** | International standard for AI management systems. | Establishing systemic AI policies, risk assessments, and continuous improvement loops. Use NIST as the method and ISO as the structure. |
| **Singapore IMDA Model AI Governance Framework for Agentic AI (January 2026)** | Governance framework specifically for agentic systems. | Focuses on risk bounding, human accountability, safeguards, and mandatory agent identity management (linking every agent to a named human). |

##### 9.4 Anti-Patterns

* **Register as a one-time audit artifact:** Creating the system register for a compliance review and then letting it gather dust. An out-of-date register creates a false sense of security.
* **Autonomy tier assigned too low:** Purposely classifying a Tier 3 system as Tier 2 to dodge governance overhead. The classification must reflect the actual runtime autonomy, not your desired paperwork level.
* **Framework compliance as a substitute for security:** Believing that a SOC 2 Type II certification means your AI system is secure. Compliance frameworks lag AI capabilities by 12–24 months and do not cover prompt injection or supply-chain poisoning. You must map to compliance, then add AI-specific controls on top.

#### List of Sources

- [21] - OWASP AI Maturity Assessment — [github.com](https://github.com/OWASP/www-project-ai-maturity-assessment)
- [61] - AWS Generative AI Scoping Matrix — [aws.amazon.com](https://aws.amazon.com/ai/security/generative-ai-scoping-matrix/)

---

### AI Security Champion Model (E3)

#### Introduction

Technical controls are necessary but not sufficient to secure AI systems at scale. A team that does not understand why security matters will route around controls, skip reviews, and make risk decisions without visibility. The AI Security Champion model is an organizational pattern for building security capability inside delivery teams without requiring every engineer to become a security specialist. A Champion is a bridge: someone with enough Security knowledge to identify when to escalate, enough delivery credibility to be heard by the team, and enough organizational support to act.

#### Key Content

> **L2 method of work:** L2 Champions use AI tools to review intake forms before submission — checking that each field is complete, that the data classification matches the described feature, and that the HITL thresholds make sense given the blast radius. AI tools draft the first-pass risk assessment; the Champion validates and signs the final version. Champions escalate ~20% of intakes to the central Security function; the rest they handle directly using shared templates.

> **L3 method of work:** L3 Champions operate automated security gates for their teams — intake form validation, threat model review prompts, eval rubric runs — that fire automatically when an AI feature reaches certain pipeline stages. The Champion reviews gate outputs and approves or escalates; they do not generate assessments from scratch. Champion effectiveness is tracked through the four metrics in §10.3: intake rate, time-to-decision, escalation accuracy, and charter coverage. The Security function reviews these metrics quarterly.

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

![Security maturity ladder from L1 to L3 across threat model, controls, governance, risk tracking, and security ownership](diagrams/security-maturity-levels.svg)

##### 10.3 Metrics for Champion Effectiveness

A Champion program without measurement cannot improve. Four metrics:

- **Intake form submission rate** — percentage of new AI features that go through the intake process before implementation starts. Target: 100% at L2+.
- **Time-to-decision on intake** — median time from intake submission to Security decision. Tracks whether the process creates bottlenecks.
- **Escalation accuracy** — percentage of Champion escalations that result in a genuine Security finding (vs. false alarms). Tracks Champion competence over time.
- **Governance charter coverage** — percentage of Tier 2+ AI systems in production that have a current governance charter. Target: 100% at L3.

##### 10.4 Anti-Patterns

- **Champion as security police** — a Champion who blocks delivery rather than enabling it will be sidelined by the team. The Champion's authority comes from being helpful, not from being an obstacle.
- **Champion without organizational support** — a team member nominated as Champion but given no time allocation, no escalation path, and no training. A Champion in name only provides false assurance.
- **Single Champion per organization** — one Champion covering ten teams cannot do the role effectively. The model requires a Champions network: at least one per team, with a coordination mechanism across teams.

---

## Anti-Patterns in AI Security Work

### Introduction

Specialist-level AI security anti-patterns are harder to spot than the six kata-stage patterns in the Wide path because they look like defensible professional decisions. A security specialist who accepts a threat model without a named sign-off is not being careless — they are trying to move the team forward before the sprint ends. A Champion who handles security reviews in isolation is not hoarding knowledge — they are protecting their team from process overhead. These are reasonable shortcuts in context, repeated until they become the default.

At the specialist level, the consequences compound faster. A single-layer guardrail design, accepted under deadline pressure in K 9.D.5, becomes the architectural baseline for every agent the team deploys over the next year. A governance charter that covers Tier 2 requirements on a Tier 3 system creates regulatory exposure that cannot be fixed retroactively once the EU AI Act obligation date passes.

The ten patterns below cover the failure modes most commonly observed in AI security specialist work in 2025–2026.

### Specialist-Level Anti-Patterns

**1. Policy-without-code.**

*Wrongdoing:* The team documents its AI security policies in governance documents, wiki pages, and design review templates — but none of these rules are expressed as code or enforced in CI.

*Cost:* A policy that cannot fail a build is not a control. When an engineer adds an unapproved model or expands an agent's tool scope, the policy document does not stop them. The violation is discovered at audit time, six months later.

*Done right:* Translate every enforceable policy into code (OPA rule, CI lint check, IAM policy) before treating it as a control. Governance documents describe the intent; code enforces it.

---

**2. Guardrails without adversarial testing.**

*Wrongdoing:* The team deploys guardrail prompts and an input classifier, documents them as "prompt injection protection," and moves on. No one runs an adversarial test suite against the deployed guardrails.

*Cost:* The Cisco / Robust Intelligence Prompt-Guard-86M bypass (2024) dropped accuracy from 100% to 0.2% using only character spacing and punctuation changes. A guardrail that has never been tested against real attack patterns is a hypothesis, not a control.

*Done right:* Every guardrail layer must have a corresponding adversarial test suite (Garak probes, Promptfoo redteam cases, PyRIT runs) that runs in CI on every model config change. The test results are the evidence, not the guardrail implementation.

---

**3. Threat model accepted without sign-off.**

*Wrongdoing:* The threat model document exists, is reviewed informally in a design meeting, and is treated as complete. No named Security Lead and Engineering Lead sign-off appears on the document.

*Cost:* A threat model without a named sign-off is not a governance artifact. It cannot gate a production deployment. When an incident occurs, the team cannot demonstrate that the threat was identified and mitigated — because there is no accountable record.

*Done right:* Every threat model for a Tier 2 or Tier 3 system must have a named sign-off from at least a Security Lead and an Engineering Lead, with a date. Unsigned threat models block the K 9.D.6 approval gate.

---

**4. Supply-chain components without provenance.**

*Wrongdoing:* The team adds a new MCP tool or fine-tunes on a dataset without documenting the tool's source, the dataset's license, or either component's PII scan results. The rationale: "it's well-known" or "it was the easiest option."

*Cost:* The 2024–2026 AI litigation landscape (Bartz v. Anthropic, Getty v. Stability AI, NYT v. OpenAI) established that "well-known" is not a defense. Dataset provenance gaps cannot be resolved retroactively after a copyright or PII claim is filed.

*Done right:* Before adding any AI component — model, dataset, MCP tool, agent framework — document its source, license, PII scan results, and approval date in the supply-chain register. Treat it as third-party software, not a free resource.

---

**5. Agent without a kill-switch.**

*Wrongdoing:* A Tier 3 agent ships to production with no documented kill-switch procedure. The team's assumption: "if something goes wrong, we'll stop the deployment."

*Cost:* The Replit/SaaStr database deletion (July 2025) happened because the development agent had write access to production and no documented stop procedure. "Stop the deployment" is not a kill-switch — it requires knowing which deployment, who has access, and what the recovery procedure is. At 03:00 on a Sunday, that information is not available.

*Done right:* Every Tier 3 agent must have a documented kill-switch before it goes to production: a specific mechanism, a named owner, out-of-band operation, and a tested recovery procedure. The kill-switch entry in the governance charter matches the one in K 9.D.1.

---

**6. Risk acceptance without expiry.**

*Wrongdoing:* The team accepts residual risk on a threat, documents the acceptance with a named owner, and moves on. No expiry date is set; no re-evaluation triggers are defined.

*Cost:* Risk acceptances without expiry dates accumulate silently. A risk accepted when a model was version X no longer reflects the risk after a major model update — but without an expiry trigger, no one re-evaluates. ISO/IEC 27005 requires a specific expiry date; ServiceNow GRC enforces it as the "acceptance end date."

*Done right:* Every residual-risk acceptance must include an expiry date (≤ 12 months) and at least two re-evaluation triggers: one technical (model version change, new tool added) and one business (scope expansion, new regulatory requirement).

---

**7. Champion without organizational support.**

*Wrongdoing:* A team member is nominated as AI Security Champion, but receives no time allocation, no training budget, no escalation path, and no recognition in performance reviews.

*Cost:* A Champion with no organizational support handles security questions in their personal time, using their personal expertise, with no feedback loop. Their knowledge does not improve; their team's security posture does not improve; when they leave, the role disappears.

*Done right:* The Champion role requires at minimum a 10% time allocation, a defined escalation path to the central Security function, access to the Deep track of this module, and quarterly review of the four effectiveness metrics from §10.3.

---

**8. Compliance as a substitute for security.**

*Wrongdoing:* The team achieves SOC 2 Type II certification and treats the compliance milestone as evidence that the AI system is secure. Security reviews for new AI features are abbreviated because "we're already SOC 2 compliant."

*Cost:* Compliance frameworks lag AI capabilities by 12–24 months. A SOC 2 audit samples the controls defined in the Trust Services Criteria — access, availability, confidentiality, processing integrity, privacy — none of which cover prompt injection, agentic scope escalation, or model supply-chain integrity. Certification does not imply AI security.

*Done right:* Compliance frameworks define the minimum bar for a subset of security controls. AI-specific risks require additional controls beyond what any current compliance framework requires. Map to SOC 2 / ISO 27001 / EU AI Act, then add the AI-specific controls on top.

---

**9. HITL fatigue design.**

*Wrongdoing:* The team designs a Tier 3 agent with broad autonomous action and a single HITL approval gate. The gate fires frequently — multiple times per day — on decisions that are individually low-stakes. Reviewers approve them without reading, because the volume makes careful review impossible.

*Cost:* A HITL gate that fires too frequently trains reviewers to approve without reading. The same reviewer who rubber-stamps 50 low-stakes approvals per day will rubber-stamp the one high-stakes approval that matters. This is the social engineering path to HITL bypass — no technical attack required.

*Done right:* Design HITL gates to fire only at actions with irreversible or high-impact consequences. Define a specific impact threshold (budget delta > $X, headcount change > N, schedule shift > T weeks). Below the threshold, the agent acts autonomously with full logging. Above it, the gate fires — and fires rarely enough that reviewers read what they are approving.

---

**10. Single-layer defense for agentic systems.**

*Wrongdoing:* The security design for a Tier 3 agent focuses entirely on input filtering — a prompt injection classifier at the user input boundary — and treats this as the primary defense. No context guardrails, no action guardrails, no output guardrails, no monitoring.

*Cost:* Indirect prompt injection (EchoLeak, ConfusedPilot) bypasses input-only defenses entirely. The injection does not come from user input; it comes from retrieved content that the input classifier never saw. A single-layer defense that covers only one injection vector provides no protection against the vector documented in the first AI-specific CVE (CVSS 9.3).

*Done right:* Design guardrails at all four layers — input, context, action, output — with blast-radius-proportional coverage per layer. The input classifier is the first line; context guardrails on retrieved content are the second; action scope constraints are the third; output validation is the fourth. All four are required for a Tier 3 agent.
