---
kata: K 4.W.6
title: Placed pattern catalog for the strangler cutover, Phase 1
running_case: Case A, Meridian Retail Group
consumes: 02-containers.mmd (K 4.W.3), 04-adr-001..003.md (K 4.W.5), 04-scoring.md
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending. No AI session was run for this kata: the tutor evaluated the nine patterns itself. Rows 1-6 are proposals you own.
---

# K 4.W.6: placed pattern catalog

> Facts come from Case A (`modules/001-reference-cases.md`), `00-discovery-context.md` and the ADRs.
> Anything else is marked **[inference]** or **[assumption]**.
> **Container names follow the K 4.W.5 choice** (ADR-001: sync Availability API over SAP, no Redis cache, no SAP-to-cache feed). `02-containers.mmd` has not been updated yet and still shows `Inventory Read Cache`. Rows below use the post-ADR picture.

## 1. Placed patterns (kept)

| # | Pattern | Where on L2 | Meridian constraint it addresses | Trade-off |
|---|---|---|---|---|
| 1 | **Strangler Fig** | Apollo GraphQL Gateway: per-operation routing, new services for `/v2` operations (cart, checkout, availability, identity), legacy regional stack for everything else. First slice: the inventory availability read, behind the Availability API **[assumption: first region and first slice are my pick, the brief names none]** | CTO mandate: strangler only, no Big Bang; "stores must keep selling"; 22 stacks coexist; Italy weekly / US bi-weekly / Japan monthly cadences (Case A) | The routing table in the Gateway becomes a long-lived deployment dependency; it cannot be deleted until the last region cuts over, and a bad route change hits every region. The Gateway must stay free of business logic (L2 description) or it becomes the "new monolith" Tomás Reyes fears. |
| 2 | **Outbox** | Checkout Service and Cart Service: event row written in the same transaction as the state change in their own DB (Order DB for Checkout), relay publishes to Order Event Bus (Kafka). **[assumption: Cart needs its own store for the outbox table, L2 shows none]** | Order and cart events must not be lost or duplicated if the service crashes between DB write and publish; ADR-002 | The relay is one more component to run, plus consumer idempotency and dead-letter handling. The junior MRG team (Lena Park) owns it from Day 1. |
| 3 | **Circuit Breaker** | Availability API → SAP ECC (the hot path after ADR-001); Checkout → Stripe; Identity Service → Auth0 | SAP ECC is read-only ground truth and now on every availability check; Stripe and Auth0 outages must not stall Cart and Checkout; "stores must keep selling" | Timeouts and thresholds must be tuned against measured p95, which we do not have (SAP 200-600 ms is a kata range, not a Meridian figure). A wrong threshold trips on a normal spike and turns every answer into "check in store". |
| 4 | **Bulkhead** | Checkout Service: separate adapter, connection pool and pod set per payment method (card/Stripe, Postepay/Satispay, PayPay, Klarna). Second place: Availability API gets its own pool, separate from the Cart/Checkout request threads | Local payment methods in Italy, Japan and the Nordics must not share fate; a SAP slowdown must not exhaust threads that Cart and Checkout need | More pods and lower utilisation; more configuration per region for a small team. Partitioning pools needs real traffic numbers **[unknown]**. |
| 5 | **BFF** | Web App and Mobile App each get their own BFF between the app and the Apollo Gateway. POS is a third surface but is **not on L2** (open point from K 4.W.3) **[assumption]** | Web, mobile and POS have diverging needs (the signature moment is POS finding the online cart by loyalty QR) | A BFF per surface = codebases to keep aligned, and logic can leak from the Gateway into BFFs. Federation already gives one graph, so two BFFs may be more than Phase 1 needs: this is the weakest of the five kept rows. |
| 6 | **Anti-Corruption layer on the Availability API** (not on the kata's list, see §3) | Availability API: translates SAP ECC's model to Meridian's availability answer (`available / low / unknown`) and hides SAP from every other container | ADR-001 summary: no service calls SAP directly; SAP's model must not leak while 22 stacks and SAP stay | Another mapping to maintain; if SAP's data is dirty (phantom stock, the 7% cancellations), the layer cannot fix it, only label it. |

Rows 1-5 are patterns from the kata's list. Row 6 is a pattern I added because ADR-001 already implies it; drop it if you want the table to hold only the kata's nine.

## 2. Considered and rejected for Phase 1

| Pattern | Why not (Phase 1) |
|---|---|
| **CQRS** for inventory | ADR-001 removed the stored stock copy, so there is no read side to separate. Revisit only if the tripwire in ADR-001 fires and Option 1 (projection) comes back; then the projection *is* the read model, not a second pattern on top. |
| **Event Sourcing** | One reason to want it (audit of order state) is already covered by Outbox + Order DB. Cost: replay, schema evolution, snapshotting, all on a junior team inside an 8-month Phase 1. No Phase 1 container needs an event log as the source of truth. |
| **Saga** (as a framework) | Checkout talks to one external system with a state machine (Stripe, async webhook) and one DB. A compensating flow inside Checkout Service is enough. A Saga becomes worth a look when Order, Payment and Loyalty are separate owners (Phase 2). **[inference]** |
| **Pipe & Filter** | Fits batch/stream processing chains; Phase 1 has none on the request path. Snowflake + dbt pipelines are Data-track work, not on this L2. |
| **Service mesh** (Istio/Linkerd, if an AI suggests it for resilience) | Deployment-level concern, not a design pattern; adds operations the junior team cannot absorb. Tip from the kata: revisit in Phase 3. |

## 3. Open questions for review

1. **Placed on a container that is not on L2 yet:** Availability API (ADR-001), BFFs and POS. `02-containers.mmd` needs the K 4.W.5 edits (remove Redis cache and SAP feed, add Availability API) before rows 3, 4 and 6 match the diagram.
2. **Which legacy stack is strangled first?** The kata says to name it. Case A does not, and I will not invent one. Candidates by cadence: Italy (weekly) is the easiest to change fast, Japan (monthly) the hardest. Pick one and edit row 1.
3. **Bulkhead on the Availability API** is my extension to the kata's payment example; check that it is not just a thread-pool setting inside the service.
4. **BFF count:** two BFFs or none? Row 5 is the one I trust least.
5. **Row 6** is outside the kata's nine patterns; keep or cut.

## 4. Assumptions to confirm

- First strangled slice = inventory availability read; first region not chosen.
- Choice from `04-scoring.md` (Option 3) stands; if you overrule it, rows 3, 4, 6 change and CQRS/Outbox-from-SAP come back on the table.
- All latency and SAP-capacity statements are the K 4.W.4/4.W.5 estimates, not Meridian measurements.
- Trade-offs are my reading of the pattern costs, with Case A's team facts (junior MRG team, 3 SIs, 8-month Phase 1).

## Edit log (fill in)

- _To fill by the learner:_ which rows you cut or moved, which pattern you rejected after pushing back, the first strangled region.
