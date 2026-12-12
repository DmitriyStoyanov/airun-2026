# Pod diagnosis: cart-api (Case A)

**Input read:** `800-final/inputs/incident.txt` only (plus the skill). No cluster, logs, or memory graph were attached, and no commands were run. Everything below is a hypothesis from the incident text, not a verified result.

**Namespace:** UNKNOWN, not given. **On-call / owner:** UNKNOWN — owner needed.

## Facts from the incident

- Half of cart-api's pods are in CrashLoopBackOff; events show OOMKilled.
- The crash started 20 minutes after a deploy that added the AI summarise step.
- Error rate is climbing; latency on healthy pods is rising as they absorb the load.
- "Half" does not map cleanly to 3 replicas. The live pod count is UNKNOWN.

## Ranked hypotheses

### 1. Memory limit too low for the AI summarise step (confidence: medium)

- **Evidence for:** OOMKilled events; crash begins shortly after the deploy that added the summarise step. The manifest sets the memory request and limit both to 512Mi (`cart-api-manifest.yaml` lines 35-38), so there is no headroom above the request.
- **Evidence against:** the incident does not say whether the 512Mi value changed in that deploy. No pre-deploy memory baseline is attached.
- **Cheapest read-only next command:** `kubectl describe pod <crashing-pod> -n <namespace>`, reading `Last State: Terminated, Reason: OOMKilled` and the container's memory limit. (Namespace UNKNOWN.)
- **Kill condition:** pre-deploy pods peak well below 512Mi, and the crashing pods' memory plateaus below the limit before restart instead of climbing to it.

### 2. Memory growth (leak or unbounded buffering) in the summarise path (confidence: low)

- **Evidence for:** an OOM about 20 minutes after deploy fits gradual growth. Rising error rate could go with retained per-request state.
- **Evidence against:** nothing in the incident shows memory growing over time. The timing could just reflect load.
- **Cheapest read-only next command:** `kubectl top pod -l app=cart-api -n <namespace>`, repeated over 30-60 minutes; or a metrics query for per-pod container working-set memory over the hour before the first OOM.
- **Kill condition:** per-pod working-set memory is flat or sawtooth after deploy under steady load.

### 3. Slow AI gateway causing in-flight requests to pile up in memory (confidence: low)

- **Evidence for:** latency on healthy pods is rising. The summarise step calls an AI gateway (`AI_GATEWAY_API_KEY`, manifest lines 29-33). Slow upstream responses hold request memory while the pod keeps accepting traffic.
- **Evidence against:** no gateway latency data is attached, and the incident mentions no timeouts or error types.
- **Cheapest read-only next command:** `kubectl logs <crashing-pod> -n <namespace> --previous`, looking for timeout or retry lines from the summarise call before the OOM. Also a metrics query for AI gateway latency and in-flight request count.
- **Kill condition:** gateway latency and in-flight request count are flat across the 20-minute window.

## Unexplained

- **Only half the pods crash.** Nothing in the incident says what differs between crashing and healthy pods (node, traffic share, which pods handled summarise calls, restart order). None of the three hypotheses explains this on its own.
- **Pod count:** with 3 replicas, "half" is not a whole number. The live count and how many are crashing are UNKNOWN.
- **Error rate climbing:** the link between this and the OOM restarts is not stated in the incident.

## Rollback (human call, not recommended yet)

- A rollback is a human decision. Before any `kubectl rollout undo`, first check that the previous revision's image tag is a SHA or digest, not `:latest`. The manifest uses `image: cart-api:latest` (line 19), so an undo may not return to a known build.
- **Who may run it:** UNKNOWN — owner needed.

## Writes

None run and none proposed as actions. If hypothesis 1 is confirmed, the fix is a drafted diff to `resources.limits.memory` in `cart-api-manifest.yaml`, reviewed through PR review and a change ticket. The new value needs a measured peak; no number is proposed here because none was measured.

## What was not run

No `kubectl`, no cluster, no logs, no network, no `kubeconform`. All three hypotheses rest on the incident text and the manifest. Nothing here is marked verified.
