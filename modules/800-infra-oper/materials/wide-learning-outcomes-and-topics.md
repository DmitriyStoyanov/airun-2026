---
type: wide-design-notes
module_id: 800
title: "Module 800 Wide — Learning Outcomes and Topic Plan"
created: 2026-05-30
last_reviewed: 2026-06-01
status: draft
scope: wide
audience: non-specialist (BA, QA, Design, PM, Engineering, Data, Security, Delivery — anyone not on the platform/ops team)
---

# Module 800 Wide — Learning Outcomes and Topic Plan

> **Revised 2026-06-01.** Repositioned from an MLOps/LLMOps-led design ("three production lines") toward **cloud + post-release support**, with AI present as a light touch (one governed workload via **EPAM DIAL**). Supersedes the earlier three-lines design. See the Module 800 feedback pass (2026-06-01).

Planning notes for the **Wide** path of Module 800 (Infrastructure & Operations). The Wide path is taken by ~8,000 employees across every role, almost none of whom operate a platform. This document fixes **what the Wide path teaches** and **why each topic earns its place**.

## 1 — Purpose and design stance

For a non-specialist, the useful thing is **not to do ops** — it is to **read the cloud platform like an operator and judge an app by where it runs, what it costs, how it fails, and how it is supported after release**, and to place that work on the EPAM AI SDLC Maturity ladder. Comprehension and cost/risk/support literacy are the goal; producing platform artefacts (manifests, pipelines, IaC) is *generated and audited* in the Wide katas but mastered in the Deep path.

Two questions the Wide path must answer for the learner:
1. **What does an Infrastructure & Operations specialist do across the SDLC** — deploy, run, support — and what changes once AI is one of the workloads on the platform?
2. **How does that work map to the EPAM AI SDLC Maturity framework** — and where does my team stand?

## 2 — Access and tooling baseline

Every learner already has access to these, so the Wide path depends on nothing else:

- **DIAL**, **CodeMie**, and the **CodeMie CLI** — the default AI surfaces; DIAL is the lived example of the AI gateway (access control, cost caps, usage analytics).
- **One agentic coding tool** per person — Cursor, GitHub Copilot, or Claude Code (via CodeMie). The *generate → fresh-session audit* loop (used for the manifest and the CI workflow) is available to all.
- **Published price lists** (OpenAI / Anthropic) and the **EPAM AI SDLC Maturity framework** — read-only references, no account.
- **Containers, when shown, use Podman** (Apache-2.0, free for commercial use) — not Docker Desktop.
- **No mandatory cloud account.** Any "see it run" step uses an ephemeral, no-credit-card browser sandbox (Google Cloud Shell Web Preview, GitHub Codespaces), where teardown happens on timeout.

## 3 — Wide learning outcomes

By the end of the Wide path, the learner can:

1. **Name** the cloud components an app runs on — container, image and registry, cluster (and why orchestration exists), CI/CD pipeline, AI gateway, observability stack — and **identify** which the ops team owns versus what they handed off upstream.
2. **Describe** how a release reaches production and gets rolled back, and **tell** "works on my machine" from "deployed, monitored, recoverable."
3. **Generate** a deployment manifest and a CI/CD workflow with an AI tool and **audit** each in a fresh session for the production and supply-chain controls a first draft leaves out.
4. **Diagnose** a production incident with ranked hypotheses and **draft** the runbook entry a lower support tier can follow next time.
5. **Estimate** the monthly running cost of an app — cloud rent plus metered AI calls — and **name** the gateway cost cap that bounds the AI spend.
6. **Name** how an app is supported after release across the L1–L3 tiers, **describe** the operational-improvement loop, and **explain** what hypercare is for.
7. **Describe** what an ops agent does (for example a DIAL cost-guardian or an incident-and-support commander) and **name** the decisions a human keeps: *specify, review, govern, decide*.
8. **Score** their team against the five dimensions of the EPAM AI SDLC Maturity framework, **place** it at L1 / L2 / L3, and **name** the single gap that blocks the next level.
9. **Run** the readiness conversation: ask the questions that decide whether an app is ready to operate and support — deploy/rollback, paging owner, monitoring, cost cap, kill-switch, which support tier owns the top ticket types.
10. *(Optional)* **Run** one container on an ephemeral no-credit-card sandbox with Podman, **reach** its live URL, and let it tear down — to remove the mystery from "the cloud."

Every outcome uses an observable verb; where the goal is comprehension, the outcome states the observable proof (name, identify, describe, estimate, score), per the house style rule against `understand` / `appreciate`.

## 4 — Topic plan

`T` = covered in Wide Theory · `K` = practised in a kata · `→` = the EPAM maturity dimension the topic lights up.

### Cluster 0 — Frame and mental model
- `T` **What Infrastructure & Operations owns in the SDLC** — the cloud substrate everything runs on; the role's place in the loop *build → deploy → run → pay → support → improve*.
- `T` **The cloud floor, and who keeps it open** — the module's single mental model: you run and support the platform released apps live on; AI is one governed workload on it (via DIAL).
- `T` **Why launch is the start of the work** — no on-call/runbook/rollback/cost-cap is how a clean demo becomes a 2 a.m. surprise.

### Cluster 1 — The substrate and the release line: recognise, generate, audit
- `T` **The building blocks to recognise** — container (**Podman**), image and registry, cluster (and why orchestration exists), CI/CD pipeline, **AI gateway (DIAL)**, observability stack. → *Reusability (Codified)*
- `K` **Read your app's stack** and label "what I own / what ops owns."
- `K` **Generate a deployment manifest, audit it in a fresh session** for the production controls a first draft misses.
- `K` **Generate a CI/CD workflow, audit its supply-chain controls** in a fresh session.

### Cluster 2 — Cost literacy: rent plus a meter
- `T` **Cloud cost is rent plus an AI meter** — flat compute/storage/network vs per-token AI that scales with traffic.
- `K` **Cost the app** — cloud rent + metered AI; set a ship line and the **DIAL cost cap**. → **Performance Tracking (Governed)**
- `T` **Cost as a per-request signal, not a per-invoice surprise** — the gateway (DIAL) as where AI spend is attributed, capped, and analysed.

### Cluster 3 — Reliability and support literacy
- `T` **What stops it when it fails** — the seven runtime guardrails; the kill-switch by name.
- `T` **What a green dashboard misses** — cost runaway and silent wrongness; the gateway adds the per-request cost and response signals the classical three lack.
- `K` **Diagnose an incident and draft its runbook** — ranked hypotheses + the recovery a lower tier can run. → *AI Capabilities (Agentic), via the agents that help*
- `T` **Supporting it after release** — the L1–L3 tiers, hypercare, and the operational-improvement loop.

### Cluster 4 — The AI-native shift in ops (L2 → L3)
- `T` **Ops and support agents** — cost-guardian, incident-and-support commander, autoscaler advisor — and the human-owned boundary: *specify / review / govern / decide*. → **AI Capabilities (Agentic)**
- `T` **Reusable ops assets as code** — IaC, runbooks, support playbooks, and agent specs kept in version control. → **Reusability (Codified)**

### Cluster 5 — Maturity mapping and the readiness brief *(the stated goal)*
- `T` **The five maturity dimensions through an ops lens** — where Infrastructure & Operations owns or enables L3. → *all five*
- `K` **Assemble the readiness-and-support brief** — headline each prior artefact, score the maturity gap, name the L1–L3 support handover, answer the readiness questions. *The superpower that reads outside the role.*

## 5 — Mapping to the EPAM AI SDLC Maturity framework

| Maturity dimension | L3 target | Where the Wide path teaches it |
|---|---|---|
| **AI Capabilities** (Assisted → Augmented → **Agentic**) | Agents handle sub-tasks; new ways of working | Cluster 4 (ops/support agents) · Cluster 3 (guardrails that make them safe) |
| **Reusability** (Siloed → Shared → **Codified**) | Rules, runbooks, playbooks, agents maintained as code | Cluster 1 (the substrate) · Cluster 4 (assets as code) |
| **AI Champions** (Sporadic → Designated → **Embedded**) | All core roles covered by a champion network | Cluster 5 self-assessment scores it (team-org, not ops-owned) |
| **Performance Tracking** (Partial → Tracked → **Governed**) | Cost tracking; reviews drive cost/output optimisation | Cluster 2 (cost literacy) · Cluster 3 (observability) |
| **Daily Active Users** (Low → Majority → **Prevalent**) | >80% DAU | Cluster 5 self-assessment names it as a team criterion |

A real cloud deploy moves a team on **none** of these — the framework measures AI adoption, not provisioning skill. That is why "see it run" stays optional and outside the maturity payload.

## 6 — Out of scope for Wide (kept in Deep, or excluded)

- Operating production artefacts for real: applying manifests, running pipelines against live infra, Helm/Terraform authoring at depth. *(Deep — Wide generates-and-audits, does not operate)*
- Autoscaling configuration (KEDA / HPA), SLO/error-budget design, incident command at depth, model serving. *(Deep)*
- Any **mandatory** cloud account or console deploy.
- Deep Git-flow, networking, or IAM.

## 7 — Series shape and budget

- **One** mental model only (the cloud floor + post-release support); Wide Theory ~50 min.
- **Kata series = 6** (15 min each): *read the stack · generate+audit the manifest · generate+audit the CI workflow · diagnose an incident + draft the runbook · cost it (cloud + AI) and cap it · assemble the readiness-and-support brief* (+ optional *see one container run*).
- **Superpower moment:** *"I can take any app my team runs and say where it lives, how it deploys and rolls back, what it costs, how it fails, and how it's supported after release — and write the one-page brief that proves it's ready."*
- **Carry-forward:** the Cloud Operations & Support Pack → Module 900 (threat-models it), Module 1000 (reports on it), Module 1111 (assembly).
