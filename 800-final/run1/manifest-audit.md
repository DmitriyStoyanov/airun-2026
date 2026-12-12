# Manifest audit: cart-api

**Input read:** `800-final/inputs/cart-api-manifest.yaml` (one Deployment and one Service, lines 1-65). Only the skill and this file were read. `kubeconform` was not run. No writes were made.

## Already present (quoted from the file)

- **Replicas:** line 8, `replicas: 3`.
- **Memory request:** line 36, `memory: "512Mi"` under `requests`.
- **Memory limit:** line 38, `memory: "512Mi"` under `limits`.
- **Readiness probe:** lines 39-44, `httpGet` on `/healthz`, port `http`, `initialDelaySeconds: 5`, `periodSeconds: 10`.
- **Liveness probe:** lines 45-50, `httpGet` on `/healthz`, port `http`, `initialDelaySeconds: 15`, `periodSeconds: 20`.
- **secretKeyRef, DATABASE_URL:** lines 24-28, from `cart-api-secrets`.
- **secretKeyRef, AI_GATEWAY_API_KEY:** lines 29-33, from `cart-api-secrets`.
- **Service:** lines 52-65, ClusterIP, port 8080, `targetPort: http`.

## Gaps (each checked against the file; none is a control that is in the file)

1. **Image not pinned.** Line 19: `image: cart-api:latest`. No SHA or digest. This matters for rollback (see `pod-diagnosis.md`).
2. **No CPU request or limit.** The `resources` block (lines 34-38) sets memory only.
3. **Shared probe endpoint.** Readiness (line 41) and liveness (line 47) both use `/healthz`. A slow dependency can fail both at once, and there is no separate liveness path.
4. **No PodDisruptionBudget.** The file has only a Deployment and a Service (lines 1-65).
5. **No securityContext.** No `securityContext` appears at pod or container level in lines 16-50.

## Not in the file: UNKNOWN

- **Namespace:** UNKNOWN, not in metadata. Owner needed.
- **Whether the 512Mi limit changed in the AI deploy:** UNKNOWN. No previous revision is attached.
- **Manifest owner:** UNKNOWN — owner needed.

## Link to the incident

- The memory limit equals the request (512Mi), so there is no burst room above the request. It is the likely OOM boundary (hypothesis 1 in `pod-diagnosis.md`).
- The `:latest` tag means a `rollout undo` cannot be confirmed as a safe rollback.

## Drafted changes (proposed, not applied)

- **Pin the image** to a SHA or digest. Approval: PR review.
- **Memory limit above the request.** Value UNKNOWN until a peak is measured. Approval: PR review and change ticket.
- **CPU request and limit.** Values UNKNOWN until measured. Approval: PR review.
- **Separate liveness path.** Needs an endpoint the app team confirms exists. Approval: PR review.
- **PodDisruptionBudget.** Proposed `minAvailable: 2` (proposed, out of 3 replicas). Approval: PR review.
- **securityContext.** Values to be confirmed with the app owner. Approval: PR review.
