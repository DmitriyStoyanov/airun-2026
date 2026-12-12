# K 7.W.2 — Bronze profile (baseline for K 7.W.3 cleaning)

Draft, write mode. Dataset is **synthetic** (no Meridian data). Kata: `modules/700-data/700-wide-katas.md`, K 7.W.2.
Running case is Case A (Meridian Retail); the kata's own data is a generic retail set (Case C pattern) — nothing here is a Meridian fact.

## Files

- Generator: `700-wide/generate-bronze.py` (seed 42; exact counts rather than probabilities, so numbers repeat on every run)
- Profile query runner: `700-wide/profile-bronze.py` (DuckDB, CSV read as `all_varchar` so mixed dates don't break the read)
- Data: `700-wide/kata-workspace/bronze/transactions_raw.csv` (500 rows, 8 columns)

## Profile output (run 2026-12-12, Python 3.12.7, DuckDB 2.0.1)

| Check | Result | Kata target |
|---|---|---|
| Total rows | 500 | 500 |
| Null `amount` | 25 (5%) | ≈25 |
| Null in all other columns | 0 | — |
| Duplicate `order_id` rows (count − distinct) | 15 (3%) | ≈15 |
| Distinct `order_id`s that repeat | 15 (each appears twice) | — |
| Negative `amount` (returns) | 10 (2%) | 2% |
| `amount` min / max | −416.20 / 499.88 | — |
| `status` | completed 400 / returned 75 / pending 25 | 80/15/5 |
| `region` | North 125, South 125, East 125, West 125 | even |
| `order_date` formats | `DD/MM/YYYY` 170, `Mon DD YYYY` 169, `YYYY-MM-DD` 161 | ≥3 formats |

## Numbers to carry into K 7.W.3

- bronze rows **500**, null amounts **25**, duplicate rows **15**.
- Expected silver, if nulls and duplicates are disjoint: 500 − 25 − 15 = **460** rows. Nulls and duplicates do overlap: I checked, 4 rows in repeated-`order_id` groups have a null `amount`. So 460 is not the answer; the count depends on the dedup rule and its order versus the null filter (one quick try, null filter first then keep one row per `order_id`, gave 463). Settle the rule in K 7.W.3 before trusting any number.
- Negative amounts (10) are returns, not errors: decide in K 7.W.3 whether to keep them.

## Things to know / my choices

- The "duplicate" rows reuse another row's `order_id` but keep their own customer, date and amount, so they are key collisions, not exact copies. Dedup rule (keep first? keep latest?) is a K 7.W.3 decision.
- `DD/MM/YYYY` is ambiguous when day ≤ 12 (e.g. `12/06/2024`). K 7.W.3 must fix the parse order explicitly (this generator writes day first).
- Status split is exact 400/75/25; real data would not be this tidy. Exact counts were my choice so the verification math is checkable.
- Kata step 4 asks AI to write the profiling SQL. I wrote it myself in `profile-bronze.py`; no AI-generated version was compared.
- Not committed. Your review is pending.
