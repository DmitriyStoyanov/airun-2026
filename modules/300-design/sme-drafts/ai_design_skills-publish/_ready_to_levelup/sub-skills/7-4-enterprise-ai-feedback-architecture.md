# Enterprise AI Feedback Architecture

**Parent skill:** [AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md)
**Entry level:** System
**Tier:** Tier 2 / Future Roadmap (Strategic / Staff / Principal)

## Description

Designing organizational-scale feedback systems and the supporting architecture. The work covers end-to-end closed-loop flows from signal capture (explicit feedback and implicit telemetry from product interfaces) through processing, routing, ML (machine learning) pipeline ingestion, and back to users to communicate that their signal was acted on. It also covers the enterprise infrastructure that scales this work across multiple products: consent management for training data use, cross-team signal aggregation, compliance audit readiness, and explainability for regulators and internal stakeholders. The visual artifact is a service blueprint or system architecture map, not a UI component.

Owned at the Staff / Principal level or by AI Experience Architects working in the Discover / Define phase of an engagement, in close collaboration with data architects, ML engineering leadership, legal/compliance, and product management.

---

## Tier 2 scope note

This sub-skill is part of the EPAM AI Skill Matrix Tier 2 / Future Roadmap. It is not a 2026 active deliverable. Tier 2 capability for a Tier 1 designer = recognize when the engagement enters enterprise-feedback-architecture territory, brief the right specialist or architect, integrate the architectural output into product-level design. Active Tier 2 work (designing the architecture directly) is owned by AI DesignOps specialists and AI Experience Architects.

---

## When you need this

- Engagement is enterprise-scale (multi-product, multi-team, cross-region) and a unified feedback strategy needs to be designed before product-level implementation
- Regulatory or compliance requirements (e.g. EU AI Act, sector-specific) demand documented consent management and audit trails for training data
- The client is building a data flywheel — closing the loop from production signal to model retraining at organizational scale — and needs the architecture before the products
- Service Design phase of a Discovery: the deliverable is a blueprint or architecture map, not a UI

---

**Consolidation history (2026-05-15):** This sub-skill consolidates two former sub-skills that shared the same systemic-architecture context: former 7-5 AI-Driven Feedback Loops + 7-8 Enterprise AI Feedback Architecture. Both produced architectural artifacts (service blueprints, data flow diagrams, system architecture maps) in FigJam / Miro / Lucidchart toolchain, both belong to the Discover / Define / Service Design engagement phase, and in real practice it is not possible to design enterprise feedback routing (7-5) without simultaneously addressing consent management and compliance scope (7-8) — they form one indivisible systemic-design process. "Enterprise" qualifier in the name clarifies this is Staff / Principal / AI Experience Architect work, not Practitioner-tier. Old cards preserved at [`40_Archive/sub-skills-archives/20260515-skill-7-consolidation/`](../../../40_Archive/sub-skills-archives/20260515-skill-7-consolidation/).
