---
type: module-kata-profile
module_id: 800
title: Infrastructure & Operations kata profile
created: 2026-06-01
last_reviewed: 2026-07-08
status: review
source_files: [800-wide-katas.md, 800-deep-katas.md, 800-final-kata.md]
---

# Module 800 Kata Profile — Infrastructure & Operations

**Purpose.** This profile defines the operations artefacts: everyone creates a readiness-and-support brief, while specialists create runnable ops-agent specs for AI workload operations.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | learner-project | Ops readiness pack: runtime map, deployment manifest, CI/CD audit, incident runbook, cost cap, support brief | `artefacts/800-wide/` | Fresh-session manifest and supply-chain audits | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | learner-project | Seven ops-agent specs: autoscaler, cost guardian, observability synthesis, SLO advisor, incident commander, patch-and-release agent, two-gate IaC-audit agent | `artefacts/800-deep/` | At least two agent-spec adversarial checks across reliability and cost | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Team inherits an app and must know where it runs, fails, costs, deploys, and gets supported. | Operations team needs agents for AI workload reliability and cost control. |
| Bounded AI move | Map, generate, audit, diagnose, cost, or package one ops artefact. | Specify one ops agent and its guardrails at a time. |
| Kept artefact | Readiness-and-support brief. | Ops-agent spec pack. |
| Verification move | Fresh-session audits and incident diagnosis. | Agent-spec checks against SLO, cost, and support boundaries. |
| Fallback | Sample files under `artefacts/800-*/_fallbacks/`. | Sample files under `artefacts/800-*/_fallbacks/`. |
| Role boundary | Wide learner can ask the right ops questions; infra specialist owns runtime change and incident process. | Infra owns runtime, SLOs, cost, and release gates; delivery owns schedule trade-offs. |
| Visible superpower | A joining teammate can see where the app lives, how it deploys, how it fails, what it costs, and who supports it. | A platform team can run bounded ops agents without giving them production authority by default. |

## Kata Inventory

**Wide:** K 8.W.1 runtime map; K 8.W.2 deployment manifest audit; K 8.W.3 CI/CD audit; K 8.W.4 incident runbook; K 8.W.5 cost cap; K 8.W.6 readiness brief.

**Deep:** K 8.D.1 autoscaling agent; K 8.D.2 DIAL cost guardian; K 8.D.3 observability synthesis; K 8.D.4 SLO advisor; K 8.D.5 incident commander; K 8.D.6 patch-and-release agent; K 8.D.7 two-gate IaC-audit agent.

## Module 1111 Contract

- Final Kata output: Infrastructure / Operations role-agent spec.
- Engine guide target: `.ai-run/guides/quality-gates.md`, topic `Runner/env configuration + ops bounds`.
- Assembly use: contributes runtime guardrails, cost caps, SLO rules, and support escalation triggers.
