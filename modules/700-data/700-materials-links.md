## 2 — Materials and Links

### Required Materials

**Module artefacts (in this directory):**

- **Theory and summary diagrams** (`diagrams/`) — 32 SVG diagrams embedded in the Wide and Deep Theory and their summaries. They render in GitHub, VS Code, and any Markdown viewer:
  - `diagrams/adlc-data-phases.svg` — the EPAM ADLC data-delivery phases.
  - `diagrams/pipeline-overview.svg` — the bronze/silver/gold pipeline shape.
  - `diagrams/sttm-spec.svg` — the source-to-target mapping (STTM) spec.
  - `diagrams/data-modeling-levels.svg` — conceptual, logical, and physical modeling levels.
  - `diagrams/schema-naming-contracts.svg` — schema, naming standard, and ODCS contract.
  - `diagrams/ingestion-patterns.svg` — batch, incremental, and streaming ingestion.
  - `diagrams/scd-type2.svg` — the SCD2 slowly-changing-dimension pattern.
  - `diagrams/dq-six-dimensions.svg` — the six data-quality dimensions.
  - `diagrams/dag-orchestration.svg` — DAG-based orchestration.
  - `diagrams/lineage-governance.svg` — lineage and governance flow.
  - `diagrams/data-product-components.svg` — the data-product anatomy.
  - `diagrams/report-bi-lifecycle.svg` — the report and BI lifecycle.
  - `diagrams/ai-human-split.svg` — what AI drafts versus what a human decides.
  - `diagrams/human-owned-decisions.svg` — the human-owned-decisions accountability map.
  - `diagrams/collaboration-model.svg` — the data-team collaboration model.
  - `diagrams/adoption-exploration.svg` — the AI-adoption exploration curve.
  - `diagrams/data-factory-analogy.svg` — the data-factory analogy.
  - `diagrams/l2-l3-operating-modes.svg` — the L2-to-L3 operating-mode comparison.
  - `diagrams/data-platform-landscape.svg` — the organisational data-platform landscape.
  - `diagrams/pipeline-vs-product.svg` — pipeline thinking versus data-product thinking.
  - `diagrams/wide-antipatterns.svg` — the Wide-path anti-patterns.
  - `diagrams/wide-recap-card.svg` — the Wide Theory recap.
  - `diagrams/depth-ladder.svg` — the ten disciplines across three depth layers.
  - `diagrams/ingestion-error-handling.svg` — ingress validation, retry, checkpoint, and dead-letter flow.
  - `diagrams/star-schema.svg` — the gold-layer star schema.
  - `diagrams/dq-e2e-flow.svg` — the rule-to-alert data-quality flow.
  - `diagrams/antipattern-cost-panel.svg` — the cost panel for Deep anti-patterns.
  - `diagrams/deep-recap-card.svg` — the Deep Theory recap.
  - `diagrams/wide-summary-instinct-vs-evidence.svg` — instinct versus evidence in the Wide summary.
  - `diagrams/wide-summary-medallion-flow.svg` — the medallion flow in the Wide summary.
  - `diagrams/deep-summary-drafts-vs-product.svg` — AI drafts versus a governed product in the Deep summary.
  - `diagrams/deep-summary-depth-ladder.svg` — the depth ladder in the Deep summary.
- **Runnable notebook** (`notebooks/700-wide-katas.ipynb`) — a Jupyter / Google Colab notebook that runs every Wide kata (K 7.W.1 through K 7.W.7) end to end on a laptop. Open it in Colab or any local Jupyter and work the cells in order.
- **Wide Theory** (**700-DATA:Wide:Theory**, curriculum repo: `./modules/700-data/700-wide-theory.md`) — 45 minutes, for every learner: the data-delivery lifecycle, the STTM and KPI definitions, schema and contract basics, ingestion and quality, lineage, and the AI / human split.
- **Deep Theory** (**700-DATA:Deep:Theory**, curriculum repo: `./modules/700-data/700-deep-theory.md`) — 180 minutes, for data specialists: physical modeling, ODCS contracts, validation at ingress with retry and dead-letter handling, SCD2 idempotency, end-to-end DQ across bronze/silver/gold, lineage and cataloguing, and the human-owned decisions a data team keeps.

### Internal Knowledge

The three sourceable EPAM anchors this module relies on. Every theory section and every kata in this module attributes to at least one of them.

- **[EPAM ADLC (Analytics Development Life Cycle)](https://technology.epam.com/artifacts/1062?breadcrumbs=%5B%7B%22id%22%3A%221%22%2C%22label%22%3A%22Artifacts%22%2C%22value%22%3A%22%2Fartifacts%3Fpage%3D1%26sortBy%3DArtifactName%26sortOrder%3Dascending%26onlyMine%3D0%26search%3Dadlc%22%7D%2C%7B%22id%22%3A%22EPAM%E2%80%99s%20Analytics%20Development%20Lifecycle%20(ADLC)%20Framework%22%2C%22label%22%3A%22EPAM%E2%80%99s%20Analytics%20Development%20Lifecycle%20(ADLC)%20Framework%22%2C%22value%22%3A%22%22%7D%5D)** — the data-delivery lifecycle framework this module follows: business question first, then contracts, transformation, quality gates, lineage, and serving. The phase diagram is `diagrams/adlc-data-phases.svg`, and each kata names the ADLC phase it sits in. Access the framework reference through your EPAM practice channel.
- **EPAM** — the internal knowledge base for lakehouse patterns, governance standards, and data-product delivery. Request access through your practice lead.
- **[DIAL](https://chat.lab.epam.com)** — the EPAM-owned general-AI gateway used as the first AI option in every kata in this module (SQL generation, YAML and contract drafting, schema design, and documentation). Confirm allow-list status against the EPAM data-class matrix before pasting any non-public material.

### External References (Optional)

Pick depth, not breadth. Read at least one per cluster relevant to your work. No raw URLs — every reference is a named link.

**Transformation frameworks**
- [dbt (data build tool)](https://www.getdbt.com) — SQL-first transformation with testing, docs, and lineage; install with `pip install dbt-core dbt-duckdb`, and see the [dbt + DuckDB quickstart](https://docs.getdbt.com/guides/duckdb).
- [SQLMesh](https://sqlmesh.com) — SQL transformation with state management and semantic understanding; install with `pip install sqlmesh`.
- [Polars](https://pola.rs) — fast Python DataFrames for large datasets; install with `pip install polars`.

**Local analytical engine**
- [DuckDB](https://duckdb.org) — in-process analytical database, no server required; install with `pip install duckdb` and read the [DuckDB docs](https://duckdb.org/docs/stable/). Used throughout the Wide series.

**Data contracts**
- [Open Data Contract Standard (ODCS)](https://bitol-io.github.io/open-data-contract-standard/) — the industry-standard YAML data-contract specification (Bitol, LF AI & Data); current version is v3.x, keyed on `apiVersion` with `kind: DataContract`. Source repo at [open-data-contract-standard on GitHub](https://github.com/bitol-io/open-data-contract-standard). The older [datacontract.com](https://datacontract.com) *Data Contract Specification* is deprecated in favour of ODCS as of ODCS v3.1.0.
- [Data Contract CLI](https://github.com/datacontract/datacontract-cli) — validate, test, and export ODCS contracts; install with `pip install datacontract-cli` and lint with `datacontract lint contract.yaml`.

**Data quality**
- [Great Expectations](https://greatexpectations.io) — Python-native DQ framework with HTML reports; install with `pip install great-expectations`.
- [Soda](https://www.soda.io) — SQL-based DQ checks with the SodaCL DSL; install the DuckDB data-source package with `pip install soda-core-duckdb` (Soda Core v3; each data source ships its own package).
- [Pandera](https://pandera.readthedocs.io) — type-safe DataFrame validation for pandas and Polars; install with `pip install pandera`.

**Orchestration**
- [Apache Airflow](https://airflow.apache.org) — DAG-based workflow orchestration, the most widely used in enterprise; managed options include [Astronomer](https://www.astronomer.io) and [MWAA on AWS](https://aws.amazon.com/managed-workflows-for-apache-airflow/).
- [Dagster](https://dagster.io) — Python-native orchestration with software-defined assets and lineage; install with `pip install dagster dagster-webserver`.
- [Prefect](https://www.prefect.io) — Python-native orchestration with a managed cloud tier; install with `pip install prefect`.

**Lineage and data catalog**
- [OpenLineage](https://openlineage.io) — open standard for lineage metadata; integrates with Airflow, Spark, and dbt, and pairs with the Marquez backend.
- [DataHub](https://datahubproject.io) — open-source data catalog with lineage, search, and governance.
- [Apache Atlas](https://atlas.apache.org) — metadata management and data governance, common in Hadoop and Cloudera environments.
- [dbt docs](https://docs.getdbt.com) — auto-generated documentation and lineage from a dbt project; run `dbt docs generate && dbt docs serve`.

**Data platforms**
- [Snowflake](https://www.snowflake.com) — cloud data warehouse with separated storage and compute; 30-day / $400-credit trial.
- [Google BigQuery](https://cloud.google.com/bigquery) — serverless data warehouse on GCP; free tier of 10 GB storage and 1 TB queries per month.
- [Databricks](https://www.databricks.com) — unified lakehouse platform (Spark, Delta Lake, ML); the reference case for this module runs on it. The free [Databricks Free Edition](https://www.databricks.com/learn/free-edition) — which replaced Community Edition (retired January 2026) — runs on a serverless platform, so there is no cluster spin-up wait.

**Foundational reading (books)**
- *Data Mesh: Delivering Data-Driven Value at Scale* — Zhamak Dehghani (2022, O'Reilly). Introduces the data-product paradigm: domain ownership, data as a product, and federated governance. See the [publisher page](https://www.oreilly.com/library/view/data-mesh/9781492092384/).
- *The Data Warehouse Toolkit* — Ralph Kimball and Margy Ross (3rd ed., 2013, Wiley). The reference for dimensional modeling: star schema, SCD types, fact and dimension tables. See the [publisher page](https://www.wiley.com/en-us/The+Data+Warehouse+Toolkit%3A+The+Definitive+Guide+to+Dimensional+Modeling%2C+3rd+Edition-p-9781118530801).

### Reference Cases and task menu

Practice runs against real project material. **First choice is always your own current project / repo** — your own Customer 360, lakehouse, or analytics work is the highest-signal practice. Three standard cases exist (full detail in the course **Reference Cases** — Learn portal or curriculum repo: `./modules/001-reference-cases.md`):

- **Case A — Omnichannel Commerce Platform (Meridian Retail Group).** A customer-facing, multi-region commerce build. Used by other role modules; not the technical-data fit this module needs.
- **Case B — Cloud-to-Cloud Migration (Kepler Insurance).** A brownfield, compliance-heavy migration. Used by other role modules.
- **Case C — Customer 360 on Databricks (Nordstar Materials).** **This is the case used for the Data module.** Nordstar Materials builds a governed Customer 360 data product on Databricks across 38 countries, connecting direct sales, distributor feeds, e-commerce, logistics, and product master data. Case C is reserved for this module — it is the only case with the data-platform depth (Databricks lakehouse, medallion architecture, entity resolution, Unity Catalog governance) the katas exercise. Pick it and stay on it across every kata so your artefacts compound.

If you carry inputs forward, the Product Management & BA module supplies the business questions and KPI candidates this module turns into definitions, and the QA module supplies the quality expectations the DQ gates enforce. Downstream, your contracts, pipeline, and lineage feed the Infrastructure & Operations module and the assembly module.

When a kata says *"use a real, recurring task,"* pick from this menu — recurring work a data engineer, analytics engineer, ML engineer, or data scientist would own on Nordstar's Customer 360:

- **Define the Customer 360 STTM and the KPI / metric definitions** — translate a strategic commercial question (global account revenue, next-best-offer, churn signal) into a source-to-target mapping and unambiguous metric definitions the country teams agree on. (K 7.W.4, K 7.D.1.)
- **Design the physical schema, naming standard, and ODCS contract** — turn the STTM into a physical Customer 360 schema with a consistent naming standard and a machine-validated ODCS data contract for a priority source. (K 7.D.2.)
- **Build the distributor-feed ingestion with validation at ingress, retry / dead-letter, and checkpoints** — ingest distributor sell-through (EDI, CSV, portal export) with schema validation at the door, a retry and dead-letter path for bad records, and a restartable checkpoint. (K 7.W.2, K 7.D.3.)
- **Implement an SCD2 customer dimension with idempotency** — build a slowly-changing-dimension-type-2 customer dimension that records hierarchy and attribute history and produces the same result on a re-run. (K 7.D.4.)
- **Wire end-to-end DQ across bronze, silver, and gold with auto-ticketing** — place data-quality checks as pipeline gates across all three layers and route a failed gate to an auto-created ticket with the offending records attached. (K 7.W.5, K 7.D.5.)
- **Produce the lineage diagram, data-catalog entry, and a schema-change runbook** — generate the end-to-end lineage diagram, a catalog entry a regional analyst can self-serve from, and a runbook for safely evolving the schema. (K 7.D.6, K 7.D.7.)
