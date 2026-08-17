---
type: kata-series
series_id: 7.D
module_id: 700
title: Deep kata series — ship a governed data product pack
created: 2026-05-26
last_reviewed: 2026-07-02
status: review
persona: role-specialist
reference_case: C
superpower_moment: You produced the full governed-data-product pack a senior data engineer ships on a real engagement — spec, contract, ingestion, SCD2, end-to-end quality with auto-ticketing, lineage, and a schema-change runbook.
end_to_end_artefact_folder: artefacts/700-deep/
tool_surface: [1, 5, 7]
mechanic_surface: [code-snippet, config-file, markdown, diagram, runbook]
input_surface: [text, table, code, diagram]
output_surface: [code, markdown, yaml, diagram]
katas: [7.D.1, 7.D.2, 7.D.3, 7.D.4, 7.D.5, 7.D.6, 7.D.7]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Produce the governed data product pack a senior data engineer ships on a real engagement — a data product spec (PRD/STTM), a physical schema with an ODCS contract, an ingestion module with error handling, an **SCD Type 2 (Slowly Changing Dimension)** dimension (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#scd-type-2-slowly-changing-dimension`), end-to-end data quality with auto-ticketing, lineage with a catalog entry and an end-user doc, and a schema-change runbook — each kata producing an artefact the next one consumes.

*Persona:* role-specialist (data engineers, analytics engineers, data analysts, BI developers).

*Superpower moment:* You produced the full governed-data-product pack a senior data engineer ships on a real engagement — spec, contract, ingestion, SCD2, end-to-end quality with auto-ticketing, lineage, and a schema-change runbook.

*Specialist outcome:* the governed data product pack — a data product PRD/STTM, an ODCS contract, an ingestion module, an SCD2 dimension, a DQ end-to-end suite with auto-ticketing, lineage plus catalog plus end-user doc, and a schema-change runbook.

*Reference case:* Case C — Customer 360 on Databricks (Nordstar Materials) (full detail in the course **Reference Cases** — Learn portal or curriculum repo: `./modules/001-reference-cases.md`) — runnable on synthetic retail / course-completion data as your training ground; re-run against Case C on a real engagement (or your own project) as extended practice.

*Artefact folder (curriculum repo):* `./modules/700-data/artefacts/700-deep/` — you can find output examples there.

These seven katas are for data specialists. Each kata runs ~30 minutes, including reading. All assume you have completed the Wide kata series — the Deep katas build on the retail pipeline and the course-completion pipeline established there. AI is in the loop throughout: it drafts each artefact, and you verify the business rules and sign off before it ships. Each kata maps to a phase of the EPAM ADLC (Analytics Development Life Cycle), the data-delivery lifecycle framework in this module's Materials and Links.

**Tools across all katas:**
- AI: EPAM DIAL (the EPAM-owned general-AI gateway); Claude, ChatGPT, or GitHub Copilot as alternatives.
- DuckDB + Python (local or Google Colab).
- A GitHub account (for K 7.D.5 auto-ticketing).
- A text editor for YAML / Markdown artefacts.

**Safety preflight.** Before saving any kata artefact, inspect it for secrets, credentials, customer data, private URLs, and access tokens. Never paste production secrets or customer data into an AI tool. Redact sensitive fields or keep sensitive artefacts in an approved internal location only.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 7.D.1 — Specify a governed data product

**Time:** ~30 min | **Difficulty:** Intermediate | **Audience:** Data engineers, analytics engineers, data analysts
**Micro-skill:** build a reusable skill that produces a complete data product PRD (STTM, KPIs, SLA, late-data policy, DQ expectations, access control, retention), then apply business judgment to verify every formula and rule before signing off.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Learn + Plan** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- If you don't have access: draft the PRD in any text editor against the section list below, then have one peer review every formula against the business requirement.
- Output: `00-data-prd.md` — the governing document for every subsequent kata.

**Challenge.** Most data projects fail not because the engineering is wrong, but because the specification never captured the right business rule. AI drafts a plausible-sounding specification in seconds — and that speed is the risk. A formula that looks right but uses the wrong denominator will corrupt six months of reporting before anyone notices. This kata makes you the last line of defence between the AI's plausible draft and the business truth.

**Input.** A business requirement to specify (the regional-sales requirement folded into the prompt below) and your K 7.W.4 silver dataset for manual formula checks.

**Goal.** A `00-data-prd.md` file with a verified STTM, KPI definitions whose formulas you checked by hand, an SLA and late-data policy, a DQ expectations table per dimension, an access-control specification at row and column granularity, a retention policy with business rationale, and your name and sign-off date.

**Superpower moment.** A non-engineer can read your PRD and see exactly what every number means, who is allowed to see it, how late the data can be before it is unfit for use, and how long it lives — before a single line of pipeline code exists.

**Steps.**
1. Before running anything, build the reusable skill that will produce this PRD. A skill file is reusable across every data product you ship; a one-off prompt is not. Ask AI to create an AI skill (for your AI tool):
   ```
   Create an AI skill file called `data-product-prd.md`.
   The skill interviews the user to gather a data product specification,
   then produces a complete PRD. It must ask for (and not proceed without):
   - Business requirement (plain language)
   - Target consumers and their roles
   - SLA: freshness cadence (how recent must the data be) and uptime requirement
   - Late data policy: what happens when the source arrives late —
     wait and hold the previous version, use the last good value, or fail the load?
   - Data quality expectations per dimension: accuracy (acceptable error rate),
     completeness (minimum fill rate), timeliness (maximum age),
     consistency (cross-source match tolerance), uniqueness (duplicate threshold),
     validity (allowed value ranges or patterns)
   - Access control: which roles exist, what each role can see
     at row and column granularity
   - Retention period and regulatory constraints

   The skill produces a 00-data-prd.md with these sections:
   1. STTM (source column, transformation SQL, business rule, data type, nullable)
   2. KPI Definitions (definition, formula, grain, cadence, dispute owner)
   3. SLA and Late-Data Policy
   4. DQ Expectations (one row per dimension: rule, threshold, gate-or-mark)
   5. Access Control Specification (row-level and column-level)
   6. Retention and Compliance

   After drafting, the skill must ask:
   "Does this PRD reflect your business requirement?
   Confirm each section before I finalise."
   ```
   Review the generated skill file — verify all six sections and interview questions are present — then save it in your team's skill library.

2. Run the skill on the regional-sales requirement. Use this business requirement as input:
   > "Build a weekly sales performance report for regional managers. Each manager sees their own region's data only. The report must show: revenue by product category, return rate, and top 5 products by volume. Data must be fresh within 24 hours of each day's close. Retain data for 3 years. The report will be used for weekly planning meetings and monthly board reports."

   Answer the skill's interview questions. Confirm each section when the skill asks for review, then let it produce the final `00-<data product name>-prd.md`.

3. Verify the STTM: for each transformation listed, confirm the business rule is correct. The most common AI error is defining "revenue" as `SUM(amount)` instead of `SUM(amount) WHERE status = 'completed'`. Check every formula that involves filtered aggregation.
4. Verify KPI formulas: take the return-rate formula from the PRD and calculate it by hand on 3 rows from your K 7.W.4 silver dataset. If the formula result differs from your manual result, the formula is wrong. Do not proceed until it matches.
5. Tighten access control: read the role definitions and ask "who should NOT see this?" A regional manager for the West region should not see East region data even if they know the URL. Confirm the PRD specifies row-level security by region, not role-based access alone.
6. Review the retention period: AI commonly proposes "7 years" without reasoning. Verify the rationale matches your regulatory context (GDPR requires purpose limitation, not maximum retention). Adjust to "3 years, aligned with business requirement, reviewed annually."
7. Save as `00-data-prd.md`. Add your name and the date as the human reviewer at the top: `*Reviewed by: [Your Name], [Date]*`.

**Tips:**
- *Do not write the PRD template by hand.* Ask AI to build the skill that produces the PRD — a skill file interviews you, applies the template, and asks for your review before finalising. It is faster and less likely to drop a section than writing a one-off prompt each time.
- *AI invents KPI formulas that sound right.* Return rate as `COUNT(returned) / COUNT(all)` is plausible but wrong if "all" includes pending orders. Verify every denominator explicitly against the business requirement.
- *STTM lists columns but not transformation logic.* An STTM entry that says `amount → total_revenue` without the filter (`WHERE status = 'completed'`) is incomplete. Force AI to add the SQL expression for every transformation row.
- *Access control defined at the role level but not the row level.* "Managers can see sales data" is not a specification. "Regional managers see only rows where `region = manager.assigned_region`, enforced via a row-level security policy in the serving layer" is a specification.

**Outcome.** You can turn a business requirement into a verified, signed-off data product PRD — produced by a reusable skill you can apply to any future product — covering STTM with every formula checked, KPI definitions verified by hand, SLA and late-data policy, DQ expectations per dimension, access control at row and column granularity, and a retention policy with a business rationale.

**L2 method of work:** The team maintains a shared PRD template (`templates/data-prd.md`) with AI-fill prompts for each section and a review checklist (formula matches business rule, access control covers all consumer roles, retention has a business rationale). PRD sign-off is a required workflow gate before implementation begins. New engineers use the same template; PRD quality is consistent across the team regardless of seniority.

**L3 method of work:** A spec-drafting agent reads the business requirement from a Jira ticket, cross-references the data catalog for upstream sources, and drafts a full PRD. The agent flags any metric with an ambiguous denominator or filter condition and creates a blocking review comment for human resolution. The approved PRD is committed to the repo and becomes the machine-readable input that downstream agents (schema generator, DQ rule generator, dashboard spec generator) consume — no human rewrites the spec in a different format.

---

##### Kata K 7.D.2 — Build an ingestion pipeline with error handling

```yaml
kata_id: 7.D.2
consumes_from: 7.D.1
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate | **Audience:** Data engineers
**Micro-skill:** implement a source connector with validation at ingress, retry logic with exponential backoff, a dead-letter queue for invalid records, and checkpoint/replay capability — then verify all three error paths fire correctly.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Build** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- DuckDB + Python; no external APIs required — simulate an HTTP source using a local Flask server (or file-based simulation).
- If you don't have access: hand-write the connector against the requirement list below in any Python environment, then run the three test scenarios yourself.
- Reads: the schema column list from K 7.D.1's PRD (target columns and types).

**Challenge.** An ingestion pipeline that works on clean data is half a pipeline. Production data arrives late, comes with schema surprises, and source APIs return 500 errors under load. This kata builds the error-handling infrastructure that separates a prototype from a production pipeline — then deliberately breaks the source in three different ways to prove each error path works.

**Input.** The target schema (columns and types) from your K 7.D.1 PRD, and a CSV source you can break on demand. If you skipped K 7.D.1, paste this sample: `artefacts/700-deep/_fallbacks/7.D.1.sample.md`.

**Goal.** An ingestion module with three verified error paths (schema failure, dead-letter routing, retry), a checkpoint file after clean runs, and log output proving each path fires.

**Superpower moment.** Your pipeline keeps the good rows, quarantines the bad ones with a reason, and recovers from a flaky source on its own — instead of silently corrupting the warehouse the first time the source misbehaves.

**Steps.**
1. Generate the ingestion module with this prompt:
   ```
   Build a Python data ingestion module for DuckDB that ingests retail
   transaction data from a CSV source (simulated as a local file at
   source/transactions_batch.csv).

   The module must implement:

   1. VALIDATION AT INGRESS before any data is persisted:
      - Schema check: verify these columns exist with correct types: order_id (str),
        customer_id (int), order_date (str), product_category (str), amount (float),
        quantity (int), status (str)
      - Volume check: reject the batch if row count is 0 or > 10000 (log as WARN if > 5000)
      - Freshness check: reject if max(order_date) is more than 7 days in the past (stale)

   2. DEAD-LETTER QUEUE: rows that fail individual row validation (null order_id,
      amount < -10000) go to dead_letter/rejected_[timestamp].csv with columns:
      original_row, rejection_reason, rejected_at

   3. RETRY WITH EXPONENTIAL BACKOFF for simulated transient errors:
      - Wrap the file-read step in a retry decorator
      - On simulated IOError (simulate by renaming the source file), wait 2^attempt
        seconds between retries
      - Maximum 3 retries, then raise with a clear error message

   4. CHECKPOINT/REPLAY: after a successful batch load, write a checkpoint file at
      checkpoints/last_successful.json with: batch_id, timestamp, row_count,
      source_file_hash (md5 of the source file)

   5. LOGGING: use Python's logging module, not print statements. Log: batch start,
      validation results, dead-letter count, retry attempts, checkpoint written.

   Include a main() function that runs the full ingestion cycle.
   Include three test scenarios as separate functions:
   - test_clean_run(): runs ingestion on a clean file (all validations pass)
   - test_schema_failure(): renames a column to trigger schema check failure
   - test_dead_letter(): injects 5 rows with null order_id, verifies dead-letter file created
   ```
2. Run `test_clean_run()`. Verify: data loads to the DuckDB bronze table, the checkpoint file is written, and the dead-letter directory is empty.
3. Run `test_schema_failure()`: rename column `order_id` to `id` in the source file. Verify: ingestion fails at the schema check with a clear log message, no data is written to bronze, and no checkpoint is written.
4. Run `test_dead_letter()`: inject 5 rows with null `order_id`. Verify: 5 rows appear in `dead_letter/rejected_[timestamp].csv` with `rejection_reason = "null order_id"`, and the remaining valid rows load to bronze.
5. Simulate a transient error: temporarily delete the source file, run ingestion, and restore the file after 3 seconds (in a second terminal or thread). Verify: the retry logic fires at least once, the log shows a retry attempt, and ingestion succeeds on retry.
6. Verify the checkpoint file content: open `checkpoints/last_successful.json` and confirm `batch_id`, `timestamp`, `row_count`, and `source_file_hash` are all populated.

**Tips:**
- *Retry without exponential backoff hammers the source.* If AI generates `time.sleep(1)` instead of `time.sleep(2**attempt)`, fix it before running against any real source system. A flat 1-second retry on a rate-limited API will trigger a ban.
- *Dead-letter file created but empty.* The dead-letter row filter may be applied after writing to DuckDB rather than before. Check that the validation happens before the `INSERT`, not after.
- *Checkpoint is written even when validation fails.* The checkpoint write must be inside the `try` block, after a successful commit — not in a `finally` block that runs regardless of success or failure.

**Outcome.** You can build a batch ingestion connector with three verified failure paths — schema rejection, dead-letter routing, and retry with backoff — plus a checkpoint you can replay from, and adapt the module to any batch source.

**L2 method of work:** The team has a shared ingestion template (`patterns/ingestion-template.py`) with a proven error-handling pattern: retry × 3 with exponential backoff, a dead-letter queue, and schema validation at ingress. The data engineer adapts the template using an AI prompt, reviews retry and dead-letter logic against the team's ingestion checklist, and tests all three failure paths before merging. The checklist is in onboarding materials — every ingestion connector the team ships uses the same failure-handling contract.

**L3 method of work:** An ingestion-as-code agent reads the source schema spec and generates the full connector with error handling. A CI-run test harness (also generated) covers all failure paths — schema mismatch, transient failure, checkpoint recovery — and blocks merge if any path fails. Dead-letter accumulation above threshold triggers a DQ issue automatically. AI cost per connector generation is logged.

---

##### Kata K 7.D.3 — Design a schema and write its ODCS contract

```yaml
kata_id: 7.D.3
consumes_from: 7.D.1
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate | **Audience:** Data engineers, analytics engineers
**Micro-skill:** use AI to draft a physical schema with naming conventions, a schema-versioning policy, a breaking-change definition, and an ODCS contract YAML — then enforce naming standards and verify the contract is machine-readable.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Plan + Validate** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- DuckDB (for DDL validation); the Data Contract CLI (`pip install datacontract-cli`) for YAML validation.
- If you don't have access: paste the YAML into any available AI and ask it to check ODCS v3 compliance against the [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/); run the DDL in any DuckDB you can reach.
- Reads: `00-data-prd.md` from K 7.D.1.

**Challenge.** A schema without a contract is a promise with no enforcement mechanism. A schema without naming standards is a source of ambiguity that compounds across every downstream tool. AI generates schemas quickly — but it mixes naming conventions, omits constraints, and produces ODCS YAML that fails validation. This kata makes the schema and the contract machine-enforceable, not merely documented.

**Input.** The `00-data-prd.md` PRD from K 7.D.1 as the basis for the schema. If you skipped K 7.D.1, paste this sample: `artefacts/700-deep/_fallbacks/7.D.1.sample.md`.

**Goal.** DuckDB DDL for three tables at 100% naming-standard compliance, a schema-versioning policy with breaking/additive examples, and an ODCS YAML contract that passes `datacontract lint` (or AI review), versioned at `1.0.0` with an approved-by comment.

**Superpower moment.** Anyone consuming your data product gets a written, machine-checkable promise of what each column means and when the data is fresh — not a verbal agreement that breaks silently.

**Steps.**
1. Draft the schema, versioning policy, and contract with this prompt:
   ```
   I have a Data Product PRD (pasted below). Based on it, generate:

   [PASTE CONTENT OF 00-data-prd.md HERE]

   1. DuckDB DDL for three tables:
      - gold_daily_sales (for the daily_sales_by_category gold table)
      - gold_returns_rate (for the returns_rate gold table)
      - dim_region (dimension table for region-based access control)

      Naming standards to enforce:
      - All table names: snake_case, prefixed with layer (gold_)
      - All column names: snake_case
      - Primary key columns: end with _id
      - Timestamp columns: end with _at
      - Date columns: end with _date
      - Boolean columns: start with is_
      - Float amounts: use DOUBLE not FLOAT

   2. A schema versioning policy section (Markdown):
      - What constitutes an additive change (examples)
      - What constitutes a breaking change (examples)
      - Semantic version format: MAJOR.MINOR.PATCH
      - Approval process for breaking changes (who approves, notice period)

   3. An ODCS (Open Data Contract Standard) v3 YAML contract for gold_daily_sales:
      - apiVersion: v3.1.0 and kind: DataContract
      - id, name, version (1.0.0), status (active)
      - description: purpose and usage
      - team: a named human owner (a member with role Owner)
      - servers: type duckdb pointing at the gold parquet path
      - schema: gold_daily_sales as one object with its properties (name, logicalType, physicalType, required, description) for every column; order_date and product_category are the grain, so both carry required: true
      - quality: at least 3 rules (no nulls in order_date, order_count > 0, grain uniqueness on order_date + product_category)
      - slaProperties: freshness (latency 24 hours), availability (99%)

   Return all three as separate code blocks.
   ```
2. Review the DDL column names against the naming standard. Common AI violations: `date` instead of `order_date`, `rev` instead of `total_revenue`, `cat` instead of `product_category`. Fix all violations before proceeding.
3. Run the DDL in DuckDB to verify it is syntactically valid: `CREATE TABLE gold_daily_sales AS SELECT ...`. Fix any DuckDB-specific syntax errors (DuckDB does not support all PostgreSQL DDL features).
4. Define breaking vs. additive changes using the AI-generated examples. Write your own example for each: one case that is clearly additive, one that is clearly breaking, one edge case (adding a `NOT NULL` column — breaking if existing rows have nulls, additive if backfilled).
5. Version the schema as `1.0.0`. Add a comment at the top of the DDL: `-- Schema version: 1.0.0 | Created: [date] | Approved by: [name]`.
6. Validate the ODCS YAML: run `datacontract lint contract.yaml` using the Data Contract CLI. Fix any validation errors. If the CLI is not available, paste the YAML into your AI and ask it to check ODCS v3 compliance.

**Tips:**
- *AI uses inconsistent naming conventions across tables.* It may use `order_date` in one table and `date` in another. Run a naming audit — list all column names across all DDL and check for naming-standard violations before the DDL ships.
- *ODCS YAML uses a deprecated spec version.* ODCS v3 keys the version on `apiVersion` (e.g. `v3.1.0`), not the older `dataContractSpecification` field. The datacontract.com *Data Contract Specification* (`dataContractSpecification`) is deprecated in favour of ODCS as of ODCS v3.1.0. Set `apiVersion` to a current ODCS v3 value and `kind: DataContract`; `datacontract-cli` still validates ODCS v3, so run `datacontract lint contract.yaml` and fix any version errors it reports.
- *Breaking-change definition is too broad.* If "any type change" is breaking, renaming a FLOAT column to DOUBLE (which is lossless) would force a major version bump. Define breaking changes at the level of consumer impact: a change is breaking if a consumer who does not modify their query gets different results or a query error.

**Outcome.** You can turn a PRD into a physical schema with enforced naming standards, a versioning policy with worked breaking/additive examples, and an ODCS contract that passes validation — a machine-enforceable promise, not a document.

**L2 method of work:** The team has a versioned naming-standard doc and an AI schema-generation prompt that embeds the standard. Contracts are stored in `contracts/` in the repo and reviewed on every schema-change PR — not in Confluence. The team's CI runs a linter against naming conventions on every PR. New engineers use the shared prompt and the linter from their first week; schema quality is consistent across the team.

**L3 method of work:** A schema agent generates DDL and the ODCS contract from the approved PRD automatically. Schema linting and contract validation are CI gates — PRs with naming violations or invalid contract YAML are blocked at merge. Breaking vs. additive changes are classified by the agent and routed to the appropriate approval workflows: additive changes auto-merge after CI; breaking changes require sign-off from the data product owner and at least one consumer owner.

---

##### Kata K 7.D.4 — Implement an SCD Type 2 dimension with idempotency

```yaml
kata_id: 7.D.4
consumes_from: 7.D.2, 7.D.3
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.3.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** Data engineers, analytics engineers
**Micro-skill:** implement SCD Type 2 for a slowly-changing product dimension, with an idempotency check that prevents duplicate active rows when the transformation runs more than once.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Build** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- DuckDB + Python.
- If you don't have access: implement the SCD2 SQL and Python by hand against the spec below in any DuckDB environment, then run the verification queries yourself.
- Reads: the ingested bronze data from K 7.D.2; the schema and DDL from K 7.D.3.

**Challenge.** SCD Type 2 — Slowly Changing Dimension, Type 2 — is the dimension-modelling pattern that preserves history when an attribute changes: instead of overwriting the value in place (that is SCD Type 1), it expires the old row (`valid_to` set, `is_current = FALSE`) and inserts a new version, so a report about a past period still sees the value that was true then. When a product's category changes (Electronics reclassified as Home Tech), you have that exact choice: overwrite the old category (losing history) or preserve the old record and add a new one (SCD Type 2). Every historical fact-table join on that product will give the wrong answer if you do not implement SCD2 correctly. And if your SCD2 logic is not idempotent, running it twice creates duplicate active rows — a silent data corruption that shows up as doubled revenue figures.

**Input.** The ingested bronze data from K 7.D.2 and the product dimension definition from K 7.D.3 schema. If you skipped K 7.D.2, use: `artefacts/700-deep/_fallbacks/7.D.2.sample.md`. If you skipped K 7.D.3, use: `artefacts/700-deep/_fallbacks/7.D.3.sample.md`.

**Goal.** A `dim_products` table with 23 rows after one round of changes, 3 historical rows with `is_current = FALSE`, verified idempotency (running twice does not change the row count), and the SCD2 module saved as `scd2_loader.py`.

**Superpower moment.** Your dimension remembers every version of a product, so a report about last quarter still uses last quarter's category — and re-running the load never silently doubles the numbers.

**Steps.**
1. Generate the SCD2 implementation with this prompt:
   ```
   Implement SCD Type 2 (Slowly Changing Dimension) for a product dimension in DuckDB.

   Setup: Create a dim_products table with these columns:
   - product_key INTEGER (surrogate key, auto-increment)
   - product_id VARCHAR (natural key, e.g. "PROD-001")
   - product_name VARCHAR
   - product_category VARCHAR
   - valid_from DATE
   - valid_to DATE (NULL means current record)
   - is_current BOOLEAN

   Generate DuckDB SQL and Python for:

   1. INITIAL LOAD: load 20 products from a generated CSV (product_id, product_name,
      product_category). All records get valid_from = '2024-01-01', valid_to = NULL,
      is_current = TRUE.

   2. INCREMENTAL LOAD with SCD2 logic:
      - Accept a list of updates (product_id, new values)
      - For each changed record: set the old row's valid_to = [change_date - 1 day],
        is_current = FALSE
      - Insert a new row with valid_from = [change_date], valid_to = NULL, is_current = TRUE
      - For unchanged records: do nothing (no new row)

   3. IDEMPOTENCY CHECK: running the incremental load twice must not create additional
      rows. Implement this by checking if a row with the same
      (product_id, valid_from, product_category) already exists before inserting.

   4. VERIFICATION QUERIES:
      - Count of current records (should match count of distinct product_ids)
      - Count of historical records per product_id (should be >= 1)
      - Verify no product_id has two rows with is_current = TRUE

   5. TEST SCENARIOS:
      - Initial load: 20 products
      - Incremental: change category for 3 products
      - Run incremental again with same data (idempotency test)
      - Verify row counts at each step

   Generate Python code that runs all four scenarios and prints verification results.
   ```
2. Run the initial load. Verify: 20 rows in `dim_products`, all with `is_current = TRUE`, all with `valid_to = NULL`.
3. Simulate 3 category changes: modify the category for products "PROD-001", "PROD-007", and "PROD-015". Run the incremental load with `change_date = '2024-06-01'`.
4. Verify the post-incremental state: `dim_products` should have 23 rows (20 original + 3 new versions). Run `SELECT product_id, COUNT(*) FROM dim_products GROUP BY product_id ORDER BY COUNT(*) DESC LIMIT 5` — the three changed products should show 2.
5. Verify the old rows: `SELECT * FROM dim_products WHERE is_current = FALSE` should return exactly 3 rows with `valid_to = '2024-05-31'`.
6. Run the incremental load AGAIN with the same 3 changes. Verify: the row count is still 23 (idempotency). If it is 26, the idempotency check is broken — the duplicate detection is not working.

**Tips:**
- *Running without an idempotency check creates duplicate active rows.* If you see two rows with `is_current = TRUE` for the same `product_id`, the incremental load is not checking for existing records. The downstream symptom: facts joined to this dimension double-count revenue for changed products.
- *`valid_to = change_date - 1 day` logic fails at month/year boundaries.* Test with a change_date of `'2024-03-01'` — the old record's `valid_to` should be `'2024-02-29'` (2024 is a leap year). DuckDB handles this with `DATE '2024-03-01' - INTERVAL 1 DAY`; Python's `datetime - timedelta(days=1)` also handles it. Verify explicitly.
- *Idempotency check misses rows with different surrogate keys.* The idempotency check must use the natural key (`product_id`) and `valid_from`, not the surrogate key (`product_key`). If AI generates `WHERE product_key = ...` in the duplicate check, it will never find existing rows.

**Outcome.** You can implement SCD Type 2 for a slowly-changing dimension and prove it is idempotent — old versions preserved, exactly one current row per natural key, and re-runs that never change the row count.

**L2 method of work:** The team maintains a shared SCD2 pattern (`patterns/scd2.sql`) and a verified implementation prompt. The data engineer adapts the pattern for the new dimension, reviews the merge logic against the team's SCD2 checklist (valid_from/valid_to coverage, is_current flag, idempotency test), and runs the idempotency check (execute twice, verify row count unchanged) as a required step before merging. The pattern and checklist are in onboarding materials — all team members implement SCD2 the same way.

**L3 method of work:** A transformation agent reads the data model spec (which flags SCD2 dimensions explicitly) and generates the SCD2 logic automatically. Idempotency tests run in CI for every transformation model — the pipeline is blocked if running twice changes the row count. The agent generates a breaking-change alert if a new run would overwrite existing valid_to values unexpectedly, routing the change to human approval before execution.

---

##### Kata K 7.D.5 — Wire data quality end-to-end with auto-ticketing

```yaml
kata_id: 7.D.5
consumes_from: 7.D.4
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.4.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** Data engineers, data analysts, QA
**Micro-skill:** wire DQ rules across all three layers (bronze, silver, gold) to a monitoring check that auto-creates a GitHub Issue on failure — with enough context in the ticket for the on-call engineer to diagnose the root cause without reading logs. The 10-check set spans all six DQ dimensions — including the business-rule (accuracy) and cross-layer (consistency) checks that purely structural checks miss.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Verify + Operate** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- DuckDB + Python; a GitHub account + Personal Access Token (stored as the environment variable `GITHUB_TOKEN`).
- If you don't have access: if you have no GitHub token, write the failure record to a local `dq_issues.md` file instead of calling the API, and keep the same issue-body fields.
- Reads: the gold tables and contract expectations from K 7.D.3; the SCD2 dimension from K 7.D.4.

**Challenge.** A DQ check that runs silently and logs to a file nobody reads is not a DQ check — it is a false sense of security. The last mile of data quality is the alert that reaches the right person with enough context to act. This kata wires detection to action: when a check fails, a GitHub Issue appears automatically with the rule name, expected value, actual value, affected row count, and blast radius (which consumers are affected).

**Input.** The three-layer pipeline (bronze/silver/gold) with the SCD2 dimension from K 7.D.4, and a GitHub test repo you can write issues to. If you skipped K 7.D.4, paste this sample: `artefacts/700-deep/_fallbacks/7.D.4.sample.md`.

**Goal.** A `dq_monitor.py` module with 10 DQ checks across three layers that creates an auto-generated GitHub Issue (with RCA context) when a check fails, and verified PASS on clean data.

**Superpower moment.** The moment data goes wrong, the right person gets a ticket that already says what broke, how bad it is, and who is affected — instead of a consumer noticing a wrong number three days later.

**Steps.**
1. Generate the DQ monitoring system with this prompt:
   ```
   Build a Python DQ monitoring system for a three-layer DuckDB pipeline (bronze, silver, gold).

   The system has two parts:

   PART 1 — DQ CHECKS:
   Write Python functions that run DuckDB SQL checks and return structured results:

   Bronze checks:
   - bronze_row_volume: row count between 400 and 600 (expected ~500)
   - bronze_freshness: max(order_date) within last 7 days

   Silver checks:
   - silver_no_null_amount: COUNT(*) WHERE amount IS NULL = 0
   - silver_no_duplicate_orders: COUNT(*) - COUNT(DISTINCT order_id) = 0
   - silver_valid_status: all status values in ('completed', 'returned', 'pending')
   - silver_no_zero_completed (accuracy): COUNT(*) WHERE status='completed' AND amount = 0 must be 0 — a zero-amount completed order is structurally valid but commercially wrong

   Gold checks:
   - gold_revenue_positive: MIN(total_revenue) > 0 in daily_sales_by_category
   - gold_rate_bounds: MIN(returns_rate_pct) >= 0 AND MAX(returns_rate_pct) <= 100
   - gold_grain: COUNT(*) = COUNT(DISTINCT order_date || '|' || product_category)
   - gold_silver_reconciliation (consistency): SUM(total_revenue) in daily_sales_by_category equals SUM(amount) over completed orders in silver, within a rounding tolerance — gold must not silently drift from its source

   Each check function returns a dict: {check_name, layer, status ('PASS'/'FAIL'),
   expected, actual, failing_row_count, blast_radius}

   blast_radius field: a string describing which downstream consumers are affected if
   this check fails. Define 2 consumers: 'weekly_sales_dashboard' (reads gold) and
   'finance_report_api' (reads gold).

   PART 2 — AUTO-TICKETING:
   Write a function create_github_issue(check_result, repo) that:
   - Only runs when check_result['status'] == 'FAIL'
   - Creates a GitHub Issue using the GitHub REST API (POST /repos/{owner}/{repo}/issues)
   - Uses os.environ.get('GITHUB_TOKEN') for authentication — never hardcode the token
   - Issue title: "[DQ FAIL] {check_name} — {layer} layer"
   - Issue body (Markdown):
     ## Data Quality Failure
     **Check:** {check_name}
     **Layer:** {layer}
     **Expected:** {expected}
     **Actual:** {actual}
     **Failing rows:** {failing_row_count}
     **Blast radius:** {blast_radius}
     **Timestamp:** {current UTC time}
     **Next steps:** [3-step RCA guide: check source → check transformation → check schema drift]
   - Issue labels: ['bug', 'data-quality', layer]

   Write a run_dq_monitoring(repo) function that runs all 10 checks and creates issues
   for all failures.
   ```
2. Set your GitHub token: `export GITHUB_TOKEN=your_token_here` in your terminal, or set it as a Colab secret. Verify: `import os; print(bool(os.environ.get('GITHUB_TOKEN')))` should print `True`.
3. Run `run_dq_monitoring('your-github-username/your-test-repo')` on clean data. Verify: all 10 checks pass and no GitHub issues are created.
4. Force a silver failure: `INSERT INTO silver_transactions VALUES ('ORD-99999', NULL, NULL, 'Electronics', NULL, 1, 'completed')` — this adds a row with a null amount. Run monitoring again.
5. Verify the GitHub Issue was created: open your repo's Issues tab. Confirm the issue has the correct title, actual/expected values, and blast radius. The issue must have enough context for someone who was not running this kata to diagnose the problem.
6. Fix the break (delete the injected row) and re-run monitoring. Verify all checks pass again. Auto-closing the issue on pass is out of scope here — verify only that no new issue is created.

**Tips:**
- *GitHub API returns 401 Unauthorized.* The token is not in the environment variable, or it lacks `repo` scope. Generate a new token with Issues write permission and verify `os.environ.get('GITHUB_TOKEN')` is not `None` before running.
- *GitHub API returns 404 on issue creation.* The `repo` parameter must match exactly: `username/repo-name`. The repo must exist and the token must have access. Create a test repo called `dq-test` before running this kata.
- *The auto-created issue lacks RCA context.* If the issue body only says "check failed," the monitoring is not useful. Read the generated issue text as if you were the on-call engineer who did not run this kata. Does it tell you where to look? If not, add more context to the `blast_radius` field before shipping.

**Outcome.** You can wire 10 DQ checks across three layers to an auto-ticketing function that files a context-rich GitHub Issue on failure, and confirm it stays silent on clean data — a `dq_monitor.py` any pipeline can import and run post-load.

**L2 method of work:** The team has a shared DQ monitoring template covering all three layers. DQ check results are published to a team dashboard, not only to a log file. The on-call rotation is documented in runbooks, and onboarding materials explain how to read the DQ dashboard, interpret failure codes, and file issues. A response SLA is defined (e.g., critical DQ failure → 4-hour response) and tracked. More than 50% of DQ issues are caught by the monitoring system before consumers notice.

**L3 method of work:** A DQ monitoring agent runs on every pipeline execution, compares results against contract expectations, and creates structured GitHub Issues automatically with root-cause context (expected value, actual value, affected rows, blast radius). The agent tracks failure frequency across runs and proposes new DQ rules for recurring patterns as a PR to the contract file. AI cost per DQ agent run is logged and reviewed monthly alongside DQ incident rates.

---

##### Kata K 7.D.6 — Document lineage, catalog, and end-user docs

```yaml
kata_id: 7.D.6
consumes_from: 7.D.5
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.5.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** Data engineers, data analysts, data governance leads
**Micro-skill:** document upstream/downstream lineage from source to consumers as a Mermaid diagram, produce machine-readable catalog metadata, and write end-user documentation readable by a business analyst without a data engineering background.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Operate + Observe** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- The Mermaid live editor ([mermaid.live](https://mermaid.live)) or any Markdown viewer with Mermaid support; a YAML editor.
- If you don't have access: render the Mermaid source in any Markdown viewer with Mermaid support, or paste it into the [mermaid.live](https://mermaid.live) editor in a browser.
- Reads: the pipeline structure (layers, tables, consumers) established across K 7.D.1–K 7.D.5.

**Challenge.** When a dashboard shows wrong numbers, the first question is "where did this number come from?" If the answer requires reading five engineers' heads, the pipeline is not governed — it is tribal knowledge. This kata produces the artefacts that make lineage visible to everyone: a diagram that shows every source and every consumer, a catalog entry that lives in your data platform, and documentation that business users can read without asking a data engineer.

**Input.** The full pipeline shape (sources, bronze/silver/gold layers, consumers) you built across K 7.D.1–K 7.D.5. If you skipped K 7.D.5, paste this sample: `artefacts/700-deep/_fallbacks/7.D.5.sample.md`.

**Goal.** A rendered Mermaid lineage diagram showing all sources and all consumers, a validated catalog YAML with a named human owner, and a 1-page end-user doc that passes the "a business analyst can act on this" test — three files saved to `governance/`.

**Superpower moment.** Anyone — engineer or business analyst — can see at a glance where every number comes from, who owns it, and who breaks if it changes, without asking the person who built the pipeline.

**Steps.**
1. Generate the three artefacts with this prompt:
   ```
   I have a data pipeline with this structure:

   SOURCES:
   - POS System (Point of Sale): provides daily transaction exports as CSV files
   - CRM System: provides customer dimension data via REST API
   - Inventory System: provides product catalog updates as CSV files

   PIPELINE LAYERS:
   - Bronze: raw landing zone (transactions_raw, customers_raw, products_raw)
   - Silver: cleaned and standardized (transactions_clean, customers_clean, products_clean)
   - Gold: business metrics (daily_sales_by_category, returns_rate, customer_cohort_summary)

   CONSUMERS:
   - Weekly Sales Dashboard (Streamlit app, reads daily_sales_by_category and returns_rate)
   - Finance Report API (FastAPI, reads daily_sales_by_category and customer_cohort_summary)
   - Executive PowerPoint (automated report, reads returns_rate only)

   Generate three artifacts:

   1. MERMAID LINEAGE DIAGRAM:
   Use Mermaid flowchart LR syntax. Show all sources, all bronze tables, all silver
   tables, all gold tables, and all consumers. Use subgraphs for each layer. Color-code:
   sources (blue), bronze (orange), silver (grey), gold (yellow), consumers (green).
   Every arrow must be labeled with the transformation type (ingest, clean, aggregate, serve).

   2. DATA CATALOG YAML for daily_sales_by_category:
   Use OpenMetadata-compatible format (simplified):
   - name, fullyQualifiedName
   - displayName, description
   - owner (name, team)
   - columns (name, dataType, description, tags for PII/non-PII)
   - dataProducts (which data product this table belongs to)
   - retentionPeriod, tier (Tier1/Tier2/Tier3)
   - sourceUrl, updatedAt

   3. END-USER DOCUMENTATION (plain-language Markdown, 1 page):
   Targeted at a business analyst who knows Excel but not SQL.
   Include: what this table contains (plain English), when it updates, what each column
   means (in business terms, not technical terms), two example use cases ("use this table
   when you want to..."), who to contact if data looks wrong.
   ```
2. Render the Mermaid diagram in [mermaid.live](https://mermaid.live). Verify: all 3 sources are visible, all 3 consumers are named, and all layers are present with labeled arrows. If any consumer is missing, the lineage is incomplete — add it.
3. Verify the diagram shows the correct directionality: arrows flow from sources toward consumers, not the reverse. An arrow from gold to silver means the lineage is backwards.
4. Review the catalog YAML: confirm the owner field has a real name and team (not "unknown" or "data_team"). Confirm each column has a description in business terms, not "this is the order_date column."
5. Read the end-user documentation as if you are a business analyst. Can you identify the data from this description? Can you find the table? Do you know who to call if the numbers look wrong? If any answer is no, the documentation is incomplete.
6. Save all three artefacts: `lineage-diagram.md` (containing the Mermaid code), `catalog-daily-sales.yaml`, and `docs-daily-sales-enduser.md`.

**Tips:**
- *Lineage ends at the gold layer without naming consumers.* A diagram that shows "source → bronze → silver → gold" with no consumers means the impact of a gold change is invisible. Force at least 2 named consumer use cases before accepting the diagram as complete.
- *Catalog YAML has `owner: "team"` — not a real owner.* Data products without a named human owner have no accountability chain. The owner field must be a specific person (name + email), not a team or system.
- *End-user documentation uses technical terms.* "This table contains aggregated grain at the product_category level" means nothing to a business analyst. Rewrite as "This table shows total sales for each product type (Electronics, Clothing, etc.) for each calendar day." Test by reading it aloud — if it sounds like documentation written for developers, rewrite it.

**Outcome.** You can produce a complete lineage and governance set — a Mermaid diagram covering every source and consumer, a catalog YAML with a named owner, and an end-user doc a business analyst can act on without asking a data engineer.

**L2 method of work:** The team generates lineage diagrams as a required deliverable for every data product. The Mermaid diagram is stored in the repo and updated on every schema-change PR — not in Confluence. Catalog metadata lives in `catalog/` and is reviewed quarterly. End-user documentation is a required gate before a data product is promoted to production. New engineers follow the same lineage-first workflow from their first delivery.

**L3 method of work:** A lineage agent reads the pipeline code (dbt models or Spark notebooks) and regenerates the lineage graph on every merge to main. Impact analysis for a proposed schema change is available via a slash command or triggered automatically on a breaking-change PR: the agent traces all downstream consumers, lists them with their migration steps, and creates tasks in the project tracker. The data engineer reviews the agent's impact list, not the codebase.

---

##### Kata K 7.D.7 — Write a schema-change management runbook

```yaml
kata_id: 7.D.7
consumes_from: 7.D.6
dependency_fallback: artefacts/700-deep/_fallbacks/7.D.6.sample.md
```

**Time:** ~30 min | **Difficulty:** Expert | **Audience:** Data engineers, data platform leads, data governance leads
**Micro-skill:** simulate a breaking schema change (column rename + type change) through the full change-management workflow — impact analysis, migration SQL, deprecation window, consumer notification, and rollback plan — all documented as a runbook.

**Tools, cost, and access**
- Primary tool: EPAM DIAL (the EPAM-owned general-AI gateway). This kata sits in the **Operate + Observe** phase of the EPAM ADLC.
- Alternatives: Claude / ChatGPT (free tier).
- DuckDB + Python.
- If you don't have access: draft the runbook against the section list below in any text editor, then test the migration and rollback SQL in any DuckDB you can reach.
- Reads: the lineage diagram from K 7.D.6 (to identify consumers).

**Challenge.** Breaking schema changes are the most dangerous routine operation in data engineering. A column rename that takes 30 seconds to apply can break 3 downstream consumers and invalidate 6 months of historical joins — silently. This kata builds the discipline of treating schema changes as multi-party coordination events, not single-engineer code changes. AI drafts the runbook; you verify that every consumer is covered and the rollback plan is actually executable.

**Input.** The consumer list from your K 7.D.6 lineage diagram (direct and indirect readers) and a test table you can apply the migration to. If you skipped K 7.D.6, paste this sample: `artefacts/700-deep/_fallbacks/7.D.6.sample.md`.

**Goal.** A `schema-change-runbook-v1.md` with a verified impact analysis covering direct and indirect consumers, tested migration SQL including a compatibility view, a 6-week deprecation timeline, a consumer notification template, and a rollback plan that executes in under 10 minutes.

**Superpower moment.** A breaking change that used to be a silent landmine becomes a coordinated, reversible operation every affected team sees coming weeks ahead — with a one-page rollback that runs in minutes if it goes wrong.

**Steps.**
1. Draft the runbook with this prompt:
   ```
   I need to make a breaking schema change to the gold_daily_sales table.

   CHANGE DESCRIPTION:
   - Old column: amount_cents INTEGER (stores revenue in cents)
   - New columns: order_total_usd DOUBLE (renamed from amount_cents, divided by 100),
     currency_code VARCHAR (new column, default 'USD')
   - This is a breaking change: column rename (amount_cents → order_total_usd) + type
     change (INTEGER → DOUBLE) + division by 100

   KNOWN CONSUMERS (from lineage diagram):
   - Weekly Sales Dashboard (reads amount_cents in bar chart calculation)
   - Finance Report API (reads amount_cents in revenue aggregation endpoint)
   - Executive PowerPoint (reads daily_sales_by_category via Finance Report API)

   Generate a complete Schema Change Management Runbook (Markdown) with:

   1. IMPACT ANALYSIS TABLE:
   For each consumer: consumer name, affected column(s), change impact (what breaks),
   migration action required, migration effort estimate (hours), migration owner (placeholder)

   2. MIGRATION SQL:
   - Step 1: Add new column order_total_usd as a computed column: amount_cents / 100.0
   - Step 2: Add currency_code column with DEFAULT 'USD'
   - Step 3: Create a compatibility view v_gold_daily_sales_compat that exposes BOTH the old
     column name (amount_cents) and new column name (order_total_usd) during the deprecation window
   - Step 4: After deprecation window, DROP the amount_cents column
   - Include verification queries after each step

   3. DEPRECATION TIMELINE:
   - Week 0: Announce change, publish compatibility view, notify all consumers
   - Sprint 1: Consumers migrate to new column name (both columns available via compat view)
   - Sprint 2: Reminder and final warning (1 week before drop)
   - Week 6 (after Sprint 2): Drop amount_cents column, remove compat view
   - Each milestone must have: date, action, who is responsible, verification step

   4. CONSUMER NOTIFICATION TEMPLATE (email/Slack):
   Subject line, 3-bullet summary of what is changing, migration guide (2 steps), deadline,
   contact for questions

   5. ROLLBACK PLAN:
   Steps to roll back if the change causes issues after deployment. Include: how to restore
   amount_cents from order_total_usd, how to restore the original column type, time estimate
   for rollback execution.
   ```
2. Review the impact analysis table. Verify every consumer from the K 7.D.6 lineage is listed. The Executive PowerPoint reads via the Finance Report API — confirm this indirect dependency is captured (it will break if the API breaks, even though PowerPoint does not read the table directly).
3. Run migration steps 1–3 in DuckDB on a test table. Verify the compatibility view exposes both `amount_cents` (via `order_total_usd * 100`) and `order_total_usd`. A consumer who has not migrated yet must still get results from the compat view.
4. Review the deprecation timeline: confirm the window is at least 2 sprints (typically 4 weeks). A 1-week deprecation window for a breaking change affecting 3 consumers is not enough. If AI proposes less than 4 weeks, change it.
5. Test the rollback plan: run step 4 (DROP `amount_cents`) on a test table, then execute the rollback SQL. Verify the rollback restores `amount_cents` with the correct values (`order_total_usd * 100`). If the rollback plan says "restore from backup," it is not a real plan — it must include the SQL.
6. Save the complete runbook as `schema-change-runbook-v1.md`. This is a template you can reuse for every breaking change.

**Tips:**
- *Migration that drops the old column immediately.* Any plan that drops `amount_cents` in the same deployment as adding `order_total_usd` gives consumers zero time to migrate. The compatibility view must exist for the entire deprecation window before the drop. Force a minimum of 2 sprints between "new column available" and "old column removed."
- *Rollback plan that says "restore from backup."* A rollback that requires a database restore takes 4–8 hours and causes data loss. The rollback must execute in under 10 minutes using SQL. Verify this by timing your rollback SQL execution on the test table.
- *Indirect consumers missed in impact analysis.* The Executive PowerPoint reads via the Finance API, not directly from the table. If only direct table readers are listed, the indirect dependency is invisible. Always trace consumers two levels deep: who reads this table, and who reads the systems that read this table.

**Outcome.** You can run a breaking schema change as a coordinated, reversible event — an impact analysis covering direct and indirect consumers, tested migration SQL with a compatibility view, a multi-sprint deprecation timeline, a notification template, and a rollback that executes in under 10 minutes — and reuse the runbook on any project.

**L2 method of work:** The team has a versioned change-management runbook template (`runbooks/schema-change.md`). Every breaking schema change triggers the runbook workflow: the engineer files an impact-analysis PR, gets sign-off from consumer owners, sets a minimum 2-sprint deprecation window, and sends a migration guide using the team's notification template. This process is required and documented in onboarding — no breaking change ships without a runbook. Consumer migration completion is tracked before the old column is dropped.

**L3 method of work:** A schema-change management agent detects breaking changes from a PR diff, automatically generates impact analysis from the lineage graph, creates migration tasks in Jira for each affected consumer, and deploys a compatibility view for the duration of the deprecation window. The data engineer reviews and approves the agent's impact list before it executes — approval is the human gate, not the analysis. Rollback is pre-generated and committed alongside the migration. AI cost for the change-management agent run is tracked per schema change.
