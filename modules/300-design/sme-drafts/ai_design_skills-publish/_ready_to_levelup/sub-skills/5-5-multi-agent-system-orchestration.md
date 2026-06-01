# Multi-Agent System Orchestration

**Parent skill:** [Conversational Design](../skills/5-conversational-design.md)
**Entry level:** System

## Description

Designing **architecture maps** for systems where multiple AI agents coordinate tasks and hand off to each other. This sub-skill covers mapping the authority hierarchy, communication protocols, conflict resolution logic, handoff conditions, and service-flow architecture for multi-agent AI systems. Architecture-design work (not interface design — that's sub-skill 5-3).

**Distinct from sub-skill 5-3 (Agentic Governance & Monitoring):** Orchestration is **architecture design** (the system's coordination logic); Governance & Monitoring is **interface design** (UI for human oversight). Per K.H. clarification 2026-05-13: different types of work, different tools, kept separate.

**Primarily owned by AI Experience Architects (Tier 2).** Tier 1 Practitioner role: **recognize / brief / integrate** per the Tier 1 ↔ Tier 2 boundary principle.

**Consolidation history (2026-05-13):** This sub-skill renumbered from former 5-9 to new 5-4 under same name. Content scope clarified per K.H. note: "багатошарові мапи та сервіси". Old card preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/).

---

## Tier 1 Practitioner / Team Lead Designer scope: Recognize / Brief / Integrate

A Practitioner-level designer does NOT author multi-agent orchestration maps directly. Instead, the Practitioner's responsibility is to:

1. **Recognize** when the engagement requires multi-agent orchestration: ≥3 specialized AI agents handling a coordinated user task (e.g. banking customer service with separate agents for billing / fraud / loans), complex handoff patterns (specialist routing), shared state across agents
2. **Brief** the AI Experience Architect with engagement context: which agents exist, their scope boundaries, current handoff problems, regulatory constraints on agent decision boundaries
3. **Integrate** the Architect's orchestration model into the engagement's per-agent SPEC.md files, conversational flow designs (sub-skill 5-1, 5-2), and risk-and-bias review (sub-skill 6-3)

---

## Tier 2 AI Experience Architect scope (System level)

> The expert-level practitioner scope is currently captured at the systemic level. Detailed Architect-level proficiency content is Future Roadmap.

Indicative Architect-level capabilities:
- Design the **multi-agent orchestration map**: authority hierarchy (which agent decides, which advises), communication protocols (synchronous vs async, message format), conflict resolution logic (what happens when two agents disagree)
- Design **handoff conditions** between specialist agents: trigger criteria, context-passing format, fallback when handoff fails
- Design the **service-flow architecture**: how user-facing experience maps to multi-agent backend without exposing complexity to the user
- Coordinate with engineering on agent runtime / orchestration platform (LangGraph, AutoGen, custom)
- Establish governance for new agent additions: scope-boundary review, integration testing, deprecation

---

## Related sub-skills

- **5-4 Agentic Governance & Monitoring** — Interface-side complement (UI for monitoring agents)
- **5-2 Conversational Sad-Path Design** — Per-agent handoff design (Practitioner-level, includes Transfer of Control)
- **9-1 AI Service Blueprinting** *(post-consolidation reference; pending Skill 9 audit)* — Service-level integration of multi-agent systems
