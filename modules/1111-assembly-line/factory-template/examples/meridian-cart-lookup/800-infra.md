# 800 Infra/Ops Output — Meridian Cart Lookup

Operational design for the one read-only cart lookup slice. Every number below — latency budget,
load, thresholds, cost — is illustrative for a synthetic training run; a real repository sets them
from measured baselines and an agreed SLO.

## Deployment topology

- The cart lookup endpoint ships as a thin handler inside the existing regional POS backend service,
  behind the current POS API gateway. Stores reach it over the existing in-store-to-regional POS
  connectivity; this slice adds no new store-edge component and no new datastore.
- The handler makes two read-only east-west calls: the commerce cart API (active online cart) and
  the inventory service (store stock status). Both are existing services.
- Audit events go to the existing audit log pipeline. The slice writes nothing to production data
  beyond the audit event.
- Roll out region by region behind a feature flag, default off.

## Capacity and latency budget

The 2-second user-facing target (spec AC4) decomposes across the call path. The POS backend stops
waiting at 1.5 seconds (architecture timeout) and returns the fallback state.

| Step | Where | p95 budget |
|------|-------|-----------|
| Identity-state check (cached) | backend | 100 ms |
| Commerce cart API call | backend | 700 ms |
| Inventory stock fan-out (parallel) | backend | 500 ms |
| Response mapping + async audit write | backend | 150 ms |
| **Backend subtotal vs 1.5 s timeout** | backend | **1450 ms** |
| POS render | client | 250 ms |
| Headroom to the 2 s target | — | 300 ms |

Illustrative load: ~200 stores at up to ~3 lookups/min each at peak ≈ 600 lookups/min (~10/s)
region-wide. Size the handler pool for 3× peak and load-test at 30 lookups/s before pilot.

## Resilience and failover

- **One attempt inside the budget.** No retry within the request — a retry would blow the 1.5-second
  timeout. On timeout or error the backend returns the fallback state and writes a lookup event.
- **Inventory service slow or down:** degrade — show cart items with stock status `unknown` and no
  stock badge. Items with unknown stock are not selectable, which matches the Release 1 in-store-stock
  scope.
- **Commerce cart API down:** return the fallback state ("cart lookup unavailable, rebuild manually")
  and log it.
- **Circuit breaker:** if the commerce API error rate exceeds 25% over 1 minute, open the breaker and
  short-circuit to fallback for 30 seconds to protect the backend pool, then half-open to retest.

## Observability and alerting

| Signal | Threshold | Action / owner |
|--------|-----------|----------------|
| Lookup latency p50/p95 | p95 > 2 s for 10 min | warn → Infra/Ops on-call |
| Timeout count / rate | > 5% of lookups over 5 min | page → Infra/Ops on-call (dependency health) |
| Lookup result count by reason code | identity-fail share > 10% | warn → Product + Security |
| Audit write failure count | > 0 sustained | page → Infra/Ops; blocks release |
| Circuit-breaker state | breaker open | page → Infra/Ops + Commerce API owner |

Dashboards are per region; alerts route to the existing POS on-call rotation. The reason-code signal
reports counts only — detailed reasons stay in the audit log per the security review.

## Audit and log pipeline

- Audit events (cart ID, lookup result, reason code, timestamp, associate/session reference — per the
  data design and security review) write to the existing audit log service.
- The audit write is asynchronous and must not block the user response. If the backend is briefly
  disconnected from the sink, buffer events in a bounded local queue and flush on reconnect; if the
  queue fills, drop to disk and alert. A sustained audit-write failure blocks release.
- Retention is synthetic in training. A real repository needs an owner-approved retention period
  (open question carried from the data design and security review).

## Cost

- Per lookup: two read-only API calls plus one audit write. Compute is negligible; the dominant cost
  is the commerce and inventory calls, which are internal services with no per-call vendor fee in this
  slice.
- At ~600 lookups/min region-wide, the added load on existing services is small and needs no new
  infra spend beyond the handler pool. The synthetic training run costs ≈ $0.
- No premium model, background workers, or production telemetry access are used (matches the run
  bounds).

## Rollback

- Disable via the feature flag (instant; default off). The flag removes the POS lookup entry point and
  the backend route in one switch.
- Owner: Infra/Ops on-call flips the flag; Management / Delivery is notified.
- Re-enable once the trigger condition clears. No warm-up is needed — the handler is stateless and
  read-only — and no database migration is part of this slice.

## Handoff to Security, QA, Management / Delivery

Security reviews audit-event sensitivity, the inventory-degrade path, and trust boundaries. QA
verifies timeout and fallback, the degrade path, the observability signals, and rollback. Management /
Delivery needs the alert thresholds, the rollback owner, and the release gates.
