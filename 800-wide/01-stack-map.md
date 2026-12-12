# 01 — Stack map: where `cart-api` runs

**Kata:** K 8.W.1 — Map where the app runs (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Status:** DRAFT (write mode). Written by the tutor from the kata brief; ownership tags need your review.

## Service brief (kata input)

`cart-api`, a checkout service. Runs as containers on a Kubernetes cluster behind a load balancer;
reads and writes a Postgres database; caches in Redis; for the "summarise my cart" step it calls a
language model through the company AI gateway (at EPAM, DIAL). ~3,000,000 AI calls/month.

## What one request touches, front to back

| # | Component | What it does | Tag |
|---|-----------|--------------|-----|
| 1 | User (browser / mobile / POS) | Sends the checkout / cart request | — |
| 2 | Load balancer | Accepts traffic, spreads it across `cart-api` replicas, health-checks them | **[ops]** |
| 3 | `cart-api` container(s) on the Kubernetes cluster | Runs the cart/checkout code; the cluster schedules, restarts and scales the pods | **[ops]** floor (cluster) / **[mine/Product]** the app code and its behaviour |
| 4 | Postgres | Source of truth for carts and orders | **[ops]** |
| 5 | Redis cache | Hot reads (cart state, repeated lookups) | **[ops]** |
| 6 | AI gateway (DIAL) | Single front door for model calls: routing, per-team limits, cost attribution, audit trail | **[ops]** |
| 7 | Language model | Writes the "summarise my cart" text | **[ops]** floor (hosting, quota) / **[mine/Product]** what counts as a good summary |
| 8 | Observability stack (metrics, logs, traces) | Watches the app and the gateway so a failure is seen before a customer sees it | **[ops]** |

Return path: model → gateway → `cart-api` (merges summary into the cart response) → load balancer → user.

## Diagram

```mermaid
flowchart LR
    U["User (web / mobile / POS)"] --> LB["Load balancer [ops]"]
    LB --> APP["cart-api containers on K8s cluster<br/>cluster [ops] · app behaviour [mine/Product]"]
    APP --> DB[("Postgres [ops]")]
    APP --> CA[("Redis cache [ops]")]
    APP --> GW["AI gateway - DIAL [ops]"]
    GW --> M["Language model<br/>hosting + quota [ops] · summary quality [mine/Product]"]
    M --> GW
    GW --> APP
    APP --> LB
    LB --> U
    OBS["Observability: metrics · logs · traces [ops]"] -.watches.-> LB
    OBS -.watches.-> APP
    OBS -.watches.-> DB
    OBS -.watches.-> GW
```

## Ownership: who keeps it alive, who owns the call

- **[ops]** — load balancer, cluster and container runtime, Postgres, Redis, AI gateway (DIAL),
  the model's hosting and quota, the observability stack. This is the "floor"
  (`modules/800-infra-oper/800-wide-theory.md`, Block 1).
- **[mine/Product]** — what `cart-api` *does* (cart and checkout logic, the summarise step's
  behaviour) and the **acceptance bar**: what counts as a good cart summary, and whether it is worth
  shipping. Operations keeps it alive; it does not decide it was worth building (Block 1,
  "Where you still own the call").
- **Shared / boundary** — the container and the model are split boxes: ops runs them, Product owns
  what they are for. The boundary is the question to ask each time something breaks.

## Assumptions (please confirm or correct)

1. **Replica count (×3)** comes from the kata's fallback sample, not from the brief. Treat as
   illustrative until you know the real number.
2. **Postgres and Redis as ops-owned** assumes managed instances run by a platform team. If MRG's
   product team owns the schema or cache keys, that part is `[mine/Product]`.
3. **Observability scope**: the brief says only "watched by an observability stack"; I drew it
   watching the load balancer, app, database and gateway. The brief does not say whether the cache
   is covered.
4. **Single request path**: the summarise call is drawn inline. If it is async or optional, the model
   branch would hang off the app with a timeout / fallback instead.
5. **Case A shape**: `cart-api` is the kata's worked illustration for Case A. Your own
   1599-BURB-SUP stream would have a different map; this pack stays on Case A as chosen.

## Check against the kata

- Load balancer → container on cluster → database + cache → gateway → model → back to user,
  observability watching: **present**.
- At least one box tagged `[mine/Product]`: **yes** (app behaviour, summary acceptance bar).
- Not yet done: render in [Mermaid Live](https://mermaid.live) and eyeball the layout (kata step 2).
  I have not rendered it.

## Sources

- `modules/800-infra-oper/800-wide-katas.md`, Kata K 8.W.1
- `modules/800-infra-oper/800-wide-theory.md`, Block 1 — What Infrastructure & Operations owns
- `modules/800-infra-oper/artefacts/800-wide/_fallbacks/8.W.1.sample.md` (replica count only)
- `modules/001-reference-cases.md`, Case A
