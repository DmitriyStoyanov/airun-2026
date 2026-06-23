---
type: module-kata-profile
module_id: 300
title: Design & Experience kata profile
created: 2026-06-01
last_reviewed: 2026-06-17
status: review
source_files: [300-wide-katas.md, 300-deep-katas.md, 300-final-kata.md]
---

# Module 300 Kata Profile — Design & Experience

**Purpose.** This profile defines the design artefacts a learner must keep: an evidence-led journey redesign for everyone, and an AI Practitioner Bridge Pack for specialists.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | Journey redesign pack: JTBD gate, journey map, workshop, synthesis decision, AI-aware AC, lo-fi prototype, agent-ready handoff, validation plan | `artefacts/300-wide/` | Two adversarial moves: heuristic review and synthesis challenge | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | Case A | AI Practitioner Bridge Pack: feasibility and governance gate, prompt rules, audited concept, conversation flow, SPEC / AC, prototype evidence, trust surface, risk register, evaluation loop | `artefacts/300-deep/` | Three specialist checks: governance verdict, SPEC Done audit, and trust / evaluation AC emission | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Click-and-collect availability journey breaks for shoppers. | AI feature can overstate certainty, use stale data, or move to build before the trust and feedback loop exist. |
| Bounded AI move | Map, critique, synthesize, prototype, or package one design artefact at a time. | Move one contained AI feature through the Practitioner bridge without owning AI-native infrastructure. |
| Kept artefact | Redesign handoff that an AI coding agent can build from. | AI Practitioner Bridge Pack with SPEC / AC, prototype evidence, trust surface, risk register, and evaluation loop. |
| Verification move | Fresh-session heuristic review and top-pick challenge. | Governance verdict, Definition of SPEC Done, HITL / error-state AC, and evaluation probes. |
| Fallback | Sample files under `artefacts/300-*/_fallbacks/`. | Sample files under `artefacts/300-*/_fallbacks/`. |
| Role boundary | Wide learner frames and hands off; design specialist owns interaction and trust detail. | Designer owns feature-scope bridge artefacts; Engineering owns implementation; QA tests emitted clauses; Product, Legal, Architecture, and DesignOps own escalations. |
| Visible superpower | Anyone can show where the journey breaks, what changed, and how the user recovers when AI is unsure. | A stakeholder can see why AI belongs, how the assistant behaves, what an agent can build, where trust can fail, and how feedback improves the feature. |

## Kata Inventory

**Wide:** K 3.W.1 frame job and AI gate; K 3.W.2 map journey; K 3.W.3 run workshop; K 3.W.4 synthesize decision; K 3.W.5 write AI-aware AC; K 3.W.6 build prototype; K 3.W.7 package handoff; K 3.W.8 draft validation plan.

**Deep:** K 3.D.1 gate the AI feature and boundary; K 3.D.2 synthesize evidence and pass the governance gate; K 3.D.3 commit prompt rules and shared context; K 3.D.4 generate and audit the behavioural concept; K 3.D.5 map conversational happy and sad paths; K 3.D.6 write AI-aware AC and agent-ready SPEC; K 3.D.7 build the agentic prototype path; K 3.D.8 design the trust surface and risk register; K 3.D.9 evaluate and close the feedback loop.

## Module 1111 Contract

- Final Kata output: Design role-agent spec.
- Engine guide target: `.ai-run/guides/development/development-practices.md`, topic `UI conventions`.
- Assembly use: contributes UI convention rules, AI-feature gate evidence, SPEC / AC guardrails, trust-pattern guardrails, evaluation signals, and escalation triggers for Product, Engineering, QA, Legal, Architecture, and DesignOps.
