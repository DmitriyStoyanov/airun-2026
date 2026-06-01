# HITL Interface Design

**Parent skill:** [AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md)
**Entry level:** Applied
**Tier:** Tier 2 / Future Roadmap (Niche-Strategic)

## Description

Designing training-time Human-in-the-Loop (HITL) interfaces where humans contribute structured signal that improves AI models. Covers two adjacent specialist patterns: preference comparison and rating workflows that feed RLHF (Reinforcement Learning from Human Feedback) pipelines — ranked responses, pairwise preference selection, structured corrections — and data annotation workflows where reviewers label or validate datasets used for model training. Both produce B2E (business-to-employee) interfaces optimized for high data density, keyboard shortcuts, inter-rater agreement, and the ergonomics of multi-hour reviewer work. The quality of the interface directly determines the quality of the resulting training signal.

Distinct from runtime HITL escalation patterns covered in [Skill 5-2 Conversational Sad-Path Design](5-2-conversational-sad-path-design.md), which addresses live user-facing escalation moments (the AI cannot handle a turn → a human takes over the conversation). This sub-skill covers training-time HITL: humans rate or label outputs offline to improve the model, not handle live conversations.

---

## Tier 2 scope note

This sub-skill is part of the EPAM AI Skill Matrix Tier 2 / Future Roadmap. It is not a 2026 active deliverable. Tier 2 capability for a Tier 1 designer = recognize when the engagement enters this territory, brief the right specialist, integrate their output into the broader design. Active Tier 2 work (designing the interfaces directly) is owned by AI DesignOps specialists, ML-aligned UX roles, and AI Experience Architects.

---

## When you need this

- Engagement involves training a custom model (fine-tuning, RLHF, or domain-specific annotation) rather than wiring an off-the-shelf API
- Client has a data labeling team or internal annotators whose workflow is bottlenecked by tool ergonomics
- The training data quality is the lever for model improvement, and the rating / annotation interface is the constraint

---

**Consolidation history (2026-05-15):** This sub-skill consolidates two former sub-skills that shared the same training-time HITL specialist context: former 7-4 RLHF UX Design + 7-6 ML Data Annotation UX. Both produced B2E structured-review interfaces in Figma using Enterprise UX patterns (high data density, keyboard shortcuts, inter-rater agreement), and both belong to the same data-labeling / model-tuning engagement workstream. Naming chosen to anchor the discipline in design domain (Interface Design) rather than engineering (ML Tooling), and to use the industry-canonical HITL umbrella covering both rating and annotation. Old cards preserved at [`40_Archive/sub-skills-archives/20260515-skill-7-consolidation/`](../../../40_Archive/sub-skills-archives/20260515-skill-7-consolidation/).

## Related Company Skills

- **[RLHF](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002754781&skillLevelId=7770000000000001001)** — covers the ML training methodology: reward modeling, policy optimization, and preference learning. Ours covers the interface that collects that signal: rating UI, pairwise comparison flows, and annotation workflows.
