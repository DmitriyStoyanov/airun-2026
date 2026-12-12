---
kata: K 4.W.4
title: Notes, checks and assumptions for the in-store cart-bridge pack
running_case: Case A, Meridian Retail Group
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending
---

# K 4.W.4: notes

Files: `03-flow-instore-cart.mmd`, `03-deps.mmd`, `03-integrations.md`.

## Kata checks (steps 2, 3, 6)

| Check | Result |
|---|---|
| QR lookup goes to Identity Service | yes |
| Cart pull goes to Cart Service | yes |
| Per-line availability goes to Inventory Cache, not SAP directly | yes |
| `alt` block for the cache-miss path with SAP inline (+400 ms) | yes, plus a second `alt` for "SAP also times out" |
| Dependency graph includes Kafka as async (dashed) | yes |
| POS Client transitive reach named | Apollo, Identity, Cart, Inventory Cache; SAP only on cache miss |
| Contract has resource, verb, auth header, one explicit error mapping | yes |
| Bottleneck sentence at bottom of the sequence file | yes |

## Latency sum (my numbers, not Meridian measurements)

| Step | p95 |
|---|---|
| POS to gateway, network | 15 ms |
| Gateway overhead | 20 ms |
| Identity: QR to customerId | 20 ms (kata fallback value) |
| Cart Service: pull cart | 15 ms (kata fallback value) |
| Inventory Cache: one batched read, 4 SKUs | 5 ms (kata range 1-5 ms per read) |
| Gateway to POS, network | 15 ms |
| **Happy path** | **~90 ms** |
| Cache miss, SAP inline | ~490 ms (90 + 400, SAP range 200-600 ms) |

Against the 1500 ms working target both paths fit. Worst stage: SAP inline, as the kata predicts. Summing p95s is a rough upper bound; real p95 of a chain is not the sum of stage p95s.

## Where this pack departs from earlier files

- **POS Client is not in `02-containers.mmd`** (A6 in `02-c4-notes.md`). The sequence and graph use it as a participant, per the kata. If you keep this flow, add it to the L2.
- **Kafka feeding the cache is the kata's premise, not a decision.** `02-c4-notes.md` A2 left the SAP-to-cache mechanism TBD, and `01-options.md` Option 3 has no cache at all. In `03-deps.mmd` the SAP, Kafka and cache path is dashed and assumed. If K 4.W.5 picks Option 3, the cache and the Kafka arrow go, and every availability read becomes a SAP call; the "+400 ms on miss" becomes "+400 ms every time" and ~490 ms becomes the happy path.
- **Gateway calls Cart and Cache itself in this flow;** the L2 draws Cart Service reading the cache (`Rel(cart, invcache, ...)`). Either is defensible; I followed the kata's participant list (Gateway orchestrates). One sentence to settle in K 4.W.5.
- Auth0 is behind Identity in the L2 and is not drawn in the sequence.

## Assumptions to confirm

1. All latency figures are estimates from the kata's reference ranges; none is measured at Meridian.
2. 600 ms SAP cap, `UNKNOWN` status, `X-Store-Id` header: my choices.
3. Signed QR token and POS-speaks-GraphQL: see `03-integrations.md`.
4. 4 line items comes from the kata's scenario (customer adds 4 items online).

## Edit log (fill in)

- _To fill by the learner:_ which stage or detail in the first AI output you found wrong (SAP on the hot path? no `alt`? Kafka missing? "returns an error" contract?) and what you changed.
