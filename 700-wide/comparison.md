# K 7.W.7 — Hand the pipeline to a coding agent: comparison

Draft (write mode, tutor-written). Please read it and overwrite the verdicts you disagree with.
Running case: Case A. The kata dataset is "Online course completion events", per the kata prompt.

**Agent used:** a fresh Haiku 5.5 subagent, given the kata's hand-off prompt verbatim plus logistics
(work folder, venv, DuckDB 2.0 note). This is a supervised fallback, not an async coding agent such as
Claude Code or Cursor. The work is in `700-wide/agent-run/`.

## What the agent built (re-run by me, seed 42)

- Raw CSV 500 rows → bronze 500 → silver 470 → gold 378 + 172 rows.
- 6 DQ checks, all PASS. Row-count verification after each layer.
- Generator output is reproducible: two runs give the same md5.
- Mixed dates: all 500 values parsed (144 ISO, 189 `MM/DD/YYYY`, 167 `Month DD YYYY`).
- I checked the raw file with pandas independently of the agent's SQL: 10 duplicate ids, 20 null `completion_pct`, status 343/98/49 on the 490 unique events.

## One time-saving

**Mixed-date parsing plus the self-checking pipeline.** The agent wrote three regex-guarded `strptime`
branches that parse the three date formats, with an assertion that zero values are unparseable. It also
added a reconciliation after every layer (bronze = silver + duplicates + nulls dropped) and a check that
duplicate event_ids are exact copies before `DISTINCT ON` keeps one of them. By hand this would take me
more than 5 minutes; the agent did all of it in one pass (the subagent run took about 3.5 minutes in total).
The time figures are my estimates, not a stopwatch measurement.

The `dropout_rate` formula that the kata Tips warn about was correct as written:
`100 * dropped / (completed + in_progress + dropped)`. The denominator is total, not `completed`.

## One mistake a reviewer caught

**Silver drops every row with a null `completion_pct`, and the dropout metric is computed from that
filtered silver.** The agent flagged this itself as "the most important judgement call". But the
dropout rate does not use `completion_pct`, so this filter removes rows from the denominator and the
numerator for no reason.

Measured on the 490 unique events:

| | Agent version | After fix |
|---|---|---|
| silver rows | 470 | 490 |
| dropped events counted | 46 | 49 (3 dropped events had a null pct) |
| overall dropout rate | 9.79 % | 10.00 % (matches the generator's 10 % target) |
| days in `dropout_rate` | 172 | 173 (2024-01-28 had one event, with a null pct, and vanished) |
| days with a changed daily rate | 5 | – |

All 6 DQ checks passed on the buggy version. They only test consistency between layers, so they would
not catch this. This ties to the kata Tips: an agent plus checks that confirm only that layers agree
with each other can still ship a wrong number.

## Fix and verification

- `pipeline.py`: removed `AND completion_pct IS NOT NULL` from the silver filter, so null pct rows stay in silver (`AVG()` ignores nulls anyway). Updated the matching row-count expectations.
- `dq_checks.py`: `completion_pct` is no longer a required-not-null column in silver. Dropped the gold `avg_completion_pct IS NULL` check. The reconciliation no longer subtracts null-dropped rows.
- After the fix: silver 490, 6/6 DQ pass, overall dropout 10.00 %, which I recomputed in pandas.
- The agent's originals are kept as `pipeline.agent-original.py` and `dq_checks.agent-original.py`.

## Open items (not verified)

- **Trade-off I introduced:** 10 of the 388 `daily_completions_by_category` rows now have a NULL `avg_completion_pct` (groups where every event has a null pct). Options: keep NULL (honest) or show 0. This is your call.
- `charts.ipynb` outputs and `charts/*.html` were produced before the fix and are stale. I did not re-execute the notebook (nbconvert is not installed) and did not view the charts in a browser. The charts load plotly.js from a CDN.
- The agent's own choices that I did not challenge: `completion_count` counts only `completed` events; `avg_completion_pct` averages over all statuses; the 7-day rolling line on the dropout chart is an addition not in the spec. Daily rates are noisy at about 2.7 events per day.
- I did not read all of the generator and the DQ code line by line, only `pipeline.py` in full, plus a grep through `dq_checks.py`.
- The kata asks you to review the agent's code before running it (step 2). I reviewed the code and ran it; you have not yet done that review.
- No mutation check on the DQ suite. Python 3.12.7, DuckDB 2.0.1.
