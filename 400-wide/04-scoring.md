---
kata: K 4.W.5 (step 1-2)
title: Trade-off scoring and choice, inventory availability read path
running_case: Case A, Meridian Retail Group
consumes: 01-options.md (K 4.W.2), 02-containers.mmd (K 4.W.3), 03-flow-notes.md (K 4.W.4)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending. The CHOICE below is my proposal; you own it.
---

# K 4.W.5: scoring and choice

> Facts come from Case A (`modules/001-reference-cases.md`) and `00-discovery-context.md`.
> Anything else is marked **[inference]** or **[assumption]**. No SAP, latency or cost figure is a Meridian measurement.

## 1. Trade-off matrix

Rating scale: **Fits** / **Strains** / **Fails-unless**. Each cell has its reason, not a bare rating.

| Constraint | Option 1: event read model (we own the projection) | Option 2: buy inventory-visibility service | Option 3: sync facade over SAP (no stored stock) |
|---|---|---|---|
| **PSD2 SCA latency** (extra round trip on EU checkout) | **Fits.** Stock read is a Redis hit (~5 ms in the K 4.W.4 sketch), so SCA gets the whole budget. | **Strains.** Vendor API sits on the checkout path; its p95 is not ours to tune **[inference]**. | **Strains.** About 490 ms per availability read (K 4.W.4 estimate, SAP 200-600 ms), still inside the 1500 ms in-store target. Do the check before the SCA step, not inside it, and the two do not stack. |
| **SAP batch-update reality** (ECC is the read-only ground truth) | **Fails-unless.** Only as fresh as ECC can emit. If ECC emits in batches **[inference, unknown]**, "live" is a label and the 7% pickup cancellations stay. | **Strains.** Same SAP feed still has to reach the vendor; the vendor does not remove the batch problem. | **Fits.** Reads the source at request time, so nothing to drift. The one option whose answer is as fresh as SAP itself. |
| **Junior-team operability** (MRG team, Lena Park) | **Fails-unless.** Projection, replay, dedupe and drift reconciliation are all theirs to run on Day 1. | **Fits.** Vendor runs the hard part; the team integrates an API. | **Fits.** One service, one call, one failure mode to learn. |
| **Strangler-fig coexistence** (22 stacks, Italy weekly / US bi-weekly / Japan monthly) | **Strains.** Regions read one projection, but every schema change in it ripples to three cadences. | **Fails-unless.** One vendor contract adopted by the slowest region; GDPR/CCPA residency terms depend on the vendor **[inference]**. | **Fits.** Legacy stacks can keep asking SAP as today; the facade is one more reader, nothing to migrate. |
| **18 months / $42M budget** | **Strains.** Kafka feed + projection + reconciliation is the biggest build; cost not in the brief. | **Strains.** Recurring licence against a fixed budget; pricing unknown **[inference]**. | **Fits.** Smallest build; the real cost is SAP read capacity at Black Friday peak **[inference, unknown]**. |
| *Extra: the 7% pickup-cancellation pain* | **Fails-unless** ECC emits near real time. | **Strains**, same dependency. | **Fits** for freshness; **Strains** for peak load. |

**Where the options genuinely diverge:** SAP batch reality and operability. Option 1 wins only if ECC can emit near real time, and it loses the junior-team test; Option 3 is the reverse. PSD2 latency does *not* split them cleanly here (both fit if the stock check precedes SCA), so I did not use it as the tie-break.

## 2. Choice (proposal)

**Option 3 for Phase 1: a synchronous Availability facade over SAP, with a circuit breaker and a "check in store" degraded answer. No stored stock, no SAP-to-cache feed.**

Why the runners-up lost (two sentences, as the kata asks):
- **Option 1** loses on SAP batch reality: if ECC cannot emit near-real-time changes, we build and operate a projection that is no fresher than a nightly snapshot and the 7% does not move, and the junior MRG team inherits its drift and replay.
- **Option 2** loses on strangler coexistence and budget: one vendor contract must be adopted by the slowest of 22 stacks, and recurring licence cost against a fixed $42M is unknown; it also adds the lock-in Tomás Reyes already warned about.

**Tripwire to revisit (in ADR-001):** if measured SAP read p95 on the availability call exceeds the working budget under Black Friday-class load, or SAP read capacity cannot be raised, move to Option 1 (and only then, after confirming ECC can emit changes).

## 3. Three decisions whose reversal costs most

| # | Decision | Source |
|---|---|---|
| 1 | Availability comes from a sync facade over SAP, not a stored copy | the choice above |
| 2 | Cross-service order/cart events transit Kafka with Outbox; no direct sync calls between Order, Cart and Checkout | K 4.W.3 L2 (`bus`) |
| 3 | Customer identity is Auth0 behind our Identity Service, not an in-house IdP | K 4.W.3 L2 (`auth0`) |

## 4. What this choice does to earlier files (not applied here)

- `02-containers.mmd`: **remove** `Inventory Read Cache (Redis)` and the SAP-to-cache `Rel`; add an `Availability API` container (Node.js on EKS) called by Cart and Checkout, which calls SAP. Kafka stays for order/cart events only.
- `03-deps.mmd` / `03-flow-instore-cart.mmd`: the "cache miss, SAP inline" branch becomes the only path. The ~490 ms "miss" figure becomes the happy path; the 90 ms path disappears. Still under 1500 ms, but with little headroom for SAP spikes.
- `03-integrations.md`: `availability.source` loses `CACHE`; `INVENTORY_CACHE_MISS` should be renamed to something like `INVENTORY_SAP_UNAVAILABLE`.
- `02-c4-notes.md` A2 and A3 close (no feed, no cache).

I did not edit those files. Say if you want me to.

## 5. Assumptions to confirm

1. Case A gives no SAP read capacity, ECC event capability, vendor price or Black Friday peak load. The choice rests on those being unknown and on operability being the deciding constraint; a real figure could flip it.
2. All latency numbers are the K 4.W.4 estimates from the kata's reference ranges.
3. "PSD2 does not split the options" assumes the stock check is placed before the SCA step.
4. I chose Option 3. If you read the brief differently (e.g. you know ECC can emit events), Option 1 is the honest alternative and ADR-001 would need to be rewritten.

## Edit log (fill in)

- _To fill by the learner:_ which cell rating you changed, and whether you accept Option 3 or overrule it.
