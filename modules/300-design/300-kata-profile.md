---
type: module-kata-profile
module_id: 300
title: Design & Experience kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [300-wide-katas.md, 300-deep-katas.md, 300-final-kata.md]
---

# Module 300 Kata Profile — Design & Experience

**Purpose.** This profile defines the design artefacts a learner must keep: an evidence-led journey redesign for everyone, and an AI trust / human-in-the-loop prototype pack for specialists.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | Journey redesign pack: JTBD gate, journey map, workshop, synthesis decision, AI-aware AC, lo-fi prototype, agent-ready handoff, validation plan | `artefacts/300-wide/` | Two adversarial moves: heuristic review and synthesis challenge | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | Case A | Trust and HITL pack: mental-model audit, trust artefacts, HITL flow, error states, trust prototype, risk register | `artefacts/300-deep/` | Two specialist checks: HITL classification and error-state AC emission | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Click-and-collect availability journey breaks for shoppers. | AI feature can overstate certainty and damage trust. |
| Bounded AI move | Map, critique, synthesize, prototype, or package one design artefact at a time. | Design one trust surface, HITL checkpoint, or risk register at a time. |
| Kept artefact | Redesign handoff that an AI coding agent can build from. | Clickable trust prototype plus production SPEC slice. |
| Verification move | Fresh-session heuristic review and top-pick challenge. | HITL and error-state clauses become testable acceptance criteria. |
| Fallback | Sample files under `artefacts/300-*/_fallbacks/`. | Sample files under `artefacts/300-*/_fallbacks/`. |
| Role boundary | Wide learner frames and hands off; design specialist owns interaction and trust detail. | Designer owns trust surface; QA tests emitted clauses; Product and Legal own escalations. |
| Visible superpower | Anyone can show where the journey breaks, what changed, and how the user recovers when AI is unsure. | A stakeholder can click through happy path, HITL checkpoint, and failures before build starts. |

## Kata Inventory

**Wide:** K 3.W.1 frame job and AI gate; K 3.W.2 map journey; K 3.W.3 run workshop; K 3.W.4 synthesize decision; K 3.W.5 write AI-aware AC; K 3.W.6 build prototype; K 3.W.7 package handoff; K 3.W.8 draft validation plan.

**Deep:** K 3.D.1 audit mental model; K 3.D.2 design trust artefacts; K 3.D.3 map HITL flow; K 3.D.4 design error states; K 3.D.5 build trust prototype; K 3.D.6 produce risk register.

## Module 1111 Contract

- Final Kata output: Design role-agent spec.
- Engine guide target: `.ai-run/guides/development/development-practices.md`, topic `UI conventions`.
- Assembly use: contributes UI convention rules, trust-pattern guardrails, and escalation triggers for Product, QA, and Legal.
