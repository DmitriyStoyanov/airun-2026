# decision-lineage-schema.md — telemetry schema for `support.ticket-summary` (K 8.D.3)

Status: DRAFT (write mode). Subject: Meridian (MRG) support.ticket-summary, GPT-4o behind the LiteLLM proxy (K 8.D.2), ~2,400 tickets/day.
Items marked **[A]** are assumptions. Attribute names follow the OTel GenAI conventions where they exist (`gen_ai.*`); everything under `mrg.*` is a local extension. Check names against the current OTel semconv before adoption: the GenAI conventions were still marked experimental when this was written **[A]**.

## 1. Rules that apply to every field

1. **Never store raw prompt or completion text.** Prompts carry store-staff free text and customer PII. Store `mrg.system_prompt_hash` and `mrg.input_hash` only. Redaction/hashing happens at the collector, before the trace leaves the network.
2. **Every quality signal travels with a version signal.** A span that has `mrg.eval_score` but no `gen_ai.response.model` is invalid: the agent cannot tell a prompt regression from a silent provider update.
3. User is a hash (`mrg.user_hash`, salted, rotated), never an id or email.
4. A missing Required field makes the span `INVALID`; the synthesis agent counts invalid spans and says so. It does not fill gaps.

## 2. Required (every span of kind `llm_call`)

| Field | Type | Notes |
|---|---|---|
| `gen_ai.request.model` | string | alias asked for, e.g. `gpt-4o` |
| `gen_ai.response.model` | string | **what the provider actually served**, e.g. `gpt-4o-2024-08-06`. This is the `model_version` signal |
| `mrg.model_version` | string | copy of `gen_ai.response.model`, kept as a flat label for Prometheus **[A]** |
| `gen_ai.usage.input_tokens` | int | |
| `gen_ai.usage.output_tokens` | int | |
| `mrg.latency_ms` | int | end-to-end at the gateway |
| `mrg.cost_usd` | float | from the gateway price, not estimated by the agent |
| `mrg.status` | enum | `ok` / `timeout` / `error` / `fallback` / `refused` |
| `trace_id`, `span_id` | string | W3C trace context |

## 3. Recommended

| Field | Type | Notes |
|---|---|---|
| `mrg.eval_score` | float 0-1 | present only on the sampled 5%. Absent is normal, not an error |
| `mrg.eval_pass` | bool | threshold applied by the evaluator, not by the agent |
| `mrg.eval_id` | string | which evaluator and which version of it. If the judge changes, the pass rate moves without the feature changing **[A: not in kata list, added]** |
| `mrg.system_prompt_hash` | string | sha256 of the system prompt template as sent |
| `mrg.prompt_template_version` | string | e.g. `v17`; human label for the hash |
| `gen_ai.request.temperature`, `gen_ai.request.top_p` | float | |

## 4. Context

`mrg.team` (squad), `mrg.feature` (`support.ticket-summary`), `mrg.environment` (`prod`/`stage`), `mrg.user_segment` (e.g. `store-staff-eu`, `store-staff-uk` **[A]**), `mrg.request_class` (as in K 8.D.2 `X-Request-Class`), `mrg.region`.
`user_segment` and `region` are what lets the agent say "the drop is on the EU cohort only".

## 5. Decision-lineage spans (child spans of the `llm_call`)

| Span name | Attributes | Answers |
|---|---|---|
| `lineage.retrieval` | `mrg.doc_id` (id, never content), `mrg.doc_source`, `mrg.doc_version`, `mrg.rank` | which document was retrieved |
| `lineage.tool_call` | `mrg.tool_name`, `mrg.tool_args_hash`, `mrg.tool_status` | which tool was called |
| `lineage.fallback` | `mrg.fallback_from`, `mrg.fallback_to`, `mrg.fallback_reason` (`timeout` / `5xx` / `budget` / `policy`) | which fallback was taken and why |
| `lineage.route` | `mrg.route_rule_id`, `mrg.route_tier` | why this model (ties to `routing-tiers.yaml`, K 8.D.2) |

## 6. Change events (not spans — annotations on the dashboard timeline)

The agent needs "what changed and when" next to "what moved and when". Emit one event per change:

| Event | Fields |
|---|---|
| `deploy.prompt_template` | `from_version`, `to_version`, `from_hash`, `to_hash`, `actor`, `ts` |
| `deploy.routing_rule` | `rule_id`, `diff_ref` (PR link), `actor`, `ts` |
| `provider.model_version_seen` | `request_model`, `response_model`, `first_seen_ts` — **derived by the collector the first time a new `gen_ai.response.model` value appears**. The provider does not announce silent changes; this event is the only way they become visible |
| `eval.config_change` | `eval_id`, `ts` |
| `flag.change` | `flag`, `value`, `actor`, `ts` |

## 7. Cardinality and cost

- `trace_id`, `span_id`, hashes and doc ids go to Langfuse, never to Prometheus labels.
- Prometheus labels allowed: `model`, `model_version`, `team`, `feature`, `environment`, `user_segment`, `status`, `model_deprecated`. About 2,400 tickets/day is small, but keep the habit.

## 8. Validity check the agent runs first

`gen_ai.response.model` present? `eval_score` spans all have a version? hashes present and no field longer than 256 chars that looks like text? If more than 1% of spans fail, the first line of the synthesis is "telemetry degraded", before any hypothesis.
Handling of a single failing span (e.g. readable text in a `*_hash` field, which is how a prompt-injection string or a collector bug shows up): mark it `INVALID`, exclude it from pass-rate and cost figures, report it by `span_id` only, **never copy its content into the output**, and ask the telemetry owner to check the collector. The agent takes no other action on it.

## 9. Open items

- Provider/OTel attribute names unverified against the installed LiteLLM/Langfuse versions.
- Whether the LiteLLM proxy returns the provider's dated model string in `response.model` for GPT-4o: assumed yes **[A]**, verify on one real call. If it returns only the alias, the silent-version signal does not exist and the whole adversarial case in `obs-synthesis.agent.md` is blind.
- Salting/rotation of `user_hash` and who holds the salt: not decided.
