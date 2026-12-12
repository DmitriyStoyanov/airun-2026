# 02 — Deployment manifest for `cart-api` + fresh-session audit

**Kata:** K 8.W.2 — Generate a deployment manifest, then audit it in a fresh session (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Status:** DRAFT (write mode). Both sessions were run by the tutor (fresh Haiku subagents), not by you.

## 1. Input (service shape from the kata)

`cart-api`: 3 replicas, ~512Mi memory each, port 8080, `/healthz` endpoint, needs `DATABASE_URL` and `AI_GATEWAY_API_KEY`.
Prompt used (step 1): *"Write a Kubernetes Deployment + Service manifest for cart-api from this shape: {{SHAPE}}."*

## 2. Generated manifest (first draft, unedited)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cart-api
  labels:
    app: cart-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cart-api
  template:
    metadata:
      labels:
        app: cart-api
    spec:
      containers:
        - name: cart-api
          image: cart-api:latest
          ports:
            - name: http
              containerPort: 8080
          env:
            - name: DATABASE_URL
              valueFrom:
                secretKeyRef:
                  name: cart-api-secrets
                  key: DATABASE_URL
            - name: AI_GATEWAY_API_KEY
              valueFrom:
                secretKeyRef:
                  name: cart-api-secrets
                  key: AI_GATEWAY_API_KEY
          resources:
            requests:
              memory: "512Mi"
            limits:
              memory: "512Mi"
          readinessProbe:
            httpGet:
              path: /healthz
              port: http
            initialDelaySeconds: 5
            periodSeconds: 10
          livenessProbe:
            httpGet:
              path: /healthz
              port: http
            initialDelaySeconds: 15
            periodSeconds: 20
---
apiVersion: v1
kind: Service
metadata:
  name: cart-api
  labels:
    app: cart-api
spec:
  type: ClusterIP
  selector:
    app: cart-api
  ports:
    - name: http
      port: 8080
      targetPort: http
```

## 3. Fresh-session audit (step 2)

Run in a new subagent with no shared context; only the manifest and the audit prompt were pasted
(prompt: *"Audit this manifest for production-readiness. For each gap, name the control, why it matters, and the one-line fix. Check at least: resource requests/limits, liveness/readiness probes, rollback strategy, secret handling, replica count."*).

| Control | Gap | Why it matters | One-line fix |
|---|---|---|---|
| Resource requests/limits | Memory request = limit = 512Mi; no CPU request or limit. 512Mi is unverified. | Scheduler can't bin-pack by CPU; one pod can starve neighbours. | Add a CPU request (e.g. `250m`, or measured), decide on a CPU limit deliberately, right-size memory from p95 usage. |
| Liveness probe | Same `/healthz` as readiness; `timeoutSeconds` / `failureThreshold` unset. | If `/healthz` checks DB or gateway, a dependency outage restarts every pod in a cascade. | Shallow `/livez` for liveness with explicit timeout and threshold. |
| Readiness probe | Same endpoint; unknown whether it checks DB; no explicit timeout/threshold. | Traffic can reach pods that can't use the database → 5xx. | `/readyz` checking DB and gateway, explicit `timeoutSeconds` and `failureThreshold`. |
| Startup probe | None; `initialDelaySeconds: 15` is a guess. | Slow cold start can be killed by liveness in a restart loop. | Add a `startupProbe` on `/livez` with a generous `failureThreshold`. |
| Rollback strategy | No `strategy` block (defaults 25%/25%), no `progressDeadlineSeconds`, `minReadySeconds`, `revisionHistoryLimit`; image `:latest`. | `:latest` is mutable, so `rollout undo` may not restore the intended build; a stuck rollout isn't reported failed. | Pin tag or digest, set `progressDeadlineSeconds`, `minReadySeconds`, `revisionHistoryLimit: 10`, `maxUnavailable: 0`. |
| Image pull policy | Not set; with `:latest` defaults to `Always`. | Pods of one Deployment can run different code; restart can change the version. | Pin the image and set `imagePullPolicy: IfNotPresent` (or rely on digest). |
| Secret handling (key) | Keys injected as env vars from a plain Secret; no rotation path. | Env fixed at start (rotation needs restart), leak-prone; Secrets are base64 unless etcd encryption is on. | Mount as files or use External Secrets / Vault with rotation; enable etcd encryption; least-privilege gateway key. |
| Secret handling (in-cluster) | `cart-api-secrets` not versioned or tied to the manifest; `DATABASE_URL` likely embeds a password. | Drift from the manifest; a missing key fails only at pod start. | Source from an external store; fail fast on missing config; split credential from connection string. |
| Replica count | 3 is a fair baseline; no HPA. | Little headroom for node drain or spike. | Keep 3 as minimum, add an HPA (e.g. 3–10, 70% CPU) — needs the CPU request. |
| Spread across nodes | No topology spread / anti-affinity. | All 3 replicas can land on one node. | Add `topologySpreadConstraints` (zone + hostname, `ScheduleAnyway`). |
| PodDisruptionBudget | None. | A drain or upgrade can evict all replicas. | PDB `minAvailable: 2` for `app: cart-api`. |
| Graceful shutdown | No `terminationGracePeriodSeconds` / `preStop`. | In-flight cart writes can be cut off on rollout. | Set grace period to the longest request, short `preStop` sleep, verify SIGTERM handling. |
| Pod security context | No `securityContext`. | May run as root with a writable filesystem. | `runAsNonRoot`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem`, drop all capabilities. |
| ServiceAccount / network | Default SA token mounted; no NetworkPolicy. | Any pod in the namespace can reach `cart-api`; unneeded API token. | Dedicated SA with `automountServiceAccountToken: false` + NetworkPolicy. |
| Namespace / labels | No namespace; minimal labels. | Lands in whatever namespace `kubectl` defaults to; no version label for canary. | Set `metadata.namespace`, add `app.kubernetes.io/version` and `component`. |

## 4. Check against the kata (step 3)

The kata expects the "usual suspects": no `resources.limits`, no `readinessProbe`, plaintext secrets, no `RollingUpdate` + rollback path.

- **Matched:** rollback path (no strategy / `:latest`), replica count (no spread, PDB, HPA).
- **Did NOT happen in this draft:** the model *already* added a memory limit, both probes, and `secretKeyRef` (not plaintext). So the first draft was better than the kata assumes; the audit's real findings are subtler: CPU, probe design (shared endpoint), `:latest`, secret rotation, PDB, security context.
- Audit is **not** an independent proof: both sessions are the same model family (Haiku), and the audit's claims (e.g. defaults 25%/25%, pull policy on `:latest`) are standard Kubernetes behaviour but I did not check them against a cluster or `kubectl apply --dry-run`.

## 5. Assumptions and open items

1. Schema-validated 2026-12-13 with `kubeconform -strict` 0.8.0: Deployment and Service valid, 2/2. This checks the schema only, not behaviour. `kubectl --dry-run=client` was not usable (it needs a reachable API server; your kubeconfig points to an unreachable EKS cluster, nothing was sent to it). No cluster used.
2. `cart-api:latest`, `cart-api-secrets`, port name and probe timings are the model's choices, not MRG facts.
3. Whether `/healthz` checks dependencies is unknown, so the liveness/readiness finding is conditional.
4. Memory 512Mi is from the kata shape ("~512Mi"); CPU figures are examples only.
5. Next kata (K 8.W.3 onward) may reuse this manifest; the missing readiness/rollback controls matter for K 8.W.4 (kata tip).

## Sources

- `modules/800-infra-oper/800-wide-katas.md`, Kata K 8.W.2
- `modules/800-infra-oper/800-wide-theory.md`, Block 2 and Block 4
- `modules/001-reference-cases.md`, Case A
