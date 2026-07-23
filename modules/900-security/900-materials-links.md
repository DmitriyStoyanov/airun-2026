## 2 — Materials and Links

*Catalog of references, templates, and reference cases used across the module (the Wide generic menu and the Deep AI archetypes). Inline `📎` callouts in the theory and katas point here; full annotations live in this file.*

**Legend** (consistent with the Fundamentals module):

- 📌 **Required** — referenced directly in theory or kata steps
- 📖 **Pre-reading** — recommended before the relevant section
- 🔎 **Go deeper** — optional, for participants who want more detail
- ⏱ time-to-read estimate

---

## Sources Index

### EPAM internal references

| # | Resource | URL | Used in | Type |
|---|----------|-----|---------|------|
| I-1 | EPAM SDLC Maturity Framework | [link](https://leap.epam.com/sp/ai-maturity-program/framework) | Block 1, Block 3, Block 6, K 9.W.2 / W.3, Final Kata | 📌 Required (⏱ ~5 min) |
| I-2 | EPAM DIAL (multi-model LLM gateway) | [link](https://chat.lab.epam.com/) | Block 6, Block 2, Block 5, K 9.W.4, Final Kata | 📌 Required (access) |
| I-3 | EPAM SDLC Factory bundle (*CodeMie — AI Native Delivery*, owner: CodeMie) | [link](https://leap.epam.com/ai-assets-marketplace/sdlc-factory) | Block 6, K 9.W.1, K 9.W.5, Final Kata | 📌 Required (access) |
| I-4 | EPAM CodeMie CLI (`codemie-claude`) — runs Claude Code, including its built-in `/security-review` | [link](https://github.com/codemie-ai/codemie-code) | K 9.W.5 path #4, Final Kata | 📌 Required for path #4 (⏱ ~5 min to install) |
| I-5 | EPAM CodeMie web UI | [link](https://codemie.lab.epam.com/) | Final Kata (deployment platform) | 🔎 Go deeper |
| I-7 | EPAM MCP Hub (MCP gateway) — *intranet only: EPAM network / GP VPN* | [link](https://mcp.lab.epam.com/) | Block 2 (trust boundaries around MCP tools), reference systems | 🔎 Go deeper |
| I-8 | EPAM ELITEA (AI agent platform) | [link](https://next.elitea.ai/) | Final Kata (deployment platform, agent host) | 🔎 Go deeper |
| I-9 | EPAM videoportal — *From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI* | [link](https://videoportal.epam.com/video/L7xklneJ) | Block 2 | 🔎 Go deeper (⏱ 33 min) |
| I-10 | EPAM videoportal — *Using GenAI for Threat Modeling: A Practical Exercise — Lessons Learnt* | [link](https://videoportal.epam.com/video/V7gZDxpJ) | Block 2 | 🔎 Go deeper (⏱ 51 min) |
| I-11 | EPAM videoportal — *AI-Powered Applications Development Course 7: AI Guardrails* | [link](https://videoportal.epam.com/video/V7rEAW6J) | Block 5 | 🔎 Go deeper (⏱ 47:45) |

> 📌 **DIAL is an EPAM-engagement platform.** On a client setup it may be absent — the authentication, logging, and policy-enforcement controls a gateway provides must then be re-acquired through whatever approved gateway the client runs, or rebuilt. Treat the DIAL references here as the EPAM-engagement example of "route model calls through an approved gateway," not a universal requirement.

### Required external reading (Wide path)

| # | Source | URL | Used in | Type |
|---|--------|-----|---------|------|
| E-R1 | OWASP Top 10 for LLM Applications 2025 (v4.2.0a) | [link](https://owasp.org/www-project-top-10-for-large-language-model-applications/) | Block 2 (taxonomy) | 📖 Pre-reading (⏱ ~30 min) |
| E-R2 | Microsoft — *Threat Modeling AI/ML Systems and Dependencies* (Marshall, Parikh, Kiciman & Siva Kumar, 2019) | [link](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) | Block 2 (canonical SDL-on-AI extension) | 📖 Pre-reading (⏱ ~30 min) |
| E-R3 | OWASP Risk Rating Methodology | [link](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology) | Block 2 (rubric source) | 📌 Required (⏱ ~10 min) |
| E-R4 | NIST AI 100-1 — AI Risk Management Framework 1.0 | [link](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf) | Block 6 | 📖 Pre-reading (⏱ ~30 min) |
| E-R5 | European Commission — *Navigating the AI Act* | [link](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) | Block 6 (classification orientation) | 📌 Required (⏱ ~10 min) |

### External references (additional)

| # | Source | URL | Used in | Type |
|---|--------|-----|---------|------|
| E-1 | Adam Shostack — *Threat Modeling: Designing for Security* (Wiley, 2014, ISBN 9781118809990) | [link](https://shostack.org/books/threat-modeling-book) | Block 2 — canonical textbook; Four-Question Framework | 🔎 Go deeper |
| E-2 | NIST AI 600-1 — Generative AI Profile (July 2024) | [link](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | Block 6 — GV-1.3-007, GV-1.7-001, GV-1.5-002, MG-2.4-003 | 📌 Required (⏱ ~20 min) |
| E-3 | NIST SP 800-61 Rev. 3 — *Incident Response Recommendations* (April 2025) | [link](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) | Block 7 — CSF 2.0 IR profile | 🔎 Go deeper |
| E-4 | ISO/IEC 42001:2023 — AI Management System | [link](https://www.iso.org/standard/81230.html) | Block 6 — certifiable; 38 controls / 9 domains | 🔎 Go deeper |
| E-5 | EU Regulation 2024/1689 (AI Act) | [link](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | Block 6 — Annex III high-risk obligations from 2 Dec 2027 (Annex I embedded: 2 Aug 2028; deferred from 2 Aug 2026 by the 2026 Digital Omnibus) | 📌 Required (⏱ ~15 min, Articles 5, 6, 50) |
| E-6 | OWASP AI Exchange | [link](https://owaspai.org/) | Block 2 — 300-page companion to LLM Top 10 | 🔎 Go deeper |
| E-7 | OpenTelemetry GenAI Semantic Conventions | [link](https://opentelemetry.io/docs/specs/semconv/gen-ai/) | Block 7 — audit-log schema for AI systems | 🔎 Go deeper |
| E-8 | MITRE ATLAS | [link](https://atlas.mitre.org/) | Block 2 — adversarial taxonomy for AI red teams | 🔎 Go deeper |
| E-9 | Microsoft Threat Modeling Tool | [link](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool) | Block 2 — free desktop tool; STRIDE-based; Windows-only, slow release cadence (current GA Nov 2025) | 📖 Pre-reading |
| E-10 | OWASP Threat Dragon | [link](https://www.threatdragon.com/docs/) | Block 2 — open-source modeling tool; cross-platform | 📖 Pre-reading |
| E-11 | ThreatModeler (acquired IriusRisk, announced 8 Jan 2026) | [link](https://threatmodeler.com/) | Block 2 — commercial; enterprise / Fortune-1000 weighted | 🔎 Go deeper |
| E-12 | NVIDIA Garak | [link](https://github.com/NVIDIA/garak) | Block 5 — LLM vulnerability scanner; current v0.15.0 (May 2026) | 📌 Required |
| E-13 | Promptfoo (acquired by OpenAI 9 Mar 2026; OSS license persists) | [link](https://www.promptfoo.dev/) | Block 5 — LLM red-team CLI; OWASP LLM Top 10 preset | 📌 Required |
| E-14 | Microsoft PyRIT | [link](https://microsoft.github.io/PyRIT/) | Block 5 — Python Risk Identification Toolkit; repo now `microsoft/PyRIT` (v0.13.x, 2026) | 🔎 Go deeper |
| E-15 | Anchore Syft + Grype | [link](https://github.com/anchore/syft) (and `/grype`) | Block 6 — SBOM generation + vulnerability scanning; KEV+EPSS-aware | 📌 Required |
| E-16 | Meta Llama-Prompt-Guard-2-86M | [link](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M) | Block 5 — successor to Prompt-Guard-86M (Apr 2025) | 📌 Required |
| E-17 | Protect AI `deberta-v3-base-prompt-injection-v2` | [link](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2) | Block 5 — best-in-class small classifier per Hackett et al. arXiv:2504.11168 | 📌 Required |
| E-18 | NVIDIA NeMo Guardrails | [link](https://github.com/NVIDIA-NeMo/Guardrails) | Block 5 — open-source runtime guardrail framework | 📌 Required |
| E-19 | Guardrails AI | [link](https://www.guardrailsai.com/) | Block 5 — open-source output-validation framework | 🔎 Go deeper |
| E-20 | Sigstore (`cosign`) | [link](https://www.sigstore.dev/) | Block 6 — model artefact signing; OpenSSF standard | 📌 Required |
| E-21 | Trail of Bits Fickling | [link](https://github.com/trailofbits/fickling) | Block 6 — Python pickle security scanner | 🔎 Go deeper |
| E-22 | Arize AI | [link](https://arize.com/) | Block 7 — AI observability platform | 🔎 Go deeper |
| E-23 | WhyLabs | [link](https://whylabs.ai/) | Block 7 — AI observability platform | 🔎 Go deeper |
| E-24 | LangSmith (LangChain) | [link](https://www.langchain.com/langsmith) | Block 7 — LLM tracing and evaluation | 🔎 Go deeper |
| E-25 | Simon Willison — *The Lethal Trifecta* (June 2025) | [link](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | Block 2 — practitioner heuristic for blast radius | 📌 Required (⏱ ~5 min) |
| E-26 | OWASP Threat Modeling Cheat Sheet | [link](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) | Block 2 | 🔎 Go deeper |
| E-27 | NTIA — *The Minimum Elements For a Software Bill of Materials* | [link](https://www.ntia.gov/files/ntia/publications/sbom_minimum_elements_report.pdf) | Block 6 | 🔎 Go deeper |
| E-28 | NIST SP 800-53 Rev. 5 — control families | [link](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | Block 4 | 🔎 Go deeper |
| E-29 | Cisco / Robust Intelligence — *Prompt-Guard-86M bypass technique* (Jul 2024) | Cisco Security blog — no stable link cited; use **E-30** (arXiv) as the academic primary | Block 5 — proof that classifier-only defense is insufficient | 🔎 Go deeper |
| E-30 | Hackett et al. — *Bypassing LLM Guardrails: An Empirical Analysis of Evasion Attacks against Prompt Injection and Jailbreak Detection Systems* (arXiv:2504.11168, Apr 2025) | [link](https://arxiv.org/abs/2504.11168) | Block 5 — independent academic benchmark; >70% ASR on several modern classifiers (Protect AI v2 held lowest at ~20% ASR) | 🔎 Go deeper |
| E-31 | Anthropic — Claude Code `/security-review` command + GitHub Action | [link](https://github.com/anthropics/claude-code-security-review) | Block 5, K 9.W.5 path #4 — the built-in security-review the kata runs (via `codemie-claude`) | 🔎 Go deeper |

### Real-world incident references

| # | Incident | Citation | Used in |
|---|----------|----------|---------|
| 1 | EchoLeak (CVE-2025-32711, M365 Copilot, Jun 2025) | [link](https://nvd.nist.gov/vuln/detail/CVE-2025-32711) | Block 2 (opener), Block 7 |
| 2 | Chevrolet of Watsonville $1 Tahoe chatbot (Dec 2023) | Chris Bakke X post, 17 Dec 2023; AI Incident Database #622 | Block 2 (opener), Block 2 LLM01 |
| 3 | Samsung semiconductor source-code leak via ChatGPT (Apr 2023) | CIO Dive, citing *The Economist* Korea | Block 2 LLM02 |
| 4 | Replit AI deletes SaaStr production DB (Jul 2025) | Fast Company (Mark Sullivan, 21 Jul 2025); Replit founder statement on X | Block 2 LLM06, Block 3 |
| 5 | *Moffatt v. Air Canada*, 2024 BCCRT 149 | CanLII | Block 2 LLM09 |
| 6 | Sysdig LLMjacking against AWS Bedrock (May 2024) | Sysdig TRT public report | Block 2 LLM10, Block 7 |
| 7 | NYC Local Law 144 audit (NY State Comptroller, Dec 2025) | NY State Comptroller, audit 2024-N-6 (Dec 2025) | Block 6 (opener) |
| 8 | *Bartz v. Anthropic* class settlement ($1.5B preliminary approval Sep 2025) | Bartz v. Anthropic, N.D. Cal. (prelim. approval Sep 2025) | Block 6 |
| 9 | *Getty Images v. Stability AI* [2025] EWHC 2863 (Ch), Nov 2025 | UK High Court | Block 6 |
| 10 | *NYT v. OpenAI* 1:23-cv-11195 (S.D.N.Y., Dec 2023) | CourtListener | Block 6 |

---

## Generic Solution Menu (Wide path)

The Wide kata series (K 9.W.1 → K 9.W.5) runs on **any solution** — a real project you own is best; pick a Case (A/B) or one of the generic archetypes below if you need a ready subject. None of these involves an AI feature, so the chain stays general-security-first; the AI-feature steps in the katas are marked optional. **Threat-model on paper or in Mermaid — nothing here is deployed.**

| # | Archetype | One-line scope | Typical trust boundaries |
|---|-----------|----------------|--------------------------|
| W-1 | **Web app + API** | A storefront/web app fronting an API gateway and an application service over a relational database. | user ↔ app; app ↔ data store; app ↔ payment/third-party API |
| W-2 | **REST / microservice backend** | A set of internal services behind an API gateway, calling each other and a shared datastore. | user ↔ gateway; service ↔ service; service ↔ data store |
| W-3 | **Data / ETL pipeline** | A batch pipeline that ingests files, transforms records, and writes to a warehouse. | source ↔ ingest; transform ↔ warehouse; pipeline ↔ external feed |
| W-4 | **Mobile-app backend** | A mobile client talking to an auth service and a backend-for-frontend over a public API. | device ↔ API; API ↔ auth service; service ↔ data store |

> 📌 Meridian Retail Group — **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer`) maps to W-1 — the checkout and order-processing service. Kepler Insurance — **Reference Cases** — Case B (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-b--cloud-to-cloud-migration-of-50-legacy-applications`) maps to W-2/W-4 — the claims-intake web service. Use a reference case if you don't have a real project to model.

---

## Copy-ready security evidence review prompt

Use this prompt after K 9.W.5 to review the five Wide artefacts before security intake.

```text
ROLE
You are reviewing a delivery-team security evidence chain.
You draft findings. Accountable humans make risk, legal, release, and kill-switch decisions.

APPROVED INPUTS
Use only these supplied artefacts:
- solution description and architect-approved DFD;
- 00-assets.md;
- 01-threats.md;
- 02-risks.xlsx or .csv;
- 03-mitigation.md;
- 04-evidence.md;
- approved usage, intake, and gateway policies;
- cited scanner output, logs, commits, and test results.

TASK
Determine whether the top-ranked risk is traced from asset and threat
through control design to reproducible evidence.

REQUIRED OUTPUT
Return these sections:
1. Scope and source inventory.
2. Asset and AI-surface check.
3. Threat classification: OWASP category, another named taxonomy, or classical; CIA property; asset.
4. Risk-scoring check: Likelihood, Impact, band, rationale, and blast-radius count.
5. Control triple: preventive, detective, responsive, and protected property.
6. Residual-risk contract: statement, named owner, expiry, triggers, approver.
7. Verification: implementation reference, exact command, bypass input, output, date.
8. Governance: approved gateway/intake, licence flags, EU AI Act question, escalation owner.
9. Operations: kill-switch owner, out-of-band path, last test, and three project-calibrated alerts.
10. Verdict: READY / READY WITH CONDITIONS / BLOCKED, with ordered reasons.

EVIDENCE RULES
- Cite each claim as file:line, spreadsheet row, commit SHA, log path, or test ID.
- Separate direct evidence from inference.
- Mark absent proof as MISSING EVIDENCE — OWNER NEEDED.
- List conflicts, assumptions, and unverified claims.
- Never turn design intent into evidence of implementation.

HUMAN DECISION BOUNDARY
Do not accept residual risk, approve release, classify legal obligations,
choose the client risk appetite, or operate a kill switch.
Name the accountable human for each decision.
```

---

## AI solution archetypes (Deep path)

These five AI systems are the subjects the **Deep** track threat-models (the Deep reference pack S1/S2/S3 draws on three of them; the StarAssist v2 running case in the Deep katas (**900-SECURITY:Deep:Katas**, curriculum repo: `./modules/900-security/900-deep-katas.md`) is the default). They are **not** the Wide subject — the Wide series uses the generic menu above. The full archetype descriptions live here.

> ⚠️ **No subscriptions required.** You threat-model these systems on paper or in Mermaid — you do not deploy them. The architectural specifics (Azure OpenAI, AWS Bedrock, Anthropic Claude, specific MCP tools) exist only so your DFD and STRIDE pass land on realistic trust boundaries. **No cloud provider account, AI provider subscription, or paid platform is required to complete any kata.** Free / OSS / free-tier alternatives for hands-on work are listed in K 9.W.5 path #1.

### 1. Internal RAG Assistant — internal RAG chatbot

- **Purpose** — delivery managers query project documentation and create / update project-tracker tickets.
- **Architecture** — Azure OpenAI on the current OpenAI frontier model (GPT-4o or successor), RAG over SharePoint document library, two MCP tools (project tracker: read + write), HITL on schedule / budget / resource changes, autonomous on read queries.
- **Audience** — internal company staff only; no client data in scope.
- **Data classes touched** — internal documents, project metadata, employee identifiers.
- **Compliance flags** — internal data handling policies; EU AI Act Limited Risk; Article 50 transparency disclosure to internal users.
- **Best fit for** — BA / PM / Eng; most teams have a comparable internal-tool deployment on their plate.
- **Reference architecture lineage** — Microsoft Foundry / Azure OpenAI baseline RAG chatbot.

### 2. Customer Support Bot — customer-facing support chatbot

- **Purpose** — customers of a SaaS product ask product questions, file support tickets, request refunds under a per-transaction cap.
- **Architecture** — Anthropic Claude on AWS Bedrock; AgentCore Runtime with session isolation; AgentCore Gateway over internal APIs; AgentCore Policy (Cedar) enforcing refund caps OUTSIDE the model.
- **Audience** — external customers.
- **Data classes touched** — customer account data, order history, payment metadata (no raw PAN).
- **Compliance flags** — GDPR Article 22 (automated decisions on refunds); PCI DSS (no raw cards); EU AI Act Limited Risk + Article 50 disclosure.
- **Best fit for** — Eng / Arch; external trust boundary plus monetary-action authorization.
- **Reference architecture lineage** — Amazon Bedrock AgentCore customer-support demo.

### 3. Coding Agent — coding agent

- **Purpose** — developers delegate code review and draft-PR generation; agent runs in a sandboxed CI runner.
- **Architecture** — GitHub Copilot coding agent or Claude Code; ephemeral GitHub Actions VM; firewall-restricted internet (allowlist of package registries + CAs); write access only to `copilot/*` branches; mandatory human review for merge.
- **Audience** — internal developers.
- **Data classes touched** — source code (potentially confidential), CI secrets (must be isolated), PR descriptions, commit history.
- **Compliance flags** — SOC 2 CC6 / CC7 / CC8 (access, monitoring, change management); ISO 27001 A.8.28 (secure coding).
- **Best fit for** — Eng / Arch; agent + sandboxing + repo ACLs.
- **Reference architecture lineage** — GitHub Copilot coding agent (docs.github.com); Claude Code permission model (code.claude.com).

### 4. Document Triage Pipeline — document classification batch pipeline

- **Purpose** — classify incoming contracts, extract structured fields, route to legal review queues.
- **Architecture** — S3 ingest → EventBridge → Step Functions → Textract OCR → Bedrock Prompt Flow (Claude or Nova) for classification → schema-driven extraction → DynamoDB; Amazon A2I human-in-the-loop on confidence < 85%.
- **Audience** — internal legal + operations users.
- **Data classes touched** — contract text (commercial-confidential plus special-category personal data possible), party identifiers, financial terms.
- **Compliance flags** — GDPR Article 22 (automated routing decisions); ISO/IEC 42001 Annex A.5 + A.7; EU AI Act potentially High Risk under Annex III(4) if used for HR contracts.
- **Best fit for** — Data / Infra / QA; batch architecture, PII handling, confidence routing.
- **Reference architecture lineage** — AWS GenAI IDP Accelerator v0.5.0.

### 5. Voice-to-Task Assistant — voice meeting assistant

- **Purpose** — transcribe meetings, generate summaries and action items, push tasks to project tooling.
- **Architecture** — browser extension audio capture → Amazon Transcribe streaming ASR → Anthropic Claude on Bedrock for summarization → Bedrock Agents → project-tool API.
- **Audience** — internal meeting participants (consent required from all participants).
- **Data classes touched** — meeting audio, transcripts (potentially confidential discussions), action-item assignees.
- **Compliance flags** — GDPR Article 22 if action items auto-trigger HR or performance management; US two-party consent states (CA / FL / PA / IL); EU AI Act Limited Risk + Article 50 disclosure; Article 5 prohibition if used for emotion recognition in workplace.
- **Best fit for** — Data / BA; audio → text → action chain, multimodal trust boundary.
- **Reference architecture lineage** — AWS Live Meeting Assistant sample (`aws-samples/amazon-transcribe-live-meeting-assistant`), repackaged as "Voice-to-Task Assistant" for this module to keep the menu name vendor-neutral.

---

## Security Intake Form — sample artefact

The intake form below is provided as a **sample artefact** for K 9.W.1 → K 9.W.5 work. It is not a Security-team-owned form on its own — it is what a delivery team produces and Security receives. Real intake forms inside the company may differ in format; use your account's current security-intake standard for the canonical version.

```
SECURITY INTAKE FORM
────────────────────────────────────────────────────
Feature name and scope:
[One sentence: what the feature does and who uses it]

Data classification:
[ ] Client PII
[ ] Confidential client data
[ ] Internal data
[ ] Public data only

Describe data accessed:
[What does the feature read, write, or process?]

AI components:
  Model:           [name + hosting: self-hosted / cloud-managed / third-party API]
  Fine-tuning:     [ ] Yes  [ ] No
  RAG:             [ ] Yes — source: [___]  [ ] No
  MCP tools:       [ ] Yes — list: [___]  [ ] No
  Other agents:    [ ] Yes — describe: [___]  [ ] No

Autonomy level:
[ ] HITL always
[ ] HITL on exceptions only — describe triggers: [___]
[ ] Fully autonomous

Blast radius (if this feature were compromised):
  Data that could leak:        [___]
  Actions that could trigger:  [___]
  Who would be affected:       [___]

Compliance requirements:
[ ] GDPR  [ ] SOC 2  [ ] ISO 27001  [ ] EU AI Act high-risk (Annex III)
[ ] Client-specific: [___]  [ ] None

Requesting team:       [team name]
Target release date:   [date]
────────────────────────────────────────────────────
```

The intake form aligns to Block 2 (data classification per LLM02), Block 2 (trust-boundary detail), Block 3 (lethal-trifecta blast radius), and Block 6 (compliance flagging). A well-filled intake gets a Security decision in hours; an incomplete intake (*"we are building an AI assistant"*) delays everything.

---

## Carry-Forward Catalog

This module's Wide path produces these artefacts:

| # | Artifact | Origin | Consumed by |
|---|----------|--------|-------------|
| 1 | `00-assets.md` | K 9.W.1 | K 9.W.2 |
| 2 | `01-threats.md` | K 9.W.2 | K 9.W.3 |
| 3 | `02-risks.xlsx` | K 9.W.3 | K 9.W.4 |
| 4 | `03-mitigation.md` | K 9.W.4 | K 9.W.5 |
| 5 | Working control (code / config) + `04-evidence.md` | K 9.W.5 | **Delivery & Project Management** (risk register, status reporting); **Assembly Line** (portfolio assembly) |
| 6 | Threat-modeling role-agent — `.claude/skills/security/SKILL.md` or `.claude/agents/security.md` (+ bundled `REFERENCE.md`) | Final Kata (K 9.3) | **Assembly Line** (primary — assembly / agent roster); informs **Delivery & Project Management** status reporting via the K 9.W.5 evidence pack chain |

---

## Further Reading by Category

These categories are out of scope for the Wide path but expected on an L3-mature enterprise roadmap. Pointers only — depth lives in the Deep path or in vendor-specific procurement.

### AI Access Control & Governance Platforms
- **Knostic** — RAG / identity-aware access control
- **Securiti AI** — data + AI governance
- **Credal**, **Portal26**, **Cranium** — adjacent governance tooling

### ML Supply-Chain Integrity (extended)
- **in-toto** — supply-chain attestations standard ([link](https://in-toto.io/))
- **OpenSSF Model Transparency** — end-to-end model SBOM signing
- **GUAC** (Graph for Understanding Artifact Composition, OpenSSF)
- **OSV-Scanner** (Google, OSV.dev integration)

### Differential Privacy Toolchains
- **OpenDP** (Harvard) — [link](https://opendp.org/)
- **Google Differential Privacy** library
- **Opacus** (Meta, PyTorch-native DP)
- **TensorFlow Privacy**

### Federated Learning Frameworks
- **PySyft** (OpenMined)
- **Flower** ([link](https://flower.ai/))
- **NVIDIA FLARE**
- **FedML**

### AI Policy / Compliance Tooling Vendors
- **Credo AI**, **Holistic AI**, **Saidot**, **FairNow**, **Vera** — governance platforms that map AI systems to NIST AI RMF / ISO 42001 / EU AI Act controls

### Commercial AI Red-Team / Adversarial-ML Platforms
- **Lakera Guard** / **Lakera Red** — commercial prompt-injection defense
- **HiddenLayer** — ML detection and response
- **Mindgard** — AI red-team as a service
- **CalypsoAI** — runtime LLM moderation
- **Robust Intelligence** (now Cisco) — AI validation
- **Palo Alto Networks Prisma AIRS** — successor of Protect AI portfolio

---

## Deep path — sources and tools (Security specialists)

*The Deep path (Katas K 9.D.1 → K 9.D.7) draws on a strict tool whitelist and the three-system Deep reference pack. Currency baselines as of 28 May 2026: MITRE ATLAS v5.6.0, OWASP LLM Top 10 2025, OWASP Top 10 for Agentic Applications 2026, CycloneDX 1.7, SPDX 3.0.1, OpenSSF SLSA v1.2, Claude Opus 4.7 (default) / 4.6 (valid).* `🔒` marks internal-auth-required EPAM resources; the public lesson plan is coherent without following any `🔒` link.

### Deep reference pack

| # | System | File | Tier |
|---|--------|------|------|
| D-RP1 | Internal RAG Assistant | `deep-reference-pack/S1-rag-assistant.md` | Assisted |
| D-RP2 | Coding Agent | `deep-reference-pack/S2-coding-agent.md` | Augmented |
| D-RP3 | Document Triage Multi-Agent | `deep-reference-pack/S3-document-triage.md` | Agentic |
| D-RP0 | Menu + V1–V15 coverage matrix | `deep-reference-pack/README.md` | — |

### Sources by Deep kata (R5 §D.1)

| Kata | Pre-read 📌 (public) | Go-deeper 🔎 | Internal 🔒 |
|---|---|---|---|
| K 9.D.1 Decompose | OWASP LLM Top 10 2025 · OWASP Agentic 2026 | Microsoft *Threat Modeling AI/ML Systems* | leap.epam.com (AI Maturity) · kb.epam.com |
| K 9.D.2 DFD + STRIDE | Shostack *Threat Modeling* · MITRE ATLAS (atlas.mitre.org) · STRIDE GPT | EPAM videoportal (threat modeling) · OWASP Threat Modeling Cheat Sheet | leap.epam.com (governance) |
| K 9.D.3 Score + mitigate | OWASP Risk Rating Methodology · NIST AI 600-1 | Archestra Security Concepts · NIST SP 800-53 r5 | kb.epam.com (policy templates) |
| K 9.D.4 Eval + attack | Garak · Promptfoo · PyRIT · arXiv:2504.11168 | claude-code-security-review · Llama-Prompt-Guard-2 / Protect AI v2 | github.com/epam/ai-dial-* |
| K 9.D.5 Evaluator + guardrail | NeMo Guardrails · Guardrails AI · LLM Cybersecurity & Governance Checklist | LangSmith · Promptfoo presets | kb.epam.com (policy templates) |
| K 9.D.6 Charter | EU AI Act Art 5/6/50 · NIST AI 600-1 · ISO/IEC 42001:2023 | NTIA SBOM minimum elements · Singapore IMDA Agentic framework | leap.epam.com (governance) |
| K 9.D.7 Agentic vuln | OWASP Agentic 2026 · MITRE ATLAS Navigator | Snyk agent-scan · modelscan · CAI framework · Sigstore cosign | github.com/epam/ai-dial-ci · videoportal.epam.com |

### Tools by Deep kata (R5 §D.2)

| Kata | Whitelist tools | Awareness / flag |
|---|---|---|
| K 9.D.1 Decompose the use case | Claude / DIAL · Markdown | — |
| K 9.D.2 Model the data flow + STRIDE | Claude / DIAL · Mermaid Live Editor | Wide-path Mermaid starters |
| K 9.D.3 Score and mitigate | Claude / DIAL · Markdown / spreadsheet | — |
| K 9.D.4 Define eval criteria + run the attack | CodeMie Claude (`codemie-claude`) · public `claude` CLI · DIAL · Garak / Promptfoo / PyRIT | red-team agent for variant generation |
| K 9.D.5 Build the evaluator + guardrail pack | CodeMie Claude (`codemie-claude`) · DIAL · LangSmith / Promptfoo | CI-wiring harness |
| K 9.D.6 Write the governance charter | Claude / DIAL · Markdown · governance charter template | — |
| K 9.D.7 Run an agentic vulnerability analysis | coding agent w/ repo access (Claude Code via `codemie-claude`) · DIAL + scripted scan in a sandboxed CI runner | `deep-reference-pack/` sample repos |

> ⚠️ **Archived / superseded — do not cite as required:** Rebuff (archived 16 May 2025; use NeMo Guardrails + Llama-Prompt-Guard-2), Prompt-Guard-86M v1 (use Llama-Prompt-Guard-2-86M), bleach (deprecated Jan 2023, still patched — cite with status flag).

### Deep carry-forward catalog (governance pack)

| # | Artefact | Origin | Consumed by |
|---|----------|--------|-------------|
| D-1 | `00-decomposition.md` | K 9.D.1 | K 9.D.2 |
| D-2 | `01-dfd.mmd` + `02-stride.md` | K 9.D.2 | K 9.D.3 · K 9.D.7 |
| D-3 | `03-risks.md` | K 9.D.3 | K 9.D.4 · K 9.D.6 · K 9.D.7 |
| D-4 | `04-eval-criteria.md` + `05-attack-log.md` | K 9.D.4 | K 9.D.5 |
| D-5 | `06-evaluator/` + `07-guardrail-pack.md` | K 9.D.5 | K 9.D.6 |
| D-6 | `08-charter.md` | K 9.D.6 | K 9.D.7 · **Delivery & Project Management** (AI-readiness gate) · **Assembly Line** (Security subagent) |
| D-7 | `09-agentic-vuln-report.md` | K 9.D.7 | Final Kata K 9.3 (specialist depth-add) |

Full carry-forward edges, including the Deep-is-self-contained rationale, live in 900-index.md §4 Carry-Forward.
