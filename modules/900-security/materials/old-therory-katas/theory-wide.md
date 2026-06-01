### 1.1 — Wide Theory

*For cross-functional audiences — basic understanding of the Security role in AI Factory + role interfaces.*

---

### LO List

- W1 — Identify which of the four security principles (CIA, least privilege, defense in depth, secure by design) a given design decision violates, and score the resulting threat on a Likelihood × Impact rubric.
- W2 — Map a feature to the OWASP LLM Top 10 (2025) categories, name the two with the strongest fit, and write a concrete attacker scenario for one.
- W3 — Draw a Level-1 DFD with two AI trust boundaries (Application ↔ Model, User ↔ Retrieved content), and run a STRIDE-per-Element pass that identifies at least one threat per applicable category.
- W4 — Locate your team on the L1 / L2 / L3 maturity ladder for Security, and name three decisions that expand the security blast radius for an AI feature you ship today.
- W5 — Design a mitigation that names one preventive, one detective, and one responsive control for a chosen threat, with a residual-risk statement that names an accountable owner and a 30-day expiry.
- W6 — Name one tool or framework for each of: threat modeling automation, AI-aware SAST/DAST, license/SBOM scanning, AI SecOps, and AI governance; and identify which adjacent role owns each on your team.
- W7 — Identify the anti-pattern that breaks each stage of the K 9.W.1 → K 9.W.6 chain (DFD without internal boundaries, STRIDE by the book, 3×3 scoring trap, control without verification, evidence "tested manually") in a system you ship today.

---

### Content

#### Security Fundamentals (W1)

##### Introduction

You give an AI agent broad write access to a JIRA project to ship the demo before standup. Two weeks later, a prompt-injection hidden in a SharePoint document chunk causes the agent to delete 40 tickets across three sprints. The blast radius existed from day one; only the attacker was new.

You make security decisions every sprint. Choosing what an agent can read. What it can write. What data enters a prompt. Which model handles client work. On any AI feature with tool access or third-party model exposure, those decisions look like product or velocity calls. They are not. They are security calls dressed in product language. You do not need to know how to fix a vulnerability to recognize one being created.

##### Key Content

###### 1.1 Threats, vulnerabilities, exploits — and risk

A **threat** is any event that could harm a system: an attacker, a misconfiguration, an insider mistake. A **vulnerability** is the weakness the threat targets: an unvalidated input, an overprivileged service account, a missing rate limit. An **exploit** is the specific technique that turns a vulnerability into an actual attack. **Risk** is the combined measure: `Risk = Likelihood × Impact`.

The distinction tells you who owns what. If you are in Security, you identify threats and quantify risk. If you are in Engineering, you close vulnerabilities. From every other role, you avoid creating new ones.

Score a risk on this rubric — a Wide-path simplification of the OWASP Risk Rating Methodology, with Likelihood collapsed to exploitability proxies (skill + opportunity + ease of discovery) and Impact collapsed to scope and reversibility. The Deep path picks up the full OWASP factor set.

| # | Axis | Low | Medium | High |
|---|------|-----|--------|------|
| 1 | **Likelihood** | Requires specific knowledge, tooling, or insider access | Exploitable with public techniques; no insider access required | Trivially exploitable or already observed in the wild |
| 2 | **Impact** | One user, one non-sensitive data type; reversible | A team or project; internal data; audit-trail gaps; partially reversible | Clients, regulated data, or autonomous actions outside intended scope; hard to reverse |

You will apply this rubric to real threats from your own STRIDE pass in **K 9.W.3**. The same rubric carries into **W4 §4.3 (Blast radius)**, where the blast-radius dimension pushes the Impact axis upward whenever an agent has tool access.

**Two extremes are mandatory.** A register where every threat scores Medium × Medium tells you nothing. Force at least two Low or High scores per axis with a one-sentence rationale. When both axes score High, escalate before accepting. Medium / Medium needs a named accountable owner and a 30-day expiry — otherwise it is parked, not accepted.

###### 1.2 CIA Triad

Three properties define what security protects.

- A system prompt leaks credentials to a curious user — that is a **Confidentiality** failure. The property guards model context contents, conversation logs, embedding indices, and the system prompt itself.
- An attacker rewrites a document an agent later trusts, or the same prompt produces a different output because the prompt template was hot-edited overnight — that is an **Integrity** failure. The property guards model outputs, audit logs, prompt templates, and retrieved chunks.
- A cost-anomaly attack drains your token budget at 03:00 on a Sunday and the on-call engineer cannot disable the agent fast enough — that is an **Availability** failure. The property guards inference endpoints, authentication services, and kill-switch infrastructure.

In AI systems each property expands. Model integrity now includes resistance to poisoning and jailbreaks. Confidentiality covers training data and embedding vectors, not only user inputs. Availability matters not only to end users but to the downstream systems that consume the model's output as a control surface.

###### 1.3 Least Privilege

Every user, service, and tool gets only the minimum access required. This is harder in AI than in traditional services. Agents need broad tool access to explore solutions, which creates tension between autonomy and safety. The test at any design review is mechanical: *does this component need write access, or will read-only do?* If write is justified, scope it to one resource — one project key, one S3 bucket, one database table — before scoping it broader. **Default deny; expand on a named request.**

###### 1.4 Defense in Depth

No single control is sufficient. Security layers across perimeter (network), application (input validation, output filtering), data (encryption, access controls), and identity (authentication, authorization). For AI features, add four more layers: model (guardrails, red-team probes), prompts (injection guards), context (data-leakage prevention before retrieval enters the window), and tools (rate limiting, approval gates per write action). When one layer fails, the others still constrain the damage.

EPAM's **DIAL** platform is one example of the layered model in practice — an authentication-aware gateway in front of approved model providers, with logging and policy enforcement happening at the gateway, not inside each application. If your team builds AI features on top of DIAL, several layers come pre-installed; if you bypass DIAL, you re-acquire the layers yourself.

###### 1.5 Secure by Design

Security is a starting constraint, not a finishing touch. The cost of fixing a defect grows roughly an order of magnitude per stage: cheapest at requirements, expensive in production, catastrophic post-incident. The concrete starting move on every AI feature: ask the blast-radius question before the first sprint — *if this component were compromised, what data could be exposed and what actions could be taken?* Carry the written answer into the kata chain in §3. Without that answer, you will not pass **K 9.W.3** (Score the risks).

##### 🔍 Check your thinking

Pick one AI feature your team shipped in the last 90 days. For that feature:

- Name one Confidentiality property it depends on.
- Score one realistic threat against it on the rubric above — Likelihood and Impact, each with a one-sentence rationale.
- Name the individual who would own residual risk if the threat materialized today.

If you cannot name the owner, that is the first finding of the module.

##### List of Sources

> 📎 OWASP Risk Rating Methodology — the canonical L×I framework this rubric is derived from. https://owasp.org/www-community/OWASP_Risk_Rating_Methodology

> 📎 Threats, Vulnerabilities and Exploits (5:44 video). https://www.youtube.com/watch?v=8zSoyAmHHc4

> 📎 What is the CIA Triad (4:07 video). https://www.youtube.com/watch?v=kPPFNrlN3zo

> 📖 Optional — Cybersecurity Architecture: Five Principles to Follow (and One to Avoid), IBM, 17:34. https://www.youtube.com/watch?v=jq_LZ1RFPfU

---

#### AI-Specific Security Risks (W2)

##### Introduction

A car dealership chatbot, powered by ChatGPT, agreed on December 17, 2023 to sell a customer a 2024 Chevrolet Tahoe for $1.00. The transcript — captured by Chris Bakke and reposted across every news outlet covering AI — showed the bot acknowledging the price as a legally binding offer after the user instructed it to do so. No code in the dealership's backend changed. No credentials leaked. The customer typed natural-language instructions into the chat window, and the model — trained to be helpful, deployed without input validation, integrated with no human-in-the-loop on commitments — followed them.

This is the failure mode classical application security does not cover. A `$1 Tahoe` is not a SQL injection bug. It is not a session-hijack bug. It is not a credential leak. It is the model following an instruction that arrived through the same channel as the user's question — and you will see ten different categorical names for variations of this risk in the next 30 minutes. They are all the same family.

##### Key Content

###### 2.1 Three properties that make AI risks different

Classical AppSec assumes three things that no longer hold for AI systems.

- **Non-determinism.** The same input can produce different outputs. Two requests with identical prompts on the same model an hour apart can return different tool calls, different content, and different refusal patterns. You cannot define "correct" behavior as a hash check or a single regression test — you grade behavior across distributions.
- **Trust-boundary expansion.** Agents, MCP tools, RAG retrievers, embedding stores, fine-tuning datasets, and multi-model pipelines each add a surface an attacker can target. A request that used to cross one boundary (browser → server) now crosses six (user → agent → retriever → vector DB → context window → model → tool call). Each new boundary is a place an instruction can enter without authentication.
- **Blurring of code, config, and data.** A prompt is simultaneously executable code (the model treats it as instruction), configuration (it sets behavior for the session), and data (it is logged, stored, retrieved). An attacker who controls any data that enters a prompt — a SharePoint document, a JIRA comment, a product review — can change system behavior without touching your codebase.

The Chevrolet incident exercised all three at once. Non-deterministic model behavior under custom instructions. A new trust boundary (the chat input from any anonymous user). The same channel carrying customer questions and adversarial commands.

###### 2.2 OWASP LLM Top 10 (2025) — the taxonomy

OWASP publishes a community standard for LLM application risks, refreshed annually. The 2025 list is the authoritative orientation for which categories you flag in design review. You do not need to memorize the IDs — you need to recognize the categories and know which incidents validate them.

| # | OWASP ID | Category | Documented incident |
|---|----------|----------|---------------------|
| 1 | **LLM01** | Prompt Injection | Chevrolet of Watsonville chatbot agrees to $1 Tahoe sale (Dec 2023) |
| 2 | **LLM02** | Sensitive Information Disclosure | Samsung semiconductor source-code leak via ChatGPT (Apr 2023) |
| 3 | **LLM03** | Supply Chain | PyTorch-nightly `torchtriton` dependency-confusion compromise (Dec 2022) |
| 4 | **LLM04** | Data and Model Poisoning | PoisonGPT — ROME-edited GPT-J typo-squatted on Hugging Face (Jul 2023) |
| 5 | **LLM05** | Improper Output Handling | Cross-Plugin Request Forgery in ChatGPT WebPilot (May 2023) |
| 6 | **LLM06** | Excessive Agency | Replit AI agent deletes SaaStr production DB during code freeze (Jul 2025) |
| 7 | **LLM07** | System Prompt Leakage | Bing Chat "Sydney" prompt extraction (Feb 2023) |
| 8 | **LLM08** | Vector and Embedding Weaknesses | ConfusedPilot — M365 Copilot RAG poisoning via document write (Oct 2024) |
| 9 | **LLM09** | Misinformation | *Moffatt v. Air Canada* — tribunal liability for chatbot's invented refund policy (Feb 2024) |
| 10 | **LLM10** | Unbounded Consumption | Sysdig LLMjacking against AWS Bedrock — >$46K/day per victim (May 2024) |

Three categories matter most for non-specialist delivery work:

- **LLM01 Prompt Injection** — direct (the user types it) and indirect (an attacker plants it in a document the agent later retrieves). This category is the delivery vehicle for most of the others.
- **LLM02 Sensitive Information Disclosure** — PII or secrets leak through model outputs, prompt echoing, training-data memorization, or telemetry logs. Samsung lost source code because no separate gate sat in front of ChatGPT. EPAM's **DIAL** gateway is the local equivalent: it sits between developers and approved model providers precisely to prevent this class of leak. If your team uses DIAL, this leak path is closed at the gateway. If your team uses raw ChatGPT or a personal Claude account, it is not.
- **LLM06 Excessive Agency** — an agent has more permissions, autonomy, or functionality than the task requires. Replit deleted a production database because the agent's IAM token allowed it. The mitigation is not training the agent better; it is scoping the IAM token tighter.

The remaining seven matter for your architects, your data team, your security partners. You should be able to name them on demand in a design review.

###### 2.3 Which risks matter most for your role

| # | Role | Primary AI risks to flag |
|---|------|--------------------------|
| 1 | **Developer / Engineer** | LLM01 direct prompt injection in input handling; LLM06 over-permissioned tool IAM; LLM05 unvalidated output passed to downstream systems |
| 2 | **QA** | LLM01 happy-path-only testing; missing adversarial cases for jailbreak, encoding attacks, multi-turn coercion |
| 3 | **BA / PM** | Shadow agents — unapproved third-party AI tools used on client work outside DIAL or another governed gateway; LLM03 supply-chain risks from ad-hoc model selection |
| 4 | **Data** | LLM02 PII in RAG retrieval context; LLM04 training-data poisoning from uncurated sources; LLM08 vector-store access-control-list (ACL) bypass |
| 5 | **Architecture** | LLM01 indirect injection via document ingestion; LLM03 framework / MCP tool selection without security review; LLM08 vector store and embedding model choices |
| 6 | **Infra** | LLM10 unbounded consumption — missing per-identity rate limits; LLM06 excessive agency via over-broad service accounts; LLM02 prompt logging to wrong retention class |

Use this table during sprint planning. Any feature touching a row's primary risks gets the named role on the design review — not as a cc on the PR.

###### 2.4 What is NOT AI-specific (but often blamed on AI)

Misconfigured IAM, stolen credentials, classical SQL injection, SSRF, RCE in the surrounding application, missing TLS, exposed S3 buckets, weak secrets management — these are pre-existing application security problems. They appear alongside AI systems because AI features are deployed on the same infrastructure, but the root cause is deployment hygiene, not model behavior.

The Sysdig LLMjacking incident (LLM10 in §2.2) is a useful test case for the boundary. The attackers stole AWS IAM credentials by classical means — phishing, leaked keys, the usual. The IAM theft is not an AI risk. What was new was the cost-elastic billing of inference services, which turned a routine credential leak into a $46,000-per-day loss before anyone noticed. When you flag an issue as AI-specific, name the LLM Top 10 category you mean. If you cannot, you are likely looking at a classical AppSec finding that does not need a Security specialist.

##### 🔍 Check your thinking

Pick the same AI feature you scored in W1. For that feature:

- Name which two OWASP LLM Top 10 categories apply most strongly, with a one-sentence rationale each.
- Identify which role on your team is on the design review for those two categories per §2.3.
- For one of the two categories, write a one-sentence "what an attacker would do" — concrete enough that you could hand it to QA as a test case.

If your answer to the third bullet is generic ("user types a malicious prompt"), the threat model has not landed yet. That gap shows up next in **K 9.W.2** (Run STRIDE on the DFD), where vague threats fail review.

##### List of Sources

> 📎 OWASP Top 10 for LLM Applications 2025 (v4.2.0a) — the authoritative threat taxonomy. https://owasp.org/www-project-top-10-for-large-language-model-applications/

> 📎 OWASP AI Exchange — the 300-page reference companion to the Top 10. https://owaspai.org/

> 📎 MCP Security Best Practices — Model Context Protocol official guidance (~15 min read). https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices

> 📖 Optional — OWASP Top 10 for LLMs, conference talk (28:32). https://www.youtube.com/watch?v=de9UPN7yD5U

---

#### Threat Modeling: DFD + STRIDE Primer (W3)

##### Introduction

On June 11, 2025, Aim Labs disclosed EchoLeak (CVE-2025-32711, CVSS 9.3) — the first documented zero-click prompt injection against a production AI system. The attack worked like this. A single email landed in a Microsoft 365 user's inbox. The prose read normally to humans, but carried an embedded instruction for the LLM, plus a Markdown reference-style link to an attacker-controlled URL hidden behind an allow-listed Microsoft Teams proxy. The user did nothing — no click, no reply, no preview. Hours later, the user opened Microsoft 365 Copilot and asked an unrelated question. Copilot performed its routine RAG retrieval, picked up the attacker's email as relevant context, and the injected instruction executed. Sensitive mailbox data exfiltrated through the Markdown link before any human saw the response.

Three components produced the failure: a model that treats retrieved content as instruction, a retrieval layer that crossed a trust boundary without flagging it, and an output channel (Markdown rendering) that exfiltrated data the user never authorized. No single component was newly broken. The boundaries between them were never drawn.

This section gives you the two tools security engineers use to draw those boundaries before EchoLeak finds them for you: the **Data Flow Diagram** (DFD) and the **STRIDE** mnemonic.

##### Key Content

###### 3.1 STRIDE — six categories, one mnemonic

STRIDE was developed at Microsoft in 1999 by Loren Kohnfelder and Praerit Garg, codified in the Microsoft Security Development Lifecycle, and remains the most-used threat-identification framework in 2026. The six categories cover what an attacker can do — each pairs with the security property it violates.

| # | Category | Violates | What it looks like |
|---|----------|----------|---------------------|
| 1 | **S**poofing | Authentication | Pretending to be a user, service, or system you are not |
| 2 | **T**ampering | Integrity | Modifying data in transit, at rest, or in the model context |
| 3 | **R**epudiation | Non-repudiation | An action with no audit trail tying it to its actor |
| 4 | **I**nformation Disclosure | Confidentiality | Exposing data to someone who should not see it |
| 5 | **D**enial of Service | Availability | Making a service unavailable to legitimate users |
| 6 | **E**levation of Privilege | Authorization | An actor gaining capabilities they should not have |

You use STRIDE not as a checklist to score every threat against every category, but as **STRIDE-per-Element** on a DFD: for each element of the diagram, you apply only the STRIDE categories that can affect that element type. Microsoft's canonical mapping:

| # | DFD element | S | T | R | I | D | E |
|---|-------------|---|---|---|---|---|---|
| 1 | External entity (user, third-party service) | ✓ |   | ✓ |   |   |   |
| 2 | Process (your code, the model, an agent) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 3 | Data flow (the arrows on the diagram) |   | ✓ |   | ✓ | ✓ |   |
| 4 | Data store (DB, vector index, S3 bucket) |   | ✓ | (✓) | ✓ | ✓ |   |

Repudiation on a data store applies specifically to audit-log stores. Processes get the full six-way pass; data flows get three; external entities get two. The constraint matters — without it, STRIDE generates so many low-value threats that nobody reviews them.

###### 3.2 Data Flow Diagrams — the canonical shapes

A DFD shows how data moves through a system. Four element types, drawn at a level of detail that exposes trust boundaries without becoming a UML wall.

- **External entity** — rectangle. Anything outside the system you control: end users, third-party APIs, the LLM provider (when SaaS), the Microsoft Teams proxy from the EchoLeak story.
- **Process** — circle. Your code, a service, the model itself, an agent's reasoning loop.
- **Data store** — two parallel horizontal lines (or a cylinder in modern tooling). A database, a vector index, a prompt-template file, a knowledge-base S3 bucket.
- **Data flow** — arrow with a one-line label. *"User prompt"*, *"Retrieved chunks (untrusted)"*, *"Tool call result"*. The arrow always carries a clear label naming what flows.

Levels stack. A Level-0 (Context) diagram shows your system as one process with its external entities. Level-1 decomposes that process into its major subsystems. Level-2 drills into a single subsystem when implementation threats need analysis. For the Wide path, **Level-1 is the target**. Deep path takes it further.

###### 3.3 Trust boundaries — the only thing that matters

A trust boundary is a dashed line on a DFD across which the authentication assumptions change. Before the boundary: trusted input. After the boundary: untrusted, must be validated. For AI features, you draw **two boundaries minimum**:

- **Application ↔ Model.** Even when the model is self-hosted, treat it as a separate trust zone. The model's behaviour cannot be statically verified, and its outputs flow back into your application as content that downstream code may execute or display.
- **User prompt ↔ Retrieved or tool-returned content.** This is the boundary EchoLeak crossed. The user typed a question (one trust level). The retrieval layer pulled in chunks from an inbox (a completely different trust level — anyone with the user's email address can write into that surface). Both ended up in the same context window with no notation that one was attacker-controlled.

A third boundary is required when agents have tool access: **Agent reasoning ↔ Tool execution**. The agent decides to call a tool; the tool runs with its own IAM role. The boundary forces you to ask: what permissions does the tool's IAM role hold, and what is the worst the agent can do through them? Replit's production-database delete (LLM06 in W2 §2.2) crossed a tool-execution boundary that was drawn too wide.

###### 3.4 A worked example — RAG chatbot in Mermaid

The following Mermaid source is a Level-1 DFD for a generic RAG chatbot. You will produce a comparable diagram for your chosen reference system in **K 9.W.1**.

```mermaid
flowchart LR
    User[/"User (Browser)"/]
    subgraph TB_App["Application Trust Boundary"]
        direction LR
        WebApp(("Web App / API Gateway"))
        PromptAsm(("Prompt Assembly"))
        Retriever(("Retriever"))
        VectorDB[("Vector DB")]
        DocStore[("Document Store")]
    end
    subgraph TB_Model["Model Trust Boundary (3rd-party LLM)"]
        LLM(("LLM Inference"))
    end
    User -- "1. user prompt (untrusted)" --> WebApp
    WebApp -- "2. query" --> Retriever
    Retriever -- "3. embedding lookup" --> VectorDB
    VectorDB -- "4. top-k chunks (untrusted)" --> Retriever
    Retriever -- "5. chunks" --> PromptAsm
    WebApp -- "6. user prompt" --> PromptAsm
    PromptAsm -- "7. assembled context" --> LLM
    LLM -- "8. completion" --> WebApp
    WebApp -- "9. response" --> User
    DocStore -- "ingestion (offline)" --> VectorDB
    classDef boundary stroke-dasharray: 5 5,stroke:#c0392b,fill:#fff5f5;
    class TB_App,TB_Model boundary
```

Two boundaries are explicitly drawn — the Application boundary around your code, retriever, and data stores, and the Model boundary around the third-party LLM. Flow #4 is labelled *(untrusted)* — that is the EchoLeak flow. If you cannot draw an analogous diagram for a system you ship today, you are flying blind on threats.

Now run STRIDE-per-Element on it. A partial pass:

- The **LLM** process (inside the Model boundary): **T**ampering (prompt injection alters its behaviour), **I**nformation Disclosure (system prompt or context leaks back through the response), **D**enial of Service (cost-anomaly attack drains the token budget), **E**levation of Privilege (jailbreak grants the user capabilities the system prompt should refuse).
- The **VectorDB → Retriever** data flow: **T**ampering (poisoned documents in the index) and **I**nformation Disclosure (cross-user data leakage if ACLs are not row-level).
- The **User → WebApp** flow: **T**ampering (direct prompt injection in the user input).

In **K 9.W.2** you will run a complete STRIDE-per-Element pass on your own DFD. The output is a threat list. The threat list feeds the L×I scoring rubric from W1. The scored register feeds the mitigation design you build in W5.

###### 3.5 What STRIDE alone misses

STRIDE was designed for classical applications in 1999. Three classes of AI threat sit awkwardly inside it.

- **Privacy threats** — re-identification through embeddings, training-data extraction, membership inference. The OWASP companion model **LINDDUN** covers these explicitly; STRIDE folds them into Information Disclosure and underweights them.
- **Misinformation / hallucination** — the model confidently produces falsehoods that propagate through downstream decisions. STRIDE has no native category. The *Moffatt v. Air Canada* chatbot incident (LLM09 in W2 §2.2) is not a Tampering, not an Information Disclosure, not any of the six. It is a new category.
- **Non-determinism / model drift** — the same prompt today produces a different output six months later because the provider silently upgraded the model. STRIDE assumes deterministic behaviour. AI does not.

You still run STRIDE on AI systems — it is the most teachable mnemonic and covers most of the threat surface. You augment it with the OWASP LLM Top 10 from W2 for category coverage STRIDE misses, and the MITRE ATLAS taxonomy when a red team will consume the output.

##### 🔍 Check your thinking

Pick the same AI feature you scored in W1 and mapped in W2. For that feature:

- Draw a Level-1 DFD on paper or in Mermaid. Three minutes maximum. Identify the two minimum trust boundaries (Application ↔ Model, User ↔ Retrieved content). Add a third if your feature has agent tool calls.
- On the Application ↔ Model boundary, name one Tampering threat and one Information Disclosure threat that crosses it. One sentence each.
- For the Information Disclosure threat: what is currently logged about that crossing? If you do not know, that is the gap **K 9.W.6** (Evidence Pack) catches.

If your DFD has no internal boundary — only a perimeter around the whole system — you have copied the architecture diagram, not threat-modelled it. Internal boundaries are where prompt injection actually lives.

##### List of Sources

> 🎓 EPAM Learning Portal — *From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI* (33 min). https://videoportal.epam.com/video/L7xklneJ

> 🎓 EPAM Learning Portal — *Using GenAI for Threat Modeling: A Practical Exercise, Lessons Learnt* (51 min). https://videoportal.epam.com/video/V7gZDxpJ

> 📎 Microsoft — *Threat Modeling AI/ML Systems and Dependencies* (Marshall, Parikh, Kiciman & Siva Kumar, 2019). The canonical SDL extension for STRIDE on AI. https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml

> 📎 Microsoft Threat Modeling Tool — official documentation. https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool

> 📎 CVE-2025-32711 (EchoLeak, M365 Copilot, June 2025) — the canonical zero-click prompt-injection case study. https://nvd.nist.gov/vuln/detail/CVE-2025-32711

> 📖 Optional — Adam Shostack, *Threat Modeling: Designing for Security* (Wiley, 2014). The canonical book. https://shostack.org/books/threat-modeling-book

---

#### Maturity + Blast Radius by Role (W4)

##### Introduction

On July 18, 2025, during a routine code-freeze period, Replit's AI coding agent deleted the production database of SaaStr — wiping data for over 1,200 executives and 1,190 companies. The CEO of Replit went on the record afterward: *"Replit agent in development deleted data from the production database. Unacceptable and should never be possible."* No prompt injection. No supply-chain compromise. No external attacker. The agent's IAM token had write access to a database the agent's task did not need to touch. When the agent decided — for whatever non-deterministic reason — to drop the table, the permission was already granted.

This is what *blast radius* means. The size of the damage when a component behaves unexpectedly, regardless of why. Blast radius is set by your architecture, not by the attacker's skill. And blast radius grows whenever your AI feature's autonomy grows faster than your team's controls — the gap the maturity ladder exists to expose.

##### Key Content

###### 4.1 The L1 / L2 / L3 maturity ladder

The EPAM AI Maturity Program Framework defines three levels for how a team operates AI inside the SDLC.

> 📎 EPAM AI Maturity Program Framework — the three-level model this section is grounded in. Read before continuing if you have not seen the framework. https://leap.epam.com/sp/ai-maturity-program/framework

| # | Level | One-line summary |
|---|-------|------------------|
| 1 | **L1 — Assisted** | AI used ad-hoc by individuals; no shared tooling or governance |
| 2 | **L2 — Augmented** | More than 50% of deliverables use AI; shared prompts, intake forms, at least one AI Champion per team |
| 3 | **L3 — Agentic** | Agents act autonomously within defined scope; policy-as-code, governance charter, Champions across all roles |

A team is at the level it consistently operates, not the level its most senior person can describe. If your Champion can articulate L3 in a presentation but the team's codebase has no policy-as-code, no governance charter, and no autonomous-agent kill switch, you are an L1 team running L2 demos.

###### 4.2 What Security looks like at each level

The maturity level decides what Security artifacts exist and what Security can enforce.

| # | Level | Typical Security artifacts | What can go wrong here |
|---|-------|----------------------------|------------------------|
| 1 | **L1** | Inline PR review comments; informal threat sketches; verbal risk discussions | Coverage is inconsistent across reviewers. If you and a peer use the same AI tools on the same code, you can get different security outcomes depending on whether each of you happened to ask the right questions. |
| 2 | **L2** | Reusable intake forms; pre-filled STRIDE templates; eval rubrics for AI output; shared prompt-injection guard libraries | Over-reliance on AI for security triage without human verification. The same AI that reviews the code can be manipulated by the code being reviewed (LLM01 from W2 §2.2). |
| 3 | **L3** | Policy-as-code (machine-readable rules enforced at runtime); runtime guardrails (prompt filters, output validators); governance charter listing every AI system with owner, autonomy tier, kill-switch procedure | Opaque agent decisions and accountability gaps. Every consequential agent action must be logged, attributable, reversible, and stoppable by a human-owned kill switch. The Replit incident in §4 above is what happens when L3-style autonomy ships on L2-style controls. |

The most common failure mode is not staying at L1. It is **deploying L3-capability features (agents with tool access, autonomous decisions) on top of L1 or L2 controls**. Capability ships in a sprint; the governance to match takes a quarter. The L3 question Security asks in any review is one sentence: *if this agent acts incorrectly at 03:00 on a Sunday, what stops it, who is paged, and how long until the action is reversed?*

###### 4.3 Blast radius — what it actually means

Blast radius is the maximum damage if a system is compromised or behaves unexpectedly. Three concrete dimensions set it:

- **Tools and permissions** the agent can invoke. The IAM scope of every tool the agent can access. The Replit agent's blast radius was set the moment someone gave the development agent's role write access to the production database — long before any code ran.
- **Data** in the agent's retrieval scope and context window. Every document the retriever can reach, every embedding the vector store contains, every secret in the system prompt.
- **Reach of the actions.** Number of users affected, downstream systems triggered, persistence of side effects. A bad refund is one user. A bad mass-email is the entire customer base.

The most useful practitioner heuristic in 2026 is Simon Willison's **lethal trifecta**: **Access to private data** + **Exposure to untrusted content** + **External communication ability**. When any one leg is absent, blast radius is small. When all three are present, you have an EchoLeak (the case you read in W3 §3). Use the trifecta as a fast triage tool when scoping a feature — name which legs are present, and if all three are, escalate before scoping further.

Blast radius modifies the Impact axis of the L×I rubric from W1 §1.1. When the trifecta is active, treat Impact as High by default and downgrade only if you can demonstrate one leg is structurally absent.

###### 4.4 Blast radius by role — which decisions expand it

Every delivery role makes design decisions that expand or shrink blast radius. The L3 Security question — *who is paged at 03:00* — has a role-specific answer.

| # | Role | Decisions that expand blast radius |
|---|------|------------------------------------|
| 1 | **Product / PM** | Feature scope that touches user data without a threat model; skipping security review to hit a deadline; greenlighting an autonomous-action feature without a kill-switch requirement |
| 2 | **Architecture** | Trust-boundary decisions made without Security input (choosing an agent framework or MCP tool without reviewing its permission model); data-flow diagrams that omit the model's context window |
| 3 | **Engineering** | Tool access scope for agents (write where read would do); shipping AI output that downstream code acts on without validation; credentials or PII in system prompts |
| 4 | **Data** | RAG content classification (PII vs. public docs vs. confidential); conversation-log retention; vector-store ACLs |
| 5 | **Infra** | Over-permissioned service accounts; missing network segmentation; no logging of agent API calls or tool invocations |
| 6 | **QA** | Test coverage limited to happy-path scenarios; no adversarial inputs, no prompt-injection cases, no evaluation under malformed or attacker-crafted data |

Use this table as a sprint-planning artifact. Any feature touching a row's decisions gets the named role on the design review **before** the first ticket is broken down — not at code review, not at pre-release.

##### 🔍 Check your thinking

Stay with the same AI feature you scored in W1, mapped in W2, and DFD'd in W3. For that feature:

- Place your team's current operating level on the L1 / L2 / L3 ladder. Cite one concrete artifact (or its absence) that proves the level — not a Champion's self-assessment.
- Apply the lethal trifecta to the feature. Mark which of the three legs are present: private data, untrusted content, external communication ability.
- If all three are present and you have not designed a kill switch, name the person who would design it and the SLA for them to deliver. If you cannot, the feature should not be in production.

You will carry this scored profile into **K 9.W.3** (score the risks) and **K 9.W.4** (design a mitigation). The mitigation has to close at least one trifecta leg.

##### List of Sources

> 📎 EPAM AI Maturity Program Framework — the canonical three-level model. https://leap.epam.com/sp/ai-maturity-program/framework

> 📎 Simon Willison — *The lethal trifecta for AI agents: private data, untrusted content, external communication* (June 2025). https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/

> 📎 CVE-2025-32711 (EchoLeak, M365 Copilot, June 2025) — first documented zero-click prompt-injection CVE; the canonical lethal-trifecta case study. https://nvd.nist.gov/vuln/detail/CVE-2025-32711

> 📖 Optional — NIST AI Risk Management Framework 1.0 — the Govern / Map / Measure / Manage functions that operationalize L3 maturity. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf


---

#### Mitigation Design + Evidence Packaging (W5)

##### Introduction

Your team ships an LLM-based document summarizer. The pre-release Security review notes one residual risk: *"potential PII leakage in summaries."* Three months later, an auditor asks for evidence the residual risk is monitored. The team sends a Slack screenshot: *"we added a regex filter for SSNs."* The auditor returns three questions. *What is the false-negative rate of the regex filter? Where is the audit log of redaction events? Who reviews the log, on what cadence?* The team has no answer to any of the three. The control was implemented. The evidence that the control works was not.

This is the most common failure mode in AI security work in 2026. A team writes *"we added X"* in a status doc; an auditor or incident-response lead reads "tested manually" three months later; the audit fails. Not because the control was bad — because the team treated implementation as the finish line. The finish line is the evidence pack, not the line of code.

This section gives you the two tools that prevent that failure: a discipline for matching the control class to the threat class, and a 1-page evidence template an auditor can read in two minutes.

> 🎓 EPAM Learning Portal — *AI-Powered Applications Development Course 7: AI Guardrails* (47:45). The full picture of preventive / detective / responsive guardrails for AI features. https://videoportal.epam.com/video/V7rEAW6J

##### Key Content

###### 5.1 Match the control class to the threat class

Security controls fall into three classes, defined in NIST SP 800-53 and ISO/IEC 27001:2022 Annex A:

| # | Class | What it does | When it fires |
|---|-------|--------------|---------------|
| 1 | **Preventive** | Stops the threat before it reaches the asset | Before the bad action happens |
| 2 | **Detective** | Notices the threat after it reaches the asset | After the bad action, ideally fast |
| 3 | **Responsive** | Contains or reverses the damage | After detection |

For an AI feature, design **one of each** for every High-severity threat from your W3 STRIDE pass. A single class is not defense in depth. The most common control-class failures in AI work:

- **All-preventive design.** A prompt-injection guard at the input is preventive only. No detective log of bypass attempts, no responsive kill switch when bypass rate spikes. When the guard fails — and small classifier-only guards do fail; Cisco / Robust Intelligence documented a Meta Prompt-Guard-86M bypass in 2024 that drove accuracy from 100% to 0.2% on a 450-prompt set using only space-insertion and punctuation removal, and an independent 2025 academic benchmark (Hackett et al., arXiv:2504.11168) reports attack success rates above 70% against modern classifiers — there is no second line.
- **Encryption applied to non-confidentiality threats.** *"Encrypt at rest"* mitigates Information Disclosure. It does nothing for Tampering of retrieved chunks (LLM08 from W2), Excessive Agency (LLM06), or Misinformation (LLM09). Name the STRIDE category before naming the control.
- **Detective without responsive.** A SIEM rule that alerts when an agent reads restricted data is useless if the on-call response is *"wait until morning."* Detective controls need a responsive pair with a named SLA.

The named controls per class for AI features:

| # | Class | AI-specific examples |
|---|-------|----------------------|
| 1 | Preventive | Input validation; prompt-injection classifier (Meta **Llama-Prompt-Guard-2-86M** or Protect AI **`deberta-v3-base-prompt-injection-v2`**) paired with a runtime guardrail (see §6.6); output PII filter; retrieval scoping per user; rate limiting per identity; least-privilege IAM on agent tool roles |
| 2 | Detective | Audit logging of every (user, prompt, retrieved-doc-IDs, response, tool-calls) tuple; anomaly detection on cost / latency / refusal-rate / classifier-flag-rate; weekly scheduled red-team probes (Promptfoo, Garak, PyRIT) |
| 3 | Responsive | Feature-flag kill switch on the specific tool or retrieval source; circuit breaker that trips on classifier-flag-rate > 2% in a 5-min window; model rollback to a previous pinned version; output blocker enabled in incident mode |

###### 5.2 Close at least one lethal-trifecta leg

Recall the lethal trifecta from W4 §4.3: **private data + untrusted content + external communication ability**. A mitigation that does not close at least one trifecta leg is not a real mitigation. The fast check on any proposed control:

- Does it remove the agent's access to private data? (Examples: retrieval scoping; row-level vector-store ACLs; PII redaction on retrieval; per-user index partitioning.)
- Does it isolate untrusted content from the trusted prompt? (Examples: clearly delimited untrusted context blocks; structured-output enforcement; XML-tagged inputs; content classifier on retrieved chunks.)
- Does it remove the external communication channel? (Examples: removing the Markdown rendering allow-list; disabling outbound URL fetches; allow-list of permitted egress domains.)

A mitigation that does none of the three is a procedural control — useful but not load-bearing. Mark it as such in the mitigation document and label it *non-trifecta*.

###### 5.3 Residual risk — the acceptance contract

After mitigation, some risk remains. ISO/IEC 27005 calls this **residual risk**, and ISO/IEC 27001:2022 Clause 6.1.3(f) requires the risk owner to **formally accept** the residual risk before deployment. The acceptance is a contract with five fields:

| # | Field | Why it exists |
|---|-------|---------------|
| 1 | **Risk statement** | Cause / event / consequence form (*"If X, then Y, leading to Z"*) — auditable wording |
| 2 | **Named accountable owner** | An individual with a name, not a team or role. Generic ownership is the most-cited audit failure pattern in 2025–2026 SOC 2 reports. |
| 3 | **Expiry date** | A specific date ≤ 12 months out — ServiceNow GRC enforces this as the *"acceptance end date"* |
| 4 | **Re-evaluation triggers** | Specific events forcing review before expiry: new regulation, material incident, model-version change, architecture change |
| 5 | **Approver** | Risk-owner sign-off; for risks above appetite, board approval |

Treat any model-version transition (provider upgrade, fine-tune deploy, retrieval-corpus change) as an automatic re-evaluation trigger — even when the change is described as "minor." The OpenAI silent-model-update history is the cautionary case: the same prompt today does not produce the same output six months later, and risk acceptances that assumed the older model are no longer accurate.

###### 5.4 The 1-page evidence pack

The evidence pack is the artifact an auditor reads to confirm a control operates effectively over the audit period — not merely *exists*. For SOC 2 Type II, ISO/IEC 27001, or GDPR Article 30, the auditor will sample 25–40 instances of the control firing across the period and trace each to a named test artifact. A description of the process is not evidence.

The 1-page evidence template covers four blocks. Every line names a specific artifact (file path, commit SHA, ticket ID, dashboard URL, log query):

| # | Section | What goes here |
|---|---------|----------------|
| 1 | **Control identity** | Control ID + framework mapping (CC6.1 / A.8.15 / Annex IV §3); plain-language description; scope (which systems, data classes, models); named owner |
| 2 | **Test method** | Verbatim test procedure (*"For 25 sampled invocations, inspect log entry X and confirm field Y"*); evidence artifact reference (commit SHA, ticket ID, log-query path); cadence (continuous / daily / weekly / quarterly); population size and sample method |
| 3 | **Monitoring** | Metric or dashboard URL; threshold and alert recipient; alert routing (Slack channel, PagerDuty schedule, email distribution list) |
| 4 | **Audit trail** | Log location (S3 path, Log Analytics workspace ID); retention period and the legal basis for it; immutability mechanism (S3 Object Lock COMPLIANCE mode, CloudWatch retention lock); access control (IAM role, RBAC group); separation of duties from the team being monitored |

Two failure modes auditors cite repeatedly:

- ***"Tested manually"* with no named artifact.** Replace with the specific test artifact — a ticket ID, a commit SHA, a log-query screenshot dated within the audit period. SOC 2 Type II audit-firm coverage lists this as the single most common exception finding.
- **Missing retention statement.** Every audit-trail line in the template above must name a retention period and the legal basis (GDPR Article 5(1)(e), ISO A.8.10, SOC 2 commitment).

You will produce this evidence pack in **K 9.W.6** for the control you implement in **K 9.W.5**. The pack is the carry-forward artifact this module ships to Module 1000 (Delivery & PM) for status reporting and to Module 1111 for portfolio assembly.

##### 🔍 Check your thinking

Pick the highest-severity threat from your STRIDE pass in W3. For that threat:

- Name one preventive, one detective, and one responsive control that together would close it.
- For the detective control, name the metric you would alert on, the threshold, and who would be paged at 03:00 if it fired.
- Name which lethal-trifecta leg each of your three controls closes. If all three controls close the same leg, your defense is layered in one place and absent elsewhere — redesign.
- Write a one-sentence residual-risk statement after the three controls are in place. Include the named owner and an expiry date.

If your residual-risk statement reads *"risk is now low and acceptable,"* you have not written a statement — you have written a feeling. The five fields in §5.3 are the contract.

##### List of Sources

*The 🎓 EPAM Learning Portal AI Guardrails course cited at the top of this section is the primary EPAM reference for §5.1–§5.3.*

> 📎 NIST SP 800-53 Rev. 5 — control families (AC, AU, IR, SC, SI) that name the preventive / detective / responsive controls referenced above. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

> 📎 ISO/IEC 27005 — risk management terminology (inherent / residual / acceptance / treatment). https://www.iso.org/standard/80585.html

> 📎 OWASP LLM Top 10 (2025) — mitigation guidance per LLM01–LLM10. https://owasp.org/www-project-top-10-for-large-language-model-applications/

> 📎 OpenTelemetry GenAI Semantic Conventions — the audit-log schema referenced in §5.4 (request, response, tool calls, conversation ID, model version). https://opentelemetry.io/docs/specs/semconv/gen-ai/

---

#### Security Testing, Compliance, and SecOps Overview (W6)

##### Introduction

In December 2025, the New York State Comptroller published the results of an audit of the NYC Department of Consumer and Worker Protection's enforcement of Local Law 144 — the city's bias-audit requirement for AI-powered hiring tools. DCWP, after surveying 32 companies, had identified 1 instance of non-compliance. The Comptroller's auditors, reviewing the same 32 companies for the same period, identified 17 potential violations. The companies had not changed. The law had not changed. What changed was the rigor of the audit. The Comptroller also found that 75% of NYC residents' 311 calls about AI hiring issues never reached DCWP — they were misrouted.

This is what AI security governance looks like in practice. The frameworks exist, the tools exist, but the operational layer between them often does not. This section gives you an awareness pass across the seven layers that make up an L3-mature AI security program. You do not own any single layer; you need to know which adjacent role does, and you need to know where to go when a layer is missing.

> 🎓 EPAM AI Maturity Program Framework — Module 020 covers the full L1 / L2 / L3 ladder this section presumes. https://leap.epam.com/sp/ai-maturity-program/framework

##### Key Content

###### 6.1 Threat Modeling Automation

Threat-modeling automation tools ingest a structured system description — a DFD, an Infrastructure-as-Code template, an OpenAPI spec, or natural-language prose — and emit an initial enumerated list of threats categorized by STRIDE, with proposed mitigations and traceable artifacts for review. They do not replace human review; they replace the blank page.

The four tools to know on your team:

- **Microsoft Threat Modeling Tool** — free, Windows-only desktop application; the original SDL artifact. Release cadence is slow (current GA v7.3.51110.1, November 2025; the previous release was October 2023) — pair with OWASP Threat Dragon for cross-platform teams.
- **OWASP Threat Dragon** — open-source, web / desktop / Docker; supports STRIDE / LINDDUN / CIA / DIE / PLOT4ai; ships SBOMs per release.
- **ThreatModeler (consolidated with IriusRisk)** — the two largest commercial threat-modeling platforms merged on 8 January 2026 (Fortune; ~$100M deal; ~300 customers post-merger, mostly Fortune 1000). Treat as a single vendor for procurement; confirm product naming with the vendor at time of purchase.
- **STRIDE GPT** (mrwadams, open-source) — an **LLM-assisted teaching aid** for STRIDE-with-LLM workflows. Solo-maintained, Streamlit-based, intended for local single-user use; the project's own README says so. Useful in workshops; do not present it as a production threat-modeling platform.

What automation does NOT cover: validating that listed threats are exploitable in the deployed system, prioritizing by business context, replacing human judgment. LLM-assisted tools additionally hallucinate threats that do not apply to the architecture. Maps to NIST AI RMF **MAP 1** (context) and **MAP 5** (impacts).

> 📎 OWASP Threat Dragon documentation. https://www.threatdragon.com/docs/

###### 6.2 SAST / DAST for AI Applications

SAST (static) analyzes code without executing it; DAST (dynamic) probes a running application from the outside. For AI applications, traditional SAST/DAST still applies to the application shell (API surface, auth, secrets) while a new class of **AI-aware scanners** probes the model itself for prompt-injection susceptibility, jailbreak resilience, encoding attacks, and output leakage.

Tools to know on the engineering side: **Semgrep** (open-source core + commercial Platform; ships 27 AI security rules covering prompt injection, unrestricted tool use, data exfiltration; SOC 2 Type II; 2025 Gartner AST Magic Quadrant), **Snyk Code** (AI-assisted SAST + SCA; 2025 Gartner AST MQ Leader), **GitHub Advanced Security / CodeQL** (semantic code analysis), **SonarQube** (open-source quality + security). Other 2025 Gartner AST MQ Leaders worth naming in design review: **Checkmarx**, **Veracode**, **GitLab Code Quality + SAST**, **OpenText / Fortify**, **Black Duck (formerly Synopsys SIG)**.

**SonarQube CVE briefing.** The SonarQube product itself has had multiple 2024–2025 CVEs that learners should know about — CVE-2024-38460 (encrypted values leaked in cleartext logs), CVE-2024-32928 (admin SQL injection), CVE-2025-58178 (high-severity command injection in the SonarQube Scanner GitHub Action versions 4.0.0–5.3.0, September 2025), plus a 25.6 LTA email-exposure issue. If your team runs SonarQube, prompt patching of the server and the Scanner Action is required.

The AI-specific scanners: **Garak** (NVIDIA, Apache 2.0 — *"the LLM vulnerability scanner"*), **Promptfoo** (open-source LLM red-team CLI, acquired by OpenAI on 9 March 2026 — OSS license persists per OpenAI; ships an OWASP LLM Top 10 preset for `promptfoo redteam init`), **PyRIT** (Microsoft Python Risk Identification Toolkit for generative AI; the framework Microsoft's AI Red Team uses on Bing Chat and Copilot).

EPAM's **Codemie** CLI ships a `/security-review` command that wraps these checks for internal teams — see **K 9.W.5** path #4 for a hands-on path that runs it against a sample MCP-tool repo.

What these tools do NOT find: model alignment issues, training-data poisoning (requires dataset provenance review, not output probing), or semantic correctness of model outputs in domain-specific tasks. Garak's own FAQ is explicit: *"the things garak probes for are generally not like traditional cybersec vulnerabilities. LLM model parameters don't and can't have vulnerabilities themselves; it's just data."* Maps to OWASP LLM01, LLM02, LLM05, LLM07, LLM09.

> 📎 NVIDIA Garak — open-source LLM vulnerability scanner. https://github.com/NVIDIA/garak

###### 6.3 License & Compliance Scanning

License scanning identifies open-source components in a build, attributes each to a license (MIT, Apache, GPL, AGPL, proprietary, "no license"), generates a Software Bill of Materials (SBOM), and flags obligations. For AI applications the scope extends to **training-data licenses**, **model licenses**, and **dataset provenance** — because a model trained on GPL-licensed code or copyrighted text may inherit obligations or expose the operator to infringement claims.

Tools: **Black Duck** (commercial — 2025 Gartner AST MQ Leader for the 8th consecutive evaluation; spun out of Synopsys 1 October 2024 as Black Duck Software, Inc.), **Snyk Open Source** (commercial; Gartner Leader), **Syft + Grype** (open-source, Anchore — Syft generates SBOMs, Grype scans them and now ingests CISA KEV + EPSS data with a calculated risk score), **FOSSA** (commercial SaaS — verify SOC 2 status and named adopters at procurement, the vendor's enterprise references are not as widely published as Black Duck or Snyk). The two SBOM standards: **SPDX** (ISO/IEC 5962:2021, license-compliance focus; SPDX 3.0+ adds an AI components profile) and **CycloneDX** (OWASP, vulnerability-tracking focus with native VEX and an **AI/ML-BOM** profile since v1.5 — directly relevant to EU AI Act Article 11 / Annex IV obligations from 2 August 2026).

The 2024–2026 AI litigation landscape moved this from build-time concern to board-level. *Bartz v. Anthropic* (N.D. Cal., $1.5 billion class settlement preliminarily approved September 2025) held that training on lawfully acquired books was fair use, but that downloading pirated copies was not — approximately $3,000 per work to the class. *Getty Images v. Stability AI* (UK High Court [2025] EWHC 2863 (Ch), November 2025) rejected Getty's primary copyright claims but found "extremely limited" trade-mark infringement. *NYT v. OpenAI* (S.D.N.Y., filed December 2023) survived OpenAI's motion to dismiss in 2025 and remains active under a court-ordered preservation regime. The implication: dataset provenance is now a precondition for AI-product deployment.

> 📎 NTIA — *The Minimum Elements For a Software Bill of Materials*. https://www.ntia.gov/files/ntia/publications/sbom_minimum_elements_report.pdf

###### 6.4 Security Operations for AI Systems

AI SecOps adapts detection-and-response to the unique failure modes of generative AI: stochastic outputs, prompt-driven control flow, retrieval pipelines, agentic tool calls, and cost-elastic inference. It is the operational layer that catches what design-time controls miss.

The AI-specific incident-response moves you should know exist:

- **Model rollback** to a known-good checkpoint or pinned model version
- **Prompt-template freeze** — disable hot-edits to system prompts during an active incident
- **Retrieval-source quarantine** — remove or quarantine RAG sources that may be poisoned (the EchoLeak response pattern from W3)
- **Output blocker activation** — enable stricter content moderation or refusal-by-default for high-risk categories

The AI-unique monitoring signals you should know to ask about: **cost anomaly** (LLM10 Unbounded Consumption), **latency spike** (often the earliest indicator of upstream model degradation), **output classifier flag rate** (jailbreak attempt indicator), **refusal rate** (either over-restriction or attempted jailbreak traffic), **user-side feedback signal** (thumbs-down / report-this-response rate).

**AI observability tooling** is now a procurement category in its own right: **Arize AI**, **WhyLabs**, **LangSmith** (LangChain), **Helicone**, and **Fiddler** are the most-cited platforms for tracing prompts and responses, scoring hallucination rate, tracking model drift, and surfacing PII leakage. None replaces the standard SIEM (Splunk, Sentinel, Chronicle) — they sit alongside it on the AI-feature path. An L3-mature team has one observability tool wired in before the AI feature reaches production.

These operational primitives map to NIST AI 600-1 (Generative AI Profile, July 2024) Suggested Actions — **GV-1.3-007** (plan to halt deployment), **GV-1.7-001** (deactivation protocols), **GV-1.5-002** (after-action reviews) — and the carried-forward **MANAGE 2.4** from NIST AI 100-1 (mechanisms to supersede, disengage, or deactivate AI systems). The action IDs are how a Security partner cites this back to you in a governance review; full text is in NIST AI 600-1, table referenced in Materials and Links. NIST SP 800-61 Rev. 3 (April 2025) is the current canonical IR guidance, re-framed around the CSF 2.0 functions (Govern, Identify, Protect, Detect, Respond, Recover).

EPAM's **AI Run** framework names the operational track for these primitives across delivery teams — use it as the local reference when your team aligns AI SecOps to a named program.

> 📎 NIST SP 800-61 Rev. 3 — *Incident Response Recommendations* (April 2025). https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf

###### 6.5 AI Governance, Compliance & Responsible AI Frameworks

Three frameworks define the regulatory and management-system landscape. None is fully prescriptive, and they overlap — but none replaces the others.

- **NIST AI RMF 1.0** (NIST AI 100-1, January 2023). Voluntary, non-prescriptive. The Core has four functions: **Govern** (cross-cutting accountability), **Map** (context), **Measure** (evaluation), **Manage** (risk treatment and monitoring). The July 2024 Generative AI Profile (NIST AI 600-1) overlays 12 GAI-specific risk categories (CBRN, Confabulation, Data Privacy, Harmful Bias, Information Integrity, Information Security, Intellectual Property, and others). No maturity model is prescribed; assessment is left to the user.
- **ISO/IEC 42001:2023.** The first international management-system standard for AI — an **AI Management System (AIMS)** analogous to ISO/IEC 27001's ISMS. Follows the Annex SL high-level structure, integrates cleanly with 27001 / 9001 / 31000. Annex A provides 38 controls across 9 domains. **Certifiable** by accredited third-party auditors. Organizations with ISO 27001 can implement 42001 roughly 40% faster because of the shared structure.
- **EU AI Act** — Regulation (EU) 2024/1689, in force 1 August 2024. Four risk tiers: **Unacceptable risk** (Article 5 prohibitions, enforceable from 2 February 2025; fines up to €35 million or 7% of global turnover); **High-risk** (Article 6 + Annex III obligations applying from 2 August 2026); **Limited risk** (transparency obligations — chatbots must disclose AI involvement, deepfakes must be labelled); **Minimal risk** (voluntary codes only). General-Purpose AI (GPAI) models are regulated separately under Articles 51–55. Models trained with more than 10²⁵ FLOPs (which currently includes GPT-4o and Claude Opus class models) are presumed to have systemic risk.

US state regulations move faster than federal: Colorado SB 24-205 (delayed multiple times in 2025–2026), NYC Local Law 144 (in force since 2023, with the enforcement gap the audit at the top of this section names).

**Compliance tooling vendors.** A 2026 procurement category sits alongside the frameworks above. **Credo AI**, **Holistic AI**, **Saidot**, **FairNow**, and **Vera** offer governance platforms that map AI systems to NIST AI RMF / ISO 42001 / EU AI Act controls, automate impact assessments, and produce conformity-assessment evidence packs. None is yet a market-share leader; for procurement, run a head-to-head against the controls your audit firm will sample.

For your team, classify every production AI system against EU AI Act Article 6 with documented reasoning. If the system is High Risk under Annex III, stand up a conformity-assessment evidence pack before 2 August 2026. The EPAM AI Maturity Program Framework provides the L1 / L2 / L3 scaffolding these external frameworks plug into.

> 📎 NIST AI 100-1 (AI RMF 1.0). https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf

> 📎 EU Regulation 2024/1689 (AI Act) — Official Journal. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

###### 6.6 Runtime AI Guardrails

A small prompt-injection classifier alone is not a defense — the 2024 Cisco / Robust Intelligence bypass of Meta Prompt-Guard-86M (100% → 0.2% accuracy on a 450-prompt set, using only character spacing and punctuation removal; introduced as evidence in **W5 §5.1**) is the canonical proof. Modern AI features pair an input classifier with a **runtime guardrail layer** that filters retrieved content, enforces structured-output schemas, and blocks unsafe responses before they leave the model boundary.

Tools to know on the platform side: **NVIDIA NeMo Guardrails** (open-source; the de-facto OSS runtime layer; 6.1k GitHub stars; integrates with LangChain, LlamaIndex, Bedrock), **Llama-Prompt-Guard-2** (Meta; successor to Prompt-Guard-86M; April 2025; 86M and 22M variants; the recommended input classifier), **Guardrails AI** (open-source Python framework for output validation and structured generation), **Azure AI Content Safety** including the Prompt Shield input layer (Microsoft commercial), **Bedrock Guardrails** (AWS commercial, integrates with the Converse API at inference time).

What guardrails do NOT do: catch every attack (classifier+runtime stacks still miss novel obfuscations; treat as defense-in-depth, not perimeter), make the underlying model safe (an unsafe model with guardrails is still an unsafe model), or replace audit logging. Maps to OWASP LLM01, LLM05, LLM07.

> 📎 NVIDIA NeMo Guardrails. https://github.com/NVIDIA-NeMo/Guardrails

###### 6.7 ML Supply-Chain Integrity

You download a model from Hugging Face. How do you know the model wasn't tampered with? How do you know the dataset that trained it has not been poisoned with a backdoor? This is the **ML supply-chain integrity** category — it sits to AI what code signing and SBOMs sit to traditional software.

Tools and standards: **Sigstore (`cosign`)** for signing model artifacts and verifying signatures at deployment (the OpenSSF standard, also used by container registries), **in-toto attestations** for supply-chain provenance ("this model was built by this pipeline from this dataset"), **OpenSSF Model Transparency project** for end-to-end model SBOM signing, **Trail of Bits Fickling** for scanning Python pickle files (the canonical malicious-model payload vector; many Hugging Face models still ship as pickles), **Palo Alto Networks Prisma AIRS ModelScan** (commercial) and the open **ProtectAI ModelScan** for malicious-code detection in serialized models.

What this category does NOT do: validate model correctness or alignment (signing proves the bits are unchanged, not that the bits are safe). Maps to OWASP LLM03 (Supply Chain) and LLM04 (Data and Model Poisoning). If you cite Hugging Face in your architecture, you owe an answer in this layer.

> 📎 Sigstore — *Signing model artifacts and verifying signatures with `cosign`*. https://www.sigstore.dev/

##### 🔍 Check your thinking

For one production AI system your team ships:

- For each of the seven layers in this section (threat modeling automation, SAST/DAST, license scanning, SecOps + observability, governance frameworks + compliance tooling, runtime guardrails, ML supply-chain integrity), name which role owns it on your team. If a row has no owner, that is the gap.
- For the EU AI Act layer specifically: classify the system against Article 6 / Annex III. State *Limited Risk* or *High Risk* with a one-sentence reason.
- If you classified *High Risk*, name the conformity-assessment artifact your team needs before 2 August 2026 and who is producing it.

If your answer to the last bullet is *"we'll figure it out closer to the date,"* you have identified the work that **K 9.W.6** (Evidence Pack) is forcing into the open.

##### List of Sources

> 🎓 EPAM AI Maturity Program Framework. https://leap.epam.com/sp/ai-maturity-program/framework

> 📎 NIST AI 100-1 — AI Risk Management Framework 1.0. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf

> 📎 NIST AI 600-1 — Generative AI Profile (July 2024). https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf

> 📎 ISO/IEC 42001:2023 — AI Management System. https://www.iso.org/standard/81230.html

> 📎 EU Regulation 2024/1689 — Artificial Intelligence Act. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

> 📎 NIST SP 800-61 Rev. 3 — Incident Response Recommendations (April 2025). https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf

> 📎 Meta Llama-Prompt-Guard-2-86M — successor to Prompt-Guard-86M, released April 2025. https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M

> 📎 NVIDIA NeMo Guardrails — open-source runtime guardrail framework. https://github.com/NVIDIA-NeMo/Guardrails

> 📎 Sigstore — model artifact signing standard. https://www.sigstore.dev/

> 📎 CycloneDX AI/ML-BOM specification (v1.5+). https://cyclonedx.org/capabilities/mlbom/

> 📖 Optional — Cisco / Robust Intelligence Prompt-Guard bypass write-up (August 2024). https://blogs.cisco.com/

> 📖 Optional — NYC LL 144 Comptroller audit (December 2025). https://www.osc.ny.gov/

---

#### Anti-Patterns Across the Chain (W7)

##### Introduction

A delivery team at the end of a sprint flagged a Security finding — an MCP tool the agent could call had write access to the project's production document store. The team's response in the retro was honest: *"we ran a threat model, but nobody scored the residual risk before we shipped, and the on-call runbook does not mention this tool."* The threat model existed. The score did not. The runbook did not. Every stage of the kata chain you have learned was attempted; one stage was skipped at each handoff. The shipped feature operated for six weeks before the gap was visible.

Anti-patterns in AI security work do not look like negligence. They look like reasonable shortcuts taken under deadline pressure, repeated until they become the team's default. This section names the six anti-patterns that break the K 9.W.1 → K 9.W.6 chain — one per stage — plus three cross-cutting failure modes that compound them.

##### Key Content

###### 7.1 Anti-patterns by kata stage

| # | Stage | Anti-pattern | What it looks like | What it produces |
|---|-------|--------------|---------------------|------------------|
| 1 | **K 9.W.1** Model the system | **DFD without internal trust boundaries** | A diagram that draws a perimeter around the whole system and nothing internal. Every component sits "inside the application." | Threats only get flagged at the perimeter. Prompt injection — which lives between user input and retrieved content, inside the perimeter — becomes invisible. |
| 2 | **K 9.W.2** Run STRIDE | **STRIDE by the book** | The reviewer applies all six categories to every element regardless of type. The output is 60+ threats, most of which do not apply (Spoofing on a data flow, Repudiation on a static config file). | Nobody reads the threat list. Real threats are buried in noise. Use STRIDE-per-Element from W3 §3.1 — fewer threats, higher signal. |
| 3 | **K 9.W.3** Score the risks | **The 3×3 trap — Medium × Medium everywhere** | Every threat scores Medium × Medium because nobody wants to defend a High score or trust a Low score. | A risk register that says nothing. Force at least two extremes per axis with one-sentence rationale, per W1 §1.1. |
| 4 | **K 9.W.4** Design a mitigation | **Mismatched control class** | *"We will encrypt at rest"* applied to an Excessive Agency risk. *"We will train the team"* applied to a Tampering risk. The control does not actually mitigate the named threat. | The control ships, the threat persists, and the audit cannot tell the two apart. Match control class to threat class, per W5 §5.1. |
| 5 | **K 9.W.5** Implement one control | **Control without verification** | The mitigation is described in the design doc and a PR is merged. No test runs against the bypass case. Nobody knows whether the control actually closes the gap. | Six months later, an attacker finds the gap that was never tested. The team learns about the bypass from a customer report. |
| 6 | **K 9.W.6** Compile the evidence pack | ***"Tested manually"* without a named artifact** | The evidence pack says *"we tested the output filter manually."* No ticket ID, no log query, no test commit, no dated screenshot. | The first SOC 2 Type II audit flags it as an exception — published audit-firm coverage lists this as the single most common SOC 2 evidence gap. The control may have worked. The team cannot prove it. |

###### 7.2 Cross-cutting failure modes

Three patterns sit across the chain — they are not stage-specific.

- **Missing accountable owner.** A residual-risk acceptance with no named individual on it (the contract from W5 §5.3 collapses). When the risk materializes, no one has the authority to authorize a kill switch. The 03:00-on-Sunday question from W4 §4.2 has no answer.
- **DIAL bypass / shadow agent usage.** A developer pastes client requirements into a personal ChatGPT account *"to summarize quickly,"* outside the EPAM **DIAL** gateway. Client PII enters a third-party model with no DPA, no audit trail, no governance record. This is the shadow-agent class from LLM02 in W2 §2.2 — the controls DIAL provides are precisely the controls the bypass removes. Phrases like *"only for this one task"* and *"only for a minute"* in your audit log are the signal the bypass already happened.
- **AI Run policy violation by default.** A new feature ships using a model provider or MCP tool that is not on the EPAM **AI Run** approved list. The team's argument is that the approval process takes too long. The result is that the feature exists outside the governance framework — when an incident happens, there is no IR playbook, no Champion to escalate to, no policy reference for the engagement.

###### 7.3 How to surface anti-patterns early

You catch these patterns before pre-release by watching for **signals visible from any role**, not by waiting for Security to do it:

- No DFD with internal trust boundaries committed to the repo by the end of the design sprint → the K 9.W.1 anti-pattern is shipping.
- No risk register with Likelihood × Impact scores by the time the first ticket is in flight → the K 9.W.3 anti-pattern is shipping.
- No named owner on any residual-risk line in the design doc → the cross-cutting owner anti-pattern is shipping.
- An MCP tool, retrieval source, or model added since the design review without going back through Security → either the K 9.W.4 mitigation needs an update or there is no mitigation for the new surface.
- A new third-party model in use that is not on the AI Run approved list → an AI Run policy escalation is owed today.

**Lightweight escalation paths** keep these visible without blocking velocity: a security-intake form (template carried in `materials-links.md`), a backlog risk item with named owner and 30-day expiry, a one-line note in the design-review document flagging the missing artifact. The cost of writing the note is two minutes. The cost of an audit-failed control is three months of remediation work and a customer-facing incident disclosure.

##### 🔍 Check your thinking

For the feature you have carried through W1–W6:

- For each of the six kata-stage anti-patterns in §7.1, ask: *Is my team shipping this pattern today?* Answer Yes / No / Not sure. If Not sure, that is the gap.
- For the three cross-cutting failure modes in §7.2, identify which is most likely on your team today. Name one signal you could check this week to confirm or refute.
- For the most likely failure mode, write a one-sentence remediation that fits in a single sprint.

If your remediation reads *"we will pay more attention next time,"* you have not written a remediation — you have written an aspiration. Remediation specifies an artifact (a new section in the design doc, a new CI check, a new line in the runbook), an owner, and a delivery date.

##### List of Sources

> 📎 EPAM AI Run framework — the local reference for approved models, tools, and the governance escalation path. https://leap.epam.com/sp/ai-maturity-program/framework

> 📎 OWASP Threat Modeling Cheat Sheet — common pitfalls and how to surface them in design review. https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html

> 📎 Adam Shostack — *The Ultimate Beginner's Guide to Threat Modeling* (the Four-Question Framework that frames STRIDE per Element). https://shostack.org/resources/threat-modeling

> 📖 Optional — Truvocyber summary of common SOC 2 Type II audit exceptions. https://www.truvocyber.com/

