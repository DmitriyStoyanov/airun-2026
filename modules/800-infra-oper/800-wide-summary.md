---
type: module-summary
module: 800-infra-oper
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700]
time_minutes: 50
page_budget: 1.5-2-a4
last_reviewed: 2026-08-05
---

# Module 800 — Infrastructure & Operations · Wide Summary

## In a nutshell

Two teams ship the same app the same week — same code, same cloud, same demo that made the room clap. Thirty days later one found its first incident from a customer on Twitter, fixed a bad release forward for three hours, and discovered an **$18,000** AI bill on the invoice; the other caught the problem from an alert, rolled back in one click, and watched cost as a capped daily line. The difference wasn't the cloud or the framework — it was whether anyone *ran and supported* the app after launch. That is the durable anchor here: **an application isn't finished when it ships — that's when its cost, its risk, and its support burden begin.** This is the last role module, after every building role; the Wide path is for everyone, no infrastructure background assumed.

## Role Context

- **Who it's for.** Everyone — no infrastructure background assumed. The Deep path is for the specialists: DevOps engineers, SREs, platform engineers, build/release engineers, support engineers.
- **What the role does.** Provisions the cloud substrate (compute, network, the cluster, the gateway), ships changes through the CI/CD pipeline, operates what's running (capacity, scaling, on-call, incidents), supports the released app across the T1–T3 tiers, attributes and caps cost across cloud and AI, and at L3 ships ops agents with kill-switches and evals.
- **Where it sits.** At deploy-and-after. It receives built artefacts from upstream roles — Architecture's pack, Engineering's code, Data's products — and owns everything after launch: running them, paying for them, and answering the phone when they break. It hands SLO reports, cost estimates, and post-incident reviews to Security and Delivery.
- **The L2 → L3 shift.** The L2 engineer drafts the Terraform with AI but reads every line and gates every apply; the L3 engineer becomes the *agent specifier and reviewer* — agents do the routine ops work (autoscaling, cost guarding, triage, runbook drafting) within bounds the human sets, while the human keeps the irreversible calls.
- **What they don't own.** Whether a feature is worth its cost or worth building (Product), the release calendar (Product and Delivery), the platform threat model (Security), and the cost narrative for management (Delivery). Operations produces the artefacts those roles consume; it doesn't set the business's tolerance.

## Why this matters for you

You will almost certainly never become the platform engineer. But your team will ship apps that run on this floor, and you'll be asked to act on them — schedule, sell, secure, test, or design around them. This 50 minutes gives you the vocabulary and the questions to do real operations thinking on an app your team runs: read where it lives, judge what it costs and how it's supported, and place your team honestly on the maturity ladder — all without taking a specialist's word for any of it.

![Same app, same cloud, same demo, 30 days later: a five-row comparison of Team A (treats "it deploys" as done — incident found by a customer, fix-forward for three hours, an $18,000 invoice surprise, a green "is it up?" dashboard) against Team B (treats launch as the start — alert before customer, one-click rollback, a capped daily cost line, cost and response signals).](diagrams/wide-summary-deploy-vs-operate.svg)

## Topic recap

The track runs in six short blocks — here's each in brief.

- **What Infrastructure & Operations owns (Block 1).** Every other role produces something — a spec, a design, code, a dataset; operations owns the *floor* it all runs on: the cloud machines, the CI/CD line, the gateway for AI calls, the observability instruments, and the support desk. The role sits at deploy-and-after, with six recurring duties — provision, ship, operate, support, attribute-and-cap cost, and keep the instruments honest. What the app is *for* stays with Product.
- **Getting a released app onto the floor (Block 2).** Four things turn code into a running, recoverable service: a **container** (runs the same everywhere), a **deployment manifest** (declares what should run, as code), a **CI/CD pipeline** (build → test → scan → deploy, with gates that fail the change not the customer), and a **rollback path** (last good version back in one step). The skill for a non-specialist is telling "works on my machine" from "deployed, monitored, recoverable" before promising a date.
- **What it costs to run (Block 3).** Cloud cost is rent plus a taxi meter: most of it is flat **rent** (compute, storage, network by the hour), but the AI part is a **meter** — priced per token in and out on every call, so it scales with usage and hides because each call costs a fraction of a cent. Routing every model call through one **AI gateway** — at EPAM, DIAL; elsewhere LiteLLM, Portkey, or the cloud provider's own — turns AI spend from a month-end surprise into a live, capped, per-team signal.
- **What stops it when it fails (Block 4).** A running service needs bounded, automatic safety like a circuit breaker in a house — seven guardrails (time budget, cost cap, retry cap, checkpointing, fallback path, circuit breaker, kill-switch) that a non-specialist checks exist rather than configures — and you check them by handing the manifest and pipeline to an agent in a *fresh session* and asking which exist, which are missing, and which are named but never tested; a "yes" with no config line behind it is a no. A green dashboard answers only "is it up?"; it misses cost runaway and silent wrongness, which is why the gateway's per-request cost and response signals matter on top of the classical metrics, logs, and traces.
- **Supporting it after release (Block 5).** A released app generates a steady stream of incidents and requests; post-release support catches that stream at the right tier (T1 first line → T1.5 enriched → T2 application → T3 engineering) and escalates only what truly needs code. Two practices make it more than a complaints queue — **hypercare** (intense watch right after launch) and the **operational-improvement loop** (every recurring incident becomes a fix, automation, or playbook) — and this is exactly where L3 agents earn their place, drafting the support note and ranking causes.
- **Where your team stands: the maturity ladder (Block 6).** The EPAM AI SDLC Maturity framework scores a team across five dimensions from L1 to L3; operations makes the top of two real — **AI Capabilities** (ops/support agents *are* the agentic tier) and **Performance Tracking** (the governed cost discipline). A real cloud deploy moves a team on none of them — the ladder measures AI *adoption*, so the useful skill is reading an app's cost, risk, and support posture and scoring the team honestly. Score from artefacts, not opinion: let an agent draft the score and name the file behind each row, delete what it cannot evidence, then let the weakest dimension name the agent you build next.

![The one operations question — "where does it run, what does it cost, what stops it when it breaks, and who supports it after release?" — split into four columns mapped to the floor: where it runs (containers, manifest, pipeline, rollback), what it costs (rent plus an AI meter capped at the gateway), what stops it breaking (seven guardrails and the kill-switch, plus cost and response signals), and who supports it (the T1–T3 tiers, hypercare, the improvement loop); a footer notes a deploy moves a team nowhere on the maturity ladder.](diagrams/wide-summary-the-one-question.svg)

## Key terms

Full definitions live in the course Glossary (Learn portal or curriculum repo: `./modules/000-glossary.md`).

| Term | Plain meaning |
|---|---|
| **Container** | A sealed box holding an app plus everything it needs, so it behaves the same on any machine. |
| **Image / registry** | The image is the saved container template; the registry is the library you push it to and pull it from. |
| **Kubernetes / cluster** | Many machines pooled into one, with software that places containers, restarts crashed ones, and adds copies under load. |
| **SLO / error budget** | The target for "good" requests ("99.5% under 500 ms"); the error budget is the small slice of failure allowed before you stop shipping and stabilise. |
| **Token** | The unit an AI call is metered and billed in — counted on the way in (prompt + input + anything retrieved) and on the way out (the answer). |
| **Runbook** | The written, step-by-step procedure for handling a known incident. |
| **Support tiers (T1–T3)** | The post-release escalation ladder: first line (T1), enriched first line (T1.5), application support (T2), engineering (T3). |
| **AI gateway / DIAL** | The one front door every model call routes through, for cost attribution, limits, and an audit trail. At EPAM this is **DIAL** — its open-source, vendor-agnostic gateway. |

## Key takeaways

1. "It deploys" is not "it's shipped" — before you promise a date, ask the readiness questions: how it rolls back, who's on call, what's monitored, and who supports it after launch.
2. A green uptime dashboard misses cost runaway and silent wrongness; ask for the cost and response signals — through the gateway for AI calls — on top of metrics, logs, and traces.
3. AI cost is a per-token meter, not flat rent — route model calls through one gateway so spend is capped and attributed *before* the invoice, not discovered after it.
4. Tier the support and feed every recurring incident into the operational-improvement loop, so the same problem doesn't pay full price twice.
5. A real cloud deploy moves a team nowhere on the maturity ladder — what counts is governed cost tracking, agentic ops and support, and codified runbooks.