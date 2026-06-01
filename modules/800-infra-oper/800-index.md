---
type: role-module
module_id: 800
title: Infrastructure & Operations
created: 2026-05-18
last_reviewed: 2026-06-01
status: draft
role_focus: [devops, sre, platform-engineer, build-release-engineer, support-engineer]
audience_wide: all
audience_deep: role_focus
prerequisites: [0.1, 0.2, 100, 200, 300, 400, 500, 600, 700]
carries_forward_to: [900, 1000, 1111]
consumes_from: [200, 400, 500, 600, 700]
wide_theory_minutes: 50
wide_katas_minutes: 90
final_kata_minutes: 60
deep_theory_minutes: 240
deep_katas_minutes: 180
wide_practical_minutes: 120
deep_practical_minutes: 300
total_minutes_wide_only: 200
total_minutes_with_deep: 620
tags: [infrastructure, cloud, devops, sre, gitops, observability, finops, ai-gateway, dial, incident-management, post-release-support]
---


# Module 800 — Infrastructure & Operations

**Focus:** Run and support the applications that live on your cloud platform. Infrastructure & Operations owns the substrate every released app runs on — cloud environments, containers, CI/CD, the gateway, observability — and the post-release work that keeps it healthy: incident and request management, L1–L3 support, hypercare after a launch, and the operational-improvement loop that turns each incident into a fix. AI shows up two ways here: as one more workload you host and govern — through **EPAM DIAL**, which controls model access, caps cost, and reports usage — and as agents that help you run ops, triaging incidents, auditing infrastructure-as-code, attributing cost, and drafting runbooks. L3 is operating and supporting the platform with those agents while humans write the specs, evals, and guardrails that keep them honest.
**Deep for:** DevOps engineers, SREs, platform engineers, build/release engineers, support engineers.
**Total time:**
- Wide path: 50 min Theory + ~90 min kata series + 60 min Final Kata ≈ 3.3h (plus 120 min Wide Practical for portfolio carry-forward)
- Deep path (own role): + 240 min Theory + ~180 min kata series ≈ +7h (Final Kata is universal — done once)

**Objectives**
- **Learn to do:** stand up and operate an application on a cloud platform — produce a deployment manifest and a CI/CD workflow (each audited in a fresh session), diagnose a production incident and draft its runbook, estimate the monthly cloud + AI (DIAL-capped) cost, and place the team on the EPAM maturity ladder (Wide); ship six runnable ops-agent specs (autoscaler, DIAL cost-guardian, observability-synthesis, SLO-advisor, incident-and-support commander, patch-and-release) with kill-switches, bounds, and falsifiable evals (Deep).
- **Skills (role):** deploy, run, and ship changes to an app on cloud infrastructure through an audited CI/CD pipeline; diagnose and support a released app across the L1–L3 tiers; attribute and cap cost across cloud and AI (the latter at the gateway); score a team on the EPAM maturity ladder.
- **Skills (tooling):** agentic dev tools (Claude Code / Cursor / Copilot, CodeMie); IaC scanners (Checkov / Trivy / kube-score); the AI gateway (EPAM DIAL / LiteLLM); autoscaling (KEDA); observability (Grafana / OpenTelemetry) (Deep).
- **Outcome:** a Cloud Operations & Support Pack (Wide); the six ops-agent specs (Deep); an Ops role-agent spec (Final Kata).
- **Tested by:** the Wide kata chain K 8.W.1–6 + the Final Kata K 8.3; the Deep path adds K 8.D.1–6.

---

## Module navigation

| Section | File | Time |
|---|---|---|
| §1.1 Wide Theory | [800-wide-theory.md](800-wide-theory.md) | ~50 min |
| §1.2 Deep Theory | [800-deep-theory.md](800-deep-theory.md) | ~240 min |
| §2 Materials and Links | [800-materials-links.md](800-materials-links.md) | — |
| §3.1 Wide kata series | [800-wide-katas.md](800-wide-katas.md) | ~90 min (6 × 15 min) |
| §3.2 Deep kata series | [800-deep-katas.md](800-deep-katas.md) | ~180 min (6 × 30 min) |
| §3.3 Final Kata | [800-final-kata.md](800-final-kata.md) | 60 min |

§0 Role Context · §4 Carry-Forward · §5 Practical Application · §6 Assessment live in this index file.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

This module covers anyone who owns the cloud platform that released applications run on, and anyone who keeps those applications healthy after launch. Common job titles:

- **DevOps engineer** — owns the build/deploy pipeline and the cloud substrate beneath it.
- **Site Reliability Engineer (SRE)** — owns runtime reliability, SLOs, incident response, and the toil ceiling.
- **Platform engineer** — owns the internal developer platform: paved roads, golden paths, the shared gateway, and the artefact registry.
- **Build/release engineer** — owns the CI/CD topology, the release bundle, and the promotion gates.
- **Support engineer** — owns post-release support: incident and request handling across the L1–L3 tiers, hypercare, and the support knowledge base.

Common synonyms: Cloud Engineer · Production Engineer · Reliability Engineer · Infrastructure Engineer · Release Manager · DevSecOps Engineer · Internal Platform Lead · Service Desk Engineer · Application Support Analyst. If your title varies, the test is functional: do you own the *substrate* (clusters, pipelines, gateway, observability, IaC modules, runbooks) that other teams' code runs on, or do you keep a released app running and answer for it when it breaks? If yes, this module covers you.

**Support tiers (L1 / L1.5 / L2 / L3).** Post-release support is organised in tiers, and they recur across this module. **L1** is the first line — takes the ticket, follows the playbook, resolves the known cases. **L1.5** is enriched first line — runs deeper diagnostics scripts before escalating. **L2** owns application-level investigation — reads logs, reproduces the issue, applies a documented fix. **L3** is the engineering tier — the people who change the code or the platform when no playbook covers the problem. *(Do not confuse these support tiers with the L1/L2/L3 maturity levels the EPAM AI SDLC ladder uses — same letters, different axis.)*

A note on *AIOps*. The term is sometimes confused with *"DevOps for AI."* It isn't. **AIOps** is an industry term for *AI applied to IT Operations* — anomaly detection, root-cause analysis, event correlation, predictive capacity, automated remediation. Some of those patterns appear later in this module, but the module is not *about* AIOps as a category. It is about running and supporting cloud-hosted applications at L3 using agents as a first-class tool. If your team uses a commercial AIOps platform (PagerDuty AIOps, BigPanda, Moogsoft), treat it as one of several agent surfaces — not as the framing of your job.

### 0.2 — Role description and core duties

The platform/ops specialist owns the cloud platform and the released app on it, end-to-end. In observable verbs:

- **Provisions** the substrate (compute, network, storage, identity, secrets) and the higher-level platforms on top (Kubernetes, CI/CD, the gateway, the observability stack).
- **Authors and reviews** Infrastructure-as-Code, pipeline definitions, dashboard configs, and runbooks — *increasingly via agents whose work the platform engineer specs, reviews, and gates*.
- **Operates** the platform: capacity, scaling, on-call response, incident command, postmortems, the burn-rate ladder.
- **Supports the released app** — handles incidents and requests across the L1–L3 tiers, runs hypercare after a launch, keeps the support knowledge base current, and feeds each incident back into an operational-improvement backlog.
- **Attributes and bounds cost** across teams, features, and request classes — cloud spend and AI spend alike, enforcing AI budgets.
- **Ships agents that do ops work** — autoscaling advisors, cost guardians, observability synthesisers, SLO advisors, incident-and-support commanders, patch+release agents — with kill-switches, audit trails, and falsifiable evals.

What this role does *not* own at L3: writing the application code, deciding whether an AI feature's *behaviour* is acceptable (Product and the building roles), threat-modelling the platform from a security perspective (the Security module), or owning the cost narrative for management (the Delivery & Project Management module). The platform produces the artefacts those downstream roles consume.

### 0.3 — Main processes

The recurring workflows this role runs:

- **Environment & platform setup** — provisioning clusters, namespaces, node pools, gateways; authoring Helm charts, K8s manifests, Terraform modules, Dockerfiles; reviewing the same when agents draft them.
- **Pipeline authoring and review** — GitHub Actions / GitLab CI workflow drafting, gate definition (test, security scan, bundle check), supply-chain controls.
- **Capacity & cost management** — sizing for steady-state and burst, attribution by team/feature/request class, soft/hard-limit enforcement — cloud cost on the bill and AI cost at the DIAL gateway.
- **Observability & incident response** — the three classical pillars (metrics, logs, traces); SLOs and burn-rate alerts; on-call rotation; runbook authoring; postmortems.
- **Post-release support** — incident and request management across the L1–L3 tiers, hypercare immediately after a launch, support handover from delivery to operations, and keeping user guides and support playbooks current.
- **Operational improvement** — turning each incident into a reliability-backlog item, identifying automation opportunities, and reporting service-management metrics.
- **Release & lifecycle** — build-artefact and config-bundle assembly, promotion gates, deprecation, rollback.
- **Agent platform operations** — running the platform's own AI agents (autoscaler, DIAL cost guardian, observability synthesiser, incident-and-support commander, patch+release) and the evals/guardrails that keep them safe.
- **Toil reduction** — every quarter, picking three repetitive operations and either eliminating them or wrapping them in a small skill/agent the team can invoke on demand.

### 0.4 — Role in SDLC

In the pre-AI SDLC, infrastructure & operations sat at the *end* of the pipeline — *deploy*, *run*, *page when broken*. The role received built artefacts from Engineering, deployment requests from Release Management, and incident escalations from QA or Support. It handed off SLO reports and post-incident reviews to Management.

In the AI-augmented SDLC, the role's surface area shifts in two directions. *Earlier* — because IaC, pipelines, and dashboards are now drafted by agents inside the same loop as application code, the platform team reviews and gates agent output continuously, not at deploy alone. *Later* — because the heaviest part of the job lives after release: incident and request handling across the support tiers, hypercare on a fresh launch, cost attribution, and the operational-improvement loop that turns each incident into a backlog item. Where the app embeds an AI feature, the platform also watches its cost and behaviour through the gateway — one more workload to govern, not a separate discipline.

### 0.5 — How the role changed with AI (general)

AI changed three things about platform/ops work simultaneously. **Agents now draft the artefacts.** Helm charts, Terraform modules, GitHub Actions workflows, runbooks, dashboards, postmortem skeletons — all are drafted by agents in PRs that look like any other change. **Agents now do the diagnosis.** In-cluster diagnostic agents (k8sgpt, HolmesGPT, vendor copilots like Datadog Bits AI SRE) can correlate alerts, summarise logs, and rank hypotheses faster than a human at 02:00. **Agents now run continuously inside the platform.** Autoscaling decisions, cost guardrails, log summarisation, conversational infrastructure ("talk to your infrastructure") — these are agent surfaces the platform team operates, not features the platform team consumes from elsewhere.

What disappeared: the assumption that *plausible-looking output is safe output*. What's amplified: the value of policy-as-code, fresh-session adversarial review, kill-switches, and audit trails. What's automated: the first three minutes of triage, the first draft of every runbook, the impact analysis on every IaC PR.

### 0.6 — What changed at L2 (AI-assistant)

At L2, the platform engineer still owns every artefact end-to-end; AI is a copilot. The agent drafts the Terraform, but the human reads every line, runs `terraform plan`, gates apply behind a code review. The agent suggests a `kubectl` next step during an incident, but the human decides whether to execute it. The agent summarises a postmortem, but the human signs the published version.

Concrete L2 tasks where AI assists:

- Drafting Helm charts, K8s manifests, Terraform modules, Dockerfiles from a brief.
- Reviewing IaC for misconfigurations and missing labels.
- Generating PromQL queries, Grafana dashboard JSON, alerting rules from a description.
- Summarising a long incident timeline into a postmortem first draft.
- Proposing the next `kubectl describe` / `kubectl logs` command during triage.
- Estimating per-month cost from an IaC diff.

What stays human at L2: every `terraform apply`, every gateway policy change, every SLO redefinition, every rollback decision, every alert that pages on-call.

### 0.7 — What changed at L3 (AI-native)

At L3, the work is restructured around agents. The platform engineer becomes the *agent specifier* and *agent reviewer* for the operations surface. The agents themselves do the routine work:

- An **autoscaling-decision agent** reads load signals (queue depth, CPU/memory, request latency, and — for an AI workload — token throughput), proposes scaling actions, and applies them within bounds the engineer set.
- A **DIAL cost-guardian agent** attributes AI spend per team and feature at the gateway, enforces soft/hard limits, and pages the budget owner before the invoice arrives.
- An **observability-synthesis agent** correlates metrics, logs, and traces across signals — and surfaces a regression quietly before it becomes an outage.
- An **SLO advisor agent** drafts SLI/SLO tables, burn-rate ladders, and alert rules from the service spec.
- An **incident-and-support commander agent** is the first responder: read-only, ranks hypotheses, drafts a runbook and an L1–L3 support note, hands off to a human when confidence drops below threshold.
- A **patch+release agent** reads release notes, greps call sites, drafts the migration PR, assembles the release bundle (build artefact + config + changelog), and writes the release note under a grounding contract.

The human role at L3 is to:

- **Specify** each agent — its system prompt, its tools, its inputs and outputs, its guardrails, its evals.
- **Review** what the agents draft. A rubber-stamp on agent output recreates every failure mode the platform exists to prevent.
- **Govern** the agent fleet — kill-switches, audit trails, scoped service accounts, fresh-session adversarial review, drift detection on the agents' own decisions.
- **Decide** the things the agents must not — what gets a hard rollback, when to declare an incident, when an SLO needs re-negotiating, when to deprecate a model in production.

The platform engineer at L3 ships *agents* as a primary deliverable, not Terraform alone.

---

## 2 — Materials and Links

See [800-materials-links.md](800-materials-links.md) — required materials, internal knowledge, external references, the reference cases, and the per-case role task menu.

---

## 4 — Carry-Forward

Two artefacts leave this module: the operations work (Wide pack + Deep agent specs) and the Ops role-agent.

### 4.1 — Cloud Operations & Support Pack (+ ops-agent specs)

- **Artefact name:** Cloud Operations & Support Pack (Wide), plus the six ops-agent specs (Deep).
- **Source:** the Wide series (`artefacts/800-wide/01-stack-map.md` → `06-readiness-brief.md` — a cloud stack/ownership map, a deployment manifest with a fresh-session audit, a CI/CD workflow with a supply-chain audit, an incident diagnosis with a drafted runbook, a monthly cloud + AI cost estimate, and a readiness-and-support readout) for all learners; extended by the Deep series into six ops-agent specs (autoscaler, DIAL cost-guardian, observability-synthesis, SLO-advisor, incident-and-support commander, patch-and-release, each with kill-switch and bounds) for specialists. Produced on the learner's chosen [Reference Case](../001-reference-cases.md) (their live engagement, else Case A or Case B), used consistently across every kata.
- **Consuming stage(s):**
  - **Security** — threat-models the Operations & Support Pack and the ops-agent specs; the pack's deployment manifest, CI controls, and gateway configuration feed the threat model and the audit trail.
  - **Delivery & Project Management** — the pack's cost estimate and readiness readout roll up into delivery dashboards and FinOps reporting; the maturity scorecard feeds the adoption plan.
  - **Final Assembly Line** — the ops-agent specs are how the multi-role agentic workflow runs in practice — the gateway, the monitors, and the agents that operate and support them.
- **Format:** A version-controlled directory: the Wide pack (`artefacts/800-wide/06-readiness-brief.md` and the `01`–`05` artefacts behind it) and the Deep ops-agent specs.

### 4.2 — Ops Role-Agent Spec

- **Artefact name:** Role-Agent Spec.
- **Source:** Final Kata K 8.3 (all learners; specialists add the depth-add sections).
- **Consuming stage(s):** **the downstream roles (Security, Delivery & Project Management)** load `.claude/skills/ops/` or `.claude/agents/ops.md` when no platform engineer is on the team — read in place for operational context, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the guardrails (human-owned decisions) inline.
- **Engine guide target:** `.ai-run/guides/quality-gates.md`, under header `## Runner/env configuration + ops bounds (from Module 800 — Infrastructure & Operations)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** none.

---

## 5 — Practical Application

In the next 48 hours:

**For non-specialists (Wide path):**
- Open the deployment manifest or pipeline for an app your team has shipped and run the readiness questions from this module — how does it deploy, who gets paged, what's the rollback, what's monitored? Where you can't answer, that's the next conversation to have.
- Estimate the app's monthly running cost — cloud resources plus any AI calls (the Kata 8.W.5 method) — then ask the platform team for the real number. The gap between your estimate and their answer is the finding.
- Score your team on the five EPAM maturity dimensions for operating software (the Kata in this series). Name the weakest dimension and one concrete move that would raise it.

**For specialists (Deep path):**
- Run one of your Deep kata agent specs against a real input from your project — a real PR, a real alert, a real cost-attribution gap. Save the trace.
- Pick one ops process your team repeats weekly that has no associated agent. Draft a one-page spec for it using the Final Kata template; commit it to `.claude/skills/` or `.claude/agents/` even as a stub.
- Audit your most-used async agent workflow for retry caps, fallback paths, and a kill-switch. If any are missing, fix this week.

---

## 6 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. Name three ops processes that move from human-execution to agent-execution at L3, and for each name the bound that keeps the agent safe (e.g., autoscaling agent → max-replica cap + cooldown ≥ pod-startup time).
2. The platform watches three classical signals — metrics, logs, traces. Name them, name two failure modes that a green uptime dashboard still misses, and name the one signal the DIAL gateway adds when the app calls an AI model.
3. The Final Kata produces a runnable Ops agent in your team's native format. Name the seven fields the agent spec requires, and the one field that must always live inline in the agent body, not bundled.

### Self-Reflection (comparison prompts against the L3 standard)

1. If an AI feature my team runs suddenly started costing 10× tomorrow, would my platform team know within an hour, a day, or a week? Name the DIAL dashboard, agent, or alert that would catch it — or the gap.
2. Pick one ops process my team repeats weekly. Compare what my team does today against the L3 picture from §0.7: which agent would I spec to take over the routine 80%? What guardrails would stop it from making the worst mistake on the remaining 20%?
3. Would the Final Kata Ops agent I shipped actually run on a teammate's machine? Hand the agent file to a colleague who didn't take the course; ask them to invoke it on one of our real PRs without further explanation. What broke?
