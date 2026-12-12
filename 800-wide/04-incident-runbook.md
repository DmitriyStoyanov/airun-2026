# 04 — Incident diagnosis and runbook: `cart-api` pods in OOMKilled / CrashLoopBackOff

**Kata:** K 8.W.4 — Diagnose a production incident and draft its runbook (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Status:** DRAFT (write mode). Written by the tutor from the kata input, your `02-deploy-manifest.md` and `03-ci-workflow.md`. Nothing here was run against a cluster; every diagnostic command is a step to execute, not a result.

## 1. Incident (kata input)

> Half of `cart-api`'s pods are in `CrashLoopBackOff`. The events show `OOMKilled`. The crash started 20 minutes after a deploy that added the AI summarise step. Error rate is climbing; latency on healthy pods is rising as they absorb the load.

## 2. Evidence available

| # | Fact | Source |
|---|------|--------|
| E1 | Pods die with `OOMKilled` (container hit its memory limit, exit code 137) | incident |
| E2 | Only **half** the pods crash, not all | incident |
| E3 | Started **20 min after** a deploy that added the AI summarise step | incident |
| E4 | Healthy pods slow down as they absorb the load of dead ones | incident |
| E5 | Manifest sets memory request = limit = **512Mi**; no CPU request/limit; image `cart-api:latest`; `/healthz` shared by both probes | `02-deploy-manifest.md` §2–3 |
| E6 | The 512Mi figure comes from the kata shape ("~512Mi"), not from measured usage; the audit already flagged it as "unverified" | `02-deploy-manifest.md` §3, §5 |
| E7 | CI deploys an immutable `${GITHUB_SHA}` tag by `sed`-replacing the `:latest` placeholder; `rollout status` fails the job on a bad rollout but **nothing reverts** (no `rollout undo`, no smoke test) | `03-ci-workflow.md` §audit, control 6 |

Note: unlike the kata's fallback sample, **your manifest already has a memory limit**. So the story is not "limit missing" but "limit too low for the new code path, or the new code leaks". That changes hypothesis 1 and 2 below.

## 3. Three ranked hypotheses

### H1 (most likely) — the 512Mi limit is too small for the new summarise step

- **Evidence for:** E1 (OOM is a limit hit, not a node problem), E3 (timing right after the deploy), E5/E6 (limit was sized before the step existed and never measured). The summarise step builds a prompt from cart data, holds the model response, and may run several calls at once, so working memory per pod goes up.
- **Evidence against / unexplained:** E2 (why only half the pods?). Possible answer: pods carrying heavier carts or more concurrent requests cross the limit first; not proven.
- **Cheapest next step:** `kubectl -n <ns> describe pod <crashing-pod>` → `Last State: Terminated, Reason: OOMKilled, Exit Code: 137`, then compare `kubectl top pod` (or the memory panel in the dashboard) of a *healthy* pod with the limit. If healthy pods sit at 450–500Mi, this is the cause. ~1 minute, read-only.
- **Kills it if:** memory of healthy pods is far below 512Mi (e.g. 200Mi) and jumps to the limit in seconds, which points at H2 or a single bad request.

### H2 — memory leak / unbounded growth in the new code

- **Evidence for:** E3 (20 minutes, not instantly: consistent with slow growth until the limit), E2 (pods at different ages or load reach the limit at different times).
- **Evidence against:** none strong yet; indistinguishable from H1 on the incident text alone. Examples to look for in the diff: summaries cached in process memory with no size bound, response bodies not closed, per-request clients created and not released, unbounded request queue while waiting for the model.
- **Cheapest next step:** memory graph (`container_memory_working_set_bytes`) per pod since the deploy. **Sawtooth that climbs steadily until the kill = leak (H2). Flat plateau just above 512Mi = under-sized limit (H1).** Then `git diff` of the release for the summarise step. Both read-only.
- **Kills it if:** memory is flat after warm-up, then the pod dies only under bursts.

### H3 — slow or failing AI gateway makes requests pile up in memory (and the cascade then spreads it)

- **Evidence for:** E4 and E3: the summarise call is a new dependency (DIAL, then the model). If it is slow, each request stays in flight longer, more requests are held concurrently, memory rises. Surviving pods then get more traffic (E4), which is the **amplifier** that turns a few OOMs into half the fleet.
- **Evidence against:** the incident does not mention gateway errors or latency; this hypothesis rests on an inference, not a symptom. Also, the crash reason is OOM, not timeout.
- **Cheapest next step:** DIAL dashboard / gateway metrics: p95 latency and error rate for `cart-api`'s key since the deploy; in the app, in-flight request count and the timeout setting on the summarise call. If the gateway is slow and the call has no timeout, H3 is at least a contributor.
- **Kills it if:** gateway latency is normal and in-flight count is flat.

### Considered and set aside

- **Network blip / dependency outage:** nothing in the incident points to it; `OOMKilled` is a local resource kill, not a connectivity error.
- **Node-level memory pressure (eviction):** would show `Evicted` / `NodeHasMemoryPressure`, not container `OOMKilled`. Cheap to rule out: `kubectl get events` for eviction reasons.
- **Readiness/liveness probe flapping:** possible secondary effect (shared `/healthz`, E5) but does not produce `OOMKilled` by itself.

H1 and H2 are not exclusive and the first diagnostic step (memory graph) separates them. H3 explains why it *spread*, not necessarily why it *started*.

## 4. Mitigation and durable fix

**Immediate mitigation (stop the bleeding, T2 can do it):**

1. **Roll back the deploy:** `kubectl -n <ns> rollout undo deployment/cart-api`, then `kubectl -n <ns> rollout status deployment/cart-api`.
   - **Caveat from your own pack:** this is only a one-step safe rollback if the previous revision is a *pinned* image. The CI from `03-ci-workflow.md` deploys a SHA tag, so `rollout undo` should restore the previous SHA. But `02-deploy-manifest.md` still shows `:latest`; if anything was applied from that raw manifest, `undo` may not restore the intended build. Check the image on the previous ReplicaSet (`kubectl rollout history deployment/cart-api --revision=<n>`) before relying on it.
   - Alternative if rollback is not possible: raise the memory limit temporarily (see below) or disable the summarise step by feature flag, if one exists (**not known; ask Product**).
2. Confirm recovery: restarts stop, error rate and latency on remaining pods fall.

**Durable fix (T3 + Ops, after the incident):**

1. **Right-size memory** from measured p95 working-set under realistic load, with headroom, instead of the sample 512Mi. Set request = measured p95, limit above it. (K 8.W.2 flagged exactly this: "512Mi is unverified".)
2. If the graph shows a leak (H2): fix the code (bounded cache, close responses, bounded concurrency); raising the limit only delays it. This part is T3.
3. Put a **timeout, bounded concurrency and a fallback** on the summarise call (the cart still works without a summary), so a slow gateway cannot hold memory (H3).
4. **Close the rollback gap from K 8.W.3:** `if: failure()` step running `kubectl rollout undo` plus a smoke test, so a bad release reverts without a human at 2 a.m.
5. **Pre-release check:** run the new step under load in staging and read memory before the release goes out; add an alert on memory working-set > 80% of the limit.
6. Separate liveness from readiness endpoints (K 8.W.2 finding), so probes do not add restarts on top.

## 5. Runbook entry (reusable)

> Entry: **`cart-api` pods OOMKilled / CrashLoopBackOff after a release**
> Owner of the entry: Infrastructure & Ops (Dmitry). Version-controlled in this repo; review after every occurrence.

| Row | Content |
|-----|---------|
| **1. Detection** | **Signals that start this runbook:** (a) alert *cart-api pod restarts > 3 in 10 min* or *CrashLoopBackOff pods ≥ 1*; (b) alert *container memory working set > 80% of limit* (early warning, **to be created: not known to exist**); (c) error rate or p95 latency of `cart-api` above its threshold within 30 min of a deploy. Confirm with `kubectl -n <ns> get pods -l app=cart-api` (STATUS `CrashLoopBackOff`, rising RESTARTS). |
| **2. Diagnosis** | 1. `kubectl -n <ns> describe pod <pod>`: is `Last State` = `OOMKilled`, exit 137? If not, this is a different runbook. 2. Did a deploy go out in the last hour? (`kubectl rollout history deployment/cart-api`, pipeline run list.) 3. Memory per pod since the deploy: **climbing sawtooth = leak; flat plateau at the limit = limit too low.** 4. Gateway (DIAL) p95 latency and errors for `cart-api`'s key since the deploy. 5. Eviction events? (`kubectl get events`) If yes, node pressure, escalate to platform. |
| **3. Fix** | **Mitigate first:** roll back (row 4). **Then, in a change, not on the fly:** raise memory request/limit to measured p95 + headroom if the plateau is the cause (T2 can apply a pre-approved bump up to the agreed ceiling); if a leak, open a T3 ticket with the memory graph and the release diff. Do not leave the raised limit in place without a ticket. |
| **4. Rollback** | `kubectl -n <ns> rollout undo deployment/cart-api` → `kubectl -n <ns> rollout status deployment/cart-api --timeout=300s`. **Before running:** verify the previous revision's image is a SHA tag, not `:latest`. **Success:** no pod restarts for 10 min, error rate back to baseline. **If rollback fails or the image is `:latest`:** escalate to T3 (redeploy the last known good SHA from the pipeline). |
| **5. Owning tier** | **T1:** takes the alert, runs steps 1–2 of Diagnosis, pages T2 if `OOMKilled` is confirmed. **T2:** runs the rollback and applies the pre-approved memory bump; owns the entry and the known-error record. **T3:** fixes a leak or the summarise-step code, and changes the limits policy. Escalate to T3 only for the code change, not for the recovery. |

Open item for the entry: names of the on-call rotation, namespace, dashboard URLs and alert names are **placeholders**: the pack does not contain them.

## 6. Check against the kata

- Three ranked hypotheses with evidence and cheapest next step: **yes** (H1–H3).
- Mitigation (rollback) and durable fix (resource limits) named: **yes**, plus the caveat that rollback depends on a pinned image.
- Runbook has detection signal → diagnosis → fix → rollback → owning tier: **yes** (5 rows).
- Recovery assigned to T2, T3 reserved for the code change: **yes**.
- Kata expects "missing limit" as the clue; **your manifest has a 512Mi limit**, so the clue here is "limit unmeasured and too low for the new step". I did not pretend the limit was absent.

## 7. Assumptions and open items (please confirm or correct)

1. **Not run against anything.** The incident is the kata's scenario; no cluster, no logs, no memory graph. H1 vs H2 is decided by the memory graph, which I do not have.
2. **E2 (only half the pods)** is not explained by any hypothesis with evidence; if you have the real distribution (which pods, which nodes), it should re-rank H1/H2.
3. **Feature flag for the summarise step** is not mentioned anywhere in the pack. The "disable the step" option exists only if one exists.
4. **Alert names, thresholds (restarts > 3 in 10 min, memory > 80%), the "pre-approved bump ceiling" and the support-tier owners** are my proposals, not MRG facts. T1/T2/T3 split follows `modules/800-infra-oper/800-wide-theory.md`, Block 5.
5. **Rollback behaviour** (`rollout undo` restoring the previous SHA) relies on the 8.W.3 pipeline having run and `revisionHistoryLimit` not being 0; neither was verified. `02-deploy-manifest.md` does not set `revisionHistoryLimit` (default 10).
6. Hypotheses and runbook were written by the tutor in one pass, **not** by a separate fresh-session AI run as in kata step 1; the "push back on hypotheses with no evidence" step (kata step 2) was applied by me, not by you. H3 is the weakest on evidence.
7. Commands are standard `kubectl` usage, not tested here.

## Sources

- `modules/800-infra-oper/800-wide-katas.md`, Kata K 8.W.4
- `modules/800-infra-oper/800-wide-theory.md`, Block 4 (what stops it when it fails) and Block 5 (supporting it after release: T1–T3, runbooks)
- `modules/800-infra-oper/artefacts/800-wide/_fallbacks/8.W.2.sample.md` (not used; your own `02-deploy-manifest.md` was used instead)
- `800-wide/02-deploy-manifest.md`, `800-wide/03-ci-workflow.md`
- `modules/001-reference-cases.md`, Case A
