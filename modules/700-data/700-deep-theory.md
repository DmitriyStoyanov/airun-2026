### 1.2 — Deep Theory

*This section gives you the data-delivery discipline to turn AI-assisted pipeline work into a governed, lineage-backed, contract-enforced data product that other roles can trust.*

---

#### Why This Matters for You

The L2 data specialist can ask an AI tool to draft SQL, a schema, or a data-quality check. That produces individual velocity, but it does not produce a data product the business can rely on. The L3 data specialist treats the whole data-delivery lifecycle as a system: exploratory analysis that establishes ground truth before any design, specifications that name the source-to-target mapping and the metric definition exactly once, schemas and contracts that hold across organisational boundaries, ingestion and transformation that fail loudly rather than silently, orchestration that makes failure propagation visible, and lineage and governance that let a consuming team trace any number back to its source.

Every discipline in this theory block exists because something breaks when it is absent. Analysis breaks when the design is committed before the data is profiled. Specifications break when "revenue" ships as a metric name with no formula, grain, or owner. Schemas break when a breaking change deploys without a deprecation window. Ingestion breaks when a zero-row load is persisted as valid data. Transformations break when AI infers a plausible business rule that does not match the real one. Orchestration breaks when gold runs on stale silver and the dashboard serves wrong numbers. Reports break when the formula is reverse-engineered from a chart instead of derived from a spec. Data quality breaks when the checks test structure but not business meaning. Lineage breaks when the diagram is written once and never updated. This entire Deep Theory maps to the EPAM ADLC (Analytics Development Life Cycle) — the data-delivery lifecycle framework — and each discipline below is the L3 method of work for one of its phases.

> 📎 The disciplines in this section are organised against the EPAM ADLC phases and the EPAM playbook. See the Data module's Materials and Links (**700-DATA:Materials**, curriculum repo: `./modules/700-data/700-materials-links.md`) for both references.

You will build each of these from a small synthetic dataset that runs on any laptop, then re-run the same patterns against the module's reference case so the artefacts compose into a governed product.

---

#### Goal

Build a governed data product from scratch — a full bronze → silver → gold pipeline with a published ODCS contract, a six-dimension DQ suite, auto-generated lineage, and a schema-change runbook — by working through ten data-delivery disciplines in ADLC phase order. Each discipline produces a named artefact (EDA report, STTM, contract YAML, SCD2 dimension, DQ suite, lineage diagram, change runbook) that feeds directly into the kata series and the reference case.

---

#### Time

~180 min.

---

#### Audience

Data specialists: data engineers, analytics engineers, data analysts, ML engineers, data scientists, and BI developers.

---

#### Prerequisites

Working access to an AI tool (EPAM DIAL, or Claude / ChatGPT free tier) and a local data environment (DuckDB or equivalent — no cloud account required). SQL fluency and familiarity with at least one analytical workload. The katas teach these patterns on a small synthetic dataset, so no Databricks or cloud platform is needed to start. The agentic data terminology shared across the SDLC roles (covered in this module's Wide Theory and the **Fundamentals module**, curriculum repo: `./modules/020-fundamentals/020-index.md`) is helpful but not required — every concept used here is defined when first introduced.

---

#### Must Cover

> **A data product is governed when any consumer can trace any number back to its source, and a breaking change reaches them before it lands — not after. AI drafts every artefact below; the human still owns the business rule, the data classification, and the source-of-truth call.**

This Deep Theory is one data-delivery lifecycle taught as ten disciplines that follow the EPAM ADLC phase order, grouped into three depth layers. Each discipline exists because something breaks when it is absent, and each produces a named artefact the kata series and the reference case consume. Read the spine first, then read each layer as the ADLC phases it executes.

- **Intermediate — Learn & Plan** — data analysis and modeling (7.1), data product and report specification (7.2), and ingestion and acquisition (7.5): establish ground truth, name the source-to-target mapping and metric definitions once, and validate data at ingress.
- **Advanced — Plan, Validate, Build, Operate** — schema, naming, and contracts (7.4), transformation and engineering (7.6), scheduling and orchestration (7.7), and adoption and exploration (7.3): machine-readable contracts, verified SCD Type 2 transformations, failure-visible DAGs, and instrumented adoption.
- **Expert — Verify, Deploy, Operate** — report and conversational BI (7.8), data quality and validation (7.9), and lineage and governance (7.10): business-rule-encoded quality, traceable lineage, and a routed schema-change workflow.

Each discipline maps to a named ADLC phase, and EPAM maintains the shared templates referenced throughout.

#### Key Messages / Ideas

- **Ten disciplines, one lifecycle.** Each discipline is the L3 method of work for one EPAM ADLC phase, and each produces a named artefact — EDA report, STTM, ODCS contract, SCD2 dimension, DQ suite, lineage diagram, change runbook — that the next discipline, the kata series, and the reference case consume.
- **Every discipline is taught failure-first.** Each one exists because something specific breaks when it is absent — the design committed before the data is profiled, the metric shipped as a name with no formula, the breaking change deployed with no deprecation window. Name the failure and the discipline follows.
- **AI drafts; the human owns four irreducible calls.** The agent writes the SQL, the contract, the DAG, and the lineage; business-rule verification, data classification, the breaking-change approval, and the source-of-truth designation stay with a named human who signs off by name and date.
- **The three layers are a depth ladder, not a menu.** Intermediate establishes ground truth and the spec; Advanced turns one dataset into a contract-bound chain with consumers; Expert governs the live product, where the cost of a single error compounds across every report downstream.

#### Structure (Intermediate → Advanced → Expert)

Each layer opens with what is new at that level, then works through the ADLC phases that live there — preserving the prose, the diagrams, and the L2/L3 method-of-work pairs that define how the work changes as a team matures.

![The ten data-delivery disciplines grouped into three depth layers — Intermediate, Advanced, Expert — each mapped to its EPAM ADLC phases](diagrams/depth-ladder.svg)

On a real engagement these patterns apply to the course's designated data reference case — **Case C: Customer 360 on Databricks (Nordstar Materials)**, defined in full in the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). Once you have worked the deep katas, re-run them against Case C (or your own project data): the STTM, contract, SCD2 dimension, DQ rules, lineage, and change runbook you produce are exactly the artefacts Nordstar's governed Customer 360 product needs.

##### Intermediate — Analysis, specification, and ingestion

What is new at this level: you stop treating the dataset as a given and start establishing ground truth before any design commitment. The Intermediate layer covers the front of the ADLC — the Learn and Plan phases — where AI compresses exploratory analysis, drafts the source-to-target mapping and metric definitions, and generates ingestion connectors, while a human still decides which anomalies are quality issues and which business rules are real. These three disciplines (analysis and modeling, specification, ingestion) produce the artefacts every later layer consumes: the EDA report, the STTM, and a validating ingestion job. Each maps to a named ADLC phase, and EPAM maintains the shared templates referenced throughout.

> 📎 The Intermediate disciplines align to the Learn and Plan phases of the EPAM ADLC. See the Data module's Materials and Links (**700-DATA:Materials**, curriculum repo: `./modules/700-data/700-materials-links.md`).

---

**7.1 — Data Analysis and Modeling**

**EDA with AI.** Exploratory data analysis establishes the ground truth about a dataset before you commit to a design. With AI, the workflow compresses: paste a column profile, ask for statistical anomalies and data availability gaps. AI identifies patterns in null distributions, outlier clusters, and column cardinality faster than manual inspection. Human judgment is still required to decide which anomalies are data quality issues versus legitimate business events.

![Data modeling levels: conceptual → logical → physical](diagrams/data-modeling-levels.svg)

**Conceptual → logical → physical modeling.** Conceptual modeling names the business entities and their relationships without worrying about technology. Logical modeling adds attributes, data types, and cardinality. Physical modeling translates to the target platform's DDL — partition keys, clustering columns, storage formats. AI drafts logical and physical layers well from a conceptual description. Review the physical layer for platform-specific performance implications.

**Volume and growth estimation.** Every pipeline design decision depends on volume: batch size, partition strategy, storage tier, and cost. Estimate row counts for initial load, daily incremental load, and 12-month projected growth before choosing ingestion patterns. AI helps by drafting volume estimation templates; you fill in source system metrics.

> **L2 method of work:** Shared EDA prompt templates and volume estimation spreadsheet templates live in the team repo. Every EDA run produces a standard profiling report (nulls, cardinality, outlier distribution, type mismatches) using the team's AI prompt, ensuring output is comparable across projects. Modeling decisions reference a shared conceptual-to-physical modeling guide with platform-specific examples.
>
> **L3 method of work:** An agent ingests a column profile export (e.g., from ydata-profiling or DuckDB `SUMMARIZE`) and automatically generates the EDA report, identifies anomalies, flags potential DQ issues, drafts volume estimates, and proposes the logical schema — all as a structured Markdown artifact committed to the project repo. Data engineer reviews and signs off; no manual profiling work required.

---

**7.2 — Data Product and Report Specification**

![Data product specification: STTM table and KPI definition anatomy](diagrams/sttm-spec.svg)

**Source-to-Target Mapping (STTM).** The STTM is the formal specification of a transformation: for each target column, document the source column(s), transformation logic, business rules applied, and data type. An STTM is the contract between the data engineer who builds and the data analyst who consumes. AI drafts STTM tables from plain-language requirement descriptions in seconds. Human verification of business rule correctness is mandatory before implementation.

A worked STTM fragment for the returns-rate metric — the shape every target column gets a row in:

| Target column | Source column(s) | Transformation (SQL) | Business rule | Type / nullable |
|---|---|---|---|---|
| `order_date` | `transactions.order_date` | `TRY_STRPTIME(order_date, [...])::DATE` | calendar day of the order | DATE / not null |
| `returned_orders` | `transactions.status` | `COUNT(*) FILTER (WHERE status = 'returned')` | a return is `status = 'returned'`, not a negative amount | BIGINT / not null |
| `total_orders` | `transactions.status` | `COUNT(*) FILTER (WHERE status IN ('completed','returned'))` | denominator excludes `pending` | BIGINT / not null |
| `returns_rate_pct` | derived | `returned_orders / NULLIF(total_orders, 0) * 100` | rate is over settled orders only | DOUBLE / not null |

The value of the table is the **Business rule** column: it is where "net of returns" or "excludes pending" is written down once, before any SQL is generated, so the AI builds against the rule instead of guessing it.

**Metric and KPI specification.** Every metric requires: a plain-language definition, a precise formula (numerator, denominator, grain), the refresh cadence, the owner who can adjudicate disputes, and example calculations. "Revenue" is not a metric specification. "Net revenue: sum of completed order amounts net of returns, grouped by calendar week, updated daily by 6:00 UTC, owned by Finance" is a metric specification.

**Fact and dimension specification.** The metric's grain *is* the fact you are specifying — the event you count or sum (a completed order, a return). The dimensions a consumer filters and drills by — region, store, SKU, calendar week — are the conformed dimensions every metric shares. Name the fact grain and the conformed dimensions here, in the spec, so the gold star schema in **7.4 — Schema, Naming Standards, and Contracts** physically models exactly what the metric definitions assume, rather than a shape guessed at DDL time.

**Report content and wireframe specification.** Before a report is built, specify its content: the layout regions (header KPIs, trend section, detail table), the default filters applied on load, and the drill-down paths (which dimension a user clicks to expand — region → store → SKU). A wireframe — even a hand-sketch or a Markdown table of regions — turns a vague "build me a sales dashboard" into a buildable spec. AI drafts wireframe descriptions and filter/drill-down maps from a metric list; the consumer confirms the default view and the drill order before any chart is built.

**Access control specification.** Data products often contain fields with different sensitivity levels. Specify access tiers at column granularity: which roles see PII fields, which see aggregated summaries, which see raw transactional data. Row-level security requirements (a regional manager sees only their region) must be documented before schema design, not after.

**Compliance and regulatory constraints.** GDPR, CCPA, HIPAA, and sector-specific regulations impose data residency, retention, and processing constraints. Document applicable regulations in the data product spec before implementation. Retrofitting compliance is 5–10× more expensive than building it in.

> **L2 method of work:** A shared STTM template (Markdown table: source column → target column → transformation → business rule → type) and KPI specification template are in the team repo. Engineers paste business requirements into AI with the STTM template as context, and AI fills in the table. Human review of every business rule cell is a mandatory quality gate before merging to the Design artifact.
>
> **L3 method of work:** An agent reads a requirements document and auto-generates the complete STTM, KPI definitions with formula validation, access control matrix, and compliance flags (PII field detection) as a pull request. The data product owner's approval merges the spec into the project's design baseline. Any field marked PII triggers an automated notification to the data governance lead.

---

**7.5 — Ingestion and Acquisition**

**Ingestion patterns.** Batch ingestion runs on a schedule (hourly, daily) and pulls a bounded slice of data. Micro-batch ingestion runs every few minutes, reducing latency at the cost of infrastructure complexity. Streaming ingestion processes events as they arrive (Kafka, Kinesis), enabling sub-second freshness but requiring stateful processing. Choose the pattern based on the consumer's freshness requirement, not on technology preference.

![Ingestion patterns: Batch vs Micro-batch vs Streaming](diagrams/ingestion-patterns.svg)

**Validation at ingress.** Every ingestion job must validate before persisting: schema check (expected columns present, types match), volume check (row count within expected range — a zero-row load is usually a broken source, not valid data), and freshness check (max timestamp in the payload is within expected range). Failures go to a dead-letter location, not silently discarded.

**Error handling: retry, dead-letter, checkpoint/replay.** Transient errors (network timeout, rate limit) warrant retry with exponential backoff: wait 2^n seconds between attempts, cap at 3 retries. Permanent errors (schema mismatch, malformed record) warrant dead-letter: route the bad record to a quarantine location with the error reason attached. Checkpoint/replay means recording the last successfully processed offset so a restarted job resumes from that point rather than reprocessing from the beginning.

![Ingestion error handling: ingress validation gates the load; valid rows persist to bronze and write a checkpoint, permanent errors route to a dead-letter queue, transient errors retry with capped backoff](diagrams/ingestion-error-handling.svg)

**Data connector development patterns.** When building a custom connector: authenticate with service accounts, not personal credentials; parameterize source URL and credentials; implement pagination for large result sets; log byte counts and row counts for every extraction run.

> **L2 method of work:** The team maintains shared connector templates for each ingestion pattern (batch, micro-batch, streaming) with built-in retry/dead-letter/checkpoint logic. An engineer fills in a source parameter file and AI generates the connector code from the template. All connectors across all projects follow the same error-handling structure, so any engineer can debug any connector.
>
> **L3 method of work:** An agent reads a `source-spec.yaml` (source URL, auth method, schema, expected volume range, freshness SLA) and generates the complete connector — including retry logic, dead-letter routing, checkpoint implementation, and ingress validation — as a pull request. CI runs the connector against a synthetic test source before merge. Human review focuses on the business parameters (auth, volume thresholds), not the boilerplate code.

##### Advanced — Contracts, transformation, orchestration, and adoption

What is new at this level: the work stops being a single dataset and becomes a chain of datasets with consumers, contracts, and a delivery cadence. The Advanced layer covers the heart of the ADLC — Plan, Validate, Build, and Operate — where schemas become machine-readable contracts that hold across organisational boundaries, transformations encode business rules that AI must be verified against, orchestration makes failure propagation visible rather than silent, and adoption instrumentation closes the loop on whether anyone uses what shipped. AI drafts the contract YAML, the SCD2 SQL, and the DAG; a human verifies the business rule, owns the breaking-change call, and decides what counts as adoption. Each discipline maps to an ADLC phase, and EPAM provides the contract and orchestration templates these katas start from.

> 📎 The Advanced disciplines align to the Plan, Validate, Build, and Operate phases of the EPAM ADLC. See the Data module's Materials and Links (**700-DATA:Materials**, curriculum repo: `./modules/700-data/700-materials-links.md`).

---

**7.4 — Schema, Naming Standards, and Contracts**

![Schema, naming standards, and ODCS contracts](diagrams/schema-naming-contracts.svg)

**Physical schema design patterns.** Choose between star schema (fact table + dimension tables) for analytical workloads and wide flat tables for reporting convenience. Star schemas optimize for query flexibility; wide tables optimize for read performance on a known set of queries. For most OLAP workloads, start with a star schema and denormalize selectively based on query patterns. A worked shape for the gold layer: a `fact_sales` table at the grain of one row per order line, carrying the measures (`amount`, `quantity`) and the foreign keys `region_id`, `product_id`, `date_id`, joined to `dim_region`, `dim_product`, and `dim_date`. Partition the fact by `date_id` (or a derived `month` column) so a single-month query scans one partition, and cluster on the highest-cardinality filter column (`region_id`) so regional queries prune efficiently. This is the physical artefact 7.1's conceptual → logical → physical pass ends at — and the DDL the ODCS contract below then freezes.

![The gold star schema: a central fact_sales table joined to dim_region, dim_product, and dim_date, partitioned by date and clustered by region](diagrams/star-schema.svg)

**Naming conventions.** Enforce: `snake_case` for all identifiers, `_id` suffix for surrogate keys, `_at` suffix for timestamps, `_date` suffix for date columns, `is_` prefix for boolean columns, layer prefix for table names (`bronze_`, `silver_`, `gold_`). AI drafts consistent naming; enforce a linter (dbt's built-in checks or SQLFluff) to catch violations automatically.

**Schema versioning: additive vs. breaking changes.** An additive change adds a nullable column or a new table. A breaking change removes a column, renames a column, or changes a data type. Additive changes can deploy without consumer coordination. Breaking changes require a deprecation window (minimum two release cycles) and consumer notification. Use semantic versioning: `MAJOR.MINOR.PATCH` where MAJOR increments on breaking changes.

**Data contracts (ODCS YAML).** The Open Data Contract Standard (ODCS) specifies a machine-readable YAML format for data contracts. A contract declares `apiVersion` and `kind: DataContract`, then names the dataset, owner, quality expectations, SLA, and schema. Tools like the Data Contract CLI validate ODCS v3 against the contract on every pipeline run. AI drafts ODCS YAML from a specification document; human review verifies business rule accuracy.

A minimal ODCS v3 contract for the gold daily-sales table — the exemplar the schema-and-contracts kata produces against:

```yaml
apiVersion: v3.1.0
kind: DataContract
id: gold-daily-sales
name: Daily Sales by Category
version: 1.0.0
status: active
description:
  purpose: Daily completed-order revenue and order counts, by product category.
team:
  - username: a.ivanova
    role: Owner
servers:
  - server: gold
    type: duckdb
    path: gold/daily_sales_by_category.parquet
schema:
  - name: gold_daily_sales
    logicalType: object
    properties:
      - name: order_date
        logicalType: date
        physicalType: DATE
        required: true
      - name: product_category
        logicalType: string
        physicalType: VARCHAR
        required: true
      - name: total_revenue
        logicalType: number
        physicalType: DOUBLE
        required: true
    quality:
      - metric: duplicateValues
        type: library
        mustBe: 0
        arguments:
          properties: [order_date, product_category]
        description: one row per (order_date, product_category) — the grain
slaProperties:
  - property: latency
    value: 24
    unit: h
  - property: frequency
    value: 1
    unit: d
```

Read it as a promise, not documentation: `required: true` on the grain columns and the `duplicateValues` grain rule (`mustBe: 0` on the `(order_date, product_category)` combination) are what a consumer's pipeline can depend on, and what `datacontract lint` enforces on every run.

> **L2 method of work:** A SQLFluff configuration enforcing the team's naming conventions is checked into every project repo. AI generates schema DDL using the naming conventions by default (the conventions are included in every schema-generation prompt). Every data product ships with an ODCS YAML contract generated from its specification. The naming standard and ODCS template are in the team's shared prompt library.
>
> **L3 method of work:** Every PR containing schema changes is validated by CI: SQLFluff checks naming conventions, Data Contract CLI validates the ODCS YAML against the schema, and a breaking-change detector classifies the change and auto-notifies all downstream consumers listed in the lineage catalog. Breaking changes cannot be merged without a named approver from each affected consumer team.

---

**7.6 — Transformation and Engineering**

**Business logic implementation with AI assistance.** AI generates transformation SQL from natural-language rule descriptions at high speed. The failure mode is that AI infers a plausible-sounding rule that does not match the actual business rule. Every AI-generated transformation must be verified against 3–5 manually calculated examples before merging.

**Data cleaning patterns.** Null handling: decide per column whether nulls represent unknown (keep as null), zero (replace), or invalid (drop the row). Deduplication: define the deduplication key and the tiebreaker (usually latest timestamp or highest ID). Type casting: cast at the silver layer, never silently coerce in gold. Standardization: normalize free-text fields (country names, product categories) using a lookup table, not pattern matching.

**SCD Type 2 (slowly changing dimensions).** When a dimension attribute changes (a customer's region, a product's category), you have two choices: overwrite the current value (SCD Type 1, losing history) or add a new row with the new value and mark the old row as expired (SCD Type 2, preserving history). SCD Type 2 uses three columns: `valid_from DATE`, `valid_to DATE` (null for the current record), and `is_current BOOLEAN`. Every fact table join must join on both the dimension key and the time period to get the correct historical value.

![SCD Type 2: preserving dimension history with valid_from/valid_to/is_current](diagrams/scd-type2.svg)

**Idempotency.** An idempotent transformation produces the same result when run once or ten times. Implement idempotency by: deleting the target partition before inserting, using MERGE (upsert) semantics, or using a surrogate key that is deterministically derived from the source key. Test idempotency by running every transformation twice in a row and verifying row counts are identical.

The core of an SCD2 load — expire the changed current row, insert the new version, and guard the insert so a re-run is a no-op:

```sql
-- Run "as of" a change_date (here 2024-06-01).
-- 1. Expire the current row whose tracked attribute changed.
UPDATE dim_products AS d
SET    valid_to   = DATE '2024-06-01' - INTERVAL 1 DAY,   -- leap-year-safe day-before
       is_current = FALSE
FROM   staging_products AS s
WHERE  d.product_id = s.product_id
  AND  d.is_current
  AND  d.product_category <> s.product_category;          -- a tracked attribute changed

-- 2. Insert the new version only where no current row remains.
--    The NOT EXISTS guard makes the load idempotent on the NATURAL key:
--    a re-run finds a current row for every key and inserts nothing.
INSERT INTO dim_products
  (product_id, product_name, product_category, valid_from, valid_to, is_current)
SELECT s.product_id, s.product_name, s.product_category,
       DATE '2024-06-01', NULL, TRUE
FROM   staging_products AS s
WHERE  NOT EXISTS (
         SELECT 1 FROM dim_products d
         WHERE d.product_id = s.product_id AND d.is_current
       );
```

The guard keys on `product_id` (the natural key), never on the surrogate `product_key` — that is the single most common idempotency bug, and the reason running the load twice must leave the row count unchanged.

> **L2 method of work:** The team's transformation prompt library includes SCD Type 2, idempotent partition-delete-insert, and MERGE patterns for the team's target platform. When implementing any slowly changing dimension, engineers use the SCD2 prompt template rather than writing from scratch. Idempotency testing (run twice, compare row counts) is a required step in the PR checklist for every transformation.
>
> **L3 method of work:** An agent reads a transformation spec (source table, target table, business rules, SCD type) and generates the full SQL transformation with SCD2 logic and idempotent execution semantics. CI runs the transformation twice against a test dataset and fails the PR if row counts differ. Human review focuses on verifying the 3–5 manually calculated examples against AI-generated output — not writing the SQL.

---

**7.7 — Scheduling and Orchestration**

**Pipeline dependency graphs.** Every pipeline job has upstream dependencies (the datasets it reads) and downstream dependents (the jobs that read its output). Model these as a directed acyclic graph (DAG). A DAG makes failure propagation visible: if silver fails, gold should not run, and the dashboard should show a stale-data warning rather than serving wrong numbers.

![Pipeline DAG: dependency graph with failure propagation rule](diagrams/dag-orchestration.svg)

**Job chaining and scheduling.** Use a dedicated orchestrator (Airflow, Dagster, Prefect) rather than cron jobs. Orchestrators provide: dependency enforcement, failure alerting, retry logic, run history, and visual DAG inspection. Cron jobs provide none of these and create invisible failures.

**Failure recovery: checkpoint restart and partial reprocessing.** Design every job to restart from the last successful checkpoint. For batch jobs, the checkpoint is the last successfully processed partition. For streaming jobs, the checkpoint is the last committed offset. Partial reprocessing means rerunning only the failed partition, not the entire historical dataset.

**ETL health monitoring.** Track three runtime metrics per job: execution duration (alert when 50% above baseline), row count processed (alert on zero rows or 3× normal volume — both indicate problems), and error rate (alert above 0.1% dead-lettered rows). These three metrics catch most production pipeline failures before consumers notice.

> **L2 method of work:** The team's orchestration templates (Airflow DAG skeleton, Dagster op/job skeleton) include built-in health monitoring (duration, row count, error rate) and standardized failure alerting. AI generates DAG code from a dependency description using the template. All pipelines across all projects use the same alerting structure, so on-call engineers can diagnose any pipeline with the same runbook.
>
> **L3 method of work:** An agent reads a `pipeline-spec.yaml` (jobs, dependencies, expected row counts, SLA durations) and generates the complete orchestrator DAG with dependency enforcement, retry configuration, health monitoring, and alert routing — as a pull request. Pipeline health metrics are auto-published to the team dashboard on every run, and anomalies trigger a GitHub Issue with the failure context and runbook link automatically.

---

**7.3 — Adoption and Exploration**

![Adoption and exploration: continuous enhancement cycle](diagrams/adoption-exploration.svg)

**Usage statistics for data products.** A data product no one uses is waste. Instrument consumption: query counts per table, active users per dashboard, API call volume per endpoint. Define the product's success metrics explicitly first — target adoption rate, active-consumer count, and query volume against a baseline — then set a 90-day adoption threshold against them: if usage does not cross it, the product needs redesign or deprecation.

**Feedback loops from consumers.** Build a formal channel for data consumers to report quality issues, request new fields, and flag stale data. A GitHub Issues template or a Slack channel with a structured format works. Without a feedback channel, the data team learns about problems from angry Slack messages months after the issue started.

**Continuous exploration and enhancement.** Data products degrade as source systems evolve. Schedule quarterly reviews: run the full ADLC Learn phase on the existing product to check for schema drift, new null patterns, and changing business requirements. AI accelerates this cycle by re-profiling data and comparing against the original specification.

> **L2 method of work:** Usage dashboards are standard for every gold layer product — deployed as part of the data product checklist, not added later. A consumer feedback GitHub Issues template is linked from every data product's README. Quarterly review prompts (re-run EDA, compare to original spec) are in the team's shared prompt library, so any engineer can execute a review consistently.
>
> **L3 method of work:** An agent runs weekly: queries usage metrics, identifies products below the 90-day adoption threshold, compares current column profiles against original specs to detect schema drift, and generates an enhancement proposal or deprecation recommendation as a GitHub Issue — requiring product owner approval to act. Feedback from consumer Issues is automatically summarized and routed to the owning engineer.

##### Expert — BI, quality, lineage and governance

What is new at this level: the product is live, business users act on it, and the cost of an error compounds across every report and decision downstream. The Expert layer covers the tail of the ADLC — Verify, Deploy, Operate — where reporting and conversational BI expose the data to non-technical users, data quality moves from structural checks to encoded business rules, and lineage and governance let any consumer trace a number to its source and let the team route a breaking change before it lands. AI drafts the DAX measure, the DQ rule, and the lineage diagram; a human owns the metric definition sign-off, the data classification, and the source-of-truth call when systems disagree. Each discipline maps to an ADLC phase, and EPAM maintains the governance and catalog standards these katas produce against.

> 📎 The Expert disciplines align to the Verify, Deploy, Operate phases of the EPAM ADLC. See the Data module's Materials and Links (**700-DATA:Materials**, curriculum repo: `./modules/700-data/700-materials-links.md`).

---

**7.8 — Report and Conversational BI**

![Report and conversational BI development lifecycle](diagrams/report-bi-lifecycle.svg)

**Report development lifecycle.** The sequence: requirement → metric specification → data model → report prototype → stakeholder review → production deployment (publishing and sharing — granting consumer access, setting the refresh schedule, and announcing availability). The most common failure is skipping metric specification and building the report directly from raw data, then discovering in review that the formula is wrong. AI generates Streamlit, Power BI, and FastAPI scaffolding from a metric specification in minutes; the data engineer's job is to verify the formula translates correctly.

**Power BI report development.** Most enterprise BI delivery — including Case C's Nordstar Customer 360 — serves business users through Power BI rather than a Python dashboard. The build has four components. The **semantic model** sits on the gold tables: it defines the fact-to-dimension relationships and is where each metric lives exactly once. **Measures** express those metrics in **DAX** (Power BI's formula language) — `Net Revenue`, `Return Rate %`, `Top 5 by Volume` — so every visual that references a measure inherits the same definition and grain. **Visuals and page design** turn measures into charts and the report layout; **publishing and sharing** pushes the report to the Power BI Service, sets the dataset refresh schedule, and grants consumer access (often with row-level security mirroring the access controls from **7.2 — Data Product and Report Specification**). The most expensive mistake is writing a DAX measure that looks right but uses the wrong denominator — the same risk as any AI-drafted formula, caught the same way: spot-check the measure against 3–5 manually calculated rows before publishing.

**Conversational BI.** Natural language interfaces (DuckDB + LangChain, Tableau Pulse, Power BI Copilot) let non-technical users query structured data in plain English. The implementation requirement is clean, well-named gold tables — conversational BI cannot compensate for poorly named columns or missing documentation. Every gold table deployed for conversational BI access must have a column-level data dictionary.

**Visualization and metrics optimization.** A chart that misrepresents scale (truncated Y-axis, inconsistent time windows) causes worse decisions than no chart. Include axis labels, data freshness timestamps, and metric definitions inline on every dashboard. Test dashboards with the actual end user before deployment, not with the data team.

> **L2 method of work:** A shared report development checklist (requirement → metric spec → prototype → review → deploy) is used on every project. AI generates dashboard scaffolding — Streamlit code or Power BI DAX measures — from the team's metric specification template, so the formula is always derived from the spec, not reverse-engineered from the chart or visual. A shared DAX measure library and naming convention keep the semantic model consistent across reports. Column-level data dictionaries are generated by AI from STTM comments and are a mandatory artifact for all gold tables.
>
> **L3 method of work:** An agent reads the metric spec and generates the complete dashboard code (Streamlit) or the Power BI DAX measures and semantic-model relationship definitions, plus the column-level data dictionary and freshness monitor configuration — as a pull request. CI validates that every chart formula or measure matches the formula in the metric spec file. Stakeholder review is the only manual gate before production deployment.

---

**7.9 — Data Quality and Validation**

**DQ rule design across six dimensions.** Accuracy: does the value match reality? Completeness: are required fields populated? Consistency: do values agree across systems? Uniqueness: are there unexpected duplicates? Timeliness: is the data fresh enough? Validity: do values conform to the allowed domain (positive prices, valid country codes)? A seventh control that some frameworks list alongside these — security — is treated in this module as a governance concern: the data-classification and access-control work in **7.2 — Data Product and Report Specification** plus the human-owned data-classification decision, not as a structural DQ check.

![Six dimensions of data quality](diagrams/dq-six-dimensions.svg)

**E2E DQ implementation: rule → check → monitor → alert.** Write the DQ rule as a business statement ("every completed order must have a non-null, positive amount"). Translate to a SQL or Python assertion. Run the assertion on every pipeline run. Route failures to a monitoring dashboard and create an auto-ticket with: the rule that fired, the expected value, the actual value, the affected row count, and the blast radius (which downstream consumers are affected). Auto-ticketing closes the loop between detection and remediation.

![End-to-end data-quality loop: a business rule becomes a check that runs every load, routes failures to a monitor, and auto-files a ticket carrying the rule, expected vs actual, row count, and blast radius](diagrams/dq-e2e-flow.svg)

**RCA for DQ failures.** The three most common root causes, in frequency order: (1) source system changed without notifying the data team (schema drift), (2) business rule changed but the pipeline was not updated, (3) volume spike or drop at source (a batch job ran twice, or not at all). Build a DQ investigation runbook that checks these three causes in order before escalating.

> **L2 method of work:** The team maintains a DQ rule library organized by dimension (accuracy, completeness, consistency, uniqueness, timeliness, validity) for each platform. When a new data product ships, engineers use AI with the DQ prompt template to generate checks for all six dimensions from the column profile. All projects use the same monitoring dashboard template and the same auto-ticketing format, so any engineer can read any project's DQ alerts.
>
> **L3 method of work:** An agent reads the data product spec and column profiles, generates DQ rules across all six dimensions, and deploys them as code into the DQ framework — no human writes the rules. When a DQ check fails in production, an agent auto-creates a GitHub Issue with the failure details, blast radius (from the lineage catalog), and a pre-filled RCA template. The owning engineer fills in the RCA and closes the issue; no manual alert-to-ticket work required.

---

**7.10 — Lineage and Governance**

![Lineage and governance: impact analysis and schema change workflow](diagrams/lineage-governance.svg)

**Upstream/downstream impact analysis.** Before changing any dataset, map: which upstream sources feed it, and which downstream consumers read it. A column rename in silver can break a gold aggregation and a dashboard that reads gold. Full impact analysis takes 10 minutes with a lineage tool; it takes days of production incidents without one.

**Schema evolution and change management.** Changes arrive from two directions: upstream source-system changes you detect, and incoming change requests from consumers (a DDO change raised in the requirements process — see the **Product Management & BA module**, curriculum repo: `./modules/200-pm-ba/200-index.md`) that obligate a schema or logic update. Either way, run the same workflow: (1) identify all consumers from lineage, (2) classify the change as additive or breaking, (3) for breaking changes, create a deprecation branch, notify all consumers with a migration guide and a deadline, (4) deploy the new version alongside the old, (5) retire the old version after the deadline.

**Metadata publishing: data catalog and end-user documentation.** Every gold table must have catalog metadata: owner, description, column definitions, data classification, refresh cadence, and SLA. Every gold table accessible to business users must have a 1-page end-user document in plain language. AI drafts both from code comments and STTM; the data product owner reviews for accuracy before publishing.

**Metadata marketing and usage tracking.** Cataloguing a product is not the same as anyone finding it. Once a product is published, market it: announce it in the catalog's discovery feed, post to the consuming teams' channels, and link it from related products so it surfaces during search. Then track whether the marketing worked — catalog page views and search-to-query conversion close the loop with the usage statistics from **7.3 — Adoption and Exploration**. A product with rich metadata and zero discovery traffic is a marketing failure, not a quality one.

> **L2 method of work:** Lineage documentation (Mermaid diagrams committed to the repo) and catalog metadata YAML are mandatory artifacts for every gold table — on the PR checklist, not optional. AI generates the Mermaid lineage diagram from the pipeline code and the catalog YAML from the STTM, reducing documentation time to under 15 minutes per product. End-user documentation is drafted by AI from the metric spec and reviewed by the product owner.
>
> **L3 method of work:** Lineage is auto-extracted from pipeline code by a CI agent on every merge and published to the data catalog automatically — no human writes lineage diagrams. When a breaking schema change is detected, an agent generates the impact analysis (affected consumers, severity), drafts migration guides, and creates consumer notification PRs automatically. The data product owner approves the notifications; the agent handles the routing and tracking.

---

#### Anti-Patterns at Depth

These are the failure modes that appear consistently on real engagements once teams start integrating AI into data work. Each pattern is distinct from generic bad practice — it is specifically enabled or amplified by AI assistance. Name them when you see them; the cost column is what you are avoiding. The EPAM ADLC's human-gate checkpoints exist to catch exactly these patterns before they ship.

![The cost of the deep anti-patterns: under-reported revenue, inflated churn, RCA time, production-failure multiplier, and prompt rework](diagrams/antipattern-cost-panel.svg)

---

**1. Accepting AI SQL without verification against business rules.**

*Wrongdoing:* AI generates syntactically correct SQL. It compiles, runs, and returns rows. The engineer reviews it for correctness — structure, joins, filters — and merges it because it looks right. But the business rule it implements is subtly wrong: revenue is net of returns, but the AI did not know that; `order_status = 'completed'` does not exclude chargebacks, but the AI was not told. The metric goes live and stays wrong for months before a finance review catches it.

*Cost:* in the Nordstar retail case, a similar error in a weekly sales metric ran for 11 weeks before a merchant noticed it against their own records — the delta was €400k in under-reported revenue.

*Done right:* the engineer has a short verification checklist for AI-generated SQL: identify the 3–5 business rules the query must implement, trace one real row through the transformation manually, compare the result to what the AI produced, and get sign-off from the named business stakeholder before merging. The checklist is committed to the PR alongside the SQL. Code review includes the business rule sign-off, not only a check of the code structure.

---

**2. Using AI to mask missing domain knowledge.**

*Wrongdoing:* The engineer does not fully understand the source schema — the difference between `invoice_date` and `shipment_date`, or what `rev_type_cd = 'ADJ'` means in context. Instead of escalating or studying the data dictionary, they prompt their way through: "given this schema, write a query that gets monthly revenue by region." The AI fills the gaps plausibly, using column names and patterns it recognizes from similar schemas. Nobody catches the error because the engineer did not know enough to review it critically.

*Cost:* the pipeline ships, passes tests, and produces numbers that look reasonable until a domain expert audits it — typically at project end or post-go-live.

*Done right:* when an engineer does not fully understand a column's business semantics, they schedule 30 minutes with the source-system owner or domain expert before drafting. The data dictionary entry for that column is updated with the clarification. The review step explicitly asks "can you explain every column your query touches and its business meaning?" — if the answer is no, the PR is blocked until the engineer can.

---

**3. Skipping the three manual verification examples.**

*Wrongdoing:* The Transformation and Engineering discipline (7.6) requires 3–5 manually calculated examples for every complex transformation — you pick real rows, trace the expected output by hand, and compare to what the pipeline produces. Under sprint pressure, this step gets cut. The reasoning: "the AI wrote it and it looks right, and we do not have time." AI-generated transformations then ship with wrong denominators (average basket size divided by orders instead of by customers), wrong join keys (transaction ID instead of customer ID), or wrong grain (daily when the report expects weekly).

*Cost:* a grain error in a retail cohort analysis in the Nordstar case produced a churn rate three times the actual figure — the error drove two weeks of incorrect escalation to the client's senior leadership.

*Done right:* every complex transformation PR includes a `verification-examples.md` file with 3–5 rows picked from real data (anonymized if needed), the expected output calculated manually, and the actual output from the pipeline. The examples are part of the PR checklist — the PR cannot be merged without them. Three rows catches most formula errors; five rows catches grain and edge-case errors.

---

**4. Treating AI-generated DQ rules as sufficient.**

*Wrongdoing:* The team uses an AI agent to generate data quality checks from a column profile — null rates, distinct values, range bounds. The agent produces checks that test for structural issues: nulls, duplicates, out-of-range values. The team ships them. Weeks later, a completed order appears in the gold layer with `order_amount = 0.00` — technically valid by every structural check, commercially wrong. A cancelled subscription with `status = 'active'` passes all checks.

*Cost:* DQ rules that only enforce structure create false confidence. Business-rule violations — a zero-amount completed order, a refunded transaction with no reversal entry, an active customer who has not logged in for 14 months — are invisible to AI unless you explicitly encode the rule.

*Done right:* after the agent generates structural DQ checks from the column profile, the data engineer walks through the business rules for the entity with the domain owner and writes a second pass of rules that encode business logic explicitly: zero-amount completed orders, cancelled subscriptions with active status, returns without reversal entries. The structural layer and the business-rule layer are maintained as separate, independently testable rule sets.

---

**5. Prompt-shopping instead of Promptframe discipline.**

*Wrongdoing:* An engineer needs a dbt transformation. They write 15 variations of the prompt, pick the output that "looks right," do not document what worked. Next sprint, a different engineer needs a similar transformation. They start from scratch, get worse output, cycle through 20 variations. The team accumulates invisible technical debt in their prompt practices: no shared starting point, no versioning, no knowledge transfer.

*Cost:* across a 12-sprint project, this pattern typically adds 2–3 hours per sprint in prompt rework — 24–36 hours total — and produces inconsistent transformation quality that QA catches late.

*Done right:* on sprint one, the team creates a shared prompt library (one folder per use case: discovery, SQL generation, DQ, documentation) and commits the first set of Promptframes. Any prompt that produces a production artifact — a query, a DQ rule, a data contract — is committed to the library as a Promptframe before the sprint ends. The next engineer starts from the library. The library is versioned in the repo and referenced in onboarding; personal prompt notes do not exist in the team workflow.

---

**6. Lineage as documentation, not as an enforced system.**

*Wrongdoing:* The team writes Mermaid lineage diagrams in a README at project start — a thorough, accurate map of source tables to bronze to silver to gold to consumers. Nobody updates them as the pipeline evolves. A new silver table gets added in week 8. An upstream join key changes in week 12. Six months later a schema change breaks three downstream consumers and nobody can trace the dependency quickly — the lineage diagram is months out of date.

*Cost:* in environments without enforced lineage, breaking-change root-cause analysis typically takes 2–4 hours per incident; with current lineage, 15 minutes.

*Done right:* lineage is auto-generated from pipeline code on every CI run using dbt's built-in graph, Apache Atlas, or a similar tool — never maintained manually. Adding a new table requires updating the dependency declaration in the pipeline code, which the CI tool automatically reflects in the lineage graph. Every gold table has a list of known consumers in the lineage catalog, and that list is what the breaking-change detector uses to route notifications.

---

**7. Generating synthetic test data that mirrors the happy path.**

*Wrongdoing:* The AI generates test data that is clean, well-formed, and covers expected scenarios: orders with valid amounts, customers with valid email addresses, timestamps in ISO format. Real production data has nulls in columns the schema marks as NOT NULL (the source system has a bug), multi-byte characters in varchar fields, timestamps split across three timezones with no timezone flag, and transaction IDs that are numeric in one source and alphanumeric in another. The pipeline passes every test and fails at first production load.

*Cost:* production failures caught at go-live cost 3–5× more to fix than failures caught in testing, due to client visibility, rollback complexity, and the need to reprocess historical data.

*Done right:* every PR that introduces a new transformation includes two test fixture sets: one AI-generated dataset covering happy-path scenarios, and one extracted from a real production sample (anonymized). The production sample is specifically chosen to include known anomalies: the null in a NOT NULL column, the multi-byte character in the varchar field, the duplicate transaction ID. The PR checklist requires both fixture sets before merge.

---

**8. Treating AI tooling cost as zero.**

*Wrongdoing:* The team uses AI agents extensively across the project — SQL generation, DQ rule drafting, pipeline debugging, lineage documentation, test data synthesis. Individual engineers make 50–100 API calls per day. Nobody tracks usage. At project end, the AI tooling cost is reconciled and exceeds the budget for two additional data engineers for the month. The client pushes back on cost justification. Nobody has data to defend the value.

*Cost:* untracked AI costs are increasingly a contract risk item. Some clients treat unbudgeted AI usage as a scope change.

*Done right:* AI tooling cost is tracked the same way compute cost is tracked: by project, by sprint, in the team's project management tool. The project budget includes an AI tooling line item estimated at project kickoff. At project end, the team can produce a cost-vs-value analysis: hours saved in SQL drafting, DQ rule generation, and documentation offset against API spend. That analysis is the defence in any client cost-justification conversation.

---

**9. Using AI to decide which system is the source of truth.**

*Wrongdoing:* Two source systems disagree on revenue figures — the CRM shows €2.1M for Q3, the ERP shows €1.9M. The engineer asks an AI which system is authoritative. The AI analyzes data patterns, identifies which system updates more frequently, and designates the CRM as the source of truth. The designation is based on data characteristics, not organizational authority. The ERP is the legally authoritative system for the client's revenue recognition process. The wrong system is designated, causing metric discrepancies across the organization for a quarter — including in a regulatory filing.

*Cost:* source-of-truth errors compound. Every downstream metric, every report, every API that reads from the wrong source is wrong.

*Done right:* source-of-truth designation is a human-owned decision (see the Human-Owned Decisions section below). When two systems disagree, the data engineer surfaces the discrepancy — with AI's help in quantifying the delta and identifying which system updates more frequently — and escalates to the named business domain owner for the call. The designation is documented in the data product spec with the owner's name, the date, and the basis for the decision. AI provides evidence; a named human decides.

---

**10. Deploying conversational BI on undocumented gold tables.**

*Wrongdoing:* The team connects Power BI Copilot, a text-to-SQL layer, or a custom NL-to-query agent to the gold layer. The gold tables have cryptic column names from the original source system: `amt_net_rev_adj_wk`, `cust_seg_cd_l2`, `inv_dt_lcl`. No data dictionary. No column descriptions. The AI interprets column names based on its training data and produces answers: it treats `amt_net_rev_adj_wk` as weekly net revenue adjusted, which is close but wrong — it is weekly adjusted net revenue in local currency, not reporting currency. Business users get plausible-looking wrong answers, trust them, and make pricing decisions on them.

*Cost:* this failure mode is particularly expensive because it is invisible — users do not know the answer is wrong.

*Done right:* before any natural-language query layer is connected to a gold table, every column has a human-written description in the table's data dictionary: plain English, including what the column is NOT ("`amt_net_rev_adj_wk` is weekly net revenue in local currency, adjusted for returns — not in reporting currency, not cumulative"). The data dictionary is generated by AI from STTM comments and reviewed by the domain owner before publication. Connecting conversational BI to a table without a reviewed data dictionary is a deployment gate failure.

> **L2 method of work:** The team maintains a shared anti-pattern checklist in the project repo — one line per anti-pattern with a "how we catch it" column. The checklist is reviewed in sprint retrospectives and referenced in code review guidelines. Every AI-generated SQL goes through a named reviewer's sign-off before merge; DQ rules are reviewed against a written business-rule reference. Prompt usage is logged and cost is tracked weekly.
>
> **L3 method of work:** Automated gates enforce the high-frequency patterns: a CI check validates that every AI-generated SQL transformation has at least one manual verification example committed alongside it; a lineage agent auto-regenerates the lineage graph on every merge and opens a PR if a new table has no documented downstream consumers; a cost-tracking agent reports AI API spend per project weekly. The anti-patterns that require human judgment — source-of-truth designation, domain-knowledge gaps, business-rule DQ — are enforced through the human-owned decision register (see the Human-Owned Decisions section below), not through automation.

---

#### Human-Owned Decisions (non-negotiable)

These decisions require human judgment, organizational authority, or legal accountability. AI assists with drafting options; a named human signs off. The EPAM ADLC builds a human gate into each of these decision points so accountability does not dissolve into "the AI decided."

![Human-owned decisions table: who owns each and why AI cannot decide](diagrams/human-owned-decisions.svg)

| Decision | Who owns it | Why AI cannot decide |
|---|---|---|
| Data classification (PII, sensitive, regulated) | Data governance lead + legal | Legal liability and compliance obligations |
| Retention decisions | Legal + data owner | Regulatory requirements vary by jurisdiction and data type |
| Schema commitments and breaking-change approvals | Data product owner | Downstream impact spans organizational boundaries |
| Source-of-truth designation | Business domain owner | Requires organizational authority when systems disagree |
| Access control decisions | Data owner + security | HR and legal implications |
| Metric definition sign-off | Business stakeholder | "Revenue" means different things in different business units |

The pattern: AI drafts the proposal, human reviews and edits, named human signs off with their name and date in the artifact. This creates an audit trail and ensures accountability does not dissolve into "the AI decided."

> **L2 method of work:** Every human-owned decision category has a shared decision template in the team repo. Engineers use AI to draft the decision proposal (e.g., proposed data classification for each column, proposed retention period with regulatory justification). The decision template includes a "Decision" field, "Rationale" field, and "Owner sign-off" field. All decisions are tracked in a project decisions register, reviewed in sprint retrospectives.
>
> **L3 method of work:** Agents draft decision proposals for each category automatically when a new data product spec is created: proposed PII classification (from column names and descriptions), proposed retention periods (from data type and regulatory flags), proposed access control matrix (from business roles in the spec). Each proposal is a GitHub Issue assigned to the named decision owner. The owner's issue comment is the official sign-off, creating an auditable trail in the repository. AI generates; humans gate every decision.

---

#### Real Delivery Examples to Reference

These reference points are drawn from the module's data reference case — **Case C: Customer 360 on Databricks (Nordstar Materials)** — and the named artefacts the kata series produces. Use them when explaining the deep-theory disciplines to colleagues or when planning your own engagement. Each maps to the EPAM ADLC phase that owns the work.

- **The STTM as the build-to-consume contract.** The Nordstar Customer 360 product begins with a source-to-target mapping that names, for each gold column, its source columns, transformation logic, business rule, and type. This is the artefact you produce in the data product specification kata (the STTM kata in the Deep series) and the one that catches the "net of returns" business-rule gap before any SQL is written. ADLC phase: Plan.

- **The ODCS data contract that holds across teams.** The governed Customer 360 product ships with an Open Data Contract Standard YAML naming the dataset, owner, quality expectations, SLA, and schema, validated by the Data Contract CLI on every run. You author this in the schema-and-contracts kata; it is what lets a breaking-change detector classify a change and route notification to named consumers. ADLC phase: Plan / Operate.

- **The lineage diagram that turns a 4-hour RCA into 15 minutes.** Nordstar's product carries an auto-generated lineage map from source through bronze/silver/gold to each consuming dashboard. You build this in the lineage-and-governance kata; it is the artefact the schema-change runbook reads from to find affected consumers. ADLC phase: Operate + Observe.

- **The schema-change runbook for incoming and detected changes.** When a consumer raises a change request or an upstream source drifts, the same five-step workflow runs: identify consumers from lineage, classify additive vs breaking, open a deprecation branch for breaking changes, deploy new alongside old, retire the old version after the deadline. You produce this runbook in the lineage-and-governance kata, and it is the change-management artefact that carries forward into the downstream module. ADLC phase: Operate + Observe.

---

#### Key Messages / Ideas

- **Profile before you design.** Exploratory analysis establishes ground truth; a design committed before the data is profiled inherits every anomaly the engineer never saw. AI compresses profiling, but the call on "quality issue versus legitimate business event" stays human.

- **A metric is a formula, a grain, a cadence, and an owner — not a name.** "Revenue" is not a specification. The STTM and the metric spec are where each definition lives exactly once, and every downstream report, DAX measure, and conversational-BI answer inherits whatever you wrote there.

- **A data contract holds across organisational boundaries; a schema only describes one table.** An ODCS YAML validated on every run turns a breaking change from a silent surprise into a classified, routed notification. The breaking-change call itself is human-owned.

- **Ingestion and transformation must fail loudly.** A zero-row load is a broken source, not valid data; an idempotent transformation produces the same result on the first and tenth run. Validation at ingress and idempotency testing are what keep a pipeline from persisting wrong data silently.

- **Verify AI SQL against business rules, not against the compiler.** Syntactically correct SQL that implements the wrong rule is the dominant data failure mode AI amplifies. Three to five manually traced rows catch most formula errors; five catch grain errors.

- **Structural DQ checks create false confidence on their own.** A zero-amount completed order passes every null-and-range check. The six dimensions cover structure; a second pass with the domain owner encodes the business rules that AI cannot infer.

- **Lineage is an enforced system, not a diagram.** A README map written once and never updated is a liability the day a schema change needs root-cause analysis. Auto-generate lineage from pipeline code on every run, and let the change runbook read from it.

- **Adoption and discovery are part of the product, not after it.** A data product nobody uses is waste; a well-built product nobody can find is a marketing failure, not a quality one. Instrument consumption against a 90-day threshold and market the catalog entry.

---

#### Outcomes

At the end of the Deep Theory section, you can do the following:

1. **Generate** an EDA report and a conceptual → logical → physical model from a raw dataset, flagging anomalies and volume projections before any design commitment. *(7.1)*

2. **Write** a source-to-target mapping and a complete metric specification — formula, grain, cadence, owner, access tiers, and compliance flags — that another role can build and consume from. *(7.2)*

3. **Build** an ingestion job with ingress validation, retry, dead-letter, and checkpoint/replay, choosing the batch/micro-batch/streaming pattern from the consumer's freshness requirement. *(7.5)*

4. **Author** an ODCS data contract and a versioned schema with naming-convention enforcement, classifying any change as additive or breaking. *(7.4)*

5. **Implement** a verified SCD Type 2 transformation with idempotent execution semantics, checked against 3–5 manually calculated examples. *(7.6)*

6. **Compose** an orchestrated DAG with dependency enforcement, failure propagation, and the three runtime health metrics that catch most production failures. *(7.7)*

7. **Instrument** a data product for adoption against a 90-day threshold and stand up a consumer feedback loop and quarterly re-profiling cycle. *(7.3)*

8. **Build** a report or conversational-BI layer from a metric spec, with DAX measures or dashboard scaffolding whose formula is derived from the spec and spot-checked against real rows. *(7.8)*

9. **Deploy** a six-dimension DQ suite that encodes business rules as a separate, independently testable layer, with rule → check → monitor → alert and a blast-radius RCA runbook. *(7.9)*

10. **Produce** an auto-generated lineage diagram and a schema-change runbook that identifies affected consumers and routes a breaking change through a deprecation window. *(7.10)*

![Deep Theory recap: the governed-data-product mental model and the eight specialist key messages](diagrams/deep-recap-card.svg)
