# ROI sketch for #6 (K 1.W.7): TEST DATA
Source: [raw/06-roi.md](../raw/06-roi.md). All figures are fallback test data, not Meridian facts.

Per region per quarter. Value per recovered order EUR 53.6 (back-calculated). Gross = failed orders x reduction x 53.6. Payback = upfront / (monthly gross - monthly run).

| | Pessimistic | Base | Optimistic |
|---|--:|--:|--:|
| Failed-pickup orders / quarter | 42,000 | 42,000 | 42,000 |
| Reduction | 8% | 20% | 30% |
| Build (one-time, EUR) | 420,000 | 350,000 | 300,000 |
| Change mgmt (one-time, EUR) | 36,000 | 30,000 | 30,000 |
| Run per month (EUR) | 26,000 | 22,000 | 22,000 |
| Payback (months) | 13.4 | 3.0 | 1.6 |

Top drivers: reduction rate, then build cost. Not priced: store task labour, ramp-up. Case does not stand below ~7% reduction. Canvas target (30%) is the optimistic column.
Link: [[canvas-pickup-failure-predictor]], [[queries/roi-for-use-case-6]]
