# Classic Design Process — AI Acceleration Mapping

> Standalone reference: where AI accelerates the design slice of an EPAM delivery project, mapped phase-by-phase against the classic 7-phase delivery framework. Used as input/companion for [AI SDLC Bootcamp — Module 300](../../40_Archive/AI%20BOOTCAMP%202026/ai-sdlc-bootcamp%20(draft%201).md) and for project planning conversations.
>
> **Scope:** Scenario A projects (AI as a Tool — accelerator behind the scenes). For products with AI-as-a-Material (probabilistic AI in the product itself), see [Skill Matrix](01_Skills/skill-matrix.md) and Module 300 Scenario B references.

---

## Phase × Design Activities × AI Acceleration

| # | Phase | Designer / Team activities | AI accelerates / automates | Speed-up |
|---|---|---|---|---|
| 1 | **FRAME** (Kickoff & Setup) | Stakeholder kickoff workshop · goal & success metrics alignment · scope agreement · baseline doc gathering · project setup | Existing documentation summary & synthesis · competitor landscape scan · initial mood board / asset generation · draft personas from briefs | **~50%** |
| 2 | **INVESTIGATE** (Research) | User interviews moderation · contextual inquiry & observation · JTBD definition · opportunity prioritization with stakeholders · user testing plan | Transcript synthesis · interview theme extraction · trend & market scan · persona elaboration from research · journey map draft · pain point taxonomy | **~60%** |
| 3 | **ENVISION** (Concept & Prototype) | Concept workshop facilitation · IA decisions · novel interaction patterns · usability test design & moderation · brand decisions | Day 1 wireframe & UI generation · copy & content placeholders · layout variation exploration · synthetic persona pre-validation · behavioral prototype state generation | **~70%** *(high audit overhead — see Generation→Audit cycle)* |
| 4 | **ANALYZE & DEFINE** (Synthesis) | Test result interpretation · final design direction decisions · stakeholder presentation · sign-off conversations | Findings clustering & severity scoring · heuristic evaluation first pass · design iteration drafts · project wrap-up report | **~50%** |
| 5 | **DESIGN & DEVELOP** (Detailed & Handoff) | Design system curation & extension · accessibility audit & remediation · build collaboration & support · NFR negotiation with architecture | Day 2 composition via Figma MCP · CONTEXT.md + SPEC.md authoring · component variant generation · User Stories + UX AC drafting · handoff annotation | **~60%** |
| 6 | **LAUNCH & SCALE** (Go-to-market) | Launch readiness review · onboarding flow finalization · coordination with marketing/sales · scaling decisions | Localization variants · A/B test variant generation · launch comms copy drafts · launch readiness audit | **~40%** |
| 7 | **OPERATE & OPTIMISE** (Post-launch) | Roadmap & backlog decisions · design system governance · team mentoring · strategic direction | User feedback analysis · continuous heuristic evaluation · telemetry trend extraction · Edit Distance / AI UX Debt tracking · regression detection | **~60%** |

---

## How to read this table

**Speed-up % is directional, not contractual.** Estimates assume: (1) the team has at least Day 1 tool access (Figma AI / Lovable / v0.dev); (2) the team enforces the audit step on every AI-generated artifact (without audit, gains are paid back as hidden rework); (3) the designer has reached AI-Ready proficiency at minimum. Without these conditions, speed-up drops by 30–50 percentage points.

**The audit overhead is real.** Phase 3 (ENVISION) shows the highest raw speed-up (~70%) but also the highest audit cost — Day 1 scaffolding generates fast and audits slowly. Phase 5 (DESIGN & DEVELOP) shows lower raw speed-up (~60%) but lower audit cost too, because Day 2 composition works from real component inventory.

**Human-owned decisions are non-negotiable.** Brand identity, novel interaction patterns, accessibility judgment, user research interpretation on ambiguous data, and final design approval remain designer-owned regardless of phase. AI accelerates production; it does not replace judgment.

---

## Sub-skill mapping per phase

Each phase activates a subset of the AI Skill Matrix sub-skills. See bootcamp's *Want to go deeper?* section for the full anchor list.

| Phase | Primary sub-skills surfaced |
|---|---|
| 1. FRAME | [3-1 Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) · [1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md) |
| 2. INVESTIGATE | [3-1](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) · [3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md) · [9-1 Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md) |
| 3. ENVISION | [2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) · [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) · [2-4 Behavioral Prototyping](../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md) · [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md) |
| 4. ANALYZE & DEFINE | [8-1 UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) · [8-4](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md) |
| 5. DESIGN & DEVELOP | [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md) · [4-2 User Stories & AC](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) · [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) · [2-6 Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md) |
| 6. LAUNCH & SCALE | [2-1](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) · [3-1](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) (copy variants) |
| 7. OPERATE & OPTIMISE | [7-1 Experience Telemetry](../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md) · [8-1](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md) · [2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md) |

---

## Related references

- [AI SDLC Bootcamp — Module 300 (Design)](../../40_Archive/AI%20BOOTCAMP%202026/ai-sdlc-bootcamp%20(draft%201).md) — the training that operationalizes these phase × activity pairings
- [Skill Matrix overview](01_Skills/skill-matrix.md) — full 9-skill × 7-profile matrix
- [Glossary](glossary.md) — every term used above defined in one place ([OODA Loop](glossary.md#design-process--methodology), [Day 1 / Day 2 Design](glossary.md#design-process--methodology), [Edit Distance](glossary.md#technical-terms-designer-relevant), etc.)
- [Introduction — Managing the Probabilistic Material](00_Introduction.md) — Scenario A vs Scenario B framing
