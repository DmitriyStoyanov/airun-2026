---
kata: 1.W.6
case: A (Meridian Retail Group)
date: 2026-12-12
status: DRAFT (write mode). Thresholds marked [assumption] are my hypotheses, not Meridian facts. Dmitry to confirm or change.
input: 04-use-cases.md, use case #6 (top of the top three after the commodity check; #1 was cut as commodity)
critique: fresh Haiku session, given only the v0 canvas. It named Value, Assumption 3 and Solution as the weakest cells. All three were rewritten below.
---

# Opportunity canvas: order-level pickup-failure predictor

## Problem
"I ordered online, drove to the store, and they could not find my item."

## Users
- Primary: click & collect shoppers who travel to a store for a same-day order.
- Secondary: store associates who deal with the failed pickup at the counter. They also receive the confirmation tasks in this solution.
- Owner: Retail Ops (David Park). His stated worry is the cost of retraining store staff.

## Value
In N pilot stores, cut counter cancellations from the measured baseline to at most 70% of that baseline by day 90, against matched control stores.
- Baseline: the case input says about 7% of click & collect orders are cancelled at pickup. Period and denominator are not given. **To confirm:** measure it on the last 12 months of Snowflake data before the pilot.
- N: **[assumption] 20 stores**, to be agreed with Retail Ops.
- 70% of baseline means about 7% falls to about 4.9%.

## Assumptions
Each one names its check and its stop rule.

1. **The data exists, and most failures are stock failures.** Cancellation records cover at least 12 months. At least 80% carry a readable reason code or free text. In a random sample of 200 cancellations, at least 60% are "item not found or not in stock" (not customer-driven).
   - Check: a Snowflake query plus a manual read of 200 rows.
   - Stop: if fewer than 60% are stock-driven, or fewer than 80% are readable, pause. That also weakens 04's H1 and #9.

2. **Order-side features alone are enough.** Features: SKU, store, category, order lead time, pickup slot, and the store's recent cancellation rate. They are enough that the top 10% of orders by score contain at least 35% of all counter cancellations. That is a lift of 3.5 over a random 10%.
   - Check: an offline back-test on the last 3 months, held out from training.
   - Stop: if lift is below 2, the use case does not stand without the Phase 2 cross-channel inventory data, which arrives from month 8.

3. **A flagged order can be fixed before the customer travels, and the stores can absorb the work.** For orders in the flagged 10%: a store confirm-or-hold task is done within 2 hours for at least 70% of them. At least 30% of orders that would have failed are caught and the customer is told before leaving. No store gets more than 5 confirmation tasks per day [assumption].
   - Check: a 4-week pilot in 5 stores, counting tasks done, time to confirm and failures caught.
   - Stop: if the task-completion rate is below 50%, or Retail Ops rejects the workload, the intervention does not stand. The score is then only useful as input for a message on the product page (#2).

## Solution
A score for each click & collect order, computed at order time and again 4 hours before the pickup slot.
- **Failure label:** the order was cancelled at the counter with a reason of item not found or not in stock, within 24 hours of the pickup slot.
- **One action in the pilot:** an order in the top 10% by score creates a confirm-or-hold task for the store. The customer gets the result before they travel.
- **Out of scope:** the availability message on the product page (#2), alternate-store suggestions (#8), cycle-count dispatch (#3). #2 depends on another team's front-end surface and on Phase 2.
- **Build vs buy:** #1 pickability score from a vendor can feed this model later. See the note in `04-use-cases.md` §3.

## What I could not check
- No Meridian data was seen. The 7% is the only number taken from the case. Everything else is a threshold to test.
- N = 20, 5 tasks per day, 2 hours and 4 hours are placeholders.
- Whether stores have any channel to receive a confirm-or-hold task is not known. That is the #4 feasibility problem from `04-use-cases.md` (F = 2). Check it with Retail Ops before the pilot.
