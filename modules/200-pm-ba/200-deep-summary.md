---
type: module-summary
module: 200-pm-ba
track: deep
prerequisites: [10, 20, 100]
time_minutes: 180
last_reviewed: 2026-06-16
---

## What this Deep track is about

The Deep track turns spec-writing from a personal skill into a reusable team capability for Product Managers, Product Owners, and Business Analysts. Before L3, "working" for a feature was a judgement call made after the build; here you make it a number written *before* the build and gate the release on it. The durable anchor is the **four-block PROD/BA operating model** — Context Engineering, Spec Co-Creation, Agentic Prototyping, Outcome Auditing — with every framework taught as vocabulary inside one of those blocks, not a competing model. The single hinge that reorders the role is **evaluator-driven requirement definition**: write the eval rubric before the feature spec, then structure the spec so the rubric applies. The track runs three depths — Intermediate (~90 min, mandatory), Advanced (~60 min, selective), Expert (~30 min, selective) — so you complete the layer matching your current practice.

## What you'll learn

- Write an executable spec with falsifiable acceptance criteria and embedded eval criteria an LLM-as-judge can score.
- Build a release-quality eval pack: AI-specific metrics with thresholds, a graded anchored rubric, a 20-prompt golden set, a two-config eval run, AI-specific DoR/DoD, and a one-page release-readiness brief.
- Apply the gates-vs-monitors split (2–3 gates that block release; many monitors that don't) and build a golden set bucketed 6 happy / 6 edge / 4 adversarial / 2 multilingual / 2 sensitive.
- Run the three-stage validation loop (synthetic pre-validation → prototype → metrics) and map a feature's assumptions by impact × uncertainty to pick discovery priorities.
- Reverse-engineer a legacy module into a requirements document with intent and traceability, not a line-by-line transcription.
- Run elicitation as a prepare / conduct / confirm discipline with a defined AI/BA split, and formalise complex business rules as decision tables.
- Pick the right prioritisation framework (MoSCoW / Kano / RICE / ICE / Opportunity Scoring) for a scenario, draft an OKR set, and classify each Decision Memory entry as a 2-way or 1-way door.
- Design the system that produces specs — spec-quality gates, a PM Context Pack, a shared team context repo, and continuous (not episodic) discovery.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| Four-block operating model | Context Engineering · Spec Co-Creation · Agentic Prototyping · Outcome Auditing — the spine of the L3 daily workflow. |
| Evaluator-driven requirement definition | Write the eval rubric before the feature spec, then structure the spec so the rubric applies — the L3 hinge. |
| **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) | The canonical artefact for probabilistic acceptance criteria; this module owns it, Design co-authors UI-surface conditions. |
| Gates vs. monitors | A gate must pass to release (safety/core capability, 2–3 of them); a monitor is tracked but never blocks (performance/cost, many). |
| **Golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) | A test set covering failure as well as success — the canonical 20-prompt mix of 6 happy / 6 edge / 4 adversarial / 2 multilingual / 2 sensitive, each storing expected *behaviour*. |
| Anchored rubric | A grading rubric whose levels attach an observable property plus one example each — when two graders disagree, you fix the rubric, not the grader. |
| **INVEST** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#invest`) | The test a user story must pass; stories split by user role, workflow step, or data variant — never by technical layer. |
| **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) / **ICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ice`) / **Opportunity Scoring** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-scoring`) | Prioritisation frameworks for large backlogs / thin-data MVPs / finding underserved needs — each informs, the human decides. |
| Three-stage validation loop | Synthetic pre-validation → prototype validation → metrics validation, run before committing to delivery. |
| Assumption mapping | Rank each unproven claim by impact-if-wrong × uncertainty; the high-impact, high-uncertainty quadrant is the discovery priority. |
| **OKR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) + **north star metric** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#north-star-metric`) | A decision filter (Objective + Key Result + Initiative) and the one slow-moving metric that captures core value. |
| **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) | A structured log of decisions, options, and rationale, each tagged 2-way (reversible) or 1-way (hard to reverse) door. |
| **Definition of Ready / Done** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) | The "ready for sprint" gate and the jointly-owned "done" contract; AI features add eval coverage and fallback behaviour on top. |
| **PM Context Pack** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) | Product / discovery / delivery / constraints context as a system prompt, so every AI interaction starts from the right place. |
| **Spec-Driven Development** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#spec-driven-development`) | Structuring the spec for an agent reader — clear sections, falsifiable criteria, explicit pointers to context. |

## Core claims

1. The four-block operating model is the spine; every framework (SVPG, RICE, OKRs, Kano, AARRR, HEART) is vocabulary inside one block, not a competing model.
2. "Working" for a non-deterministic feature is a number, not a vibe — defined by 2–3 gates, an anchored rubric, and a bucketed golden set, with the eval written before the feature.
3. Evaluator-driven requirement definition is the L3 hinge: define the eval before the feature, not after, and the entire Deep kata series practises it end-to-end.
4. Reverse-engineering legacy code into requirements is one of the highest-ROI L3 workflows and most teams overlook it — the discipline extracts intent and implicit policy, not a line-by-line transcription.
5. Decision Memory and spec libraries are what turn individual skill into team capability — the PROD/BA equivalent of an engineer's rule files.
6. The Expert move is from doing PROD/BA work well to designing the system that does it: spec-quality gates that stop a bad spec reaching engineering, a shared context repo every agent reads, and discovery that runs continuously rather than per-project.
