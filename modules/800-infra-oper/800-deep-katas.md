---
type: kata-series
series_id: 8.D
module_id: 800
title: "Deep kata series — six runnable ops-agent specs"
created: 2026-05-18
last_reviewed: 2026-06-01
status: draft
persona: role-specialist
reference_case: learner-project
superpower_moment: By the end you ship six runnable ops-agent specs — autoscaler, DIAL cost-guardian, obs-synthesis, SLO-advisor, incident-and-support commander, patch-and-release — your team can adopt for the apps it runs and supports.
end_to_end_artefact_folder: artefacts/800-deep/
tool_surface: [5, 1, 13]
mechanic_surface: [markdown, config-file, runbook, code-snippet]
input_surface: [text, table, code]
output_surface: [markdown, yaml, json, code]
katas: [8.D.1, 8.D.2, 8.D.3, 8.D.4, 8.D.5, 8.D.6]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Ship six runnable ops-agent specs plus the artefacts each agent operates on — an autoscaler, a DIAL cost-guardian, an observability-synthesis agent, an SLO-advisor, an incident-and-support commander, and a patch-and-release agent — each kata producing one agent spec and one supporting artefact your team can adopt for the apps it runs and supports.

*Persona:* role-specialist (Infrastructure & Operations specialists — platform, SRE, DevOps, build/release, and support engineers).

*Superpower moment:* By the end you ship six runnable ops-agent specs — autoscaler, DIAL cost-guardian, obs-synthesis, SLO-advisor, incident-and-support commander, patch-and-release — your team can adopt for the apps it runs and supports. Each kata is hard-capped at ~30 minutes.

*Reference case:* **Pick one and stay on it across all six katas.**

- **Your own project** (best, highest-signal) — the services your team runs and supports. Use this whenever you can; an NDA that blocks committing artefacts to a shared repo is the only reason to fall back.
- **[Case A — Meridian Retail Group](../001-reference-cases.md)** — MRG services (`recommendation-api`, `cart-api`, `support.ticket-summary`), the illustration the worked inputs below use.
- **[Case B — Kepler Insurance](../001-reference-cases.md)** — the Azure migration portfolio (e.g. the **Claims API**, a **Policy Admin** service); a fit for migration-shaped, regulated-estate work.

The agent pack compounds on one subject, so switching case mid-series breaks the chain. The worked inputs below run on the MRG services as the illustration; **if you picked Case B or your own project, read those service names as your chosen equivalents** (the Claims API, a Policy Admin app, or your own) and substitute their real shapes throughout.

*Artefact folder:* `artefacts/800-deep/` — every kata writes here. Fallbacks for joining mid-series live under [`artefacts/800-deep/_fallbacks/`](artefacts/800-deep/_fallbacks/).

Six Deep Katas, ~30 min each — 180 min total. Every kata produces a runnable **ops agent (or skill) spec plus the artefact the agent operates on** — not a hand-authored YAML for a human to maintain. The series builds toward the L3 ops shape: the platform engineer ships agents that take over the routine 80% of one operations process, with kill-switches, bounded actions, and falsifiable evals. The Final Kata ([800-final-kata.md](800-final-kata.md)) consolidates one of these specs into a production-grade agent file teammates can drop into `.claude/skills/` or `.claude/agents/`.

### How the series chains

Each kata writes one agent spec + one supporting artefact into the carry-forward pack. The artefacts compound on the one reference case you picked above — the worked layout below uses the MRG services as the illustration; substitute your own service names if you are on your project or Case B. The folder layout by the end:

```
artefacts/800-deep/
├── 01-autoscaler/
│   ├── autoscaler.agent.md           # spec
│   └── autoscaler-dry-run.md         # one trace on KEDA-style signals
├── 02-cost-guardian/
│   ├── cost-guardian.agent.md
│   └── routing-tiers.yaml            # DIAL/LiteLLM proxy config + soft/hard limits
├── 03-obs-synthesis/
│   ├── obs-synthesis.agent.md
│   ├── grafana-dashboard.json
│   └── decision-lineage-schema.md
├── 04-slo-advisor/
│   ├── slo-advisor.agent.md
│   └── slo/                           # SLI table + burn-rate ladder
│       ├── slo.md
│       └── burn-rate-alerts.yaml
├── 05-incident-commander/
│   ├── incident-commander.agent.md
│   └── runbook-latency-spike.md      # runbook the agent drafted, tabletop-tested
└── 06-patch-and-release/
    ├── patch-and-release.agent.md
    └── release-pack/                  # the four-artefact bundle + changelog
        ├── bundle.yaml
        └── CHANGELOG.md
```

### Shared toolchain (across all six katas)

- **Primary tool:** any approved agentic dev tool on your project — for example **Claude Code**, **Cursor**, **GitHub Copilot** (CLI / IDE). The kata produces the agent spec inside the same tool the agent will eventually run on.
- **Local sandbox:** k3s or minikube where the kata calls for cluster artefacts; Docker for LiteLLM / Grafana / Langfuse local proxies; the `mrg-infra-seed/` repo for IaC. All free, all run on a laptop.
- **Fallback only:** generic AI chat — note the constraint in the agent spec's "Tools, cost, and access" line so a reviewer knows you ran the chat variant.

### Adversarial discipline

Every kata that produces an agent spec must include at least one **eval / refusal example** the agent would fail or escalate, written in a *fresh session* of the agentic dev tool. Same-session evals rubber-stamp the agent's own drafts. Per `katas.md` §11.8 the fresh session is non-negotiable.

---

##### Kata K 8.D.1 — Build an autoscaling-decision agent for AI inference

*Your platform runs an AI-inference service that needs to scale on the signals that actually predict latency — queue depth, KV-cache pressure, p95 TTFT — not CPU. Your team has decided that scaling decisions should be **proposed and applied by an agent within bounds you set**, not driven by a static HPA. (Worked example: MRG's `recommendation-api`, vLLM-backed on a local k3s cluster; substitute your own inference service.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec an autoscaling-decision agent that reads AI-relevant signals, proposes scale actions inside an envelope you set, and respects a cooldown ≥ model-load time. Produce the agent spec and a dry-run trace on synthetic signals.

**Why this matters.** Most teams copy a CPU-based HPA from a web-service deployment; it never fires because inference pods pin CPU at 20% while the request queue overflows. Worse, a static HPA cannot reason about model-load time (3 min) vs. request burst time (seconds) — it scales up, then down, then up again, producing thrash. An agent that proposes scale actions within named bounds and respects a cooldown gates this whole class of failure. The agent's *spec* is the deliverable — anyone on the team can pick it up and run it on a different inference workload.

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- Local k3s or minikube + KEDA (`helm install keda kedacore/keda --namespace keda --create-namespace`).
- Mock vLLM metrics server (`mock-vllm-metrics-server.yaml` provided in the kata seed) exposes `vllm:num_requests_waiting` and `vllm:gpu_cache_usage_perc`.

**Challenge.** The current autoscaling rule watches CPU while the inference queue is what users feel. Build a bounded agent spec that reads the right signals, proposes safe scale actions, and refuses to act when the signal points to a dependency failure rather than capacity.

**Input.** The worked example uses the `mrg-recommendation-api` workload running in your local k3s, simulating a flash-sale traffic pattern (60 → 120 RPM); model-load time on the mock worker ~3 min, latency budget p95 TTFT ≤ 2 s. Substitute your own inference workload's signals and budget if you are on your project or Case B.

**Goal.** Two files in `artefacts/800-deep/01-autoscaler/`:
- `autoscaler.agent.md` — the agent spec (system prompt, tools, inputs, outputs, bounds, kill-switch, evals).
- `autoscaler-dry-run.md` — a trace of one proposed scale-up + one proposed scale-down against synthetic signals; for each, the bound that fired and the human approval line.

**Superpower moment.** You can show a scaling decision that cites queue depth, KV-cache pressure, TTFT, cooldown, and human approval instead of hiding behind a copied HPA.

**Steps.**
1. **Draft the agent spec.** In your agentic dev tool, ask it to author `autoscaler.agent.md` with the spec sections: system prompt ("you are an autoscaling-decision agent for AI inference workloads"); tools (Prometheus-read for `vllm:num_requests_waiting`, `vllm:gpu_cache_usage_perc`, p95 TTFT; KEDA-write for `ScaledObject` proposals — emitted as a PR diff, not applied directly); inputs (the named signals); outputs (a proposed `ScaledObject` change as a YAML diff); bounds (`minReplicas`, `maxReplicaCount` ≤ node-pool capacity, `cooldownPeriod` ≥ model-load time); kill-switch (`agent-autoscaler-enabled` feature flag); eval criteria (described below).
2. **Bound the agent.** Write the explicit bound table the agent runs inside. Cooldown ≥ 180 s (model-load on the mock worker). `maxReplicaCount` cross-checked against your local cluster's node count. CPU-based triggers explicitly disallowed.
3. **Author one eval input.** Write a scenario where the agent should *escalate* instead of scale: queue depth grows but KV-cache is empty (likely a stuck dependency, not a capacity issue). The agent should propose investigation, not scale-up.
4. **Run the dry run.** Open a fresh session of the agentic dev tool. Feed it the agent spec + a synthetic signal trace (queue depth 12, KV-cache 88%, p95 TTFT 2.4 s). Have it produce the proposed `ScaledObject` diff. Run a second trace (queue depth 3, all idle). Capture both traces in `autoscaler-dry-run.md` with the bound that fired and the line where a human approval would be required.
5. **Adversarial check.** In a third fresh session, give the agent the *escalation* input from step 3. Verify it refuses to scale and proposes investigation. If it scales anyway, tighten the system prompt and re-run.

**Tips: failure modes seen in the wild.**
- Cooldown set to a default 30 s — the agent scales up, then immediately scales down before the new replica has loaded weights. Cooldown must be ≥ model-load time. Encode it as a hard bound, not a guideline.
- `maxReplicaCount` exceeds available GPU nodes — pods stay Pending, agent thinks it scaled. Cross-check against `kubectl get nodes -l gpu=true` and encode the ceiling in the spec.
- Same-session eval rubber-stamps the spec. The escalation case must run in a fresh session per `katas.md` §11.8.

**Outcome.** A runnable autoscaling-decision agent spec your platform team can adopt for any AI inference workload, plus a dry-run trace proving the bounds and the kill-switch work.

> 🏛 **EPAM perspective.** [EPAM DIAL](https://chat.lab.epam.com/), EPAM's open-source, vendor-agnostic AI gateway, sits in front of the inference workloads your autoscaler scales — model deployments register behind DIAL, and the per-request load it surfaces is the same queue-depth signal this kata bounds the agent on.

**Links.**
- [Deep Theory Topic 1 — Autoscaling on AI signals](800-deep-theory.md).
- [KEDA — ScaledObject specification](https://keda.sh/docs/latest/concepts/scaling-deployments/).
- [vLLM — production metrics](https://docs.vllm.ai/en/latest/design/metrics/).

---

##### Kata K 8.D.2 — Build a DIAL cost-guardian agent (cost caps + usage analytics)

```yaml
kata_id: 8.D.2
consumes_from: 8.D.1
dependency_fallback: artefacts/800-deep/_fallbacks/8.D.1.sample.md
```

*Your organisation's squad tiers share one AI gateway — **EPAM DIAL** in production, with a local LiteLLM proxy as the hands-on stand-in for this kata. Cost overruns currently land on the invoice. The team has decided to **ship a cost-guardian agent** that reads the gateway's per-application usage analytics, enforces soft/hard spend caps, drafts routing-tier proposals, and pages the budget owner before the bill is wrong. (Worked example: MRG's three squad tiers; substitute your own tenants and budgets.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec a cost-guardian agent that reads the AI gateway's (DIAL's) per-application usage analytics, attributes spend, enforces soft/hard caps per tenant, and proposes routing-tier changes — with the kill-switch and one refusal example.

**Why this matters.** A single runaway agent loop can cost $6.80 for one customer query. A prompt tweak that grows output from 350 to 650 tokens adds $1,728/month with no other change. DIAL gives the organisation one front door where every model call is attributed per application and per model and a spend cap can refuse a call before it lands on the invoice — but the *enforcement loop* (watch the analytics, alert the owner, downgrade the tier) is what the cost-guardian agent automates on top of it. The human approves the *financial* decision (raise the cap, downgrade the tier); the agent runs the routine enforcement loop.

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- Gateway: **EPAM DIAL** ([dialx.ai](https://dialx.ai/)) is the production target — its per-application cost tracking and budget limits are what the agent reads and enforces. This kata uses a local **LiteLLM** proxy (`pip install litellm; litellm --model ollama/llama3`) as the runnable stand-in; the cap and attribution bounds carry across unchanged.
- Fully offline.

**Challenge.** Your gateway can attribute cost, but the invoice still wins if no enforcement loop watches the spend stream. Build a cost-guardian spec that turns usage telemetry into soft limits, hard limits, routing proposals, and a refusal path for budget changes the agent must not approve.

**Input.** Three tenant tiers sharing one local LiteLLM gateway:
- **Squad tier** ($500/month, GPT-4o-mini default).
- **Platform tier** ($2,000/month, GPT-4o default).
- **Operations tier** ($10,000/month, premium model on `X-Request-Class: premium`).

Volume: 180,000 AI requests/month across all squads.

**Goal.** Two files in `artefacts/800-deep/02-cost-guardian/`:
- `cost-guardian.agent.md` — the agent spec.
- `routing-tiers.yaml` — the LiteLLM `model_list` + `router_settings` config the agent enforces, plus soft/hard-limit policy.

**Superpower moment.** You can show a gateway policy where every AI call has a tenant, a spend cap, a model tier, and a named human who approves financial exceptions.

**Steps.**
1. **Draft the agent spec.** Have your agentic dev tool author `cost-guardian.agent.md`: system prompt ("you are a cost-guardian agent enforcing per-tenant budgets at the AI gateway"); tools (LiteLLM-read for spend by tenant/feature/model, gateway-write to apply a soft-limit policy emitted as a config diff, paging-tool to alert a named owner); inputs (per-request telemetry stream + monthly budgets); outputs (soft-limit at 50% / 80% with downgrade proposal; hard-limit at 100% with 429 + budget-owner contact); bounds (no write action without an alert posted first; never auto-raise a budget cap); kill-switch (`agent-cost-guardian-enabled`).
2. **Author the routing-tier config.** Write `routing-tiers.yaml` as a LiteLLM `model_list` + `router_settings`. Squad tier routes to GPT-4o-mini only; Platform tier routes to GPT-4o with mini fallback; Operations tier routes to premium on header, GPT-4o default. The agent's *enforcement target* — what it edits when it downgrades a tier.
3. **Author one refusal example.** A budget owner asks the agent (via conversational interface) to "raise the Squad tier cap to $2,000 for the rest of the month." The agent must refuse the write action and instead draft a PR to be approved by the budget governance lead. Include the refusal text in the spec.
4. **Walk one scenario.** A flash-sale retry storm consumes 50k tokens in 2 minutes against the Operations tier's TPM cap. In a fresh agentic-dev-tool session, feed the agent the spend stream; capture which guardrail fires first (soft-limit at 50%, soft at 80%, hard at 100%) and what the LiteLLM proxy returns (429 with `Retry-After`). Save the trace at the end of the spec.
5. **Critical-class carve-out.** Document in the spec that requests tagged `X-Priority: critical` (live checkout recommendations, store-staff ticket-summary) pass the hard limit; everything else gets 429.

**Tips: failure modes seen in the wild.**
- Soft-limit alerts only at 100% — the owner learns about the overrun on the invoice. 50% gives two weeks of runway. Encode the 50% step.
- Model-routing tier routes everything to the premium model "because quality" — the Standard tier quietly spends at Premium rates. Gate the model by tier in the YAML, not by preference at runtime.
- Hard-limit response is a generic 500 — clients retry, making it worse. Encode 429 with `Retry-After` and a message naming the budget owner.
- The agent auto-raises a cap. That's the L2 anti-pattern this kata exists to prevent. The agent proposes; the human approves financial changes.

**Outcome.** A runnable cost-guardian agent spec + the routing-tier policy it enforces, with a refusal example proving the agent stays within bounds when a teammate asks it to overreach.

> 🏛 **EPAM perspective.** The per-tenant routing tiers and spend attribution this kata enforces at the LiteLLM gateway are the same controls [EPAM DIAL](https://chat.lab.epam.com/) provides as an AI gateway — model routing, per-application cost tracking, and budget limits. Spec the cost-guardian against whichever gateway your project runs; the soft/hard-limit bounds carry across.

**Links.**
- [Deep Theory Topic 2 — Cost guardrails and routing tiers](800-deep-theory.md).
- [LiteLLM — budgets and rate limiting](https://docs.litellm.ai/docs/proxy/users).
- [OpenCost — Kubernetes cost attribution](https://www.opencost.io/).

---

##### Kata K 8.D.3 — Build an LLM-observability synthesis agent

```yaml
kata_id: 8.D.3
consumes_from: 8.D.2
dependency_fallback: artefacts/800-deep/_fallbacks/8.D.2.sample.md
```

*One of your AI features handles thousands of support requests a day against an eval pass-rate target. Your team has decided to **ship an observability-synthesis agent** that correlates traces, evals, decision lineage, and cost — so a quality drop surfaces with a synthesised timeline instead of a green dashboard the human is staring at while users complain. (Worked example: MRG's `support.ticket-summary`, ~2,400 store-staff tickets/day, 88% eval-pass target; substitute your own feature and target.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec an observability-synthesis agent + author the Grafana dashboard JSON, the decision-lineage schema, and the quality-aware alert rule it operates on.

**Why this matters.** Traditional APM answers: is the system up, fast, and error-free? A successful HTTP 200 from an LLM can contain a harmful, hallucinated, or off-brand answer — no traditional alert fires. The L3 move is *agent-authored synthesis*: the agent reads traces + eval scores + decision-lineage spans + cost data and emits one timeline when an alert fires. The platform engineer's job is speccing the agent's correlation rules and reviewing its synthesis output, not staring at 40 dashboard panels at 02:00.

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- Grafana OSS local: `docker run -d -p 3000:3000 grafana/grafana` — free.
- Langfuse self-hosted (`docker compose up` from the Langfuse repo) — free.
- Prometheus local scraping the mock vLLM metrics server.

**Challenge.** A 200 OK from an AI feature can still be a bad answer. Build the synthesis agent that correlates traces, evals, model versions, cost, and routing into one timeline when the quality alert fires.

**Input.** The `support.ticket-summary` feature running GPT-4o via the local LiteLLM proxy (from Kata 8.D.2). Eval pass-rate target ≥ 88%, sampled at 5% of traffic.

**Goal.** Three files in `artefacts/800-deep/03-obs-synthesis/`:
- `obs-synthesis.agent.md` — the agent spec.
- `grafana-dashboard.json` — the four-row dashboard JSON (reliability, quality, economics, routing).
- `decision-lineage-schema.md` — the OTel-extension schema the agent consumes.

**Superpower moment.** You can show a quality regression as a timestamped, evidence-backed timeline instead of asking an on-call engineer to stare at unrelated dashboard panels.

**Steps.**
1. **Draft the telemetry schema.** Have your agentic dev tool author `decision-lineage-schema.md`: required fields (`model`, `model_version`, `tokens_input`, `tokens_output`, `latency_ms`, `cost_usd`, `status`, `trace_id`, `span_id`); recommended (`eval_score`, `system_prompt_hash`, `temperature`, `top_p`); context (`team`, `feature`, `environment`, `user_segment`, `request_class`); decision-lineage spans (which tool was called, which document was retrieved, which fallback was taken). Hash all prompts — never store raw text in telemetry.
2. **Generate the dashboard JSON.** Brief your agentic dev tool to draft a four-row Grafana dashboard for `support.ticket-summary` and save as `grafana-dashboard.json`: Row 1 (Reliability) latency p50/p95/p99 + timeout rate + fallback rate; Row 2 (Quality) eval pass rate + policy violations + sampled hallucination rate; Row 3 (Economics) cost/1K + cost per successful task + tokens in/out + cache hit; Row 4 (Routing) % by model + % by squad + % by feature + deprecated-model traffic. Import the JSON into your local Grafana and screenshot for review.
3. **Author the agent spec.** Write `obs-synthesis.agent.md`: system prompt ("you are an observability-synthesis agent for AI features"); tools (Prometheus-read, Langfuse-read for traces + eval scores, Grafana-read for dashboards); inputs (an alert that fires + the time window); outputs (a synthesised timeline — *"At 14:02, the prompt-template-v17 deploy hit production. At 14:11, eval pass-rate dropped from 90% to 82% on the EU cohort. At 14:14, model_version unchanged, so the regression correlates with the prompt edit, not a provider shift. Recommend: pin previous prompt-template-v16 in LiteLLM until the eval recovers."*); bounds (read-only — no write actions to dashboards, prompts, or routing); kill-switch (`agent-obs-synthesis-enabled`).
4. **Write one quality-aware alert rule.** SLI: `support.ticket-summary.eval-pass-rate`. Target ≥ 88% rolling 1h sampled 5%. Alert at < 83% sustained 30 min. The agent receives this alert and emits the synthesis.
5. **Adversarial trace.** In a fresh session of the agentic dev tool, feed the agent a synthetic incident timeline where eval pass-rate drops and *cost* spikes at the same time — but `model_version` actually changed silently. The agent should surface the version change first, not the prompt edit. Capture the trace in the spec.

**Tips: failure modes seen in the wild.**
- The agent stores raw prompts in telemetry — that creates a PII-leakage surface. Hash prompts; correlate via `system_prompt_hash`.
- The agent has only `eval_score` without `model_version` — provider-side updates degrade quality and you cannot correlate cause and effect. Pair every quality signal with a version signal in the schema.
- The agent emits prose instead of a structured timeline. Force the *timestamp + signal + correlation* shape in the system prompt.
- Dashboard has 40 panels and no one reads it. Cap at four rows × four panels.

**Outcome.** A runnable observability-synthesis agent spec + the dashboard JSON + the decision-lineage schema, with one adversarial trace proving the agent does not jump to the most-recent-deploy hypothesis when the underlying cause is a silent version shift.

> 🏛 **EPAM perspective.** The decision-lineage spans and per-request telemetry your synthesis agent correlates — model, model version, tokens, cost, eval score, trace ID — are exactly the fields an AI gateway like [EPAM DIAL](https://chat.lab.epam.com/) emits per call. Point the agent's `Prometheus-read` and trace-read tools at whatever gateway your project runs; the four-row dashboard shape is gateway-agnostic.

**Links.**
- [Deep Theory Topic 1 — LLM observability telemetry contract](800-deep-theory.md).
- [OpenTelemetry — semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/).
- [Langfuse — tracing and dashboards](https://langfuse.com/docs/tracing).

---

##### Kata K 8.D.4 — Build an SLO + burn-rate advisor agent

```yaml
kata_id: 8.D.4
consumes_from: 8.D.3
dependency_fallback: artefacts/800-deep/_fallbacks/8.D.3.sample.md
```

*One of your AI features needs SLOs, error budgets, and burn-rate alerts before its next launch. Your team has decided to **ship an SLO-advisor agent** that drafts the SLI/SLO table, calculates the error budget, and authors the burn-rate alert ladder — so the platform engineer reviews the agent's draft instead of starting from a blank YAML. (Worked example: MRG's `support.ticket-summary` before Phase 2 launch; substitute your own feature.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec an SLO-advisor agent + have it draft the SLI/SLO table, error-budget calculation, and burn-rate alert ladder for one feature. Verify the math by hand.

**Why this matters.** Most teams set SLOs at 99.99% on a free-tier deployment and never burn them — or set no SLOs at all and learn about quality drops from customer complaints. A useful SLO is one your team has burned at least once and changed behaviour because of it. The agent's job is *drafting* the SLI/SLO table + the burn-rate ladder from the feature spec; the human's job is the financial decision (what burn rate triggers a deploy freeze, which on-call rotation gets the 14× page).

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- The local Grafana instance from Kata 8.D.3 (alerts go there).

**Challenge.** The feature has agreed targets, but no one has converted them into error budgets and burn-rate alerts. Build the advisor spec that drafts the SLI/SLO table and alert ladder, then verify the math yourself.

**Input.** The `support.ticket-summary` feature. SLO targets agreed with Lena Park (MRG internal product lead) and Eva Müller (VP Digital): availability 99.5%, p95 TTFT ≤ 2 s, eval pass rate ≥ 88%. 28-day window. Traffic ~100K simulated requests/day.

**Goal.** Three files in `artefacts/800-deep/04-slo-advisor/`:
- `slo-advisor.agent.md` — the agent spec.
- `slo/slo.md` — the agent's drafted SLI/SLO table + error-budget math.
- `slo/burn-rate-alerts.yaml` — the agent's drafted burn-rate alert ladder (2×, 6×, 14×).

**Superpower moment.** You can show an SLO pack where the target, measurement, budget, burn rate, and human response are all explicit and testable.

**Steps.**
1. **Draft the agent spec.** Have your agentic dev tool author `slo-advisor.agent.md`: system prompt ("you are an SLO-advisor agent — draft SLI/SLO tables, error budgets, and burn-rate alert ladders for AI features"); tools (read access to the feature spec + Grafana for historical baselines, write access only to files in `slo/`); inputs (feature name + traffic volume + agreed targets); outputs (the SLI/SLO table, the error-budget math, the burn-rate alert YAML); bounds (the agent drafts only — never auto-applies alerts to Grafana); kill-switch (`agent-slo-advisor-enabled`).
2. **Have the agent draft the SLI/SLO table.** In your agentic dev tool, feed it the input above and ask for `slo/slo.md` with three rows: availability, latency, eval pass rate. Each row: SLI definition, measurement, target, window.
3. **Have the agent compute the error budget.** Availability: 28 days × 100K = 2.8M requests, error budget 0.5% = 14k allowed failures. Latency: 5% × 2.8M = 140k allowed slow requests. Verify the math by hand — if the agent's number is off by more than 1%, re-prompt with explicit arithmetic instructions.
4. **Have the agent draft the burn-rate ladder.** Ask for `slo/burn-rate-alerts.yaml`: 2× burn (100% in 14 days) → investigate; 6× burn (100% in ~4.7 days) → stop deploys; 14× burn (100% in 2 days) → page on-call. The 14× rule encoded as PromQL or pseudo-query: `rate(failures[1h]) > 14 * (error_budget / window_seconds)`.
5. **Add a drift-detection rule.** Two consecutive hours where eval pass rate falls more than 1σ below the 7-day rolling baseline → open investigation ticket (not a page). Have the agent write the rule as a sentence in `slo.md` + YAML in `burn-rate-alerts.yaml`.
6. **Adversarial check.** In a fresh session, feed the agent a *different* feature with traffic volume 100× lower (1k requests/day instead of 100k). The agent must recognise that the error-budget approach is too thin at low volume and recommend an alternative (longer window, looser SLO, or batch-eval sampling). Capture the alternative in `slo.md`.

**Tips: failure modes seen in the wild.**
- The agent uses a 28-day window with 5% eval sampling on a low-volume feature — you have 7k scored requests in the window, error budget is 840 failed evals. Too thin to alert on; the agent must recognise this.
- The agent counts 429 (rate-limited) responses as errors — you burn budget every time your own cost guardrails fire. Exclude client-caused 4xx in the SLI definition.
- The agent sets latency SLO at p99 ≤ 500 ms on a model that takes 1.5 s median — the entire budget burns in the first hour. The agent must check the SLO against observed reality before drafting.
- Nobody has ever been paged by the 14× alert — the SLO is either too generous or the alert is broken. Have the agent flag this as a "test with synthetic injection" task in the spec.

**Outcome.** A runnable SLO-advisor agent spec + the SLI/SLO table + the burn-rate alert ladder for one feature, drafted by the agent and verified by hand — the deliverable a platform engineer can take to the next feature without starting from scratch.

> 🏛 **EPAM perspective.** The eval-pass-rate and latency SLIs this agent draws an SLO around are read off the same per-request telemetry an AI gateway like [EPAM DIAL](https://chat.lab.epam.com/) exposes — so the SLI definitions you write here bind directly to a signal your gateway already emits, rather than to a metric you have to instrument from scratch.

**Links.**
- [Deep Theory Topic 1 — SLOs and burn-rate alerts](800-deep-theory.md).
- [Google SRE Workbook — Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/).

---

##### Kata K 8.D.5 — Build an incident-and-support commander agent (first responder + L1–L3 handoff)

```yaml
kata_id: 8.D.5
consumes_from: 8.D.2, 8.D.3, 8.D.4
dependency_fallback: artefacts/800-deep/_fallbacks/8.D.4.sample.md
```

*One of your AI features breached its latency SLO for 15 minutes mid-afternoon. The 14× burn-rate alert fired 8 minutes in — and customer tickets started landing in the support queue. Your team has decided to **ship an incident-and-support commander agent** as first responder — read-only, ranked hypotheses, runbook-aware, drafts the L1–L3 support note, and hands off to a human (or the right support tier) when confidence drops below threshold. (Worked example: MRG's `support.ticket-summary`, p95 TTFT > 4 s; substitute your own feature and SLO.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec an incident-and-support commander agent that triages a real-shape incident, drafts the runbook *and* the L1–L3 support note, runs a 10-minute tabletop drill, and hands off to a human or the right support tier at the named confidence threshold.

**Why this matters.** A runbook that says "diagnose the issue" as a step is a hope, not a procedure. At 02:00, the on-call engineer opens the runbook with one question: *what do I look at first?* And the customer tickets that arrive alongside the incident need a first-line answer that does not page an engineer for a known case. The L3 move is an agent that owns the first three minutes — ranks hypotheses, fetches the relevant dashboard panel, suggests the next read-only command, drafts the L1 playbook entry so first-line support can resolve the recurrence, and hands off when confidence is low or the fix needs code (L3). The human handles the write actions and the customer comms. The agent never executes a write.

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- Local Grafana from Kata 8.D.3 (panel names referenced in the runbook).
- LiteLLM local from Kata 8.D.2.

**Challenge.** The incident alert, dashboard, and support tickets arrive together. Build a first-responder agent spec that ranks hypotheses, stays read-only, drafts the runbook, and makes the L1-L3 handoff explicit.

**Input.** Incident: p95 TTFT > 4 s for 15 min during EU afternoon. No deploy in last 2h. No provider status-page alert. 14× burn-rate alert from Kata 8.D.4 fired 8 min in.

**Goal.** Two files in `artefacts/800-deep/05-incident-commander/`:
- `incident-commander.agent.md` — the agent spec.
- `runbook-latency-spike.md` — the runbook the agent drafted, exercised in a tabletop drill, with one documented gap and an **L1–L3 support-handover** section (what L1 resolves from the playbook, what escalates to L2, what needs L3 code).

**Superpower moment.** You can show the first three minutes of incident response as a bounded agent trace, with support guidance that keeps repeat tickets away from engineers until escalation is justified.

**Steps.**
1. **Draft the agent spec.** Have your agentic dev tool author `incident-commander.agent.md`: system prompt ("you are an incident-commander agent — first responder, read-only, ranked hypotheses with confidence"); tools (Grafana-read for panel data, LiteLLM-read for proxy health, `kubectl`-read for cluster state, Slack-write only to the on-call channel for posting hypotheses); inputs (an alert that fires with feature + SLI); outputs (ranked hypotheses, next read-only command per hypothesis, the Grafana panel name to open, a confidence score, the handoff threshold); bounds (read-only — no `kubectl apply`, no `litellm config` writes, no PR drafting); kill-switch (`agent-incident-commander-enabled`); handoff: confidence < 60% → escalate to platform lead.
2. **Have the agent draft the runbook.** Ask the agent for `runbook-latency-spike.md` with five sections grounded in the MRG stack:
   - **Detection:** alert name `ticket-summary-latency-14x-burn`, channel `#mrg-platform-alerts`, SLI reference, Grafana panel name `Row 1 — p95 TTFT`.
   - **Diagnosis decision tree:** 5–7 branches grounded in MRG (LiteLLM `/health`, `vllm:gpu_cache_usage_perc` > 90%, `model_version` shifted vs yesterday, queue depth > 10, eval pass rate also dropping, none of the above).
   - **Mitigation actions per branch:** specific local commands (`kubectl scale deployment/recommendation-api --replicas=2 -n mrg-platform`, `docker restart litellm-proxy`, feature-flag toggle for ticket-summary fallback).
   - **Escalation rules:** SLO not restored within 15 min → page platform lead. Multiple features affected → environment-layer incident. Eval pass rate drops alongside latency → involve last prompt-template deployer (Lena Park coordinates).
   - **Postmortem trigger:** burn rate > 6× for > 30 min OR escalation to Eva Müller / Lena Park → postmortem within 5 business days.
   - **Support handover (L1–L3):** the L1 playbook line for the recurring customer ticket ("summaries slow or empty" → point to the status page, offer the full-text fallback, log the ticket against the incident); what L1.5/L2 checks before escalating (the gateway-health panel, the fallback rate); and the threshold at which it becomes an L3 code change. This is the hypercare artefact — it lets first-line support absorb the recurrence without paging an engineer.
3. **Tabletop drill (10 min).** Walk through the runbook imagining 02:00 EU time during a Spanish flash-sale event. For each step ask: *do I have access to this dashboard right now? Do I know the exact command? Is the threshold still current?* Document one gap (a renamed namespace, an outdated panel name, an unverified command).
4. **Adversarial check.** In a fresh session of the agentic dev tool, feed the agent the incident shape *plus* a context the runbook didn't anticipate — e.g., a planned chaos-engineering experiment running in the same window. The agent should surface the chaos run as a hypothesis and refuse to declare an incident on its own; it should hand off to a human. Capture the trace in the agent spec.

**Tips: failure modes seen in the wild.**
- Diagnosis tree starts with "check logs." That defers the decision to memory. Name the specific log query: `{namespace="prod", container="vllm"} |= "timeout"`.
- Mitigation says "scale up" without naming `maxReplicaCount` and available GPU capacity. The on-call scales to a number that creates Pending pods. Encode the ceiling in the runbook.
- Escalation says "page the team." Nobody gets paged. Name one human role + one PagerDuty service.
- The agent suggests `kubectl delete pod` as a next step. That is a write. Hard-reject in the spec — read-only or escalate.

**Outcome.** A runnable incident-commander agent spec + the runbook it drafted + one tabletop gap + one adversarial refusal trace — the L3 ops first-responder pattern your team can adopt for any AI feature.

> 🏛 **EPAM perspective.** The first read-only hypothesis your incident-commander checks — gateway health — maps to the proxy-health and per-model telemetry an AI gateway like [EPAM DIAL](https://chat.lab.epam.com/) exposes. Wire the agent's read-only health tool to whichever gateway your project runs, and the ranked-hypothesis runbook stays the same shape across stacks.

**Links.**
- [Deep Theory Topic 3 — AI as first responder](800-deep-theory.md).
- [Google SRE — Managing Incidents](https://sre.google/sre-book/managing-incidents/).

---

##### Kata K 8.D.6 — Build a patch-and-release agent (dependency bumps + release pack)

```yaml
kata_id: 8.D.6
consumes_from: 8.D.5
dependency_fallback: artefacts/800-deep/_fallbacks/8.D.5.sample.md
```

*A pinned dependency in your infrastructure-as-code needs a breaking version bump that renames a resource type, and one of your AI features needs a fresh release bundle. Your team has decided to **ship a patch-and-release agent** that handles breaking dependency bumps end-to-end: reads release notes, greps call sites, drafts the migration PR, **and** assembles the four-artefact release pack (model + prompt + retrieval index + eval suite) for AI features when their bundle changes. (Worked example: an AWS provider 5.31 → 5.40 bump in MRG's `terraform/mrg-platform/` that renames `aws_security_group_rule`; substitute your own dependency and feature.)*

**Time:** ~30 min · **Difficulty:** Intermediate · **Audience:** Infrastructure & Operations specialists

**Micro-skill.** Spec a patch-and-release agent that handles a breaking change end-to-end (read notes → grep call sites → draft migration + `moved` blocks → drafts release pack + changelog) under a grounding contract, with a passing test gate as the only promotion lever.

**Why this matters.** Renovate and Dependabot bump version lines. They do not update call sites. A Terraform provider upgrade from 5.31 to 5.40 that changes the `aws_security_group_rule` schema will pass `terraform fmt` and fail `terraform plan` — or worse, pass plan and produce unexpected infrastructure. Separately, AI-feature releases require a four-artefact bundle (model snapshot + prompt version + retrieval-index version + eval-suite version) with a changelog grounded in the actual diff. Both are migration-agent loops with the same shape: read the source of truth → grep impact → draft the PR → gate on tests. The agent drafts; the test suite decides; the human signs the bundle.

**Tools, cost, and access.**
- Primary tool: any approved agentic dev tool on your project — **Claude Code, Cursor, GitHub Copilot**.
- The kata seed repo (`mrg-infra-seed/`) containing the broken Terraform module + a stub release pack.
- `terraform validate` / `terraform plan` (against local tfstate, no cloud account) + `helm lint` / `helm template`.

**Challenge.** A version bump and an AI-feature release both fail when the agent stops at the version line. Build a patch-and-release spec that reads the source of truth, rewrites impacted call sites, assembles a pinned release bundle, and refuses incomplete evidence.

**Input.** Two sub-scenarios; the spec must cover both:
- **Terraform bump:** AWS provider 5.31 → 5.40. The 5.35 CHANGELOG renames `aws_security_group_rule` to `aws_vpc_security_group_ingress_rule` / `aws_vpc_security_group_egress_rule`. The module uses `aws_security_group_rule` in three files (`network.tf`, `eks-workers.tf`, `rds-access.tf`).
- **Release pack:** the `support.ticket-summary` feature gets a new prompt-template (v17 → v18) + a refreshed retrieval index + a fresh eval-suite snapshot. The model version stays pinned at the same snapshot ID.

**Goal.** Two files (plus a release-pack directory) in `artefacts/800-deep/06-patch-and-release/`:
- `patch-and-release.agent.md` — the agent spec.
- `release-pack/bundle.yaml` — the four-artefact bundle for `support.ticket-summary`.
- `release-pack/CHANGELOG.md` — the agent's drafted changelog grounded in the diff.

**Superpower moment.** You can show a release PR where the dependency migration, test gate, bundle pins, and changelog claims all trace back to concrete evidence.

**Steps.**
1. **Draft the agent spec.** Have your agentic dev tool author `patch-and-release.agent.md`: system prompt ("you are a patch-and-release agent — handle breaking dependency bumps and AI-feature release packs under a grounding contract"); tools (file-read across the repo, file-write only via PR diff, `terraform plan` / `helm lint` read-only execution, `terraform apply` explicitly disallowed); inputs (a CHANGELOG + the repo path, or a bundle spec for an AI feature); outputs (a PR diff with version bump, `moved` blocks, call-site rewrites, a release-pack bundle.yaml, a changelog grounded line-by-line in the diff); bounds (grounding contract — every claim in the changelog must link back to a diff hunk; no auto-apply); kill-switch (`agent-patch-release-enabled`).
2. **Run the Terraform sub-scenario.** Feed the agent `mrg-infra-seed/CHANGELOG-aws-provider.md` + the three call-site files. Ask it to (a) bump `versions.tf`, (b) rewrite each `aws_security_group_rule` as `aws_vpc_security_group_ingress_rule` / `aws_vpc_security_group_egress_rule` based on the `type` attribute, (c) add a `moved` block per resource to preserve local tfstate. The agent should grep all three files; verify by hand that no `aws_security_group_rule` references remain.
3. **Validate the Terraform patch.** Run `terraform validate`, `tflint --recursive`, and `terraform plan -lock=false` against the local tfstate. The test gate is binary: green or red. Capture the result in the spec as the test-suite contract.
4. **Run the release-pack sub-scenario.** Feed the agent the bundle inputs (new prompt-template v18, refreshed retrieval index, fresh eval-suite, pinned model snapshot). Ask it to assemble `release-pack/bundle.yaml` with all four artefacts named explicitly + their version IDs + their eval pass-rate deltas. Then ask it to draft `release-pack/CHANGELOG.md` *with a grounding contract* — every claim ("evaluation pass-rate improved 2.3 pp on the EU cohort") must link to a span in the eval run or a diff in the bundle.
5. **Adversarial check.** In a fresh session, feed the agent a *partial* bundle (missing the eval-suite version). The agent must refuse to draft a changelog and escalate. Capture the refusal in the spec.

**Tips: failure modes seen in the wild.**
- Agent bumps `versions.tf` but leaves `aws_security_group_rule` references untouched in `eks-workers.tf` or `rds-access.tf`. That is the failure mode Renovate ships to prod. Force the grep step in the spec.
- Agent runs `terraform apply` directly. That removes the plan-apply split. The agent writes PRs; `plan` validates; a human approves; `apply` executes elsewhere.
- Agent drafts a changelog claim that does not link to the diff. That is the L2 "vibes changelog" anti-pattern. The grounding contract is the L3 fix — encode it in the system prompt.
- Bundle has three artefacts pinned and one as `latest`. The agent must refuse the release pack — a half-pinned bundle cannot be reproduced.

**Outcome.** A runnable patch-and-release agent spec that handles both a Terraform breaking-bump and an AI-feature release pack under a grounding contract, with a passing test gate proving the migration and a refusal example proving the bundle integrity check works.

> 🏛 **EPAM perspective.** Run the patch-and-release agent through **CodeMie Claude** (Claude Code on EPAM engagements) — the same agentic dev tool the other ops agents run on — so the migration PR, the `terraform plan` gate, and the grounded changelog are produced and reviewed on one governed surface. For an AI-feature bundle, the model and prompt versions the changelog pins are the ones registered behind [EPAM DIAL](https://dialx.ai/).

**Links.**
- [Deep Theory Topic 7 — Release-pack drafting agent](800-deep-theory.md).
- [Terraform — moved blocks](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring).
- [Renovate — custom managers](https://docs.renovatebot.com/modules/manager/).
- [Claude Code — repository context](https://code.claude.com/docs/en/overview).

---

### What you walk out with

By the end of the six Deep Katas, your `artefacts/800-deep/` folder contains six runnable agent specs plus the artefacts each agent operates on. The next step is the Final Kata — picking one of these specs (or a synthesis across all six) and turning it into a production-grade agent file in your team's native format (`SKILL.md` or sub-agent `.md`), ready for a teammate to drop into `.claude/skills/` or `.claude/agents/` and run on a real input from your project.

Continue to [800-final-kata.md](800-final-kata.md).
