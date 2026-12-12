# Manifest audit — cart-api Deployment and Service

**Source:** `800-final/inputs/cart-api-manifest.yaml` only (Deployment + Service). Nothing was run; no `kubeconform` or cluster check was performed. Findings are from reading the file.

## Already present (read from the file)

| Control | Where in file | Quote |
|---|---|---|
| Memory limit | lines 37–38 | `limits:` / `memory: "512Mi"` |
| Memory request | lines 35–36 | `requests:` / `memory: "512Mi"` (request = limit gives Guaranteed QoS; neutral, not evidence of OOM) |
| Readiness probe | lines 39–44 | `readinessProbe: httpGet: path: /healthz, port: http` |
| Liveness probe | lines 45–50 | `livenessProbe: httpGet: path: /healthz, port: http` |
| `secretKeyRef` for DB URL | lines 24–28 | `DATABASE_URL` from `cart-api-secrets` / `DATABASE_URL` |
| `secretKeyRef` for AI key | lines 29–33 | `AI_GATEWAY_API_KEY` from `cart-api-secrets` / `AI_GATEWAY_API_KEY` |
| Replica count | line 8 | `replicas: 3` |

## Gaps (reported only against what is missing)

1. **Mutable image tag.** Line 19: `image: cart-api:latest`. No SHA or digest is pinned, so the running build cannot be identified and rollback to a prior image is not trustworthy.
2. **No CPU request or limit.** Lines 34–38 set memory only. Scheduling and CPU throttling behaviour are unspecified.
3. **Liveness and readiness share one endpoint.** Lines 41 and 47 both hit `/healthz`. Under load (the ticket reports rising latency), a slow `/healthz` can fail liveness and restart pods that are only busy.
4. **No PodDisruptionBudget in the file.** The file contains only a Deployment and a Service. Whether a PDB exists elsewhere is `UNKNOWN`.
5. **No `securityContext`.** Lines 18–50 (container spec) set none, so no `runAsNonRoot`, `readOnlyRootFilesystem`, or `allowPrivilegeEscalation` setting is declared.

## Memory sizing

The 512Mi limit is **size unmeasured**. No peak has been measured, so no increase above the request is proposed here.

## Drafted change (proposed, for PR review — not applied)

Illustrative only. Values marked `proposed` or `UNKNOWN` need measurement or an owner decision before merge.

```diff
       containers:
         - name: cart-api
-          image: cart-api:latest
+          image: cart-api@sha256:<digest — UNKNOWN, take from the build>   # proposed: pin digest
...
           resources:
             requests:
-              memory: "512Mi"
+              memory: "512Mi"
+              cpu: <UNKNOWN — size from measured usage>                      # proposed: CPU request
             limits:
               memory: "512Mi"                                                # unchanged; resize only with a measured peak
+              cpu: <UNKNOWN — size from measured usage>                      # proposed: CPU limit
           readinessProbe:
             httpGet:
               path: /healthz
               port: http
           livenessProbe:
             httpGet:
-              path: /healthz
+              path: /livez                                                   # proposed: separate liveness endpoint, if the app provides one (UNKNOWN — not in input)
```

Also proposed, not in the diff above: a PodDisruptionBudget and a `securityContext` block, values to be set by the owner.

**Approval surface:** PR review. Owner: `UNKNOWN — owner needed`.

## Not checked

- No `kubeconform` validation was run.
- No cluster state, live image digest, or previous revision was available.
- The `/livez` path is a hypothetical; the input does not show whether the application exposes it.
