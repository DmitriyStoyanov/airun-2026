## Abbreviations — Module 700 (Data)

Quick reference for every abbreviation used in this module. Full entries for terms marked ↗ are in the course **Glossary** (Learn portal or curriculum repo: `./modules/000-glossary.md`).

---

| Abbreviation | Expansion | Notes |
|---|---|---|
| **ADLC** | Analytics Development Lifecycle | EPAM's eight-phase analytics and data delivery lifecycle: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe. Covers BI, ML, and GenAI workflows. Spine of this module's kata series and Final Kata. ↗ |
| **AI** | Artificial Intelligence | — |
| **BI** | Business Intelligence | The practice and tooling (dashboards, reports, semantic models) that turns gold-layer data into decisions. Power BI, Tableau, Looker are common BI platforms. |
| **CCPA** | California Consumer Privacy Act | US state privacy regulation governing collection and sale of personal information; relevant to PII handling in data pipelines. |
| **CI** | Continuous Integration | Automated build-and-test pipeline triggered on every commit. In data engineering, the CI gate runs DQ checks and contract validation on every schema change. |
| **CLI** | Command Line Interface | Terminal-based tool invocation. This module uses `dbt`, `datacontract`, and `duckdb` CLIs. |
| **CRM** | Customer Relationship Management | System of record for customer interactions and account data (e.g. Salesforce). A common source system in the Nordstar Customer 360 case. |
| **CSV** | Comma-Separated Values | Flat-file format. Used in distributor sell-through feeds and as the default export format in this module's katas. |
| **DAG** | Directed Acyclic Graph | A graph with directed edges and no cycles. Orchestration tools (Airflow, Dagster, Prefect) model pipeline dependencies as DAGs so execution order is deterministic. |
| **DAX** | Data Analysis Expressions | The formula language for Power BI semantic-model measures. ↗ |
| **DIAL** | — | EPAM's general-AI gateway at [chat.lab.epam.com](https://chat.lab.epam.com). The first AI tool option in every kata in this module. |
| **DQ** | Data Quality | The six-dimension quality framework (completeness, uniqueness, validity, consistency, timeliness, accuracy) applied as pipeline gates at bronze, silver, and gold layers. |
| **DSL** | Domain-Specific Language | A language designed for a narrow problem domain. SodaCL is the DQ DSL used in this module. |
| **EDA** | Exploratory Data Analysis | First-look profiling of a source dataset: null distribution, outlier clusters, cardinality, and anomalies — done before committing to schema design. |
| **EDI** | Electronic Data Interchange | Structured, machine-readable B2B file exchange standard (e.g. EDIFACT, X12). Used in the Nordstar case for distributor sell-through feeds. |
| **EPAM** | — | EPAM Systems, Inc. — the company that owns the ADLC, the data practice knowledge base, and the DIAL AI gateway referenced in this module. |
| **ERP** | Enterprise Resource Planning | Integrated business-process system (e.g. SAP, Oracle). A common source of financial and logistics data in enterprise data platforms. |
| **ETL** | Extract, Transform, Load | The classic data-integration pattern: extract from source, transform to target schema, load into destination. Contrasted with ELT (extract, load, transform — common in cloud warehouses). |
| **GCP** | Google Cloud Platform | Google's cloud platform; BigQuery is its serverless data warehouse. |
| **GDPR** | General Data Protection Regulation | EU regulation governing personal-data processing. Relevant to PII column classification and data-retention policies in pipelines. |
| **HIPAA** | Health Insurance Portability and Accountability Act | US regulation protecting health information. Relevant when source data contains medical records. |
| **KPI** | Key Performance Indicator | A named, agreed business metric with a formula, grain, refresh cadence, and owner — not a raw column. KPI definitions are a primary output of the STTM process. |
| **LLM** | Large Language Model | The AI model type that drafts SQL, YAML contracts, STTM rows, and documentation in this module. ↗ (see *Model* in course glossary) |
| **ML** | Machine Learning | Statistical modelling on data. In this module, ML appears as a consumer of clean gold-layer features and as an AI capability inside modern data platforms. |
| **MWAA** | Managed Workflows for Apache Airflow | AWS-managed Airflow service; one of three managed Airflow options listed in the orchestration section. |
| **ODCS** | Open Data Contract Standard | Machine-readable YAML data-contract specification (Bitol / LF AI & Data, current version v3.x). The contract format used in K 7.D.2. ↗ |
| **OLAP** | Online Analytical Processing | Query pattern optimised for aggregations and scans over large datasets — as opposed to OLTP (transactional row lookups). Cloud warehouses and DuckDB are OLAP engines. |
| **PII** | Personally Identifiable Information | Data fields that identify or can be linked to a specific individual (name, email, government ID, etc.). PII classification is a human-owned decision in this module — the agent surfaces candidates; a human confirms. |
| **PM** | Product Manager | The role that owns the business question and KPI sign-off. Here the PM/BA supplies the business questions this module turns into STTM definitions. ↗ (see *PROD/BA* in course glossary) |
| **PRD** | Product Requirements Document | The one-page document stating what a feature must do and why. This module consumes the PRD from the PM/BA module as input to STTM authoring. ↗ |
| **QA** | Quality Assurance | The role that owns quality expectations. The QA module supplies the quality expectations the DQ gates in this module enforce. |
| **RCA** | Root Cause Analysis | Structured investigation to identify the underlying cause of a data-quality failure or pipeline incident, rather than treating the symptom. |
| **SCD / SCD2** | Slowly Changing Dimension (Type 2) | A dimension-modelling pattern that preserves history when an attribute changes, using `valid_from`, `valid_to`, and `is_current` columns. Built in K 7.D.4. ↗ (see *SCD Type 2* in course glossary) |
| **SDLC** | Software Development Life Cycle | The end-to-end process for delivering software. This bootcamp trains L3 AI-native maturity across the full SDLC. |
| **SKU** | Stock Keeping Unit | A unique identifier for a product variant. Appears as a dimension key in the Nordstar retail data model. |
| **SLA** | Service Level Agreement | A formal commitment on data freshness, availability, and quality — part of the data-product contract along with the ODCS schema and the owner. |
| **SQL** | Structured Query Language | The language for querying and transforming relational and analytical datasets. DuckDB SQL is used throughout the Wide kata series. |
| **STTM** | Source-to-Target Mapping | The formal, row-per-target-column specification of a transformation: source column(s), transformation logic, business rule, and data type. AI drafts it; human review of business-rule accuracy is mandatory. ↗ |
| **YAML** | YAML Ain't Markup Language | A human-readable data-serialisation format. ODCS contracts and dbt schema files are written in YAML. |
