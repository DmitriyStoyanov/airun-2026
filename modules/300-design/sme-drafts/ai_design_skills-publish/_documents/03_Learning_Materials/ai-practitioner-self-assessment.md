# AI Practitioner Self-Assessment

> **Self-check by the designer.** A structured way for a designer to walk through Practitioner-level expectations and honestly evaluate their own coverage. Anchored to the Practitioner profile in [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md).
>
> **This is self-assessment only.** Formal evaluation (with manager / RM walkthrough, portfolio review, sign-off) is a separate process — see [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md) for the full Lens A + B + C flow. This document is purely Lens A.
>
> **Prerequisite:** Designer is already confirmed AI-Ready (see [`ai-ready-self-assessment.md`](ai-ready-self-assessment.md)). This document does not re-check AI-Ready Mandatory.
>
> **Two versions:**
> - **Short version** (~20 min) — quick check of *current AI Practitioner status* before quarterly review or as periodic self-orientation.
> - **Full version** (~60 min) — thorough self-evaluation when preparing for promotion from AI-Ready to AI Practitioner.

---

## How to Use

1. **Pick the version** — short for routine self-check; full when preparing for a Practitioner promotion conversation.
2. **Walk through items honestly** — tick "Yes" only when you have a real artifact / evidence from a real engagement.
3. **Apply the Compensation Rule** (see § Compensation Rule below) — Practitioner does not require 100% — strong evidence on some sub-skills can offset gaps on others, within boundaries.
4. **Read your self-determined verdict** from § Outcomes — this is what you tell yourself and bring into a career conversation.
5. **Optional:** at the end, schedule a 30-min joint walkthrough with your RM or Lead Designer to discuss the result together. This is **not** a separate evaluation step — just a sanity-check conversation. The formal evaluation (if needed) is the separate process in [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md).

This is a **portable PDP artifact** — keep it on your profile, refresh every 6 months until Practitioner is confirmed; afterwards refresh every 12 months.

---

## Sub-skill scope split for Practitioner

The Practitioner profile spans ~25 sub-skills. They are not all equal for assessment purposes:

| Tier | What it is | Compensation rule |
|---|---|---|
| **Mandatory Spine (6 items)** | Sub-skills that *define* what a Practitioner is. Without these, the designer is not a Practitioner. | Maximum 1 item may be "Partial" with strong evidence elsewhere; no item may be "No". |
| **Expected (~16 items)** | Strong default — Practitioner is expected to hold all of these at Applied. | ≥70% "Yes" with evidence; gaps can be offset by particularly strong Expected items or Optional Tier 2 basic. |
| **Optional Tier 2 basic (8 items)** | Generalist-scope competency in Tier 2-typical sub-skills. Not required; demonstrates breadth. | Bonus — contributes to "AI Practitioner+" status. |

---

# SHORT VERSION

**~20 minutes. Use for routine self-check before quarterly review.**

## Self-Check

Tick "Yes" only if you have **demonstrable evidence on a real engagement** in the last 6–12 months — not a course completion or theoretical understanding.

| # | Capability area | Yes / No | One-line evidence |
|:---:|---|:---:|---|
| 1 | I have authored at least one **AI feature SPEC.md** (or equivalent machine-readable spec) that the dev team consumed without major rework. *(anchor: 4-1 SDD)* | ☐ | |
| 2 | I have produced at least one **intent inventory** (or intent map) for a conversational / assistive AI feature, derived from real user data. *(anchor: 5-1 Conversational Happy-Path Design)* | ☐ | |
| 3 | I have shipped at least one **behavioral prototype** for an AI feature in Lovable, Figma Make, or equivalent. *(anchor: 2-4)* | ☐ | |
| 4 | I have authored at least one **algorithmic risk-and-bias review** at Applied level (table format, severity × user group × mitigation) on a real product. *(anchor: 6-2 AI Risk & Compliance Audit, Applied)* | ☐ | |
| 5 | I have run at least one **AI UX heuristic evaluation** producing a scorecard / findings report. *(anchor: 8-1 AI UX Evaluation Methods)* | ☐ | |
| 6 | I have produced at least one **AI service blueprint** (current state + target state with AI components mapped). *(anchor: 9-1)* | ☐ | |
| 7 | I can apply **AI disclosure patterns at Applied level** — designed at least one disclosure component library or disclosure pattern set for a real product. *(anchor: 6-1 AI Trust UI Patterns, Applied)* | ☐ | |
| 8 | I have designed at least one **conversational flow** with error / refusal / HITL handling (full state machine, not just happy path). *(anchor: 5-1 Happy-Path + 5-2 Sad-Path)* | ☐ | |
| 9 | I have authored at least one **acceptance criteria document** with AI-specific bounds (confidence thresholds, refusal triggers). *(anchor: 4-2 AI User Stories & AC)* | ☐ | |
| 10 | I have designed at least one **explicit feedback UI** (thumbs / regenerate / "why this?") for an AI feature. *(anchor: 7-1)* | ☐ | |
| 11 | I have produced at least one **edge-case catalogue** or out-of-distribution input library for an AI feature. *(anchor: 8-3 AI Red-Teaming & Edge Case Analysis)* | ☐ | |
| 12 | I have designed at least one **synthetic persona test plan** for an AI feature. *(anchor: 8-2 Synthetic Persona Testing)* | ☐ | |

## Short Version Self-Verdict

| Score | Self-verdict | What this means |
|---|---|---|
| **12/12** | Strong Practitioner | You're confident across the spine; quarterly review is a formality |
| **10–11/12** | Practitioner with gaps | Identify the 1–2 missing items and bring them into your next 6-month growth plan |
| **7–9/12** | Likely Partial | Consider running the Full Version below to identify exactly where to grow |
| **≤6/12** | Not yet Practitioner | Stay AI-Ready; build the missing artifacts on the next engagement — see [`ai-practitioner-growth-plan.md`](ai-practitioner-growth-plan.md) |

---

# FULL VERSION

**~60 minutes. Use when preparing for promotion conversation from AI-Ready to AI Practitioner.**

## Self-Assessment

### 1. Mandatory Spine (6 items)

These 6 sub-skills define what it means to be an AI Practitioner. Without these, the designer is not a Practitioner — there is no skill that compensates for their absence.

| # | Sub-skill | I have produced evidence | Yes / Partial / No | Evidence (artifact + project + date) |
|:---:|---|---|:---:|---|
| M1 | [4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md) | SPEC.md authored for at least one AI feature; dev team consumed without major rework | ☐ | |
| M2 | [5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md) | Intent inventory built from real source (≥40 intents from tickets/chat logs) | ☐ | |
| M3 | [2-4 AI Behavioral Prototyping](../../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md) | Behavioral prototype shipped (Lovable / Figma Make), validated by stakeholders | ☐ | |
| M4 | [6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md) Applied | Risk-and-bias review table for real product (severity × user group × mitigation) | ☐ | |
| M5 | [8-1 AI UX Evaluation Methods](../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) | Heuristic eval scorecard (Nielsen + Amershi or equivalent) produced and used | ☐ | |
| M6 | [9-1 AI Service Blueprinting](../../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md) | Service blueprint (current + target state) for an AI-touched engagement | ☐ | |

**Spine rule:** Max 1 item may be "Partial" with very strong evidence elsewhere. No item may be "No". A single "No" on the Spine = automatic Gap verdict.

### 2. Expected Sub-skills (~24 items)

Practitioner is expected to hold all of these at Applied level. Gaps are compensable per § Compensation Rule.

**Skill 1 — AI Literacy and Ethics (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E1 | [1-1 AI Feasibility Assessment](../../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md) Applied | AI feasibility & desirability assessment for a real feature | ☐ | |
| E2 | [1-2 AI Trust & Guardrail Design](../../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md) | Behavioral guardrails policy for a product team | ☐ | |
| E3 | [1-2 AI Trust & Guardrail Design](../../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md) | Ethics review memo or ethical no-go for a flagged feature | ☐ | |

**Skill 2 — AI-Augmented Production (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E4 | [2-3 Explainable & Predictive AI UX](../../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md) | "Why this?" / explainability UI for a real AI feature | ☐ | |
| E5 | [2-2 AI-Generated UI Design](../../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) | Full UI generated via Figma Make / Lovable, audited against design system | ☐ | |
| E6 | [2-3 Explainable & Predictive AI UX](../../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md) | Predictive UX design specs for a prediction-driven feature | ☐ | |
| E7 | [2-1 AI-Generated Assets](../../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) | AI-generated asset audit report (brand fit, technical quality, accessibility, IP) | ☐ | |

**Skill 3 — AI Prompt Engineering & Content Architecture (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E8 | [3-2 AI Semantic Risk Assessment](../../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md) | Semantic risk assessment / output evaluation matrix | ☐ | |
| E9 | [5-3 Multimodal AI Experience Design](../../_ready_to_levelup/sub-skills/5-3-multimodal-ai-experience-design.md) | Multimodal generation experiments (text + image / audio) | ☐ | |

**Skill 4 — AI Design-to-Code Delivery (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E10 | [4-2 AI User Stories & Acceptance Criteria](../../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) | Acceptance criteria with confidence thresholds / refusal triggers | ☐ | |

**Skill 5 — Conversational Design (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E11 | [5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md) — flow area | Conversational state diagram for a real AI feature | ☐ | |
| E12 | [5-2 Conversational Sad-Path Design](../../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md) — error/refusal area | Error state + refusal copy library (5+ patterns) | ☐ | |
| E13 | [5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md) — latency area | Latency / streaming UX patterns documented and applied | ☐ | |
| E14 | [5-2 Conversational Sad-Path Design](../../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md) — HITL area | HITL escalation flow for a conversational AI feature | ☐ | |

**Skill 6 — AI Trust UX Patterns (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E15 | [6-1 AI Trust UI Patterns](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md) Applied — disclosure pattern area | Disclosure component library (Figma) for an AI product | ☐ | |
| E16 | [6-1 AI Trust UI Patterns](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md) Applied — provenance pattern area | Provenance / citation UI for retrieval-grounded feature | ☐ | |

**Skill 7 — AI Feedback Loop Design (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E17 | [7-1 Experience Telemetry & AI Feedback](../../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md) | Thumbs / regenerate / "why this?" explicit feedback UI shipped + implicit tracking event spec | ☐ | |
| E18 | [7-2 AI Performance & Compliance Dashboards](../../_ready_to_levelup/sub-skills/7-2-ai-performance-compliance-dashboards.md) Awareness | Project-scoped performance / compliance dashboard sketch / requirements | ☐ | |

**Skill 8 — AI Experience Evaluation (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E19 | [8-1 AI UX Evaluation Methods](../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) — usability area | Usability test script + results for an AI feature | ☐ | |
| E20 | [8-3 AI Red-Teaming & Edge Case Analysis](../../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md) | Edge-case catalogue / OOD input library | ☐ | |
| E21 | [8-2 Synthetic Persona Testing](../../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md) | Synthetic persona card template + test plan + results | ☐ | |

**Skill 9 — AI Business Strategy (Applied):**

| # | Sub-skill | Evidence type | Yes / Partial / No | Evidence |
|:---:|---|---|:---:|---|
| E22 | [9-3 Human-AI Hybrid Workflow Design](../../_ready_to_levelup/sub-skills/9-3-human-ai-hybrid-workflow-design.md) | Hybrid workflow design for an AI-augmented service | ☐ | |
| E23 | [9-4 Human-Agent Teaming Strategy](../../_ready_to_levelup/sub-skills/9-4-human-agent-teaming-strategy.md) | Teaming strategy for a multi-agent or HITL scenario | ☐ | |
| E24 | [9-2 AI-Driven Process Modernization](../../_ready_to_levelup/sub-skills/9-2-ai-driven-process-modernization.md) | Process modernization plan with AI re-engineering | ☐ | |

### 3. Optional Tier 2 Basic (8 items, bonus)

Demonstrating basic / generalist competency in Tier 2-typical sub-skills shifts the designer toward **AI Practitioner+** and signals readiness for future Tier 2 specialization (not required for 2026 Practitioner).

| # | Sub-skill | Evidence type | Yes / No | Evidence |
|:---:|---|---|:---:|---|
| O1 | [2-4 Design System AI Automation](../../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md) basic | Generated component variations via Figma Make / AI for a real design system | ☐ | |
| O2 | [2-6 AI UX Debt Measurement](../../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md) basic | Edit Distance tracked on own project | ☐ | |
| O3 | [3-4 AI Information Architecture](../../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md) basic | Project-level RAG-ready content model / IA | ☐ | |
| O4 | [3-3 Prompt Library Governance](../../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md) basic | Project prompt library with versioning / review notes | ☐ | |
| O5 | [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) basic — tokens area | Consumed existing token pipeline; can describe how | ☐ | |
| O6 | [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) basic — MCP area | Used Claude Code with Figma MCP (or equivalent MCP-enabled flow) | ☐ | |
| O7 | [4-4 AI-Augmented CI/CD Workflow](../../_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md) basic — CI/CD area | Participated in AI-augmented CI/CD on a real project | ☐ | |
| O8 | [4-4 AI-Augmented CI/CD Workflow](../../_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md) basic — agent area | Used AI agent design-to-code workflows on own task | ☐ | |

---

## Compensation Rule

Practitioner promotion does NOT require 100% coverage. Apply this rule when interpreting the self-assessment:

**Mandatory Spine (6 items):**
- All 6 must be "Yes" OR exactly 1 may be "Partial" with **very strong** evidence on the Expected section (≥90% Yes with quality artifacts).
- Any "No" on Spine → **automatic Gap verdict** (designer is not yet Practitioner).

**Expected (~24 items):**
- ≥70% "Yes" with evidence (i.e. ≥17/24).
- Gaps on individual Expected items can be offset by:
  - 2+ items in same Skill module rated "Confident" by manager during Part B walkthrough
  - At least 1 Optional Tier 2 basic "Yes" with quality artifact
  - Strong artifact in adjacent Skill module that demonstrates the missing capability indirectly

**Optional Tier 2 basic (8 items):**
- 0+ "Yes" — not required, bonus only
- ≥4 "Yes" with evidence → designer qualifies for "AI Practitioner+"

**Examples of valid compensation:**

| Designer profile | Verdict | Reasoning |
|---|---|---|
| Spine 6/6 Yes; Expected 22/24 Yes; Optional 6/8 Yes | **AI Practitioner+** | Strong on all bars, Optional bonus |
| Spine 6/6 Yes; Expected 18/24 Yes; Optional 2/8 Yes | **AI Practitioner** | All Spine + meets Expected threshold |
| Spine 5/6 Yes + 1 Partial (M5 8-3 weak); Expected 23/24 Yes incl. very strong 8-2 + 8-6 | **AI Practitioner** | Spine Partial compensated by strong evaluation artifacts elsewhere |
| Spine 4/6 Yes + 2 Partial | **Partial — Growth Plan** | Too many Spine gaps; not yet Practitioner |
| Spine 5/6 Yes + 1 No (any) | **Gap — Stay AI-Ready** | "No" on Spine breaks the rule, regardless of compensation |

---

## Self-Verdict (Full Version)

Apply the Compensation Rule above to your scores, then pick your honest self-verdict:

| Verdict | Self-criteria | What to do next |
|---|---|---|
| **☐ AI Practitioner+ — I'm here** | Spine 6/6 Yes · Expected ≥85% Yes · Optional ≥4/8 Yes | Bring this to your next career conversation; consider yourself a candidate for Tier 2 specialization vector when activated |
| **☐ AI Practitioner — I'm here** | Spine 5–6/6 Yes (with compensation if 1 Partial) · Expected ≥70% Yes | Bring this to your next career conversation as the basis for promotion discussion |
| **☐ Partial — Almost there** | Spine 5/6 with compensation but Expected <70% | Identify the weak areas; plan 3–6 months of targeted growth using [`ai-practitioner-growth-plan.md`](ai-practitioner-growth-plan.md); self-reassess in 3 months |
| **☐ Not yet — Stay AI-Ready** | Spine has any "No" OR Spine ≤4/6 | Stay AI-Ready and consciously target the missing Spine artifacts on your next engagement; reassess after 6–9 months |

**My growth plan (optional but recommended):**
- Weak sub-skills to focus on: ____________________________________
- Target artifacts to produce in next 3–6 months: __________________
- Target self-reassessment date: __________________
- Mentor / Practitioner+ or Lead I'll consult: __________________
- Anchor: [ai-practitioner-growth-plan.md](ai-practitioner-growth-plan.md) for the 6–9 month roadmap

---

## Optional: Joint Walkthrough with RM / Lead Designer

After completing self-assessment, you may schedule a **30-min walkthrough call** with your RM or Lead Designer to discuss your verdict together. This is **not** a formal evaluation step — it's a sanity-check conversation:
- You walk through your scores and your reasoning
- They probe 2–3 areas where you scored highest (to confirm understanding) and 1–2 where you scored lowest (to identify growth path)
- You leave with shared alignment on your current state and next steps

**This is informal.** The formal Practitioner evaluation (manager-led walkthrough + portfolio review + RM sign-off) is a separate process — see [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md). Use this self-assessment as input to that formal process when promotion is on the table.

---

## Notes on Use

- **Lens reference:** This document is **Lens A only** (self-assessment) from [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md). Lens B (portfolio review) and Lens C (RM sign-off) are separate processes the framework describes.
- **Frequency:** Run **before any promotion conversation** (full version) and **every 6–12 months** for self-orientation (short version).
- **Designer effort:** ~20 minutes (short) or ~60 minutes (full), self-paced, on your own time.
- **Self-check questions** inside each sub-skill card (`_ready_to_levelup/sub-skills/`) are richer than yes/no above — if you scored "Partial" or "No" on an item, the relevant sub-skill card has deeper self-check questions and learning anchors.
- **Tier 2 path:** Consistently scoring AI Practitioner+ over 2–3 cycles, with strong specialization signal (e.g., 5+ DesignOps-typical artifacts, deep Architect work), positions you as a Tier 2 candidate when those tracks activate post-2026.

---

## Related Documents

- [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md) — full profile definitions (AI-Ready / Practitioner / Team Lead)
- [ai-skill-assessment-framework.md](ai-skill-assessment-framework.md) — Lens A / B / C framework
- [ai-ready-self-assessment.md](ai-ready-self-assessment.md) — prerequisite (must be confirmed AI-Ready first)
- [ai-practitioner-growth-plan.md](ai-practitioner-growth-plan.md) — 6–9 month growth roadmap for designers in Gap or Partial state *(to be created — Phase 1 step 4)*
- [requirements-to-ai-artifacts.md](../04_Playbooks/requirements-to-ai-artifacts.md) — Confident / Partial / Gap criteria per Lens B artifact *(to be created — Phase 1 step 7)*
- [first-week-on-ai-project.md](../04_Playbooks/first-week-on-ai-project.md) — produces several Spine artifacts on a real engagement
- [templates/project-artifact-flow-cases.md](../06_Design_Outcome_Templates/project-artifact-flow-cases.md) — case studies showing portfolio artifacts in real engagements
