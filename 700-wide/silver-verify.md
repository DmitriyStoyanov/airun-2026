# K 7.W.3 — Silver verification (bronze → silver)

Draft, write mode. Synthetic data, no Meridian facts. Kata: `modules/700-data/700-wide-katas.md`, K 7.W.3.
Script: `700-wide/clean-silver.py` (run from `kata-workspace/`, Python 3.12.7, DuckDB 2.0.1, 2026-12-12). Output: `kata-workspace/silver/transactions_clean.parquet`.

## Rules applied (the kata's, not mine, except where marked)

1. Drop rows with `amount IS NULL` **first**.
2. `order_date` → DATE with `TRY_STRPTIME`: `%Y-%m-%d`, `%d/%m/%Y` (day first, my choice, same as the generator), `%b %d %Y`.
3. Dedup by `order_id`, keep highest `customer_id` (`ROW_NUMBER() ... ORDER BY customer_id DESC`).
4. Keep the 10 negative amounts (returns).

## Verification printout

| Check | Result |
|---|---|
| bronze rows | 500 |
| silver rows | **463** |
| null amount | 0 |
| null order_date | 0 (all 500-row formats parsed) |
| duplicate order_id | 0 |
| negative amounts kept | 10 |
| order_date type | DATE (2024-01-02 … 2024-12-31) |
| kept row = max customer_id per order_id | 0 mismatches |

## Row-count math

- Kata formula: 500 − 25 nulls − 15 duplicates = **460**. Silver is 463, +3, inside the kata's 10% tolerance but not equal.
- Why: 3 of the 15 duplicate rows disappear with the null filter. 3 duplicate groups contain a null amount (4 null rows): in 2 groups the null row is one of the pair, so the group stops being a duplicate; in 1 group both rows are null, so the whole id is gone. Dedup then removes 12, not 15.
- Exact: 500 − 25 (nulls) − 12 (dedup after null filter) = **463**. The query for 12 is in the script, and it matches the parquet count.
- With dedup first, then null filter, the count could differ (the highest customer_id row could be the null one). Not run; the order is the kata's choice, and I followed it.

## Assumptions / open

- `DD/MM/YYYY` read day-first. Ambiguous values (day ≤ 12, e.g. `12/06/2024`) cannot be proven right from the data alone; one spot check (`12/06/2024` → 2024-06-12) was done.
- "Highest customer_id wins" is the kata's tiebreaker, not a business rule. The duplicates are key collisions with different customers, so a real project would ask the data owner.
- The SQL was written by the tutor, not generated and compared in DIAL (kata step 2); kata step 3 (review of AI SQL) is not done.
- Not committed; review pending.
