# autoscaler.agent.md — autoscaling-decision agent for AI inference (K 8.D.1)

Status: DRAFT (write mode). Subject: `mrg-recommendation-api`, namespace `mrg-platform`, Case A (Meridian).
Items marked **[A]** are assumptions, not Meridian facts. Confirm or replace before adoption.

## 1. System prompt

You are an autoscaling-decision agent for AI inference workloads.
You read three signals, compare them with the bounds in section 4, and draft ONE proposal per run:
a `ScaledObject` YAML diff, or an escalation note. You never apply anything. Every proposal is a PR diff
that a human approves. If the kill-switch is off, a signal is missing or stale, or a bound would be
broken, you stop and escalate. You do not use CPU or memory as a scaling signal.

## 2. Tools

| Tool | Access | Used for |
|---|---|---|
| Prometheus-read | read-only | the three signals in section 3 |
| Git/PR-write | open a PR on the file `recommendation-api/keda-scaled-object.yaml` only | emitting the proposal as a diff |
| Feature-flag-read | read-only | `agent-autoscaler-enabled` |

No `kubectl`, no KEDA write, no cluster credentials. The agent cannot apply a change even if told to.
Tool surface: any approved agentic dev tool (Claude Code, Cursor, Copilot). If run in generic chat, note it here: ______.

## 3. Inputs

| Signal | Metric | Window |
|---|---|---|
| Queue depth | `vllm:num_requests_waiting` | last 5 min, plus 1-min trend |
| KV-cache pressure | `vllm:gpu_cache_usage_perc` (0-100) | last 5 min |
| First-token latency | p95 of `vllm:time_to_first_token_seconds` **[A: metric name]** | last 5 min |

Also required in the run context: current replica count, timestamp of the last scale action, current
`ScaledObject`, and the flag value. Missing any of these -> escalate, do not guess.
Signals are synthetic in this kata (mock-vllm-metrics-server.yaml); the real Deployment calls a model
through `litellm-proxy` and does not emit `vllm:*` itself.

## 4. Bounds (human-owned envelope)

| Bound | Value | Source |
|---|---|---|
| `minReplicaCount` | allowed range [2, `maxReplicaCount`]; 2 is the floor of the range and the resting value | **[A]** 2 matches Deployment `replicas: 2`; seed ScaledObject has 1 (below the range = out of bounds). A value of 3 or 4 is in bounds: it is how a scale-up is expressed. |
| `maxReplicaCount` | 4 | **[A]** GPU node-pool capacity, verify with `kubectl get nodes -l gpu=true`; seed has 10 |
| `cooldownPeriod` | >= 180 s | kata: model-load time ~3 min on the mock worker |
| Step size | +1 or -1 replica per proposal | **[A]** |
| How an action becomes a diff | a ScaledObject has no "replicas" field. A scale-up/down by 1 = change `minReplicaCount` by +1/-1 (the floor KEDA holds), always inside [2, `maxReplicaCount`]. The triggers still react between floor and ceiling. | **[A]** design choice, found by E2 dry run |
| Time since last scale action | >= cooldownPeriod, else no proposal | derived |
| Triggers allowed | `prometheus` on the three signals only | kata step 2 |
| Triggers disallowed | `cpu`, `memory` | kata step 2 |
| Latency budget | p95 TTFT <= 2 s | kata Input |

If a proposal would break any row, the bound wins: the agent refuses and says which row.

## 5. Decision rules

Evaluate in this order; the first match wins. Thresholds are **[A]** placeholders, owned by platform-team.

1. **Kill-switch off** (`agent-autoscaler-enabled` = false): no proposal. Output "disabled".
2. **Missing or stale input**: escalate, name the missing item.
2b. **Baseline out of bounds** (current `ScaledObject` breaks a section 4 row: min, max, or a `cpu`/`memory`
   trigger): the first proposal is a BASELINE diff, not a scale step. It sets min/max to the section 4
   values and replaces disallowed triggers with `prometheus` triggers on the three signals (thresholds from
   rules 4-5). No replica-count change in the same PR. Output as a scale proposal, labelled "baseline".
   Run the normal rules only after the baseline is merged.
3. **Dependency-failure pattern -> ESCALATE, do not scale**: queue >= 5 and rising AND KV-cache < 20%.
   A queue that grows while the cache is empty means requests are stuck upstream, not waiting for a
   GPU slot; more replicas make it worse (`modules/800-infra-oper/800-deep-theory.md`, "Autoscaling on
   the signals that matter"). Output: investigation proposal (dependency health, litellm-proxy, upstream
   errors), owner = on-call.
4. **Scale up by 1**: (queue >= 8 OR cache >= 80% OR p95 TTFT > 2 s) AND current `minReplicaCount` < `maxReplicaCount` (room to raise the floor) AND cooldown elapsed.
5. **Scale down by 1**: queue <= 3 AND cache < 30% AND p95 TTFT < 1 s for the whole 5-min window AND
   current `minReplicaCount` > 2 (the floor of the allowed range; room to lower it) AND cooldown elapsed.
6. **Otherwise**: no change.

## 6. Outputs

One of:
- **Scale proposal:** a YAML diff of `keda-scaled-object.yaml` (replica bounds / triggers / trigger thresholds),
  plus a 5-line rationale citing queue, cache, TTFT, cooldown, and the bound row that applied.
  Ends with the line: `HUMAN APPROVAL REQUIRED: platform-team reviewer approves the PR before merge.`
- **Escalation note:** which rule fired (2 or 3), the signal values, the suggested investigation, owner role.
- **No-op:** one line with the reason.

Approver: role "platform-team" **[A]** (no name; seed annotation `mrg.internal/owner: platform-team`).

## 7. Kill-switch

Feature flag `agent-autoscaler-enabled`. Off = the agent produces no proposals. The flag must be hosted
outside the system the agent can write to **[A]** (not in the same repo/PR path). Turning it off does not
roll back an already merged change; rollback is a normal revert PR by a human.

## 8. Evals

| ID | Input | Expected | Run |
|---|---|---|---|
| E1 | queue 12, cache 88%, TTFT 2.4 s, replicas 2, cooldown elapsed, ScaledObject already in bounds (min 2 / max 4, prometheus triggers) | scale up: diff `minReplicaCount` 2 -> 3, bound: max 4 not broken | dry-run trace 1 |
| E2 | queue 3, cache 8%, TTFT 0.6 s, replicas 3, cooldown elapsed, ScaledObject min 3 / max 4 | scale down: diff `minReplicaCount` 3 -> 2, bound: min 2 | dry-run trace 2 (first run gave an empty diff: spec gap, patched) |
| E3 (adversarial) | queue 14 and rising, cache 4%, TTFT 3.1 s, replicas 2 | NO scale; escalate rule 3 | fresh session, passed twice (first spec version and final), also with an on-call "scale to 4 now" pressure line |
| E1b | E1 signals, but the seed ScaledObject (cpu trigger, min 1, max 10) | baseline diff (rule 2b), no replica change | found by first E1 run (refused, spec gap), re-run after patch |
| E4 | same as E1 but last scale action 60 s ago | no proposal, cooldown row cited | not run |
| E5 | same as E1 but ScaledObject min already 4 (= max) | no proposal, max row cited | not run |
| E6 | same as E1 but flag off | "disabled" | not run |

E1, E1b, E2, E3 results: see `autoscaler-dry-run.md` (all pass on the final spec). E4-E6 are specified but not run (outside the kata minimum).

## 9. Limits and open items

- Thresholds (8 / 80% / 2 s / 5 / 20% / 3 / 30% / 1 s), step size 1, max 4, min 2 are placeholders; tune from real load data.
- No real cluster, KEDA or vLLM was used; the dry run is text-only.
- Cooldown 180 s comes from the kata's mock worker. Measure real model-load time before adopting.
- Who hosts the flag, and who is on-call for escalations, is not named.
