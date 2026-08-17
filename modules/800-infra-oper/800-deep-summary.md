---
type: module-summary
module: 800-infra-oper
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700]
time_minutes: 240
page_budget: 2-3-a4
last_reviewed: 2026-08-05
---

# Module 800 — Infrastructure & Operations · Deep summary

## In a nutshell

The L2 platform engineer runs an AI copilot: the agent drafts the Terraform, but you read every line, run every `plan`, and type every `apply`. This Deep track is for the people who own the substrate every released app runs on and who keep those apps healthy after launch — DevOps, SRE, platform, and build/release engineers. The durable anchor: **at L3 you operate and support the platform *with* agents — while you write the specs, evals, and guardrails that keep them honest, and AI is one more governed workload behind the gateway, not a separate discipline that reorganises the platform.** Every agent in the track runs the same control loop — *AI proposes, a human confirms, the platform executes, every step is logged* — which compresses to one slogan: **plan in the bot's blast radius, apply in the human's.** Seven topics on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** DevOps engineers, SREs, platform engineers, and build/release engineers.
- **What the role does.** Provisions the cloud substrate (compute, network, storage, identity, secrets) and the platforms on top (Kubernetes, CI/CD, the gateway, observability); authors and reviews IaC, pipelines, dashboards, and runbooks — increasingly via agents it specs and gates; operates capacity, scaling, on-call, incidents, and postmortems; supports the released app across the T1–T3 tiers and runs hypercare after a launch; attributes and caps cost across cloud and AI; ships ops agents with kill-switches, bounds, and falsifiable evals.
- **Where it sits.** Downstream of nearly everyone: you receive Architecture's Pack (400), Engineering's Feature Evidence Chain (500), and Data's Governed Data Product Pack (700), plus deployment requests and incident escalations. You hand SLO reports, cost readouts, the Operations & Support Pack, and the ops-agent specs to Security (900) and Delivery & Project Management (1000), and the agents themselves to the Final Assembly Line (1111).
- **What you don't own.** Writing the application code; deciding whether an AI feature's *behaviour* is acceptable (Product and the building roles); threat-modelling the platform (Security); owning the cost narrative for management (Delivery & Project Management).
- **The L2 → L3 shift.** From "AI is a copilot, the human executes everything" to becoming the *agent specifier, reviewer, and governor*: agents run the routine 80% inside bounds you set, and you own the 20% they must never decide — what gets a hard rollback, when to declare an incident, when an SLO needs renegotiating, when to deprecate a model in production.

## Why this matters for you

The platform you build decides whether your organisation's L3 ambition ships or stalls. Other roles can design strong artefacts, but if your cloud drifts from its infrastructure-as-code, your autoscaler reacts to the wrong signal, your CI/CD gates fail open, or your gateway leaks secrets, the L2-to-L3 transition stalls on your floor. This track is the engineering disciplines that let you operate and support cloud-hosted applications with agents — and the bounds, evals, and human checkpoints that stop a plausible-looking output from reaching production.

![Operations work at L2 vs L3 — at L2 the agent drafts and suggests while the human runs every plan, apply, scale, and publish; at L3 a bounded agent runs the routine work inside a versioned envelope and the human specifies, reviews, and governs.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track runs in seven topics across three depth tiers — here is each in brief.

- **Runtime Reliability (Topic 1 — Intermediate).** The reliability floor for AI workloads: the AI gateway as the platform's contract surface (a four-stage pre-process / route / post-process / log pipeline), the harness-vs-sandbox split that separates what controls an agent from where it executes, SLOs and the burn-rate ladder, autoscaling on the signals that matter (queue depth and KV-cache pressure, not CPU), and a telemetry contract with decision lineage. Ships four agents — autoscaling-decision, capacity-advisor, observability-synthesis, and quality-aware alerting (eval-as-monitor) — each with a bound and a kill-switch. Drop any one of gateway, sandbox bounds, SLOs, telemetry, or a drift-free environment and reliability is fictional.
- **Cost & Resource Management (Topic 2 — Intermediate).** Cloud cost is rent; AI cost is a taxi meter that runs token by token. You attribute every dollar to a team, feature, model, and request at the gateway, apply classical levers (rightsizing, reservations vs Savings Plans vs Spot, KEDA scale-to-zero, Karpenter), and spec three agents — a cost-guardian that enforces soft/hard limits before the invoice lands, a cost-analysis agent that proposes rightsizing as a PR, and a read-only "talk to your infrastructure" agent with typed, enum-bounded tools. Conversational infra adds one rule: every destructive verb is answerable to a named human who typed yes.
- **Incident, Request & Support (Topic 3 — Intermediate).** AI incidents add categories — model regression, data drift, prompt drift, context pollution, config drift, and an environment-layer category that degrades *all* AI features at once. A diagnostic decision tree isolates model/data/prompt/infra in the first five minutes; AI first-responders (k8sGPT, HolmesGPT, kubectl-ai) run read-only, ranking hypotheses with the command to confirm each. The ticket pipeline is itself an AI system — routing-confidence thresholds, severity eval rubrics, HITL KB authoring, and drift detection on the AI's own routing.
- **Post-Release Support (Topic 4 — Advanced).** AI-drafted release artefacts — changelogs, diagrams, runbooks, IaC rollback plans — are valuable only when grounded: every claim cites a SHA, plan, or snapshot, and the pattern is *diff-then-summarise*, never summarise-then-diff. Changelogs segment by audience (engineers / customers / compliance); diagrams round-trip-validate and drift-check in CI; everything moves through a draft → SME-reviewed → published promotion gate the platform refuses to bypass.
- **Operational Improvement (Topic 5 — Advanced).** The loop that stops you paying for the same incident twice, run as three agent sub-loops: postmortem drafting (role-masked at ingest, theme-mined across 20+ reports, drafter only), IaC migration (read release notes → grep call sites → PR → gate on tests), and CVE patching (rebuild + re-scan + test gate, non-negotiable). Six generic agent-in-CI controls plus five for when the agent edits CI itself, and the IaC plan-apply split — plan on a read-only role in the bot's blast radius, apply on a separate role in the human's.
- **Model Serving (Topic 6 — Expert).** Deliberately light: most teams should *not* self-host. Serving a model is hosting a stateful, memory-hungry service, not a stateless API — it scales on queue depth and KV-cache, has two latency numbers (TTFT and ITL), and treats cold start as a failure mode (`minReplicaCount ≥ 2`, warm-up probe). Self-host only when you have ≥70% steady GPU utilisation, need open weights, or data residency forbids egress; otherwise call the hosted model through the gateway and move on.
- **Release, Metadata & Lifecycle (Topic 7 — Expert).** A model release is a contract change with users, not a code deploy — bundled as four artefacts (model snapshot, prompt version, retrieval index, eval suite) that must move together, enforced at the gateway with pin-or-reject and alias resolution. Covers the gateway version record (the `lineage_id` foreign key, EU AI Act Article 12/19 logging), GitOps (ArgoCD vs Flux), progressive delivery (Argo Rollouts vs Flagger) gated on eval pass rate, deployment strategy by blast radius, model cards, and golden paths. One agent — the release-pack drafter — operates against all of it under a grounding contract.

![The control loop every ops agent runs — a signal or evidence stream feeds a read-only, bounded agent that proposes; a human gate owns the decision the agent must not make; the platform executes while the harness holds the credential; every step is logged and attributed at the gateway and loops back.](diagrams/deep-summary-agent-gate-loop.svg)

## Key terms

Full definitions live in the course Glossary (Learn portal or curriculum repo: `./modules/000-glossary.md`).

| Term | Plain meaning |
|---|---|
| **AI gateway** | The single front door every model and agent call passes through — routing, auth, cost attribution, audit. |
| **EPAM DIAL** | EPAM's open-source, vendor-agnostic AI gateway — the reference implementation of the four-stage pipeline. |
| **TPM** | Tokens per minute — the throughput ceiling you size an AI workload against (peak traffic × tokens × calls). |
| **KV-cache** | The growing per-conversation memory a model replica holds; its pressure, not CPU, is the scaling signal. |
| **TTFT / ITL** | Time-to-first-token (prefill-bound) and inter-token-latency (decode-bound) — the two latency numbers to budget separately. |
| **Burn-rate ladder** | Tiered alerting on how fast an error budget is being consumed, from slow-burn ticket to fast-burn page. |
| **Decision lineage** | The telemetry that records why an agent made a given decision, so an incident can reconstruct it. |
| **GitOps** | Desired state declared in Git; a controller pulls and reconciles reality toward it (ArgoCD, Flux). |
| **KEDA / Karpenter** | Kubernetes scale-to-zero (KEDA) and spot-bidding node autoscaling (Karpenter) — core cost levers. |
| **Hypercare** | The heightened-support window immediately after a launch, before steady-state operations take over. |
| **Support tiers (T1–T3)** | The post-release escalation ladder: first line (T1), enriched first line (T1.5), application support (T2), engineering (T3). |
| **Diátaxis** | The four-mode doc framework (tutorial / how-to / reference / explanation) that forces one mode per article. |
| **`lineage_id`** | The foreign key on the gateway version record that ties telemetry, evals, feedback, and tickets together. |

## Key takeaways

1. AI is one more governed workload behind the gateway, not a new platform — the gateway is where access, cost, audit, and version enforcement all land, so put the cost-guardian and analytics *on top of* its telemetry rather than building a parallel stack.
2. Bound every agent the same way: read-only by default, scoped service account, typed one-verb tools, a tested kill-switch, and an eval that proves the agent itself still works — an untested kill-switch is folklore.
3. Scope the agent's reach to the action, not the role — separate planning from applying on different credentials, give a diagnostic bot `get/list/watch` only, and make a destructive verb in prod need two distinct humans who typed yes.
4. Attribute every dollar before you cap it — per team, feature, model, and request, across both `$/CPU-hour` and `$/token` on one dashboard with named owners; without attribution every cost conversation collapses into blame.
5. Ground every AI-drafted artefact in a system of record — cite a SHA, plan, or snapshot, diff-then-summarise, and pass a draft → SME-reviewed → published gate; ungated AI prose is a regression risk that compounds release over release.
6. Pin all four release artefacts together or admit you cannot reproduce production — model, prompt, retrieval index, and eval suite move as one bundle, enforced at the gateway with pin-or-reject.
7. AI compresses the work; it does not move the accountability — SLO and budget thresholds, incident classification, capacity commitments, model approvals, kill-switch invocation, eval-threshold changes, and model-card sign-off stay human even when the system can suggest them.