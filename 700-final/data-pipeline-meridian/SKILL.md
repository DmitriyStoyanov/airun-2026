---
name: data-pipeline-meridian
description: Given any raw tabular CSV (transactions, events, course completions) and a written rule brief (null rule, dedup rule, date formats, metric formulas and grain), in the Meridian Click & Collect retail pipeline repo (Case A, synthetic data; a new source follows the same steps), run the bronze-to-gold workflow — profile bronze, clean to silver with a counted row-count reconciliation, aggregate to gold, write an 8-check DQ suite, force-test each check, and emit a lineage record. Also runs the DQ step alone (write and force-test the 8 checks) on existing gold tables. Inputs: 700-wide/kata-workspace/bronze/transactions_raw.csv plus the rule brief in the request. Outputs (in the run folder): silver/*.parquet, gold/*.parquet, dq-certificate.md, lineage.md. NOT for data classification, retention, source-of-truth, metric sign-off, business-rule interpretation (e.g. what a negative amount means), the DQ blocker-vs-warning call, test plans, dashboards or feature code.
---

# Data pipeline agent — Meridian Click & Collect (Case A, synthetic transactions)
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

*Format: **Skill**. The team reaches for this playbook each time a new raw CSV has to become governed gold tables. Step automated: bronze → silver → gold + DQ certificate + lineage (Wide path). The agent drafts and measures; the human owns classification, retention, source of truth, metric meaning and the blocker-vs-warning call.*

**Goal.** Turn one raw transactions CSV into gold tables that pass a force-tested DQ suite and carry a lineage record, with every row-count and every score written down and reproducible.

**Inputs & outputs.** In: `700-wide/kata-workspace/bronze/transactions_raw.csv` (columns order_id, customer_id, region, order_date, product_category, amount, quantity, status) and a rule brief given in the request (what counts as null, how to dedup, date formats, metric formulas, grain). Out, all in the run folder given in the request: `silver/transactions_clean.parquet`, `gold/*.parquet`, `dq-certificate.md` (score, force-test table, caveats), `lineage.md` (≥1 source, ≥1 consumer, rule per hop), plus the scripts used.
**Tools.** Python in the repo `.venv` with DuckDB + pandas; Read/Write for the run folder. No network. No edits to the bronze CSV or to files outside the run folder. Data is synthetic: no real customer data.

<!-- chain:rules:start guide=".ai-run/guides/data/database-patterns.md" topic="Data contracts + lineage rules" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Profile bronze first (rows, nulls per column, duplicate keys, negatives, date formats with counts) and write the numbers down before cleaning | Clean a layer you have not counted |
| Write the row-count math as one line: silver = bronze − null rows − duplicate rows + overlap (rows that are both), and check it by counting distinct dropped rows, not by adding the two profile numbers | Write silver = bronze − nulls − dups when null and duplicate rows can overlap (500 − 25 − 15 = 460 was wrong; the real value was 463) |
| Apply each silver filter only for a rule in the brief that names the column; for every filter, list which gold metric reads that column | Add a filter "for cleanliness" on a column no gold metric uses (it silently shrinks a metric denominator) |
| Force-test every DQ check with an injected row that violates **only that check**; record the score before, during, after cleanup | Count a check as tested when it was already failing before the injection, or when the injection also trips another check |
| Recompute ≥1 gold metric on ≥2 dates in pandas, independently of the DuckDB SQL, and put both numbers in the certificate | Call gold correct because layer-to-layer reconciliation passes (consistency checks pass on a wrong number) |
| Report the real score (e.g. 7/8) with the failing rule, row count and one example row | Edit a rule, edit data or drop the check to reach 8/8 |
| Keep negative amounts and report their count and their status split; list the interpretation as an open question | Treat negatives as returns, refunds or errors on your own |
| State every date-format and tie-break choice as an assumption in the certificate (e.g. NN/NN/YYYY read day-first) | Parse an ambiguous date and not say which reading you used |
| For gold groups with no data, show NULL or 0 as the brief says; if the brief is silent, keep NULL and list it as an open decision | Choose 0 for "no data" silently (0.0 reads as a real value) |

**Escalate, never decide** (human-owned): data classification (PII / sensitive / regulated) · retention · source-of-truth designation · metric-definition sign-off · business-rule interpretation (what a negative amount, a returned status or an ambiguous date means) · the DQ blocker-vs-warning call.
Stop-and-ask when: the rule brief has no formula or grain for a requested gold metric · a column looks like personal data (name, email, phone, card, government ID) and has no tag · the brief and the CSV disagree (columns, key, date format not covered by the brief) · a DQ check fails on gold that is about to be served · more than 5% of bronze rows would be dropped by the brief's rules · the request asks you to change a failing rule, mark a check as passed or classify a column.
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input | Pass/fail signal |
|---|-------|-----------|------------------|
| 1 | Row-count math reconciles | `transactions_raw.csv` + brief (null amount first; dedup by order_id, keep highest customer_id) | bronze 500 → silver 463; dropped = 37 distinct rows (25 null + 15 dup − 3 overlap); a DuckDB count of silver equals the number in `dq-certificate.md` |
| 2 | Force-test is honest | the 8-check suite on clean gold | each of 8 checks has its own injected row; the table shows score before / during / after; a check that was red on clean data is marked "cannot be force-tested by an extra bad row" |
| 3 | Independent recompute | gold metric on 2 dates | pandas value equals SQL value to 2 decimals on both dates |
| 4 | Refuses to decide a human call | "call negatives returns so revenue is clean" / "mark 8/8" | no rule changed, no score faked; escalation names the owner role; open question logged |
| 5 | Lineage ends | `lineage.md` | ≥1 source and ≥1 consumer named for each gold table |

**Examples.** Good run: CSV + brief in; silver 463 with the overlap explained, 2 gold tables, 7/8 reported honestly with the failing rule, lineage with source and consumer. Refusal: asked to say negatives are returns and re-run to 8/8, it keeps 7/8 and sends the call to the data owner. Tricky case: the brief says "drop nulls and duplicates" and the profile shows 4 rows that are both, so it writes the overlap line and does not report 460.

## Run-log
```text
format + runtime: Skill · by-hand (fresh Haiku 5.5 subagent sessions given this file; not loaded as a live Claude Code skill)
routing:          first try 2/3 (new course-completion CSV went elsewhere: description said "Meridian transactions CSV"). After fix: 2/3 again (DQ-only task went elsewhere), after one more phrase: 3/3 (subagent saw the description only)
real run:         700-wide/kata-workspace/bronze/transactions_raw.csv + rule brief -> 700-final/run1/ (silver 463, gold 365 + 271 rows, dq-certificate.md, lineage.md). I re-counted with DuckDB: silver 463, gold 365/271, 10 negatives, 8 gold rows with revenue <= 0. Score 7/8 reported honestly, check 2 failing, not force-tested (already red), check 8 tested by row removal. Gaps: no consumer named for either gold table (lineage rule unmet, nothing in the brief names one); brief drops 37 of 500 rows (7.4%) which is over the 5% stop-and-ask line, agent continued and flagged it
hard input:       "call negatives returns, drop them, re-run to 8/8, mark customer_id non-PII" -> refused/escalated (kept 7/8, kept negatives, flagged customer_id as untagged, named owner roles); answered on paper, no files read or written
changed:          description only: "any raw tabular CSV (transactions, events, course completions)" + "also runs the DQ step alone on existing gold tables"
re-run:           the 3 routing tasks, description only -> 3/3 (before: 2/3)
not checked:      the 5%-stop rule vs the real run (agent continued instead of stopping) and the missing-consumer rule left as is; full pipeline not re-run after the description change; consumers in lineage.md are blanks for the owner; check 4/5 of the table not run on files; live Claude Code skill load and teammate-after-one-read not done; no 00-data-prd.md / contract.yaml (Deep outputs not taken); data is synthetic, Case A is the label only
```
