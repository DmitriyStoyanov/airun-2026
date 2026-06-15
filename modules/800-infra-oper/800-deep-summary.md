---
type: module-summary
module: 800-infra-oper
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700]
time_minutes: 240
last_reviewed: 2026-06-15
---

## What this Deep track is about

The platform you build decides whether your organization's L3 ambition ships or stalls — strong artefacts from every other role still fail if your cloud drifts from its IaC, your autoscaler reads the wrong signal, or your gateway leaks secrets. This Deep track teaches the engineering disciplines to operate and support cloud-hosted applications at L3: treat AI as one more governed workload behind the gateway, and ship agents that take over the routine 80% of each operations process while humans write the specs, evals, and guardrails that keep them honest. It's for the specialist roles — DevOps engineers, SREs, platform engineers, build/release engineers, and support engineers. The work is organised into seven topics across three depth tiers (Intermediate → Advanced → Expert), and the practice ships six runnable ops-agent specs your team can adopt.

## What you'll learn

- Design a gateway request pipeline (pre/route/post/log stages) with policy-as-code, and govern AI access, per-team caps, and usage analytics through EPAM DIAL.
- Set an SLO with an error budget and a defensible burn-rate alerting policy using the Four Golden Signals, RED, and USE frameworks.
- Configure autoscaling for an LLM inference workload on queue depth and KV-cache utilisation, and propose the policy PR with an agent.
- Implement per-team, per-feature cost attribution spanning $/CPU-hour and $/token, with named dashboard owners and classical cost levers (rightsizing, reservations vs Spot, scale-to-zero).
- Diagnose an AI incident through the model/data/prompt/infra taxonomy in the first five minutes, and tier post-release support across L1–L3 with an operational-improvement loop.
- Enforce the four-artefact release bundle at the gateway, pick a progressive-delivery strategy by blast radius, and decide self-host vs hosted endpoint (budgeting TTFT separately from ITL).
- Ship six runnable ops-agent specs — autoscaler, DIAL cost-guardian, observability-synthesis, SLO-advisor, incident-and-support commander, patch-and-release — each with a kill-switch, bounded actions, and falsifiable evals.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [AI gateway (DIAL)](../000-glossary.md#epam-ai-dial) | The single governed surface every model call routes through for routing, policy-as-code, cost caps, and audit. |
| [Agent harness](../000-glossary.md#agent-harness) / [sandbox](../000-glossary.md#agent-sandbox) | The bounded runtime that limits what an ops agent can read and do. |
| SLO / error budget / burn-rate ladder | The reliability target, the failure you're allowed, and the alerting policy that escalates as you spend the budget. |
| Four Golden Signals / RED / USE | The standard frameworks for picking what to measure on a service (latency/traffic/errors/saturation; rate/errors/duration; utilisation/saturation/errors). |
| KV-cache-aware autoscaling | Sizing LLM inference on queue depth and cache utilisation rather than CPU. |
| KEDA / Karpenter | Event-driven scale-to-zero, and spot-node provisioning — classical cost levers. |
| [FinOps (per-team, per-feature attribution)](../000-glossary.md#finops-ai) | Cost broken down to the team and feature that spent it, across both cloud rent and model tokens. |
| Telemetry contract / decision lineage | The required/recommended/context fields every event must emit, and the schema that records why an agent decided what it did. |
| [Eval-as-monitor](../000-glossary.md#eval-as-monitor) | Promoting a QA eval suite into a CI gate and a scheduled production monitor. |
| [LLM observability](../000-glossary.md#llm-observability) | Watching an AI workload's cost, latency, and output quality, not just uptime. |
| [Support tiers (L1–L3)](../000-glossary.md#support-tiers-l1l3) / [hypercare](../000-glossary.md#hypercare) | The post-release escalation ladder and the intense watch window right after a launch. |
| TTFT / ITL | Time-to-first-token and inter-token latency — the two numbers an inference latency budget is set on. |
| Four-artefact release bundle | Model + config + prompt + eval pinned together so production is reproducible. |
| Progressive delivery (canary / Argo Rollouts / Flagger / OpenFeature) | Shipping by blast radius with automated rollback on eval regression. |
| GitOps (ArgoCD / Flux) | Declaring desired state in git and reconciling the cluster to it, with RBAC on imperative paths. |

## Core claims

1. Runtime reliability is gateway + harness/sandbox bounds + sizing on AI signals + telemetry contract + decision lineage + eval-as-monitor — drop any one and reliability is fictional.
2. FinOps means per-team, per-feature attribution at both $/CPU-hour and $/token; anything coarser is blame distribution, not cost control.
3. AI incidents have more root-cause categories than classical ones — the first runbook page must already classify between model, data, prompt, and infra.
4. AI compresses operational improvement but humans still sign — postmortems, migrations, and CVE patches run on agent-drafted PRs and human-approved merges; SLO thresholds, rollbacks, kill-switch invocation, and model sign-off stay human-owned.
5. Inference is hosting, not "an API call" — scale on queue depth, budget TTFT and ITL separately, and plan cold-start as a failure mode (`minReplicaCount ≥ 2` plus a warm-up probe).
6. A model release is a four-artefact contract change — pin model, config, prompt, and eval together, or admit you cannot reproduce production.
