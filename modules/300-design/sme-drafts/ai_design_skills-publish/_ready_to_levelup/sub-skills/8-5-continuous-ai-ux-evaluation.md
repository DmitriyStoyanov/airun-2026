# Continuous AI UX Evaluation

**Parent skill:** [AI Experience Evaluation](../skills/8-ai-experience-evaluation.md)
**Entry level:** System

## Description

Building **ongoing automated systems** to monitor AI behavior and user experience over time. This sub-skill covers designing evaluation pipelines that continuously collect, analyze, and report on AI feature quality — catching regressions, emerging failure patterns, and trust degradation before they grow. Requires UX evaluation expertise and understanding of data pipeline design.

**Primarily owned by AI DesignOps (Tier 2).** Per K.H. clarification 2026-05-13: "(Monitoring Systems) — це про Інфраструктуру та Операційну діяльність (Ops)" → AI DesignOps role.

Tier 1 Practitioner role: **recognize / brief / integrate** per the Tier 1 ↔ Tier 2 boundary principle.

**Consolidation history (2026-05-13):** This sub-skill renumbered from former 8-8 to new 8-5 under same name. Ownership re-confirmed as AI DesignOps (was Architect in former profile assignments). Old card preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).

---

## Tier 1 Practitioner / Team Lead Designer scope: Recognize / Brief / Integrate

A Practitioner-level designer does NOT build continuous AI UX evaluation pipelines directly. Instead, the Practitioner's responsibility is to:

1. **Recognize** when the engagement requires continuous evaluation infrastructure: AI features in production with ongoing user impact, model updates expected frequently, regulatory requirement for monitoring, scale where one-off evaluations don't catch regressions
2. **Brief** AI DesignOps (Tier 2 partner) with engagement context: which AI features need monitoring, which signals are most important (Edit Distance, dismissal rate, refusal rate, latency, drift), current observability gaps
3. **Integrate** AI DesignOps' resulting pipeline into the engagement: validate UX of dashboards (sub-skill 5-3 coordination), document operator workflows, ensure findings flow back into design iterations

---

## Tier 2 AI DesignOps scope (System level)

> The expert-level practitioner scope is currently captured at the systemic level. Detailed DesignOps-level proficiency content is Future Roadmap.

Indicative DesignOps-level capabilities:
- Design **continuous evaluation pipeline**: data collection (user behavior, AI output, feedback signals), automated analysis (drift detection, anomaly detection, regression alerts), reporting cadence
- Design **automated monitoring dashboards**: real-time signals, trend visualization, alert thresholds, drill-down per AI feature
- Define **drift detection methodology**: when AI behavior shifts from baseline, how detected, what triggers re-evaluation
- Establish **regression workflows**: who responds to alerts, escalation paths, remediation tracking
- Connect to **ML team's monitoring infrastructure**: align AI UX signals with ML metric framework (coordinated with sub-skill 8-6 ML-UX Metric Alignment)

---

## Related sub-skills

- **8-6 ML-UX Metric Alignment** — Strategy Consultant-side partner for metric framework design
- **2-7 AI UX Debt Measurement** — Edit Distance methodology (Practitioner basic) feeds Tier 2 continuous evaluation
- **7-2 AI Performance & Compliance Dashboards** — Skill 7 territory; product-side performance / compliance dashboards complement Skill 8 evaluation
- **5-4 Agentic Governance & Monitoring** — Agent-side monitoring complements feature-side evaluation
