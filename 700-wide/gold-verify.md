# K 7.W.4 — Gold verification (silver → gold)

Draft, write mode. Synthetic data, no Meridian facts. Kata: `modules/700-data/700-wide-katas.md`, K 7.W.4.
Script: `700-wide/build-gold.py` (run from `kata-workspace/`, repo `.venv`, Python 3.12.7, DuckDB 2.0.1, 2026-12-13).
Output: `kata-workspace/gold/daily_sales_by_category.parquet`, `kata-workspace/gold/returns_rate.parquet`.

## Metric definitions used (the kata prompt's, not mine)

| Table | Grain | Metrics |
|---|---|---|
| `daily_sales_by_category` | order_date × region × product_category | `total_revenue` = SUM(amount) WHERE status='completed'; `order_count` = COUNT(DISTINCT order_id) WHERE completed |
| `returns_rate` | order_date | `total_orders` = completed + returned (pending excluded); `returned_orders` = returned; `returns_rate_pct` = returned / total × 100, 2 decimals |

## Verification printout

| Check | Result |
|---|---|
| silver rows in | 463 (371 completed, 70 returned, 22 pending) |
| `daily_sales_by_category` rows | 365 |
| Grain (kata step 2): total vs unique (date, region, category) | 365 / 365 → **grain OK** |
| `returns_rate` rows | 271 (one per date that has any order) |
| `returns_rate_pct` range | 0.0 … 100.0, 0 NULLs → **within 0–100** |
| Revenue reconciliation | gold SUM(total_revenue) 89 416.38 = silver completed SUM(amount) 89 416.38 |
| Order reconciliation | gold SUM(order_count) 371 = silver completed rows 371 |
| Zero-returns dates (kata step 4) | 208 dates, all `0.0`, none NULL |

## Spot-check (kata step 3), done in pandas, not DuckDB, from silver

| Date | completed | returned | pending | Expected pct | Gold | Result |
|---|---|---|---|---|---|---|
| 2024-03-23 | 4 | 1 | 0 | 1 / (4+1) = 20.00 | 20.0 (total 5, returned 1) | OK |
| 2024-01-02 | 2 | 0 | 0 | 0 / 2 = 0.00 | 0.0 (total 2, returned 0) | OK |

Denominator check (the kata's top tip): it is completed + returned, pending excluded; 2024-03-23 shows it (5, not 4).

## Things I found that you should look at

1. **Negative amounts are not returns in this dataset.** The bronze generator (K 7.W.2) assigned the 10 negative amounts independently of `status`: in silver, 9 negatives are `completed` and only 1 is `returned`. The 70 `returned` rows carry positive amounts (sum 14 720.54).
   Effect: `total_revenue` for completed orders includes −1 800.24 of "returns", and 8 of the 365 gold rows have negative revenue. The kata's Tips say revenue should be positive except where returns dominate a category on one day; here it is a data-design artefact, not a business effect. The SQL follows the kata's definition; the data does not follow the kata's story ("amount negative for returns"). Decision for you: leave as is and note it, or regenerate bronze so negatives belong to `returned` rows (that would change silver and the K 7.W.2/7.W.3 numbers).
2. **Small-day rates are noisy.** 27 of 271 dates show `returns_rate_pct = 100.0`, 25 of them with a single order (1 of 1). Correct by formula, useless on a dashboard without a minimum-orders note.
3. **COALESCE hides "undefined".** 5 dates have only pending orders (total_orders = 0) and show `0.0` after `NULLIF` + `COALESCE`, the same as 208 real zero-return dates. The kata's step 4 asks for 0.0; for a real consumer I would keep NULL for "no completed/returned orders" and tell them. Dates: 2024-02-18, 03-30, 10-17, 11-07, 12-24.
4. **Rows exist only where there was a completed order.** `daily_sales_by_category` has no rows for date × region × category combos with zero completed orders (365 rows, not a full grid). Fine for the kata's grain, wrong if a consumer expects zeros.

## Assumptions / open

- `total_revenue` rounded to 2 decimals (my choice; the kata's prompt does not say), column type DOUBLE, not FLOAT as the kata's prompt says (DuckDB FLOAT is 32-bit; I kept DOUBLE to avoid rounding drift).
- The SQL was written by the tutor, not generated and compared in DIAL (kata step 1); the review of AI-written SQL is not done.
- Saved next to the other kata notes (`700-wide/`), not in `artefacts/700-wide/` as kata step 5 says; move it if you want the kata's path.
- Not committed, not added to `pipeline-kata.ipynb`; you have not run it. Review pending.
