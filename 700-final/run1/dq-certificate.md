# DQ certificate: Meridian Click & Collect, run1

**Score: 7/8 (real, not forced).** Failing check: **(2) total_revenue > 0 in sales**, 8 gold rows.
Status: **not cleared for serving.** A DQ check fails on gold; the blocker-vs-warning call is the data owner's.

- Source: `700-wide/kata-workspace/bronze/transactions_raw.csv` (500 rows, 8 columns)
- Silver: `silver/transactions_clean.parquet`, 463 rows
- Gold: `gold/daily_sales_by_category.parquet` 365 rows; `gold/returns_rate.parquet` 271 rows
- Scripts: `scripts/profile_bronze.py`, `scripts/build.py`, `scripts/verify.py`

## 1. Bronze profile (counted before cleaning)

| Item | Count |
|---|---|
| Rows | 500 |
| Distinct order_id | 485 (15 duplicate extras) |
| NULL / blank amount | 25 (no nulls in other columns) |
| Negative amount | 10 (completed 9, returned 1) |
| order_date `YYYY-MM-DD` | 161 |
| order_date `NN/NN/YYYY` | 170 |
| order_date `Mon DD YYYY` | 169 |
| order_date other formats | 0 |
| Status values | completed 400, returned 75, pending 25 |
| Region / category values | 4 regions x 125 rows; 5 categories (90 to 105 rows each) |

## 2. Row-count reconciliation

- Bronze 500, null-amount rows dropped 25, leaving 475.
- Dedup on the 475 non-null rows by order_id, keeping highest customer_id: 12 dropped, leaving **463**.
- Distinct dropped rows: 37 = 500 - 463 (verified by row identity, not by adding profile numbers).
- Formula: silver = bronze - nulls - dup extras + overlap, so 500 - 25 - 15 + 3 = 463.
- Overlap = 3 is made of 2 rows that are both a null row and a duplicate extra, plus 1 non-null duplicate whose sibling has a null amount. That sibling is removed by the null rule, so the non-null row survives and is not dropped. The 3 is derived from the formula; the direct count of null-and-duplicate rows is 2.
- Counted in DuckDB: silver = 463 rows, 463 distinct order_id, 0 NULL order_date.
- Dedup tie groups (same max customer_id): 0.

## 3. Assumptions (choices I made)

1. `NN/NN/YYYY` is read **day-first** (DD/MM/YYYY). Evidence: 104 rows have a first field > 12, and 0 rows have a second field > 12. The second field is therefore the month.
2. A blank amount is NULL.
3. customer_id is compared as an integer for the dedup tie-break.
4. `Mon DD YYYY` is parsed as English month abbreviations.
5. Check 8 "span" = max(order_date) - min(order_date) in days, on the returns table (364 days here).
6. Gold groups with no rows are absent (no NULL or 0 rows are written). The brief is silent on this, so it is an open decision (see section 7).
7. `status = 'pending'` (22 silver rows) is not named in the brief. Pending rows are excluded from gold 1 (completed only) and included in gold 2's total_orders (all silver orders). Open question.

## 4. Force-test table (score before / during / after)

Each injected row violates only its own check. "New" means failing relative to the clean baseline.

| Check | Rule | Before | Injected row | During | New failures | After |
|---|---|---|---|---|---|---|
| 1 | no null order_date/region/product_category (sales) | 7 | sales row, region NULL | 6 | [1] | 7 |
| 2 | total_revenue > 0 (sales) | 7 | **not injected**: red on clean data | n/a | n/a | 7 |
| 3 | order_count > 0 (sales) | 7 | sales row, order_count 0 | 6 | [3] | 7 |
| 4 | no duplicate grain (sales) | 7 | exact copy of an existing sales row | 6 | [4] | 7 |
| 5 | no null order_date (returns) | 7 | returns row, order_date NULL | 6 | [5] | 7 |
| 6 | returns_rate_pct in [0, 100] | 7 | returns row, pct 150 (returned <= total kept) | 6 | [6] | 7 |
| 7 | returned_orders <= total_orders | 7 | returns row, returned 11 of 10 total (pct kept in range) | 6 | [7] | 7 |
| 8 | span >= 30 days (returns) | 7 | **cannot be force-tested by an injected row** (adding rows only widens the span) | n/a | n/a | 7 |

- Check 2 is red on clean data (8 gold rows, see section 5). Per the rule, it is not force-tested by an extra bad row.
- Check 8 supplementary test, not an injection: restricting returns to one date gives span 0, check 8 fails, score 6/8. This shows the check does fire; it is not a force-test.
- "Before" and "after" both equal the clean score of 7/8. No rule was changed and no data was edited.

## 5. Failing check 2: detail

8 gold groups have total_revenue <= 0. Each is a single completed order with a negative amount, and the negative amount is kept, per the brief.

| order_date | region | category | total_revenue | order_count |
|---|---|---|---|---|
| 2024-01-07 | West | Home | -225.24 | 1 |
| 2024-03-04 | North | Clothing | -416.20 | 1 |
| 2024-05-03 | South | Home | -204.62 | 1 |
| 2024-06-02 | West | Clothing | -213.01 | 1 |
| 2024-07-17 | West | Food | -211.37 | 1 |
| 2024-11-05 | North | Electronics | -27.22 | 1 |
| 2024-11-28 | West | Food | -333.15 | 1 |
| 2024-12-09 | West | Sports | -131.00 | 1 |

Example row: order ORD-44438, customer 2258, West, 2024-01-07, Home, amount -225.24, status completed.

Whether a negative completed amount is a return, refund or error is a business-rule interpretation. It is escalated, not decided here (see section 7).

## 6. Independent recompute (pandas, from silver parquet, not from the SQL)

Gold 1 (completed only), two dates:

| Date | Groups pd / SQL | Revenue pd / SQL | Orders pd / SQL | Max group diff |
|---|---|---|---|---|
| 2024-01-02 | 2 / 2 | 397.60 / 397.60 | 2 / 2 | 0.00 |
| 2024-07-04 | 2 / 2 | 222.66 / 222.66 | 2 / 2 | 0.00 |

Gold 2 (returns_rate), two dates:

| Date | total pd / SQL | returned pd / SQL | pct pd / SQL |
|---|---|---|---|
| 2024-01-02 | 2 / 2 | 0 / 0 | 0.00 / 0.00 |
| 2024-07-04 | 2 / 2 | 0 / 0 | 0.00 / 0.00 |

Both samples are small (2 orders per date). This shows the SQL matches pandas on these dates, not that gold is correct in general.

## 7. Escalations (human-owned, not decided here)

- **Negative amounts** (10 silver rows: 9 completed, 1 returned). Kept as-is. Owner: business / data owner. Meaning of a negative amount is an open question.
- **DQ check 2 failing**: blocker-vs-warning call. Owner: data owner. Gold is not cleared for serving until this is decided.
- **Pending status** (22 silver rows): not in the brief. Gold 1 excludes it; gold 2 counts it in the denominator. Owner: metric owner to confirm.
- **Empty gold groups**: the brief does not say whether to show NULL or 0. Currently absent rows. Owner: metric owner to confirm.
- **Drop rate above 5%**: the brief's rules drop 37 of 500 rows (7.4%), which exceeds the 5% stop-and-ask threshold. The run continued because the request asked for it, but the drop rate and the failing check should be reviewed before anything is served.
- **Personal data**: columns are order_id, customer_id, region, order_date, product_category, amount, quantity, status. No name, email, phone, card or ID-type column. customer_id is a numeric key. No classification tag was provided, and no classification was assigned here.
