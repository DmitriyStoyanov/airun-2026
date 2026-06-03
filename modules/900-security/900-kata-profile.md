---
type: module-kata-profile
module_id: 900
title: Security kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [900-wide-katas.md, 900-deep-katas.md, 900-final-kata.md]
---

# Module 900 Kata Profile — Security

**Purpose.** This profile defines the Security artefacts: every learner can build a threat-model-to-evidence chain, while specialists produce an AI governance pack for an agentic system.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | Case A | Threat model and evidence pack: DFD, STRIDE list, risk register, mitigation design, implemented control evidence | `artefacts/900-wide/` | Bypass-case verification for the implemented control | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | learner-project | Governance pack: decomposition, DFD and STRIDE, scored risks, eval criteria, attack log, evaluator, guardrail pack, charter | `artefacts/900-deep/` | Two specialist checks: attack run and evaluator calibration | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | AI feature needs a security intake and one mitigated critical risk. | Agentic AI system needs governance before production. |
| Bounded AI move | Draw, enumerate, score, design, implement, or evidence one security artefact. | Decompose, model, attack, evaluate, package, or charter one governance artefact. |
| Kept artefact | Auditor-readable evidence pack. | AI governance pack with guardrail context and charter. |
| Verification move | Bypass-case test of the control. | Attack log and evaluator iteration. |
| Fallback | Sample files under `artefacts/900-*/_fallbacks/`. | Sample files under `artefacts/900-*/_fallbacks/`. |
| Role boundary | Wide learner can cover first-pass security work; Security owns risk acceptance and policy calls. | Security owns governance and guardrail criteria; requesting owner accepts residual risk. |
| Visible superpower | A delivery team can show the single worst risk, what was done, and the proof. | A governance reviewer can trace every guardrail to a threat and owner. |

## Kata Inventory

**Wide:** K 9.W.1 model system; K 9.W.2 run STRIDE; K 9.W.3 score risks; K 9.W.4 design mitigation; K 9.W.5 implement one control and document it. The five-kata Wide path is the ratified lean-form security exception.

**Deep:** K 9.D.1 decompose use case; K 9.D.2 model flow and run STRIDE; K 9.D.3 score and mitigate; K 9.D.4 define eval and run attack; K 9.D.5 build evaluator and guardrail pack; K 9.D.6 write governance charter; K 9.D.7 run agentic vulnerability analysis.

## Module 1111 Contract

- Final Kata output: Security role-agent spec.
- Engine guide target: `.ai-run/guides/security/security-practices.md`, topic `Threat model + security verification cases`.
- Assembly use: contributes threat-model rules, security verification cases, guardrail criteria, and residual-risk escalation triggers.
