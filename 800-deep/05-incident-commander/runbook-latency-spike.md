# runbook-latency-spike.md — `ticket-summary-latency-14x-burn` (K 8.D.5)

Status: DRAFT (write mode), drafted from the agent spec's method and the seed repo `mrg-platform`. Tabletop done on paper by the tutor against the seed files (not on a live cluster). Items marked **[A]** are assumptions. Every command below is a **human** command; the agent only proposes it.

Incident shape (kata input): p95 TTFT > 4 s for 15 min, EU afternoon. No deploy in the last 2 h. No provider status alert. The 14x burn alert fired 8 min in.

## 1. Detection

| Item | Value | Source |
|---|---|---|
| Alert | `ticket-summary-latency-14x-burn` (severity `page`, team `platform`, `for: 2m`) | `observability/prometheus-rules.yaml` |
| Channel | `#mrg-platform-alerts` | same file |
| SLI | p95 TTFT <= 2 s; the seed rule counts requests with TTFT > 2 s as bad | `mrg:ticket_summary_error_rate:rate1h/6h` |
| First panel | `Row 1 — p95 TTFT` (dashboard `mrg-platform-ai-features`); next to it `Latency SLO Burn Rate (1h)` | `observability/grafana-dashboard.json` |
| Trigger rule | 1 h error rate > 7% AND 6 h error rate > 7% (14 x 0.5%) | `prometheus-rules.yaml` |

Timeline check (do this first, 30 seconds): with the 6 h window above, 8 min of 100% bad requests gives 8/360 = 2.2% on the 6 h rate, below 7%. The alert cannot fire 8 min into a fresh burn. Either the burn started earlier than reported, or the rule is not the one in the seed repo. **Treat "8 min in" as UNVERIFIED and read the 6 h panel for the real start.**

## 2. Diagnosis decision tree

Open `Row 1 — p95 TTFT`, then go branch by branch. Stop at the first branch that matches and write down the others you did not check.

| # | Branch | Read-only check | Matches if |
|---|---|---|---|
| 1 | Planned work in the window (chaos run, load test, game day) | planned-work calendar **[A: location unknown]**; `kubectl get events -n mrg-platform --sort-by=.lastTimestamp` | an experiment overlaps the burn start |
| 2 | Gateway unhealthy | `curl -s http://litellm-proxy.mrg-platform.svc.cluster.local:4000/health` (from a debug pod) and LiteLLM-read `/health` | any model reports unhealthy or latency high on the proxy side |
| 3 | KV-cache pressure | panel `vLLM KV-Cache Utilisation`; query `vllm:gpu_cache_usage_perc{namespace="mrg-platform"} > 0.9` | > 90% for the burn period |
| 4 | Queue depth | panel `vLLM Request Queue Depth`; query `vllm:num_requests_waiting{namespace="mrg-platform"} > 10` | > 10 for the burn period |
| 5 | Model or prompt version shifted vs yesterday | annotations `ai.mrg.epam/model-version`, `prompt-version`; `kubectl get deploy support-ticket-summary recommendation-api -n mrg-platform -o jsonpath='{.metadata.annotations}'` | version string differs from 24 h ago |
| 6 | Eval pass rate also dropping | K 8.D.3 panel `Eval pass rate (rolling 1h)`, read with `Eval samples per hour (n)` | pass rate down and n >= 30 [A] (below that, inconclusive) |
| 7 | Pod trouble | `kubectl get pods -n mrg-platform`; `kubectl describe pod <name> -n mrg-platform`; Loki `{namespace="mrg-platform", container="support-ticket-summary"} \|= "timeout"` **[A: Loki labels]** | Pending, restarts, OOMKilled, or timeouts in the burn window |
| 8 | None of the above | all of 1-7 checked and not matching | say so, confidence < 60, escalate (section 4) |

## 3. Mitigation actions per branch (human-run)

| Branch | Action | Owner | Ceiling / precondition |
|---|---|---|---|
| 1 | Ask the experiment owner to stop it. The agent does not stop it | on-call engineer | confirm the experiment owner by name before pinging |
| 2 | Restart the proxy only if `/health` fails twice: `kubectl rollout restart deployment/litellm-proxy -n mrg-platform` **[A: the kata names `docker restart litellm-proxy` for a local setup; on k3s the proxy is a Deployment, name unverified]** | on-call engineer | one restart, then re-read panel for 5 min; a second failure escalates |
| 3, 4 | Scale the inference path. Seed command: `kubectl scale deployment/recommendation-api --replicas=2 -n mrg-platform` | on-call engineer | see tabletop gap G1: this command is a no-op on the seed state. Ceiling `maxReplicaCount`: 4 per K 8.D.1 spec **[A]** (seed ScaledObject says 10); check GPU capacity first, else new pods sit Pending |
| 5 | Roll back the prompt or model version via Git (not by hand on the cluster) | last prompt-template deployer (Lena Park coordinates) | a human merges the revert; freeze the GitOps reconciler's `selfHeal` only if hot-patching |
| 6 | Same as 5, and open an eval investigation | prompt deployer | do not "fix the prompt" as a root cause |
| 7 | Delete nothing. Evicting or restarting pods one at a time only, never the whole service (the `block-mass-restart` policy in the theory rejects more than one eviction per service) | on-call engineer | rolling, one pod, re-read the panel |
| fallback | Turn on the ticket-summary fallback: set `FEATURE_TICKET_SUMMARY_FALLBACK` to `"true"` (env var on `recommendation-api` in the seed) or the equivalent flag **[A: toggle path not defined in the seed; a human decides]** | on-call engineer, approved by platform lead | confirms the summary degrades to full-text, not to an error |

## 4. Escalation rules

| Rule | Action | Who (role, one paging service) |
|---|---|---|
| SLO not restored within 15 min of the alert | page the platform lead | `mrg-platform-oncall` -> platform lead **[A: names unknown]** |
| More than one feature affected | environment-layer incident; platform lead owns | platform lead |
| Eval pass rate drops with latency | involve the last prompt-template deployer | Lena Park coordinates |
| Planned work found | a human decides whether it is the cause | on-call engineer |
| Agent confidence < 60 on the top hypothesis | hand off to the platform lead (human reads the evidence) | platform lead |
| Customer data or security signal in logs | stop, security on-call | security on-call **[A]** |

## 5. Postmortem trigger

Burn rate > 6x for > 30 min, OR escalation to Eva Müller or Lena Park -> postmortem within 5 business days. The agent may collate the timeline; a human owns causal attribution and the framing (theory: blameless, ~10% AI attribution error, "fix the prompt" is not a root cause).

## 6. Support handover (T1 - T3)

Tiers per `800-deep-theory.md`, Operations · Intermediate (T1, T1.5, T2, T3; written with T so they do not collide with the L1-L3 maturity levels).

| Tier | Recurring ticket: "summaries slow or empty" | Resolves / does |
|---|---|---|
| **T1** | Playbook line: tell the customer that summaries are slower than usual, point to the status page, offer the full-text fallback, log the ticket against the incident ID. No fix ETA, no cause. | resolves known cases; does not page an engineer |
| **T1.5** | Before escalating, read: the gateway-health panel, the fallback rate panel (K 8.D.3 `Fallback rate`), and whether the customer's request time falls in the burn window. Run the diagnostic script only as read-only **[A: script not defined]** | adds evidence to the ticket |
| **T2** | Reads logs for the customer's request ID, reproduces if possible, applies a documented fix only (fallback toggle by approval) | escalates to T3 if no playbook line fits |
| **T3** | Code or platform change when no playbook covers it: prompt revert, capacity change, KV-cache tuning, ScaledObject change | owns the postmortem action items |

Threshold to T3 **[A]**: the same symptom persists > 15 min after the T2 documented fix, or the cause is a code or platform change. Repeat-ticket rule: once the incident is open, new tickets are linked to it, not triaged separately.

## 7. Tabletop drill — 02:00 EU, Spanish flash sale (paper drill against the seed repo)

Questions asked per step: do I have access to this dashboard now? do I know the exact command? is the threshold current?

| # | Finding | Severity |
|---|---|---|
| **G1 (the documented gap)** | The seed mitigation `kubectl scale deployment/recommendation-api --replicas=2 -n mrg-platform` does nothing: `recommendation-api/deployment.yaml` already has `replicas: 2`, and the seed ScaledObject (`minReplicaCount: 1`, `maxReplicaCount: 10`, CPU trigger only) would own the replica count anyway. It also targets `recommendation-api`, while the alert is about `ticket-summary` TTFT. At 02:00 the on-call runs it, sees "scaled", and loses minutes. Fix in this runbook: scale by `minReplicaCount` in the ScaledObject (K 8.D.1) after checking GPU headroom, and state the ceiling | high |
| G2 | The alert cannot fire 8 min into a fresh burn (6 h window, 7% threshold, see section 1). The kata's timeline is inconsistent with the seed rule | medium |
| G3 | The alert's `Runbook:` annotation points to `modules/800-infra-oper/artefacts/800-deep/05-incident-commander/runbook-latency-spike.md`, which does not exist in the seed; the on-call gets a dead link. Learner's copy lives in `800-deep/05-incident-commander/` | medium |
| G4 | The seed rule counts TTFT > 2 s against a 99.5% target; K 8.D.4's draft maps p95 to 95% (budget 5%). Two latency SLIs, two burn thresholds (7% vs 70%). Decide which one pages | medium |
| G5 | No named platform lead, no PagerDuty service in Case A. "Page the platform lead" pages nobody until a human names the role | medium |
| G6 | Fallback toggle path is not defined in the seed (`FEATURE_TICKET_SUMMARY_FALLBACK` is on `recommendation-api`, the alert is on `ticket-summary`) | low |

## 8. Open items

Names for platform lead / paging service / security on-call; planned-work calendar location; Loki labels; GPU capacity; which Deployment serves the vLLM path; one live tabletop with the on-call engineer (this one is on paper); replacement of the seed's dead runbook link; decision on G4.
