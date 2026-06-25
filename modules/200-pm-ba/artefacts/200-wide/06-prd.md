---
feature: AI availability assistant
date: 2026-05-26
---

# PRD (one page) — AI availability assistant

**Problem.** Online stock doesn't match the shelf ("phantom stock"), so ~7% of click-&-collect
orders are cancelled at pickup — shoppers drive over for nothing and stop trusting "in stock".

**Vision.** A click-&-collect shopper reserves knowing the item is really on the shelf at the
store they chose, and only drives over when it is.

**Target user.** Click-&-collect shoppers who reserve online to avoid a wasted trip.

**Top stories (with ACs).**
1. Real-stock badge with the time the count was taken ("stock unconfirmed" when the sync is stale).
2. Confidence level when stock is uncertain (AI Eval Card: show "likely available" only at ≥0.8; refuse on missing inputs; fall back to raw figure).
3. Nearest store with confirmed stock suggested (offer home delivery when none is in range).
4. No-identity stock check (non-PII signals only; identity stripped before the model call).

**Scope boundary.** In: real-stock badge, confidence display, nearest-confirmed-store, no-identity
path. Out: reserve-and-hold, home-delivery stock promises, store-associate tools.

**Success metric.** Phantom-stock cancellations at pickup, weekly, split by store tier;
baseline 7% → target ≤2% within two quarters. Guardrail: reservation volume ≥ baseline.

## Decision Memory
**Decision:** ship the honest-confidence display in v1 rather than a single flat "in stock" badge.
**Rationale:** the SAP sync lags 15–30 min, so a flat badge would overstate certainty and recreate
the phantom-stock trust problem the metric depends on; an honest confidence level is what makes a
"yes" believable. **Rejected alternative:** a flat "in stock / out of stock" badge — simpler to
build and more familiar to shoppers, but it hides the staleness that causes the cancellations, so
it would move the cancellation metric little while looking like progress.
