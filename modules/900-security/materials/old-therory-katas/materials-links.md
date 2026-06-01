# Materials and Links — Module 900 Security

*Catalog of references, templates, and reference cases used across the Wide path. Inline `📎` callouts in the theory and katas point here; full annotations live in this file.*

**Legend** (consistent with Module 020 Fundamentals):

- 📌 **Required** — referenced directly in theory or kata steps
- 📖 **Pre-reading** — recommended before the relevant section
- 🔎 **Go deeper** — optional, for participants who want more detail
- ⏱ time-to-read estimate

---

## Sources Index

### EPAM internal references

| # | Resource | URL | Used in | Type |
|---|----------|-----|---------|------|
| I-1 | EPAM AI Maturity Program Framework | https://leap.epam.com/sp/ai-maturity-program/framework | W1, W4 §4.1, W6 §6.5, K 9.W.2 / W.3 / W.6, Final Kata | 📌 Required (⏱ ~5 min) |
| I-2 | EPAM DIAL (multi-model LLM gateway) | https://chat.lab.epam.com/ | W1 §1.4, W2 §2.2, W5 §5.1, K 9.W.4, Final Kata | 📌 Required (⏱ ~5 min) |
| I-3 | EPAM AI Run — SDLC Factory bundle (*CodeMie — AI Native Delivery*, owner: AI Run) | https://leap.epam.com/ai-bundles/sdlc-factory | W6 §6.4, W7 §7.2, K 9.W.1, K 9.W.6, Final Kata | 📌 Required (⏱ ~10 min) |
| I-4 | EPAM Codemie CLI (`codemie-claude /security-review`) | https://github.com/codemie-ai/codemie-code | K 9.W.5 path #4, Final Kata | 📌 Required for path #4 (⏱ ~5 min to install) |
| I-5 | EPAM Codemie web UI | https://codemie.lab.epam.com/ | Final Kata (deployment platform) | 🔎 Go deeper |
| I-6 | EPAM Codemie public skills (reference for `/security-review` skill author) | https://gitbud.epam.com/epm-cdme/codemie-public-skills | K 9.W.5 path #4 | 🔎 Go deeper |
| I-7 | EPAM MCP Hub (MCP gateway) | https://mcp.lab.epam.com/ | W3 §3.3 (trust boundaries around MCP tools), reference systems | 🔎 Go deeper |
| I-8 | EPAM Elitea (AI agent platform) | https://next.elitea.ai/ | Final Kata (deployment platform, agent host) | 🔎 Go deeper |
| I-9 | EPAM videoportal — *From Architecture to Attack Surface: AI-Driven Threat Modeling, STRIDE at the speed of AI* | https://videoportal.epam.com/video/L7xklneJ | W3 | 📌 Required (⏱ 33 min) |
| I-10 | EPAM videoportal — *Using GenAI for Threat Modeling: A Practical Exercise, Lessons Learnt* | https://videoportal.epam.com/video/V7gZDxpJ | W3 | 📖 Pre-reading (⏱ 51 min) |
| I-11 | EPAM videoportal — *AI-Powered Applications Development Course 7: AI Guardrails* | https://videoportal.epam.com/video/V7rEAW6J | W5 | 📌 Required (⏱ 47:45) |

### Required external reading (Wide path)

| # | Source | URL | Used in | Type |
|---|--------|-----|---------|------|
| E-R1 | OWASP Top 10 for LLM Applications 2025 (v4.2.0a) | https://owasp.org/www-project-top-10-for-large-language-model-applications/ | W2 §2.2 (taxonomy) | 📌 Required (⏱ ~30 min) |
| E-R2 | Microsoft — *Threat Modeling AI/ML Systems and Dependencies* (Marshall, Parikh, Kiciman & Siva Kumar, 2019) | https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml | W3 (canonical SDL-on-AI extension) | 📌 Required (⏱ ~30 min) |
| E-R3 | OWASP Risk Rating Methodology | https://owasp.org/www-community/OWASP_Risk_Rating_Methodology | W1 §1.1 (rubric source) | 📌 Required (⏱ ~10 min) |
| E-R4 | NIST AI 100-1 — AI Risk Management Framework 1.0 | https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf | W6 §6.5, W4 §4.1 | 📌 Required (⏱ ~30 min) |

### External references (additional)

| # | Source | URL | Used in | Type |
|---|--------|-----|---------|------|
| E-1 | Adam Shostack — *Threat Modeling: Designing for Security* (Wiley, 2014, ISBN 9781118809990) | https://shostack.org/books/threat-modeling-book | W3, W7 — canonical textbook; Four-Question Framework | 🔎 Go deeper |
| E-2 | NIST AI 600-1 — Generative AI Profile (July 2024) | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf | W6 §6.4 / §6.5 — GV-1.3-007, GV-1.7-001, GV-1.5-002, MG-2.4 | 📌 Required (⏱ ~20 min) |
| E-3 | NIST SP 800-61 Rev. 3 — *Incident Response Recommendations* (April 2025) | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf | W6 §6.4 — CSF 2.0 IR profile | 🔎 Go deeper |
| E-4 | ISO/IEC 42001:2023 — AI Management System | https://www.iso.org/standard/81230.html | W6 §6.5 — certifiable; 38 controls / 9 domains | 🔎 Go deeper |
| E-5 | EU Regulation 2024/1689 (AI Act) | https://eur-lex.europa.eu/eli/reg/2024/1689/oj | W6 §6.5 — High-risk obligations from 2 Aug 2026 | 📌 Required (⏱ ~15 min, Articles 5, 6, 50) |
| E-6 | OWASP AI Exchange | https://owaspai.org/ | W2 §2.2 — 300-page companion to LLM Top 10 | 🔎 Go deeper |
| E-7 | OpenTelemetry GenAI Semantic Conventions | https://opentelemetry.io/docs/specs/semconv/gen-ai/ | W5 §5.4 — audit-log schema for AI systems | 🔎 Go deeper |
| E-8 | MITRE ATLAS | https://atlas.mitre.org/ | W3 §3.5 — adversarial taxonomy for AI red teams | 🔎 Go deeper |
| E-9 | Microsoft Threat Modeling Tool | https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool | W3, W6 §6.1 — free desktop tool; STRIDE-based; Windows-only, slow release cadence (current GA Nov 2025) | 📖 Pre-reading |
| E-10 | OWASP Threat Dragon | https://www.threatdragon.com/docs/ | W3, W6 §6.1 — open-source modeling tool; cross-platform | 📖 Pre-reading |
| E-11 | ThreatModeler (consolidated with IriusRisk Jan 2026) | https://threatmodeler.com/ | W6 §6.1 — commercial; ~300 customers post-merger, Fortune-1000 weighted | 🔎 Go deeper |
| E-12 | NVIDIA Garak | https://github.com/NVIDIA/garak | W6 §6.2 — LLM vulnerability scanner; current v0.15.0 (May 2026) | 📌 Required |
| E-13 | Promptfoo (acquired by OpenAI 9 Mar 2026; OSS license persists) | https://www.promptfoo.dev/ | W6 §6.2 — LLM red-team CLI; OWASP LLM Top 10 preset | 📌 Required |
| E-14 | Microsoft PyRIT | https://microsoft.github.io/PyRIT/ | W6 §6.2 — Python Risk Identification Toolkit; current v0.13.0 (Apr 2026) | 🔎 Go deeper |
| E-15 | Anchore Syft + Grype | https://github.com/anchore/syft (and `/grype`) | W6 §6.3 — SBOM generation + vulnerability scanning; KEV+EPSS-aware | 📌 Required |
| E-16 | Meta Llama-Prompt-Guard-2-86M | https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M | W5 §5.1, W6 §6.6 — successor to Prompt-Guard-86M (Apr 2025) | 📌 Required |
| E-17 | Protect AI `deberta-v3-base-prompt-injection-v2` | https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2 | W5 §5.1, W6 §6.6 — best-in-class small classifier per Hackett et al. arXiv:2504.11168 | 📌 Required |
| E-18 | NVIDIA NeMo Guardrails | https://github.com/NVIDIA-NeMo/Guardrails | W6 §6.6 — open-source runtime guardrail framework | 📌 Required |
| E-19 | Guardrails AI | https://www.guardrailsai.com/ | W6 §6.6 — open-source output-validation framework | 🔎 Go deeper |
| E-20 | Sigstore (`cosign`) | https://www.sigstore.dev/ | W6 §6.7 — model artifact signing; OpenSSF standard | 📌 Required |
| E-21 | Trail of Bits Fickling | https://github.com/trailofbits/fickling | W6 §6.7 — Python pickle security scanner | 🔎 Go deeper |
| E-22 | Arize AI | https://arize.com/ | W6 §6.4 — AI observability platform | 🔎 Go deeper |
| E-23 | WhyLabs | https://whylabs.ai/ | W6 §6.4 — AI observability platform | 🔎 Go deeper |
| E-24 | LangSmith (LangChain) | https://www.langchain.com/langsmith | W6 §6.4 — LLM tracing and evaluation | 🔎 Go deeper |
| E-25 | Simon Willison — *The Lethal Trifecta* (June 2025) | https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | W4 §4.3 — practitioner heuristic for blast radius | 📌 Required (⏱ ~5 min) |
| E-26 | OWASP Threat Modeling Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html | W7 §7.3 | 🔎 Go deeper |
| E-27 | NTIA — *The Minimum Elements For a Software Bill of Materials* | https://www.ntia.gov/files/ntia/publications/sbom_minimum_elements_report.pdf | W6 §6.3 | 🔎 Go deeper |
| E-28 | NIST SP 800-53 Rev. 5 — control families | https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final | W5 §5.1 | 🔎 Go deeper |
| E-29 | Cisco / Robust Intelligence — *Prompt-Guard-86M bypass technique* (Aug 2024) | https://blogs.cisco.com/ | W5 §5.1, W6 §6.6 — canonical proof that classifier-only defense is insufficient | 📌 Required (⏱ ~10 min) |
| E-30 | Hackett et al. — *Bypassing Prompt Injection and Jailbreak Detection in LLM Guardrails* (arXiv:2504.11168, Apr 2025) | https://arxiv.org/abs/2504.11168 | W5 §5.1, W6 §6.6 — independent academic benchmark with >70% ASR on modern classifiers | 🔎 Go deeper |

### Real-world incident references

| # | Incident | Citation | Used in |
|---|----------|----------|---------|
| 1 | EchoLeak (CVE-2025-32711, M365 Copilot, Jun 2025) | https://nvd.nist.gov/vuln/detail/CVE-2025-32711 | W3 (opener), W4 §4.3, W6 §6.4 |
| 2 | Chevrolet of Watsonville $1 Tahoe chatbot (Dec 2023) | Chris Bakke X post, 17 Dec 2023; AI Incident Database #622 | W2 (opener), W2 §2.2 LLM01 |
| 3 | Samsung semiconductor source-code leak via ChatGPT (Apr 2023) | CIO Dive, citing *The Economist* Korea | W2 §2.2 LLM02 |
| 4 | Replit AI deletes SaaStr production DB (Jul 2025) | Fast Company (Mark Sullivan, 21 Jul 2025); Replit founder statement on X | W2 §2.2 LLM06, W4 (opener) |
| 5 | *Moffatt v. Air Canada*, 2024 BCCRT 149 | CanLII | W2 §2.2 LLM09, W3 §3.5 |
| 6 | Sysdig LLMjacking against AWS Bedrock (May 2024) | Sysdig TRT public report | W2 §2.2 LLM10, W2 §2.4 |
| 7 | NYC Local Law 144 audit (NY State Comptroller, Dec 2025) | https://www.osc.ny.gov/ | W6 (opener) |
| 8 | *Bartz v. Anthropic* class settlement ($1.5B preliminary approval Sep 2025) | https://www.classaction.org/ | W6 §6.3 |
| 9 | *Getty Images v. Stability AI* [2025] EWHC 2863 (Ch), Nov 2025 | UK High Court | W6 §6.3 |
| 10 | *NYT v. OpenAI* 1:23-cv-11195 (S.D.N.Y., Dec 2023) | CourtListener | W6 §6.3 |

---

## Reference Systems — full archetypes

Brief one-liners are in the K 9.W.1 menu. The full archetype descriptions live here.

> ⚠️ **No subscriptions required.** You threat-model these systems on paper or in Mermaid — you do not deploy them. The architectural specifics (Azure OpenAI, AWS Bedrock, Anthropic Claude, specific MCP tools) exist only so your DFD and STRIDE pass land on realistic trust boundaries. **No cloud provider account, AI provider subscription, or paid platform is required to complete any kata in the Wide path.** Free / OSS / free-tier alternatives for hands-on work are listed in K 9.W.5 path #1.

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

## Security Intake Form — sample artifact

The intake form below is provided as a **sample artifact** for K 9.W.1 → K 9.W.6 work. It is not a Security-team-owned form on its own — it is what a delivery team produces and Security receives. Real intake forms inside the company may differ in format; check the **AI Run** framework for the current canonical version.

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

The intake form aligns to W2 §2.2 (data classification per LLM02), W3 §3.3 (trust-boundary detail), W4 §4.3 (lethal-trifecta blast radius), and W6 §6.5 (compliance flagging). A well-filled intake gets a Security decision in hours; an incomplete intake (*"we are building an AI assistant"*) delays everything.

---

## Carry-Forward Catalog

The Wide path of Module 900 produces these artifacts:

| # | Artifact | Origin | Consumed by |
|---|----------|--------|-------------|
| 1 | `00-dfd.mmd` + `00-assets.md` | K 9.W.1 | K 9.W.2 |
| 2 | `01-threats.md` | K 9.W.2 | K 9.W.3 |
| 3 | `02-risks.xlsx` | K 9.W.3 | K 9.W.4 |
| 4 | `03-mitigation.md` | K 9.W.4 | K 9.W.5 |
| 5 | Working control + `04-verification-log.md` | K 9.W.5 | K 9.W.6 |
| 6 | `05-evidence.md` | K 9.W.6 | **Module 1000** (risk register, status reporting); **Module 1111** (portfolio assembly) |
| 7 | `final-spec.md` (Threat Modeling Assistant) | Final Kata (K 9.3) | **Module 1111** (primary — assembly); informs **Module 1000** status reporting via the K 9.W.6 evidence pack chain |

---

## Further Reading by Category

These categories are out of scope for the Wide path but expected on an L3-mature enterprise roadmap. Pointers only — depth lives in the Deep path or in vendor-specific procurement.

### AI Access Control & Governance Platforms
- **Knostic** — RAG / identity-aware access control
- **Securiti AI** — data + AI governance
- **Credal**, **Portal26**, **Cranium** — adjacent governance tooling

### ML Supply-Chain Integrity (extended)
- **in-toto** — supply-chain attestations standard (https://in-toto.io/)
- **OpenSSF Model Transparency** — end-to-end model SBOM signing
- **GUAC** (Graph for Understanding Artifact Composition, OpenSSF)
- **OSV-Scanner** (Google, OSV.dev integration)

### Differential Privacy Toolchains
- **OpenDP** (Harvard) — https://opendp.org/
- **Google Differential Privacy** library
- **Opacus** (Meta, PyTorch-native DP)
- **TensorFlow Privacy**

### Federated Learning Frameworks
- **PySyft** (OpenMined)
- **Flower** (https://flower.ai/)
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

### Additional SAST/SCA Vendors (2025 Gartner AST MQ)
- **Checkmarx**, **Veracode**, **OpenText / Fortify**, **JFrog Xray**, **Sonatype**, **Mend.io**, **Apiiro**, **Cycode**, **Contrast Security**

### Additional AI Code Assistants (2025 Gartner MQ)
- **Amazon Q Developer** — already in Final Kata platform menu
- **GitLab Duo** — already in Final Kata platform menu
- **Tabnine** — already in Final Kata platform menu (on-prem option)
- **Cognition / Windsurf** — 2025 Gartner Leader
- **Sourcegraph Cody**, **Codeium / Continue** — OSS alternatives
