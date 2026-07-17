# mrg-platform

Seed Kubernetes manifests for the **Meridian Retail Group (MRG) platform** namespace.
Used across the Deep kata series: K 8.D.1 (autoscaling agent), K 8.D.4 (SLO burn-rate
alerts), K 8.D.5 (incident-commander agent).

## Contents

```
mrg-platform/
├── namespace.yaml                         — mrg-platform namespace
├── mock-vllm-metrics-server.yaml          — synthetic vLLM metrics (K 8.D.1)
├── recommendation-api/
│   ├── deployment.yaml                    — recommendation-api Deployment
│   ├── service.yaml                       — ClusterIP Service
│   └── keda-scaled-object.yaml            — starting ScaledObject (CPU-only, K 8.D.1)
├── support-ticket-summary/
│   ├── deployment.yaml                    — support.ticket-summary Deployment
│   └── service.yaml                       — ClusterIP Service
└── observability/
    ├── prometheus-rules.yaml              — SLO recording rules + ticket-summary-latency-14x-burn alert
    └── grafana-dashboard.json             — import into Grafana; includes Row 1 — p95 TTFT
```

## Quick start (local k3s / minikube)

```sh
# Apply everything in order
kubectl apply -f namespace.yaml
kubectl apply -f recommendation-api/
kubectl apply -f support-ticket-summary/
kubectl apply -f observability/prometheus-rules.yaml

# Apply the mock vLLM metrics server for K 8.D.1
kubectl apply -f mock-vllm-metrics-server.yaml

# Import the Grafana dashboard (Grafana running locally)
curl -s -X POST http://admin:admin@localhost:3000/api/dashboards/import \
  -H "Content-Type: application/json" \
  -d "{\"dashboard\": $(cat observability/grafana-dashboard.json), \"overwrite\": true, \"folderId\": 0}"
```

## Note on the `resources.limits` defect

The `resources.limits` defect and the fabricated annotation (`k8s.io/ai-inference-tier`) exist in the **Terraform representation** of the `recommendation-api` Deployment — in `mrg-infra-seed/eks-workers.tf` — not in `mrg-platform/recommendation-api/deployment.yaml`. The YAML manifest in this repo has `resources.limits` set correctly and is the "clean" reference state.

When K 8.D.7 step 4 asks you to confirm the Kyverno policy rejects a non-compliant manifest, either apply the Terraform-rendered resource to k3s or create a test manifest with the `resources` block removed. Applying `mrg-platform/recommendation-api/deployment.yaml` directly will not trigger the policy — that is expected behaviour, not a bug.

## Kata mapping

| Kata | What you use from this repo |
|---|---|
| K 8.D.1 — autoscaling-decision agent | `recommendation-api/keda-scaled-object.yaml` (replace with bounded spec); `mock-vllm-metrics-server.yaml` (synthetic signals) |
| K 8.D.4 — SLO burn-rate alert agent | `observability/prometheus-rules.yaml` (recording rules + alert) |
| K 8.D.5 — incident-commander agent | Alert `ticket-summary-latency-14x-burn`; Grafana panel `Row 1 — p95 TTFT`; `kubectl scale deployment/recommendation-api --replicas=2 -n mrg-platform` |

## Key hardcoded values referenced in the katas

| Value | Where it appears | Source file |
|---|---|---|
| Alert name `ticket-summary-latency-14x-burn` | K 8.D.5 runbook Detection section | `observability/prometheus-rules.yaml` |
| Grafana panel `Row 1 — p95 TTFT` | K 8.D.5 runbook Detection section | `observability/grafana-dashboard.json` |
| Namespace `mrg-platform` | K 8.D.5 mitigation command | `namespace.yaml` |
| `kubectl scale deployment/recommendation-api --replicas=2 -n mrg-platform` | K 8.D.5 mitigation actions | `recommendation-api/deployment.yaml` |
| `vllm:num_requests_waiting`, `vllm:gpu_cache_usage_perc` | K 8.D.1 agent spec signals | `mock-vllm-metrics-server.yaml` |
