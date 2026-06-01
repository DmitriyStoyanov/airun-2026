# AI Trust UX Patterns

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M2 — AI Product & System Logic
**Scope:** UX, Service, Content

## Description

Designs **interface patterns** that build user trust in AI products through three coordinated practice areas: user-facing transparency UI, defensive failure-recovery design, and risk/compliance audit. This skill owns the **UI-pattern execution layer** of trust — the disclosure labels, provenance UI, confidence indicators, consent panels, fallback flows, refusal copy, and risk-audit artifacts that make AI behavior visible, recoverable, and gatekeepable. Skill 1 (AI Literacy and Ethics) owns the parallel **knowledge / policy / governance layer**.

## Sub-skills

| Sub-skill                                                                                              | Entry Level | Description                                                                                                                              |
| ------------------------------------------------------------------------------------------------------ | ----------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| [AI Trust UI Patterns](../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md)                    | Awareness   | User-facing transparency UI: disclosure labels, provenance/citation UI, consent flows, confidence indicators, explainability panels      |
| [AI Risk & Compliance Audit](../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)          | Awareness   | Algorithmic risk identification, bias review, privacy control patterns, regulatory compliance mapping (EU AI Act, GDPR, FTC)              |
| [AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md)      | Applied     | Fallback flows, graceful degradation, refusal handling, HITL escalation for high-stakes AI decisions                                     |

---

## Proficiency Levels

**Awareness:** Recognizes algorithmic risks (bias, errors, privacy leakage, drift) and accessibility gaps in AI-generated content. Adds visible AI disclosure labels and integrates static source badges and simple document links (citations) to provide basic transparency. Identifies where safety fallbacks or human escalation are needed.

**Applied:** Designs full transparency UI sets (disclosure, provenance, consent, confidence) as a coherent system. Builds safety fallback paths and HITL escalation for high-stakes decisions. Authors risk-and-bias review tables and basic privacy control patterns. Maps regulatory requirements to UI decisions on engagement scope.

**Systemic:** Ensures product compliance with regulatory frameworks (EU AI Act, GDPR). Conducts systemic bias audits across product portfolio. Designs cross-product disclosure standards and defensive AI design policies. *Back-end audit-trail infrastructure for AI outputs and feedback data is Tier 2 AI Experience Architect territory* — Practitioner recognizes the need, briefs Architect, integrates result.

## Design Outputs

**User-facing trust UI (anchor: 6-1 AI Trust UI Patterns):**
- AI disclosure labels and badges
- AI Provenance UI components (watermarks, citations, source panels)
- Confidence score visualizations
- Consent flows & Transparency panels
- Explainability UI ("Why this?" panels, decision rationale)
- Disclosure component library (Figma) — grouping artifact

**Safety / defensive UX (anchor: 6-3 AI Safety & Defensive Design):**
- AI safety fallback flows (graceful degradation, refuse-to-answer, safety handoffs)
- Safety HITL escalation interfaces

**Risk and compliance audit (anchor: 6-2 AI Risk & Compliance Audit):**
- Algorithmic risk-and-bias review tables
- Bias audit framework (Practitioner+ scope, cross-demographic)
- AI privacy control patterns
- Compliance posture map (per regulatory regime)
- Compliance audit report

## Integrated Capabilities

**6-1 AI Trust UI Patterns:**
- Designs disclosure patterns (labels, badges, copy, placement)
- Designs provenance and citation UI
- Designs confidence calibration UX
- Designs consent and transparency flows
- Designs explainability UI ("Why this?" panels, decision rationale)
- Recognizes when Expert-level provenance infrastructure (back-end audit-trail) is needed; briefs AI Experience Architect; integrates result

**6-3 AI Safety & Defensive Design:**
- Designs defensive UX for AI safety (fallback, refusal, graceful degradation, HITL escalation)

**6-2 AI Risk & Compliance Audit:**
- Identifies algorithmic risk and bias at the UI layer
- Designs AI data privacy patterns
- Maps regulatory compliance (EU AI Act, GDPR, FTC) to design decisions

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/6-trustworthy-ai-design.md`.


#### Skill title
*Before:* `Trustworthy AI Design`
*After:* `AI Trust UX Patterns`
*Reason:* Clarifies the boundary with Skill 1 (AI Literacy and Ethics). "Trustworthy AI Design" reads as a broad ethics-and-design umbrella that overlaps with Skill 1's literacy / ethics / governance scope. "AI Trust UX Patterns" makes it explicit that this skill is the **UI-pattern execution layer** — design patterns that make trust visible (labels, badges, confidence indicators, fallbacks). Skill 1 keeps the parallel **knowledge / policy / governance layer**. Both skills together cover the trust territory with a cleaner separation.

#### Description — boundary note added
*Before:* Original description focused on basic bias risks, disclosure labels, citations, defensive UX
*After:* Added explicit boundary sentence: "This skill owns the UI-pattern execution layer of trust …; Skill 1 owns the parallel knowledge / policy / governance layer."
*Reason:* Title rename (#1) requires anchoring the scope. The boundary line prevents confusion for readers comparing Skill 1 and Skill 6.

#### Sub-skill 6-1 (former) — renamed and widened
*Before:* `Algorithmic Bias Analysis` — "Identifying biased, unfair, or inaccessible AI outputs during design reviews"
*After:* `Algorithmic Risk & Bias Analysis` — "Identifying algorithmic risks (bias, errors, privacy leakage, drift) in AI products and designing UX mitigations"
*Reason:* Two structural moves consolidated. (a) Former Skill 1 sub-skill `1-2 Algorithmic Risk Mapping` is merged in. (b) Former Skill 6 sub-skill `6-8 Systemic Bias Auditing` is merged in as the Expert level. *(Superseded by row 12 — this sub-skill further consolidated into new 6-2 AI Risk & Compliance Audit.)*

#### Sub-skill 6-2 (former) — renamed and widened
*Before:* `AI Disclosure & Labeling`
*After:* `AI Transparency, Disclosure & Labeling`
*Reason:* Former Skill 1 sub-skill `1-3 AI Transparency & Disclosure UX` merged in. *(Superseded by row 12 — this sub-skill further consolidated into new 6-1 AI Trust UI Patterns.)*

#### Sub-skill 6-3 (former) — description widened
*Before:* `AI Provenance & Citations`
*After:* Same name; description extended to include back-end provenance / audit-trail at Expert
*Reason:* Former Skill 7 sub-skill `7-7 AI Data Provenance UX` merged into Expert level. *(Superseded by row 12.)*

#### Sub-skill 6-8 — row removed
*Before:* `Systemic Bias Auditing` (System)
*After:* (removed; absorbed into former 6-1 Expert level)
*Reason:* See row 3.

#### Design Outputs — items added
*Before:* (original list without risk-tables / disclosure labels / watermarks)
*After:* Added: "Algorithmic risk-and-bias review tables" · "AI disclosure labels and badges" · "Watermarks and provenance UI components"
*Reason:* Outputs that followed sub-skills 1-2, 1-3 when they were under Skill 1. *(Superseded by row 12 — Outputs restructured per consolidated sub-skill anchors.)*

#### Integrated Capabilities — items added
*Before:* (original list without risk-and-bias identification / disclosure pattern selection)
*After:* Added: "Algorithmic risk and bias identification at the UI layer" · "Disclosure pattern selection and copy"
*Reason:* Capabilities that absorbed sub-skills 1-2 and 1-3 contributed. *(Superseded by row 12.)*

#### Proficiency Levels — wording adjusted at Awareness
*Before:* "Identifies basic bias risks and accessibility gaps …"
*After:* "Identifies basic risks (bias, errors, privacy leakage) and accessibility gaps …"
*Reason:* Reflects the widened 6-1 (former) scope. *(Re-revised in row 12.)*

#### Proficiency Levels — wording adjusted at System
*Before:* "Conducts bias audits …"
*After:* "Conducts systemic bias audits … Designs back-end audit-trail infrastructure for AI outputs and feedback data."
*Reason:* Reflects (a) bias audit being part of former 6-1 Expert and (b) addition of back-end audit-trail infrastructure absorbed from former 7-7. *(Re-revised in row 12 — audit-trail infrastructure moved to Tier 2 Architect territory per Tier 1↔Tier 2 boundary principle.)*

#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.

#### **Sub-skill consolidation 8 → 3 (2026-05-12 Skill 6 redesign)**
*Before:* **Before (8):**
  6-1 Algorithmic Risk & Bias Analysis
  6-2 AI Transparency, Disclosure & Labeling
  6-3 AI Provenance & Citations
  6-4 AI Transparency & Consent UX
  6-5 Confidence Calibration UX
  6-6 Defensive AI Design
  6-7 AI Data Privacy & Transparency
  6-9 Regulatory Trust Compliance
*After:* **After (3):**
  **6-1 AI Trust UI Patterns** ← former 6-2 Disclosure & Labeling (merged) + 6-3 Provenance & Citations (merged) + 6-4 Consent UX (merged) + 6-5 Confidence Calibration (merged)
  **6-3 AI Safety & Defensive Design** ← former 6-6 Defensive AI Design (renumbered, kept separate)
  **6-2 AI Risk & Compliance Audit** ← former 6-1 Risk & Bias Analysis (merged) + 6-7 Data Privacy (merged) + 6-9 Regulatory Compliance (merged)
*Reason:* Per "same job + same tool + same use case → consolidate" principle. Transparency family (disclosure / provenance / consent / confidence) shares Figma UI design work for user-facing trust → one anchor (6-1). Audit family (risk-bias / privacy / regulatory) shares analytical / governance work → one anchor (6-3). Defensive AI stays separate (6-2) — different use case (failure moment), distinct cognitive work. Per Tier 1↔Tier 2 boundary: Expert-level provenance infrastructure (former 6-3 Expert) is Tier 2 Architect territory — Practitioner has recognize/brief/integrate capability anchored in new 6-1. Cascading updates: `_ready_to_levelup/skills/6-ai-trust-ux-patterns.md`, `_documents/ai-profiles.md`, `_documents/ai-practitioner-self-assessment.md`, `_documents/ai-practitioner-growth-plan.md`, `_documents/ai-artifact-quality-rubric.md`. **Removed (purely): none** (6-8 Systemic Bias Auditing was already merged into former 6-1 Expert in row 3 — that merged content now lives in new 6-3 Expert).

#### **Archive relocation (2026-05-13)**
*Before:* Old 8 sub-skill cards at `_ready_to_levelup/sub-skills/_archive-2026-05-12-skill-6-consolidation/`
*After:* Moved to `40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/`
*Reason:* Keep `_ready_to_levelup/sub-skills/` clean — only active sub-skills exported to LevelUp portal; archived versions consolidated under `40_Archive/sub-skills-archives/` together with the 2026-05-13 archives from Skills 4, 5, 8.

#### Summary of impact on Skill 6 scope (2026-05-12 → 2026-05-13):

Net sub-skill count goes from 8 to 3. Total skill scope unchanged — same trust-UX practice, restructured around 3 coherent practice areas (user-facing UI / safety-defensive / risk-audit) instead of 8 atomic competencies. Lens B portfolio expectations and assessment criteria preserved through cascading updates in the documents listed in row 12.
