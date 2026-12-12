# Query: how would you calculate ROI for use case #6 for this client?
Answered from the wiki on 2026-12-12. Sources: [[roi-pickup-failure-predictor]], [[canvas-pickup-failure-predictor]], [[use-cases]], raw/06-roi.md, raw/05-canvas.md.

**Method (from 06-roi.md).** Gross value per quarter = failed-pickup orders x reduction x value per recovered order. Net monthly = gross/3 - run cost. Payback = (build + change management) / net monthly, counted from go-live.

**Which inputs are known.** Only the 7% cancellation rate is a case fact (00-playground). The 42,000 orders, 20/8/30% reductions, EUR 53.6 per order and all costs are fallback test data and must be replaced with Meridian figures.

**What the canvas adds.** Measure the 12-month baseline in Snowflake first. The pilot target is 70% of baseline (30% reduction), which is the optimistic column, not the base. Stop rules: lift < 2, task completion < 50%.

**Not in the wiki, so not answered.** Store task labour cost, ramp-up, scale link between 20 pilot stores and "one region", refund share. These stay open.

Test-data result: payback 13.4 / 3.0 / 1.6 months (pessimistic / base / optimistic).
