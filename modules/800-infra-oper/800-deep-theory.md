### 1.2 — Deep Theory

#### Why This Matters for You

The platform you build decides whether your organisation's L3 ambition ships or stalls. Other roles can design strong artefacts, but if your cloud environment drifts from its infrastructure-as-code, if your autoscaler reacts to the wrong signals, if your CI/CD gates fail open, or if your AI gateway leaks secrets, the L2-to-L3 transition stalls. 

This module teaches the engineering disciplines to operate and support cloud-hosted applications: treat AI as one more governed workload, and deploy agents for the routine operations and support work.

#### Goal

Master L3 platform operations and the AI, agent, and skills automation patterns that make them manageable. This Deep Theory organises the work into seven core areas: Runtime Reliability, Cost & Resource Management, Incident-Request-Support, Post-Release Support, Operational Improvement, Model Serving (kept lightweight), and Release/Metadata/Lifecycle Management. 

#### Time

~240 min.

#### Audience

DevOps engineers, SREs, platform engineers, and build/release engineers.

#### Prerequisites

Completion of Wide Theory and a working familiarity with at least one CI/CD system, one Infrastructure-as-Code (IaC) tool, and one observability platform (metrics, logs, and traces).

#### Must Cover

> **Core Principle:** At L3, you operate and support cloud-hosted applications using agents — while humans write the specifications, evaluations, and guardrails that keep those agents honest. AI is another governed workload behind the gateway, not a separate discipline that requires reorganising the entire platform.

This Deep Theory covers:
- **Runtime reliability:** The AI gateway (EPAM DIAL), harness/sandbox boundaries, SLOs and the burn-rate ladder, KV-cache-aware autoscaling, the observability contract, and core cluster reliability (IaC drift, network, and state-store chaos).
- **Cost & resource management:** Cloud cost attribution, and gateway-level token capping.
- **Incident, request & post-release support:** Support tiers (L1–L3), runbooks, hypercare, and the operational-improvement loop.
- **Release & lifecycle:** The four-artefact bundle, progressive delivery, and gateway-mediated model releases.
- **Model serving (lightly):** Self-hosting vs. gateway endpoints, the two-number latency budget (TTFT and ITL), and cold starts.

#### Key Messages / Ideas

- **No shortcuts to reliability:** Runtime reliability requires a gateway, sandboxed agents, SLOs, a strict telemetry contract, and a drift-free, durable underlying environment. Drop any one of these, and reliability becomes fictional.
- **Granular cost attribution:** You must attribute costs per-team and per-feature across both cloud resource rent and model token usage.
- **Support loop prevents recurrence:** Post-release support operates in structured tiers. The operational-improvement loop is what ensures you don't pay for the same incident twice.
- **Human-owned checks:** AI compresses the operational effort, but humans still own the write actions, rollbacks, SLO thresholds, and the emergency kill-switch.

#### Structure (Intermediate → Advanced → Expert)

This module is split into seven topics, each answering two questions:
1. What is specific to this area that doesn't collapse into general SRE or DevOps theory?
2. Where do AI, agents, or skills automation apply here, and where is the line drawn?

These topics map onto three depth tiers:
- **Intermediate (Topics 1–3):** Runtime Reliability, Cost & Resource Management, and Incident/Request/Support.
- **Advanced (Topics 4–5):** Post-Release Support and Operational Improvement.
- **Expert (Topics 6–7):** Model Serving and Release/Metadata/Lifecycle.

![The seven Deep-Theory topics arranged in three depth tiers — Intermediate (Runtime Reliability, Cost & Resource Management, Incident/Request/Support), Advanced (Post-Release Support, Operational Improvement), and Expert (Model Serving, Release/Metadata/Lifecycle)](diagrams/deep-theory-topic-map.svg)

---

##### Intermediate — Topic 1: Runtime Reliability (mandatory)

**In this topic you will:**
- Use the AI gateway as the platform's contract surface and design its four-stage pipeline (pre-process / route / post-process / log).
- Distinguish the **harness** (control plane) from the **sandbox** (execution plane) for AI workloads and apply the seven bounds an agent runs inside.
- Calculate required TPM from peak traffic, average token count, and LLM calls per request — and choose between provisioned and pay-as-you-go.
- Configure autoscaling on the signals that actually matter for AI workloads (queue depth, KV-cache pressure — not CPU).
- Specify the telemetry contract that makes incident response possible and design a schema for decision lineage.
- Promote a QA eval suite into a CI gate and a scheduled production monitor.
- Spec the four reliability agents that own routine ops work at L3 — autoscaling-decision agent, capacity-advisor agent, observability-synthesis agent, quality-aware alerting agent — with the bounds and human checkpoints that keep them honest.
- Apply DevOps practices — GitOps reconciliation, IaC drift detection, PodDisruptionBudgets, chaos experiments — to keep the environment the agent runs on as reliable as the agent itself.

###### Agents that run inside this topic

This topic covers two things: how to operate AI features reliably, and which agents now do that work — under the bounds and spec the platform engineer writes. The reliability surface ships four agents at L3:

- **Autoscaling-decision agent.** Reads queue depth, KV-cache utilisation, and p95 TTFT from the inference replicas. Proposes scale-up or scale-down actions inside a `minReplicas`/`maxReplicas` envelope the human set. Has a cooldown ≥ model-load time. Kill-switch: a single feature flag that disables the agent and reverts to a fixed-replica baseline.
- **Capacity-advisor agent.** On a schedule, computes Required TPM from observed traffic + planned features and proposes provisioned-throughput purchases or commitment changes. Outputs a PR with the change; the human approves the financial decision.
- **Observability-synthesis agent.** Correlates traces, eval scores, decision-lineage spans, and cost data into a single timeline when an alert fires. Posts the timeline to the on-call channel before the human reads the first dashboard panel.
- **Quality-aware alerting agent (eval-as-monitor).** Runs the eval suite on a sample of live traffic every N minutes. Drift-detects the pass rate against a baseline window. Files an investigation ticket (not a page) on a sustained drop; escalates to page only when the burn-rate ladder demands it.

For each agent below, the topic names: the signal it consumes, the action it proposes, the bound it runs inside, the kill-switch, and the eval that tells you the agent itself is still working. The mechanics that follow (gateway pipeline, harness/sandbox split, telemetry contract, capacity formula) are the *grounding context* these agents need — not standalone curriculum about "how to run AI features by hand."

> 🏛 **EPAM perspective.** EPAM's open-source [DIAL platform](https://chat.lab.epam.com/) is a vendor-agnostic AI gateway that sits between applications and multiple model providers — the same contract-surface pattern this topic specs (routing, per-request attribution, model pinning, and unified observability across providers). Study DIAL as a reference implementation of the four-stage gateway pipeline you design below.

###### The AI gateway as the platform's contract surface

**Mental model.** *An AI gateway is the API gateway you already know — extended with token-level economics, model-version pinning, prompt/response safety, and quality-aware routing.* The Wide topic introduced the *pattern*; the Deep work is the *pipeline*.

```mermaid
flowchart LR
    A1[Support App]
    A2[Internal Copilot]
    A3[Batch Agent]
    G[AI Gateway<br/>Routing · Auth · Rate-limit<br/>Audit · PII redaction<br/>Cost attribution · Model pinning]
    M1[Provider A]
    M2[Provider B]
    M3[Private Model]
    A1 --> G
    A2 --> G
    A3 --> G
    G --> M1
    G --> M2
    G --> M3
```

**Gateway internals: the four stages.** A production AI gateway is a pipeline with explicit stages, not a black-box proxy. Model it as four stages so policy, audit, and cost attribution land in the right place.

| Stage | Owns | Typical checks |
|---|---|---|
| **Pre-process** | Safety & completeness | Auth, metadata enforcement (`team`, `feature`, `environment`), PII sanitisation, model allowlist, cache lookup, budget check before spend |
| **Route** | Backend selection | Request class, latency SLO, remaining budget, region/residency, provider health, model capability, customer tier |
| **Post-process** | Response shaping | Normalise provider format, redact unsafe output for logging, write cache, trigger fallback on empty/malformed response, attach trace headers |
| **Log & export** | Evidence | Request metadata, resolved route, model used, latency, tokens, estimated cost, cache hit, policy hits, error type |

**Mental model.** *Routing is data, not application code.* The moment routing logic lives in services, you have lost the gateway's value. Keep it declarative.

###### EPAM AI DIAL — the governed gateway in practice

**Mental model.** *DIAL is the single front door for every model and agent call in the organisation — and the place you decide who may call what, for how much, and prove it afterwards.* The four-stage pipeline above is the pattern; [DIAL](https://dialx.ai/) is an open-source EPAM implementation of it that a platform team can run instead of building the gateway from parts. It matters here because the reviewer-level question — *"how do we let teams use LLMs and agents without losing control of access, cost, and audit?"* — is exactly what DIAL is for.

What DIAL gives the operations role, mapped to the job:

| Operations need | What DIAL provides |
|---|---|
| **Access control** | One vendor-agnostic API in front of many providers (OpenAI, Anthropic, Google, Azure, self-hosted). Per-application and per-user keys decide which models and which deployments a caller may reach — access is policy, not an honour system over scattered provider keys. |
| **Cost limiting** | Per-key and per-deployment spend limits enforced at the gateway. A team or an agent that hits its cap is refused *before* the spend lands on the invoice — the $18,000 surprise from Wide Theory becomes a configured ceiling. |
| **Usage analytics** | Per-application, per-project, per-model token and cost telemetry, so the platform team can answer "which feature spent this, and is it earning it?" and feed FinOps with attributed numbers rather than a single vendor bill. |
| **Unified observability & audit** | One log of who called which model, when, with what result — across every provider — which is the evidence base the Security module's audit trail consumes. |
| **One integration surface** | Applications, internal copilots, and batch agents all integrate once against DIAL's OpenAI-compatible API; swapping or adding a provider is a routing-config change, not an application change. |

**The L3 move with DIAL** is to put the cost-guardian and the usage analytics *on top of* DIAL's telemetry stream (Topic 2), so the agent that caps spend and the dashboard that attributes it read from the same governed source the access policy enforces. Run DIAL as the substrate; spec the agents that operate it.

> 🏛 **EPAM perspective.** DIAL is EPAM's open-source AI orchestration platform — vendor-agnostic access, cost control, and usage analytics for LLMs and agents across an organisation. EPAM staff use the hosted instance at [chat.lab.epam.com](https://chat.lab.epam.com/); the project is open-source at [dialx.ai](https://dialx.ai/). Treat it as the reference implementation of the gateway you design in this topic.

###### Policy-as-code structure

A policy pack should be **version-controlled**, **testable in CI**, **reviewed like application code**, **promoted across environments**, and **measurable through policy-hit counters**.

```yaml
version: 1
policies:
  - id: pii-redaction
    type: redact
    applies_to: [prompt.user, prompt.context]
    rules:
      - name: email
        pattern: "\\b[\\w.-]+@[\\w.-]+\\.\\w+\\b"
        action: replace
        replacement: "[REDACTED_EMAIL]"

  - id: team-feature-quota
    type: rate_limit
    dimensions: [team, feature]
    quotas:
      - match: { team: support, feature: ticket-summary }
        requests_per_minute: 180
        tokens_per_day: 9000000

  - id: model-allowlist
    type: allowlist
    match_on: metadata.team
    allowed:
      payments: [gpt-4o, gpt-4o-mini]
      legal: [gpt-4o, claude-3-5-sonnet]
```

Each policy carries **at least one positive test, one negative test, and one edge case**. A policy without tests is a hope, not a control.

###### Audit trail — what to capture, what *not* to log

```json
{
  "timestamp": "2026-03-12T10:41:23.219Z",
  "trace_id": "5f0d5f5a9b2a4b86b215ac1fb2c1c281",
  "request_id": "req_01JQJ57V8T6N5P4X7W6",
  "actor": { "team": "support", "environment": "prod" },
  "route": { "requested_model": "gpt-4o", "resolved_model": "gpt-4o", "fallback_used": false },
  "policy_hits": [
    { "policy_id": "pii-redaction-v1", "action": "redact", "match_count": 2 }
  ],
  "usage": { "input_tokens": 1452, "output_tokens": 318, "cost_usd": 0.0141 },
  "result": { "status": "success", "latency_ms": 1840 }
}
```

**What is absent from this record matters.** No raw prompt content, no matched PII text. Audit records must prove what happened without becoming another source of leakage.

###### Harness vs Sandbox split

The most important architectural principle for running agents in production is separating **what controls the agent** from **where the agent executes**.

| | Harness (control plane) | Sandbox (execution plane) |
|---|---|---|
| **Owns** | Agent loop, model calls, tool routing, handoffs, approvals, tracing, recovery, run state | Filesystem, shell, installed packages, mounted data, exposed ports, snapshots |
| **Runs in** | Your trusted infrastructure | Isolated environment (container, microVM, or ephemeral workspace) |
| **Security posture** | Has access to auth, billing, audit logs, human-review queues | Has narrow credentials, scoped mounts, no direct access to production systems |
| **Failure model** | Can pause, retry, escalate, or kill | Can crash, timeout, or be destroyed — without affecting anything outside |

If the harness and sandbox share the same process, a prompt-injection attack or a buggy tool call can reach your auth tokens, your database connections, and your production filesystem. Separation means the agent's *decisions* run in trusted code, while its *actions* run in a disposable environment with limited blast radius.

```mermaid
flowchart LR
    subgraph Harness["Harness (control plane)"]
        AL[Agent Loop]
        TC[Tool Routing]
        AP[Approvals & Guardrails]
        TR[Tracing & Recovery]
    end
    subgraph Sandbox["Sandbox (execution plane)"]
        FS[Filesystem]
        SH[Shell / Commands]
        MT[Mounted Data]
        PT[Exposed Ports]
    end
    AL --> TC
    TC --> AP
    AP -->|approved| Sandbox
    Sandbox -->|results| TR
    TR --> AL
```

| Sandbox property | What it means | Why it matters |
|---|---|---|
| **MicroVM / container isolation** | Each agent run gets its own VM or container, isolated from other workloads | A compromised agent cannot reach your infrastructure |
| **Ephemeral by default** | The environment is destroyed after use unless explicitly snapshotted | No persistent state leakage between runs |
| **Scoped credentials** | Secrets are injected via auth proxies, never visible to the agent prompt | Prompt injection cannot exfiltrate API keys |
| **Configurable TTLs** | Hard time limits on sandbox lifetime | Runaway processes die automatically |
| **Network restrictions** | Egress limited to approved endpoints | The agent cannot call arbitrary external services |
| **Snapshot & resume** | Save workspace state, resume later or fork into parallel explorations | Long-running work survives without keeping a VM alive forever |

Real-world implementations: OpenAI Agents SDK (Unix-local, Docker, hosted providers), LangSmith Sandboxes (microVM isolation, auth proxy), Azure Foundry Agent Service (isolated Micro VMs with VNet support).

###### The seven bounds the platform enforces

| Bound | What it does | Why it matters |
|---|---|---|
| **Time budget** | Max wall-clock per run | Protects user experience and capacity |
| **Cost cap** | Max $ per run | Turns economics into executable policy |
| **Retry cap** | Max retries with exponential backoff + jitter | Stops retry storms |
| **Checkpointing** | Save state after each step | Failures resume, not restart |
| **Fallback path** | Cheaper model, cached answer, or human escalation | Graceful degradation, not silent failure |
| **Circuit breaker** | Stop calling a failing dependency for a cooldown window | Prevents cascade |
| **Kill-switch** | One toggle to disable the agent | The thing you wish you had at 3 a.m. |

###### Six readiness questions before the platform deploys an AI feature

1. What is the expected runtime pattern — synchronous, async, or mixed?
2. What latency, quality, and cost budgets are acceptable?
3. Which model versions are approved and pinned?
4. What eval suite or quality monitor will run in CI and after release?
5. Which data sources, retrieval pipelines, or tools must be available and observable?
6. Who owns the feature budget, and who responds if quality drops?

If any answer is fuzzy, the feature is probably **not operationally ready** — no matter how good the demo looked.

###### SLOs, error budgets and the burn-rate ladder for AI workloads

An SLO is *not* a number on a slide; it is a policy. The SLO defines acceptable user-visible quality (e.g. 99.5% of `support.ticket-summary` requests return a non-error response within 2 s, measured over 28 days). The complement — `1 − SLO` over the window — is the **error budget**. Burn the budget twice as fast as the calendar and you trip the policy.

| Burn rate (over 1h window) | Action |
|---|---|
| 1× (steady) | Watch |
| 2× | Investigate; pull risky changes from this week's release queue |
| 6× | Stop deploys to the affected service; rollback if cause is recent |
| 14× | Page on-call; declare incident |

The reciprocal practice is the **toil ceiling** (Google SRE: 50% maximum; best-in-class ≤30%). If a team's toil exceeds the ceiling, error budgets stop holding because nobody has time to instrument them.

**Anti-pattern: SLO-as-vanity-metric.** Teams set 99.99% SLOs they never burn. *A useful SLO is one your team has burned at least once and changed behaviour because of.*

The classical SRE references: SRE Workbook *Implementing SLOs* and *Alerting on SLOs* chapters; Sloth, Pyrra, Nobl9 tooling.

###### Capacity planning for AI workloads — the sizing formula

AI capacity is partly engineering, partly vendor management. The limiting factor is often external: requests-per-minute (RPM), tokens-per-minute (TPM), concurrent requests, context-window utilisation, region quotas, contractual tier ceilings.

```text
Required TPM = peak user requests/min × avg tokens/request × avg LLM calls/request
Burst TPM    = Required TPM × burst multiplier (2.5–3×)
```

**Worked example.** 600 peak RPM × 3,500 tokens × 1.8 calls/request × 2.5 burst = **9.45 M TPM**. That number often surprises teams — a "modest" feature at the UI layer exceeds a single-provider tier.

**Burst-handling layered controls.** When demand exceeds provisioned capacity, a well-designed platform degrades in layers rather than failing outright:

| Layer | Control | Behaviour |
|---|---|---|
| 1 | Priority queues | High-value requests proceed; low-priority requests queue |
| 2 | Backoff with jitter | Clients retry with random delay to avoid retry storms |
| 3 | Admission control | Shed traffic that exceeds the queue depth or age threshold |
| 4 | Graceful degradation | Route to a cheaper/faster model or return cached answer |
| 5 | User-visible status | Show "high demand" indicator instead of silent timeout |

**Provisioned vs pay-as-you-go.**

| Factor | Provisioned (Azure PTU, Bedrock provisioned) | Pay-as-you-go + queueing |
|---|---|---|
| Best for | Predictable, steady, business-critical load | Spiky or growing load, cost-sensitive exploration |
| Cost model | Reserved capacity — pay whether used or not | Per-token — pay only for usage |
| Burst handling | Guaranteed throughput up to reservation | Subject to provider rate limits |
| Risk | Under-utilisation wastes budget | Throttling under burst loses requests |

**Decision rule:** if Required TPM sustains ≥ 70% of a provisioned tier's capacity *consistently*, provisioned throughput is usually cheaper and more predictable.

###### Autoscaling on the signals that matter

GPU utilisation reported by `nvidia-smi` lags reality by seconds and saturates at 100% long before throughput peaks. The signals that work:

| Signal | Source | Catches |
|---|---|---|
| `vllm:num_requests_waiting` | vLLM `/metrics` | Queue building before latency degrades |
| `vllm:gpu_cache_usage_perc` | vLLM `/metrics` | KV-cache pressure, the real bottleneck |
| `nv_inference_queue_duration_us` | Triton `:8002/metrics` | Dynamic-batch queue wait |
| `tokens_per_second` per replica | exporter or LLM gateway | Throughput regressions after a model change |
| p95 TTFT | gateway tracing | User-visible latency budget |

**KEDA scaler on queue depth — production snippet.**

```yaml
apiVersion: keda.sh/v1alpha1
kind: ScaledObject
metadata:
  name: vllm-llama3-scaler
spec:
  scaleTargetRef:
    name: vllm-llama3
  minReplicaCount: 2       # never scale to zero on user-facing routes
  maxReplicaCount: 20
  cooldownPeriod: 300      # 5 min — weights take minutes to load
  triggers:
    - type: prometheus
      metadata:
        serverAddress: http://prometheus.monitoring:9090
        query: |
          avg(vllm:num_requests_waiting{deployment="vllm-llama3"})
        threshold: "5"     # scale up when avg queue > 5 per replica
    - type: prometheus
      metadata:
        serverAddress: http://prometheus.monitoring:9090
        query: |
          avg(vllm:gpu_cache_usage_perc{deployment="vllm-llama3"})
        threshold: "0.85"  # scale up at 85% KV-cache utilisation
```

**AI / Agents / Skills automation — autoscaling policies.** AI agents (Claude Code, k8sGPT-MCP, Copilot for Azure) read traffic patterns from `vllm:num_requests_waiting`, `gpu_cache_usage_perc`, p95 TTFT, and propose a `ScaledObject` PR with the trigger thresholds calibrated from history. The platform engineer reviews the threshold values and cooldown period before merge; the GitOps controller then reconciles.

###### Centralised contextual data aggregation

Centralised contextual data aggregation names a specific platform job: pulling logs, metrics, traces, and events from across distributed infrastructure into one place where correlation is possible. The L3 move is treating this aggregation as a discipline — events from Kubernetes, traces from the application, metrics from the gateway, and logs from the model runtime must share a `trace_id` (or `lineage_id` — see Topic 7) so a single incident view can be assembled.

**Two stacks dominate.** The LGTM stack — **Loki** for logs, **Tempo** for traces, **Mimir** for metrics, **Grafana** for dashboards — is built for high-cardinality and multi-tenant from day one. Pick it when the team already runs Prometheus/Grafana and wants logs, traces, and metrics correlated by a shared `trace_id` in one UI. The **Elastic / OpenSearch stack** — full-text log search, Kibana-style dashboards, APM for traces, built-in alerting — is the right choice when full-text log search is a primary use case (security forensics, audit-heavy environments) or the team already runs ELK.

**One ingest contract.** The OpenTelemetry Collector is the universal pipeline: app SDKs → OpenTelemetry Collector → exporters to either back-end. Ship from the app once, fan out from the Collector to Loki + Tempo + Mimir *and* to OpenSearch if a security team needs full-text. One instrumentation contract, multiple consumers — no library swap when the back-end changes.

**AI / Agents / Skills automation — centralised contextual data aggregation.** AI agents (Grafana ML, Datadog LLM Observability, PagerDuty AIOps) sit on top of the aggregated stream and surface correlated anomalies: a latency spike *plus* a CI/CD deploy event *plus* a log error pattern. The agent's job is correlation across signals the human would otherwise stitch together manually. The agent reports; the human declares the incident.

###### LLM observability — the telemetry contract

Traditional APM answers: *Is the system up? Is it fast? Is it erroring?* LLM observability must also answer: *Is the output correct? Is it safe? Is it faithful to its sources? Is quality drifting?* A successful HTTP 200 response can contain a harmful, hallucinated, or off-brand answer — no traditional alert fires.

![Five silent failures behind a green dashboard — silent quality degradation, cost runaway, prompt drift, model deprecation, and non-deterministic bugs — none of which an is-it-up uptime check catches](diagrams/silent-failure-modes.svg)

**Required fields (irreducible minimum)**

```
model, model_version, tokens_input, tokens_output,
latency_ms, cost_usd, status, trace_id, span_id
```

**Recommended fields**

```
eval_score, temperature, top_p, max_tokens,
system_prompt_hash, user_prompt_hash, tool_calls_count
```

**Hash prompts; do not store raw prompts in hot telemetry.** A hash lets the team correlate prompt-version changes without flooding logs with sensitive content.

**Context fields**

```
team, feature, environment, user_segment, request_class
```

**Example event**

```json
{
  "timestamp": "2026-03-12T11:02:14Z",
  "trace_id": "dbb898352f5d4d6f83b7d99858f2e816",
  "span_id": "a1b2c3d4e5f60718",
  "team": "support",
  "feature": "ticket-summary",
  "environment": "prod",
  "request_class": "summarization",
  "provider": "azure-openai",
  "model": "gpt-4o",
  "model_version": "2026-02-15",
  "tokens_input": 1481,
  "tokens_output": 311,
  "latency_ms": 1840,
  "cost_usd": 0.0141,
  "eval_score": 0.91,
  "system_prompt_hash": "sha256:7d0c9ef4...",
  "user_prompt_hash":   "sha256:3188c3a1...",
  "status": "success"
}
```

###### Sessions, online evaluation, and drift detection

| Dimension | What it measures | When to sample |
|---|---|---|
| **Faithfulness / Groundedness** | Does the output match its cited sources? | 5–10% of RAG calls |
| **Relevance** | Does the output answer what was asked? | 5–10% of all calls |
| **Hallucination rate** | Does the output contain fabricated claims? | 1–5% sampled + 100% on high-risk features |
| **Safety / Policy compliance** | Harmful, biased, or off-brand content? | 100% on customer-facing; sampled elsewhere |
| **Tool-selection correctness** | Did the agent pick the right tool? | All agent runs (cheap to evaluate) |
| **Conversational coherence** | Does multi-turn context remain consistent? | Sampled on sessions > 3 turns |

**Quality-aware alerting.**

| Signal | Alert condition | Typical action |
|---|---|---|
| **Eval pass-rate drop** | < baseline − 1σ for 2 consecutive hours | Investigate; page if sustained |
| **Hallucination rate spike** | > 5% on a feature that targets ≤ 2% | Page; consider fallback |
| **Prompt/use-case drift** | Quality for one prompt template diverges from others | Investigate prompt change or data shift |
| **Cost-per-task spike** | > 25% day-over-day increase | Alert budget owner; check retrieval inflation or retry loops |
| **Model-version change** | `model_version` field shifts | Auto-run eval regression suite |

###### Agent observability — decision lineage

> Traces tell you **what** happened. Decision lineage tells you **why**.

A trace may show the agent called `search_knowledge_base`. But *was that because* the planner believed internal policy context was required, *because* the question contained regulated keywords, or *because* a previous answer failed a confidence threshold? Without decision lineage, post-incident reconstruction is guesswork.

```yaml
trace_id: 7d72323fcad642a095cc8f8f369a8cf1
root_span:
  name: agent.run
  attributes: { agent.id: incident-investigator, agent.run_id: run_20260312_001 }
children:
  - name: planner.llm           # which path to take
  - name: tool.search_knowledge_base
  - name: retriever.vector_lookup
  - name: synthesizer.llm
  - name: evaluator.score       # was the answer good enough?
```

**Decision lineage schema.** Each decision span carries:

```yaml
decision:
  name: "search_kb_or_skip"
  inputs:
    user_prompt_hash: "sha256:..."
    system_prompt_version: "v3.2"
    prior_tool_outputs: [...]
  reasoning:
    reasoning_text: "..."
  output:
    chosen_branch: "call_search_kb"
    confidence: 0.84
  outcome:
    tool_result: "5 documents returned"
    used_in_final_answer: true
```

The OpenTelemetry GenAI semantic conventions standardise the LLM-call layer (`gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`). Decision-lineage fields are still emerging — adopt standard keys where they exist and namespace custom keys (e.g. `ai.decision.*`).

###### Eval-as-monitor

A QA eval suite that lives only on a developer's machine is **ceremonial quality**. The L3 move is promoting the eval suite to a **production monitor**.

**Three deployment shapes:** (1) **CI eval gate** — runs on every PR that touches a prompt, model config, or retrieval pipeline; (2) **Scheduled production eval** — the same suite runs hourly/daily against a sample of production traffic; (3) **Live eval on sampled traffic** — a small percentage of production requests are scored in real time.

| SLI | Target | Window | Alert at |
|---|---|---|---|
| Eval pass rate on `support.ticket-summary` | ≥ 90% | rolling 1h, sampled 5% | < 85% for 30 min |
| Hallucination rate (sampled review) | ≤ 3% | rolling 24h, sampled 1% | > 5% for 1h |
| Policy-compliance score on `legal.contract-review` | ≥ 95% | rolling 4h, sampled 10% | < 90% for 30 min |

**Drift detection.** Compare current pass rate to the rolling 7-day baseline. **Two consecutive hours below baseline minus 1σ** triggers investigation. Not a page — an investigation, because eval noise is real.

###### Environment reliability — the substrate the agent runs on

**Mental model.** *Agent reliability without environment reliability is a house on sand.* The AI gateway, the sandbox, the vector store, the model endpoint — each runs on infrastructure with its own failure modes independent of any AI workload. A perfectly configured gateway that sits on a cluster with an undetected IaC drift, an expiring TLS certificate, or an unreplicated vector DB is not reliable. The DevOps disciplines that have been hardening classical services for a decade apply here without modification — and they compose with the AI-specific patterns above.

###### IaC drift detection and GitOps reconciliation

**IaC drift** is the gap between the desired state in your repository and the actual state of infrastructure. It accumulates from out-of-band changes — an operator edits a resource group in the console, a cloud-provider upgrade changes a default, a broken pipeline leaves a resource in an intermediate state.

**GitOps reconciliation** turns drift detection from a manual audit into a continuous loop. A GitOps controller (ArgoCD, Flux) watches your repository and continuously compares declared state to live state. Divergence is surfaced as a sync-failure event. Treat sync-failure rate as an SLI.

| Practice | Implementation | Alert on |
|---|---|---|
| **Continuous reconciliation** | ArgoCD `Application` / Flux `Kustomization` with `selfHeal: true` for non-prod; approval for prod | Sync failure unresolved > 15 min |
| **Scheduled `terraform plan`** | Daily CI job runs `terraform plan` against prod state and opens a Jira ticket if there is a non-empty diff | Any non-empty plan diff on a resource not in an active change window |
| **Drift as SLI** | Percentage of managed resources in desired state over 7 days | < 99% over rolling 7 days |

**AI / Agents automation.** An AI agent (Claude Code with Terraform MCP, k8sGPT-MCP) can read the `terraform plan` output or an ArgoCD diff and explain the source of drift in plain English — faster than reading raw HCL. The agent proposes the remediation PR; the platform engineer approves and merges.

**Anti-pattern.** `selfHeal: true` on production without a change window and a break-glass override means automatic reconciliation can overwrite a deliberate emergency change mid-incident. Gate self-heal on environment, not on convenience.

###### Kubernetes cluster reliability

A GPU-bearing cluster running AI inference workloads has failure modes that a standard stateless-app cluster does not expose at scale.

| Reliability layer | Mechanism | Why it matters for AI |
|---|---|---|
| **etcd durability** | Regular etcd snapshots to object storage; odd-count control-plane nodes | A control-plane failure that corrupts etcd drops all workload metadata — KEDA `ScaledObject`s, GPU affinity rules, secrets — not only the current request |
| **PodDisruptionBudget** | `maxUnavailable: 1` on each AI inference `Deployment` | Prevents a node-pool upgrade or voluntary eviction from draining all replicas simultaneously; model-load time on GPU workers is 2–10 min, not seconds |
| **Priority classes** | `PriorityClass` for production inference > background batch > CI runners | Ensures a batch eval job cannot evict a serving replica under resource pressure |
| **GPU node-pool isolation** | Separate node pool with `NoSchedule` taint for non-GPU workloads | Prevents a CPU-hungry sidecar from evicting inference pods through resource saturation |
| **Node health probes** | GPU health-check DaemonSet (`nvidia-device-plugin`); alert on `nvidia.com/gpu` allocatable drops | A silently degraded GPU serves slow/corrupt inference without failing liveness — only device metrics catch it |

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: vllm-llama3-pdb
spec:
  minAvailable: 1         # at least one replica during voluntary disruption
  selector:
    matchLabels:
      app: vllm-llama3
```

**AI / Agents automation.** AI agents can generate PDB and PriorityClass manifests from a natural-language brief ("generate a PDB for the vLLM deployment that keeps at least one replica during node upgrades") and propose resource-quota settings from historical namespace utilisation. The platform engineer reviews and merges.

###### Network and connectivity reliability

The AI gateway makes egress calls to external model providers. Classical DevOps networking practices apply — with three AI-specific additions.

**TLS certificate expiry.** cert-manager (CNCF) automates renewal for internal TLS; Let's Encrypt-issued certs renew 30 days before expiry. Add an alert at **30 days remaining** (investigate), **7 days remaining** (page). A lapsed cert on the gateway breaks every AI feature simultaneously — it is a Sev-1 masquerading as routine maintenance neglect.

**DNS health monitoring.** External-DNS (a Kubernetes SIG-Network / `kubernetes-sigs` project) manages DNS records for Kubernetes services. Alert on External-DNS sync errors and on TTL-gone-negative conditions. A DNS failure on the model-provider endpoint causes every inference call to fail with a DNS resolution error that looks identical to a provider outage.

**Model-provider egress circuit breaker.** Apply a circuit breaker at the network layer (Istio `DestinationRule` with `consecutiveGatewayErrors`, or the gateway's own provider-health flag) independent of the application-level circuit breaker in the gateway. Two layers catch more modes: the gateway's circuit breaker trips on application-level 429/503; the network-layer circuit breaker trips on TCP-level connectivity loss.

**Multi-provider failover.** Configure at least one secondary provider per capability tier (e.g. Azure OpenAI → OpenAI API as fallback for GPT-4o). Route the fallback through the same gateway policy chain so PII redaction and audit logging still apply to fallback traffic. The SLO must reflect the union of primary + fallback availability.

###### State-store durability

AI workloads depend on state stores that classical app stacks rarely use at this scale.

| Store | Durability practice | AI-specific risk |
|---|---|---|
| **Vector DB** (Qdrant, Weaviate, Pinecone) | Snapshots to object storage on a schedule; replication factor ≥ 2 for production collections | A corrupted or out-of-date index silently degrades RAG quality — hallucination rate rises, eval pass rate drops, but HTTP 200 still returns |
| **Cache layer** (Redis, Valkey) | Sentinel / Cluster mode; AOF persistence for token-cache; TTL set so stale cached answers expire | Stale cached completions bypass the gateway's real-time PII redaction — the cache layer needs its own redaction policy |
| **Secrets manager** (Vault, AWS Secrets Manager, Azure Key Vault) | HA deployment; automated provider-key rotation; rotation alert if key is > 90 days old | Unrotated provider keys are an audit failure and a blast-radius risk if the key is leaked |
| **Agent run state** (Temporal, Durable Functions) | Workflow history replicated across availability zones | A single-AZ workflow store causes all long-running agent runs to fail on AZ outage — checkpointing to multi-AZ store is the prerequisite for the "failures resume, not restart" guarantee |

###### Chaos engineering for AI workloads

**Steady-state hypothesis first.** Before any chaos experiment, write down the observable steady state: eval pass rate ≥ 90%, p95 latency ≤ 2 s, 0 unhandled exceptions in the harness. The experiment is valid only if it starts from this baseline.

**Four experiments every AI platform should have run:**

| Experiment | Inject | Expected graceful response | Failure signal |
|---|---|---|---|
| **Model-provider outage** | Return 503 on all primary-provider calls for 5 min | Gateway falls back to secondary provider; SLO holds; eval pass rate remains ≥ 90% | Silent timeout instead of fallback; budget alarm fires on secondary |
| **Retrieval latency injection** | Add 3 s latency to vector-DB queries for 10 min | Agent times out retrieval, falls back to cached answer or no-context generation; user receives a response within latency SLO | Agent blocks indefinitely; harness time-budget fires; no response |
| **GPU node eviction** | Cordon and drain one GPU node while serving traffic | KEDA scales remaining nodes; PDB holds one replica; warm-up completes before the next node drains | All replicas evicted simultaneously; inference unavailable for model-load duration (2–10 min) |
| **Secrets rotation** | Rotate the active provider API key while traffic is live | New key picked up within rotation propagation window (< 30 s for Vault leases); no increase in 401 error rate | 401 spike; gateway doesn't retry with new key; feature degraded until manual intervention |

**Tooling.** Litmus Chaos (CNCF, Kubernetes-native) and Chaos Mesh (CNCF) inject the Kubernetes-layer faults (node eviction, network latency). Gremlin covers network-layer scenarios including provider-endpoint targeting. Each experiment runs on a scheduled basis in a staging environment and on-demand in production with explicit approvals.

**AI / Agents automation.** AI agents can generate `ChaosExperiment` CRDs (Litmus) and `NetworkChaos` / `PodChaos` specs (Chaos Mesh) from a natural-language description of the failure scenario. Use them to scaffold new experiments; validate that the steady-state checks and rollback conditions are correct before running.

**Takeaway.** *Runtime reliability for AI workloads is the AI gateway + harness/sandbox bounds + sizing + autoscaling on AI signals + telemetry contract + decision lineage + eval-as-monitor + the DevOps disciplines that keep the environment itself reliable: GitOps reconciliation for IaC drift, PDBs and priority classes for cluster resilience, TLS and DNS monitoring for network integrity, state-store durability for data-layer guarantees, and chaos experiments that validate graceful degradation before the next real incident.*

![The runtime-reliability stack for AI workloads — an AI surface of gateway, harness/sandbox bounds, capacity sizing, autoscaling on AI signals, the telemetry contract, decision lineage, and eval-as-monitor, resting on a DevOps environment substrate of GitOps reconciliation, cluster resilience, network integrity, state-store durability, and chaos validation](diagrams/runtime-reliability-stack.svg)

**Where to look next.** LiteLLM, Portkey, Helicone, Kong AI Gateway; Langfuse, Arize Phoenix, Datadog LLM; OpenTelemetry GenAI conventions; Temporal, OpenAI Agents SDK; HPA, KEDA, Karpenter, NVIDIA GPU Operator; SRE Workbook; ArgoCD, Flux (OpenGitOps); Litmus Chaos, Chaos Mesh, Gremlin; cert-manager, External-DNS; Qdrant operations, Weaviate backups.

**Check your understanding**
1. Calculate Required TPM for: 200 peak RPM, 4,000 avg tokens/request, 2 LLM calls/request, 3× burst multiplier.
2. Why does autoscaling on CPU fail for LLM inference workloads?
3. Name the nine required telemetry fields. Why is each irreducible?
4. What is the difference between execution lineage and decision lineage?
5. Your eval pass rate dropped 3% over two weeks but no single alert fired. Which layer of the observability stack is missing?
6. A `terraform plan` run shows an unexpected diff on a production VPC security group. Three people deny making the change. What DevOps mechanism detects and flags this automatically, and what is the correct remediation path?
7. Why does a PodDisruptionBudget matter more for a GPU-based inference workload than for a stateless API service?

---

##### Topic 2 — Cost & Resource Management

**In this topic you will:**
- Estimate a feature's monthly cost from token volume × pricing and identify the biggest cost drivers.
- Implement per-team, per-feature, per-model, per-request attribution at the gateway.
- Design a cost dashboard with thresholds, named owners, and a review ritual.
- Apply classical cloud cost levers (rightsizing, reservations, spot, KEDA scale-to-zero, Karpenter).
- Spec the **cost-guardian agent** that enforces soft/hard limits at the gateway, the **cost-analysis agent** that proposes rightsizing across the estate, and the **conversational-infrastructure agent** that lets teammates ask "what would this cost?" in natural language.
- Run conversational infra management ("Talk to Your Infrastructure") with typed tools, confirmation surfaces, and per-environment guardrails.

**Mental model.** *Cloud cost is rent. AI cost is a taxi meter.* It runs token by token, retry by retry, minute by minute. And at L3, the meter is *read by an agent* — the cost-guardian that pages the budget owner before the invoice arrives.

> 🏛 **EPAM perspective.** EPAM's [DIAL platform](https://chat.lab.epam.com/) attributes spend per application, per project, and per model at the gateway, which is the attribution foundation this topic builds on — every token answerable to a team, a feature, and a model.

###### Agents that run inside this topic

Cost management at L3 is not a finance ritual; it is an agent surface the platform team operates. Three agents matter:

- **Cost-guardian agent.** Subscribes to the gateway's per-request telemetry. Maintains a per-tenant / per-feature / per-model rolling spend. Fires soft-limit actions at 50% and 80% of budget (alert + model-tier downgrade) and hard-limit at 100% (reject non-critical traffic with 429 + named budget owner). Kill-switch: a feature flag that reverts to a *log-only* mode while keeping all traffic alive.
- **Cost-analysis agent.** Runs on a schedule against the spend stream and the cloud-cost stream (Kubecost / OpenCost / CAST AI / AWS Compute Optimizer feeds). Drafts a rightsizing or routing-tier proposal as a PR. The human approves the financial change; the agent never auto-applies a write.
- **Conversational-infrastructure agent ("Talk to Your Infrastructure").** Read-only by default. Answers natural-language questions ("how much does the recommendations feature cost per day?", "which team is closest to its budget?") by calling a small set of typed tools (one verb per tool, enum-bounded args). Write actions require a confirmation step every invocation — even for a teammate running the agent twenty times a day.

The mechanics in this topic — token economics, rightsizing levers, attribution dimensions, conversational-infra tool design — are the **grounding context** these three agents need to be useful. The L3 outcome is *not* a human-driven cost dashboard; it is three agents whose specs the human reviews quarterly.

###### Token economics

- **Input tokens** = what you send: system prompt, user message, retrieved documents, history, tool results.
- **Output tokens** = what the model sends back. Output is usually **2–5× more expensive** per token than input.
- **RAG is not free** — every retrieved chunk inflates input. 1,500 extra tokens per call × 100,000 calls = 150 million extra tokens.

###### A worked example

A customer-support chatbot handles **180,000 conversations per month**, **4 turns each**.

| Stage | Per turn | Total | Cost |
|---|---:|---:|---:|
| Input | 1,500 tokens | 1.08 billion | 1,080 × $2/M = **$2,160** |
| Output | 350 tokens | 252 million | 252 × $8/M = **$2,016** |
| **Base** | | | **$4,176/month** |
| + Retrieval adds 900 input tokens | 2,400 | 1.73 billion | + ~$1,296 |
| + 12% escalate to premium model | | | + ~$1,100 |
| **Realistic total** | | | **≈ $6,500/month** |

A "small" prompt tweak that grows output from 350 to 650 tokens jumps output cost from $2,016 to **$3,744** — about **$1,728 more per month**, with no other change.

![AI cost economics — a single runaway agent loop costs $6.80 per query, a prompt tweak that grows output 350→650 tokens adds $1,728/month, a support chatbot runs $4,176 base rising to about $6,500/month, and output tokens cost 2–5× the price of input](diagrams/cost-economics-stats.svg)

###### Classical cloud cost optimisation

Token economics is the new dimension; the classical levers still do most of the work for non-AI workloads on the same platform.

**Rightsizing.** Most non-AI services run with 2–4× the CPU and memory they actually use. Cloud-native recommenders surface specific changes: **AWS Compute Optimizer**, **GCP Recommender**, **Azure Advisor** — and for Kubernetes, **Vertical Pod Autoscaler** in recommendation mode plus **Kubecost** / **OpenCost** attribution.

**Reserved capacity, Savings Plans, Spot.** Cover the steady 70% of the load with reservations or Savings Plans, leave the variable 30% on-demand, and run interruptible workloads (batch training, eval suites, CI runners) on Spot / preemptible / low-priority VMs for an additional 60–90% discount.

| Lever | Discount | Where it fits |
|---|---|---|
| On-demand | 0% | Bursty, latency-sensitive, low-volume |
| Reserved Instance / Reserved VM | 30–60% | Predictable steady-state services |
| Savings Plan / Committed Use Discount | 40–70% | Compute volume commitment, more flexibility than RI |
| Spot / Preemptible / Low-priority | 60–90% | Batch jobs, training, CI runners, eval suites; tolerate interruption |
| Provisioned Throughput / PTU | varies | Predictable AI inference load above the 70% utilisation line |

**Kubernetes-specific cost levers.** Three patterns cut the bill the most: **scale-to-zero via KEDA** (non-prod environments, on-demand jobs, low-traffic services); **Karpenter for spot** (node autoscaler bids on spot capacity with diversified instance types); **OpenCost / Kubecost attribution** (per-namespace, per-label, per-pod cost split).

**Integration with FinOps-for-AI.** The same dashboard, two cost models:
- **Classical** workloads attributed by `$/CPU-hour` × `team`/`feature`/`environment` label.
- **AI** workloads attributed by `$/token` × the same labels.

A unified FinOps view rolls both up to the same owners. Splitting them into separate dashboards is how the third dashboard (the consolidated CFO report) ends up wrong.

###### Attribution: the foundation

Without attribution, every cost discussion collapses into blame. With it, every dollar maps to:
- a **team** (support spent $9,400; sales-enablement spent $1,800)
- a **feature** (refund assistant: $0.018/session; contract summariser: $0.42/document)
- a **model** (72% of spend on the premium model handling 18% of requests)
- a **request** (one runaway agent loop: $6.80 for a single customer query)

The gateway is where attribution lands — every request carries `team`, `feature`, `environment`, `request_class`. If the caller doesn't supply them, the gateway rejects the request or enriches it from an identity-to-team mapping.

###### Cost dashboards that get consumed

1. **Alerts with owners** — notify the named budget owner when spend-per-request jumps ≥25% day-over-day, or when premium-model traffic exceeds policy.
2. **Sprint reviews** — bring cost trends into existing delivery ceremonies. Cost becomes a design conversation, not an accounting one.
3. **Soft vs hard limits** — soft limits at 70%/85% of monthly budget alert the owner; hard limits at 100% block or downgrade non-critical traffic. Critical request classes are explicitly exempt.

**Minimum viable dashboard layout**

```
Row 1 (Reliability):  latency p50/p95/p99 · timeout rate · fallback rate
Row 2 (Quality):      eval pass rate · policy violations · sampled hallucination rate
Row 3 (Economics):    cost/1k requests · cost per successful task · tokens in/out · cache hit rate
Row 4 (Routing):      % traffic by model · % by team · % by feature · deprecated-model traffic
```

###### AI / Agents / Skills automation — analysing cloud spending

AI is now used to analyse cloud billing reports, compare actual usage against allocated resources, identify over-provisioned resources, and propose concrete cost reductions. The toolchain: cloud-native billing consoles (AWS Budgets, GCP Budgets & Alerts, Azure Cost Management); multi-cloud benchmarking (Vantage, CloudHealth); container-cost attribution (Kubecost, OpenCost); PR-time cost estimation (Infracost).

The AI's job: turn billing rows into a structured memo with named line items, dollar deltas, named over-provisioned resources, and one or two concrete recommendations — not "cloud is expensive."

**AI rightsizing tools** (CAST AI, Kubecost+AI, AWS Compute Optimizer ML-driven recommendations) propose; humans approve; controllers apply. The pattern that fails: AI auto-applies node-pool changes to production. The pattern that works: AI proposes a PR against the IaC repo; the PR goes through the same review the human-authored PR does.

###### AI / Agents / Skills automation — conversational infra management ("Talk to Your Infrastructure")

**Mental model.** *Chat-ops is a sandbox where Slack is the UI, but the cluster is the blast radius.* The keyboard feels like a DM. The other end is your production fleet.

The pattern is now standard. AWS Q Developer in chat applications lets you run AWS CLI commands from Slack and Teams with IAM and channel guardrails. Azure Copilot scopes its agents to your RBAC and requires explicit confirmation before any write. Google Cloud's Gemini Cloud Assist spans `gcloud`, `kubectl`, and Terraform. Komodor's Klaudia, PagerDuty's SRE Agent, and the k8sgpt MCP server expose the same idea against Kubernetes specifically.

Interactions sit on a spectrum:

- **Read-only Q&A.** *"How many pods are pending in `prod-eu`?"* The agent reads, summarises, never writes.
- **Single write.** *"Scale `checkout-api` to 5 replicas."* The agent proposes a command; a human approves; the platform executes.
- **Multi-step plan.** *"Migrate `orders-db` to the new instance class."* The agent decomposes into a plan, shows it, asks for sign-off on each destructive step.

The non-negotiable across all three: **AI proposes, human confirms, platform executes, and every step is logged.** The agent never holds the credential — the harness does.

![The talk-to-your-infrastructure confirmation ladder — read-only (no prompt, log the query), reversible non-prod write (show the diff, one approver), destructive or prod write (blast-radius preview, two approvers, dry-run first), and multi-step plan (stepwise approval, each destructive step re-confirms), with confirmation rising with blast radius; AI proposes, human confirms, platform executes, and the agent never holds the credential](diagrams/conversational-infra-ladder.svg)

| Action class | Example | Confirmation pattern |
|---|---|---|
| Read-only | `get pods`, `describe deployment` | No prompt; log the query |
| Reversible write (non-prod) | scale replicas, restart pod in dev | Show diff; one approver |
| Destructive or prod write | delete PVC, drop table, change IAM | Show blast-radius preview; two approvers; dry-run first |
| Multi-step plan | DB migration, region failover | Stepwise approval; each destructive step re-confirms |

###### Scoped tool design — one verb per tool

The cheapest mistake is exposing a single `kubectl` tool that takes an arbitrary string. The agent can then do anything kubectl can do.

- **One verb per tool.** `cordon-node`, `drain-node`, `scale-deployment`, `restart-pod` — not `kubectl-exec`.
- **Typed bounds in the schema.** `replicas` is an integer with `minimum: 1, maximum: 20`, not a free string.
- **Enum the verbs.** A `pod-action` tool with `action: enum[restart, describe, logs]` beats a generic shell.
- **Mark destructive tools.** A `destructive: true` flag in the MCP tool annotation lets the harness route them through the two-human approval flow automatically.

###### Per-environment guardrails

| Environment | Approvers required | Allowed verbs | Time-of-day gate |
|---|---|---|---|
| Dev | 0 (agent self-approves) | All | None |
| Staging | 1 | All except `delete --all` | None |
| Prod | 2 distinct humans | Whitelisted only | Block during freeze windows |

###### Scoped MCP tool spec — example

```yaml
name: scale-deployment
description: |
  Set the replica count on a Deployment. Server-side dry-run runs first;
  the actual scale only executes after explicit human approval in chat.
destructive: false
requires_confirmation: true
parameters:
  type: object
  required: [namespace, deployment, replicas, environment]
  properties:
    namespace:
      type: string
      pattern: "^[a-z0-9-]+$"
    deployment:
      type: string
    replicas:
      type: integer
      minimum: 1
      maximum: 20         # hard cap, not a suggestion
    environment:
      type: string
      enum: [dev, staging, prod]
execution:
  dry_run_first: true     # always; agent must show the plan
  approval:
    dev: none
    staging: 1
    prod: 2_distinct_humans
  audit:
    fields: [conversation_id, requester, ai_proposal, approvers, executed_command, exit_code]
```

Four properties make this tool safe: bounded `replicas`, environment-aware approval, mandatory dry-run, and a fixed audit schema.

###### Watch out for

- **Chat agent with cluster-admin.** One prompt injection in a log line gives an attacker `kubectl delete` — scope the agent's service account to the verbs it actually needs.
- **No confirmation for destructive verbs.** "Delete," "drop," "terminate," "--all-namespaces" each require an explicit yes-typed-by-a-human, not a thumbs-up emoji.
- **Same agent across dev and prod.** One channel, one credential, one accident — per-environment isolation is mandatory.
- **Audit trail that logs the command but not the conversation.** You need *who asked, what the AI proposed, who approved, what executed*.

**Takeaway.** *FinOps for AI makes every token answerable to an owner, a feature, and a business purpose. Conversational infra management adds: every destructive verb answerable to a named human who typed yes.*

**Where to look next.** LiteLLM cost controls; Infracost, Kubecost, FinOps Foundation; AWS/GCP/Azure cost consoles; KEDA, Karpenter; Amazon Q Developer, Copilot for Azure, k8sGPT; Vantage, CloudHealth.

**Check your understanding**
1. A prompt change adds 900 tokens of retrieved context per call. At $2/M input tokens and 720,000 calls/month, what is the monthly cost increase?
2. Why is output typically more expensive than input, per token?
3. Name the four attribution dimensions (what every dollar maps to).
4. What four properties make a conversational-infra tool safe?

---

##### Topic 3 — Incident, Request & Support

**In this topic you will:**
- Classify AI incidents using the six-category root-cause taxonomy.
- Walk a diagnostic decision tree to isolate model, data, prompt, or infra failures in the first five minutes.
- Write a runbook template for "AI feature quality degraded."
- Deploy AI diagnostic assistants safely (read-only service accounts, scoped credentials, observable actions, no autonomous remediation).
- Apply the same hypothesis-ranked diagnostic pattern to Kubernetes pod failures **and** to CI/CD pipeline failures.
- Configure routing-confidence thresholds, severity-classification eval rubrics, and HITL patterns for KB authoring.
- Detect AI drift in routing decisions.
- Structure user guides using Diátaxis.

Traditional incidents split into infrastructure, application, and dependency failures. AI incidents add **four more categories** — and the same symptom ("users say answers are wrong") can come from any of them.

> 🏛 **EPAM perspective.** The first place a bounded triage agent should read is the gateway's own evidence stream. EPAM's open-source [DIAL platform](https://chat.lab.epam.com/) emits one unified audit-and-usage log across every provider — who called which model, when, with what cost and result — so an incident responder (human or agent) reconstructs *what changed* from a single governed source instead of stitching together scattered provider consoles. Wire the read-only diagnostic agent's first hypothesis-check to that stream.

###### Root-cause taxonomy

| Category | What changed | Telltale signal |
|---|---|---|
| **Model regression** | Provider or model version updated | `model_version` shifted; eval pass drops after change |
| **Data drift** | Retrieved corpus shape, freshness, or relevance changed | Retrieval hit rate or groundedness drops |
| **Prompt drift** | System prompt, template, or tool description edited | `system_prompt_hash` shifted; behaviour changed at deploy |
| **Infrastructure** | Gateway, cache, queue, auth, network failure | Errors, latency, fallback rate elevated |
| **Context pollution** | Prior turns, summaries, or tool results contaminated context | Long sessions degrade; new sessions fine |
| **Configuration drift** | Routing, allowlist, or quota changed | Traffic shifted between models or providers |
| **Environment / platform change** | Node eviction, cert expiry, DNS record change, IaC drift, state-store degradation | Failure spread across all AI features simultaneously; infra-level errors precede AI-specific signal; `terraform plan` shows unexpected diff; cert expiry 401s on every provider call |

The seventh category is distinctive because it looks like *all AI features broke at once*, which is the opposite of a model-regression incident (usually scoped to one model or feature). Any incident where multiple unrelated AI features degrade simultaneously is an environment-layer incident until proven otherwise.

###### Diagnostic decision tree (compressed)

![The AI-incident diagnostic decision tree — branch first on whether multiple unrelated AI features degraded together (an environment/platform incident: check IaC apply, ArgoCD sync, node drain, cert/DNS, state-store), then on elevated infra errors, a model or model_version change, a prompt-hash or tool-workflow change, and a retrieval change, each routing to its root-cause category](diagrams/incident-diagnostic-tree.svg)

###### Runbook template — "AI feature quality degraded"

**Symptoms:** users report answers are less helpful, less grounded, more hallucinated. Infra error rate normal. Latency may or may not be normal.

**First 5 minutes:**
1. Confirm scope: one feature? one segment? one provider route?
2. Compare current `model_version` to last known-good window.
3. Diff prompt-template hashes against last release.
4. Check eval-trend dashboard for the affected feature.

**Remediation by category:**
- **Model regression** → pin previous model version; re-run evals.
- **Prompt drift** → revert prompt template release.
- **Data drift** → roll back retrieval ranker; freeze index until investigated.
- **Infra** → enable fallback route; reduce concurrency.

**Escalation:** page platform on-call if multiple features affected; involve eval/ML owner if eval scores dropped materially; involve product owner if fallback changes customer-visible behaviour.

**What the on-call engineer needs access to:** distributed traces, gateway route + policy logs, prompt/version history, model/version roll history, eval trend dashboards, retrieval metrics, cost dashboards, feature flags and route override controls.

###### AI / Agents / Skills automation — AI as your first responder

The root-cause taxonomy above needs a human to apply it. That human can be faster with an AI co-investigator on the first three minutes — provided the assistant is bounded by the same principles as any other agent: read-only by default, scoped credentials, observable actions, no autonomous remediation.

**Read-only service accounts for diagnosis bots.** Every in-cluster diagnostic agent (k8sGPT, HolmesGPT, kubectl-ai when wired to a cluster) authenticates as a Kubernetes ServiceAccount. Bind it to a `ClusterRole` with `get`, `list`, `watch` only — never `create`, `update`, `patch`, `delete`. k8sGPT's operator runs strictly read-only; HolmesGPT (operator mode) and kubectl-ai can be wired to write or execute, so bind them to the read-only role explicitly and keep it. Cluster-admin for a diagnostic bot is the same mistake as cluster-admin for a CI runner: convenient until the first incident.

**Integration patterns that work.**

| Pattern | What it gives you | When to use |
|---|---|---|
| **k8sgpt analyze + LLM backend** | One-shot ranked findings across pods, events, ingresses | Daily cluster health sweep; pre-pageable triage |
| **HolmesGPT as Slack bot, alert-triggered** | Auto-investigation on every PagerDuty / AlertManager fire, posts findings to the incident channel | High-volume alert load where on-call needs context before clicking the page |
| **kubectl-ai in the terminal** | Natural-language → `kubectl` command suggestions with manual confirmation | Engineers who run unfamiliar `kubectl` shapes (CRDs, JSONPath queries) |
| **Vendor copilot (Bits AI SRE, Davis, Elastic AI)** | Reasoning over telemetry already in the platform; cross-signal correlation | You already pay for the platform; data lives there anyway |

**Prompt patterns that work for kubectl-based diagnosis.**

- *"What's wrong with this pod?"* + paste of `kubectl describe pod <name>` + last 50 log lines. The most reliable single-prompt shape. Logs capped at ~2,000 characters keeps context lean.
- *"Compare these two pipeline runs."* + the failing run's logs + the last green run's logs. The assistant is good at diffing — give it both sides.
- *"Rank three hypotheses, most likely first, with the kubectl command to confirm each."* Forces the assistant to commit to a falsifiable shape instead of a paragraph of prose.
- *"What did I not give you that would change your answer?"* Surfaces the assistant's missing context — often more useful than the diagnosis itself.

**Escalation rules.** (1) AI proposes; human runs the kubectl — even read-only commands. The act of typing forces the engineer to read the response. (2) No remediation command runs without a human reviewing both the command and the assistant's stated reason. (3) If the assistant repeats itself across two follow-ups, stop and escalate to a human investigator — loops mean it has run out of evidence.

**Sample diagnostic flow — pod stuck Pending.**

1. Alert fires: `Pod payments-api-7f4 stuck in Pending > 5 min`.
2. HolmesGPT (Slack-triggered) runs its read-only toolset: `kubectl get events --field-selector involvedObject.name=payments-api-7f4`, `kubectl describe pod`, `kubectl get nodes`, `kubectl describe pvc`.
3. Assistant posts a ranked list to the incident channel:
   - **H1 (80%):** PVC `payments-data` is Pending; no PV matches `storageClass: gp3-encrypted`.
   - **H2 (15%):** Node selector `node-pool=payments` matches zero ready nodes.
   - **H3 (5%):** ResourceQuota in namespace exhausted.
4. On-call runs H1's confirm command. PVC is Pending. Storage class was deleted in last night's Terraform apply.
5. Human-owned decision: restore the storage class vs. migrate the workload.

**Sample diagnostic flow — CI/CD pipeline failure.** The same hypothesis-ranked pattern that triages a stuck pod also triages a failing pipeline. The input shifts from `kubectl describe` to build logs, test output, and the diff between the last green run and the failing run; the constraint stays the same — the agent reads, ranks, and proposes the confirm command, the human runs it.

1. Alert fires: `pipeline #4281 failed at deploy-staging stage` (or a PR merge is blocked).
2. The diagnostic agent (Claude Code with a CI MCP, GitHub Copilot with `gh run view`, GitLab Duo Pipeline Insights) reads three inputs as a single prompt: the failing stage's log tail (last ~2,000 characters), the last green run's log tail for the same stage, and the diff between the two commit SHAs.
3. Assistant posts ranked hypotheses with the confirm command for each:
   - **H1 (75%):** `terraform plan` exits non-zero on a new `aws_security_group_rule` resource; the provider version was bumped from 5.31 → 5.40 in this PR. Confirm: `grep aws_security_group_rule terraform/*.tf` and check the 5.40 CHANGELOG for `from_port` / `to_port` schema changes.
   - **H2 (20%):** Integration test `test_payments_e2e` timed out at 30s; the new code path adds a synchronous LLM call without a `time_budget` bound. Confirm: `grep -A 5 'def test_payments_e2e' tests/`.
   - **H3 (5%):** Cache miss inflated build time past the job timeout. Confirm: search the runner log for `cache restored from` and compare hash to last green run.
4. On-call runs H1's confirm command. The provider release notes confirm the breaking change. Fix path: pin the provider at 5.31 in this release window; open a follow-up PR for the migration with a `moved` block.

**Prompt patterns for pipeline-failure diagnosis.** The two patterns from kubectl diagnosis above carry over — *"rank three hypotheses with the command to confirm each"* and *"compare these two runs"* (failing vs last-green logs) — plus one for a code change: *"what in the diff between the last green commit and this commit could cause this failure?"* It bounds the search to the actual change; the agent is far better at "explain this diff" than at "find the bug in this codebase."

**Where the AI stops.** The pipeline-failure diagnostic bot runs the same read-only constraint as the cluster diagnostic bot: it reads logs, runs `gh run view`, opens linked source files; it does not push commits, retry jobs, or merge PRs. A retry that masks the underlying failure costs the team the next incident, not this one — the human-typed retry forces a moment of judgement.

###### AI / Agents / Skills automation — the ticket pipeline (triage, routing, KB authoring)

The ticket pipeline is itself an AI system. Every category suggestion, severity classification, routing decision, and KB draft is a model inference — with the same five failure modes from the Wide preamble.

**LLM-powered support workflows.** ServiceNow Now Assist, Jira Service Management's Rovo agents, Zendesk AI, Freshservice Freddy, PagerDuty AIOps, BigPanda, and Moogsoft now sit between the user who files a ticket and the engineer who fixes it. They categorise, route, summarise, draft KB articles, and group alerts.

**Mental model.** *The AI is a tireless L1 with confident wrong answers.* It will categorise 100% of tickets in seconds — including the 8% it categorises wrongly while sounding sure. It will draft a KB article from three resolved tickets — and silently merge a network fix and a permissions fix into one "solution".

| Stays human (always) | Safe to suggest, human accepts | Safe to automate at high confidence |
|---|---|---|
| P1 severity assignment | Severity P2-P4 suggestion | Auto-tagging, language detection |
| Auto-closing as "duplicate" | Routing to team (>90% confidence) | Ticket summary for shift handoff |
| Publishing a KB article | KB article *draft* | Alert deduplication and grouping |
| Setting customer commitments | Suggested priority based on impact + urgency | Detecting sentiment and PII |
| Final categorisation of a security or compliance ticket | Suggested category + sub-category | Linking related tickets and incidents |

**Routing-confidence thresholds.** Modern ITSM AI returns a confidence score with every suggestion. Industry defaults land at 60% — fine for low-stakes tagging, dangerous for routing. Set tiered thresholds in platform policy, not a vendor console where they drift:

| Stage | Auto-execute threshold | Below threshold |
|---|---|---|
| Language / sentiment detection | ≥ 70% | Default to English, no sentiment flag |
| Category + sub-category | ≥ 80% | Show top 3 suggestions, human picks |
| Team routing | ≥ 90% | Human triage queue with AI rationale visible |
| Severity (P2-P4) | Suggest only, never auto-set | Human triage, suggestion shown |
| Severity P1 | Never auto-set | Human triage, page on-call |
| Duplicate detection / auto-close | ≥ 95% **and** same root cause hash | Link as "related", do not close |

The "show top 3 with AI rationale" pattern preserves human authority while keeping AI's pattern-matching value.

**Severity-classification eval rubric.** Score the AI's severity calls weekly on a stratified sample of 100 tickets — 25 from each priority bucket — by re-asking three humans to label them blind. Track: **agreement rate** ≥90%; **over-prioritisation** tolerable up to 8%; **under-prioritisation** hard cap at 2%; **politeness bias check** — filter the sample for calm-language-but-high-impact tickets; under-prioritisation in this slice above 5% means the model is reading tone instead of impact.

**Human-in-the-loop pattern for KB authoring.** AI drafts → SME approves → platform publishes. (1) AI scans resolved tickets weekly, clusters by symptom + resolution hash, proposes 5–10 KB topics ranked by ticket volume. (2) AI drafts each article. (3) Named SME for the relevant tier reviews against a 5-item checklist: every CLI/config reference verified, every step reproducible in lab, no merged root causes, no invented product features, source tickets all genuinely covered. (4) SME edits or rejects; edits flow back to the model team as preference signal. (5) Approved articles publish with an `ai_drafted: true` flag and the SME's name in the byline. No bypass for "low-risk" content.

**Telemetry per ticket-stage.** Minimum schema per ticket: `ai_suggested_category` + `ai_confidence` (baseline for drift detection); `final_category` + `was_changed_by_human` (override signal — the gold-standard label); `ai_suggested_priority` + `human_set_priority` (detects politeness bias); `ai_suggested_team` + `final_team` + `time_to_correct_route` (false-routing rate and recovery cost); `kb_article_id` + `kb_drafted_by_ai` + `sme_approver` (provenance for every published article); `model_version` + `prompt_template_hash` (correlates behaviour with version).

**Detecting AI drift in routing.** Compute week-over-week routing-change rate per category: of tickets the AI auto-routed last week, what fraction would it route to a different team this week given identical text? A baseline of 2–3% is normal model variance. Sustained drift above 8% for a category triggers a model review. Pair with override rate by category: if human overrides exceed 20% over a rolling 30 days, pull the AI back to suggest-only mode until retrained.

###### User Guides Creation & Sharing

User guide creation and distribution sit downstream of KB authoring. The pattern is the same: structured ground truth in, prose out, named SME approval before publication, `ai_drafted: true` flag on the published artefact.

**The structuring rule: Diátaxis.** Diátaxis splits technical documentation into four modes — **tutorial** (learning-oriented, a guided first run), **how-to** (task-oriented, the recipe for one job), **reference** (information-oriented, the lookup), **explanation** (understanding-oriented, the *why*). The value for AI KB authoring is not the labels — it is that the framework forces the AI drafter to commit to one mode per article. A prompt of "draft a KB page on backup restoration" produces a documentation paragraph that satisfies none of the four; "draft the how-to for restoring an RDS snapshot, assuming the reader already knows what RDS is" produces a usable page.

![The Diátaxis 2x2 — tutorial (learning-oriented, a guided first run) and how-to guide (task-oriented, the recipe for one job) on the practical row; explanation (understanding-oriented, the why) and reference (information-oriented, the lookup) on the theoretical row; studying/acquisition versus working/application across the columns — the framework forces the AI drafter to commit to one mode per article](diagrams/diataxis-quadrant.svg)

**Tooling — pick where the team already reads.** Notion AI drafts pages from prompts and synthesises across linked workspace pages. Confluence AI (Atlassian Intelligence) drafts KB articles directly from resolved Jira tickets. Glean indexes the org's full source set (Slack, Drive, Confluence, GitHub) and answers with citations across all of them. GitBook AI is the developer-doc-shaped option.

**Ranking watch-out.** Articles flagged `ai_drafted: true` must never outrank a human-authored article on the same topic. Rank by `last_sme_review_date`, not recency — otherwise a fresh AI draft buries a vetted runbook the day it ships.

**Takeaway.** *AI incidents are multi-disciplinary earlier than conventional incidents. Runbooks must assume that on the first page — and must include an environment-layer check before diving into AI-specific root causes. The AI that helps you triage tickets is itself an AI feature — drift in routing is a real signal.*

**Where to look next.** incident.io, FireHydrant, PagerDuty AI, Datadog LLM, Grafana ML; k8sGPT, kubectl-ai, Amazon Q Developer; Google SRE Ch. 14 Managing Incidents, Atlassian severity levels, SRE Workbook On-Call, PagerDuty runbook guide, Atlassian playbook how-to; ArgoCD sync health, External-DNS, cert-manager Prometheus metrics.

**Check your understanding**
1. Name the seven root-cause categories for AI incidents. Which one is distinctive because it degrades *all* AI features simultaneously?
2. Users report wrong answers but infra metrics are green. What are the first three things you check?
3. How does `model_version` in telemetry help distinguish model regression from prompt drift?
4. Why must a diagnostic bot's service account be bound to a read-only ClusterRole?
5. Your AI ticket-routing override rate exceeds 20% for a category. What does platform policy require?
6. Multiple AI features fail simultaneously at 02:00. The on-call rule is "environment-layer incident until proven otherwise." What three environment checks do you run in the first two minutes?

---

##### Advanced — Topic 4: Post-Release Support (selective)

**In this topic you will:**
- Design the grounding contract that ties every AI-drafted artefact to a verifiable source.
- Implement diff-then-summarise as the default release-doc pattern.
- Segment changelogs by audience (engineers / customers / compliance).
- Validate Mermaid / Structurizr diagrams via round-trip before publishing.
- Configure an architecture-diagram drift check in CI.
- Gate AI-generated documentation through a draft → SME-reviewed → published promotion gate.

**Mental model.** *The release doc is a derived artifact, and the AI is its compiler. A compiler that invents source code is broken. An AI that invents commits, services, or dependencies is broken in the same way.* You ship the input (git log, terraform plan, kubectl snapshot) and the AI shapes it into a changelog, a diagram, or a runbook. If the input is not linked, the output is fiction.

> 🏛 **EPAM perspective.** A grounded, SME-gated release artefact is what the *Governed* level of EPAM's AI-SDLC Maturity framework looks like for documentation — output that is tracked, traceable to a source, and reviewed before it ships, not generated and forgotten. The draft → SME-reviewed → published gate in this topic is the operational form of that maturity step; the framework lives on [EPAM LEAP](https://leap.epam.com/sp/ai-maturity-program/framework).

###### The three release artefacts and their ground-truth sources

| Artifact | Ground-truth source the agent must read | What "drift" looks like |
|---|---|---|
| Changelog / release notes | Git log between two tags + linked PR descriptions + JIRA IDs | A bullet that paraphrases a commit that does not exist; a "performance improvement" that was actually a revert |
| Architecture / topology diagram | `terraform show -json`, `kubectl get -o yaml`, Backstage catalog, Structurizr DSL | A queue shown in the diagram that was deleted six sprints ago; a microservice with no matching Deployment |
| Runbook / troubleshooting guide | Alert spec + the diagram + last 90 days of incident timelines | A "restart the cache" step pointing at a service that now runs as a sidecar |
| IaC rollback artefact | `terraform plan` output + current state snapshot + annotated diff of the release's infra changes | A rollback step that lists resource `destroy` without accounting for downstream dependencies; a "revert to previous state" that doesn't name the state file version |

**IaC rollback as a release artefact.** Every release that includes a Terraform or Helm change must ship with a machine-readable rollback plan. The agent produces it from the `terraform plan -out=release.plan` artefact: run `terraform plan -destroy` against the release-specific resource set, annotate which resources have downstream consumers, and flag any resource that cannot be independently reversed. The rollback plan is stored alongside the release tag in the artefact registry and becomes the on-call's first tool in a post-release environment incident. The human approves the rollback decision; the agent provides the annotated plan.

The pattern across all three is **read from a system of record, do not summarise from training-data memory**. The agent's prompt includes the SHA range, the plan file, or the cluster snapshot — and the published artifact carries the same identifier so a reader (and a CI job) can verify it.

###### The grounding contract

Every AI-drafted release artifact carries the ground-truth identifier the agent read. Without it, you cannot reproduce, diff, or audit the draft.

| Artifact | Grounding payload attached to the draft | Verification step |
|---|---|---|
| Changelog entry | `since_sha`, `until_sha`, list of merge commit SHAs, JIRA keys | CI re-runs `git log since..until` and checks every bullet maps to a SHA in the range |
| Architecture diagram | `terraform show -json` state hash + `kubectl get -o yaml` snapshot hash | CI re-exports the diagram from current state and diffs against the published one |
| Runbook step | Alert spec ID + diagram version + linked incident postmortem IDs | SME review confirms the cited postmortem actually describes the failure mode |

If the agent cannot cite a SHA, a plan, or a snapshot for a claim, that claim does not go into the doc. The pre-tool hook's job is to refuse a draft that has un-cited claims.

###### Diff-then-summarise, not summarise-then-diff

The naive pattern is: feed the agent two snapshots, ask "what changed?", publish. The agent invents differences it half-remembers. The correct pattern is: compute the diff in code (git, terraform, kubectl diff), feed the agent the diff, ask it to *group and explain* — not to discover. The agent never sees the two states independently. It only ever sees the structured change.

![The grounded release-doc pipeline — ground truth (git log, terraform plan, kubectl snapshot) is diffed in code, the AI groups and explains only the structured diff and never the raw states, every claim cites a SHA/plan/snapshot, and a draft reaches published only after a named SME signs; the broken summarise-then-diff path hands the AI two raw snapshots and it invents differences](diagrams/grounded-release-doc.svg)

###### Changelog audience segmentation

One commit produces three entries from three prompts against the same SHA range:

- **Engineers** — SHA, conventional-commit type, breaking-change flag, file paths. Generated by `git-cliff` or `conventional-changelog`, AI used only for grouping.
- **Customers** — written from the PR description's "user impact" section, never from the commit message. AI rewrites in product voice. If the PR has no user-impact section, the entry is empty by design.
- **Compliance** — touched control IDs (SOC 2, ISO 27001), changed IaC modules, secret-rotation events. AI extracts; a human signs.

###### Mermaid / Structurizr round-trip validation

A diagram is valid only if `render(parse(text)) == text`. Wire round-trip into CI so a Mermaid block with a syntax error or orphaned node fails the build before review.

###### CI step — architecture-diagram drift check

```yaml
- name: regenerate-diagram-from-live-state
  run: |
    terraform show -json tfplan.bin > state.json
    kubectl get all,ingress,svc -A -o yaml > cluster.yaml
    ./tools/state-to-structurizr.sh state.json cluster.yaml > current.dsl
    structurizr-cli export -workspace current.dsl -format mermaid \
      -output current.mmd

- name: diff-vs-published
  run: |
    diff -u docs/architecture/current.mmd current.mmd > drift.patch || true
    if [ -s drift.patch ]; then
      echo "::warning::diagram drift detected"
      gh pr comment "$PR" --body-file drift.patch
      exit 1
    fi

- name: mermaid-roundtrip
  run: npx -y @mermaid-js/mermaid-cli -i current.mmd -o /tmp/out.svg
```

###### The promotion gate

`status: draft` (AI-written, grounded, syntactically valid) → SME-reviewed (a named human approves) → `status: published`. The platform refuses to publish an artifact still in `draft`. Ungated AI-generated content is a regression risk: yesterday it was wrong about one service; today it is wrong about ten, and no-one reads it carefully enough to notice.

###### Watch out for

- **Changelogs that paraphrase commit messages without grouping by audience.** Engineers want the SHA and the breaking-change flag; customers want "what changed for me"; compliance wants "which controls did this touch" — one blob serves none of them.
- **Diagrams that drift from reality.** If the diagram is not regenerated on every merge to `main`, treat it as out of date by default.
- **"Auto-generated documentation" no-one reads.** The fix is audience segmentation and a promotion gate, not more prose.
- **Hallucinated dependencies.** Pin the dependency list to a real source — Backstage relations, OpenTelemetry service map, the helm chart — and have the agent quote, not paraphrase.
- **Release with an infra change and no IaC rollback plan.** Application rollback (revert the image tag) and infrastructure rollback (restore prior resource state) are separate operations that must both be present in the on-call's toolkit. An AI-drafted runbook that covers the application layer and omits the IaC layer is incomplete — and incomplete runbooks fail at 02:00.

**Takeaway.** *AI-drafted release artefacts are valuable only when they cite ground-truth sources and pass through a named-SME promotion gate. Every release that changes infrastructure must ship with a machine-readable IaC rollback plan alongside the application rollback steps. Ungated AI prose is a regression risk that compounds release over release.*

**Where to look next.** SRE Workbook On-Call, PagerDuty runbook guide, Atlassian playbook how-to; Mermaid, PlantUML, Structurizr, diagrams.net, mingrammer Diagrams; Conventional Commits, release-please, semantic-release, GitVersion; `terraform plan`, `terraform show`, ArgoCD rollback.

**Check your understanding**
1. Name the four release artefacts and the ground-truth source the agent must read for each.
2. Why is "diff-then-summarise" the correct pattern instead of "summarise-then-diff"?
3. Your changelog generator outputs one blob for all audiences. What three audiences should it be segmented for, and what does each want?
4. What does the promotion gate refuse to publish, and why?
5. A release included a Terraform change. The post-release health check is red. What is the on-call's first tool, and what does it contain?

---

##### Topic 5 — Operational Improvement

**In this topic you will:**
- Configure a postmortem-drafting agent that role-masks individuals and surfaces systemic themes.
- Loop a migration agent across release notes → grep call sites → migration PR → test gate.
- Run a CVE-patching loop with the rebuild + re-scan + test gate as non-negotiable.
- Apply the IaC-generating-agent deep safety controls (protected-path policy, plan-apply split, drift detection).
- Apply the agent-in-CI safety controls (pre/post hooks, scoped permissions, kill-switch, dry-run).
- Summarise incoming request streams to surface recurring patterns.
- Track the five KPIs for the operational-improvement loop.
- Name the human-owned decisions in this loop.

**Mental model.** *AI compresses the work. It does not shift the accountability.* A postmortem agent drafts 80% of a narrative in 15 minutes; the human who signs it still owns whether the contributing factors are honest. A migration agent opens a Terraform-provider upgrade PR overnight; the engineer who merges it still owns whether the call sites match the new API. A CVE-patching loop swaps a base image and re-scans; the on-call still owns whether the image runs the application correctly.

###### The three sub-loops

| Loop | Safe to delegate to AI | Stays with the human |
|---|---|---|
| Postmortem | Timeline reconstruction; first-draft narrative; action-item phrasing; theme-mining across 20+ postmortems | Five Whys facilitation; whether the cause is honest; ship/no-ship; anything that touches a named person |
| IaC migration | Reading release notes; grepping call sites; drafting `moved` blocks; opening the PR; running tests | Approving the merge; deciding what to defer; state surgery on production resources |
| CVE patching | Trivy/Grype/Snyk report parsing; Dockerfile diff (base bump, version pin, multi-stage rewrite); rebuild + re-scan + test loop until CVE is gone | Approving the merge; deciding when a CVE is acceptable risk; deciding whether to swap libraries silently |

Three failure modes specific to this loop: postmortems that name individuals (off-the-shelf LLMs default to "who deployed the change" — mask usernames to roles before the AI sees the data, or blameless culture collapses on the first incident); migration PRs that bump a version line but not the call sites (Renovate/Dependabot do the version, the agent must also `grep` for usages — gate on a passing test suite, not on "PR opened"); and CVE patches that silently swap libraries (`python:3.12-alpine` instead of `python:3.12` can drop OS-CVE counts by 80% and break musl-incompatible wheels in the same diff).

> 🏛 **EPAM perspective.** The operational-improvement loop is how a team reaches the *Codified* level of EPAM's AI-SDLC Maturity framework: every recurring incident becomes a version-controlled runbook, playbook, or agent spec that humans and agents reuse, rather than a fix relearned each time. AI drafts the postmortem and the migration PR; the codified asset is what the human signs and keeps.

###### Postmortem-drafting agent

**Input contract:** structured timeline JSON (from incident.io, FireHydrant, Rootly) + transcripts of bridge calls + linked PRs and PagerDuty pages.

**Output contract:** a blameless narrative with named contributing factors (process gap, monitoring gap, tool limitation) and *no named individuals*. Action items phrased systemically: "Update the runbook" not "train the engineer."

Three design choices that matter:

- **Role masking at ingest.** Replace `@alice` with `commander`, `@bob` with `deployer` before the model sees the transcript. Names in the input become names in the output.
- **Acceptance prompt.** End the system prompt with the explicit constraint: *never name individuals; describe roles and decisions only.*
- **Theme mining.** Run a second pass across the last 20+ postmortems to surface systemic patterns — "deploys after 17:00 produced 60% of high-severity incidents this quarter." This is where AI outperforms humans by an order of magnitude.

The agent is a **drafter**, not a decision-maker. The Five Whys still belongs to humans.

###### Migration agent (Terraform providers, Helm charts)

Loop: read release notes → grep call sites → generate migration PR → gate on tests. For a Terraform provider upgrade, the agent fetches the CHANGELOG between the pinned version and target, identifies breaking changes, runs the equivalent of `grep -r 'resource "aws_'` against the repo, rewrites each call site (including `moved` blocks for renamed resources to preserve state), and opens a PR. The PR merges only when `terraform plan` is clean and the integration test suite passes. For Kubernetes API deprecations, the agent runs Pluto/kubent against the manifest tree, identifies deprecated APIs for the target version, and applies `kubectl convert`-equivalent rewrites. The anti-pattern to gate against: a PR that updates the version constant but not the call sites.

###### CVE-patching loop (Docker image library updates)

Trivy/Grype/Snyk Container report → AI proposes Dockerfile patch (base-image bump, library pin, multi-stage rewrite) → rebuild → re-scan must show CVE gone → test suite must pass → human approves → merge → SLSA/in-toto provenance attached to the patched image. The rebuild + re-scan + test gate is non-negotiable. A CVE patch that swaps `python:3.12` for `python:3.12-alpine` may eliminate 80% of OS CVEs and silently break musl-incompatible wheels. The agent is allowed to suggest the swap; only a green test run is allowed to ship it.

###### Agent-in-CI safety controls (six generic + five workflow-specific)

Agents that write code, file PRs, or modify infrastructure inside CI are a new class of automation. Six generic controls:

1. **Scoped permissions** — least privilege, *documented*. An admin token "because it is easier" recreates the supply-chain risk this discipline exists to prevent.
2. **Audit trail of every bot action** — who triggered it, what it changed, when.
3. **Pre-tool hook** — runs *before* the agent's tool call. Validates the request against policy: file allowlist, command pattern, scope check.
4. **Post-tool hook** — runs *after* the call. Validates the effect: did the change touch protected paths, exceed size limits, alter secrets?
5. **Kill-switch** — one toggle that disables the bot quickly. **Test it.** A kill-switch never invoked in a test is folklore.
6. **Dry-run mode** — for the first weeks, the agent proposes changes but does not commit. A real reviewer compares proposed vs accepted.

```yaml
- name: pre-tool-hook
  if: contains(steps.agent.outputs.tool, 'apply')
  run: |
    ./tools/validate-scope.sh "${{ steps.agent.outputs.target }}"
    ./tools/check-allowlist.sh "${{ steps.agent.outputs.target }}"

- name: agent-tool-call
  run: ./tools/run-agent.sh

- name: post-tool-hook
  run: |
    ./tools/diff-vs-policy.sh
    ./tools/check-secrets.sh
```

Hooks are how policy becomes enforcement. **A policy that does not run on every relevant invocation is documentation, not control.**

**When the agent edits CI config itself**, five additional controls apply:

1. **CODEOWNERS on CI paths.** Pin `.github/workflows/*`, `.github/actions/*`, `Jenkinsfile`, `.gitlab-ci.yml`, and Tekton/Argo manifests to a specific reviewer group.
2. **Scoped `GITHUB_TOKEN` permissions, declared at the job level.** Set the org-wide default to `contents: read` and forbid workflow-level `permissions: write-all`.
3. **Refuse `pull_request_target` + checkout-of-head.** OWASP CICD-SEC-4 (Poisoned Pipeline Execution) lands most often through `pull_request_target` workflows that check out the fork's HEAD.
4. **OIDC, not long-lived secrets.** Cloud auth in workflows must use OpenID Connect federation. The runner mints a short-lived JWT; the cloud trust policy validates the `sub` claim.
5. **SLSA provenance on AI-generated build steps.** Sign with Sigstore (`cosign`) keylessly via the workflow's OIDC token.

**Self-re-validating workflow snippet.** When an agent edits a workflow, the next run on the PR branch re-validates itself before doing anything else:

```yaml
name: ci
on:
  pull_request:
    paths: ['.github/workflows/**', '.github/actions/**']

permissions:
  contents: read

jobs:
  guard:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11  # v4.1.1
      - name: Lint workflows
        uses: rhysd/actionlint@v1.6.27
      - name: Audit for PPE + injection
        run: zizmor --min-severity high .github/workflows/
      - name: Block disallowed triggers
        run: |
          ! grep -RE '^\s*-?\s*pull_request_target' .github/workflows/
      - name: Require permissions block
        run: |
          for f in .github/workflows/*.yml; do
            grep -q '^permissions:' "$f" || { echo "::error file=$f::missing permissions:"; exit 1; }
          done
      - name: Verify all actions pinned to SHA
        run: |
          ! grep -REn 'uses:\s+[^ ]+@(main|master|v[0-9]+)\s*$' .github/workflows/

  build:
    needs: guard
    permissions:
      contents: read
      id-token: write
      attestations: write
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11
      - uses: aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502
        with:
          role-to-assume: arn:aws:iam::123456789012:role/ci-build-${{ github.ref_name }}
          aws-region: eu-west-1
      - run: ./build.sh
      - uses: actions/attest-build-provenance@v1
        with:
          subject-path: 'dist/*'
```

`guard` runs first and blocks every other job. The agent cannot ship a workflow that disables `guard` — the disabling diff is what `guard` rejects.

###### IaC-generating agent deep safety controls

The pre/post hook pattern collapses for IaC the moment you let the agent run `terraform apply` or `kubectl apply` directly. The split between **plan** and **apply** is the safety mechanism — pre-hooks gate *plan*, post-hooks gate *apply*, and a human signs the gap.

| Phase | Scanner | What it catches |
|---|---|---|
| Pre-hook (before agent writes) | provider schema (`terraform validate`), `kubeconform` | Hallucinated resources, invalid `apiVersion` |
| Pre-hook (on agent output) | `tflint`, `hadolint`, `kube-score`, `helm lint` | Style, deprecated APIs, missing tags, root user, missing resource limits |
| Pre-hook (on agent output) | `checkov`, `trivy config` | Misconfigurations: open security groups, unencrypted storage, public buckets |
| Pre-hook (on agent output) | `gitleaks`, `trufflehog` | Secrets in plaintext |
| Plan generated | `checkov -d` against `terraform plan -out` JSON | Catches misconfigs that only show up after variable interpolation |
| Post-hook (after apply) | drift detection (`terraform plan` against live state), policy replay | Drift between AI-proposed and actually applied state |

**Protected-path policy.** Three classes of paths get harder rules: `terraform/prod/**`, `helm/*/values-prod.yaml`, `**/Dockerfile` require two human reviewers and block agent auto-merge; `**/iam/**`, `**/secrets/**`, `**/network/**` require a security reviewer (agent may propose, never approve); anything matching the `state-backend` module is forbidden to the agent — state-locking config is human-owned. Encode these as `CODEOWNERS` plus a branch-protection rule that the bot's token cannot satisfy.

**Example pre-hook config for a Terraform-writing agent.**

```yaml
# .agent-hooks/pre-tool.yaml
on_tool: [terraform_write, helm_write, dockerfile_write]
sequence:
  - id: schema-validate
    run: terraform validate
    fail_fast: true
  - id: style
    run: tflint --recursive --minimum-failure-severity=warning
  - id: misconfig
    run: trivy config --severity HIGH,CRITICAL --exit-code 1 .
  - id: policy
    run: checkov -d . --framework terraform --soft-fail-on LOW
  - id: secrets
    run: gitleaks protect --staged --redact
  - id: cost-tag-check
    run: ./policy/require-tags.sh team feature env cost_center
  - id: plan-only
    run: terraform plan -lock=true -out=tfplan
    env:
      AWS_ACCESS_KEY_ID: ${{ secrets.PLAN_ROLE_ACCESS_KEY }}  # read-only role
  - id: plan-scan
    run: checkov -f tfplan.json --framework terraform_plan
deny_on_fail: true
```

The `PLAN_ROLE_ACCESS_KEY` maps to a cloud role with `Describe*`, `Get*`, `List*` only — the agent literally cannot apply, even if a prompt injection tries to. Apply runs as a separate job, triggered by a maintainer comment, against a different role.

**Preventing drift between proposed and applied state.** Three controls in sequence: (1) **lock the plan** — `terraform plan -out=tfplan` is the artefact reviewers approve; apply runs `terraform apply tfplan`, never against a freshly re-planned tree; (2) **state-locking required** — the agent's pre-hook refuses to run plan if the backend block has `lock = false`; (3) **post-apply drift check** — a nightly job runs `terraform plan` against `main` and opens an incident on any diff.

The pattern compresses to a slogan: **plan in the bot's blast radius, apply in the human's.** The bot can write infinite Terraform; the bot cannot move infrastructure.

![The IaC plan/apply safety split — the agent reads, plans (terraform plan -out=tfplan on a read-only role), and opens the PR inside its blast radius, while a human reviews the locked plan, approves, and runs terraform apply on a separate role; a human signs the plan-to-apply gap](diagrams/plan-apply-split.svg)

###### Incoming request summarising

The incoming request summarising activity sits one layer above the migration and CVE loops: analyse the last 30 days of incoming requests/incidents, cluster by symptom + resolution, surface recurring patterns, propose KB/runbook backlog items. The AI is the analyst; the platform engineer picks which patterns get a runbook. The output of this loop feeds Topic 3 (runbook authoring) and Topic 4 (KB authoring).

###### KPIs for the operational-improvement loop

| KPI | What it measures | L3 target |
|---|---|---|
| Time-to-postmortem-draft | Incident close → reviewable draft ready | < 30 min |
| Postmortem-to-publication lag | Draft ready → published with action items | < 5 business days |
| Migration PR pass rate | % of agent-opened migration PRs that pass tests on first run | > 70% |
| CVE-to-patched-image lag | CVE published → image with fix in registry | < 7 days for High/Critical |
| Action-item closure rate | % of postmortem actions closed within their due date | > 80% |

###### Human-owned decisions in this loop

Three never delegate to AI: whether a contributing factor is honest; whether a migration is safe to merge in this release window; whether a CVE is acceptable risk to defer. The agent drafts; the human signs.

**Takeaway.** *AI compresses postmortem-drafting, IaC migrations, and CVE patching by an order of magnitude — but the accountability for "is this honest", "is this safe to merge", and "is this acceptable risk" stays with the human. Plan in the bot's blast radius, apply in the human's.*

**Where to look next.** Dependabot, CodeRabbit; incident.io, FireHydrant, PagerDuty AI; Claude Code, Copilot CLI, Cursor, Aider; Renovate, Checkov, Trivy, KICS, Snyk Container, Grype, Docker Scout, Sigstore, SLSA, in-toto; Google SRE Ch. 15 Postmortem Culture, Atlassian blameless postmortem templates, PagerDuty postmortem template.

**Check your understanding**
1. What does "role masking at ingest" mean and why is it non-negotiable for a postmortem agent?
2. The agent opens a migration PR that bumps a version line but doesn't update call sites. What CI gate would catch this?
3. A CVE patch swaps `python:3.12` for `python:3.12-alpine`. Why is this risky even though it drops 80% of OS CVEs?
4. Which three classes of paths require human review before agent auto-merge, and which class is forbidden to the agent entirely?

---

##### Expert — Topic 6: Model Serving (lightly)

**In this topic you will:**
- Treat serving a model as hosting a stateful, memory-hungry service — not a stateless API.
- Decide, in one rule, whether to self-host a model or call a hosted endpoint through the gateway.
- Budget the two latency numbers a model request actually has (TTFT and ITL).
- Plan for cold start as a failure mode, not an afterthought.

This topic is deliberately short. Most teams running a cloud platform do **not** train or self-host models — they call a hosted model through the gateway (DIAL) and govern it as one more workload. Read this so you can hold the conversation with a team that *does* self-host, and so you recognise when "call the hosted model" is the right answer (it usually is).

> 🏛 **EPAM perspective.** EPAM's open-source [DIAL platform](https://dialx.ai/) brokers requests across hosted providers and self-hosted endpoints behind one API — so a team can start on a hosted model and move to a self-hosted one later as a routing-config change, not an application rewrite.

**Mental model.** *Serving a model is hosting a stateful, memory-hungry service — not a stateless API.* A web service scales by adding cheap pods behind a load balancer; each request is independent and CPU/memory tell you when to scale. A model replica holds gigabytes of weights plus a growing **KV-cache** of every active conversation, so one more concurrent request competes for finite GPU memory with every request already in flight. This is why an inference service scales on queue depth and KV-cache pressure (Topic 1), not CPU — whether you self-host or let a hosted provider hide the GPUs behind a tokens-per-minute ceiling.

| Dimension | Stateless web service | Model inference service |
|---|---|---|
| Unit of work | One request, fixed CPU + memory | One request *and* its KV-cache, which grows token by token |
| Latency shape | One number (round-trip) | Two numbers — **TTFT** (time-to-first-token) and **ITL** (inter-token-latency) |
| Scaling signal | CPU %, memory %, RPS | Queue depth, tokens/sec, KV-cache utilisation, p95 TTFT |
| Cold start | 1–5 s container pull | 30 s–5 min to load weights and warm the cache |

###### Self-host or call a hosted endpoint — the one rule

A hosted API (OpenAI, Anthropic, Google, Azure, Bedrock — reached through the gateway) is a managed runtime: you pay per token, the provider owns the GPUs, batching, and warm-up. Self-hosting an open-weight model on a runtime like **vLLM** or **Hugging Face TGI** gives you control over batching, quantisation, and data residency — at the cost of running a GPU fleet. The decision rule: **self-host only when (a) you have ≥70% steady GPU utilisation to amortise the fleet, (b) you need open-weight models or fine-tunes, or (c) data-residency forbids egress. Otherwise the hosted endpoint behind the gateway is cheaper and simpler through year one.** For most teams the honest answer is "call the hosted model through DIAL and move on."

###### The two-number latency budget

A generation request has two latency numbers, not one. **TTFT** (time-to-first-token) is dominated by *prefill* — processing the whole prompt in one pass to build the KV-cache. **ITL** (inter-token-latency) is dominated by *decode* — generating one token at a time. A 4,000-token retrieval-augmented prompt that returns 100 tokens spends most of its wall-clock in prefill, so a long retrieved context hurts TTFT far more than a long answer does. Budget the two separately: a chat UI cares about TTFT (the user waits for the first word); a batch summariser cares about total ITL.

![A generation request's two latency numbers — prefill processes the whole prompt to build the KV-cache and ends at the first token (TTFT), then decode emits one token at a time with each gap being ITL; a long retrieved context inflates prefill and hurts TTFT, so a chat UI budgets TTFT while a batch summariser budgets total ITL](diagrams/ttft-itl-latency.svg)

###### Cold start is a failure mode, not an afterthought

A model replica is slow to start: pulling a 10–40 GB image, loading weights to host RAM, transferring them to GPU memory, and warming the cache can take 30 s to 5 min — versus 1–5 s for a stateless container. The default that handles steady state is `minReplicaCount ≥ 2` and never scale-to-zero on a user-facing route; a sentinel warm-up prompt before the readiness gate opens covers the rest. Reactive autoscaling on queue depth lags a predictable spike by 1–3 minutes, so pre-warm on a schedule ahead of a known peak.

**Takeaway.** *Serving a model is hosting a stateful service: scale on queue depth and KV-cache pressure, budget TTFT separately from ITL, and plan cold start as a failure mode. But most platform teams should not self-host at all — call a hosted model through the gateway and spend the saved effort on reliability and support.*

**Where to look next.** DIAL, LiteLLM, Portkey (gateway-proxy a hosted endpoint); vLLM, Hugging Face TGI, NVIDIA Triton, Ollama (self-hosting runtimes); KEDA, NVIDIA GPU Operator (autoscaling GPU workloads).

**Check your understanding**
1. Why does autoscaling on CPU fail for a model inference workload?
2. State the one rule for self-hosting a model instead of calling a hosted endpoint.
3. A 4,000-token prompt returns 100 tokens. Which phase dominates wall-clock — prefill or decode — and what does that imply about cutting TTFT?
4. Why is `minReplicaCount ≥ 2` the default for a user-facing inference route?

---

##### Topic 7 — Release, Metadata & Lifecycle Management

**In this topic you will:**
- Treat a model release as a contract change with users — bundled as four artefacts that must move together.
- Enforce the bundle at the gateway: pin-or-reject, alias resolution, deprecation with grace.
- Produce a gateway version record sufficient for EU AI Act logging (Article 12) and the Article 19 ≥6-month retention duty.
- Coordinate model approval, deprecation calendars, and data-classification policy as governance artefacts the gateway consumes.
- Apply GitOps (ArgoCD / Flux) to release-as-Git-event for the AI bundle.
- Run progressive delivery (Argo Rollouts / Flagger) with eval-gated rollback.
- Pick a deployment strategy (recreate, rolling, blue-green, canary, shadow) by blast radius and observability maturity.
- Design a golden-path template (Backstage + Crossplane) for the AI-feature shape.
- Manage model cards and feature-flag rollout patterns.
- Spec the **release-pack drafting agent** that assembles the four-artefact bundle, drafts the changelog, gates the promotion, and writes the honest README.

###### Agents that run inside this topic

Release management at L3 is centred on one agent that touches every promotion: the **release-pack drafting agent**. The four-artefact rule that follows is the *output schema* of that agent, not only a definition learners memorise. The agent:

- **Reads** the candidate bundle (model snapshot, prompt version, retrieval-index version, eval-suite version) from the registry and the prompt repo.
- **Drafts** the changelog by diffing the candidate against the previous bundle — naming which artefact changed, which evals moved, and which cost line shifted. Operates under a *grounding contract* — every claim in the changelog must link back to a span in the eval run or a diff in the bundle.
- **Drafts** the honest README — what the new bundle improves, what it regresses, what it does not address, what would harden it.
- **Runs** the promotion gate: eval pass-rate ≥ threshold on the new bundle's eval set + cost-per-task within budget + bundle integrity (all four artefacts pinned, no `latest`). Fails the gate with a structured reason; passes the gate with a one-line summary the human signs.
- **Hands** the signed bundle to the gateway alias-resolution layer, which is what actually changes traffic flow.

The mechanics that follow (the four-artefact rule, deployment strategies, GitOps for AI, alias resolution at the gateway, EU AI Act Article 12 retention) are the grounding context this single agent operates against. The L3 outcome is *not* "the human writes the release pack" — it is "the agent drafts the release pack inside a grounding contract, and the human's sign-off is the contract change with users."

> 🏛 **EPAM perspective.** EPAM's [DIAL platform](https://chat.lab.epam.com/) resolves a stable application-facing model name to a concrete provider and version at the gateway, which is the alias-resolution and pin-or-reject mechanism this topic enforces as the release vehicle.

###### A model release is a contract change, not a code deploy

**Mental model.** *A model release is a contract change with users, not a code deploy.* When you push a new web service, behaviour is governed by your code — same input, same output. When you swap a model, behaviour is governed by weights you do not own and a prompt you wrote three sprints ago. Same input now produces a different answer. That is not a deploy. That is a contract renegotiation with every customer the feature touches.

###### Classical app release — what's the same and what's different

A classical service release is an immutable container image promoted through a pipeline, deployed via a rolling / blue-green / canary strategy, gated by tests and SLO burn. The release vehicle (gateway alias, feature flag, kill-switch) is the same one used here for model releases. The difference is the **unit being released**.

| Dimension | Classical app release | Model + prompt release |
|---|---|---|
| Unit | Container image SHA | Bundle: {model snapshot, prompt version, retrieval index, eval suite} |
| Behaviour governance | Code | Weights + prompt + retrieval |
| Pre-release gate | Unit + integration tests, SLO regression | Eval suite + shadow-traffic comparison + drift threshold |
| Rollback signal | Latency / error rate / SLO burn | Eval pass rate, hallucination spike, cost-per-task spike |
| Rollback action | Revert deploy | Re-pin previous bundle (all four artefacts together) |

The Four-Artefact Rule (below) is the *additional* bundle a model-plus-prompt release needs on top of the classical app release substrate. The canary-rollout, eval-gated-rollback, and shadow-traffic patterns apply to **both** — the difference is which signal triggers each, not whether the pattern is used.

###### The four-artefact rule

Treat the release as a bundle of four artefacts that must move together. Pin one without the others and you ship a half-release that nobody can reproduce, debug, or audit.

| Artefact | What it is | Versioning unit | Failure if unmanaged |
|---|---|---|---|
| **Model** | Provider weights + decoding config | Pinned snapshot ID (e.g. `claude-sonnet-4-5-20250929`), never `latest` | Provider rolls the alias; customer satisfaction drops 15% in 9 days with no code change |
| **Prompt** | System prompt, tool descriptions, output format | Git-tracked file or registry version (Langfuse, PromptLayer, LangSmith) | "Small wording tweak" doubles input tokens and shifts behaviour with no PR review |
| **Retrieval index** | Embeddings, ranker, chunking config | Index version + embedding model version | Re-indexing silently changes which documents the model sees; groundedness drops |
| **Eval suite** | Test prompts + scoring rules + thresholds | Eval-set version pinned to the release | Yesterday's pass rate is compared to today's threshold; the regression is invisible |

A release record names all four. Lose one and incident forensics becomes folklore.

**The four-artefact rule, in one sentence.** *Every production AI response must be traceable to a specific model version, prompt version, retrieval-index version, and eval-suite version — or you cannot reproduce it, audit it, or roll it back.*

![The four-artefact release bundle — model snapshot, prompt version, retrieval-index version, and eval-suite version pinned together as one release; pin one and float the other three and the release cannot be reproduced, debugged, or audited](diagrams/four-artefact-bundle.svg)

###### Model + prompt lifecycle at the gateway

The gateway is the only place that sees every request. That makes it the only place that can enforce *what version of what artefact* the caller is actually using.

**1. Enforce-pinned-version-or-reject.** Reject any request whose `model` field matches a provider alias (`model-latest`, `model-2025`, family-name-without-date). Required-field validation in pre-process; failure mode is a 4xx with `error_code: unpinned_model_alias`.

```yaml
- id: pin-or-reject
  type: validate
  rule: "request.model MUST match ^[a-z0-9-]+-\\d{8}$ OR registered_alias"
  on_violation: reject_400
```

**2. Alias resolution at the gateway.** The caller asks for a stable, human-friendly name — `support-bot-v3`. The gateway resolves it to a full version record: model snapshot, prompt version, retrieval-index version, eval-suite version, lineage ID. Aliases are mutable; the records they point to are not. Promotion is a single alias swap. Rollback is the same operation in reverse.

**3. Deprecation enforcement with grace.** Provider deprecation feeds (Anthropic commits to ≥60 days' notice; OpenAI and Google publish no fixed window and have given as little as a few weeks) load into the gateway as a deprecation table:

| Phase | Days before retirement | Gateway behaviour |
|---|---|---|
| Notice | 90 → 30 | Log `deprecated_model_used` counter per `team`/`feature`; daily report to feature owners |
| Warning | 30 → 7 | Inject deprecation header in response; soft alert to platform on-call |
| Block | 7 → 0 | Reject with `error_code: deprecated_model`; force migration |
| Retired | day 0+ | Hard 4xx; provider call never made |

###### The gateway version record

Every successful request emits this record. It is the unit of evidence for incident forensics and for EU AI Act record-keeping: Article 12 mandates automatic logging over the system's lifetime for high-risk systems, and Article 19 requires providers to retain those logs for ≥6 months.

```json
{
  "lineage_id": "ln_01JQK8X3M7A4F2P9R5T6W8Y0Z1",
  "trace_id": "5f0d5f5a9b2a4b86b215ac1fb2c1c281",
  "timestamp": "2026-05-25T14:22:09.412Z",
  "alias": "support-bot-v3",
  "resolved": {
    "model_version": "claude-sonnet-4-5-20250929",
    "prompt_version": "support-bot/system@v3.2.1",
    "prompt_hash": "sha256:7d0c9ef4a2b1...",
    "retrieval_index_version": "kb-support-2026-05-18T03:00Z",
    "embedding_model_version": "text-embedding-3-large",
    "eval_suite_version": "support-evals@v1.7.0"
  },
  "governance": {
    "model_risk_tier": "tier-2",
    "data_classification": "internal-confidential",
    "approval_record": "appr_2026-02-11_legal-sec",
    "deprecation_status": "active"
  },
  "actor": { "team": "support", "feature": "ticket-summary", "environment": "prod" },
  "usage": { "input_tokens": 1481, "output_tokens": 311, "cost_usd": 0.0141 }
}
```

The `lineage_id` is the foreign key. Telemetry, eval results, user feedback, and incident tickets all reference it.

###### Governance artefacts the gateway consumes

- **Allowed-model-list per `data_classification`** — security + procurement + legal approval.
- **Model-risk-tier table** — Tier 1 = high-stakes regulated; Tier 4 = sandboxed.
- **Deprecation calendar feed** — provider deprecation tables loaded daily.

###### GitOps for the release substrate

**GitOps** is the discipline of treating the **desired state** of every environment as a Git artefact and letting a controller reconcile reality toward it. **OpenGitOps v1.0.0** (CNCF, Nov 2021) codifies four principles: Declarative, Versioned and Immutable, Pulled Automatically, Continuously Reconciled.

The third principle is what distinguishes GitOps from push-based CD — the runner does not push to the cluster; the cluster pulls from Git. CI credentials never touch the cluster. For the AI release bundle, this means: the four-artefact tuple is declared in Git; the GitOps controller reconciles the gateway's alias table from Git; rollback is `git revert`.

| Dimension | ArgoCD | Flux |
|---|---|---|
| UI | Rich web UI, sync waves, visual diffs | CLI + Kubernetes CRDs only |
| Multi-cluster | Hub-and-spoke: one ArgoCD instance manages many clusters | Distributed: one Flux instance per cluster |
| Adoption | ~60% of clusters rely on Argo CD (CNCF 2025 Argo CD survey) | smaller share; no comparable CNCF figure |

Decision rule: ArgoCD wins when a platform team operates many clusters from one place and stakeholders want a UI; Flux wins when each cluster is independent and the team wants Git-native, no-UI ergonomics.

###### Progressive delivery — Argo Rollouts vs Flagger

Progressive delivery is the discipline of releasing a new version *gradually* with automated metric checks at each step.

| Tool | Shape | When to pick |
|---|---|---|
| **Argo Rollouts** | Replaces `Deployment` with a `Rollout` CRD; explicit step gates with pause / promote / abort; Argo-CD-native | Teams already on ArgoCD wanting visible, controllable steps |
| **Flagger** | Wraps existing `Deployment`s; automatic metric-driven canary promotion via service mesh | Teams with a service mesh wanting fully automated canary analysis |

For AI features, the metric the rollout gate watches is the **eval pass rate**, not only latency / error rate. The Rollout's `AnalysisRun` queries the eval pipeline's pass-rate gauge; below threshold = pause; sustained below = abort.

###### Deployment strategies — by blast radius

| Strategy | Blast radius | Rollback time | Requires |
|---|---|---|---|
| **Recreate** | Whole service down during deploy | Manual redeploy | Nothing — but downtime is real |
| **Rolling** | Subset of pods at a time | Roll forward to previous tag | Replica count > 1; reasonable readiness probes |
| **Blue-Green** | Instant cut-over; full standby | One router flip | 2× infra during the cut; clear router control |
| **Canary** | 1/5/25/50/100% gradual; full population only at the end | Drop traffic to canary | Mature metrics + feature flags or a service mesh |
| **Shadow / Mirror** | New version receives a *copy* of prod traffic; response discarded | Stop mirroring | Mesh or gateway mirror support; offline eval to compare |

**Decision rule.** Default to **rolling** when observability is incomplete (most teams); **canary** when RED metrics + feature flags exist; **blue-green** when rollback must be one operation (regulated systems, payment paths); **shadow** when comparing behaviour offline is the cheapest signal (model upgrades, regex changes, ranker changes).

![Five deployment strategies ordered by blast radius — recreate (full outage), rolling (subset of pods, the default when observability is incomplete), blue-green (instant cut-over, one router flip), canary (1 to 100% gradual), and shadow or mirror (a copy of prod traffic with the response discarded, no user impact); pick by observability maturity and how fast rollback must be](diagrams/deployment-strategy-ladder.svg)

###### Feature flag rollout patterns for AI features

**Mental model.** *A model swap is a release; a feature flag is the rollout valve.* The four-artefact bundle defines what ships; the flag controls who sees it, when, and what triggers rollback. Classical feature flags gate a code path. AI feature flags gate a *bundle* — model, prompt, retrieval index, eval suite — and rollback is triggered by a quality signal, not a crash.

Five patterns AI features lean on beyond the classical playbook:

- **Canary rollout by traffic percentage** — 5% → 25% → 50% → 100%, with an eval-score gate between each step.
- **Canary by user segment** — internal users first, then a named beta segment, then general traffic.
- **Eval-gated rollback** — kill switches fire if eval pass-rate dips below threshold for N consecutive minutes.
- **Shadow traffic (mirror)** — the new bundle receives a copy of production traffic but its response is discarded. Catches regressions that a small sample misses.
- **Sticky bucketing per `lineage_id` family** — once a user lands on a bundle, they stay there for the rollout window.

Tooling: **LaunchDarkly**, **Statsig**, **Unleash**, **OpenFeature** (the OTel-equivalent vendor-neutral standard).

**Cleanup discipline.** Every flag has a removal date. **30 days post full-rollout, the flag and its dead code path are deleted in the same PR.**

###### Model cards as artefact spec

**Mental model.** *The gateway version record is a per-request log; the model card is the published contract.* The record answers "what produced this response, right now?" The card answers "what is this model for, what was it trained on, where does it fail, and who signed off?"

Two dominant patterns. **Hugging Face Model Cards** are README-driven with YAML frontmatter. **Google Model Cards Toolkit** is schema-based JSON. Pick the JSON shape when CI must lint cards programmatically.

**Sign-off flow.** A new card lands in `draft`. A named risk-owner reviews intended-use, out-of-scope-use, and the evaluation table, then signs. The signature flips the card to `approved`, scoped to one or more `data_classification` tiers. The gateway refuses to route to a model whose card is unsigned for the requested tier. Model-card sign-off is the human gate that EU AI Act Article 13 (transparency obligations to deployers) ultimately checks.

**Watch out.** Cards that nobody updates are the failure mode. Without an update cadence wired into the registry, the card becomes a compliance prop.

###### Lifecycle metadata stores

**Mental model.** *The gateway record is the per-request truth; the lifecycle metadata store is the per-experiment truth.* They are complements, not alternatives.

| Tool | Shape | Picked when |
|---|---|---|
| **MLflow Tracking** | Open-source default; self-hosted; pairs with MLflow Model Registry | Self-hosting; one system for experiment history + registry alias |
| **Weights & Biases (W&B)** | Heavier UX, strong collaboration, hosted-first | The experimentation team is large; dashboards justify per-seat cost |
| **Neptune** | Lighter weight; multi-step lifecycle (retrieval + reranker + generation) | Multi-step lifecycle iterated separately |

**The foreign-key rule.** Whatever store you pick, its experiment records must reference the same `lineage_id` (or a parent ID that resolves to it) as the gateway record. Without the shared key, you have two systems of record that drift.

###### Platform engineering — golden paths for AI features

A platform team that ships a portal nobody uses has built a museum. The metric that matters is **time-to-first-prod-deploy for a new AI feature** — elite teams measure under one day.

**The golden-path pattern.** The platform team curates 3–5 paved-road templates ("LLM-feature-with-gateway", "RAG-with-vector-store", "fine-tuned-model-with-eval-gate") and developers self-serve through a portal. The portal applies opinionated defaults — base image, IaC modules, gateway virtual key, eval suite scaffold, deployment strategy.

**The canonical OSS pair: Backstage + Crossplane.** Backstage is the developer portal; Crossplane is the control plane that exposes cloud resources as Kubernetes CRDs. Commercial alternatives: **Humanitec**, **Port**, **Cortex**, **Mia-Platform**.

**Anti-pattern: 40 Backstage plugins, zero adoption.** Every golden path must replace a real ticket pattern. If the ticket queue does not shrink, the path failed — kill it.

###### AI / Agents / Skills automation across release lifecycle surfaces

| Surface | What AI does well | Human still owns |
|---|---|---|
| Release-notes drafting from four-artefact diffs | "Group SHAs by feature; quote each PR's user-impact section" | Whether to publish customer-visible notes; legal review for regulated industries |
| Canary analysis on eval-pass rate | Read live eval metrics, recommend pause / promote / rollback | Pulling the rollback switch on a customer-visible feature |
| Deprecation calendar correlation | Cross-reference provider deprecation feeds with `model_version` telemetry to flag at-risk features | Negotiation with the provider; capacity-commitment decisions |
| Model card drafting | Draft sections from training-data hashes + eval results + signed approval log | Signing the card; declaring data classification |
| Feature-flag cleanup | Identify flags past their retirement SLA; open removal PRs | Approving removal in regulated environments |

**Takeaway.** *A gateway whose policies are not in version control and not under test is not a gateway — it is a proxy with a hopeful README. Pin one artefact of a release and float the other three, and the next incident is one you cannot reproduce.*

**Where to look next.** LiteLLM, Portkey, Helicone, Kong AI Gateway; HF Model Cards, Google Model Cards Toolkit, LaunchDarkly, OpenFeature, Unleash, Statsig; Langfuse for prompt-version registry.

**Check your understanding**
1. Name the four artefacts in a release bundle. What fails if you only pin the model?
2. What does the gateway do when a request comes in with `model: claude-latest`?
3. How does alias resolution at the gateway differ from a direct snapshot reference?
4. What is the `lineage_id` and what kinds of records reference it?
5. Your team has mature RED metrics and a service mesh. Which deployment strategy and which controller pair?
6. A 10% canary has been running for six weeks. Name two failure modes that creates.

---

#### Anti-Patterns at Depth

1. **Gateway with no test suite.** Policies that have never been tested against positive, negative, and edge cases will redact legitimate text, miss the real risk, or both.
2. **Decision lineage on paper, not in telemetry.** A schema in a doc that does not match what the system actually emits. The first incident that needs it reveals the gap.
3. **Eval suites that do not run anywhere.** Stored in the repo, never wired into CI or production. Quality is now ceremonial.
4. **Kill-switch never invoked in a test.** Untested kill-switches do not work when you need them. Schedule a controlled test; document it.
5. **Cost dashboards without owners.** Beautiful charts, no thresholds, no review ritual, no name on the page. Decoration.
6. **Inference runtime without warm-up policy.** Cold-start surprises the first marketing campaign. The fix is `minReplicaCount ≥ 2` plus a sentinel-prompt warm-up probe, not a war-room.
7. **Model registry as a spreadsheet of name aliases.** Aliases are mutable; if the records they point to are not full version bundles, the registry is a name table that drifts on every promotion.
8. **GitOps without RBAC enforcement on imperative paths.** A `kubectl edit` admin still bypasses your discipline.
9. **Canary without rollback discipline.** A "10% canary" left running for a month is a parallel production system.
10. **Feature flags without cleanup.** 40-flag programs grow into incident generators on their own.
11. **AI auto-applies to production.** Every published incident from agent-driven ops in 2024–2026 has the same shape — the agent skipped the human checkpoint.
12. **Over-building the model platform.** Standing up a training platform, feature store, or self-hosted model fleet when the team only calls a hosted model through the gateway — platform debt without ROI. Call the hosted model through DIAL until the self-host rule actually fires.
13. **Page-the-engineer-for-everything.** Sending every support ticket straight to L3 instead of tiering it — burnout, slow resolution, and the same question answered forever.
14. **Hypercare without a feedback loop.** Watching closely right after a launch but never turning recurring incidents into runbooks and playbooks — you pay full price for the same problem twice.

#### Human-Owned Decisions (non-negotiable)

The platform automates execution. It does **not** automate the following — even when the AI can suggest them.

- **SLO and budget thresholds.** What counts as "acceptable" latency, cost, and quality is a business call.
- **Incident classification.** A human decides whether a degradation is a P1 outage or a P3 quality drift.
- **Capacity commitments.** Provisioned throughput, multi-provider DR, vendor negotiations — these bind real money and real legal terms.
- **Model approvals and deprecation calendars.** Which models are allowed for which data classifications is a security + procurement call.
- **Kill-switch invocation.** The trigger conditions can be automated; the *act* of pulling the switch on a customer-visible feature is a human decision.
- **Eval-threshold changes.** Lowering the eval pass threshold to "ship the release" is exactly how quality erodes silently.
- **Model card sign-off.** A card is a published claim about behaviour and risk. The signature is a human's.
- **Feature flag rollback trigger.** Automatic rollback on eval regression is fine. The decision to *resume* the rollout after rollback is a human's.

#### Real Delivery Examples to Reference

**Case 1 — Bank, 4 AI products, no gateway.** Customer support, internal policy copilot, loan-doc summariser, overnight case-note reviewer. Each team integrated independently. During a privacy review, no one could prove whether personal data left the environment. The fix: centralise behind a gateway with mandatory `team`/`feature`/`data_classification` metadata. Six months in, three privacy reviews passed in days, not weeks.

**Case 2 — Cost runaway, prompt-change incident.** Support assistant. A prompt edit added three retrieved policy chunks to "improve answers." Input tokens doubled. Spend per request rose 38% in 4 days. Eval pass rate actually *dropped* because the longer context confused the model. Detection lag: 11 days, because cost lived in vendor consoles, not platform dashboards. Resolution: revert the prompt; institute eval gate on prompt PRs.

**Case 3 — Silent model deprecation.** A team integrated with a provider's `model-latest` alias. Provider quietly rolled the alias to a newer version. Customer satisfaction dropped 15% over 9 days. The team had no `model_version` field in telemetry. Resolution: enforce `model` (not alias) in gateway routing; require `model_version` in every telemetry event going forward.

#### Key Messages / Ideas

- **Runtime reliability** is AI gateway + harness/sandbox bounds + sizing on AI signals + telemetry contract + decision lineage + eval-as-monitor. Drop any one and reliability is fictional.
- **FinOps** is per-team, per-feature attribution at both $/CPU-hour and $/token. Anything else is blame distribution.
- **AI incidents** have more root-cause categories. The first runbook page must already classify between model, data, prompt, and infra.
- **AI-drafted release artefacts** are valuable only when grounded and gated. Draft → SME-reviewed → published.
- **AI compresses operational improvement; humans still sign.** Postmortems, migrations, CVE patches all run on agent-drafted PRs and human-approved merges.
- **Inference is hosting, not "an API call".** Scale on queue depth, budget TTFT and ITL separately, plan cold-start as a failure mode.
- **Post-release support runs in tiers.** L1 resolves the known cases, the operational-improvement loop turns each recurring incident into a playbook, and the expensive L3 tier is reserved for genuinely new problems.
- **A model release is a four-artefact contract change.** Pin all four or admit you cannot reproduce production.

#### Outcomes

By the end of Deep Theory, the Infrastructure & Operations specialist can:

- **Design** a gateway request pipeline with explicit pre/route/post/log stages and policy-as-code.
- **Apply** the Four Golden Signals, RED, and USE frameworks to set an SLO with an error budget and a defensible burn-rate alerting policy for AI workloads.
- **Configure** autoscaling for an LLM inference workload on queue depth and KV-cache utilisation, and propose autoscaling-policy PRs with an AI agent.
- **Specify** the telemetry contract (required, recommended, context fields) and a decision-lineage schema for one agent decision.
- **Promote** a QA eval suite into a CI gate and a scheduled production monitor.
- **Implement** per-team, per-feature cost attribution and a dashboard with named owners spanning $/CPU-hour and $/token.
- **Apply** classical cloud cost levers — rightsizing, reservations vs Savings Plans vs Spot, KEDA scale-to-zero, Karpenter for spot.
- **Design** a conversational-infra MCP tool with bounded parameters, dry-run, and per-environment approval.
- **Diagnose** an AI incident through the model/data/prompt/infra taxonomy in the first five minutes.
- **Deploy** k8sGPT, HolmesGPT, or kubectl-ai with a read-only ServiceAccount and a documented escalation flow.
- **Author** a doc-generating agent that cites ground-truth sources and passes a promotion gate.
- **Design** a postmortem-drafting agent that role-masks, theme-mines, and stays a drafter.
- **Apply** the six agent-in-CI controls + the five workflow-edit-specific controls; configure the IaC plan-apply split.
- **Decide** whether to self-host a model or call a hosted endpoint through the gateway, budget TTFT separately from ITL, and configure warm-up against cold start.
- **Govern** AI access, per-team cost caps, and usage analytics through EPAM DIAL as the organisation's gateway.
- **Enforce** the four-artefact release bundle at the gateway with pin-or-reject and alias resolution.
- **Pick** between ArgoCD and Flux; pair Argo Rollouts or Flagger with OpenFeature flags; choose a deployment strategy by blast radius.
- **Name** the platform decisions that remain human-owned even when the system can suggest them.

![Deep-Theory recap — the mental model (AI is one more governed workload behind the gateway; agents run the routine, humans own the specs, evals, and guardrails) above the eight key messages of the module](diagrams/deep-theory-recap.svg)

---
