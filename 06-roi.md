---
kata: 1.W.7
case: A (Meridian Retail Group)
date: 2026-12-12
status: DRAFT (write mode). Dmitry to review.
input: 05-canvas.md (use case #6, order-level pickup-failure predictor)
data basis: TEST DATA from modules/100-consulting-sme/artefacts/100-wide/_fallbacks/1.W.7.sample.md. These are not Meridian facts. Every figure labelled "test data" must be replaced before an exec review.
---

# ROI sketch: order-level pickup-failure predictor

## 1. Scope and how the numbers were built
- Scope: one region, per quarter, same as the fallback sample. The canvas pilot is 20 stores, and the link between the two scales is not known (see §6).
- Value of one recovered order is back-calculated from the fallback table: EUR 180k / (8% x 42,000) = EUR 53.6. It gives the same value in all three fallback rows, so it is consistent.
- Gross value per quarter = failed-pickup orders x reduction x EUR 53.6.
- Payback = upfront cost / (monthly gross value - monthly run cost). Counted from go-live. There is no ramp-up, which flatters every scenario (see §6).

## 2. Cost lines

| Line | Pessimistic | Base | Optimistic | Source / flag |
|---|---:|---:|---:|---|
| Build (one-time) | EUR 420k | EUR 350k | EUR 300k | Base: test data (fallback). Range: **[assumption] +20% / -15%**, unverified |
| Change management (one-time) | EUR 36k | EUR 30k | EUR 30k | Base: test data (fallback). Pessimistic +20%, unverified |
| Run per month (inference, monitoring, support) | EUR 26k | EUR 22k | EUR 22k | Base: test data (fallback). Pessimistic +20%, unverified |
| Store confirm-or-hold tasks | not priced | not priced | not priced | Fallback treats it as absorbed by store ops. Canvas cap is 5 tasks/day/store, about 9,000 tasks/quarter at 20 stores = 100/day x 90 days. Hours and EUR rate are **unverified**. David Park's worry about staff cost sits here |

Upfront cost (build + change): pessimistic EUR 456k, base EUR 380k, optimistic EUR 330k.

## 3. Value lines

| Driver | Pessimistic | Base | Optimistic | Source / flag |
|---|---:|---:|---:|---|
| Failed-pickup orders / quarter | 42,000 | 42,000 | 42,000 | Test data (fallback): "internal pickup-volume export, 2026-Q1". Not seen for Meridian. **unverified for Meridian** |
| Reduction in failed pickups | 8% | 20% | 30% | Range from the fallback, itself an analogue of competitor rollouts. **unverified — confirm before exec review.** The canvas target (to 70% of baseline) is the 30% column, so it is the optimistic case here, not the base |
| Value per recovered order | EUR 53.6 | EUR 53.6 | EUR 53.6 | Back-calculated from the fallback. The fallback calls it a finance model with partly estimated parts. **unverified (components)** |
| Gross value / quarter | EUR 180k | EUR 450k | EUR 675k | Calculated |
| Gross value / month | EUR 60k | EUR 150k | EUR 225k | Calculated |
| Net value / month (after run cost) | EUR 34k | EUR 128k | EUR 203k | Calculated: pessimistic uses the higher run cost |

Not counted in value: refund share, lost-customer risk avoided, associate time at the counter. The fallback marks the refund share (~30%) unverified, so I left it out rather than add it.

## 4. Payback

| Scenario | Upfront | Net value / month | Payback from go-live |
|---|---:|---:|---|
| Pessimistic | EUR 456k | EUR 34k | **13.4 months** |
| Base | EUR 380k | EUR 128k | **3.0 months** |
| Optimistic | EUR 330k | EUR 203k | **1.6 months** |

My payback is shorter than the fallback sample (11 / 5 / 3 months). The sample probably includes a ramp-up or other costs I cannot see. Which is right is **unverified**. I would not quote either number until the ramp is agreed.

The pessimistic case is above 12 months, so the kata tip ("push harder if it pays back inside 12 months") is met. Stress test: at a 4% reduction (half the pessimistic case, below the fallback's own kill line of 7%) gross value is EUR 30k/month, net is about EUR 4k, and payback is about 100+ months. The case does not stand below roughly 7%.

## 5. Top two sensitivity drivers (each moved +/-20%)

Payback in months, scenario base and pessimistic.

| Driver | Base -20% | Base +20% | Pessimistic -20% | Pessimistic +20% |
|---|---:|---:|---:|---:|
| 1. Reduction rate (value per order moves the same way, since gross = orders x reduction x value) | 3.9 | 2.4 | 20.7 | 9.9 |
| 2. Build cost | 2.4 | 3.5 | 10.9 | 15.9 |
| Run cost (for comparison) | 2.9 | 3.1 | 11.6 | 15.8 |

1. **Reduction rate** (with value per recovered order, which acts the same). It is the driver with the weakest source, so it needs checking first. On the canvas it ties to Assumption 2 (lift) and Assumption 3 (30% of failures caught, tasks done in time). Their stop rules (lift below 2, task completion below 50%) pull the reduction toward the pessimistic end.
2. **Build cost**. Run cost moves payback least.

Decomposition: value per order = refund avoided + retained margin + associate time. Splitting it is the next step, because the fallback marks parts of it as estimated.

## 6. What I could not check
- Meridian data: none seen. All numbers except the 7% in the canvas come from the fallback test data.
- Scale mismatch: 42,000 failed orders per quarter is "one region" in the fallback. The canvas pilot is 20 stores. Which number applies to the pilot is unknown. 42,000 failed orders also implies about 600k click & collect orders per quarter at 7%, derived, not seen.
- Ramp-up and time to build are not modelled. Payback is from go-live.
- Store task labour is not priced (§2).
- No external benchmark for the reduction range was searched in this draft. The fallback range is an unverified analogue.
- Arithmetic is rounded by hand. Re-check it in a spreadsheet if you move this to `06-roi.xlsx`.
