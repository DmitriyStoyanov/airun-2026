### 1.1 — Wide Theory

---

#### Why This Matters for You

A regional sales manager asks which product line to push next quarter.

One answer comes from instinct. Another comes from margin, return rate, and regional demand. The question stays the same. The quality of the decision changes.

Data projects turn the activity a business already creates into evidence people can use. Orders, support tickets, and abandoned clicks become metrics, dashboards, and APIs. Those outputs shape pricing, staffing, inventory, and product decisions.

This module is the only place in the course where every learner views data delivery from the inside. Elsewhere, your role mostly consumes data platforms and data products. Here, you learn how to commission, build, read, and challenge them.

Your team may lack a data specialist. AI can then cover much of the drafting work. You still need enough judgement to:

- frame the business question;
- recognise a trustworthy pipeline;
- challenge a metric definition;
- demand quality evidence and lineage;
- keep governed decisions with their accountable human owners.

The practical gain is simple: you can turn “we need some data” into a traceable answer. You can also spot a polished dashboard built on weak foundations.

---

#### Goal

After this Wide Theory, you can commission, read, and challenge a data product, recognise when a pipeline has become a liability, and keep metric meaning with accountable humans while AI drafts the machinery.

---

#### Time

~45 min.

---

#### Audience

All learners, including teams that cover the data role with AI.

Data engineers, analytics engineers, machine learning engineers, and data scientists can use this as a refresher. Specialist depth lives in Deep Theory.

---

#### Prerequisites

Complete Onboarding and Fundamentals first.

Bring two inputs from earlier modules:

- from Product Management and Business Analysis, business questions expressed as metric definitions;
- from Quality, acceptance criteria and a working definition of “good enough”.

The Wide path requires zero platform setup. Its katas use a small synthetic dataset on any laptop.

---

#### Must Cover

> **A data product is a trustworthy answer someone can act on and trace back to its source — not the pipeline that produced it. AI drafts the pipeline fast; a human still owns what the numbers mean.**

The first five topics build in order: why data work exists, how raw data becomes a trustworthy metric, where that data lives at organisational scale, what separates a product from a pipeline, and the lifecycle that names the whole arc. The last two explain how AI changes the work and how the data team collaborates with every other role.

- **Why data projects exist** — turn raw activity into a dashboard, metric, or API that changes a real decision.
- **The medallion pipeline** — use bronze, silver, and gold as separate trust layers, audit points, and failure boundaries.
- **Data platforms and the organisational landscape** — locate shared data, its owner, its quality guarantees, and existing AI capabilities before building another stack.
- **Data products versus pipelines** — add ownership, contracts, lineage, service levels, monitoring, and retirement rules so the output remains useful after launch.
- **The Analytics Development Life Cycle (ADLC)** — connect eight iterative phases from discovery through operation and observation.
- **AI in data work** — move effort from mechanical generation into specification, review, governance, and verification.
- **The collaboration model** — exchange precise inputs and outputs with every role, then demand source-to-table lineage at handoff.

---

##### Terms Used

| Term | Plain meaning |
|---|---|
| **Descriptive analytics** | Answers “What happened?” Examples include sales by region and churn by cohort. |
| **Prescriptive analytics** | Answers “What should we do?” Examples include which customers to contact or inventory to reorder. |
| **Grain** | The level of detail represented by one row: per order, per day, or per customer. |
| **Metric definition** | A formula plus its grain, with filters and a denominator where applicable. It pins down what a number means. |
| **Medallion architecture** | The bronze → silver → gold pattern for moving from raw data to business-ready output. See the **medallion architecture** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#medallion-architecture`). |
| **Data product** | A served dataset, metric, dashboard, or API with an owner and explicit guarantees. See **data product** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#data-product`). |
| **Lineage** | The trace from a source, through every transformation, to a table, metric, or report. |
| **SLA** | A service-level agreement. Here, it is a promise such as “fresh within 4 hours of the source update”. |
| **ADLC** | The Analytics Development Life Cycle: EPAM’s eight-phase framework for analytics and data delivery. See **ADLC** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#analytics-development-lifecycle-adlc`). |
| **STTM** | Source-to-target mapping. It records where each target field comes from and how it changes. |
| **DQ check** | A data-quality check that tests a rule about completeness, validity, uniqueness, or another quality dimension. |
| **CI gate** | A continuous integration gate. Required build, test, lint, or validation checks block progression when they fail. |

---

#### Key Messages / Ideas

1. **A data deliverable is an answer, not infrastructure.** The dashboard, metric, or API is the product. The database and pipeline support it.
2. **Trust is built in layers.** Bronze, silver, and gold create three audit points and three failure boundaries. One layer creates one mystery blob.
3. **The platform is the organisational meeting point.** Know what data exists, who owns it, and which guarantees travel with it.
4. **A pipeline moves data; a product keeps a promise.** Owner, contract, lineage, SLA, monitors, and deprecation policy keep it useful at month six.
5. **Data delivery has its own lifecycle.** Learn, Plan, Validate, Build, Verify, Deploy, Operate, and Observe form an iterative loop.
6. **Correct SQL can implement the wrong rule.** Review the approved meaning, classification, schema commitments, source-of-truth, access, and retention before accepting generated work.
7. **Lineage is the handoff to demand.** If nobody can trace a number to its source, the team inherited a liability.

---

#### Structure (Per-topic context blocks)

Each block starts with the mental model and then gives the precise practice. Most task-focused blocks also show the L2-to-L3 shift.

**L2** means a person prompts AI for each task and assembles the output.

**L3** means an agent works from versioned specifications, opens a change for review, and passes explicit gates. A human approves governed decisions and phase transitions.

The move from L2 to L3 is what going AI-native means for this work.

---

##### Block 1 — Why Data Projects Exist

**The thread:** a business question defines the answer. The answer determines the data and transformations worth building.

###### The factory analogy

Think about data as a manufacturer thinks about raw material.

Raw timber reaches a sawmill ungraded and inconsistent. The sawmill turns it into graded lumber. A furniture maker then turns that lumber into finished chairs.

Raw data is the timber. Cleaned and validated data is the lumber. Metrics and reports are the chairs.

Each step adds predictability, trust, and usability.

![Data factory analogy: raw data → pipeline → metrics → decision](diagrams/data-factory-analogy.svg)

###### What a data team delivers

A data team delivers something a person or system can act on:

- a dashboard the CEO trusts;
- a metric that feeds a pricing model;
- an API that powers recommendations.

A database or pipeline alone is unfinished work. **If the output cannot change a decision, the project has delivered machinery instead of value.**

Data work usually answers one of two questions:

1. **What happened?** Descriptive analytics covers sales by region, defect rate by shift, or churn by cohort.
2. **What should we do?** Prescriptive analytics covers customers to contact, inventory to reorder, or models to deploy.

Most projects begin with the first question and move towards the second. The chosen question shapes every later design decision.

EPAM runs analytics platforms for retailers, data warehouses for banks, and real-time pipelines for logistics providers. The ADLC in Block 5 is one of the delivery methodologies used to organise this work at scale.

###### How the method changes

![L2 to L3 operating-mode shift for data work: from prompting AI per task and assembling the output by hand, to an agent acting from a spec file and opening a PR a human approves](diagrams/l2-l3-operating-modes.svg)

> **L2 method of work:** A shared prompt library covers source questionnaires, column profiling, and exploratory analysis. An engineer pastes a raw table profile into AI. AI drafts a column inventory, null-rate summary, and candidate quality rules. A first pass that took half a day can take under 15 minutes.
>
> **L3 method of work:** An agent reads `problem-spec.md`, which contains the business question and source list. It profiles the first sample, generates source questionnaires, and drafts an STTM skeleton in a pull request. The engineer reviews the evidence and approves the specification.

---

##### Block 2 — From Raw Data to Business Insight

**The thread:** raw data preserves what arrived. Cleaning makes it dependable. Business modelling turns it into an answer.

Data rarely travels straight from an application database to a chart. Each transformation should add trust or business meaning.

The common three-layer pattern is the medallion architecture.

###### Bronze — raw as received

Bronze keeps the source exactly as it arrived.

If `amount` arrives as text, bronze keeps it as text. If a source sends duplicate rows, bronze keeps them too. This layer is the audit log: it shows what arrived and when.

###### Silver — cleaned and standardised

Silver removes noise and applies stable technical rules.

Typical work includes:

- removing invalid rows such as negative prices;
- deduplicating order IDs;
- casting columns to the right types;
- standardising dates and applying business naming conventions.

Silver supports trustworthy point-in-time queries. It cleans up noise without changing business logic; business aggregation belongs in gold.

###### Gold — business-ready output

Gold joins and aggregates silver data into the exact form consumers need.

A table such as `daily_sales_by_category` belongs in gold. Dashboards, reports, APIs, and models read from this layer.

![Medallion architecture: SOURCE → BRONZE → SILVER → GOLD → CONSUMERS](diagrams/pipeline-overview.svg)

###### Why three layers beat one

Each boundary creates an audit point and a failure boundary.

When a gold metric looks wrong:

1. inspect silver to see whether cleaning changed the value;
2. inspect bronze to see whether the source sent bad data;
3. compare the gold formula with the approved metric definition.

**Three layers give you places to diagnose. One layer gives you one mystery blob.**

> 📎 **ADLC connection:** Build creates bronze, silver, and gold. Verify runs data-quality checks and confirms gold formulas against known-good samples. Deploy then serves the validated output.

> **L2 method of work:** Versioned scaffolds define data definition language (DDL), folders, and naming. A prompt generates bronze landing, silver cleaning, and gold aggregation for DuckDB, Spark, BigQuery, or Synapse. A person reviews each layer.
>
> **L3 method of work:** An agent reads `source-spec.yaml`. It generates bronze DDL, silver SQL with casts and deduplication, and gold aggregation SQL in one pull request. SQLFluff, a SQL linter, checks naming in continuous integration. A human reviews the business rules before merge.

**Human-owned call:** approve cleaning policy and metric formula. Running SQL proves execution, rather than business correctness.

---

##### Block 3 — Data Platforms and the Organisational Landscape

**The thread:** applications create activity records. A shared platform governs and serves those records across organisational boundaries.

Every order, support ticket, and click belongs first to an application. Engineering owns that operational system. Organisational analytics needs a wider surface: the data platform.

A **data platform** collects, stores, governs, transforms, and serves data across the organisation.

Common platforms include:

- Databricks;
- Snowflake;
- Microsoft Fabric;
- Google BigQuery;
- Amazon Redshift.

They centralise data that would otherwise remain scattered across application databases. The medallion pattern usually runs on top of this shared platform.

![Organisational data platform: scattered application databases centralised into a governed bronze-silver-gold platform that every role produces to and consumes from](diagrams/data-platform-landscape.svg)

###### Why every role should care

Applications both produce data for the platform and consume data from it.

A recommendation feature may read historical purchases from gold. A clickstream service may write events to bronze. A report may depend on a shared semantic model maintained by another team.

Before choosing a source, ask:

- What data already exists?
- Who owns it?
- What quality guarantee does it carry?
- Which contract controls access and change?
- Which consumers already depend on it?

These answers prevent duplicate datasets and conflicting metrics.

###### AI capabilities already on the platform

Modern platforms may already provide:

- model registries, which track approved model versions;
- embedding stores and vector search, which retrieve related content by meaning;
- model inference endpoints, which run a model behind an API;
- large language model (LLM)-powered business-intelligence interfaces, which answer questions over governed data;
- machine learning (ML)-driven quality monitoring, which flags unusual data patterns;
- orchestration for agent workflows, which schedules and coordinates agent steps.

Ask the data team what is already provisioned before creating separate infrastructure.

> 📎 **Engineering ↔ Data connection:** Engineering applications produce records for the data platform and consume governed outputs from it. Architecture decides platform and layer ownership. ADLC Plan records governance and access; Operate enforces them. The boundary becomes a documented decision rather than tribal knowledge.

---

##### Block 4 — Data Products versus Data Pipelines

**The thread:** a pipeline moves records today. A data product keeps the output useful, explainable, and supported over time.

Many teams build pipelines. Fewer build products. The difference appears after launch.

###### Pipeline thinking

“We moved data from A to B. Done.”

Then the source schema changes. Nobody knows which consumers break. The data goes stale without an alert. A 3am failure has no clear owner.

###### Product thinking

“We serve data with guarantees, and we own it.”

The gold table `daily_sales_by_category` can be a data product. It refreshes on a known cadence. A named person owns it. A monitor fires when it breaks its contract.

A spreadsheet export is different. It starts ageing as soon as someone saves it. Three teams can soon quote three different revenue figures.

**A pipeline moves data. A product keeps a promise.**

![Pipeline thinking vs data-product thinking, contrasted across ownership, alerting, freshness, schema-change, and lifespan](diagrams/pipeline-vs-product.svg)

###### Six components of a data product

The components work together. Ownership gives the promise an accountable person. Contracts and lineage explain the promise. Monitoring and retirement rules keep it true over time.

| Component | What it means | Failure when missing |
|---|---|---|
| **Owner** | One named person owns freshness, correctness, and retirement. | A failure becomes everybody’s problem and nobody’s action. |
| **Contract** | The schema, refresh cadence, and breaking-change policy are documented. | A producer changes the shape and consumers fail without warning. |
| **Lineage** | Sources and consumers are known. | A wrong metric cannot be traced or contained. |
| **SLA** | A promise such as “fresh within four hours of source update”. | Stale data still looks current. |
| **Quality monitors** | Active checks alert when the product breaks its contract. | Bad data reaches a decision silently. |
| **Deprecation policy** | Consumers receive notice before retirement. | A cleanup removes a dependency still used in production. |

![Six components of a data product](diagrams/data-product-components.svg)

A pipeline without these components can work on day one and become a liability by month six.

> 📎 **ADLC connection:** EPAM treats the data product as the unit of delivery. The six components therefore belong in ADLC Plan artefacts, rather than optional documentation.

> **L2 method of work:** A shared Markdown or YAML specification lives in the repository. AI fills its six fields from approved requirements. The product owner reviews the draft before implementation. A team catalogue lists every active product, owner, and SLA.
>
> **L3 method of work:** An agent reads a business requirements file and source specifications. It generates a product-spec YAML with owner, contract, lineage, SLA, monitor configuration, and deprecation window. The product owner’s GitHub approval is the only manual step before automatic provisioning into monitoring.

---

##### Block 5 — Analytics Development Life Cycle

**The thread:** data grows and reality changes. Delivery therefore needs an iterative lifecycle that continues after deployment.

A software defect usually affects behaviour from release onwards. A data defect can also change historical results and corrupt decisions made from those results.

The EPAM Analytics Development Life Cycle names eight phases for this work.

###### The eight phases

| Phase | Purpose | AI contribution | Human gate |
|---|---|---|---|
| **Learn** | Understand the domain, users, history, available data, and gaps. | Profile samples and compare source schemas with requirements. | Confirm the real business question and known gaps. |
| **Plan** | Set objectives, metrics, ownership, and governance. | Draft KPI definitions, intake briefs, and checklists. | Approve formulas, classification, and scope. |
| **Validate** | Test data readiness, quality, bias, reliability, and architecture fit. | Draft readiness reports and suitability checks. | Decide whether the data is trustworthy enough to build on. |
| **Build** | Implement ingestion, transformation, and serving across bronze → silver → gold. | Generate SQL, cleaning code, and scaffolding. | Review transformation and business rules. |
| **Verify** | Test correctness, performance, and interoperability. | Draft DQ checks and test cases. | Confirm rules against known-good samples. |
| **Deploy** | Promote validated artefacts through version-controlled delivery, model registries, and observability hooks. | Prepare deployment, registry updates, and observability configuration. | Approve the production transition. |
| **Operate** | Monitor freshness, availability, access, failures, and schema change. | Triage alerts and draft impact analysis. | Own runtime response and governance decisions. |
| **Observe** | Detect drift, learn from use, and feed evidence into the next cycle through metadata catalogues and lineage graphs. | Compare trends and surface reusable assets for evaluation and reuse. | Decide what the next Learn phase should investigate. |

![ADLC 8-phase analytics and data delivery lifecycle](diagrams/adlc-data-phases.svg)

The lifecycle is iterative rather than linear.

Plan and Validate often run in parallel. Some teams plan scope before testing readiness. Others inspect readiness before committing scope.

The loop also moves backwards:

- an Operate quality issue returns to Verify;
- a changing requirement returns to Learn;
- observed drift may change the Plan.

**Deployment ends a build cycle. It starts the evidence cycle.**

> **L2 method of work:** Shared phase checklists and prompt sets live in the repository. Phase gates are documented and applied consistently across projects. Every phase uses the same artefact template. A signed Plan specification gates Build, so another team member can pick up the project mid-phase.
>
> **L3 method of work:** Specification files trigger transitions. Completing `design-spec.md` starts a CI job that generates schema DDL, STTM rows, and DQ-rule skeletons. CI blocks Build if Design artefacts fail schema validation, contain missing required fields, or are absent. A named human approves each phase transition.

---

##### Block 6 — AI in Data Work

**The thread:** AI compresses mechanical drafting. The saved time moves into specification, review, governance, and verification.

###### What AI drafts well

AI can draft:

- cleaning, aggregation, and join SQL;
- schema DDL from plain language;
- data-quality checks from column profiles;
- dashboard scaffolding from metric definitions;
- ingestion, retry, and logging boilerplate;
- STTM rows, lineage notes, and user documentation from code.

A draft is only a starting state. Draft volume measures activity. Verified, useful artefacts measure value.

###### Six decisions that stay human

These decisions require business, legal, compliance, or organisational authority.

| Decision | Why a human owns it |
|---|---|
| **Business-rule interpretation** | “Revenue” changes across contracts. The business owner approves the intended definition. |
| **Data classification** | Personally identifiable information (PII), sensitive data, and regulated fields require legal and compliance judgement. |
| **Schema commitments** | A published schema is a consumer contract. Breaking it can disrupt unknown downstream work. |
| **Source-of-truth designation** | Conflicting systems require organisational authority to choose the authoritative source. |
| **Access control** | Permission depends on role, policy, employment, and legal context. |
| **Retention** | Storage duration follows legal and compliance obligations. |

![AI drafts well vs humans must decide](diagrams/ai-human-split.svg)

**AI can generate correct SQL for the wrong definition.** Execution proves syntax and mechanics. Review proves alignment with the approved meaning.

The engineer’s value shifts from writing every line to recognising when generated work is wrong and explaining why.

> 📎 **EPAM connection:** EPAM DIAL is the EPAM-owned general-AI tool used for much of this drafting on EPAM engagements. The six governed decisions form the human approval gates across ADLC phases.

> **L2 method of work:** A versioned prompt library covers SQL, schema DDL, DQ checks, Open Data Contract Standard contracts, and documentation. It is referenced in onboarding and used by every team member. More than 70% of deliverables are AI-drafted before human review. The team tracks and shares time per artefact so assistance stays consistent across engineers.
>
> **L3 method of work:** Agents generate transformations, schema, DQ rules, and documentation from specifications. Engineers review pull requests instead of typing each prompt. A weekly improvement loop compares actual DQ failure rates with AI-generated checks and flags coverage gaps. A dashboard tracks AI cost per project.

**Human-owned call:** approve the six governed decisions before generated work becomes a consumer commitment.

---

##### Block 7 — Collaboration Model

**The thread:** data work sits between upstream meaning and downstream use. Weak handoffs create numbers that look precise and remain hard to trust.

![Data team collaboration model](diagrams/collaboration-model.svg)

###### What the data team needs

| Role | Input to Data | Why it matters |
|---|---|---|
| **Product / BA** | Business questions; metric formula and grain; acceptance criteria for correctness. | Product and BA own the metric meaning the data team implements. |
| **Engineering** | Source schemas, event definitions, and approved write access or read replicas for ingestion. | Transformations depend on the actual source contract. |
| **Quality** | Test datasets, edge cases, and the quality threshold. | DQ rules need known failure conditions and a meaningful bar. |
| **Architecture** | Platform constraints, latency targets, and cost budgets. | The product must fit its operating boundary. |

###### What the data team returns

- versioned datasets with documented schemas;
- metric definitions with formulas and worked examples;
- lineage from each source to each output;
- data contracts with SLAs and quality guarantees;
- documentation business users can read.

###### The handoff that breaks most often

Data arrives without lineage. Then a metric changes and the consumer cannot tell where the change began.

Before accepting a delivery, ask:

> **Can you show me the lineage from the source to this table?**

“It’s complicated” means the lineage remains undocumented. The consumer has inherited the liability.

> 📎 **Cross-role ADLC connection:** ADLC formalises these interfaces:

> - Product and BA requirements feed Learn.
> - Engineering source schemas feed Build.
> - Quality acceptance criteria feed Verify.

> **L2 method of work:** Versioned templates cover Product/BA requirements, source-system specifications, and acceptance criteria. They live in the repository and appear in project kickoff checklists. A Mermaid lineage diagram is a required repository artefact. The data product ships only after that trace is reviewable.
>
> **L3 method of work:** Every CI run generates lineage from pipeline code and publishes it to the catalogue. An agent detects downstream effects of schema change, drafts an impact report, and prepares consumer notifications as GitHub comments. A human approves those notifications before sending.

---

##### A Copy-Ready Data-Product Review Prompt

Use this prompt when a dashboard, metric, table, or API arrives for review.

> **Role**
> Act as a data-product review assistant. Evaluate evidence and surface gaps. Leave business meaning, classification, schema commitments, source-of-truth, access, retention, and acceptance with named owners.
>
> **Approved inputs**
> Review only these files or links:
> - `{{PRODUCT_SPEC}}`
> - `{{METRIC_DEFINITION}}`
> - `{{SCHEMA_OR_CONTRACT}}`
> - `{{STTM_OR_TRANSFORMATION_LOGIC}}`
> - `{{LINEAGE}}`
> - `{{DQ_RESULTS}}`
> - `{{SLA_AND_MONITOR_CONFIG}}`
> - `{{DEPRECATION_POLICY}}`
>
> **Task**
> Assess whether the supplied evidence supports describing the delivery as a governed data product or only as a working pipeline. Do not approve it on behalf of the accountable owner.
>
> **Required output**
> 1. Business question and actionable output.
> 2. Metric formula and grain, plus filters and denominator where applicable.
> 3. Bronze → silver → gold transformation trace.
> 4. Six-component review: owner, contract, lineage, SLA, monitors, deprecation.
> 5. Quality evidence and known failure cases.
> 6. Downstream consumers and breaking-change risk.
> 7. Gaps, conflicts, assumptions, and unverified areas.
> 8. Questions for the accountable human owners.
>
> **Evidence rule**
> Cite the source file and line, section, or table for every claim. Mark inference as `Inference`. Use `Evidence missing` when the supplied sources cannot support a claim.
>
> **Boundary**
> Draft findings and questions. Leave metric meaning, PII classification, schema commitments, source-of-truth, access, retention, and final acceptance to the accountable humans.

The prompt turns a vague “does this look right?” review into an evidence check. It also keeps missing documentation visible.

---

#### Anti-Patterns

These are the main Wide-path failure modes. The ten specialist anti-patterns live in **700-DATA:Deep Theory** (curriculum repo: `./modules/700-data/700-deep-theory.md`).

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Accepting “the data” as a deliverable** | A raw table dump appears complete because it contains many rows. | The team spends the next week deciding what the dump means. | Commission a named metric, dashboard, or API tied to one business question. |
| **Treating a one-off pipeline as a product** | The pipeline ran successfully on launch day. | By month six, it breaks silently with no owner or alert. | Require owner, contract, lineage, SLA, monitors, and deprecation policy. |
| **Letting AI decide a business rule** | Generated SQL runs and produces plausible numbers. | The wrong revenue definition or missed PII field enters a governed metric. | Give AI the approved rule. Keep the six governed decisions under named sign-off. |
| **Accepting data without lineage** | The dashboard looks polished and current. | A metric shifts and nobody can isolate the source, cleaning, or aggregation fault. | Require source-to-table lineage as a condition of acceptance, exactly as you would require a test report. |

![Four wide-path data anti-patterns with their cost and the done-right remedy: accepting a raw dump, treating a pipeline as a product, letting AI decide a business rule, and accepting data with no lineage](diagrams/wide-antipatterns.svg)

---

#### Outcomes

By the end of Wide Theory, you can:

- **Explain and commission** a data product by naming the business question, actionable output, metric definition, platform owner, and lifecycle expectations.
- **Describe and diagnose** bronze, silver, and gold by checking quality evidence and source-to-table lineage at each failure boundary.
- **List and apply** the six components that distinguish a governed data product from a working pipeline.
- **Name** the eight ADLC phases and identify where AI accelerates work and where a human gate sits.
- **Challenge** AI-generated work against the six decisions that remain with accountable humans.
- **Apply and review** the collaboration model by identifying what each role provides and receives, separating evidence from inference, and demanding lineage before acceptance.

---

##### Final Recap

The whole module reduces to one governing model and seven messages.

> **A data product is a trustworthy answer someone can act on and trace to its source.**

1. Deliver an answer, rather than infrastructure.
2. Build trust through bronze, silver, and gold.
3. Understand the shared platform before creating another data surface.
4. Add six guarantees that turn a pipeline into a product.
5. Run delivery through the eight iterative ADLC phases.
6. Use AI for drafting and keep governed decisions with accountable people.
7. Demand lineage from source to table at every handoff.

![Wide Theory recap: the data-product mental model and the seven key messages](diagrams/wide-recap-card.svg)

---

##### Next Step

Apply this model in the Wide katas. They use a small synthetic dataset on any laptop and require no platform setup.