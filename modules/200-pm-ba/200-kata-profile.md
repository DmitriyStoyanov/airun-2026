---
type: module-kata-profile
module_id: 200
title: Product Management & BA kata profile
created: 2026-06-01
last_reviewed: 2026-06-15
status: review
source_files: [200-wide-katas.md, 200-deep-katas.md, 200-final-kata.md]
---

# Module 200 Kata Profile — Product Management & BA

**Purpose.** This profile defines the comparable artefacts for product and business-analysis work: a feature moves from vague intent to a traceable Product Requirements Document (PRD), then to evidence-based release readiness.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | PRD pack with feature frame, vision, personas, competitor read, user stories, RICE priority, traceability matrix, release-readiness brief | `artefacts/200-wide/` | At least one adversarial framing or story review | Fallbacks live in `artefacts/200-wide/` |
| Deep | role-specialist | learner-project | Eval pack with metrics, rubric, golden set, eval run, Definition of Ready / Definition of Done, release brief, UAT review, specialist pass | `artefacts/200-deep/` | Two verification moves: fresh-session rubric critique and eval-run comparison | Fallbacks live in `artefacts/200-deep/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Vague feature idea or stakeholder ask. | AI feature with product-level success risk. |
| Bounded AI move | Transform one product artefact at a time: idea to vision, research to persona, backlog to PRD. | Turn metrics into eval assets and release gates. |
| Kept artefact | PRD pack and traceability matrix. | Eval and release-readiness pack. |
| Verification move | Fresh-session attack on framing and acceptance criteria. | Eval run across configurations and UAT coverage pass. |
| Fallback | Reference-case artefact per consumed dependency. | Reference-case artefact per consumed dependency. |
| Role boundary | Wide learner writes the contract; specialists own eval-grade release evidence. | Product / BA owns criteria and release call; QA, Security, and Engineering own their gates. |
| Visible superpower | A developer can build from the one-page PRD and traceability matrix. | A release review can see whether the AI feature is ready on evidence. |

## Kata Inventory

**Wide:** K 2.W.1 frame feature; K 2.W.2 draft vision and attack framing; K 2.W.3 synthesize personas and journey; K 2.W.4 map competitors; K 2.W.5 write stories and acceptance criteria; K 2.W.6 prioritize with RICE; K 2.W.7 compress to PRD; K 2.W.8 package release readiness.

**Deep:** K 2.D.1 choose AI feature; K 2.D.2 define metrics; K 2.D.3 write rubric; K 2.D.4 build golden set; K 2.D.5 run eval; K 2.D.6 write DoR / DoD; K 2.D.7 release brief; K 2.D.8 pre-release review; K 2.D.9 specialist depth pass; K 2.D.10 map activities to delegation archetypes (ATX); K 2.D.11 draft agent-mapping spec.

## Module 1111 Contract

- Final Kata output: Product / BA role-agent spec.
- Engine guide target: `.ai-run/guides/project.md`, topic `Acceptance-criteria style + ambiguity heuristics`.
- Assembly use: contributes requirements shape, acceptance-criteria rules, and ambiguity escalation triggers.
