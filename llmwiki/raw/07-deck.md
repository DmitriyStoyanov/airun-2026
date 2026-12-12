---
kata: 1.W.8
case: A (Meridian Retail Group)
date: 2026-12-12
status: DRAFT, patched after pre-mortem 1.W.9 (see 08-pre-mortem.md). Dmitry to review and trim by hand (kata step 2).
input: 05-canvas.md, 06-roi.md (the kata names 06-roi.xlsx; only the .md exists)
data basis: the ROI figures are TEST DATA from the 1.W.7 fallback, not Meridian facts. Slide 6 says so on the slide.
---

# Executive narrative: order-level pickup-failure predictor

Each slide body is at most 30 words. Speaker notes are not counted.

## 1. Context
Meridian Retail Group offers click & collect. About 7% of orders are cancelled at the pickup counter. Period and denominator are not yet measured.

> Note: 7% is the only number from the case. Measuring it on 12 months of Snowflake data is the first task of the pilot.

## 2. Problem
"I ordered online, drove to the store, and they could not find my item." The shopper loses a trip. The associate handles the failure at the counter.

> Note: two people carry the cost, the shopper and the associate. The Retail Ops owner, David Park, worries about the cost of retraining store staff.

## 3. Opportunity
Whether a failure can be predicted per order is tested first. A generic availability score is a commodity. The value is in the action taken on the score.

> Note: patched after pre-mortem (08): the first draft stated prediction as fact. Back-test comes before any build spend. A vendor pickability score was cut as commodity in the use-case review (04). A vendor score can feed this model later.

## 4. Solution
Score every click & collect order at order time and again 4 hours before pickup. The top 10% get a store confirm-or-hold task. The customer hears the result before travelling.

> Note: one action only. Product-page messages, alternate-store suggestions and cycle-count dispatch are out of scope for the pilot.

## 5. Value
In 20 pilot stores, cut counter cancellations to at most 70% of baseline by day 90, against matched control stores. About 7% falls to about 4.9%.

> Note: 20 stores is a placeholder to agree with Retail Ops. The 70% target is a 30% reduction, which is the optimistic column on the next slide.

## 6. ROI
Test data, not Meridian facts. Per region per quarter: base 20% reduction, EUR 450k gross value, before store task cost. Payback 3.0 months base, 13.4 pessimistic. Pilot target is 30%.

> Note: patched after pre-mortem (08): gross vs net and 20% vs 30% now labelled on the slide. Ramp-up is not modelled and store labour is not priced. Optimistic is 30% reduction and 1.6 months. Below roughly 7% reduction the case does not stand. I would not quote the payback until the ramp-up is agreed. The sample set shows 5 months for the base case.

## 7. Risks
Binding gate: stores must confirm flagged orders within 2 hours. Below 50% task completion, the intervention fails. Also unproven: data quality, model lift of 2 or more, store workload cost.

> Note: this is Assumption 3 of the canvas, the weakest cell in the critique. If it fails, the score only feeds a product-page message. Store labour is not priced in the ROI.

## 8. Ask
Approve phase 1 only: baseline and back-test, no build spend. EUR 380k build is released on a go decision. Retail Ops names one store-task owner.

> Note: patched after pre-mortem (08): the first draft asked for the full EUR 380k before the baseline existed. Phase 1 cost is not estimated and must be sized with Retail Ops. EUR 380k (build 350k + change management 30k) is the base upfront cost from test data. Pessimistic is EUR 456k. Whether stores have any channel to receive a task is unknown, and Retail Ops must confirm it.

## 9. Timeline
First, baseline and a 3-month back-test; go or no-go on the build. Then a 4-week trial in 5 stores, then a 90-day pilot in 20 stores with matched controls.

> Note: the scale-up decision comes after day 90. Durations of the first step and of the build are not estimated. Dates need agreement with Retail Ops.

## 10. Next steps
Measure the 12-month baseline in Snowflake. Read 200 cancellations. Run the back-test. Confirm the store task channel with Retail Ops. Replace test-data ROI figures with Meridian figures.

> Note: each step has a stop rule in the canvas. If fewer than 60% of cancellations are stock-driven, we pause before any build spend.

---

## What I could not check
- Every ROI figure (slides 6 and 8) is fallback test data. Replace before an exec review.
- Canvas target (30% reduction) and ROI base case (20%) differ. Slide 5 uses the canvas, slide 6 the ROI base. Decide which one the room sees.
- The ask (5 trial stores, one named owner) is my proposal. It is not in the canvas or the ROI.
- Timeline durations are not in the canvas. I did not invent them.
- No visual review of the PDF layout beyond the word count.
