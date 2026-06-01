# AI Experience Evaluation

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M3 — AI Strategy & Business Value
**Scope:** Research, UX Design, Product

## Description

Evaluating how AI behaves in real user experiences by measuring trust, accuracy, and quality of interaction over time. Six coordinated practice areas: **AI UX Evaluation Methods** (usability testing + heuristic evaluation), **AI Red-Teaming & Edge Case Analysis** (probing rare/adversarial inputs and error impact), **AI Trust & Over-Reliance Measurement** (instrumenting user trust dynamics), **Synthetic Persona Testing** (simulated user testing for scaled / constrained-mode evaluation), **Continuous AI UX Evaluation** (automated monitoring infrastructure — Tier 2 DesignOps), **ML-UX Metric Alignment** (cross-team metric coordination — Tier 2 Strategy Consultant).

## Sub-skills

| Sub-skill                                                                                          | Entry Level | Description                                                                                                                            |
| -------------------------------------------------------------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| [AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)         | Awareness   | Usability testing + heuristic evaluation (Nielsen + Amershi) for AI features — pre-launch quality gate                                 |
| [Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)       | Applied     | Using AI-generated simulated users to test AI features at scale; persona cards, coverage matrices, validation against real users       |
| [AI Red-Teaming & Edge Case Analysis](../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md) | Awareness   | Probing AI features with edge cases, OOD inputs, adversarial inputs; testing error impact on users                                     |
| [AI Trust & Over-Reliance Measurement](../_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md) | Applied     | Instrumenting and measuring user trust dynamics (calibration, over-reliance, accuracy)                                                 |
| [Continuous AI UX Evaluation](../_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md)   | System      | Building ongoing automated systems to monitor AI behavior and UX over time (Tier 2 — AI DesignOps)                                     |
| [ML-UX Metric Alignment](../_ready_to_levelup/sub-skills/8-6-ml-ux-metric-alignment.md)             | System      | Aligning ML model performance signals with UX quality goals (Tier 2 — AI Strategy Consultant)                                          |

---

## Proficiency Levels

**Awareness:** Runs basic usability tests on AI features. Observes and documents unexpected AI outputs, edge cases, and user reactions to AI behavior. Recognizes when synthetic persona testing or trust measurement is needed.

**Applied:** Designs evaluation frameworks for AI-specific challenges (over-trust, hallucination exposure, interaction drop-off). Conducts heuristic evaluations + usability tests + edge case analysis + synthetic persona testing at engagement scope. Measures trust and over-reliance with structured instruments.

**Systemic:** *Builds continuous evaluation pipelines (8-5) · Defines AI quality metrics tied to UX outcomes and aligned with ML signals (8-6). These are Tier 2 territory — Practitioner has recognize/brief/integrate capability.*

## Design Outputs

**AI UX Evaluation Methods (anchor: 8-1):**
- AI UX heuristic evaluation scorecards (Nielsen + Amershi)
- AI interaction usability test scripts and reports
- Pre-launch findings reports with severity rubric

**AI Red-Teaming & Edge Case Analysis (anchor: 8-2):**
- Edge-case catalogue / out-of-distribution input library
- AI error impact test results
- Red-teaming findings reports

**AI Trust & Over-Reliance Measurement (anchor: 8-3):**
- AI over-reliance measurement reports
- Trust metric reports (calibration, reliance, accuracy)
- Trust measurement instrumentation specifications

**Synthetic Persona Testing (anchor: 8-4):**
- Synthetic persona card templates
- Synthetic persona test plans + results
- Persona coverage matrices

**Continuous AI UX Evaluation (anchor: 8-5, Tier 2 territory):**
- Continuous AI UX evaluation pipelines
- Automated monitoring dashboards
- Drift detection systems

**ML-UX Metric Alignment (anchor: 8-6, Tier 2 territory):**
- ML-UX metric alignment frameworks
- Cross-team metric coordination documentation
- Joint ML / UX scorecards

## Integrated Capabilities

**8-1 AI UX Evaluation Methods:**
- Designs and runs AI interaction usability tests
- Conducts AI UX heuristic evaluations (Nielsen + Amershi)
- Produces severity-rated findings reports

**8-3 AI Red-Teaming & Edge Case Analysis:**
- Analyzes algorithmic edge cases and out-of-distribution inputs
- Tests AI error impact (how users encounter and recover from errors)
- Designs red-teaming protocols for AI products

**8-4 AI Trust & Over-Reliance Measurement:**
- Measures AI over-reliance (users accepting wrong outputs uncritically)
- Measures algorithmic trust (calibration vs accuracy)
- Designs trust instrumentation for live products

**8-2 Synthetic Persona Testing:**
- Designs synthetic persona testing protocols
- Builds reusable synthetic persona libraries
- Validates synthetic findings against real-user data

**8-5 Continuous AI UX Evaluation:**
- *Recognizes when continuous AI UX evaluation pipeline is needed; briefs AI DesignOps; integrates result* — Tier 2 boundary

**8-6 ML-UX Metric Alignment:**
- *Recognizes when ML-UX metric alignment work is needed; briefs AI Strategy Consultant; integrates joint metric framework* — Tier 2 boundary

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/8-ai-experience-evaluation.md`.


#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.

#### **Sub-skill consolidation 9 → 6 (2026-05-13 Skill 8 redesign)**
*Before:* **Before (9):**
  8-1 AI Interaction Usability Testing
  8-2 Algorithmic Edge Case Analysis
  8-3 AI UX Heuristic Evaluation
  8-4 AI Over-Reliance Measurement
  8-5 AI Error Impact Testing
  8-6 Synthetic Persona UX Testing
  8-7 Algorithmic Trust Measurement
  8-8 Continuous AI UX Evaluation
  8-9 ML-UX Metric Alignment
*After:* **After (6):**
  **8-1 AI UX Evaluation Methods** ← former 8-1 Usability Testing (merged) + 8-3 Heuristic Evaluation (merged)
  **8-3 AI Red-Teaming & Edge Case Analysis** ← former 8-2 Edge Case (merged) + 8-5 Error Impact Testing (merged)
  **8-4 AI Trust & Over-Reliance Measurement** ← former 8-4 Over-Reliance (merged) + 8-7 Trust Measurement (merged)
  **8-2 Synthetic Persona Testing** ← former 8-6 (renumbered, kept separate)
  **8-5 Continuous AI UX Evaluation** ← former 8-8 (renumbered, kept separate)
  **8-6 ML-UX Metric Alignment** ← former 8-9 (renumbered, kept separate); ownership moved from AI Experience Architect to AI Strategy Consultant
*Reason:* Per "same job + same tool + same use case → consolidate" principle. Usability + heuristic share pre-launch quality-gate work (scorecards + severity rubrics) → 8-1. Edge case + error impact both probe rare/edge AI behavior → 8-2. Over-reliance + trust both measure user trust dynamics → 8-3. Synthetic persona kept separate (8-4) — distinct artifact form (persona card) and constrained-mode use case (regulated industries). Continuous evaluation kept separate (8-5) — Tier 2 DesignOps (infrastructure/Ops). ML-UX Metric Alignment kept separate (8-6) — Tier 2 Strategy Consultant (Strategy & Analytics), not Architect, per K.H. clarification 2026-05-13. Cascading updates: `_documents/ai-profiles.md` (incl. 8-6 ownership shift), `_documents/ai-practitioner-self-assessment.md`, `_documents/ai-practitioner-growth-plan.md`, `_documents/ai-artifact-quality-rubric.md`. **Removed (purely): none.**

#### **Archive relocation (2026-05-13)**
*Before:* Old 9 sub-skill cards at `_ready_to_levelup/sub-skills/_archive-2026-05-13-skill-8-consolidation/`
*After:* Moved to `40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`
*Reason:* Keep `_ready_to_levelup/sub-skills/` clean — only active sub-skills exported to LevelUp portal; archived versions consolidated under `40_Archive/sub-skills-archives/`.

#### Summary of impact on Skill 8 scope (2026-05-13):

Net sub-skill count goes from 9 to 6. Total skill scope unchanged — same evaluation practice, restructured around 6 coherent practice areas. 8-9 ownership corrected from AI Experience Architect to AI Strategy Consultant per practice-nature analysis.
