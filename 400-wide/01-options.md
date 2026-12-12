---
kata: K 4.W.2
title: Meridian Phase 1 — three conceptual options for the inventory / cart-bridge read model
running_case: Case A — Meridian Retail Group
consumes: 00-discovery-context.md (K 4.W.1)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft v2 — review pending
---

# Options: how does the platform read inventory and bridge the online/in-store cart while SAP ECC stays the source of truth?

> Nothing is chosen here. Choosing is K 4.W.5. Facts come from `00-discovery-context.md` (Case A);
> anything not in the brief is marked **[inference]**.
>
> The kata text calls this file `00-options.md`; it is saved as `01-options.md` so it sorts after `00-discovery-context.md`. Rename if needed.

**Decision (one sentence).** Where does an "is it in stock at store X?" answer come from on the cart/checkout path, given SAP ECC stays read-only ground truth and ~7% of click & collect orders are cancelled at pickup because of phantom stock?

**Why this decision.** It touches the pain with a number (7% pickup cancellations), the "live cross-channel inventory" target, the SAP coexistence constraint and the hot path (PSD2 SCA, Black Friday).

**Divergence dimension.** The options differ in *whether the platform keeps its own copy of stock, buys the view, or keeps no copy at all*:

1. We run a copy that SAP changes flow into (stream).
2. Someone else runs the copy (buy).
3. Nobody keeps a copy; we ask SAP at request time (pull, no stored state).

A scheduled-batch copy is just Option 1 with a slow feed, so it is not listed as a fourth idea; it is the worst case of Option 1 (see its "sacrifices").

---

## Option 1 — Event-driven inventory read model (we own a projection)

- **Core idea:** SAP ECC changes are published to Kafka; an Inventory Read Service builds a per-store/SKU projection; cart, checkout and POS read the projection and never SAP.
- **Optimises for:** read latency and hot-path isolation from SAP; one place every channel asks.
- **Sacrifices:** freshness is capped by how SAP can emit changes. If ECC can only emit in batches **[inference: ECC is often batch/IDoc-based; not in the brief]**, this degrades into a periodic snapshot and "live" is only a label. We also own drift, reconciliation, replay and dedupe.
- **Constraint that pressures it hardest:** SAP batch-update reality. If ECC cannot emit near-real-time changes, the 7% pickup cancellations may not fall.

## Option 2 — Buy a cross-channel inventory / order-visibility service (someone else owns the copy)

- **Core idea:** a commercial SaaS holds the cross-channel availability view; SAP data reaches it through some vendor integration **[assumption: shape of integration and the features it offers are vendor-specific, not in the brief]**; our services call its API.
- **Optimises for:** time-to-market and offloading hard domain logic (stock across 1,400 stores) to a vendor that has already solved it.
- **Sacrifices:** vendor lock-in (Tomás Reyes' stated worry), another system on the critical path, less control over freshness guarantees, and recurring cost against a fixed $42M **[inference: pricing model unknown]**.
- **Constraint that pressures it hardest:** strangler-fig coexistence across 22 stacks and 3 release cadences; the vendor contract must be adopted by the slowest region. GDPR/CCPA residency terms also depend on the vendor **[inference]**.

## Option 3 (the boring one) — Synchronous availability facade over SAP, no stored stock

- **Core idea:** one thin Availability API in front of SAP ECC. Every availability check reads SAP at request time; a circuit breaker and a defined degraded answer ("check in store") protect the hot path. No Kafka, no projection, no copy of stock in our platform.
- **Optimises for:** correctness of the answer (closest to the source of record, no drift to reconcile) and operability by the junior MRG team (Lena Park): one service, one call, easy to reason about.
- **Sacrifices:** latency and capacity: every check lands on SAP, which is on the hot path and has its own peak limits **[inference: ECC read capacity not in the brief]**; the hot path is coupled to SAP's availability.
- **Constraint that pressures it hardest:** Black Friday 2024 (a 40-min EU mobile outage in the brief) plus the PSD2 SCA latency budget on EU checkout. "Stores must keep selling" also forces the degraded mode to exist.

---

## Considered and left off the table

- **Scheduled batch snapshot into commercetools.** Same shape as Option 1 with a slow feed, so merged into it, not a separate option.

## One-glance comparison

| | Option 1: event read model | Option 2: buy | Option 3: sync facade |
|---|---|---|---|
| Copy of stock | we run it | vendor runs it | none |
| Optimises for | latency + isolation | time-to-market | correctness + operability |
| Freshness | bounded by what SAP can emit | vendor-defined | real time (per call) |
| Biggest pressure | SAP batch reality | strangler + lock-in | peak load + latency budget |

## Assumptions to confirm

1. Case A names no inventory vendor, event contract, refresh interval or SAP capacity figure; none is invented here.
2. Whether SAP ECC can emit changes near real time is **unknown** and decides whether Option 1 is real.
3. Option 3 is made as strong as I can reasonably make it (breaker + degraded answer) so it is a real candidate, not a strawman; whether its latency fits is exactly what K 4.W.5 should score, not what I decide here.
4. The choice of decision (inventory read model) is the kata's recommended one, not verified against your real project.

## Review notes

A fresh Haiku subagent with no context read the first draft (options: event read model / buy / scheduled snapshot). It flagged that the snapshot and the event model were the same idea, that a few claims were unmarked, and that dropping sync-SAP was weakly argued. All three were fixed in this version: the snapshot was merged into Option 1, sync-SAP replaced it as the boring option, and unsupported claims were tagged.

## Edit log (fill in)

- _To fill by the learner:_ which option you reworded or replaced, whether you accept sync-SAP as the boring option.
