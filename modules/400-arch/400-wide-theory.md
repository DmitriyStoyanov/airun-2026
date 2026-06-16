### 1.1 — Wide Theory

#### Why This Matters for You

An architect's job is to turn what the team knows — constraints, system shape, decisions, quality targets — into **materials** the rest of the team can use: diagrams, decision records, requirements, context documents, integration contracts. In AI-native delivery those same materials become the input your AI tools read. Stuck in a slide deck, a wiki behind a login, or someone's head, they are invisible to a tool — and the tool produces garbage.

Here's the twist: architecture is what AI agents are *worst* at — it needs long-range coherence and reasoning about constraints nobody wrote down. Yet architecture artefacts are the most undersupplied, so that gap is where structuring context pays off most. The architect's defining move at L3 is to mine and structure that context so every *other* role's AI tools get more accurate.

This module walks the four materials in the order an architect hits them on any engagement: discovering what exists (4.1), structuring the solution (4.2), recording decisions (4.3), and setting measurable non-functional budgets (4.4). For each you get what it is, how teams build it traditionally, and how it changes once AI consumes it.

You do not need to become an architect. You need to recognise these materials, know what "good" looks like, and understand why your AI tools depend on them.

#### Goal

Recognise the four architectural materials that feed AI-native delivery — discovery, solution structure (diagrams + boundaries), decision records, and NFR budgets — tell the traditional approach apart from the AI-native one for each, spot when a material is missing or broken, and tell an architect what you need and why.

#### Time

~50 min.

#### Audience

All learners — every role that consumes an architect's materials: consultants, PMs/BAs, designers, engineers, QA, data, infrastructure, security, delivery, and management. Architects can read this as a refresher; the specialist depth is in §1.2.

#### Prerequisites

Onboarding, Fundamentals, Consulting & SME, PM/BA, and Design completed. Helpful inputs to have on hand: the Meridian brief (Case A) and the redesigned journey plus agent-ready handoff carried forward from Design. Every term used here is defined on first use; no prior architecture background is assumed.

#### Must Cover

> **Architecture produces the materials your AI tools consume — context, diagrams, decisions, budgets. If it's not in the repo in a structured format, it doesn't exist for an agent.**

Four foundational activities, in the order an architect hits them on any engagement:

- **Discovery (4.1)** — surfacing what the team "knows" but never wrote down into a four-layer context pack agents (and new joiners) can read.
- **Solution structure (4.2)** — diagrams-as-code (C4) and integration boundaries, with MCP as the contract that tells an agent its reach and Skills as the reusable procedures it loads.
- **Decisions / ADRs (4.3)** — recording what was decided and why as agent-readable constraints, not wiki pages nobody reopens.
- **NFR budgets (4.4)** — turning "should be fast" into numbers with an enforcement chain behind them.

#### Key Messages / Ideas

- **Discovery comes first, and "if it's not in the repo, it doesn't exist for agents."** Before any diagram or decision, the architect surfaces tribal knowledge into a structured context pack; the AI-native version of every material is version-controlled and lives in the repo where the downstream role-agent that needs it can read it.
- **Solution structure lives as diagrams-as-code, with boundaries as explicit contracts.** Mermaid/C4 in the repo (not PNGs in slides) lets agents parse and update it, and an MCP-style boundary contract tells an agent its reach so it can't go rogue through ignorance. A Skill packages the reusable *how-to* procedures alongside it — MCP for reach, a Skill for the procedure.
- **A decision record captures what, why, and what was rejected — with an Agent-Readable Summary.** The summary line is what turns a wiki page nobody reopens into a constraint an agent applies, so it stops re-proposing options the team already rejected.
- **An NFR is a number with an enforcement chain, not a wish.** "Should be fast" becomes "p95 < 3 s," backed by a fitness function and a CI gate; cost and quality are the new budget families AI features add.
- **Pick the simplest shape that fits.** Most of a system is still plain code; an automation or a workflow usually beats an agent, and *multi*-agent is a smell to justify — and the shape you choose is itself an ADR.

#### Structure (Per-topic context blocks)

Each block elaborates one topic from the list above — the material, its traditional form, and how it shifts once AI consumes it.

![The four architect materials and how each shifts from its traditional, AI-opaque form to its AI-native, repo-resident form — discovery (tribal knowledge → a four-layer context pack), solution structure (slide PNGs and "ask Team B" → diagrams-as-code and boundary contracts), decisions (a wiki page → an ADR with an Agent-Readable Summary), and NFR budgets ("should be fast" → a number with an enforcement chain)](diagrams/materials-trad-vs-ai-native.svg)

**Two jobs, one role.** Everything below is job one — the materials an architect produces on *any* project. A second job starts when the product itself ships AI features: designing the agent runtime, its boundaries, the knowledge layer it retrieves from, how its output is evaluated, and what it may cost. That is specialist architecture — Deep Theory (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`) covers it; this Wide path stays on the materials every role needs to recognise.

##### Block 1 — Discovery (4.1)

**What is this activity?** The architect's first job on any engagement: surface what the team "knows" but never wrote down, so AI agents (and new joiners) can consume it. Discovery produces a **context pack** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) — the structured set of constraints, dependencies, and assumptions every downstream tool needs before it can help.

**In this topic you will:**
- Name the two types of context (architecture vs engineering) and the four layers the context document is written in (business, product, engineering, regulatory).
- Explain why implicit constraints are the biggest risk to AI-assisted delivery.
- Recognise when a context pack is missing and know what to ask for.
- Identify which three stakeholder types to interview and what each provides.
- Identify which context layer your own role's AI tools depend on.

**The traditional way.** Tribal knowledge lives in people's heads. "We never deploy on Fridays." "The payment service has a 5-second timeout that can't be changed." "Team B owns that microservice and changes take 2 sprints." None of this is written anywhere an AI tool can find it.

**The AI-native way.** Implicit constraints are captured as structured text in the repository. An AI agent can read them before generating code, writing tests, or proposing designs.

| Context type | What it contains | Example |
|---|---|---|
| **Architecture context** | Business constraints, team boundaries, deployment rules, regulatory requirements | "PCI data must not leave the payment trust boundary" |
| **Engineering context** | Repository map, code patterns, dependency graphs, naming conventions, rule files | `CLAUDE.md` with "use PostgreSQL, never MongoDB" |

**Two types, four layers.** The two context *types* above tell you *who consumes* the context — architects vs coding agents. When you sit down to write the document, you split it into four *layers* instead — the layers a brief speaks in. The architecture context becomes three: **business** (revenue, stakeholders, success measures), **product** (customer surfaces, channels, user moments), and **regulatory** (each named regulation and its architectural implication). The engineering context is the fourth, the **engineering** layer (repo map, stack, dependency graph). Those four — business / product / engineering / regulatory — are what you mine in K 4.W.1: the type split says who reads it, the layer split says how to structure it.

![The four-layer context document — architecture context splits into business, product, and regulatory layers; engineering context is the engineering layer; the two-type split shows who consumes each (architects vs coding agents)](diagrams/context-four-layers.svg)

**Who reads which layer.** Each layer feeds a *specific* downstream AI tool — the pack isn't read by "an agent" in the abstract, but by the agent standing in for a particular role:

| Context layer | Feeds the AI tool used by | So it can |
|---|---|---|
| Business + product | BA / PM, and QA | draft requirements, stories, and test plans that track the real goals |
| Engineering (repo map, patterns, rule files) | Engineers | build to the existing structure and conventions |
| Regulatory | Security and compliance reviewers | check trust boundaries and where regulated data may flow |

So the practical question for *you* is: **which layer does my role's AI tool depend on, and is it actually in the repo?** When a QA agent writes thin tests, the missing input is often the business and product context an architect never structured.

**Why you care.** Every time you ask an AI tool to generate code, propose a design, or draft a test, it makes implicit decisions from whatever context it can see. With no structured context pack, it:
- writes code using a library the team banned six months ago,
- proposes a deployment pattern that breaks a regulatory constraint nobody wrote down,
- builds a service that overlaps one Team B already owns.

**The quality test for any context artefact:** *"Could an AI agent ingest this artefact directly and produce measurably better output than without it?"* If the answer is no, the context is not structured enough.

**Who to interview.** Discovery runs in parallel with business and technical discovery tracks — not sequentially. Three stakeholder types feed the context pack:

| Stakeholder | What they provide | When to involve them |
|---|---|---|
| **Platform / enterprise architects** | Where this system sits in the organisation; general policies, security rules, data governance, decision-making process for changes | Start of discovery; revisit before finalising constraints |
| **Domain / technical owners** | Deep knowledge of the specific platform or application; the people who can validate your understanding and challenge your improvement ideas before you take them to decision-makers | Core of discovery; best sounding-board for proposed changes |
| **Technical specialists** (analysts, engineers, modellers) | Specific topics — one service, one pipeline, one integration point | Ad-hoc, as questions arise |

**Discovery outcomes.** A complete discovery produces:
1. A **context pack** — current architecture in structured text (constraints, dependencies, boundaries, rule files).
2. A **challenge list** — key bottlenecks, risks, and gaps identified against the business/technical objectives.
3. An **architecture map** — diagram of current state, ideally as Mermaid in the repo (see Block 2).

Without the challenge list, the context pack is a description, not a diagnosis.

**Risk analysis starts at discovery.** The challenge list is where architecture risk analysis begins — not the pre-mortem (K 4.W.8), which stress-tests a design you've already drawn. A discovery-time risk is a structured entry: the risk, the architectural area it threatens, its likelihood, and its blast radius if it lands. For Meridian: *"SAP ECC serves inventory in batch, not real time (likelihood: high; blast radius: phantom-stock cancellations across click-and-collect)."* Surfaced before any diagram is drawn, these shape which options you generate; the pre-mortem later tests whether the option you chose survives them.

**Check your understanding**
1. Name one implicit constraint on your current project that is not written anywhere a tool could read.
2. Why does the architect mine context *before* drawing any diagrams?
3. Which stakeholder type is the best person to validate a proposed improvement before it reaches decision-makers?
4. A discovery pack has an architecture map and constraints but no challenge list. What is missing and why does it matter?

**Recap**
- Discovery produces three outputs: context pack (constraints + dependencies), challenge list (bottlenecks + risks vs objectives), architecture map (current state diagram).
- Discovery runs in parallel with business/technical tracks — not as a separate phase.
- Three stakeholder types: platform architects (policies, decisions), domain owners (deep knowledge, validation), technical specialists (ad-hoc topics).
- Architecture context = the business / product / regulatory layers; engineering context = the engineering layer (code/repo/dependency structure) — together the four-layer context document the katas build.
- If it's not in the repo in a structured format, it doesn't exist for AI agents.
- The quality test: would an AI agent produce measurably better output with this artefact?
- Each layer feeds a specific downstream role-agent — business + product → BA/QA, engineering → engineers, regulatory → security; ask which layer your own role's AI tool needs.

**Key terms:** Architecture Context Pack, engineering context, implicit constraint.

---

##### Block 2 — Solution Structure (4.2)

**What is this material?** A visual and textual representation of how parts of a system relate — services, data flows, boundaries, dependencies, and integration points. Architects produce these so the team can reason about the system without reading all the code.

**In this topic you will:**
- Distinguish a diagram-in-a-slide from a diagram-as-code.
- Name why image-based diagrams are an unreliable source of truth for AI tools.
- Recognise Mermaid / D2 / PlantUML syntax at a glance.
- Distinguish "ask Team B" from a structured integration contract.
- Recognise MCP (Model Context Protocol) as the standard agents use to discover and use external tools and context — and where boundaries get expressed.
- Choose the simplest shape — standard service, automation, workflow, or agent — for an AI feature.

---

**Part A — System Diagrams**

**The traditional way.** Someone draws boxes and arrows in Visio, Lucidchart, or a PowerPoint slide; it lives in a shared drive or a wiki page. Within two weeks it is out of date, within two months nobody trusts it, and new team members who ask "is this still accurate?" get a shrug.

**The AI-native way.** The diagram is written as code — Mermaid, D2, or PlantUML — and lives in the repository next to the system it describes. An AI agent can:
- **Generate** an initial diagram by mining the codebase (reading imports, configs, deployment files).
- **Read** the diagram to understand system boundaries before generating code.
- **Update** the diagram when the system changes (a new service, a changed dependency).

```mermaid
graph LR
    subgraph "Traditional"
        V["Visio / PowerPoint"] --> PNG["PNG in wiki"]
        PNG --> STALE["Stale in 2 weeks"]
    end
    subgraph "AI-native"
        CODE["Mermaid in repo"] --> AGENT["Agent reads it"]
        AGENT --> ACCURATE["Always current"]
    end

    style V fill:#c62828,color:#fff,stroke:#7f0000
    style PNG fill:#c62828,color:#fff,stroke:#7f0000
    style STALE fill:#c62828,color:#fff,stroke:#7f0000
    style CODE fill:#2e7d32,color:#fff,stroke:#1b5e20
    style AGENT fill:#2e7d32,color:#fff,stroke:#1b5e20
    style ACCURATE fill:#2e7d32,color:#fff,stroke:#1b5e20
```

**Side-by-side:**

| Aspect | Traditional | AI-native |
|---|---|---|
| Format | PNG / PDF / Visio file | Mermaid / D2 / PlantUML (text) |
| Lives in | Wiki, slide deck, shared drive | Repository, next to the code |
| Updated by | A person who remembers | AI agent + human review |
| Consumable by AI | Unreliably — a vision model can read a screenshot but can't diff, edit, or trust it | Yes — agents parse, diff, and update it |
| Freshness | Weeks to months stale | Refreshed on change |

**Why you care.** When you ask an AI tool "what services does this system have?" or "generate code for the payment flow," the tool needs to know the system shape. If the diagram is a PNG in last month's deck, the tool can't reliably read it. If it is Mermaid in the repo, the tool reads it directly.

**Worked example: Order Management System.** A neutral reference system — read it to see what a good C4 pair looks like. In the C4 katas you produce an equivalent pair on **Meridian** (Case A, the module's reference case): K 4.W.3 draws the L1 + L2, and K 4.W.4 adds the runtime sequence and dependency views.

*C4 L1 — System Context (who uses the system and what external systems surround it):*
```mermaid
graph LR
    subgraph people [" "]
        customer("👤 Customer<br/>Places and tracks orders")
        warehouse("👤 Warehouse Staff<br/>Marks orders as dispatched")
        finance("👤 Finance Team<br/>Reconciles transactions & refunds")
    end

    oms["OMS — Order Management System<br/>Handles the full order lifecycle"]

    subgraph external [" "]
        stripe("Stripe<br/>Payment authorisations & refunds")
        sap("SAP ERP<br/>Real-time inventory data")
        fedex("FedEx API<br/>Shipping rates & tracking")
        sendgrid("SendGrid<br/>Transactional emails")
    end

    customer -->|"HTTPS"| oms
    warehouse -->|"HTTPS"| oms
    finance -->|"HTTPS"| oms
    oms -->|"authorise & capture"| stripe
    stripe -.->|"payment webhooks"| oms
    oms -->|"check inventory"| sap
    oms -->|"submit shipment"| fedex
    fedex -.->|"tracking webhooks"| oms
    oms -->|"send emails"| sendgrid

    style oms fill:#1565c0,color:#fff,stroke:#0d47a1
```

*C4 L2 — Container View (what must be running for the system to work):*
```mermaid
graph LR
    subgraph people [" "]
        customer("👤 Customer")
        warehouse("👤 Warehouse Staff")
        finance("👤 Finance Team")
    end

    subgraph oms ["Order Management System"]
        web["Customer Web App<br/>Next.js / React"]
        admin["Admin Portal<br/>React"]
        api["Order API<br/>Node.js / Express"]
        worker["Fulfilment Worker<br/>Node.js"]
        db[("Order DB<br/>PostgreSQL")]
        cache[("Cache<br/>Redis")]
        queue[/"Job Queue<br/>SQS FIFO"/]
    end

    subgraph ext [" "]
        stripe("Stripe")
        sap("SAP ERP")
        fedex("FedEx API")
        sendgrid("SendGrid")
    end

    customer -->|"HTTPS"| web
    warehouse -->|"HTTPS"| admin
    finance -->|"HTTPS"| admin
    web -->|"JSON/HTTPS"| api
    admin -->|"JSON/HTTPS"| api
    api -->|"SQL/TCP"| db
    api -->|"Redis"| cache
    api -->|"enqueue (AWS SDK)"| queue
    api -->|"REST"| stripe
    queue -->|"poll (AWS SDK)"| worker
    worker -->|"SQL/TCP"| db
    worker -->|"REST"| sap
    worker -->|"REST"| fedex
    worker -->|"REST"| sendgrid
    stripe -.->|"payment webhooks"| worker
    fedex -.->|"tracking webhooks"| worker
```

Notice: the L1 answers "who interacts with the system and what external systems does it depend on?" The L2 zooms in to answer "what must be running, where does state live, and how do components communicate?" Each level adds one zoom level — never both at once. Notice too the **job queue** between the Order API and the Fulfilment Worker, rather than a direct call. The API drops a job on the queue and returns to the customer at once, so a slow fulfilment step — shipping, inventory reconciliation, email — never blocks the order response, and a burst of orders queues up instead of overwhelming the worker.

![The C4 model's four zoom levels — L1 system context, L2 containers, L3 components, L4 code — each adding one level of detail; L1–L2 are used for all-learner communication, L3–L4 rarely](diagrams/c4-zoom-levels.svg)

---

**Part B — Integration Boundaries**

**What is this material?** A specification of where one system (or agent) ends and another begins — what it can access, what it cannot, and how it connects. Architects define these so that AI agents know their reach.

**The traditional way.** Integration knowledge lives in tribal memory: "Team B owns that service, ask them"; "the payment API has a weird timeout, check with Sarah." A new developer who needs to integrate spends days in Slack channels tracking down endpoints, auth methods, and constraints — and AI tools have zero access to any of it.

**The AI-native way.** Boundaries are written as explicit contracts in the repository. An AI agent can discover what tools and data are available, what security posture applies, and what it must not touch.

The standard for this is **MCP (Model Context Protocol)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`) — think of it as "USB-C for AI tools." It defines how AI agents discover and use external tools and context; the boundaries themselves (read-only vs write, scope, rate limits) are set by how each server is built, not by the protocol:

```mermaid
graph LR
    subgraph "Your AI Tool"
        C["Client"]
    end
    C --> S1["MCP Server: Database<br/>(read-only)"]
    C --> S2["MCP Server: CI/CD<br/>(trigger pipelines)"]
    C --> S3["MCP Server: Docs<br/>(search knowledge)"]

    style S1 fill:#e8f5e9
    style S2 fill:#fff3e0
    style S3 fill:#e1f5fe
```

**What a boundary contract specifies:**

| Element | Traditional (tribal) | AI-native (contract) |
|---|---|---|
| What can be accessed | "Ask Sarah" | Explicit tool list with parameters |
| Security level | "Be careful with that one" | Read-only / write / destructive — per tool |
| Rate limits | "Don't hammer it" | 100 req/min, documented |
| What's off limits | "Don't touch production" | Scope boundary: "MUST NOT write to production DB" |
| Who owns it | "Team B, I think" | Named owner + escalation path |

**Why you care.** When an AI agent acts on your behalf — writing code, running tests, deploying — it needs to know what it can and cannot do. Without boundary contracts:
- An AI code-generation tool might try to call an API that requires special auth.
- An AI test tool might hit a production database instead of staging.
- An AI deployment tool might trigger a pipeline it shouldn't touch.

Boundaries prevent AI tools from "going rogue" — not through malice, but through ignorance.

---

**Part C — Reusable Procedures: Skills**

**What is this material?** A boundary contract tells an agent *what it can reach*. An **Agent Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#agent-skill`) — a *Skill* for short — tells it *how to do a recurring task well*. Where an MCP server hands the agent a capability — read this database, trigger that pipeline — a Skill hands it a procedure: a reusable instruction pack the agent pulls in when a task matches it.

![Two ways to equip an agent — an MCP server packages capabilities and data (the agent's reach: read a database, trigger a pipeline); an Agent Skill packages procedures and instructions (a reusable how-to loaded on demand, e.g. how the team reviews a PR). Prompt content is the one-off third primitive, left to specialist depth.](diagrams/mcp-vs-skill.svg)

In the emerging standard, a Skill is a folder with a `SKILL.md` file — a name, a one-line *"use me when…"* description the agent reads to decide whether the task fits, and a body of steps it loads only when needed. "How we review a pull request here," "how we write an ADR on this project," "our incident runbook" — each written once, then loaded by any agent that hits that task.

| | Traditional | AI-native |
|---|---|---|
| Where the procedure lives | a senior's head, or a wiki page nobody reopens | a `SKILL.md` in the repo, version-controlled |
| Reuse | re-explained per person, per task | written once, loaded by every agent that needs it |
| Who sanctions it | whoever answers first in Slack | the architect decides what is standard enough to be a shared Skill |

**Why you care.** A Skill is shared infrastructure, not a personal snippet. When your team keeps re-explaining the same procedure to an AI tool, that procedure wants to be a Skill — and the architect decides what is standard enough to sanction as one, versus a one-off prompt you paste for a single task. The rule of thumb to recognise: **MCP for capabilities and data; a Skill for procedures and instructions.** (The Final Kata in this module has you package your own architecture role-agent as exactly this kind of Skill.) The full three-way choice — MCP server vs Skill vs prompt content — is specialist depth in Deep Theory.

---

**Part D — Choosing the shape of an AI feature**

Before any diagram, there is a prior decision: *what shape should this feature even be?* The AI era added options, and reaching for the fanciest one is the common mistake. Four shapes, simplest first:

| Shape | What it is | Reach for it when |
|---|---|---|
| **Standard service** | plain deterministic code, no large language model (LLM) | the rules are known and fixed — still most of the system |
| **Automation** | one scripted LLM call in a fixed place | a single step needs language understanding (classify, extract, summarise) |
| **Workflow** | LLM steps chained in a fixed, named order | the path is known but several steps need judgement |
| **Agent** | the model chooses the steps at run time | the path genuinely cannot be known in advance |

The rule of thumb: **pick the simplest shape that fits, and treat reaching for an agent — or worse, for *multi*-agent — as a choice to justify, not a default.** A workflow you can read top to bottom beats an agent you have to debug at 3 a.m. The shape itself is an architecture decision, so it earns an ADR (Block 3).

![The four shapes of an AI feature as an escalation ladder — standard service (plain deterministic code, no LLM) at the base as the default, then automation (one scripted LLM call), then workflow (LLM steps in a fixed order), then agent (the model chooses steps at run time) at the top; climb to a higher shape only when the one below genuinely can't do the job, treating an agent or multi-agent as a choice to justify](diagrams/ai-feature-shapes.svg)

---

**Check your understanding**
1. You find a system diagram in a PowerPoint from 3 months ago. What two problems does this create for AI tools?
2. Name one diagramming-as-code format.
3. In the OMS L2 diagram, what is the purpose of the SQS FIFO queue? Why is it not drawn as a direct call from Order API to Fulfilment Worker?
4. Name one integration on your current project where the boundary knowledge lives in someone's head.
5. What is the risk when an AI agent has no boundary information?

**Recap**
- Diagrams-as-code (Mermaid, D2, PlantUML) live in the repo and AI can read them.
- Image-based diagrams in slides or wikis are an unreliable source of truth — a vision model may read a screenshot, but agents can't diff, update, or trust it.
- The architect's job is to keep diagrams in a format both humans and agents can consume.
- C4 has 4 levels: L1 (people + external systems), L2 (containers), L3 (components), L4 (code). Use L1–L2 for all-learner communication; L3–L4 rarely.
- Integration boundaries define where one system ends and another begins.
- Traditional: tribal knowledge. AI-native: explicit contracts in the repo.
- MCP is the emerging standard for AI agents to discover available tools and their constraints.
- A Skill packages a reusable procedure (a `SKILL.md` the agent loads on demand) — MCP gives an agent its reach, a Skill gives it a repeatable *how-to*; the architect decides what is standard enough to be a shared Skill.
- An AI feature has a *shape* — standard service, automation, workflow, or agent. Pick the simplest that fits; an agent (and especially multi-agent) is a choice to justify, not a default.

**Key terms:** diagram-as-code, Mermaid, system diagram, C4 model, integration boundary, MCP, scope boundary, boundary contract, Agent Skill.

---

##### Block 3 — Decisions / Architecture Decision Records (4.3)

**What is this material?** A short document that captures *what* was decided, *why*, and *what alternatives were rejected*. Architects write these so the team (and now AI agents) don't accidentally undo past decisions. The collection of all **ADRs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`) for a project is called an **Architecture Decision Log (ADL)** — the complete audit trail of every significant architecture choice.

**In this topic you will:**
- Name the four sections of a decision record.
- Distinguish a wiki-style decision from an agent-readable one.
- Explain why your AI tools repeat mistakes when decisions are not recorded.
- Identify which events should trigger a new ADR.

**When to write an ADR.** Not every choice needs a record — only architecturally significant ones. Write a new ADR when a decision:
- Alters an externally visible system property (API contract, data format, authentication mechanism)
- Directly influences a high-priority quality attribute (latency, cost, security, availability)
- Adds or removes a dependency (new library, external service, message broker)
- Changes the general structure of the system (adding a service, splitting a module)
- Accepts strategic technical debt ("we know this is wrong; here's why we're doing it")
- Forces developers to change their approach (new pattern, new tooling, new process)

If none of these apply, you don't need an ADR.

**The traditional way.** Someone writes "we chose Kafka for performance" in a Confluence page. The page sits in a wiki folder nobody visits. Two months later, a developer (or an AI agent) picks RabbitMQ because "it's simpler." Three days of rework follow. The decision existed — but not where anyone (or anything) could see it at the moment of choice.

**The AI-native way.** The decision lives as structured markdown in the repository, next to the code it constrains. It follows the ADR format (Architecture Decision Record), with one critical addition: an **Agent-Readable Summary** — one or two sentences written specifically so an AI tool can parse and apply the constraint.

**Traditional decision (wiki paragraph):**
> "After discussing options in the architecture meeting, we decided to go with Kafka for our event streaming needs because of its performance characteristics and our team's familiarity with the tool."

**Agent-readable decision (ADR in repo):**
```markdown
# ADR-007: Use Kafka for all event streaming

## Status
Accepted  <!-- Lifecycle: proposed → accepted | rejected | revoked -->

## Decision
We will use Apache Kafka for all event publishing and consumption.

## Alternatives Considered
1. RabbitMQ — rejected: insufficient throughput at our scale (>50K msg/s)
2. AWS SQS — rejected: vendor lock-in conflicts with multi-cloud strategy

## Consequences
- Positive: proven at scale, team expertise exists
- Negative: operational complexity, requires dedicated cluster management

## Agent-Readable Summary
All event publishing uses Kafka. Do not introduce alternative message brokers.
Any new event-driven feature must use the shared Kafka cluster at kafka.internal:9092.
```

![Anatomy of an agent-readable ADR — its four standard sections (Status with the proposed→accepted→revoked lifecycle, Decision, Alternatives Considered with the reason each was rejected, and Consequences) plus the one critical addition, the Agent-Readable Summary, highlighted as the line that turns a document for humans into a constraint an AI tool parses and applies](diagrams/adr-anatomy.svg)

**Why you care.** Every time your AI tool generates code, drafts a spec, or proposes a design, it makes implicit technology choices. Without decision records in its context, it keeps proposing alternatives the team already rejected — review cycles, rework, frustration. The Agent-Readable Summary line is what turns a "document for humans" into a "constraint for agents."

**ADR status lifecycle.** Every ADR has a status field:
- **Proposed** — under discussion, not yet committed.
- **Accepted** — committed; the team builds to this constraint.
- **Rejected** — considered but not adopted (still worth keeping — future teams need to know why).
- **Revoked** — was accepted but superseded by a new decision; never delete it — mark it revoked and link to the successor.

This is the immutability rule: once accepted, an ADR is not edited. If the decision changes, write a new ADR that supersedes the old one and link the two.

![The ADR status lifecycle — proposed branches to accepted or rejected; an accepted ADR is never edited and can only be revoked by a new superseding ADR that links back to it](diagrams/adr-status-lifecycle.svg)

**Design pattern suggestions.** ADRs also capture *pattern decisions* — the architect recommends a design pattern (e.g., CQRS for read-heavy workloads, Circuit Breaker for external calls, Strangler Fig for migrations) and the ADR records *why* it fits this context, so an AI tool generating code in that area follows the pattern rather than inventing its own structure.

**The patterns you'll place in K 4.W.6.** The Pattern Recommendations kata hands you nine candidate patterns and asks you to place each on the architecture or reject it. You don't implement them — you recognise each well enough to accept or refuse it. One line apiece:

| Pattern | What it is | When it fits |
|---|---|---|
| Strangler Fig | Move traffic from a legacy system to its replacement incrementally | A phased migration with no Big-Bang cutover |
| Outbox | Write the event to a DB table in the same transaction as the state change, then publish it | Reliable event publishing without distributed transactions |
| Saga | Run a multi-step business transaction as local steps with compensations | Cross-service workflows that can't share one DB transaction |
| Bulkhead | Isolate resources (pools, pods) so one failure can't sink the rest | Keeping one tenant, region, or dependency from starving the others |
| Circuit Breaker | Stop calling a failing dependency and fail fast until it recovers | External calls that time out or cascade |
| BFF (Backend for Frontend) | A tailored API layer per client surface | Web / mobile / POS surfaces with diverging shapes |
| Pipe & Filter | Chain independent, testable processing stages | Request pipelines (every LLM call included) you want to instrument per stage |
| Event Sourcing | Persist state as an append-only log of events | Audit trails and replay for high-stakes decisions |
| CQRS | Separate the read model from the write model | Read-heavy workloads where reads and writes scale differently |

How these patterns mutate for AI-native systems is covered in Deep Theory §4.7.9 (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

**Check your understanding**
1. Your team decided to use PostgreSQL over MongoDB six months ago. Where should that decision live so an AI tool respects it?
2. What is the difference between a decision record and meeting notes?
3. Name three events that should trigger a new ADR. Name two that should not.
4. A senior developer wants to rewrite ADR-012 because the context has changed. What is the correct approach?

**Recap**
- A decision record captures what, why, and what was rejected — not only the conclusion.
- The collection of all ADRs is the ADL (Architecture Decision Log) — the project's decision audit trail.
- In AI-native delivery, the record lives in the repo as structured markdown, not in a wiki.
- Every ADR has a status: `proposed → accepted | rejected | revoked`. Accepted ADRs are never edited; they are revoked by a newer ADR.
- The Agent-Readable Summary is the line that turns documentation into constraint.
- Pattern decisions (which design pattern to use where) belong in ADRs too.
- Write an ADR when a decision alters an external property, changes a quality attribute, adds/removes a dependency, or forces a structural change.

**Key terms:** ADR, ADL, Agent-Readable Summary, decision record, design pattern.

---

##### Block 4 — Non-Functional Requirements / NFR Budgets (4.4)

**What is this material?** A concrete number that defines how fast, how cheap, how reliable, or how good a feature must be. Architects set these budgets so the team builds to a measurable target instead of guessing.

**In this topic you will:**
- Name the four core requirement families that matter for AI features (latency, cost, quality, reliability) — plus security & compliance as a fifth quality-attribute budget.
- Distinguish a wish ("should be fast") from a budget ("p95 < 3 s").
- Explain why AI features need cost and quality budgets that traditional systems did not.

**The traditional way.** Someone says "performance should be fine" in a meeting. Nobody writes a number. Six weeks into production, the feature responds in 28 seconds at the 99th percentile and nobody notices — because there is nothing to compare against. Or: an AI feature costs a few dollars per request — fine in a demo, ruinous at production volume — and nobody realises until the monthly bill arrives.

**The AI-native way.** Every AI feature gets a written budget with concrete numbers:

| Family | The wish (traditional) | The budget (AI-native) |
|---|---|---|
| **Latency** | "Should be fast" | p95 < 3 s for user-facing; p95 < 30 s for background |
| **Cost** | "Don't spend too much" | < $0.05 / request; < $500 / day total |
| **Quality** | "Should be good" | > 85% on eval rubric; < 5% hallucination rate |
| **Reliability** | "Should be reliable" | 99.5% uptime; < 2% error rate; fallback within 5 s |
| **Security & compliance** | "Must be compliant" | 100% of EU card payments complete PSD2 SCA; 0 PII fields outside the PCI trust boundary; data-residency check passes in CI |

**Why AI features are different.** In traditional systems, if the code is correct, the output is correct. In AI systems (anything with an LLM), the output varies every time. This creates two new budget families that traditional systems rarely needed:
- **Cost** — LLM calls cost money per request. Without a ceiling, bills surprise everyone.
- **Quality** — output is non-deterministic. Quality is now a statistical property you measure and enforce, like latency.

**Security & compliance is a budget too.** Regulatory and trust-boundary constraints (PSD2 SCA on EU payments, PCI scope, GDPR data residency) get waved at in prose and silently violated in practice. Stated as a budget — "100% of EU card payments complete SCA"; "0 PII fields leave the PCI trust boundary"; "data-residency check passes in CI" — they become testable like any other quality attribute. The specialist treatment of trust boundaries, PII flow, and the controls that enforce these budgets is in Deep Theory §4.7.10 — Security & Safety Architecture (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

**The enforcement chain.** A budget without enforcement is a wish. The chain that makes it real:

```
Written budget → Automated check (fitness function) → CI gate or runtime alert
```

Example: "p95 < 3 s" → a load test runs on every PR → the PR is blocked if latency exceeds 3 s.

![The NFR enforcement chain — a written budget feeds an automated check (fitness function), which feeds a CI gate or runtime alert; if any link is missing, the budget is fiction](diagrams/nfr-enforcement-chain.svg)

**Why you care.** If you build or test an AI feature — engineer, QA, PM, anyone — you need to know: *what number am I building toward?* Without a budget you can't test effectively, optimise meaningfully, or know when the feature is "done." If the architect hasn't provided budgets, ask for them.

**Check your understanding**
1. Write a one-line budget for an AI chatbot's latency, cost, and quality.
2. Why is "quality" a budget concern for AI features but not for traditional CRUD APIs?

**Recap**
- A budget is a number with units. Everything else is a wish.
- Five families: latency, cost, quality, reliability, and security & compliance. Cost and quality are new for AI features; security & compliance is the one teams most often state in prose instead of as a number.
- Budget → automated check → enforcement. If any link is missing, the budget is fiction.

**Key terms:** NFR budget, latency budget, cost ceiling, quality threshold, compliance budget, fitness function.

---

##### EPAM Technology Copilot — the tool behind these materials

Blocks 1–4 describe *what* an architect produces: discovery, solution structure, decisions, NFR budgets. [EPAM Technology Copilot](https://epa.ms/copilot) is EPAM's official tool for producing them. It mines the context an engagement starts from, generates the architecture materials on that context, and exposes the result so every other role's AI tools can read it — continuous context mining and AI-assisted architecture in one workspace.

**What it produces.** Give it the documents and URLs an engagement already has — an RFP, requirements, call transcripts, existing architecture and engineering docs — and it mines and generates four context sets:

| Context it builds | What's in it | Roles that consume it |
|---|---|---|
| **Business** | client business drivers, business goals with their KPIs, in-scope business capabilities | Architects, Delivery Managers, QA Architects, Business Analysts |
| **Product** | functional and non-functional requirements | Architects, Business Analysts, QA Engineers, Software Engineers |
| **Architecture** | quality attributes & metrics, architecture decisions and ADRs, solution-architecture strategy, architecture diagrams (with DSL), governance recommendations per team role | Architects, QA Architects & Engineers, System & DevOps Engineers, Security Engineers |
| **Engineering** | an agentic team bundle wired to the other three contexts | Software Engineers (spec-driven development from step one) |

These four contexts line up with this module's four material topics: Business + Product are the discovery layers of Block 1; Architecture covers solution structure (Block 2), decisions (Block 3), and NFR budgets (Block 4) in one pass; Engineering hands the build straight to coding agents. It works in both time directions — it generates the **AS-IS** architecture of the current system and the **TO-BE** target architecture, each with its solution-architecture strategy, quality attributes and metrics, and governance recommendations.

![EPAM Technology Copilot turns engagement inputs (RFP, requirements, call transcripts, existing architecture and engineering docs) into four generated context sets — Business and Product (the discovery layers of Block 1), Architecture (solution structure, decisions, and NFR budgets, Blocks 2–4 in one pass), and Engineering (an agentic team bundle that hands the build to coding agents) — produced in both AS-IS and TO-BE directions](diagrams/technology-copilot-contexts.svg)

Beyond generating context, it assesses the quality of an existing architecture document, runs a Rapid EngX Assessment of a project, and supports presales work.

**How the context reaches your tools — MCP.** Technology Copilot is built around a shared workspace where the team co-works, and the mined context plus every generated outcome is exposed through an **MCP server** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-server`) — the boundary contract from Block 2. That is what makes it more than a document generator:

- A Business Analyst pulls the Business and Product contexts into CodeMie — or any MCP-aware tool — for requirements and gap analysis.
- QA Architects and Engineers, System and DevOps Engineers, and Security Engineers read the Architecture context (quality attributes, metrics, governance recommendations) the same way.
- Software and System Engineers load the engineering context — the agentic team bundle — directly in the IDE. They start spec-driven development against all the other contexts in one step, and build a POC or do regular development without re-explaining the system to a coding agent.

Any role can re-mine any part of the context by adding more documents or URLs, so the context pack gets more complete as the engagement goes on.

![How Technology Copilot's shared workspace reaches every role's AI tools through one MCP server — a Business Analyst pulls the Business and Product contexts into CodeMie or any MCP-aware tool; QA, system, DevOps, and Security engineers read the Architecture context; software and system engineers load the Engineering bundle in the IDE for spec-driven development — and any role can re-mine by adding more documents or URLs](diagrams/technology-copilot-mcp.svg)

**Why you care.** This is how the module's four materials get produced in practice. Instead of writing the context pack, the C4, the ADRs, and the NFR table by hand and one at a time, the architect gives Technology Copilot what already exists, reviews and corrects what it generates, and the output goes where every downstream role's AI tools can read it. The judgment stays human — the tool drafts the materials; the architect still decides which option, which trust boundary, which budget.

**Key terms:** EPAM Technology Copilot, AS-IS / TO-BE architecture, agentic team bundle.

---

#### Anti-Patterns

- Starting design before discovery — drawing diagrams without knowing the constraints that shape them, so the design unravels the first time a hidden constraint surfaces.
- Diagrams as PNGs in slide decks instead of code in the repo — an AI tool can't reliably read them, so it generates against a system shape it has to guess at.
- Decision records buried in wikis nobody opens — the AI keeps re-proposing options the team already rejected, and the rework lands every review cycle.
- NFR budgets without numbers ("should be fast") — nothing fails when the feature is slow, so the regression ships unnoticed.
- Integration knowledge as tribal memory instead of contracts — an agent calls the wrong endpoint or hits production because nothing told it where the boundary is.
- Context packs that exist but aren't structured enough for an AI agent to consume — the tool falls back to its own defaults, so the pack buys no accuracy.

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- Explain why discovery must precede design and name the two context types (architecture + engineering).
- Name the architect's core materials (context pack, system diagrams, decision records, NFR budgets, integration boundaries) and distinguish the traditional from the AI-native version of each.
- Explain why slide-deck diagrams, wiki-only decisions, and unlabelled integration contracts are unreliable inputs for AI tools.
- Recognise the two ways an agent gets what it needs — MCP for capabilities and data, a Skill for reusable procedures — and know which to ask for.
- State a concrete budget for latency, cost, quality, reliability, and security & compliance for an AI feature.
- Articulate to an architect what specific materials they need, in what format, and why.
- Identify which context layer their own role's AI tools should consume.
- Name the four shapes of an AI feature — standard service, automation, workflow, agent — and pick the simplest that fits.
- Recognise that a product containing AI features needs its own architecture (agent runtime, integration boundaries, knowledge layer, evaluation, cost) — the specialist job covered in Deep Theory.

![Wide Theory recap card — the module's one mental model (architecture produces repo-resident materials AI tools consume; if it's not in the repo in a structured format it doesn't exist for an agent) above its five key messages: discovery first into a version-controlled context pack; solution structure as diagrams-as-code plus boundary contracts (MCP for reach, a Skill for procedure); a decision record whose Agent-Readable Summary makes it a constraint; an NFR as a number with an enforcement chain; and picking the simplest feature shape (service, automation, workflow, or agent) rather than defaulting to an agent](diagrams/architect-materials-recap.svg)
