# Lineage: Meridian Click & Collect, run1

## Source

- **bronze** `700-wide/kata-workspace/bronze/transactions_raw.csv`, 500 rows, columns order_id, customer_id, region, order_date, product_category, amount, quantity, status. Read as text; blank amount = NULL.

## Hops

| # | From | To | Rule (from the brief) | Rows in -> out |
|---|---|---|---|---|
| 1 | bronze | silver `silver/transactions_clean.parquet` | Drop NULL amount first (25 rows). Dedup by order_id keeping highest customer_id (12 rows). Parse order_date (3 formats) to DATE, NN/NN/YYYY read day-first. Keep negative amounts. Keep all other columns. | 500 -> 463 |
| 2 | silver | gold `gold/daily_sales_by_category.parquet` | status = 'completed'. Grain (order_date, region, product_category). total_revenue = SUM(amount). order_count = COUNT(DISTINCT order_id). | 463 -> 365 rows |
| 3 | silver | gold `gold/returns_rate.parquet` | Grain order_date. total_orders = all silver orders that day. returned_orders = status = 'returned'. returns_rate_pct = 100 * returned / total. | 463 -> 271 rows |

## Consumers

- **gold `daily_sales_by_category`**: consumer not named. The request does not name one. **Owner to name the consumer before this table is served.**
- **gold `returns_rate`**: consumer not named. Same as above.

## Status

- DQ score 7/8. Check 2 (total_revenue > 0) fails on 8 gold rows. Gold is not cleared for serving. See `dq-certificate.md`.
- Owners of the open questions (negatives, pending status, empty groups, check 2 blocker call) are listed in `dq-certificate.md` section 7.
