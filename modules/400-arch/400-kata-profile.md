---
type: module-kata-profile
module_id: 400
title: Architecture kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [400-wide-katas.md, 400-deep-katas.md, 400-final-kata.md]
---

# Module 400 Kata Profile — Architecture

**Purpose.** This profile defines the architecture artefact chain: a non-specialist can build a Meridian Architecture Pack, while specialists add agent contracts and an AI system architecture pack.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | Architecture pack: context, options, C4, integration contract, ADRs, patterns, NFR budgets, adversarial review | `artefacts/400-wide/` | Fresh-session adversarial architecture review | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | Case A | Architecture automation pack: impact agent, governance agent, handoff agent, documentation agent, AI system architecture | `artefacts/400-deep/` | Agent contracts must show sample run or conformance check | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Ambiguous architecture problem with business, product, engineering, and regulatory constraints. | Architecture team needs repeatable agents for impact, conformance, handoff, and docs. |
| Bounded AI move | Mine context, generate alternatives, draw diagrams, write ADRs, budget NFRs, or attack the pack. | Draft one agent contract or AI architecture slice at a time. |
| Kept artefact | Meridian Architecture Pack. | Meridian architecture-agent pack and Phase 3 AI architecture. |
| Verification move | Adversarial review with explicit patch or named risk owner. | Sample-run proof and governance conformance check. |
| Fallback | Sample files under `artefacts/400-*/_fallbacks/`. | Sample files under `artefacts/400-*/_fallbacks/`. |
| Role boundary | Wide learner records direction; architect owns trade-offs and accepted risk. | Architect owns constraints and sign-off; engineers own implementation. |
| Visible superpower | Anyone can see the chosen direction, diagrams, ADRs, budgets, and the attack result. | A delivery team can run architecture helpers without re-explaining the whole pack. |

## Kata Inventory

**Wide:** K 4.W.1 mine context; K 4.W.2 generate alternatives; K 4.W.3 draft C4; K 4.W.4 generate dependency, sequence, and contract; K 4.W.5 author ADRs; K 4.W.6 map patterns; K 4.W.7 budget NFRs; K 4.W.8 adversarial review.

**Deep:** K 4.D.1 impact-analysis agent; K 4.D.2 governance conformance agent; K 4.D.3 handoff generator; K 4.D.4 documentation agent; K 4.D.5 AI system architecture. The five-kata Deep path is the ratified architecture exception from the current structure spec.

## Module 1111 Contract

- Final Kata output: Architecture role-agent spec.
- Engine guide target: `.ai-run/guides/architecture/architecture.md`, topic `NFR budgets, integration patterns, ADR shape`.
- Assembly use: contributes architecture decision rules, NFR thresholds, ADR shape, and escalation triggers.
