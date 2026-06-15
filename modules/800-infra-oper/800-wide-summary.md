---
type: module-summary
module: 800-infra-oper
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700]
time_minutes: 50
last_reviewed: 2026-06-15
---

## What this Wide track is about

Two teams ship the same cloud app in the same week; thirty days later one is firefighting a $18,000 surprise AI bill it found on Twitter, and the other is watching a daily cost line and a one-click rollback do their job. The difference wasn't the code or the cloud provider — it was whether anyone *operated and supported* the app after the applause stopped. This Wide track gives every role the vocabulary and questions to read an app from the operations side: where it runs, what it costs, what stops it when it breaks, and who supports it after release. The durable anchor: an application isn't finished when it ships — shipping is where its cost, its risk, and its support burden begin. It's for everyone — no infrastructure background assumed; you won't become the platform engineer, but you'll stop taking their word on faith.

## What you'll learn

- Read the cloud platform an app runs on and name which parts the operations team owns versus what you and Product own.
- Describe how a release reaches production and gets rolled back, and tell "works on my machine" from "deployed, monitored, recoverable."
- Estimate an app's monthly running cost — flat cloud rent plus the metered AI bill — and explain where a cost cap belongs.
- Name how an app is supported after release across the L1–L3 tiers, and what the operational-improvement loop prevents.
- Score a team against the five dimensions of the EPAM AI SDLC Maturity framework and name the operations gap.
- Produce a **Cloud Operations & Support Pack** for one app your team runs: a stack/ownership map, an audited deployment manifest and CI/CD workflow, an incident diagnosis with a drafted runbook, a monthly cost estimate, and a one-page readiness-and-support brief.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| Container / image / registry | A sealed box holding an app and all it needs; the image is the saved template, the registry the library you push and pull it from. |
| Cluster / Kubernetes | Many machines pooled into one, with software that places containers, restarts crashed ones, and adds copies under load. |
| [Pipeline (CI/CD)](../000-glossary.md#pipeline) | The automated assembly line a change rides from commit to running: build → test → scan → deploy. |
| [Rollback](../000-glossary.md#rollback) | Putting the previous known-good version back in production fast when a release goes wrong. |
| [AI gateway](../000-glossary.md#ai-gateway) | One front door every model call passes through, where you attribute cost, set limits, and keep an audit trail — at EPAM this is [DIAL](../000-glossary.md#epam-ai-dial). |
| Token | The unit AI calls are metered in — you pay per token in and per token out, on every call. |
| Observability | Telling what a running system is doing from the signals it emits — metrics, logs, traces. |
| SLO / error budget | The target for "good" requests (e.g. 99.5% under 500 ms); the error budget is the slice of failure you're allowed before you stop shipping. |
| Incident / runbook | An incident is an unplanned interruption; a runbook is the written step-by-step procedure for a known one. |
| [Support tiers (L1–L3)](../000-glossary.md#support-tiers-l1l3) | The post-release escalation ladder: first-line (L1), enriched first-line (L1.5), application investigation (L2), engineering (L3). |
| [Kill-switch](../000-glossary.md#kill-switch) | One toggle that disables a feature in seconds — no code change, no deploy. |
| [EPAM AI SDLC Maturity ladder](../000-glossary.md#ai-sdlc-maturity-framework) | Scores a team L1→L3 on five dimensions; operations owns the AI Capabilities and Performance Tracking rows. |

## Core claims

1. "It works on my machine" and "it is deployed, monitored, and rollback-able" are different claims; the pipeline and the rollback path are what make a release safe and reversible.
2. Cloud cost is rent plus a meter — flat compute/storage you pay by the hour, plus a per-token AI bill that scales with usage; a struggling feature's retries make the meter *more* than double under load.
3. Routing every AI call through one gateway turns cost from a per-invoice surprise into a per-request signal you can cap and attribute — a $18,000 month-end shock becomes a daily line with a limit.
4. A green "is it up?" dashboard misses cost runaway and silent wrongness; the gateway adds the per-request cost and response signals the classical three (metrics, logs, traces) lack.
5. Post-release support runs in tiers; cheap teams catch problems at L1, feed each recurring incident into the operational-improvement loop, and reserve the expensive L3 tier for genuinely new problems.
6. A real cloud deploy moves a team on none of the five maturity dimensions — the ladder rewards governed cost tracking, agentic ops and support, and codified runbooks, not the ability to stand up a cluster.
