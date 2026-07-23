---
type: role-module
module_id: 900
title: Security
created: 2026-05-29
last_reviewed: 2026-07-12
status: review
role_focus: [security-engineer, security-champion, tech-lead]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800]
consumes_from: [200, 500, 800]
carries_forward_to: [1000, 1111]
wide_theory_minutes: 45
wide_katas_minutes: 75
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 210
total_minutes_wide_only: 180
total_minutes_with_deep: 570
tags: [security, threat-modeling, STRIDE, risk-register, secure-design-review, evidence-pack, OWASP, AI-security, guardrails, agentic-security]
---

# Module 900 — Security

*Focus: From ad-hoc PR comments to a machine-readable threat model, scored risk register, and evidence pack that ships alongside any solution your team builds — security of any feature first, with AI-feature security and the specialist depth in the Deep track.*

*Deep for: security engineers, security champions, tech leads responsible for security and AI governance.*

*Total time per learner:*
- *Wide path: 45 min Theory + 75 min kata series + 60 min Final Kata ≈ 3h*
- *Deep path (own role): + 180 min Theory + 210 min, 7-kata Deep series ≈ +6.5h*

*(Per-role times are firm; the program-wide ~40h total is under recomputation.)*

Security decisions are made in every sprint, by every role, on every solution — not only the ones with AI in them. Which data crosses which boundary. Which service can call which API. Whether a control actually closes the gap or only describes closing it. This module gives you the vocabulary and the practice chain to make those decisions deliberately on any solution your team builds — from telling an AI-specific threat from a classical one and running the **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) checklist, through a scored risk register, a mitigation design, and the evidence pack an auditor reads two minutes before deciding whether to issue a finding. The superpower you walk away with: *"I built a risk-based plan, mitigated one critical risk end-to-end, and specified the assistant that does the first half of this work for the next solution."* AI features carry an extra threat class on top of this baseline; the Deep track covers it — naming the threat class itself (D1) and building the specialist governance pack.

**Objectives**
- **Learn to do:** Build and deliver a complete threat model → risk register → mitigation → evidence pack for any solution or feature your team ships.
- **Skills (role):** Tell AI-specific threats from classical ones and run the OWASP LLM Top 10 checklist; score, mitigate, and accept one critical risk with a residual-risk contract; compile a SOC-2-ready evidence pack.
- **Skills (tooling):** OWASP LLM Top 10 and risk-rating references; static/secret scanners (Semgrep, gitleaks); control implementation + verification.
- **Outcome:** Five chained artefacts (`00-assets.md` through `04-evidence.md`) plus a project-grounded threat-modeling role-agent (a Claude Skill or sub-agent under `.claude/`). Deep adds a production-grade AI-security / governance pack (`00-decomposition.md` → `08-charter.md`) and an agentic vulnerability-analysis report.
- **Tested by:** The K 9.W.1 → K 9.W.5 chain and the Final Kata (K 9.3); Deep is tested by the K 9.D.1 → K 9.D.7 governance + vuln-analysis pack.

No security background is required for the Wide path. The Wide katas run on a solution you pick — your own project, a **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`), or one of the generic solution archetypes in the Wide menu — so nobody stalls on choosing a system.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module's Deep path is written for the people who own security decisions on an AI delivery team. Titles vary by client and account; if any of these is yours, this is your module:

- **Security Engineer / Application Security (AppSec) Engineer** — builds and verifies controls in the product.
- **Security Champion** — an engineer, tech lead, or architect who carries security ownership inside a delivery team without a dedicated security headcount.
- **DevSecOps Engineer** — wires security gates into the pipeline.
- **Security Architect / AI Governance Lead** — owns trust boundaries, autonomy-tier classification, and the governance charter.
- **GRC / Compliance Analyst** — owns the audit trail, evidence, and framework alignment (SOC 2, ISO 27001, GDPR, EU AI Act).

The Wide path is for everyone else — engineers, PMs, architects, QA, data, infra — because on most AI features the security work happens before any of these specialists is in the room.

### 0.2 — Role description and core duties

The security owner on a delivery team:

- **Models** the system as a data-flow diagram with explicit trust boundaries, and inventories its assets by sensitivity.
- **Enumerates** threats against each element (STRIDE), and — where the solution includes a model — maps the AI-specific subset to the OWASP LLM and Agentic Top 10.
- **Scores** each threat on Likelihood × Impact and names the top critical risk and its blast radius.
- **Designs** preventive / detective / responsive control triples and writes the residual-risk acceptance contract.
- **Verifies** that a shipped control closes the gap, and compiles the auditor-readable evidence pack.
- **Governs** access scope, kill-switch ownership, framework alignment, and — for production AI systems — autonomy-tier classification.

### 0.3 — Main processes

- **Threat modeling** — DFD → trust boundaries → STRIDE → scored register, refreshed when the architecture changes.
- **Secure design review** — reviewing an architecture for trust-boundary placement, access control, and data protection before build.
- **Security testing** — SAST/DAST triage, dependency and secret scanning, and — for features with a model — red-teaming prompts and evals in CI.
- **Governance and sign-off** — system-register entry, residual-risk acceptance, charter approval, and autonomy-tier decisions for AI systems.
- **Incident support** — kill-switch activation, NIST IR phases, post-incident evidence.

### 0.4 — Role in SDLC

Pre-AI, security sat near the end of the pipeline: a pen-test before release, a checklist at a design gate, a SAST scan in CI. Upstream inputs were architecture diagrams and requirements; downstream hand-offs were findings tickets and a sign-off. The interface to delivery was mostly a gate — pass or block — rather than a design partnership. The recurring failure mode was finding a structural risk too late to fix cheaply.

### 0.5 — How the role changed with AI (general)

AI changed how the security work itself gets done, on every solution — not only the ones with a model in them: a model drafts the DFD, runs the first STRIDE pass, proposes controls, and generates eval cases, turning hours of blank-page work into minutes of review. The judgment (is this threat real, is this control sufficient, who accepts the residual risk) stays human. AI features then add a threat class of their own — which data enters a prompt, which tools an agent may call, whether a control closes a gap or only describes it — pulling part of the security surface to design time; that surface is the subject of the Deep track.

### 0.6 — What changed at L2 (AI-assistant)

The human owns the security artefact; AI copilots the drafting. You prompt a model to generate a first-pass DFD, a STRIDE enumeration, or a control design, then review and correct it. The threat model is a document a person writes with AI help; the evidence pack is assembled and checked by hand before an audit. AI speeds the first draft; nothing it produces ships without a human reading every line.

### 0.7 — What changed at L3 (AI-native)

As the work becomes more automated, it is restructured around agents and policy-as-code: the threat model is regenerated from the architecture on every change; security checks run as a gate in CI; guardrails and access scopes are declared as code, not prose; and a scoped security agent triages findings within a fixed boundary. The human's work shifts to specifying the agent, defining what "pass" means, setting the guardrails and kill-switch, and accepting residual risk. The new artefacts — agent specs, eval rubrics, guardrail context packs, and a governance charter — are what this module's Deep katas produce.

---

## File map

| File | Purpose |
|---|---|
| `900-index.md` | This file — frontmatter, module intro, file map, theory/kata overviews |
| `900-wide-theory.md` | Wide Theory (Blocks 1–7) for all learners; anti-patterns |
| `900-deep-theory.md` | Deep Theory (D1–D10) for specialists; L2/L3 callouts; specialist anti-patterns |
| `900-wide-katas.md` | 5 wide katas (K 9.W.1–K 9.W.5); carry-forward chain |
| `900-deep-katas.md` | 7 deep katas (K 9.D.1–K 9.D.7) for specialists; L2/L3 callouts |
| `900-final-kata.md` | Final Kata (K 9.3) — project-grounded threat-modeling role-agent (Skill / sub-agent) |
| `900-materials-links.md` | Tools, frameworks, reference cases, incident references, intake form |
| `diagrams/` | SVG diagrams embedded in theory files |

---

## Theory contents

### [Wide Theory](900-wide-theory.md) — for all roles

| Section | Learning Outcome | What it covers |
|---|---|---|
| **Block 1 — Security Planning** | Score a threat on Likelihood × Impact; name which CIA property a design decision violates | CIA Triad; Least Privilege; Defense in Depth; the three artefacts any secure solution ships with |
| **Block 2 — Threats & Risk** | Tell AI-specific threats from classical ones; run the OWASP LLM Top 10 checklist; map each to a CIA property and asset; score on Likelihood × Impact (1–5) | Classical vs AI-specific threats; the OWASP LLM Top 10; CIA + asset mapping; 1–5 / 1–25 risk scoring |
| **Block 3 — Reviewing the Design** | Bring the access-scope and blast-radius lens to the architect's design; quantify blast radius as a count | Reading the architect's trust boundaries; access-scope review; blast radius as a count; the AI/human decision split (what AI drafts, what a human must decide) |
| **Block 4 — Secure Engineering Support** | Design a preventive/detective/responsive control triple; write a residual-risk contract | Threat-class (CIA / OWASP) → control-class mapping; three control classes and the control stack; five-field residual-risk acceptance contract |
| **Block 5 — Security Testing** | Name one test tool per threat category; write a bypass-case verification log | Bypass-case testing; SAST/DAST and dependency/secret scanners (Semgrep, Snyk, gitleaks); AI red-team tools (Garak/Promptfoo) for features with a model; verification log requirements |
| **Block 6 — Governance & Compliance** | Screen a feature for EU AI Act obligations; name an approved-gateway control for data-leakage risk | Data-leakage and usage policy; approved-gateway routing for model calls; license scanning; EU AI Act risk buckets and qualified classification |
| **Block 7 — Security Operations** | State the three requirements for a production-ready kill switch; walk the four-step incident loop and map it to the NIST CSF 2.0 Respond/Recover functions | Kill-switch design for any irreversible-action component; the operational incident loop; NIST SP 800-61 Rev.3 (organized around the CSF 2.0 functions); monitoring thresholds |

### [Deep Theory](900-deep-theory.md) — for specialists

| Section | Learning Outcome | What it covers |
|---|---|---|
| **D1 — The AI-Feature Threat Class** | Recognise the threat class a model adds to a feature; apply the lethal-trifecta test | The three distinguishing properties; OWASP LLM top-3 (LLM01/LLM06/LLM02); the lethal-trifecta escalation signal; Responsible-AI dimensions |
| **D2 — AI Factory Threat Surface** | Describe the threat surface across model, prompt, context, agent, tools, data, and HITL | Seven-layer threat surface map; trust boundaries and attack vectors; OWASP LLM Top 10 to surface mapping |
| **D3 — STRIDE Applied to AI** | Explain AI-augmented threat modeling using STRIDE | STRIDE classical vs. AI extension; six-step threat modeling process; AI-accelerated threat modeling constraints; the V1–V15 attack-vector catalog |
| **D4 — Layered Controls** | Design a control stack with UX and cost trade-offs | AI control stack by layer; latency/coverage trade-offs; kill-switch design requirements |
| **D5 — Policy-as-Code and Security Evals** | Explain how policies translate into policy-as-code and CI eval rubrics | Three levels of policy-as-code; eval rubric design; wiring evals into CI; kill-switch in CI |
| **D6 — AI Supply-Chain Security** | Describe end-to-end AI supply-chain security | Six AI supply-chain component categories; provenance and integrity; legal/compliance touchpoints |
| **D7 — Guardrails for Agentic Systems** | Engineer guardrails for agentic systems and quantify residual risk | Four-category guardrail architecture; scope constraints as allowlists; chain risk and blast radius over time |
| **D8 — Autonomous Security Agents** | Architect, scope, and oversee autonomous security agents | Five non-negotiable architecture constraints; scoping requirements; safety cases |
| **D9 — AI Governance Building Blocks** | Recall governance building blocks: register, autonomy tiers, owners, framework alignment | AI system register; autonomy tiers 1–3; SOC 2 / ISO 27001 / GDPR / EU AI Act alignment |
| **D10 — AI Security Champion Model** | Explain the Champion model for driving a team to L3 maturity | Champion role definition; L1→L3 maturity progression; champion metrics; anti-patterns |

---

## [Wide katas overview](900-wide-katas.md)

All five katas run on one solution chosen at K 9.W.1 — your own project, a Reference Case, or a generic solution archetype from the Wide menu — carried through all five without switching.

*Goal:* produce a complete threat-model-to-evidence chain for one solution.

*Superpower moment:* "I built a risk-based plan and mitigated one critical risk end-to-end."

| Kata | Time | What you produce |
|---|---|---|
| **K 9.W.1** — Map the system's surface | ~15 min | `00-assets.md` (asset inventory ranked by sensitivity + AI-surface tag) |
| **K 9.W.2** — Run the OWASP LLM Top 10 checklist | ~15 min | `01-threats.md` (OWASP + classical threat list, 8–15 threats, each mapped to a CIA property and asset) |
| **K 9.W.3** — Score the risks | ~15 min | `02-risks.xlsx` (Likelihood × Impact register; trifecta markers; top critical risk) |
| **K 9.W.4** — Design a mitigation | ~15 min | `03-mitigation.md` (three-class control design + residual-risk contract) |
| **K 9.W.5** — Implement one control + document it | ~15 min | Working control (code/config) + `04-evidence.md` (verification + auditor-readable evidence pack) |

**Total wide kata time:** ~75 min (5 × 15 min)

---

## [Deep katas overview](900-deep-katas.md)

All seven katas use the StarAssist v2 running case (L3 agentic JIRA assistant with People Central write access) — commit to one system before K 9.D.1 and carry it through all seven without switching. (The five published AI reference archetypes in the module Materials (**900-SECURITY:Materials**, curriculum repo: `./modules/900-security/900-materials-links.md`) are alternates if StarAssist doesn't fit your project.)

*Specialist outcome:* a complete AI-security pack — use-case decomposition, AI-feature threat model, eval rubric + guardrail context pack, AI governance charter, and an agentic vulnerability-analysis report — production-grade enough to gate a Tier 3 AI system.

| Kata | Time | What you produce |
|---|---|---|
| **K 9.D.1** — Decompose the use case | ~30 min | `00-decomposition.md` — scope, consumers, oversight boundary, pipeline integration point |
| **K 9.D.2** — Model the data flow + run STRIDE | ~30 min | `01-dfd.mmd` + `02-stride.md` — DFD with trust boundaries + STRIDE-per-Element enumeration |
| **K 9.D.3** — Score and mitigate | ~30 min | `03-risks.md` — scored register, mitigations, residual risk, sign-off owner |
| **K 9.D.4** — Define eval criteria + run the attack | ~30 min | `04-eval-criteria.md` + `05-attack-log.md` — eval rubric + executed red-team attack |
| **K 9.D.5** — Build the evaluator + pack the guardrail context | ~30 min | `06-evaluator/` + `07-guardrail-pack.md` — runnable evaluator + guardrail context pack |
| **K 9.D.6** — Write the governance charter | ~30 min | `08-charter.md` — system-register entry, threat-to-owner map, approval gates, review cadence, sign-off |
| **K 9.D.7** — Run an agentic vulnerability analysis | ~30 min | `09-agentic-vuln-report.md` — an AI agent's scoped vuln scan over the solution, with a known-issue baseline and human-triaged findings |

**Total deep kata time:** ~210 min (7 × 30 min)

---

## Human-owned decisions — always

AI drafts in this module. Humans decide:

- **Residual-risk acceptance** — a named individual accepts residual risk with an expiry date and documented re-evaluation triggers; AI cannot sign off. Generic ownership is the single most-cited audit failure pattern in 2025–2026 SOC 2 reports.
- **Kill-switch decisions** — the human who can stop an agent at 03:00 must be named before the agent ships. An untested kill-switch is a hypothesis.
- **Autonomy tier classification** — classifying a Tier 3 system as Tier 2 to avoid governance overhead is a governance failure, not a design decision.
- **Governance charter approval** — a charter signed only by Security is incomplete. The requesting-side owner must also sign, accepting the autonomy tier and residual risks.
- **EU AI Act classification** — screen every in-scope production AI system by intended purpose and document whether Article 6 and a relevant Annex I or Annex III category apply. This is a legal determination that AI can assist but cannot make.

See the Deep Theory (**900-SECURITY:Deep:Theory**, curriculum repo: `./modules/900-security/900-deep-theory.md`) — Autonomous Security Agents (D8) and AI Governance Building Blocks (D9) — for the full accountability discussion.

---

## 4 — Carry-Forward

This module **consumes from** the Product Management & BA, Engineering, and Infrastructure & Operations modules — the agentic vulnerability analysis (K 9.D.7) runs over the Engineering **Feature Evidence Chain** (the implementation and its test evidence), and the threat model secures the feature and the infrastructure defined upstream — and **carries forward to** the Delivery & Project Management and Assembly Line modules. The full per-artefact edges, fallbacks, and the Deep governance-pack chain live in the module Materials (**900-SECURITY:Materials**, curriculum repo: `./modules/900-security/900-materials-links.md`), Carry-Forward Catalog.

### 4.1 — Evidence pack and governance pack

| Artefact | Produced in | Consumed by |
|---|---|---|
| `04-evidence.md` — working control + auditor-readable **evidence pack** | K 9.W.5 (Wide) | **Delivery & Project Management** (risk register, status reporting); **Assembly Line** (portfolio) |
| Deep governance pack (`00-decomposition.md` → `08-charter.md`) | K 9.D.1–6 (Deep) | **Delivery & Project Management** (AI-readiness gate); **Assembly Line** (Security subagent) |

The Wide kata chain (`00-assets.md` → `01-threats.md` → `02-risks.xlsx` → `03-mitigation.md` → `04-evidence.md`) is internal to this module; only `04-evidence.md` leaves the Wide path.

### 4.2 — Threat-Modeling Assistant Role-Agent Spec

- **Artefact name:** Role-Agent Spec.
- **Source:** Final Kata K 9.3 (all learners; specialists add the depth-add sections — V1–V15 enumeration, autonomy-tier branching, eval-of-evals).
- **Consuming stage(s):** **Assembly Line** (primary — lists it in the agent roster a joining teammate reads, and loads `.claude/skills/security/` or `.claude/agents/security.md` when no Security partner is on the team); informs **Delivery & Project Management** status reporting via the K 9.W.5 evidence-pack chain.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the guardrails (human-owned decisions) inline; the 8-platform compatibility matrix is bundled as `REFERENCE.md` (reference material, not a spec field).
- **Engine guide target:** `.ai-run/guides/security/security-practices.md`, under header `## Threat model + security verification cases (from Module 900 — Security)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** `tech-lead-reviewer` overlay — Module 1111's decision-router uses it at gate `feature.verification`; the spec's escalation triggers map to its `decision` / `confidence` / `risk_flags` verdict.

---

## 5 — Assessment

### Knowledge Check

*Answer from memory. Then verify against the theory section cited.*

1. A web app forwards a user-supplied search string from its public API straight into a query the backend service builds against the customer database, with no validation at the boundary. Is this an AI-specific threat or a classical one, which OWASP LLM Top 10 category does it fall under (if any), and which CIA property does it put at risk? *(Wide Theory — Block 2)*

2. Name the three legs of the lethal trifecta, and explain why removing any one leg contains the blast radius of a successful prompt injection. Which kind of system has all three legs live almost by definition? *(Deep Theory — D1)*

3. An auditor asks for evidence that your output PII filter operated during the last quarter. Your K 9.W.5 evidence pack says "tested manually." What is missing, and what two artefacts would make this finding go away? *(Kata — K 9.W.5)*

### Self-Reflection

*Compare your current practice against the L3 standard below. Be concrete: name a specific feature or sprint.*

1. For a solution your team shipped in the last 90 days: is its AI surface tagged (which of the three AI-specific properties are live) and its assets inventoried by sensitivity? Does the risk register have at least one Critical-scored threat with a named owner and an expiry date? If either is absent, which Theory Anti-Pattern (Theory intro) is operating?

2. For the same solution: is every external input treated as untrusted, and does each component hold only the access its job needs? Name one component with more access than its job requires, and what you would scope it down to. If it takes irreversible real-world actions, is a kill-switch documented with a named owner? *(Block 3, Block 7)*

3. Take the top critical risk from a solution your team shipped. Is there a control with a named owner, a test that proves it actually blocks the attack (not the happy path), and an evidence line an auditor could read in two minutes? Name the one that is missing — that gap is your next action.
