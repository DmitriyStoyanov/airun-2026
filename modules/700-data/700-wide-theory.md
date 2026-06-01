### 1.1 — Wide Theory

---

#### Why This Matters for You

Every organization makes decisions. The question is whether those decisions are backed by evidence or by instinct.

When a regional sales manager asks "which product line should we push next quarter?", the answer comes from one of two places: someone's gut feeling, or a dashboard that shows last quarter's margin by product, return rate, and regional demand trend. Same question. Completely different quality of answer.

Data projects exist to close that gap. They take the raw trail of activity that every business generates — orders placed, support tickets opened, users who clicked and then abandoned — and turn it into answers a decision-maker can act on.

Across the rest of this course, your role mostly *consumes* data platforms and data products as part of a wider technological ecosystem. This module is the exception: it explains how data projects work from the inside, and how AI is changing every phase of the delivery cycle. You may not have a dedicated data specialist on your team — in that case, this section is the floor of working knowledge you need to cover the data role yourself with AI: enough to scope a data question, recognise a trustworthy pipeline, and know which decisions an AI must never make for you.

---

#### Goal

Build cross-role literacy in data delivery: enough vocabulary to commission, read, and challenge a data product, enough structure to recognise when a pipeline is a liability rather than an asset, and enough judgement to know which decisions stay with a human even when AI drafts the rest.

---

#### Time

~45 min.

---

#### Audience

All learners, including teams that have no dedicated data specialist and must cover the data role with AI. Specialists — data engineers, analytics engineers, ML engineers, and data scientists — can read this as a refresher; the depth is in the Deep Theory section.

---

#### Prerequisites

Onboarding and Fundamentals completed. From the Product Management & BA module, you should arrive with business questions framed as metric definitions; from the QA module, with a working notion of acceptance criteria and "good enough" quality. No platform setup is required for the Wide path — the katas run on a small synthetic dataset on any laptop.

---

#### Must Cover

> **A data product is a trustworthy answer someone can act on and trace back to its source — not the pipeline that produced it. AI drafts the pipeline fast; a human still owns what the numbers mean.**

This section covers seven topics. The first five build in order — why data work exists, how raw data becomes a trustworthy metric, where that data lives at organisational scale, what separates a product from a pipeline, and the lifecycle that names the whole arc — then the last two cover how AI changes the work and how the data team trades with every other role.

- **Why data projects exist and what they actually deliver** — evidence over instinct, and a business-actionable artefact (dashboard, metric, API) rather than infrastructure.
- **The medallion pipeline (bronze → silver → gold)** — how raw data becomes trustworthy business output, and why three layers beat one.
- **Data platforms and the organizational data landscape** — where organizational data lives (Databricks, Snowflake, and similar platforms), how applications from other roles interact with them, and why understanding data availability and ownership matters for every role on the team.
- **Data products vs. data pipelines** — the six components that turn a one-off pipeline into something with a lifecycle and an owner.
- **The EPAM ADLC (Analytics Development Life Cycle)** — the eight-phase analytics and data delivery lifecycle and where AI accelerates each phase.
- **AI in data work — what changes** — what AI drafts well, and the six decisions a human must still own.
- **The collaboration model** — what a data team needs from each role and hands back, and the source-to-table lineage to demand before accepting any delivery.

#### Key Messages / Ideas

- **A data deliverable is an answer, not infrastructure.** The dashboard, metric, or API is the product; the database and pipeline are the means. If a non-specialist cannot act on the output, the project has not delivered.
- **Trust is built in layers.** The medallion pattern (bronze → silver → gold) gives you three audit points and three failure boundaries. A single-layer pipeline gives you one mystery blob.
- **Build products, not pipelines.** The six components — owner, contract, lineage, SLA, quality monitors, deprecation policy — are what keep a deliverable useful at month six instead of becoming a liability.
- **Data delivery has its own lifecycle.** The EPAM ADLC's eight phases (Learn, Plan, Validate, Build, Verify, Deploy, Operate, Observe) iterate rather than run in a straight line, because data reflects reality at a point in time and old bugs can corrupt decisions retroactively.
- **AI drafts; humans govern.** AI compresses the time from requirement to working code, but business rule interpretation, data classification, schema commitments, source-of-truth, access, and retention stay with a human.
- **Lineage is the handoff to demand.** Before accepting any data delivery, ask to see the lineage from source to table. "It's complicated" means the lineage is undocumented and you have inherited the liability.

#### Structure (Per-topic context blocks)

Each block elaborates one topic from the list above — mental model first, then the precise definition.

##### 1 — Why Data Projects Exist

**The factory analogy.**

Think of data the way a manufacturer thinks about raw materials. Raw timber arrives at a sawmill. It is ungraded, inconsistent, and you cannot build furniture from it directly. The sawmill processes it into graded lumber. A furniture maker takes graded lumber and turns it into finished chairs. Each step adds predictability, trust, and usability. Raw data is the timber. Cleaned, validated data is the lumber. Metrics and reports are the chairs.

![Data factory analogy: raw data → pipeline → metrics → decision](diagrams/data-factory-analogy.svg)

**What a data team actually delivers.** Not a database. Not a pipeline. A deliverable is always something a business person can act on: a dashboard the CEO trusts, a metric that feeds the pricing model, an API that powers the product's recommendation engine. The infrastructure behind it is the means, not the goal.

**Why this lives inside a delivery framework.** EPAM runs data projects at scale — analytics platforms for retailers, data warehouses for banks, real-time pipelines for logistics providers — and has developed its own delivery approaches and methodologies for them. The ADLC (Analytics Development Life Cycle), covered under *ADLC — The Data Delivery Lifecycle* below, is one of them.

**The two questions every data project answers:**

1. *What happened?* — descriptive analytics: sales by region, defect rate by shift, churn by cohort.
2. *What should we do?* — prescriptive analytics: which customers to contact, which inventory to reorder, which model to deploy.

Most projects start with question 1 and evolve toward question 2. Knowing which question you are answering shapes every design decision that follows.

> **L2 method of work:** The team maintains a shared AI prompt library for data source questionnaires, column profiling, and exploratory analysis. When a new data request arrives, the data engineer pastes the raw table profile into AI and gets back a draft column inventory, null-rate summary, and candidate quality rules — a first pass that used to take half a day now takes under 15 minutes.
>
> **L3 method of work:** An agent reads a `problem-spec.md` file (business question plus source list), automatically profiles the first data sample, generates source questionnaires, and drafts the initial source-to-target mapping (STTM) skeleton as a pull request. The data engineer reviews the profiling output and approves the spec — they do not write it from scratch.

##### 2 — From Raw Data to Business Insight

**The pipeline journey.**

Data does not jump from a database to a chart. It travels through a series of transformations, each one adding trust and business meaning. The three-layer pattern used across the industry is called the **medallion architecture**.

**Bronze — raw as-received.** Data lands exactly as the source sent it. No modifications. If the source sends `amount` as a string when it should be a number, that string lands in bronze unchanged. Bronze is an audit log. You can always go back and see what arrived and when.

**Silver — cleaned and standardized.** Here you remove rows that are obviously wrong (negative prices, duplicate order IDs), cast columns to the right types, standardize date formats, and apply business naming conventions. Silver is the layer you can trust for point-in-time queries. You do not change business logic here — you only clean up noise.

**Gold — business-ready metrics and aggregates.** Silver data is joined, aggregated, and shaped into the exact tables your reports, dashboards, and APIs need. A `daily_sales_by_category` table that your CEO's dashboard reads lives in gold. Gold is the layer your consumers see.

![Medallion architecture: SOURCE → BRONZE → SILVER → GOLD → CONSUMERS](diagrams/pipeline-overview.svg)

**Why three layers instead of one?**

Each layer boundary is an audit point and a failure boundary. If your gold metrics look wrong, you can check silver to see if cleaning introduced the error, then check bronze to see if the source sent bad data. Three layers give you three places to stop and diagnose. A single-layer pipeline gives you one mystery blob to sort through.

> 📎 Building all three medallion layers — bronze, silver, and gold — is the **Build** phase of the EPAM ADLC. What comes after is validation: **Verify** runs the data-quality checks and confirms the gold metric formulas against known-good samples, and **Deploy** serves those validated reports to consumers. Build produces the layers; Verify and Deploy prove and ship them. See *ADLC — The Data Delivery Lifecycle* below.

> **L2 method of work:** The team maintains shared medallion architecture scaffold templates (DDL, folder structure, naming conventions) versioned in the repo. When starting a new data product, any team member runs the scaffold generator prompt to produce all three layers consistently. The AI prompt library includes bronze-landing, silver-cleaning, and gold-aggregation patterns for the team's target platform (DuckDB, Spark, BigQuery, Synapse).
>
> **L3 method of work:** An agent reads a `source-spec.yaml` file describing the source schema and business rules, then generates all three layers — bronze DDL, silver cleaning SQL with type casts and dedup logic, and gold aggregation SQL — as a single pull request. CI validates naming conventions (via SQLFluff rules checked into the repo) before the PR can be merged. Human role: review the business rules in the PR, approve, merge.

##### 3 — Data Platforms and the Organizational Data Landscape

Data exists in every application — every order placed, every support ticket opened, every user action generates a trail of records. At the application level, this is handled by the engineering team building that application (the work covered in the Engineering module). But at the organizational level, something different exists: a **data platform**.

A data platform is the shared infrastructure that collects, stores, governs, and serves data across the whole organization. Platforms such as Databricks, Snowflake, Microsoft Fabric, Google BigQuery, and Amazon Redshift centralize the data that would otherwise live scattered across dozens of individual application databases. Their scope spans the full analytics lifecycle — from data governance and access control through transformation and quality gates to serving dashboards and reports. The medallion architecture you saw in section 2 (bronze → silver → gold) is the pattern data teams run on top of these platforms.

**Why this matters for every role.** Applications built in the Engineering module both consume data from and produce data for the data platform. A product team building a recommendation engine needs the historical purchase data that lives in the gold layer of the platform. A pipeline producing clickstream events writes to bronze. Understanding the organizational data landscape — what data is available, who owns it, what quality guarantees it carries — is the precondition for deciding where to source data for any feature and how to design reports that other teams can trust and reuse.

**AI capabilities in modern data platforms.** Data platforms are rapidly adding AI and agentic components: model registries, embedding stores, LLM-powered BI query interfaces, and built-in orchestration for agent workflows. In many organizations, the data platform is now also the channel through which teams access AI capabilities — embeddings, vector search, model inference endpoints, and automated data quality monitoring driven by ML. If your organization runs on Databricks, Snowflake, or Microsoft Fabric, it is worth asking your data team what AI capabilities are already provisioned there before standing up separate infrastructure.

> 📎 Data platform integration is the connection between the Engineering module and the Data module: the applications engineers build are both consumers and producers of the organizational data platform. The boundary — which team owns which layer — is decided at Architecture level, but every role needs to know that this boundary exists and where to ask for access.

##### 4 — Data Products vs. Data Pipelines

Most teams build data pipelines. Fewer teams build data products. The difference determines whether your work gets used six months after launch.

**Pipeline thinking:** "We moved data from A to B. Done." A pipeline is built, handed over, and forgotten. If it breaks at 3am, nobody has a clear owner. If the source schema changes, nobody knows which downstream systems break. If the data is stale, nobody gets an alert.

**Product thinking:** "We serve data with guarantees, and we own it." A data product is the governed `daily_sales_by_category` gold table from section 2: it refreshes on a known cadence, a named owner is accountable for it, and a monitor fires the moment it breaks its contract. The opposite is the spreadsheet a colleague exported from that table once and emailed around the company. From the moment it was saved, that copy started ageing — nobody owns it, no check tells anyone when the real numbers move, and three teams end up quoting three different revenue figures from three stale exports. The product keeps its guarantees — freshness, ownership, accountability; the export loses all of them the instant it leaves the pipeline.

**Six components of a data product:**

| Component | What it means |
|---|---|
| **Owner** | One named person accountable for freshness, correctness, and deprecation |
| **Contract** | Documented schema, refresh cadence, and breaking-change policy |
| **Lineage** | Known sources and known consumers |
| **SLA** | "Data is fresh within 4 hours of source update" — a promise, not a hope |
| **Quality monitors** | Active checks that fire alerts when data breaks the contract |
| **Deprecation policy** | How consumers get warned before a product is retired |

![Six components of a data product](diagrams/data-product-components.svg)

When you build a pipeline without these six components, you are building something that works on day one and becomes a liability by month six. When you build a data product, you are building something that has a lifecycle.

> 📎 EPAM treats the data product — not the pipeline — as the unit of delivery, which is why these six components appear as required fields in EPAM ADLC Plan-phase artefacts rather than as optional documentation.

> **L2 method of work:** The team maintains a shared data product specification template (Markdown or YAML). When creating any new data product, an engineer pastes the specification into AI with the business requirements, and AI fills in all six components. The filled-in spec is reviewed by the product owner before implementation begins. All active data products are listed in a team-wide catalog with their owners and SLAs.
>
> **L3 method of work:** An agent reads a business requirements file and generates the complete data product spec YAML — owner, contract, lineage (from source-spec), SLA, quality monitor configuration, and deprecation window — as a pull request. The product owner's GitHub approval is the only manual step before the spec is provisioned into the monitoring system automatically.

##### 5 — Analytics Development Life Cycle (ADLC): The Data Delivery Lifecycle (Simplified)

Data delivery follows its own lifecycle. It is not identical to software delivery because data has properties software does not: it grows continuously, it reflects reality at a point in time, and a bug in a data product can corrupt business decisions retroactively. The EPAM ADLC is the framework that names this lifecycle for data work.

The ADLC has eight phases:

**Learn** — Investigate the business domain, user behaviour, and historical data trends. Surface unknown challenges (sparse labels, data gaps, source quality issues). Identify what data exists and what is missing. AI helps by running data profiling reports and comparing source schemas against requirements.

**Plan** — Define objectives, success metrics, stakeholder alignment, and governance rules. Translate learning into scoped, measurable delivery plans. AI helps by drafting KPI definitions, intake briefs, and governance checklists; humans must sign off on every metric formula and data classification decision.

**Validate** — Evaluate data readiness, quality, bias, and reliability before any build work begins. Confirm that the chosen architecture fits the business problem. AI generates readiness reports and suitability checklists; humans confirm the data is trustworthy enough to build on.

**Build** — Implement ingestion, transformation, and serving layers across bronze → silver → gold. AI helps by generating SQL, cleaning code, and pipeline scaffolding.

**Verify** — Test correctness, performance, and interoperability using automated DQ checks and metric validation against known-good samples. AI drafts test cases; humans confirm business-rule correctness.

**Deploy** — Promote validated artifacts to production via CI/CD pipelines with version control, model registries, and observability hooks.

**Operate** — Monitor freshness, availability, and performance. Handle failures, govern access, and process schema changes from sources.

**Observe** — Analyse behaviour, spot drift, and close the loop by feeding insights back into the next Learn phase. Search, evaluate, and reuse existing assets via metadata catalogues and lineage graphs.

![ADLC 8-phase analytics and data delivery lifecycle](diagrams/adlc-data-phases.svg)

The ADLC is not linear, and not every phase is strictly ordered. Plan and Validate in particular often run in parallel — EPAM teams sequence them either way (Plan then Validate, or Validate then Plan) depending on whether scoping or data-readiness leads. The loop also runs backwards: discovering a new data quality issue in Operate sends you back to Verify, and a changing business requirement sends you back to Learn. Plan for iteration.

> **L2 method of work:** The team maintains shared phase checklists and AI prompt sets for each ADLC phase — a "Learn" prompt set, a "Plan" prompt set, and so on — all in the team repo. Phase gate criteria are documented and applied consistently across projects: no team moves to Build without a signed-off Plan spec. All phase artifacts follow the same template, so any team member can pick up any project mid-phase.
>
> **L3 method of work:** Phase transitions are triggered by spec files: completing `design-spec.md` triggers a CI job that invokes agents to generate schema DDL, STTM tables, and DQ rule skeletons automatically. CI blocks progression to Build if the Design artifacts fail schema validation or are missing required fields. Human approval gates each phase transition — not the generation work itself.

##### 6 — AI in Data Work: What Changes

**What AI drafts well:**

- SQL for cleaning, aggregation, and join logic
- Schema DDL from a plain-language description
- Data quality checks from column profiles
- Dashboard scaffolding from a metric list
- Pipeline boilerplate (ingestion, retry, logging)
- Documentation from code (STTM, lineage notes, end-user docs)

**What humans must own:**

| Decision | Why AI cannot make it |
|---|---|
| Business rule interpretation | "Revenue" means different things in different contracts — only the business owner knows which definition applies |
| Data classification | Identifying PII, sensitive data, and regulated fields requires legal and compliance judgment |
| Schema commitments | A schema published to consumers is a contract — breaking it has downstream consequences AI cannot fully model |
| Source-of-truth designation | Choosing which system is authoritative when two systems disagree requires organizational authority |
| Access control decisions | Who can see what data requires HR and legal judgment, not technical rules alone |
| Retention decisions | How long to keep data is a legal and compliance decision |

![AI drafts well vs humans must decide](diagrams/ai-human-split.svg)

The productive pattern at L3 maturity: AI drafts the artifact, the data engineer reviews and corrects business logic, then commits. The engineer's value shifts from "writing SQL" to "knowing when AI's SQL is wrong and why."

> 📎 The split between what AI drafts and what humans own is the spine of the EPAM ADLC's human-approval gates: AI does the generation work inside every phase, but a named human approves each phase transition. EPAM DIAL is the EPAM-owned general-AI tool through which much of this drafting is run on EPAM engagements.

> **L2 method of work:** The team maintains a versioned AI prompt library covering SQL generation, schema DDL, DQ checks, ODCS contracts, and data documentation. The library is referenced in onboarding and used by every team member. >70% of deliverables are AI-drafted before human review. Productivity gains (time per artifact) are tracked and shared across the team to validate that AI assistance is consistent across the whole team, not fast for some engineers and unused by others.
>
> **L3 method of work:** Agents generate SQL transformations, schema, DQ rules, and documentation automatically from specification files — without a human typing a prompt. The engineer's role is code review and approval. AI cost per project is tracked in a dashboard. An automated improvement loop compares actual DQ failure rates against AI-generated checks and flags check gaps weekly for the team to resolve.

##### 7 — Collaboration Model

Data teams work at the intersection of every other role. Getting this collaboration right is the difference between a data product that drives decisions and one that sits unused.

![Data team collaboration model](diagrams/collaboration-model.svg)

**What data teams need from you:**

- *From PROD/BA:* business questions in plain language, metric definitions with formulas and grain, acceptance criteria for "correct" data
- *From Engineering:* source system schemas, event definitions, write access or read replicas for ingestion
- *From QA:* test datasets, edge-case scenarios, definition of "good enough" for data quality
- *From Architecture:* platform constraints, latency requirements, cost budgets

**What data teams deliver to you:**

- Versioned datasets with documented schemas
- Metric definitions with formulas and examples
- Lineage showing which sources feed which outputs
- Data contracts with SLAs and quality guarantees
- Documentation your business users can read

**The handoff that breaks most often:** data shipped without lineage. When a metric changes unexpectedly, the consuming team has no way to trace the cause. Before accepting any data delivery, ask: "Can you show me the lineage from source to this table?" If the answer is "it's complicated," the lineage is undocumented, and you have inherited a liability.

> 📎 These cross-role interfaces are the same ones the EPAM ADLC formalises as phase inputs and outputs — the PM/BA requirements feeding Learn, the Engineering source schemas feeding Build, the QA acceptance criteria feeding Verify. EPAM maintains the handoff templates for each.

> **L2 method of work:** The team uses shared handoff templates for each cross-role interface: a PROD/BA requirements template, a source system specification template, an acceptance criteria template. All templates are in the repo and referenced in project kick-off checklists. Lineage documentation is a mandatory artifact — no data product ships without a Mermaid lineage diagram committed to the repo.
>
> **L3 method of work:** Lineage is auto-generated from pipeline code on every CI run and published to the data catalog automatically. When a source schema changes, an agent detects which downstream datasets are affected, generates an impact analysis report, and drafts consumer notifications as GitHub comments — without a human manually tracing the graph. Human approval is required before notifications are sent.

---

#### Anti-Patterns

These are the failure modes a non-specialist covering the data role with AI hits most often. The ten deep anti-patterns for specialists live in §1.2 (Deep Theory).

**Accepting a deliverable as "the data."** *Cost:* you receive a raw table dump instead of an answer, and you spend the next week deciding what it means. *Done right:* commission a named metric or dashboard with a stated business question, so the deliverable is something you can act on the day it arrives.

**Treating a one-off pipeline as a product.** *Cost:* it works on launch day and breaks silently by month six, with no owner and no alert. *Done right:* require the six data-product components before you depend on the output, starting with a named owner and an SLA.

**Letting AI decide a business rule.** *Cost:* AI confidently picks one definition of "revenue" or misses a PII field, and the error ships into a governed metric. *Done right:* keep the six human-owned decisions (business rules, classification, schema commitments, source-of-truth, access, retention) under named human sign-off, and use AI only to draft against that decision.

**Accepting data with no lineage.** *Cost:* a metric shifts and nobody can trace whether the source, the cleaning step, or the aggregation caused it. *Done right:* make a source-to-table lineage diagram a condition of acceptance, the same way you would require a test report.

---

#### Outcomes

By the end of Wide Theory, any learner — including one covering the data role with AI — can:

- **Explain** why a data project exists in terms of evidence over instinct, and name the business-actionable artefact (dashboard, metric, API) a data team actually delivers.
- **Describe** the medallion architecture — bronze, silver, gold — and state why three layers give better diagnosis than one.
- **List** the six components of a data product and explain why a pipeline without them becomes a liability by month six.
- **Name** the eight EPAM ADLC phases — Learn, Plan, Validate, Build, Verify, Deploy, Operate, Observe — and say where AI accelerates each and where a human gate sits.
- **Distinguish** what AI drafts well from the decisions a human must own, and explain why business rule interpretation, data classification, and schema commitments cannot be delegated to AI.
- **Apply** the collaboration model: state what a data team needs from your role and what it delivers back, and demand source-to-table lineage before accepting any data delivery.
