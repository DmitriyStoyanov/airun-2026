---
type: kata-series
series_id: 7.W
module_id: 700
title: Wide kata series — build an AI-first bronze→silver→gold pipeline and hand it to an agent
created: 2026-05-26
last_reviewed: 2026-06-24
status: review
persona: non-role-learner
reference_case: C
superpower_moment: You built an entire data pipeline with AI — set it up, generated data, cleaned it, computed business metrics, quality-checked it, served it on a dashboard — then handed the whole pattern to a coding agent that rebuilt it on a new dataset in minutes.
end_to_end_artefact_folder: artefacts/700-wide/
tool_surface: [1, 5, 6]
mechanic_surface: [code-snippet, markdown, eval-table, prototype]
input_surface: [text, table, code]
output_surface: [code, markdown, image]
katas: [7.W.1, 7.W.2, 7.W.3, 7.W.4, 7.W.5, 7.W.6, 7.W.7]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Build a bronze→silver→gold pipeline with AI, then hand the whole pattern to a coding agent and compare what it builds against what you built by directing AI step by step.

*Persona:* non-role-learner. Someone who has shipped software or worked with data and used an AI tool, but has never built a full pipeline with AI in the loop from the first keystroke.

*Superpower moment:* You built an entire data pipeline with AI — set it up, generated data, cleaned it, computed business metrics, quality-checked it, served it on a dashboard — then handed the whole pattern to a coding agent that rebuilt it on a new dataset in minutes.

*Reference case:* Case C (Customer 360 / Nordstar) — practised on a zero-setup synthetic retail dataset standing in for the Case C patterns; no real customer data. The medallion shape you build here (bronze landing → silver cleaning → gold metrics → quality gates → serving) is the same shape the EPAM Analytics Development Life Cycle (ADLC) prescribes for data delivery, so the muscle you build transfers directly to a real engagement.

*Artefact folder (curriculum repo):* `./modules/700-data/artefacts/700-wide/` — you can find output examples there.

> **Environment.** Default: DuckDB local + Python + Jupyter or Google Colab. Install once with `pip install duckdb pandas matplotlib plotly streamlit`. The module ships `notebooks/700-wide-katas.ipynb`, which implements all seven katas as runnable cells. Alternative: Databricks Free Edition (the serverless free tier that replaced Community Edition, retired January 2026) — no cluster spin-up wait. AI tool: EPAM DIAL is the default; Claude or ChatGPT (free tier) works for K 7.W.1 through K 7.W.6, but K 7.W.7 needs a coding agent (Claude Code, Cursor, or equivalent).

> **No "do it manually first, then try it with AI."** AI is in the loop from the first keystroke. That is the L3 method of data work, and the ADLC names it the default mode of delivery — a human directs and verifies, an agent produces.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 7.W.1 — Set up your data workspace with AI

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Generate workspace setup code with AI and run a hello-world SQL query against DuckDB.

**Tools, cost, and access**
- Primary tool: DuckDB local + Python + Jupyter / Google Colab — free; `pip install duckdb pandas`
- AI options: [DIAL](https://chat.lab.epam.com) first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor and ties the setup step to the **ADLC Validate phase** (environment readiness).
- Alternatives: Databricks Free Edition ([databricks.com/learn/free-edition](https://www.databricks.com/learn/free-edition))
- If you don't have access: install DuckDB and Python locally and write the setup cell by hand from the brief in the prompt below; the working notebook is the artefact, not the tool that drafted it.

**Challenge.** Every data project starts with a working environment. Setting one up by hand means installing packages, writing boilerplate, and debugging import errors before you produce anything of value. With AI you describe what you want and run generated code in under five minutes. This kata establishes the foundation notebook the next six katas build on — the readiness check the ADLC Validate phase expects before any data lands.

**Input.** A clean Python environment (local Jupyter or a fresh Google Colab notebook) with `pip` available, and nothing else. This is the first kata in the series, so there is no upstream artefact to consume.

**Goal.** A runnable notebook whose first cell creates an in-memory DuckDB connection, builds a `hello_world` table, returns three rows, and prints `Environment ready ✓`, saved as `pipeline-kata.ipynb` under `kata-workspace/`.

**Superpower moment.** You stood up a working data workspace in under five minutes by describing it in plain language instead of fighting install errors.

**Steps.**

1. Open EPAM DIAL (or Claude / ChatGPT) and paste this setup prompt, then copy the generated code:
   ```
   I am setting up a local data analysis environment using DuckDB and
   Python in a {{NOTEBOOK_ENV: Jupyter / Google Colab}} notebook.

   Generate a complete notebook cell that:
   1. Installs duckdb and pandas using pip (with --quiet flag)
   2. Imports duckdb, pandas as pd, os, random, numpy as np, datetime
   3. Creates an in-memory DuckDB connection
   4. Creates a test table hello_world (id INTEGER, message VARCHAR,
      created_at TIMESTAMP)
   5. Inserts 3 rows of sample data
   6. Runs a SELECT query and prints the results
   7. Prints "Environment ready ✓" at the end
   Make the code compatible with both Google Colab and local Jupyter.
   ```
2. Open `notebooks/700-wide-katas.ipynb` (or create a new notebook). Paste the code into Cell 1.
3. Run the cell. Expected output: a 3-row table followed by `Environment ready ✓`.
4. If the pip install fails, add `import sys; sys.executable` before the install to confirm you are using the right Python environment.
5. Ask AI: *"Explain what each line of this code does in plain English."* Read the explanation — you reuse this notebook for the next six katas.
6. Save the notebook as `pipeline-kata.ipynb` in a folder named `kata-workspace/`, and copy the verified setup cell to `artefacts/700-wide/setup-cell.py`.

**Tips:**

- `ModuleNotFoundError: No module named 'duckdb'` after a successful install — the kernel and the pip install use different Python environments. Restart the kernel and run the install cell first, before any import.
- DuckDB API mismatch errors when the environment already has an older DuckDB — pin to a current release with `!pip install 'duckdb>=1.4' --force-reinstall --quiet`, then restart the kernel.
- Colab disconnects mid-run — sessions expire. Save generated CSV files to Google Drive (`from google.colab import drive; drive.mount('/content/drive')`) so data persists across sessions.

**Outcome.** You have a working Jupyter notebook with a verified DuckDB connection, a hello-world query that returns results, and a folder structure ready for the next six katas.

**L2 method of work:** The team maintains a versioned `setup-prompt.md` in the shared repo — a tested environment prompt everyone uses. A new team member copies it, pastes into AI, reviews the generated code against the team's setup checklist (Python version, DuckDB version, folder structure), and runs. Setup time is consistently under 8 minutes across all team members regardless of experience level. The prompt is updated in the same PR that changes a dependency.

**L3 method of work:** A `.devcontainer` or `setup.sh` spec is generated and maintained by a coding agent. When a team member opens the repo, the environment bootstraps automatically from the spec — no prompt, no manual install. When a dependency changes, the agent updates the spec file, opens a PR, and the CI gate verifies the environment still builds. No human writes setup code.

---

##### Kata K 7.W.2 — Generate a realistic raw dataset with AI

```yaml
kata_id: 7.W.2
consumes_from: 7.W.1
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Generate a synthetic messy retail transactions dataset with AI, land it in a bronze layer, and profile what arrived.

**Tools, cost, and access**
- Primary tool: DuckDB + Python (from K 7.W.1) — writes `bronze/transactions_raw.csv`
- AI options: EPAM DIAL first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor; synthetic-data generation is the ADLC Validate-phase practice for proving data readiness before a real source is wired in.
- Alternatives: Databricks Free Edition
- If you don't have access: write the generator by hand from the schema in the prompt below, or hand-build a 20-row CSV with the same columns and quality issues.

**Challenge.** You cannot build a data pipeline without data. Acquiring real production data takes weeks of access requests. With AI you generate a realistic, deliberately messy dataset in under two minutes — complete with the exact failure modes you clean in the next kata. This is also how professional data engineers prototype: generate synthetic data first, then swap in the real source.

**Input.** The working notebook and verified DuckDB connection from K 7.W.1. If you skipped K 7.W.1, paste this sample: `artefacts/700-wide/_fallbacks/7.W.1.sample.md` (a ready setup cell plus the `kata-workspace/` folder layout).

**Goal.** A 500-row `bronze/transactions_raw.csv` with documented quality issues (≈25 null amounts, ≈15 duplicate `order_id`s, at least 3 date formats) and a saved DuckDB profiling output you reuse as the cleaning baseline.

**Superpower moment.** You produced a realistic, deliberately broken dataset in two minutes — instead of waiting weeks for production data access — and you can describe exactly what is wrong with it.

**Steps.**

1. Open AI (EPAM DIAL, or Claude / ChatGPT) and paste this generator prompt:
   ```
   Generate Python code that creates a CSV file transactions_raw.csv
   with exactly 500 rows of retail transaction data.

   Include deliberate data quality issues:
   - order_id (string "ORD-XXXXX") — 3% of rows have duplicate order_ids
   - customer_id (integer, 1000-9999)
   - region — North, South, East, West (roughly even split)
   - order_date — random dates spread across 2024-01-01 to 2024-12-31,
     in a mix of formats: "2024-01-15", "15/01/2024", "Jan 15 2024"
   - product_category — Electronics, Clothing, Food, Home, Sports
   - amount (float) — 5% null, 2% negative (returns)
   - quantity (integer, 1-10)
   - status — completed, returned, pending (80/15/5 split)

   Use random and numpy. Set random.seed(42) for reproducibility.
   Save to bronze/transactions_raw.csv, creating bronze/ if it does
   not exist. Print: total rows, null count in amount, duplicate
   order_id count, and unique date formats found.
   ```
2. Run the generated code in your notebook (Cell 2, after the K 7.W.1 setup).
3. Verify the output print shows total rows ≈ 500, null amount count ≈ 25, duplicate `order_id`s ≈ 15, and at least 3 date formats.
4. Ask AI to generate a profiling query: *"Write DuckDB SQL to profile transactions_raw.csv: row count, null count per column, duplicate order_id count, min/max amount, distinct status values."*
5. Run the profiling query. Save the output to `artefacts/700-wide/bronze-profile.md` — you reference these numbers in K 7.W.3 to verify your cleaning removed the right rows.

**Tips:**

- AI generates perfectly clean data — run the profiling query before proceeding. If null count in amount is 0 or duplicate count is 0, re-prompt: *"The data has no nulls in amount and no duplicate order_ids. Modify the generator to ensure exactly 5% nulls and 3% duplicates."*
- `bronze/` directory write fails in Colab — Colab's filesystem resets on session restart. Mount Google Drive or use `/content/bronze/` and accept re-running the generator after a restart.
- DuckDB cannot read the CSV due to mixed date formats — this is intentional. Bronze is raw, mixed formats and all. Document the formats in your profile output; you standardise them in K 7.W.3.

**Outcome.** You have a 500-row CSV in `bronze/transactions_raw.csv` with documented data quality issues (null counts, duplicate counts, mixed date formats) and a profiling-query output saved as the baseline for cleaning verification.

**L2 method of work:** The team has a shared `prompts/data-synthesis.md` template that encodes the standard parameters: schema description, row count, quality-issue percentages, seed value. The data engineer fills the template for the new dataset, generates, profiles with the team's shared DuckDB profile query, and commits the result. Every team member produces the same quality of dataset because the prompt is versioned, not personal.

**L3 method of work:** A data generation agent reads a `dataset-spec.yaml` (schema, row count, quality issues, seed) and generates the dataset automatically. The agent runs the profile query, writes results to a summary file, and opens a PR. The data engineer reviews the profile in the PR — not in a notebook. Adding a new dataset = adding a spec file; no prompt crafting required.

---

##### Kata K 7.W.3 — Clean the data with AI (bronze → silver)

```yaml
kata_id: 7.W.3
consumes_from: 7.W.2
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Draft cleaning transformations with AI (null handling, type casting, deduplication, date standardisation), then verify row-count math proves the cleaning is correct.

**Tools, cost, and access**
- Primary tool: DuckDB + Python (continuing from K 7.W.2) — reads `bronze/transactions_raw.csv`, writes `silver/transactions_clean.parquet`
- AI options: EPAM DIAL first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor; cleaning with a verified row-count check is the ADLC Build phase done the AI-native way — produce fast, verify before trust.
- Alternatives: Databricks Free Edition
- If you don't have access: write the cleaning SQL by hand from the rules in the prompt below; the verified silver table is the artefact, not the tool that drafted it.

**Challenge.** Raw data is unusable for analysis. Cleaning it by hand means writing defensive SQL — null checks, CASE statements, REGEXP date parsing, window functions for deduplication. With AI you paste the profile output from K 7.W.2 and get working cleaning SQL in seconds. Your job is to verify the math: silver rows = bronze rows minus nulls minus duplicates. If the numbers do not add up, the cleaning logic is wrong.

**Input.** The `bronze/transactions_raw.csv` and saved profile from K 7.W.2. If you skipped K 7.W.2, paste this sample: `artefacts/700-wide/_fallbacks/7.W.2.sample.md` (a ready bronze CSV plus its profile numbers).

**Goal.** A `silver/transactions_clean.parquet` with verified row count (bronze minus nulls minus duplicates), no null amounts, `order_date` cast to DATE, and one row per `order_id` — confirmed by a verification printout.

**Superpower moment.** You turned messy raw data into a clean, trustworthy table and proved it is correct with arithmetic, not faith.

**Steps.**

1. Copy your profiling output from K 7.W.2 (row count, null count, duplicate count) into a comment at the top of the new cell — you need these numbers to verify the math.
2. Open AI and paste this cleaning prompt, adjusting the counts to match your actual K 7.W.2 profile:
   ```
   I have a DuckDB table from bronze/transactions_raw.csv with:
   - ~{{NULL_COUNT}} rows with null amount
   - ~{{DUP_COUNT}} rows with duplicate order_id (keep highest customer_id)
   - Mixed date formats in order_date: "2024-01-15", "15/01/2024",
     "Jan 15 2024" — standardize all to DATE
   - ~10 rows with negative amount (legitimate returns, do NOT remove)

   Write DuckDB SQL that:
   1. Reads bronze/transactions_raw.csv
   2. Removes rows where amount IS NULL
   3. Standardizes order_date to DATE using TRY_STRPTIME for all three formats
   4. Deduplicates by order_id, keeping the highest customer_id
   5. Writes to silver/transactions_clean.parquet (COPY ... TO FORMAT PARQUET)
   6. Runs a verification query printing: silver row count, null amount
      count, duplicate order_id count
   Do NOT remove negative amount rows — those are valid returns.
   ```
3. Review the generated SQL before running. Check: does the dedup logic use `ROW_NUMBER() PARTITION BY order_id ORDER BY customer_id DESC`? If AI used a different approach, ask it to explain why.
4. Run the cleaning SQL. Check the verification output.
5. Verify the math manually: `silver_rows = bronze_rows - null_amount_rows - (duplicate_order_ids - 1 per group)`. If silver row count is more than 10% off this estimate, the logic has an error — check the deduplication condition. Save the verified count to `artefacts/700-wide/silver-verify.md`.

**Tips:**

- Silver row count drops more than expected — the deduplication logic is removing non-duplicate rows. Run `SELECT order_id, COUNT(*) FROM silver GROUP BY order_id HAVING COUNT(*) > 1`; if it returns rows, dedup failed, if it returns nothing the excess drop came from the null filter catching more columns than intended.
- `TRY_STRPTIME` returns null for all dates — DuckDB format strings use `%d/%m/%Y`, not `DD/MM/YYYY`. Ask AI to correct the format string if dates come out null.
- Parquet write fails with permission error — create the directory explicitly: `os.makedirs('silver', exist_ok=True)` before the COPY statement.

**Outcome.** You have a `silver/transactions_clean.parquet` with verified row count (bronze minus nulls minus duplicates), no null amounts, standardised DATE type for `order_date`, and one row per `order_id` — plus a verification printout you can screenshot as evidence of cleaning correctness.

**L2 method of work:** The team maintains a `prompts/cleaning-template.md` with a proven cleaning prompt structure: paste schema + profile results, specify null policy (drop vs. impute per column), dedup key and tiebreaker, type-cast requirements. The data engineer fills the template, reviews the generated SQL against the team's cleaning checklist (null coverage, dedup logic, type correctness), verifies row-count math, and commits. The checklist is part of onboarding materials — new engineers use the same pattern from day one.

**L3 method of work:** A transformation agent reads the bronze profile from the previous pipeline run and generates silver SQL against a codified cleaning ruleset (`cleaning-rules.yaml`). The agent runs the SQL and validates row-count math programmatically — if the delta exceeds expected tolerance, the gate fails and a review issue is created. The data engineer approves or adjusts the rule, not the SQL.

---

##### Kata K 7.W.4 — Build business metrics with AI (silver → gold)

```yaml
kata_id: 7.W.4
consumes_from: 7.W.3
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Draft aggregation queries with AI for daily sales by region and returns rate, then verify grain and formula accuracy.

**Tools, cost, and access**
- Primary tool: DuckDB + Python (continuing from K 7.W.3) — reads `silver/transactions_clean.parquet`, writes `gold/daily_sales_by_category.parquet` and `gold/returns_rate.parquet`
- AI options: EPAM DIAL first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor; computing business metrics is the ADLC Build phase where the formula, not the SQL syntax, is the thing a human must verify.
- Alternatives: Databricks Free Edition
- If you don't have access: write the aggregation SQL by hand from the metric definitions in the prompt below.

**Challenge.** Silver data is clean but not yet business-ready. A CEO's dashboard does not read raw transaction rows — it reads "Electronics revenue this week: $48,230." Transforming transaction-level data into business metrics is where data engineering meets business analysis. AI generates the aggregation SQL quickly; your job is to verify the formula matches the business definition, not only that the SQL runs.

**Input.** The `silver/transactions_clean.parquet` from K 7.W.3. If you skipped K 7.W.3, paste this sample: `artefacts/700-wide/_fallbacks/7.W.3.sample.md` (a ready silver table plus its schema).

**Goal.** Two parquet files in `gold/` — `daily_sales_by_category.parquet` with verified grain (one row per date-region-category) and `returns_rate.parquet` with a verified `returns_rate_pct` between 0 and 100 — each backed by a 2-row manual spot-check against the business definition.

**Superpower moment.** You turned a clean transaction table into the exact numbers a regional manager reads in a weekly meeting — and you proved the formula matches what the business actually means by "returns rate."

**Steps.**

1. Open AI and paste this aggregation prompt, then run the generated SQL for both gold tables:
   ```
   I have cleaned retail transactions at silver/transactions_clean.parquet
   (order_id, customer_id, region, order_date DATE, product_category, amount FLOAT
   [negative for returns], quantity, status [completed/returned/pending]).

   Write DuckDB SQL for two gold tables:

   Table 1: gold/daily_sales_by_category
   - Grain: one row per (order_date, region, product_category) — daily sales
     by region (the spec grain), with product_category as a drill dimension
   - total_revenue (SUM amount WHERE status='completed'),
     order_count (distinct order_ids WHERE status='completed')
   - Write to gold/daily_sales_by_category.parquet

   Table 2: gold/returns_rate
   - Grain: one row per order_date
   - total_orders (completed + returned, exclude pending),
     returned_orders (status='returned'),
     returns_rate_pct (returned_orders / total_orders * 100, 2 decimals)
   - Write to gold/returns_rate.parquet

   After writing, verify: exactly one row per (order_date, region, product_category);
   returns_rate_pct between 0 and 100; print row counts for both tables.
   ```
2. Verify grain for `daily_sales_by_category`: run `SELECT COUNT(*) AS total, COUNT(DISTINCT order_date || region || product_category) AS unique_combos FROM gold.daily_sales_by_category`. If `total != unique_combos`, the grain is wrong.
3. Verify the returns-rate formula on two rows manually: pick any date from the output, count the returned and total orders yourself from silver, and confirm the percentage matches.
4. Check one edge case: a date with zero returns should give `returns_rate_pct = 0.0`, not NULL. If it is NULL, ask AI to fix with `COALESCE`.
5. Write both tables to parquet (`os.makedirs('gold', exist_ok=True)` if needed) and save the grain check + spot-check to `artefacts/700-wide/gold-verify.md`.

**Tips:**

- AI uses the wrong denominator in returns rate — the common error is `returned_orders / total_completed_orders` instead of `returned_orders / (completed + returned)`. Verify explicitly: the denominator excludes `pending` but includes both `completed` and `returned`.
- Revenue includes returned orders — if AI generates `SUM(amount)` without `WHERE status = 'completed'`, revenue drops by return amounts. Check that `total_revenue` is positive except where returns dominate a category on a single day.
- Division by zero when a date has only pending orders — add `NULLIF(total_orders, 0)` as the denominator in `returns_rate_pct`.

**Outcome.** You have two parquet files in `gold/`: `daily_sales_by_category.parquet` with verified grain (one row per date-region-category) and `returns_rate.parquet` with verified formula (`returns_rate_pct` between 0 and 100) — plus a manual spot-check of 2 rows confirming the formula matches the business definition.

**L2 method of work:** The team uses shared metric definition cards (`metrics/daily-sales.md`, `metrics/returns-rate.md`) that specify formula, grain, filter conditions, and denominator in plain language. The data engineer pastes the card into a proven aggregation prompt, reviews the generated SQL against the card's formula, runs the grain check from the team's SQL library, and spot-checks 2 rows. Metric definitions are the source of truth — not the SQL.

**L3 method of work:** Metric definitions live in a machine-readable `metrics-catalog.yaml`. A metrics agent reads the catalog and generates gold SQL for every defined metric. Grain verification runs automatically after each generation. Any metric that fails the grain check blocks the pipeline and logs the discrepancy. Adding a new metric = one entry in the catalog; the agent generates, runs, and validates the SQL.

---

##### Kata K 7.W.5 — Add data quality checks with AI

```yaml
kata_id: 7.W.5
consumes_from: 7.W.4
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Generate DQ expectations with AI (null checks, range checks, referential integrity), run them against gold data, then deliberately break the data to prove the checks fire.

**Tools, cost, and access**
- Primary tool: DuckDB + Python (continuing from K 7.W.4) — reads `gold/daily_sales_by_category.parquet` and `gold/returns_rate.parquet`
- AI options: EPAM DIAL first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor; break-and-verify is the ADLC Verify phase that turns a generated check into a trusted gate.
- Alternatives: Databricks Free Edition
- If you don't have access: write the eight checks by hand from the rules in the prompt below as DuckDB queries that print PASS or FAIL.

**Challenge.** A DQ check you have never seen fail is a DQ check you cannot trust. After AI generates the checks and they all pass on clean data, you inject a deliberately bad row and verify the check catches it. This break-and-verify pattern is the only way to know your quality gates are real.

**Input.** The two gold parquet files from K 7.W.4. If you skipped K 7.W.4, paste this sample: `artefacts/700-wide/_fallbacks/7.W.4.sample.md` (ready gold tables plus their schemas).

**Goal.** A `run_all_checks()` function with 8 DQ rules that print `8/8` on clean gold data, a demonstrated FAIL on one injected bad row, and a re-pass after cleanup — captured as a DQ certificate.

**Superpower moment.** You proved your quality gates actually fire by breaking the data on purpose — so the next person who reads "8/8 passed" can trust it.

**Steps.**

1. Open AI and paste this DQ prompt, then run the generated checks against the clean gold data (expected: 8/8 pass):
   ```
   I have two DuckDB gold tables:
   gold/daily_sales_by_category.parquet: order_date DATE,
     region VARCHAR, product_category VARCHAR, total_revenue FLOAT, order_count INTEGER
   gold/returns_rate.parquet: order_date DATE, total_orders INTEGER,
     returned_orders INTEGER, returns_rate_pct FLOAT

   Write Python functions using DuckDB SQL that check these rules.
   Each check prints PASS or FAIL with the rule name and, on failure,
   the failing row count and example values.

   daily_sales_by_category:
   1. No null order_date, region, or product_category
   2. total_revenue > 0 for all rows
   3. order_count > 0 for all rows
   4. No duplicate (order_date, region, product_category) combinations
   returns_rate:
   5. No null order_date
   6. returns_rate_pct between 0.0 and 100.0 inclusive
   7. returned_orders <= total_orders
   8. order_date range spans at least 30 days

   Create run_all_checks() that runs all 8 and prints: X/8 checks passed.
   ```
2. Inject a deliberately bad row into `daily_sales_by_category`: `INSERT INTO gold_sales SELECT DATE '2024-01-01', 'North', 'Electronics', -999.99, 5` (negative revenue).
3. Re-run `run_all_checks()`. Expected: check #2 (`total_revenue > 0`) fires with FAIL.
4. If check #2 does not fire, examine the check code — it may be testing `> 0` on a column alias that resolves to NULL. Ask AI: *"why does this check not catch negative revenue?"* and paste the failing check code.
5. Remove the bad row (`DELETE FROM gold_sales WHERE total_revenue = -999.99`), re-run checks (expected: 8/8 again), and save the passing output to `artefacts/700-wide/dq-certificate.md`.

**Tips:**

- All checks pass even after injecting bad data — the check is querying the parquet file on disk, not the in-memory table you inserted into. Insert the bad row into the same connection and table the check queries; use one DuckDB connection object consistently across cells.
- Check #8 (date coverage) fails on a small synthetic dataset — the K 7.W.2 generator spreads `order_date` across 2024 (a full year), so this should pass comfortably. If it fails, first verify `order_date` in gold is DATE, not VARCHAR; if the generated dates clustered in a narrow window, re-prompt the generator to spread them across the year.
- `run_all_checks()` prints PASS for check #2 even with −999.99 revenue — the check may use `ABS(total_revenue) > 0` by mistake. Read the generated check code before running; AI sometimes generates checks that are logically different from the stated rule.

**Outcome.** You have 8 DQ checks that pass on clean data, a demonstrated FAIL on injected bad data, and a re-pass after cleanup — and a screenshot of the 8/8 passing output that becomes your DQ certificate for this pipeline.

**L2 method of work:** The team has a shared DQ prompt template covering the standard dimensions (null rate, range, uniqueness, freshness) and a checklist: every check is force-tested against a known violation before merging. The data engineer fills the template for each new gold table, verifies each check fires using the break-and-verify pattern documented in team onboarding, and commits the check suite alongside the pipeline code. DQ checks are a required delivery gate, not optional documentation.

**L3 method of work:** A DQ agent reads the data contract (`contract.yaml`) and generates expectations automatically for every column with a defined constraint. The agent runs checks on every pipeline execution, fails the gate on any critical failure, creates a GitHub Issue with structured context (expected, actual, blast radius), and tracks failure frequency to propose new rules for recurring patterns. AI cost for the DQ agent run is logged per execution.

---

##### Kata K 7.W.6 — Serve the data with AI

```yaml
kata_id: 7.W.6
consumes_from: 7.W.4, 7.W.5
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Scaffold a Streamlit dashboard with AI that reads from gold tables and displays daily sales and returns-rate charts. (In the notebook, use matplotlib/plotly inline; Streamlit is the production pattern.)

**Tools, cost, and access**
- Primary tool: DuckDB + Python + matplotlib/plotly (notebook) or Streamlit (local terminal) — reads `gold/daily_sales_by_category.parquet` and `gold/returns_rate.parquet`
- AI options: EPAM DIAL first; alternatives — Claude / ChatGPT (free tier). This is the kata's EPAM anchor; serving is the ADLC Operate phase where the last mile is putting the right numbers in front of the right person.
- Alternatives: Databricks Free Edition; Streamlit Community Cloud ([share.streamlit.io](https://share.streamlit.io))
- If you don't have access: write the chart code by hand with matplotlib from the chart spec in the prompt below; the rendered charts are the artefact.

**Challenge.** Data that lives in parquet files on a laptop is not serving anyone. The last mile of a data product is visualisation: putting the right numbers in front of the right person in a form they can act on. With AI you describe the charts and get working Streamlit code — or inline matplotlib for the notebook — in seconds. Your job is to verify the charts display real data from your gold tables, not empty charts or demo data.

**Input.** The two gold parquet files from K 7.W.4 and your passing DQ certificate from K 7.W.5. If you skipped K 7.W.5, paste this sample: `artefacts/700-wide/_fallbacks/7.W.5.sample.md` (ready gold tables plus a passing check summary).

**Goal.** A `kata-workspace/app.py` Streamlit dashboard (with inline notebook chart equivalents) that reads both gold parquet files and renders a revenue-by-category bar chart and a returns-rate-over-time line chart, captured as a screenshot.

**Superpower moment.** You put your pipeline's numbers on a dashboard a non-technical stakeholder could read on day one — the difference between data that exists and data that gets used.

**Steps.**

1. Open AI and paste this dashboard prompt, then run the generated code as inline charts in your notebook first (replace `st.plotly_chart()` with `fig.show()` to verify data loads):
   ```
   I have two gold tables:
   gold/daily_sales_by_category.parquet: order_date DATE,
     region VARCHAR, product_category VARCHAR, total_revenue FLOAT, order_count INTEGER
   gold/returns_rate.parquet: order_date DATE, total_orders INTEGER,
     returned_orders INTEGER, returns_rate_pct FLOAT

   Write a Streamlit app (app.py) that:
   1. Reads both parquet files with pandas
   2. Title "Sales Performance Dashboard"
   3. Sidebar date-range filter (default: last 30 days)
   4. Chart 1: grouped bar — total_revenue by region
      (plotly express, color by product_category)
   5. Chart 2: line — returns_rate_pct over time (plotly express)
   6. Two metric cards: Total Revenue (sum), Average Returns Rate (mean)
   7. "Data last updated: [max order_date]" at the bottom
   Read from local parquet via pd.read_parquet(), not hardcoded data.
   ```
2. Confirm chart 1 (revenue by region) shows all 4 regions and the bar heights vary — flat bars mean the data is not aggregating correctly.
3. Confirm chart 2 (returns rate over time) shows a line that fluctuates — a flat line at 0% means the query is not reading the returns data.
4. Save the Streamlit version as `app.py` in `kata-workspace/` and run locally with `streamlit run app.py` (outside the notebook). Copy `app.py` to `artefacts/700-wide/`.
5. Take a screenshot of the dashboard. Note one thing you would change (label, color, grouping) as a comment in the notebook.

**Tips:**

- Charts appear but show no data (empty state) — the parquet path in the Streamlit app is relative to where you run `streamlit run`. Run it from `kata-workspace/`, or use absolute paths in the `read_parquet()` calls.
- `streamlit run` command not found — run `pip install streamlit` and use the full path: `python -m streamlit run app.py`.
- In Google Colab, `streamlit run` fails because there is no browser — use inline matplotlib charts for the Colab environment. Generate both: the Streamlit `app.py` for local use and `plt.show()` versions for the notebook.

**Outcome.** You have working charts (inline in the notebook) showing daily revenue by category and returns rate over time, reading from your gold parquet files, a saved `app.py` that runs with `streamlit run app.py` locally, and a screenshot of the rendered charts.

**L2 method of work:** The team maintains a shared Streamlit/FastAPI scaffolding prompt library (`prompts/dashboard-scaffold.md`) with proven templates per chart type. The data engineer uses the template, reviews the generated code for correct data-source references and chart logic, and deploys to the team's shared preview environment. Onboarding materials reference the library — new engineers produce consistent dashboards from the first sprint.

**L3 method of work:** A serving agent reads the gold schema from the data catalog and generates a Streamlit app automatically when a new gold table is registered. The app is deployed to a preview URL, a PR is opened with rendered chart screenshots, and the data engineer approves the PR. Chart definitions live in a `dashboard-spec.yaml` and are regenerated when the gold schema changes. No engineer writes dashboard boilerplate.

---

##### Kata K 7.W.7 — Hand the pipeline to a coding agent

```yaml
kata_id: 7.W.7
consumes_from: 7.W.1, 7.W.2, 7.W.3, 7.W.4, 7.W.5, 7.W.6
dependency_fallback: artefacts/700-wide/_fallbacks/7.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Hand the full bronze→silver→gold→DQ→serve pipeline pattern to a coding agent on a new dataset, review what it builds, and identify where it saved time and where it got something wrong.

**Tools, cost, and access**
- Primary tool: a coding agent — Claude Code (preferred), Cursor, or ChatGPT with code interpreter — reads your pipeline structure from K 7.W.1 through K 7.W.6
- AI options: EPAM DIAL first (run the agent through DIAL where available); alternatives — Claude Code or Cursor with an Anthropic / OpenAI subscription. This is the kata's EPAM anchor; the agent hand-off is the ADLC Build phase in its AI-native form — you direct and review, the agent produces. The free chat tier is insufficient here; a coding agent is required.
- Alternatives: Cursor free trial; ChatGPT with code interpreter
- If you don't have access to any agent: run the same prompt step by step in a chat AI as in K 7.W.1 through K 7.W.6, and write the comparison from that experience instead.

**Challenge.** The six previous katas built a complete pipeline by handing individual tasks to AI. This kata changes the frame: instead of directing AI step by step, you describe the full pipeline pattern and let an agent build the equivalent for a different dataset in one pass. Your job is not to watch AI succeed — it is to evaluate what it gets right, what it gets wrong, and what that tells you about where human oversight is still essential.

**Input.** Your full pipeline structure from K 7.W.1 through K 7.W.6 (setup, bronze, silver, gold, DQ, serving). If you skipped K 7.W.6, paste this sample: `artefacts/700-wide/_fallbacks/7.W.6.sample.md` (a one-page summary of the six-layer pattern you would otherwise hand to the agent).

**Goal.** A working pipeline for a second dataset (online course completions) built by the agent, plus a written `comparison.md` naming one agent time-saving and one agent mistake a human reviewer caught.

**Superpower moment.** You handed an agent the whole pipeline pattern and watched it rebuild it on a new dataset in minutes — and you can name exactly where it saved you time and where it would have shipped a wrong number unreviewed.

**Steps.**

1. Open your coding agent (Claude Code, Cursor, or ChatGPT with code interpreter, via EPAM DIAL where available) and paste this hand-off prompt, then let it run:
   ```
   You are a data engineering agent. Build the complete pipeline below.

   PATTERN (from my previous work): raw CSV → bronze/ (land as-is) →
   silver/ (clean: remove nulls, standardize types, deduplicate) →
   gold/ (aggregate to business metrics) → DQ checks (nulls, ranges,
   grain, coverage) → serve (plotly charts in a Jupyter notebook).

   NEW DATASET: Online course completion events
   - event_id (string "EVT-XXXXX") — 2% duplicates
   - student_id (integer, 1000-9999)
   - event_date — mixed formats: "2024-MM-DD", "MM/DD/YYYY", "Month DD YYYY"
   - course_category (Data, Engineering, Design, Business, Security)
   - completion_pct (float, 0-100) — 4% nulls
   - time_spent_minutes (integer, 10-480)
   - status (completed, in_progress, dropped) — 70/20/10 split

   GOLD TABLES:
   1. daily_completions_by_category: event_date, course_category,
      avg_completion_pct, completion_count
   2. dropout_rate: event_date, total_enrollments (completed +
      in_progress + dropped), dropped_count, dropout_rate_pct

   Build: (1) a generator for 500 rows with the specified mess;
   (2) DuckDB SQL for bronze → silver → gold; (3) 6 DQ checks
   (nulls, ranges, grain, rate bounds); (4) plotly charts for daily
   completions by category and dropout rate over time. Use DuckDB
   throughout, write to bronze/ silver/ gold/, and include a
   row-count verification after each layer.
   ```
2. Review what the agent built *without running it first*. Ask: did it handle the mixed date formats? Does the `dropout_rate` formula exclude `in_progress` or include it?
3. Run the generated code top-to-bottom.
4. Write exactly two things in `comparison.md`:
   - **One time-saving:** something the agent built correctly that would have taken you 5+ minutes by hand.
   - **One mistake:** something the agent got wrong that a human reviewer would catch (formula error, missing null check, wrong denominator, wrong deduplication key).
5. Fix the one mistake — manually or by prompting the agent with the specific error — verify the fix, and save `comparison.md` to `artefacts/700-wide/`.

**Tips:**

- The agent produces working code but the `dropout_rate` formula uses `dropped / completed` instead of `dropped / total` — the same error class as K 7.W.4's returns rate. Check this specifically.
- The kata's value is the comparison, not the running code — if you run the code and declare success without writing down the time-saving and the mistake, you have not done the kata. The written comparison is the deliverable.
- The agent builds a perfect pipeline with no mistakes — this happens. Write the observation anyway: *"The agent correctly built the entire pipeline. Time saved: [X] minutes. The human review that confirmed it was correct took: [Y] minutes."* The observation is still the deliverable.

**Outcome.** You have a working pipeline for a second dataset (online course completions), a written comparison of one agent time-saving and one agent mistake, and a concrete example of where human review caught something AI missed — your personal evidence for why L3 is AI-assisted, not AI-autonomous.

**L2 method of work:** The team maintains a `pipeline-template/` repo with documented patterns for each layer (bronze landing, silver cleaning, gold aggregation, DQ checks, serving). A new pipeline uses the template as a starting point with a shared AI adaptation prompt. The data engineer reviews the adapted pipeline against the template checklist. Onboarding materials reference the template — no one starts from a blank file.

**L3 method of work:** A pipeline-as-code agent reads a `pipeline-spec.yaml` (schema, business rules, quality rules, target grain) and generates the full bronze → silver → gold → DQ pipeline. The agent runs it, validates each layer against the spec, and opens a PR with a provenance block (what was generated, what gates passed, what is known incomplete). The data engineer reviews and approves the PR. AI cost per pipeline generation is tracked and reviewed monthly against delivered value.
