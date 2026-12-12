# Pod diagnosis — cart-api (Case A)

**Source:** `800-final/inputs/incident.txt` only. No cluster, no logs, no memory graph were attached. Nothing was run; every command below is proposed and read-only, and none has been executed or verified.

**Incident facts used:**
- Half of cart-api's pods are in CrashLoopBackOff; events show OOMKilled.
- The crash started 20 minutes after a deploy that added the AI summarise step.
- Error rate is climbing; latency on healthy pods is rising as they absorb the load.

Placeholders `<pod>`, `<ns>` are not given by the input. Namespace and on-call are not named in the case: `UNKNOWN — owner needed`.

## Ranked hypotheses

### 1. Memory limit too low for the AI summarise step (confidence: medium)
- **Evidence for:** OOMKilled events; crashes begin 20 minutes after the deploy that added the summarise step, so the new code path is the only recorded change; the limit in the manifest is 512Mi (`limits.memory: "512Mi"`, line 37–38).
- **Evidence against:** no measured peak memory is available, so "too low" is not yet shown; the 20-minute gap could also be load-driven rather than a fixed per-request cost.
- **Cheapest read-only next command (proposed):** `kubectl describe pod <pod> -n <ns>` and read `Last State: Terminated, Reason: OOMKilled` and the restart count; then `kubectl top pod -l app=cart-api --containers -n <ns>` sampled over several minutes to get a measured peak vs the 512Mi limit.
- **Kill condition:** measured peak stays well under 512Mi during the crash window, or the terminated reason is not OOMKilled.
- **Note:** a limit increase is a human-approved change (PR review, owner UNKNOWN — owner needed). Do not propose a value above the limit without a measured peak; the current size is unmeasured.

### 2. Memory growth (leak or unbounded buffering) in the summarise path (confidence: low)
- **Evidence for:** OOM kill pattern; a new code path was added in the same deploy; error rate climbing suggests requests are accumulating.
- **Evidence against:** nothing in the ticket shows memory rising over time rather than spiking; no code for the summarise step was provided.
- **Cheapest read-only next command (proposed):** `kubectl top pod -l app=cart-api --containers -n <ns>` repeated at fixed intervals, watching whether memory per container climbs monotonically across requests or resets on restart.
- **Kill condition:** memory is flat or returns to baseline after each restart with no monotonic climb.

### 3. Slow AI gateway causing in-flight requests to pile up in memory (confidence: low)
- **Evidence for:** the summarise step calls an external AI gateway (`AI_GATEWAY_API_KEY`, lines 29–33); latency on healthy pods is rising "as they absorb the load", which fits requests waiting on a slow dependency and holding memory while they wait.
- **Evidence against:** no gateway latency or timeout data is in the ticket; the manifest does not show a timeout for gateway calls.
- **Cheapest read-only next command (proposed):** `kubectl logs -l app=cart-api -n <ns> --tail=200` and search for gateway timeouts or slow-call messages; a metrics query for gateway latency if one exists (UNKNOWN — no metrics source named in the ticket).
- **Kill condition:** gateway latency and timeout counts are normal during the crash window.

## Unexplained

- **"Only half the pods" crash.** All pods run the same image and limits. The ticket does not say why half, not all, are failing. Candidate explanations (uneven request routing, a pod-level state difference, or a restart order effect) are untested.
- **Which requests reach the summarise step.** The ticket does not say whether every request or only some call it, so the memory cost per request is unknown.
- **Which image is running.** The manifest uses `cart-api:latest` (line 19), so the ticket cannot be tied to a specific build revision.
- **Whether the manifest in the input is the deployed one.** The deploy's diff is not attached.

## Rollback caveat

Before any rollback, check that the previous revision's image tag is a SHA or digest, not `:latest`. The current manifest uses `:latest`, so `kubectl rollout undo` may not restore the earlier image and is not a safe one-step rollback from this input alone. Rollback (`rollout undo`) is a human call; who may run it is `UNKNOWN — owner needed`.

## Writes and escalations (not executed)

- Any `kubectl apply`, `patch`, `scale`, `rollout undo`, or limit change is a drafted change for PR review, not an action taken here.
- Paging on-call, naming the on-call or spend owner, and the ship/no-ship decision are human-owned: `UNKNOWN — owner needed`.
- Cost and cost-cap analysis are out of scope for this run (`cost-profile.txt` was not read).
