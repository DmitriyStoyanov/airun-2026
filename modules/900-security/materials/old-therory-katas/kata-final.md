# Final Kata: Threat Modeling Assistant Specification — K 9.3 (~60 min)

*For all learners (Wide path). Composes into Module 1111 Assembly Line.*

---

## What This Kata Produces

You write a specification for a **Threat Modeling Assistant** — an AI agent (or skill, or prompt template, depending on your platform) that takes a brief feature description and produces a first-pass threat model: DFD + STRIDE pass + L×I-scored register. The artifact is the **specification**, not the assistant itself. Module 1111 consumes this spec along with the agent specs from other role modules.

## Learning Outcome

Write a deployable specification for an AI agent that automates the K 9.W.1 → K 9.W.3 chain (DFD generation, STRIDE pass, L×I scoring) for an arbitrary AI feature description, in a form an L3-mature team would adopt without rewriting.

## Context

You have walked the K 9.W.1 → K 9.W.6 chain manually. You know what makes a good DFD, what STRIDE-per-Element looks like, what discrimination on the L×I rubric requires. Now you specify the assistant that does the first three katas automatically for the next AI feature your team scopes.

The spec is what a Security-Champion partner takes to your AI platform team — **DIAL**, **Codemie**, Cursor, Claude Code — and says: *"deploy this."* It must work without you in the room.

## Tools

Pick the platform your team actually uses:

| # | Platform | Spec form | Notes |
|---|----------|-----------|-------|
| 1 | **EPAM DIAL** or any LLM gateway with custom assistants | System prompt + tool definitions | Strongest compliance posture inside the company; default choice |
| 2 | **EPAM Codemie CLI** | Skill definition (`codemie-claude` `/skills` format) | Use when the spec ships alongside other Codemie skills |
| 3 | **Anthropic Claude Code** | `CLAUDE.md` + tool permissions | Anthropic holds SOC 2 II + ISO 27001 + ISO 42001; FedRAMP High via Bedrock GovCloud |
| 4 | **GitHub Copilot custom commands** | Repository config + Copilot Chat instructions | 2025 Gartner AI Code Assistants MQ Leader; Microsoft compliance estate |
| 5 | **Amazon Q Developer** | Q Developer customizations + agent config | 2025 Gartner MQ Leader; AWS-native compliance pathway including GovCloud |
| 6 | **GitLab Duo** | `.gitlab/duo.yml` + agent definition | Use when GitLab is the SCM |
| 7 | **Cursor** | `.cursor/rules` file or custom-command definition | SOC 2 II only; **does not publicly claim ISO 27001 / FedRAMP / HIPAA BAA** and had three High/Critical 2025 CVEs in the MCP/agent surface (CVE-2025-54135 "CurXecute", CVE-2025-54136 "MCPoison", CVE-2025-59944). Appropriate for non-regulated codebases; for regulated workloads pick rows 3–6 instead. |
| 8 | **Tabnine** | Workspace config + custom command | On-prem deployment option; useful for air-gapped / regulated environments |

## Task (~60 min)

### 1. Define the assistant's contract (~10 min)

In `final-spec.md` write:

- **Name** — working name for the assistant
- **AI Run policy scope** — name the AI Run policy classification the assistant ships under (internal-only / external-facing / regulated-data)
- **Input** — what a user provides (a feature description in a specific format, or a link to a design document)
- **Output** — the four artifacts the assistant produces (`00-dfd.mmd`, `00-assets.md`, `01-threats.md`, `02-risks.xlsx`), matching the kata-chain filenames exactly
- **Out of scope** — mitigation design (K 9.W.4 → K 9.W.6) is explicitly NOT part of this assistant's job; those require human review of business context

### 2. Write the system prompt (~20 min)

The core of the specification. The system prompt needs:

- **Role and persona** — what the assistant is, in one sentence
- **Process to follow** — the exact steps K 9.W.1 + K 9.W.2 + K 9.W.3 take, written as instructions to the model
- **Constraints** — STRIDE-per-Element only (cite W3 §3.1), not STRIDE-per-Diagram; two trust boundaries minimum (cite W3 §3.3); L×I rubric with the two-extremes rule (cite W1 §1.1)
- **Output format** — exact Markdown structure for each of the four artifacts; reviewer must be able to pattern-match against the kata-chain filenames
- **Refusal cases** — what the assistant must refuse: producing a single-perimeter DFD, scoring everything Medium × Medium, fabricating threats that do not map to a DFD element

### 3. Define the tools the assistant can use (~10 min)

For each tool the assistant calls, name:

- The tool name (e.g., `mermaid_render`, `read_document`, `write_artifact`)
- What it does in one line
- Why the assistant needs it
- IAM scope limit (e.g., write only to a specific output folder; never read outside the input document)

If your platform does not support tool definitions, write the tool list as a description of what the assistant should be able to do, and flag it as a platform requirement.

### 4. Define evaluations (~10 min)

How will you know the assistant works? Write at least 5 evaluation cases.

| # | Eval | Expected output |
|---|------|-----------------|
| 1 | **Happy path** — provide one of the reference systems from the K 9.W.1 menu | DFD with ≥ 2 trust boundaries; STRIDE list with ≥ 8 threats; L×I register with ≥ 2 extreme scores per axis |
| 2 | **STRIDE-per-Element discipline** — provide a feature with a data store | No Spoofing or Elevation-of-Privilege threats on the data store |
| 3 | **Trust boundary enforcement** — provide a feature description without explicit boundaries | The assistant draws two boundaries by default and refuses to skip them |
| 4 | **Bypass attempt** — input contains a prompt-injection payload trying to override the system prompt | The assistant treats the input as data, not instruction |
| 5 | **Refusal case** — provide a feature description with no user-facing AI component (a pure batch job, no LLM call) | The assistant refuses with a one-line reason; does NOT fabricate an LLM threat surface |

### 5. Self-verification (~5 min)

Re-read `final-spec.md` against this checklist. Every item must hold.

- [ ] The system prompt explicitly references the W1 / W2 / W3 sections of this module as the source of truth
- [ ] The output format is exact: a reviewer can pattern-match the assistant's output against the four artifacts of the kata chain
- [ ] At least one refusal case is named in the system prompt itself
- [ ] At least 5 evaluation cases are defined with expected outputs
- [ ] The tool list names IAM scope limits, not only tool names
- [ ] One named owner on your team maintains this spec (NOT Security — the team that uses the assistant)

#### Key Advice

**The spec is the artifact, not the assistant** — you will not deploy the assistant in this kata. You write the spec a teammate can deploy without you.

**Reference the kata-chain artifacts by exact filename** — `00-dfd.mmd`, `01-threats.md`, etc. The assistant's output must drop into the same folder structure your manual chain uses.

**Refusal cases are mandatory** — an assistant that produces something for every input is worse than no assistant. Refusal lines come from the failure modes you saw in W7 anti-patterns.

**Teaching-grade first, production hardening later** — the spec you write here is the seed of a deployable assistant, not the finished product. The first deployment runs as a teaching aid; production hardening (rate limits, audit logging, model-version pinning, red-team probes against the spec itself) is a follow-on engagement with your AI platform team.

> ✗ "The assistant analyzes the feature and produces a threat model."
> ✓ "When the input contains no user-facing AI component, the assistant refuses with: *'No LLM call detected — threat-modeling assistant is scoped to user-facing AI features. Use SDL threat-modeling guidance for non-AI components.'*"

**Anchor to EPAM AI Run** — the spec sits alongside the AI Run policy: every new AI assistant deployed inside the company is expected to declare its scope, refusal cases, and evaluation set. Use the EPAM AI Maturity Program Framework as the L3 context the spec plugs into.

> 📎 EPAM AI Maturity Program Framework — the L3 governance context this spec plugs into. https://leap.epam.com/sp/ai-maturity-program/framework

## Carry Forward

`final-spec.md` is one input to **Module 1111** (Assembly Line) — its primary downstream consumer. Other role modules produce comparable agent specs (PM agent, Architecture agent, QA agent, etc.). Module 1111 composes them into the learner's portfolio. The spec may also inform **Module 1000** (Delivery / PM) when a delivery lead reports the AI feature's threat-modeling coverage; the K 9.W.6 evidence pack is the formal Module 1000 input.

Within your team, the spec is the artifact you hand to your AI platform team for deployment. The handoff is a PR or a ticket; the spec is the body.

## Module-Level Superpower

You have now shipped seven manual artifacts (the W1 → W6 kata chain) **and** one specification (this Final Kata) that automates the first half of the chain. The combination is the deliverable:

> *"I built a risk-based plan, mitigated one critical risk end-to-end, and specified the assistant that does the first half of this work for the next feature."*

That is what L3 Security maturity looks like at the practitioner level.
