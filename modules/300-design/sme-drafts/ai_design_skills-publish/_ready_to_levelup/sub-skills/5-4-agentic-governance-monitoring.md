# Agentic Governance & Monitoring

**Parent skill:** [Conversational Design](../skills/5-conversational-design.md)
**Entry level:** System

## Description

Designing **monitoring UI and dashboards** for autonomous AI agent operations — Human-on-the-Loop (HOTL) and Human-out-of-the-Loop (HOOTL) workflows. This sub-skill covers the interfaces through which human operators watch, audit, and step in to autonomous agent activities — defining what metrics are shown, what anomaly thresholds trigger alerts, and what controls let humans intervene without disrupting the agent's ongoing work.

**Distinct from sub-skill 5-4 (Multi-Agent System Orchestration):** Governance & Monitoring is **interface design work** (UI for humans observing agents); Orchestration is **architecture design work** (how agents coordinate). Per K.H. clarification 2026-05-13: these are different types of work and should not be merged despite both being Tier 2.

**Primarily owned by AI Experience Architects (Tier 2).** Tier 1 Practitioner role: **recognize / brief / integrate** per the Tier 1 ↔ Tier 2 boundary principle.

**Consolidation history (2026-05-13):** This sub-skill renumbered from former 5-8 to new 5-3 under same name. Content scope clarified per K.H. note: "інтерфейси HOTL, HOOTL, Dashboards". Old card preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/).

---

## Tier 1 Practitioner / Team Lead Designer scope: Recognize / Brief / Integrate

A Practitioner-level designer does NOT author HOTL / HOOTL monitoring dashboards directly. Instead, the Practitioner's responsibility is to:

1. **Recognize** when the engagement requires agentic governance & monitoring infrastructure: autonomous agents operating with reduced human supervision, multi-product agent deployment, regulatory requirement for audit/intervention, scale beyond what one operator can monitor manually
2. **Brief** the AI Experience Architect (Tier 2 partner) with engagement context: which agents operate autonomously, what oversight model is required (HOTL vs HOOTL), regulatory regime, scale, target operators
3. **Integrate** the Architect's resulting dashboard design / intervention patterns into the engagement's delivery — adapt them for the team's design system, validate UX with operators, document handoff to engineering

---

## Tier 2 AI Experience Architect scope (System level)

> The expert-level practitioner scope is currently captured at the systemic level. Detailed Architect-level proficiency content is Future Roadmap.

Indicative Architect-level capabilities:
- Define the HOTL vs HOOTL design pattern for the product portfolio: when each is appropriate, what controls each requires
- Design monitoring dashboard system: which metrics are surfaced, what anomaly thresholds trigger alerts, what intervention controls are available
- Design **intervention UX**: how a human operator can pause / steer / correct an autonomous agent without breaking its workflow
- Establish operator training requirements and certification model
- Coordinate with security / compliance teams on audit trail and regulatory documentation

---

## Related sub-skills

- **5-5 Multi-Agent System Orchestration** — Architecture-side complement (how agents coordinate)
- **6-3 AI Safety & Defensive Design** — User-facing safety patterns (Practitioner-level)
- **8-5 Continuous AI UX Evaluation** — Ongoing measurement infrastructure (Tier 2 DesignOps)
- **7-2 AI Feedback Loop & Observability** *(post-consolidation reference; pending Skill 7 audit)* — Product-side observability dashboards
