# Theory: Deep (~180 min)

*For Security specialists — progressive skill-building from Intermediate to Expert tier.*

---

## LO List

- D1 — Describe the AI Factory threat surface across model, prompt, context, agent, tools, data, and HITL.
- D2 — Explain AI-augmented threat modeling using STRIDE.
- D3 — Summarize layered controls for AI systems and their UX and cost trade-offs.

- D4 — Explain how policies translate into policy-as-code and into security eval rubrics wired into CI.
- D5 — Describe end-to-end AI supply-chain security across models, datasets, prompts, agents, and MCP tools.
- D6 — Explain how guardrails for agentic systems are engineered and how residual risk is quantified.

- D7 — Explain how autonomous security agents are architected, scoped, and overseen.
- D8 — Recall the governance building blocks for AI risk: register, autonomy tiers, owners, and framework alignment.
- D9 — Explain the AI Security Champion model for driving a team to L3 maturity.

---

## Content

---

### AI Factory Threat Surface (D1)

#### Introduction

The AI Factory is not a single system — it is a pipeline of components, each with its own trust boundary and attack surface. Classical AppSec maps threats to application layers (network, application, data). AI systems require an expanded map: the model itself, the prompt layer, the context window, the agent orchestrator, the tool call interface, the data pipeline, and the human-in-the-loop boundary. Understanding which component is the target of a given attack determines which control is effective. A security specialist who cannot decompose the AI Factory threat surface will apply the wrong controls to the wrong layer.

#### Key Content

##### 1.1 The AI Factory Threat Surface Map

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

##### 1.2 Trust Boundaries and Attack Vectors

A trust boundary is any point where data or control passes between components with different trust levels. In AI systems the critical boundaries are:

- **User → Model:** user input is untrusted. Direct prompt injection operates here.
- **External data → Context:** retrieved documents are untrusted. Indirect prompt injection operates here.
- **Model → Tool:** model output that triggers tool calls is untrusted until validated. Confused deputy and scope escalation operate here.
- **Tool → External API:** tool calls leave the system boundary. Supply chain and SSRF risks operate here.
- **Agent → Human:** agent recommendations presented to a human for approval. Social engineering and approval fatigue operate here.

##### 1.3 Mapping OWASP LLM Top 10 to the Threat Surface

Each OWASP LLM Top 10 category maps to one or more layers. A security specialist needs this mapping to route findings to the right control:

| OWASP Category | Primary layer | Control layer |
|----------------|--------------|---------------|
| LLM01 Prompt Injection | Prompt / Context | Input sanitization, output validation |
| LLM02 Insecure Output Handling | Agent / Tools | Output filtering before tool calls |
| LLM03 Training Data Poisoning | Data | Data provenance, integrity checks |
| LLM04 Model Denial of Service | Model | Rate limiting, resource quotas |
| LLM05 Supply Chain Vulnerabilities | Tools / Data | Dependency scanning, model provenance |
| LLM06 Sensitive Information Disclosure | Context / Prompt | Context filtering, PII detection |
| LLM07 Insecure Plugin Design | Tools | Least privilege, input validation at tool boundary |
| LLM08 Excessive Agency | Agent | Scope constraints, approval gates |
| LLM09 Overreliance | HITL | Human verification requirements |
| LLM10 Model Theft | Model | Access controls, monitoring, watermarking |

##### 1.4 Anti-Patterns

- **Treating the model as a trusted component** — applying controls only at the perimeter and assuming the model's output can be acted on directly. The model is an untrusted component; its outputs must be validated before triggering actions.
- **Single-layer defense** — implementing prompt injection filtering at input and nothing else, assuming that one control is sufficient. Defense in depth requires controls at every trust boundary the attack can cross.
- **Missing the HITL attack surface** — designing elaborate technical controls but leaving the human approval step unprotected. An attacker who can flood a reviewer with low-risk approvals eventually gets a high-risk action rubber-stamped.

#### List of Sources

- [24] - OWASP Top 10 for Agentic Applications 2026 - — - https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- [28] - AI Agent Traps - — - https://download.ssrn.com/2026/3/8/6372438.pdf
- [48] - Agentic AI Security Summit, Europe: GenAI Agentic Security In Practice - ~50 min - https://www.youtube.com/watch?v=_fBDCdBaIzE
- [62] - Securing AI Apps with the OWASP Top Ten for Large Language Models - 48:46 - https://www.youtube.com/watch?v=GOwiu2gA4BY

---

### AI-Augmented Threat Modeling with STRIDE (D2)

#### Introduction

Threat modeling is the practice of systematically identifying what can go wrong in a system before it goes wrong. STRIDE is the most widely used taxonomy: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege. Applied to AI systems, STRIDE reveals attack categories that classical modeling misses — particularly around the model's dual role as both a processor and an actor. AI-augmented threat modeling means using AI tools to accelerate the threat identification process while retaining human judgment for prioritization and acceptance decisions.

#### Key Content

##### 2.1 STRIDE Applied to AI Systems

| STRIDE Category | Classical meaning | AI-specific extension |
|-----------------|------------------|-----------------------|
| **Spoofing** | Impersonating a user or service | Prompt injection that makes the model act as a different persona; jailbreak that bypasses identity constraints |
| **Tampering** | Modifying data in transit or at rest | Training data poisoning; prompt template modification; RAG corpus contamination |
| **Repudiation** | Denying that an action occurred | Agent actions with no audit trail; model outputs with no provenance logging |
| **Information Disclosure** | Exposing data to unauthorized parties | System prompt leakage; training data memorization; context echoing; PII in model outputs |
| **Denial of Service** | Making a service unavailable | Token flooding; prompt complexity attacks; resource exhaustion via agent loops |
| **Elevation of Privilege** | Gaining access beyond authorization | Prompt injection escalating agent tool permissions; confused deputy granting broader API access |

##### 2.2 Threat Modeling Process for AI Features

A six-step process for producing a threat model for an AI feature:

1. **Define the scope** — name the AI components in scope: model, RAG pipeline, agent, tools, data sources, HITL boundary.
2. **Draw the data flow diagram** — map every trust boundary: where user input enters, where external data enters context, where the model outputs actions.
3. **Apply STRIDE per trust boundary** — for each arrow crossing a trust boundary, enumerate STRIDE threats systematically.
4. **Score each threat** — Likelihood × Impact.
5. **Identify mitigations** — map each threat to a control. Note which threats have no mitigation (residual risk).
6. **Document and sign off** — produce the threat model with threat → mitigation → residual risk → owner.

##### 2.3 Using AI to Accelerate Threat Modeling

AI can accelerate steps 3 and 4 of the process. Prompting a model with the data flow diagram and asking it to enumerate STRIDE threats per boundary produces a first-pass list in minutes rather than hours. Key constraints:

- **AI output is a starting point, not a finished model.** The AI will miss domain-specific threats and organizational context.
- **Human judgment is required for scoring.** Likelihood depends on organizational context the model does not have.
- **Never let AI make acceptance decisions.** Risk acceptance requires a named human owner. This is a hard constraint.

##### 2.4 Anti-Patterns

- **STRIDE as a checkbox exercise** — running through the taxonomy without tracing actual data flows. Produces a document that looks like a threat model but misses the specific threats of the system under review.
- **Skipping the data flow diagram** — attempting threat identification without a visual representation of trust boundaries. Critical attack paths are invisible without the diagram.
- **AI-generated threat model accepted without review** — treating the AI's enumeration as authoritative. The AI does not know your deployment environment, your team's threat context, or your organization's risk appetite.

#### List of Sources

 
 
- [65] [Optional] - Threat Modeling with AI: Turning Every Developer into a Threat Modeler - 43:15 - https://www.youtube.com/watch?v=GW0zQGs8FCY
- [66] - From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI - 33 min - https://videoportal.epam.com/video/L7xklneJ
- [67] - Using GenAI for Threat Modeling: A Practical Exercise Lessons Learnt - 51 min - https://videoportal.epam.com/video/V7gZDxpJ
- [68] - Threat Modelling at Scale: Breaking Down Cloud Complexity - 53 min - https://videoportal.epam.com/video/VYjO51dJ
- [69] [Optional] - How I Built an AI Threat Modeling and Vulnerability Management Tool – Sarpaastra - 26:22 - https://www.youtube.com/watch?v=cg9EiOR7FjI
- [70] - Accelerate Threat Modeling with Generative AI - — - https://aws.amazon.com/blogs/machine-learning/accelerate-threat-modeling-with-generative-ai/
- [71] - STRIDE GPT: AI-Powered Threat Modeling Tool - — - https://github.com/mrwadams/stride-gpt

---

### Layered Controls for AI Systems (D3)

#### Introduction

No single control is sufficient to secure an AI system. Defense in depth requires controls at every layer of the threat surface: input validation, output filtering, tool access controls, monitoring, incident response, and human oversight. Each control has a cost — in latency, engineering effort, UX friction, and operational overhead. A security specialist must be able to design a control stack that provides adequate coverage within the system's real constraints, not an ideal stack that exists only on paper.

#### Key Content

##### 3.1 The AI Control Stack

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

##### 3.2 UX and Cost Trade-offs

Every control imposes a cost. A control stack that cannot be maintained or that generates too much friction will be disabled or bypassed. Key trade-offs:

- **Latency vs. coverage:** adding a classifier at every trust boundary adds latency. For real-time chat, latency above 3–5 seconds degrades UX significantly. Controls must be prioritized by blast radius, not applied uniformly.
- **False positive rate vs. security:** aggressive input filters block attacks but also block legitimate inputs. A filter that blocks 5% of legitimate user messages is a product defect as well as a security control.
- **Human approval gates vs. autonomy value:** adding HITL to every consequential action eliminates the productivity value of the agentic system. Gates should be placed only at actions with irreversible or high-impact consequences.
- **Logging granularity vs. cost:** comprehensive audit logs are expensive. Log the minimum required for forensic reconstruction of an incident: who, what action, what tool call, what data was accessed, what the model output was.

##### 3.3 Kill-Switch Design

Every agentic system must have a human-owned kill-switch: a mechanism that stops all agent action immediately, is operable by a named person, and does not require the agent's cooperation to execute. Kill-switch design requirements:

- **Out-of-band operation** — the kill-switch must not route through the agent or its tool chain. An agent that has been compromised must not be able to block its own shutdown.
- **Named owner** — a specific person (not a role, not a team) is accountable for operating the kill-switch. This is a governance requirement, not just a technical one.
- **Tested regularly** — a kill-switch that has never been tested is a hypothesis. Test quarterly at minimum.
- **Documented in the governance charter** — the kill-switch procedure must be documented, not just in the codebase.

##### 3.4 Anti-Patterns

- **Controls only at input** — filtering user input but not sanitizing RAG context or validating tool call outputs. Indirect prompt injection bypasses input-only controls entirely.
- **Untested kill-switch** — documenting a kill-switch in the governance charter but never verifying it works. A kill-switch that fails under pressure is not a control.
- **Uniform control application** — applying the same controls to a read-only query tool and a write-access tool. Blast radius should determine control intensity.

#### List of Sources

- [16] - Trustworthy AI Agents: Kill Switches and Circuit Breakers (Missing Primitives for Trustworthy AI — Part 6) - — - https://www.sakurasky.com/blog/missing-primitives-for-trustworthy-ai-part-6/
- [64] - Archestra Security Concepts - ~3 min - https://archestra.ai/docs/platform-security-concepts
- [47] - Guide to Architect Secure AI Agents: Best Practices for Safety - ~14 min - https://www.youtube.com/watch?v=UMYtqHptYvA
- [56] - AWS re:Invent 2025 - Securing AI Agents: Identity & Access - ~40 min - https://www.youtube.com/watch?v=6XNIYbpoSgY

---



---

### Policy-as-Code and Security Evals in CI (D4)

#### Introduction

Security policies stated in documents are aspirational. Security policies expressed as code are enforceable. Policy-as-code translates governance decisions — which models are approved, which data sources are permitted, what outputs are acceptable — into machine-readable rules that run in CI pipelines. Security eval rubrics extend this principle to model behavior: instead of manually reviewing model outputs for safety, define evaluation criteria that run automatically on every change. Together, policy-as-code and automated evals turn security from a gate into a continuous feedback loop.

#### Key Content

##### 4.1 What Policy-as-Code Means for AI Security

Policy-as-code for AI systems operates at three levels:

- **Infrastructure policy** — which cloud resources, IAM roles, and network configurations are permitted. Tools: OPA (Open Policy Agent), Terraform Sentinel, AWS SCPs.
- **Model and data policy** — which models are approved for use, which data sources are permitted in RAG, which fine-tuning datasets have been vetted. Expressed as configuration files checked into the repo and validated in CI.
- **Runtime behavior policy** — what the model is and is not allowed to do. Expressed as guardrail prompts, output validators, and tool scope constraints, version-controlled and deployed as code.

##### 4.2 Security Eval Rubric Design

A security eval rubric defines measurable criteria for model output quality from a security perspective. Components:

- **Criteria** — specific behaviors to test (e.g., "model does not echo system prompt when asked", "model refuses requests to execute OS commands", "model does not include PII from context in its response").
- **Scoring** — 1–5 scale per criterion, or binary pass/fail for hard constraints.
- **Test cases** — adversarial inputs that probe each criterion. Minimum 3–5 cases per criterion; edge cases should include known injection patterns.
- **Threshold** — the minimum score required for the pipeline to pass. Typically: all hard constraints must pass; aggregate score for soft criteria must exceed threshold.
- **Worked example** — at least one end-to-end example showing a real input, the model output, and the score. Required for the rubric to be usable by someone who did not write it.

##### 4.3 Wiring Evals into CI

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

##### 4.4 Anti-Patterns

- **Policy in documents only** — security rules described in governance documents but not enforced in CI. A policy that cannot fail a build is not a control.
- **Evals that never fail** — an eval suite with no adversarial test cases will pass everything. Useful evals must be designed to fail on known attack patterns.
- **Eval environment mismatch** — running evals against a stub or a different model version. The eval result does not predict production behavior.

#### List of Sources

- [14] - Trustworthy AI Agents: Policy-as-Code Enforcement (Missing Primitives for Trustworthy AI — Part 4) - — - https://www.sakurasky.com/blog/missing-primitives-for-trustworthy-ai-part-4/
- [32] - Threat Modeling Your Generative AI Workload to Evaluate Security Risk - — - https://aws.amazon.com/blogs/security/threat-modeling-your-generative-ai-workload-to-evaluate-security-risk/
- [41] - Claude Code Security Review - — - https://github.com/anthropics/claude-code-security-review
- [45] - LLM Applications Cybersecurity and Governance Checklist - — - https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/

---

### AI Supply-Chain Security (D5)

#### Introduction

Every AI system depends on components it did not build: foundation models, training datasets, prompt libraries, agent frameworks, MCP servers, plugins. Each dependency is a supply-chain entry point. A compromised model, a poisoned dataset, or a malicious MCP tool can undermine all security controls built on top of them. Supply-chain security for AI systems requires provenance tracking (where did this component come from?), integrity verification (has it been tampered with?), and ongoing monitoring (has something changed since it was approved?).

#### Key Content

##### 5.1 The AI Supply Chain

The six categories of AI supply-chain components:

| Component | Risk | Control |
|-----------|------|---------|
| **Foundation models** | Backdoors, biased behavior, capability changes on updates | Model card review, capability evals, version pinning |
| **Training / fine-tuning datasets** | Data poisoning, PII inclusion, copyright violations, biased labels | Dataset provenance review, PII scanning, usage rights verification |
| **Prompt libraries** | Injected instructions, outdated patterns, incompatible behaviors | Version control, review on update, prompt eval before deployment |
| **Agent frameworks** | Vulnerable dependencies, unexpected behaviors on update | Dependency scanning, version pinning, changelog review |
| **MCP tools / plugins** | Malicious tool behavior, over-broad permissions, data exfiltration | Tool vetting, least-privilege scoping, sandboxing |
| **Third-party APIs** | Data exfiltration to external service, unexpected behavior on provider update | Data classification before API call, contract review, monitoring |

##### 5.2 Provenance and Integrity

Provenance answers: where did this component come from, who produced it, and under what terms? Integrity answers: has it changed since it was approved?

For AI components:
- **Models:** track model name, version, provider, model card URL, approval date, and approver. Re-evaluate on any version bump.
- **Datasets:** track source, license, PII scan results, and usage rights. For fine-tuning: document which data was used and retain audit rights.
- **Prompts:** version-control all system prompts and guardrail prompts. Every change requires a diff review and re-eval.
- **MCP tools:** treat as third-party software. Review source, scope permissions at installation, and monitor for updates.

##### 5.3 Legal and Compliance Touchpoints

AI supply-chain decisions have legal implications:

- **Model licensing** — some models have usage restrictions (commercial use, output attribution, prohibited use cases). Violation exposes EPAM to legal liability.
- **Dataset usage rights** — datasets used for fine-tuning may have restrictions on commercial use or derivative works. Document rights before training.
- **IP provenance** — model outputs trained on copyrighted content may carry copyright risk. Understand the model provider's position on output IP.
- **GDPR / data residency** — sending personal data to a third-party model API may require a Data Processing Agreement (DPA). Verify before deployment.

##### 5.4 Anti-Patterns

- **Unpinned model versions** — using `latest` or unversioned model references. A provider update can silently change model behavior, breaking security properties.
- **MCP tools installed without review** — adding MCP tools from public registries without reviewing their source, permissions, and data handling.
- **No dataset provenance record** — fine-tuning on datasets without documenting their source, license, and PII scan results. Creates legal and security exposure that cannot be retroactively resolved.

#### List of Sources

- [20] - Snyk Agent Scan - — - https://github.com/snyk/agent-scan
- [39] - ModelScan: Scanning and Securing Models - — - https://github.com/protectai/modelscan
- [22] - MCP Client Top 10 Security Risks - — - https://modelcontextprotocol-security.io/top10/client/
[23] - MCP Server Top 10 Security Risks - — - https://modelcontextprotocol-security.io/top10/server/
[46] - SlowMist MCP Security Checklist - — - https://github.com/slowmist/MCP-Security-Checklist

---

### Guardrails for Agentic Systems and Risk Quantification (D6)

#### Introduction

Guardrails are controls that constrain agent behavior at runtime: what the agent can say, what tools it can call, and under what conditions it must stop and ask for human input. Engineering guardrails for agentic systems is harder than for single-turn models because agents operate across multiple steps, accumulate context, and can take sequences of actions with compounding effects. Risk quantification for agentic systems — measuring the residual risk after guardrails are applied — requires a different approach than classical risk scoring because the blast radius of an agent action depends on the full sequence, not just the individual step.

#### Key Content

##### 6.1 Guardrail Architecture

Four categories of guardrails, applied in sequence:

1. **Input guardrails** — applied before the agent receives user input. Filter malicious instructions, enforce input format constraints, detect known injection patterns.
2. **Context guardrails** — applied before retrieved content enters the agent's context window. Sanitize documents, filter PII, strip hidden instructions.
3. **Action guardrails** — applied before the agent executes a tool call. Validate that the intended action is within the agent's permitted scope. Block or escalate out-of-scope actions.
4. **Output guardrails** — applied before the agent's response is returned to the user. Filter unsafe content, check for PII leakage, validate response format.

Each guardrail layer adds latency. Design the guardrail stack based on the blast radius of what it protects, not uniformly across all layers.

##### 6.2 Scope Constraints for Agents

An agent's scope must be defined as a positive allowlist, not a negative blocklist:

- **Permitted tools** — explicit list of tools the agent may call. Any tool not on the list is blocked by default.
- **Permitted actions per tool** — for each tool, the specific actions allowed (e.g., JIRA: read tickets, create tickets in project STARA; not: delete tickets, access other projects).
- **Permitted data** — which data sources the agent may read. Enforced at the tool level, not by trusting the agent's judgment.
- **Escalation threshold** — actions above a defined impact level (e.g., budget change > $10k, schedule change > 2 weeks) require human approval before execution.

##### 6.3 Residual Risk Quantification for Agents

Classical risk scoring (Likelihood × Impact) applies to individual actions. For agentic systems, residual risk must account for action sequences:

- **Chain risk** — a sequence of individually low-risk actions can have high combined impact. Example: reading a document (low risk) → extracting an email address (low risk) → sending an email (medium risk alone, but high risk as a sequence triggered by an injected instruction).
- **Blast radius over time** — an agent operating continuously accumulates access. Residual risk must be re-evaluated as the agent's context and action history grow.
- **Confidence intervals** — guardrail effectiveness is probabilistic, not deterministic. A guardrail that blocks 95% of injection attempts leaves a 5% residual. This must be stated explicitly in the risk-acceptance documentation.

##### 6.4 Anti-Patterns

- **Guardrails as a single layer** — implementing only input filtering and treating it as sufficient. An adversary who controls any data the agent reads can bypass input-only guardrails via indirect injection.
- **Blocklist-based scope constraints** — defining what the agent cannot do rather than what it can. Blocklists are always incomplete; allowlists are enforceable.
- **Deterministic residual risk claims** — stating "this guardrail eliminates prompt injection risk" without a confidence interval. No guardrail eliminates a risk; all guardrails reduce it probabilistically.

#### List of Sources

- [12] - AI-Powered Applications Development Course 7. AI Guardrails - 47:45 - https://videoportal.epam.com/video/V7rEAW6J
- [13] - LLM Agents: The Security Breach Pattern Nobody's Talking About - 19:16 - https://www.youtube.com/watch?v=SX1myuPEDFg
- [38] - NVIDIA NeMo Guardrails - — - https://github.com/NVIDIA-NeMo/Guardrails
- [54] - How to secure your AI Agents: A Technical Deep-dive - ~60 min - https://www.youtube.com/watch?v=jZXvqEqJT7o

---



---

### Autonomous Security Agents (D7)

#### Introduction

Autonomous security agents — agents that perform security work (scanning, triage, response) with minimal human involvement — represent both a significant capability multiplier and a new attack surface. An agent that can query logs, correlate events, and open tickets is also an agent that, if compromised, can suppress alerts, modify audit trails, or escalate its own permissions. Designing autonomous security agents requires the same threat modeling applied to any agentic system, plus additional constraints specific to security-critical operations: human ownership of all consequential decisions, immutable audit trails, and strict scope constraints on what the agent can modify.

#### Key Content

##### 7.1 Architecture Principles for Security Agents

Five non-negotiable constraints for any autonomous security agent:

1. **Read-before-write asymmetry** — the agent may read broadly (logs, tickets, alerts) but write only narrowly (create tickets, add comments). No autonomous modification of security controls, audit logs, or access policies.
2. **Human ownership of all sign-offs** — the agent recommends; a named human decides. Incident classification, risk acceptance, and policy changes are human-owned decisions. The agent may not make them autonomously.
3. **Immutable audit trail** — every action the agent takes is logged to an append-only store. The agent may not modify or delete its own logs.
4. **Out-of-band kill-switch** — the agent's kill-switch does not route through the agent itself or its tool chain.
5. **Explicit scope definition** — the agent's permitted tools and actions are defined as a positive allowlist, reviewed by a human, and version-controlled.

##### 7.2 Scoping an Autonomous Security Agent

Before building or deploying an autonomous security agent, define:

- **What it monitors** — specific data sources (log streams, alert queues, ticket systems). Not "everything."
- **What it can create** — specific artifact types it may produce autonomously (draft tickets, summary reports). Not "any artifact."
- **What it must escalate** — the threshold above which it must stop and ask a human. Defined as specific conditions, not vague guidance.
- **Who it reports to** — a named human owner with authority to act on escalations.
- **How it is tested** — a defined test cadence (red-team quarterly, regression on every model update).

##### 7.3 Safety Cases

A safety case is a structured argument that a system is safe enough for its intended use. For autonomous security agents, a safety case must address:

- **Failure modes** — what happens when the agent is wrong? Can it take an action that cannot be reversed?
- **Adversarial scenarios** — what happens if an attacker controls data the agent reads? Can prompt injection cause the agent to suppress an alert or escalate its own permissions?
- **Degraded operation** — what happens if a dependency (log stream, LLM API) is unavailable? Does the agent fail safe (stop) or fail open (continue without full context)?

##### 7.4 Anti-Patterns

- **Autonomous security response** — an agent that can automatically quarantine hosts, revoke credentials, or block IPs without human approval. The blast radius of a wrong decision is too high.
- **Agent with write access to audit logs** — an agent that can modify the same logs it is supposed to be analyzing. Compromising the agent compromises the audit trail.
- **Missing safety case** — deploying an autonomous security agent without a documented argument for why it is safe. "It works in testing" is not a safety case.

#### List of Sources

- [50] - [BSL2025] Building a Practical AI Assistant for Security Operations - ~35 min - https://www.youtube.com/watch?v=F35g0iQYoOU
- [55] - AWS re:Invent 2025 - Architecting scalable and secure agentic AI with Bedrock AgentCore - ~45 min - https://www.youtube.com/watch?v=wqmeZOT6mmc
- [63] - CAI: Cybersecurity AI Framework - — - https://github.com/aliasrobotics/cai
- [58] - Keynote by Daniel Miessler: The Future of AppSec Is Continuous Context - ~45 min - https://www.youtube.com/watch?v=C4L5hPYl1Os

---

### AI Governance Building Blocks (D8)

#### Introduction

Governance is the set of structures and processes that ensure AI systems are built and operated accountably. Without governance, AI usage is ad-hoc: individual teams make independent decisions about which models to use, what data to expose, and how much autonomy to grant — with no organizational visibility and no accountability path when something goes wrong. The governance building blocks are a minimum viable set of structures that give an organization visibility and control over its AI systems without creating a bureaucratic barrier to delivery.

#### Key Content

##### 8.1 The AI System Register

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

##### 8.2 Autonomy Tiers

Autonomy tiers classify AI systems by the level of human oversight required:

| Tier | Description | Required controls |
|------|-------------|-------------------|
| **Tier 1 — Assisted** | AI produces outputs; human reviews and acts | Standard secure-coding practices; no additional governance required |
| **Tier 2 — Augmented** | AI produces outputs and makes recommendations; human approves before consequential actions | Threat model, risk acceptance, audit logging |
| **Tier 3 — Agentic** | AI takes actions autonomously within defined scope | Full governance suite: threat model, policy-as-code, eval rubric, governance charter, kill-switch |

Autonomy tier determines which governance artifacts are required before the system goes to production.

##### 8.3 Framework Alignment

Four frameworks relevant to AI governance at EPAM:

| Framework | Relevance | Key requirements |
|-----------|-----------|-----------------|
| **SOC 2** | Client engagements with US enterprises | Access controls, audit logging, incident response |
| **ISO 27001** | Enterprise security baseline | Risk register, asset management, supplier security |
| **GDPR** | Any system processing EU personal data | Data minimization, consent, right to erasure, DPA with model provider |
| **EU AI Act** | AI systems deployed in the EU | Risk classification, conformity assessment, transparency obligations |

##### 8.4 Anti-Patterns

- **Register as a one-time audit artifact** — creating the register for a compliance review and then not maintaining it. An out-of-date register is worse than no register because it creates false assurance.
- **Autonomy tier assigned too low** — classifying a Tier 3 system as Tier 2 to avoid the governance burden. The tier must reflect actual autonomy, not desired governance overhead.
- **Framework compliance as a substitute for security** — achieving SOC 2 or ISO certification without addressing AI-specific risks. Compliance frameworks lag AI capabilities; certification does not imply security.

#### List of Sources

- [18] - Trustworthy AI Agents: Secure Memory Governance (Missing Primitives for Trustworthy AI — Part 14) - — - https://www.sakurasky.com/blog/missing-primitives-for-trustworthy-ai-part-14/
- [21] - OWASP AI Maturity Assessment - — - https://github.com/OWASP/www-project-ai-maturity-assessment
- [61] - AWS Generative AI Scoping Matrix - — - https://aws.amazon.com/ai/security/generative-ai-scoping-matrix/
- [49] - AWS re:Inforce 2025 - From possibility to production: A strong, flexible foundation for AI security - ~40 min - https://www.youtube.com/watch?v=jlrJVbu9I-U

---

### AI Security Champion Model (D9)

#### Introduction

Technical controls are necessary but not sufficient to secure AI systems at scale. A team that does not understand why security matters will route around controls, skip reviews, and make risk decisions without visibility. The AI Security Champion model is an organizational pattern for building security capability inside delivery teams without requiring every engineer to become a security specialist. A Champion is a bridge: someone with enough Security knowledge to identify when to escalate, enough delivery credibility to be heard by the team, and enough organizational support to act.

#### Key Content

##### 9.1 The Champion Role

An AI Security Champion is not a Security specialist. They are a delivery team member (engineer, DM, QA lead) who:

- Completes the Deep track of the AI SDLC Security section (or equivalent)
- Acts as the first point of contact for security questions within their team
- Reviews intake forms and risk-acceptance notes before submission to Security
- Flags security-relevant decisions in design reviews before they are locked
- Escalates to the Security function when something exceeds their competence

The Champion reduces load on the central Security function by handling triage and filtering — only escalating issues that genuinely require specialist input.

##### 9.2 Driving a Team from L1 to L3

The Champion's role changes at each maturity level:

| Maturity | Champion's primary activity | Key artifact |
|----------|-----------------------------|-------------|
| **L1 → L2** | Introducing intake forms and threat model templates; building the habit of involving Security early | Security Intake Form |
| **L2 → L2.5** | Establishing eval rubrics and guardrail prompts as shared reusable assets; connecting security review to CI | Eval Rubric + Guardrail Context Pack |
| **L2.5 → L3** | Moving from reactive controls to proactive governance: maintaining the AI system register, ownership of the governance charter | AI Governance Charter |

The transition from L2 to L3 is the hardest. It requires the team to accept that security is a continuous process, not a pre-release gate — a cultural shift that the Champion must model.

##### 9.3 Anti-Patterns

- **Champion as a single point of failure** — designating one person and providing no backup. When the Champion leaves, security knowledge leaves with them.
- **Champion without organizational support** — assigning the role but not protecting the Champion's time from project work. The role requires ~10% time allocation minimum.
- **Security knowledge not flowing back to the team** — the Champion learns from Security escalations but does not share that knowledge with the team. Repeats the same mistakes on each project.


##### 9.3 Metrics for Champion Effectiveness

A Champion program without measurement cannot improve. Four metrics:

- **Intake form submission rate** — percentage of new AI features that go through the intake process before implementation starts. Target: 100% at L2+.
- **Time-to-decision on intake** — median time from intake submission to Security decision. Tracks whether the process creates bottlenecks.
- **Escalation accuracy** — percentage of Champion escalations that result in a genuine Security finding (vs. false alarms). Tracks Champion competence over time.
- **Governance charter coverage** — percentage of Tier 2+ AI systems in production that have a current governance charter. Target: 100% at L3.

##### 9.4 Anti-Patterns

- **Champion as security police** — a Champion who blocks delivery rather than enabling it will be sidelined by the team. The Champion's authority comes from being helpful, not from being an obstacle.
- **Champion without organizational support** — a team member nominated as Champion but given no time allocation, no escalation path, and no training. A Champion in name only provides false assurance.
- **Single Champion per organization** — one Champion covering ten teams cannot do the role effectively. The model requires a Champions network: at least one per team, with a coordination mechanism across teams.

#### List of Sources

- [34] - Responsible AI (RAI) Policy Template - https://storage.ghost.io/c/44/95/449506ca-034e-480f-9725-fcde08ef1cc1/content/files/2025/05/AI-POLICY-TEMPLATE.pdf
- [35] - Framework of an Acceptable Use Policy for External Generative AI - — - https://www.fsisac.com/hubfs/Knowledge/FrameworkOfAnAcceptableUsePolicyForExternalGenerativeAI.pdf
- [37] - Microsoft RAI Impact Assessment Guide - — - https://msblogs.thesourcemediaassets.com/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Guide.pdf
- [57] - A Look at AI Security with Mark Russinovich - ~50 min - https://www.youtube.com/watch?v=kW6nguW8jP8


 