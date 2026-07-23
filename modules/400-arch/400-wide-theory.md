### 1.1 — Wide Theory

#### Why this matters for you

Any AI tool doing project-specific work relies on architecture materials before it can help well. It needs context, diagrams, decisions, budgets, and boundaries. An architect turns the team's constraints, system shape, and quality targets into those usable materials.

AI-native delivery raises the stakes. A coding agent can read a Markdown decision, a Mermaid diagram, or a budget in YAML. It cannot reliably use a constraint hidden in a slide deck, a locked wiki, or someone's head.

Architecture work is a weak spot for AI agents because it requires long-range coherence and explicit constraints. An agent can produce a plausible local answer that breaks the wider system.

Yet architecture materials are often the least complete inputs on a project. That makes them one of the best places to improve AI output. Structure the context once, and every downstream role gets a stronger starting point.

That leads to the main idea:

> **Architecture produces the materials your AI tools consume. If a material is absent from an approved, agent-accessible source, the agent will work without it. A version-controlled repository is the default source for this course.**

Here, **approved** means governed by the project. **Authorised** means the tool identity has explicit access. Agent accessibility never replaces permission checks.

A strong set of architecture materials improves the work of Product, Design, Engineering, QA, Security, and Operations. With a weak set, downstream tools may fill the same gaps repeatedly.

You do not need to become an architect in this Wide path. You need to recognise these materials, spot when they are missing, and ask for the right one.

#### Goal

After this Wide Theory, you can recognise how discovery, solution structure, architecture decisions, and non-functional requirement (NFR) work produce five core materials: a context pack, system diagrams, boundary contracts, Architecture Decision Records (ADRs), and enforceable NFRs.

You can distinguish the traditional and AI-native version of each, spot missing input, explain why an AI tool is guessing, and ask an architect for the right material before Engineering starts.

#### Time

~50 min to read the prose, tables, and diagrams; ~90 min if you also complete all checks.

#### Audience

All learners who consume architecture materials:

- consultants;
- project managers (PMs) and business analysts (BAs);
- designers;
- engineers;
- quality assurance (QA);
- data;
- infrastructure;
- security;
- delivery;
- management.

Architects can use this as a refresher. Specialist depth is in Deep Theory (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

#### Prerequisites

Complete these first:

- Onboarding;
- Fundamentals;
- Consulting & SME;
- PM / BA;
- Design.

Helpful inputs:

- the Meridian brief, Case A;
- the redesigned journey from Design;
- the agent-ready handoff from Design.

Load-bearing course terms are defined on first use. Glossary links provide the fuller course definition. Common architecture terms may use their standard industry meaning.

---

#### Must cover

> **Four architecture activities produce five core materials: a context pack, system diagrams, boundary contracts, ADRs, and enforceable NFRs. Put each material in an approved source that both people and authorised agents can access.**

The blocks follow a learning sequence, not a waterfall lifecycle. In practice, discovery, diagrams, decisions, and NFRs iterate together. Quality constraints begin in discovery and shape the solution and its ADRs; enforcement becomes more concrete as the design matures.

- **Discovery (4.1)** — surface what the team knows but has yet to write down. Turn it into a four-layer context pack that agents and new joiners can read.
- **Solution structure (4.2)** — choose the simplest feature shape, draw the system as diagrams-as-code, especially C4, and write integration boundaries as contracts. Use MCP to expose tools and context; use Skills to package reusable procedures and supporting resources.
- **Decisions / ADRs (4.3)** — record what was decided, why, and what was rejected. Add an Agent-Readable Summary so tools can apply the decision.
- **NFR definition and enforcement (4.4)** — define a metric or invariant, target, operating or test conditions, and enforcement path.

---

#### Key messages

- Architecture produces the materials your AI tools consume. If a material is absent from an approved, agent-accessible source, the agent works without it.
- Constraint discovery comes first and keeps iterating; it produces a context pack, a challenge list, and a current-state architecture map, not a one-off phase.
- Every material carries a lifecycle: owner, source and freshness, status, and a review trigger. Without them a correct-looking file goes stale silently.
- Diagrams-as-code (Mermaid, D2, PlantUML) beat slide images, because an agent can parse, diff, and draft updates for them.
- Pick the simplest feature shape that fits: standard service, automation, workflow, then agent. An agent, and especially multi-agent, is a choice to justify.
- Boundaries are separate contracts. MCP delivers tools, resources, and prompts over a protocol; the contract governs identity, scope, limits, ownership, and escalation.
- A Skill packages reusable guidance and supporting files that a compatible agent loads when the task matches.
- A decision record captures what, why, and what was rejected; the course's Agent-Readable Summary turns it into a constraint an agent applies.
- An enforceable NFR entry has six fields — metric or invariant, target, conditions, enforcement, owner, and review trigger — and AI makes per-request cost and statistically evaluated quality first-class constraints.

---

#### Structure

Each block explains one architecture activity and its outputs. It starts with the familiar form, then shows the AI-native shift and the review question a non-architect should ask.

Look for four things as you read:

- what it is;
- how teams usually handle it;
- how it changes when AI tools consume it;
- what a non-architect should ask for.

![Four iterative architecture activities and five core materials — discovery produces a context pack, challenge list, and current-state architecture map; solution structure maintains that map, adds target-state views, and produces boundary contracts; decisions produce ADRs with Agent-Readable Summaries; NFR work produces enforceable requirements](diagrams/materials-trad-vs-ai-native.svg)

**Two jobs, one role.** This Wide Theory covers the first job: materials an architect produces on any project. A second job starts when the product itself contains AI. Then the architect designs the agent runtime, boundaries, knowledge layer, evaluation, fallback path, and cost controls. That specialist job is covered in Deep Theory (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

The five core materials are the organising spine. Discovery produces the current-state architecture map; Solution Structure maintains that system diagram and adds target-state views. A feature-shape choice is recorded in an ADR. Challenge lists and Skills are supporting outputs rather than additional core materials.

##### A material also needs a lifecycle

A correct file can still become dangerous when ownership and freshness are unclear. Every material in this module should carry four operating fields.

| Field | What to record | Typical review trigger |
|---|---|---|
| **Owner** | Named role or person accountable for approval and updates | owner or team boundary changes |
| **Source and freshness** | Source evidence, `last_reviewed`, and expected review cadence | source document, dependency, or regulation changes |
| **Status** | draft / accepted / superseded, or the material's equivalent lifecycle | material passes review or is replaced |
| **Review trigger** | Event that forces re-validation | API, deployment, data-flow, NFR, or trust-boundary change |

The exact lifecycle varies by material. This course's ADR template uses proposed / accepted / rejected / revoked; other templates may use labels such as superseded or deprecated. Diagrams, context packs, boundary contracts, and NFRs still need an owner, a freshness signal, and a review trigger.

---

##### Block 1 — Discovery (4.1)

Architecture starts by making hidden context visible. If the team commits to a target structure first, the design usually bakes in assumptions that discovery would have challenged.

**Discovery** means surfacing what the team knows but has yet to write down.

Discovery produces a **context pack** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`). A context pack is the structured set of constraints, dependencies, assumptions, and rules that downstream tools need.

In this topic you will learn to:

- name two context types: architecture context and engineering context;
- name four context layers: business, product, engineering, regulatory;
- explain why implicit constraints are dangerous for AI-assisted delivery;
- spot a missing context pack;
- name the three stakeholder types to interview;
- identify which layer your role's AI tools need.

###### Traditional discovery

Tribal knowledge lives in people's heads.

Examples:

- “Friday deployments are blocked.”
- “The payment service has a 5-second timeout that cannot change.”
- “Team B owns that microservice. Changes take 2 sprints.”

A human may learn this by asking around. An AI tool sees it only after the team writes it in an accessible source.

###### AI-native discovery

Implicit constraints become structured text in an approved source the agent can access. In this course, the version-controlled repository is the default.

An agent can read them before it:

- generates code;
- writes tests;
- proposes a design;
- checks a regulatory boundary.

Start by separating context by use. Architecture context supports system-level reasoning; engineering context supports codebase-specific work.

| Context type | What it contains | Example |
|---|---|---|
| **Architecture context** | Business and product constraints, system-level assumptions, regulatory requirements | “Cardholder data must stay inside the documented cardholder data environment (CDE).” |
| **Engineering context** | Repository map, code patterns, dependency graphs, naming conventions, service ownership, deployment rules, rule files | `CLAUDE.md` with “use PostgreSQL, never MongoDB.” |

Then structure the document by layer. This second split turns broad context into four sections a tool can address directly.

The two types above tell you what kind of work the context supports. The four layers below tell you how to write it.

| Layer | Plain meaning | Example content |
|---|---|---|
| **Business** | Why the system matters | revenue goal, stakeholder, success measure |
| **Product** | What user and channel it serves | customer surface, user moment, journey constraint |
| **Engineering** | How the system is built and operated | repo map, stack, dependency graph, service ownership, deployment rule, rule file |
| **Regulatory** | What rules shape the system | Payment Card Industry Data Security Standard (PCI DSS), General Data Protection Regulation (GDPR), revised Payment Services Directive (PSD2), strong customer authentication (SCA), data-residency implication |

The architecture context becomes three layers: business, product, and regulatory. The engineering context is the fourth layer. Together they form the business / product / engineering / regulatory context document.

Those four layers are what K 4.W.1 builds.

![The four-layer context document — architecture context supports system-level reasoning across business, product, and regulatory layers; engineering context supports codebase-specific work through the engineering layer](diagrams/context-four-layers.svg)

Each layer feeds a specific downstream tool. Ask which tool needs which layer before you ask for “more context.”

| Context layer | Feeds the AI tool used by | So it can |
|---|---|---|
| Business + product | BA / PM, and QA | draft requirements, stories, and test plans that track the real goal |
| Engineering | Engineers | build to the existing structure and conventions |
| Regulatory | Security and compliance reviewers | check trust boundaries and regulated data flows |

**Ask for:** the context layer your role's AI tool needs, stored in an approved source the authorised tool can reach.

When a QA agent writes thin tests, the missing input is often business and product context. When a coding agent proposes the wrong database, the missing input is often engineering context.

###### Why this matters

An AI tool fills gaps from whatever context it can see.

With a weak context pack, it may:

- use a library the team banned six months ago;
- propose a deployment pattern that breaks a regulatory rule;
- build a service that overlaps one Team B already owns.

Use this quality test:

> Could an AI agent ingest this artefact directly and produce measurably better output than without it?

Test “measurably better” on a concrete task: for example, fewer banned dependencies in generated code or better coverage of named requirements in a test plan. A weak result means the context is still too loose.

###### Who to interview

Discovery runs in parallel with business and technical discovery. It is not a separate phase after them.

Three stakeholder types feed the context pack.

| Stakeholder | What they provide | When to involve them |
|---|---|---|
| **Platform / enterprise architects** | Where the system sits; policies; security rules; data governance; decision process | Start of discovery; revisit before final constraints |
| **Domain / technical owners** | Deep platform or application knowledge; validation of your understanding; challenge to improvement ideas | Core of discovery |
| **Technical specialists** | One service, pipeline, integration point, or model | Ad hoc, as questions arise |

###### Discovery outputs

A complete discovery produces three things.

1. **Context pack** — current architecture in structured text: constraints, dependencies, boundaries, and rule files.
2. **Challenge list** — bottlenecks, risks, and gaps against business and technical goals.
3. **Architecture map** — current-state diagram, ideally as version-controlled diagram-as-code.

The challenge list matters. Without it, the context pack is a description rather than a diagnosis.

###### Risk analysis starts here

A discovery-time risk is a structured entry:

- risk;
- architecture area threatened;
- likelihood;
- blast radius.

Meridian example:

> SAP ECC serves inventory in batch, rather than real time. Likelihood: high. Blast radius: phantom-stock cancellations across click-and-collect.

This risk should appear before the team commits to a target diagram. It shapes which options the architect generates.

The pre-mortem in K 4.W.8 comes later. It stress-tests a design you already chose.

###### Check your understanding

1. Name one implicit constraint on your current project that a tool cannot read.
2. Why does the architect mine context before committing to a target diagram?
3. Which stakeholder is best for validating a proposed improvement before decision-makers see it?
4. A discovery pack has an architecture map and constraints, but no challenge list. What is missing, and why does it matter?
5. A context pack has no owner or freshness signal. What risk does that create, and which change should trigger a review?

###### Recap

- Discovery produces a context pack, challenge list, and architecture map.
- Discovery runs beside business and technical discovery.
- Three stakeholder types feed it: platform architects, domain owners, and technical specialists.
- Architecture context splits into business, product, and regulatory layers.
- Engineering context is the engineering layer.
- Put each material in an approved source that authorised agents can access; use the version-controlled repository as the default.
- The quality test is whether the agent output improves measurably.

**Key terms:** Architecture Context Pack, engineering context, implicit constraint.

---

##### Block 2 — Solution structure (4.2)

Discovery provides the current-state architecture map. Solution Structure maintains that view and adds target-state diagrams once the constraints are visible. Both must work as shared reasoning surfaces for people and tools.

Solution structure has four parts in this Wide path:

- the feature shape decision;
- system diagrams;
- integration boundaries;
- reusable procedures.

In this topic you will learn to:

- choose the simplest feature shape that fits;
- distinguish a slide diagram from a diagram-as-code;
- explain why image diagrams are weak input for AI tools;
- recognise Mermaid, D2, and PlantUML as text diagram formats;
- read the C4 model at L1 and L2;
- explain why a queue appears between two services;
- distinguish an integration boundary from a boundary contract;
- explain what MCP exposes and what a separate boundary contract governs;
- distinguish protocol-delivered MCP features from a portable Agent Skill.

###### Part A — Choosing the shape of an AI feature

Before the architect draws the feature, one earlier decision matters: what shape should the feature have? The AI era adds options, but the simplest working shape is usually best.

Four shapes matter.

| Shape | What it is | Reach for it when |
|---|---|---|
| **Standard service** | Plain deterministic code, with no large language model (LLM) | Rules are known and fixed. This is still most of the system. |
| **Automation** | One scripted LLM call in a fixed place | One step needs language understanding: classify, extract, summarise. |
| **Workflow** | LLM steps chained in a fixed, named order | The path is known, but several steps need judgment. |
| **Agent** | The model chooses steps at run time | The path genuinely cannot be known in advance. |

The rule:

> Pick the simplest shape that fits.

Treat an agent as a choice to justify. Treat multi-agent as an even stronger choice to justify.

A workflow you can read top to bottom beats an agent you debug at 3 a.m.

The shape itself is an architecture decision, so record it in an ADR as the diagram develops.

![Four feature shapes form an escalation ladder: deterministic service, scripted LLM automation, fixed workflow, and runtime-planning agent. Complexity rises with uncertainty.](diagrams/ai-feature-shapes.svg)

###### Part B — System diagrams

A system diagram shows how parts of a system relate:

- services;
- data flows;
- boundaries;
- dependencies;
- integration points.

Architects produce diagrams so the team can reason about the system without reading every line of code.

Traditional diagrams often live as Visio files, Lucidchart files, PowerPoint slides, or PNGs in a wiki. They drift quickly.

Within two weeks, the team wonders whether the image is still current. Within two months, new joiners stop trusting it.

AI-native diagrams are version-controlled text files that authorised tools can access. The repository is the usual home:

- Mermaid;
- D2;
- PlantUML.

An AI agent can:

- generate a first draft from imports, configs, and deployment files;
- read the diagram before generating code;
- draft an update when the system changes;
- diff it in a pull request (PR).

```mermaid
graph LR
    subgraph "Traditional"
        V["Visio / PowerPoint"] --> PNG["PNG in wiki"]
        PNG --> STALE["Stale in 2 weeks"]
    end
    subgraph "AI-native"
        CODE["Mermaid in repo"] --> AGENT["Agent reads it"]
        AGENT --> ACCURATE["Reviewed on change"]
    end

    style V fill:#c62828,color:#fff,stroke:#7f0000
    style PNG fill:#c62828,color:#fff,stroke:#7f0000
    style STALE fill:#c62828,color:#fff,stroke:#7f0000
    style CODE fill:#2e7d32,color:#fff,stroke:#1b5e20
    style AGENT fill:#2e7d32,color:#fff,stroke:#1b5e20
    style ACCURATE fill:#2e7d32,color:#fff,stroke:#1b5e20
```

| Aspect | Traditional | AI-native |
|---|---|---|
| Format | PNG / PDF / Visio | Mermaid / D2 / PlantUML |
| Lives in | Wiki, slide deck, shared drive | Repository, next to code |
| Updated by | A person who remembers | Agent draft + human review |
| Consumable by AI | Weakly. A vision model may read a screenshot, but it cannot diff or edit it safely. | Yes. Agents parse, diff, and draft updates for review. |
| Freshness | Weeks or months stale | Can be reviewed and refreshed on change; freshness is not automatic |

Why you care: a tool needs the system shape before it writes code or tests. A PNG in last month's deck makes the tool guess. A reviewed Mermaid file in an accessible source gives it current structure.

###### Worked example: Order Management System

This is a neutral example. It shows what a good C4 pair looks like.

The C4 model uses four zoom levels. This Wide path focuses on L1, which shows people and surrounding systems, and L2, which shows the deployable or runnable containers inside the system boundary.

In the Wide katas, you produce an equivalent pair for Meridian:

- K 4.W.3 draws L1 and L2;
- K 4.W.4 adds runtime sequence and dependency views.

*C4 L1 — System Context: who uses the system, and what external systems surround it.*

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
        inventory("Inventory enterprise resource planning (ERP)<br/>Real-time inventory data")
        fedex("FedEx API<br/>Shipping rates & tracking")
        sendgrid("SendGrid<br/>Transactional emails")
    end

    customer -->|"HTTPS"| oms
    warehouse -->|"HTTPS"| oms
    finance -->|"HTTPS"| oms
    oms -->|"authorise & capture"| stripe
    stripe -.->|"payment webhooks"| oms
    oms -->|"check inventory"| inventory
    oms -->|"submit shipment"| fedex
    fedex -.->|"tracking webhooks"| oms
    oms -->|"send emails"| sendgrid

    style oms fill:#1565c0,color:#fff,stroke:#0d47a1
```

*C4 L2 — Container View: what must be running for the system to work.*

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
        inventory("Inventory ERP")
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
    worker -->|"REST"| inventory
    worker -->|"REST"| fedex
    worker -->|"REST"| sendgrid
    stripe -.->|"payment webhooks"| api
    fedex -.->|"tracking webhooks"| api
```

Read the pair as two linked questions:

- **L1:** Who interacts with the system, and which external systems surround it?
- **L2:** What must be running, where does state live, and how do components communicate?

Each level adds one zoom level. Avoid mixing both levels in one picture.

Notice the **job queue** between the Order API and Fulfilment Worker. It uses Amazon Simple Queue Service (SQS) with first-in, first-out (FIFO) ordering. The API validates a request, enqueues the work, and returns. A slow fulfilment step does not block the order response, while a burst queues safely instead of overwhelming the worker.

The external providers send webhooks to the public Order API, which authenticates and validates them before enqueueing work. The internal Fulfilment Worker stays behind the queue and receives no direct internet traffic.

![The C4 model's four zoom levels — L1 system context, L2 containers, L3 components, L4 code — each adding one level of detail; L1–L2 are used for all-learner communication, L3–L4 rarely](diagrams/c4-zoom-levels.svg)

###### Part C — Integration boundaries

The diagram shows the shape; the boundary contract says what each system or agent may touch. Together, they turn boxes and arrows into an operable integration.

An integration boundary is the line where one system or agent ends and another begins. A boundary contract makes that line operational.

The boundary contract states:

- what can be accessed;
- what access level applies;
- what is off limits;
- how the integration connects;
- who owns it.

Traditional boundary knowledge sounds like this:

- “Team B owns that service. Ask them.”
- “The payment API has a weird timeout. Ask Sarah.”
- “Do not touch production. Everyone knows that.”

A new developer spends days finding endpoints, auth methods, and constraints. AI tools have no stable input.

AI-native boundaries are explicit contracts stored in an approved, version-controlled source.

**MCP (Model Context Protocol)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`) is an open protocol that compatible AI clients use to discover and use external tools and context. Think of it as “USB-C for AI tools.”

An MCP server is a delivery mechanism, rather than the boundary contract itself. It exposes Resources, Prompts, and Tools. A separate boundary contract defines which server features this agent may use, with which identity, data scope, permissions, rate limits, owner, and escalation path. The server, gateway, and identity controls must enforce that contract.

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

A boundary contract makes vague warnings testable. MCP delivers the server feature; the contract governs its use.

The diagram's **CI/CD** label means continuous integration and continuous delivery.

| Element | Traditional | AI-native contract |
|---|---|---|
| What can be accessed | “Ask Sarah.” | Explicit tool list with parameters |
| Security level | “Be careful.” | Read-only / write / destructive per tool |
| Rate limits | “Limit calls.” | 100 req/min, documented |
| Off limits | “Do not touch production.” | Scope boundary: “MUST NOT write to production DB.” |
| Owner | “Team B, I think.” | Named owner + escalation path |

Why you care: when an AI agent acts for you, it needs clear limits.

Without boundary contracts, it may:

- call an API that needs special auth;
- hit production instead of staging;
- trigger a pipeline outside its scope.

Boundaries prevent rogue behaviour through ignorance, not malice.

###### Part D — Reusable procedures: Skills

A boundary contract tells an agent what it can reach. A Skill adds the repeatable procedure for using that reach well.

An **Agent Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#agent-skill`) is a portable package of instructions and supporting resources that a compatible agent can discover and load when a task matches.

Use the short name **Skill** after first use.

An MCP server can deliver capabilities and context over the protocol:

- read this database;
- trigger that pipeline;
- search these docs;
- offer a user-selected prompt template.

A Skill packages reusable task guidance:

- how this team reviews a pull request;
- how this project writes an ADR;
- how to run the incident checklist;
- the scripts, references, or templates needed to follow that guidance.

![MCP delivers tools, resources, and user-selected prompt templates over a protocol; an Agent Skill is a portable package of reusable instructions and supporting files that a compatible agent discovers and loads for a matching task.](diagrams/mcp-vs-skill.svg)

In the Agent Skills standard, a Skill is a folder with a `SKILL.md` file.

The file has:

- a name;
- a short “use me when…” description;
- steps the agent loads only when the task matches.

| Question | Traditional | AI-native |
|---|---|---|
| Where does the procedure live? | In a senior person's head, or a wiki page | In a version-controlled `SKILL.md` |
| How is it reused? | Re-explained per person and task | Written once, loaded by compatible agents when the task matches |
| Who sanctions it? | Whoever answers first in Slack | A team-designated owner approves shared guidance |

Why you care: a Skill is shared infrastructure, not a personal prompt snippet.

If the team keeps re-explaining the same procedure to an AI tool, the procedure wants to become a Skill.

Use this decision rule:

> Use MCP when a capability, resource, or prompt template must be served over a protocol. Use a Skill when reusable guidance and supporting files should travel as a version-controlled package and load when the task matches.

The Final Kata asks you to package your architecture role-agent as this kind of Skill.

MCP prompts and Skills may both contain instructions. The difference is how they are delivered, governed, and activated, rather than a strict “data versus procedure” split. The full choice among MCP server, Skill, and one-off prompt content is specialist depth in Deep Theory.

**Ask for:** the feature-shape ADR, the current L1/L2 diagram-as-code, the boundary contract, and any approved Skill that governs a repeated team procedure.

###### Check your understanding

1. You find a system diagram in a PowerPoint from 3 months ago. What two problems does this create for AI tools?
2. Name one diagram-as-code format and one freshness signal the file should carry.
3. In the OMS L2 diagram, why do Stripe and FedEx webhooks enter through the Order API rather than the Fulfilment Worker?
4. What does the SQS FIFO queue protect, and why is it better than a direct synchronous call here?
5. What is the difference between an integration boundary and a boundary contract?
6. What can an MCP server expose, and which controls still belong in the boundary contract?
7. When should a team package guidance as a Skill rather than serve it through MCP?
8. Which feature shape fits a fixed three-step LLM process: automation, workflow, or agent? Why?

###### Recap

- Diagrams-as-code live in the repo and AI can read them.
- Image-based diagrams are weak source material for agents.
- C4 has four levels: L1 context, L2 containers, L3 components, L4 code.
- Use L1 and L2 for all-learner communication.
- Integration boundaries define where one system or agent ends and another begins.
- MCP exposes tools, resources, and prompts; the boundary contract governs identity, permission, scope, limits, ownership, and escalation.
- A Skill packages reusable guidance and supporting files for compatible agents to load on a matching task.
- Pick the simplest AI feature shape that fits: standard service, automation, workflow, or agent.

**Key terms:** diagram-as-code, Mermaid, system diagram, C4 model, integration boundary, MCP, scope boundary, boundary contract, Agent Skill.

---

##### Block 3 — Decisions / Architecture Decision Records (4.3)

Diagrams and decision records evolve together. The diagram shows the chosen shape; the ADR preserves why the team chose it, so people and agents can apply the reasoning later.

An **ADR (Architecture Decision Record)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`) is a short document for one significant architecture decision.

It captures:

- what was decided;
- why it was decided;
- which alternatives were rejected;
- consequences.

The collection of all ADRs is the **Architecture Decision Log (ADL)**. It is the project decision audit trail.

In this topic you will learn to:

- name the core ADR sections;
- distinguish a wiki note from an agent-readable decision;
- explain why AI tools repeat rejected options;
- identify when a new ADR is needed.

###### When to write an ADR

Only architecturally significant choices need records. Write an ADR when the choice changes system shape or delivery behaviour.

Use an ADR when the decision:

- changes an external system property, such as API contract, data format, or authentication;
- affects a high-priority quality attribute, such as latency, cost, security, or availability;
- adds or removes a dependency;
- changes system structure, such as adding a service or splitting a module;
- accepts strategic technical debt;
- forces developers to change approach, tool, or process.

If none of these apply, a lightweight note is enough.

###### Traditional decisions

A common wiki paragraph says:

> “We chose Kafka for performance.”

Two months later, a developer or AI agent picks RabbitMQ because it looks simpler. Three days of rework follow.

The decision existed. It was invisible at the moment of choice.

###### AI-native decisions

An AI-native decision lives as structured Markdown in the repo.

It follows a common ADR format used in this course and adds one course-specific extension:

> **Agent-Readable Summary** — one or two sentences written so an AI tool can parse and apply the durable constraint.

This summary is a curriculum extension, rather than a required field in every industry ADR template.

**Traditional decision: wiki paragraph**

> “After discussing options in the architecture meeting, we decided to go with Kafka for our event streaming needs because of its performance characteristics and our team's familiarity with the tool.”

**Agent-readable decision: ADR in repo**

The example includes both decision content and the lifecycle fields used by this course.

```markdown
# ADR-007: Use Kafka for all event streaming

## Status
Accepted  <!-- Lifecycle: proposed → accepted → revoked; or proposed → rejected -->

## Owner
Architecture team

## Source and Freshness
Approved architecture review and broker evaluation.
Last reviewed: `YYYY-MM-DD`

## Review Trigger
Re-evaluate when the event-volume profile, replay requirement, platform strategy, or approved broker service changes.

## Decision
We will use Apache Kafka for all event publishing and consumption.

## Alternatives Considered
1. RabbitMQ — rejected: it would add a second broker beside the approved Kafka platform without a requirement that justifies it
2. AWS SQS — rejected: cloud-specific operation conflicts with the multi-cloud strategy

## Consequences
- Positive: proven at scale, team expertise exists
- Negative: operational complexity, requires dedicated cluster management

## Agent-Readable Summary
All event publishing uses Kafka. Do not introduce alternative message brokers.
New event-driven features use the approved shared Kafka service resolved through platform configuration.
```

![A governed ADR records Owner, Source and Freshness, Status, and Review Trigger around its decision content: Decision, Alternatives Considered, Consequences, and the course-specific Agent-Readable Summary.](diagrams/adr-anatomy.svg)

Why you care: an AI tool that generates code, specifications, or designs makes implicit technology choices. Without ADRs in context, it may keep proposing options the team already rejected.

Keep volatile details such as hostnames, ports, credentials, and current endpoints in service discovery or governed configuration. The ADR should hold the durable choice and the rule that points to that source.

###### ADR status lifecycle

This course's ADR template uses four status values.

- **Proposed** — under discussion.
- **Accepted** — committed; the team builds to it.
- **Rejected** — considered and declined; keep it so future teams know why.
- **Revoked** — accepted earlier, then replaced by a newer decision.

The immutability rule applies to the decision content:

> Once accepted, do not rewrite the decision or its rationale. If the decision changes, write a new ADR that supersedes the old one. The old ADR's status metadata may then change to Revoked, with a link to its successor.

![The course ADR lifecycle — proposed branches to accepted or rejected; accepted decision content stays unchanged, while status metadata may change to revoked when a new superseding ADR links back to it](diagrams/adr-status-lifecycle.svg)

###### Pattern decisions

ADRs also capture pattern choices.

A pattern decision says which design pattern fits this context and why. Then an AI tool generating code in that area can follow the pattern instead of inventing its own structure.

K 4.W.6 gives you nine candidate patterns. The table below is a **recognition reference for Wide learners**. It helps you understand a recommendation; it is not a substitute for architecture judgment.

In the kata, you place each pattern on the architecture or reject it, then record the reasoning.

| Pattern | What it is | When it fits |
|---|---|---|
| Strangler Fig | Move traffic from a legacy system to its replacement incrementally | A phased migration with a controlled cutover |
| Outbox | Write the event to a DB table in the same transaction as the state change, then publish it | Reliable event publishing without distributed transactions |
| Saga | Run a multi-step business transaction as local steps with compensations | Cross-service workflows that cannot share one DB transaction |
| Bulkhead | Isolate resources so one failure cannot sink the rest | Keeping one tenant, region, or dependency from starving others |
| Circuit Breaker | Stop calling a failing dependency and fail fast until it recovers | External calls that time out or cascade |
| BFF (Backend for Frontend) | A tailored API layer per client surface | Web, mobile, and POS surfaces with different shapes |
| Pipe & Filter | Chain independent, testable processing stages | Request pipelines, including LLM call chains, that need per-stage instrumentation |
| Event Sourcing | Persist state as an append-only log of events | Audit trails and replay for high-stakes decisions |
| CQRS (Command Query Responsibility Segregation) | Separate the read model from the write model | Read-heavy workloads where reads and writes scale differently |

How these patterns mutate for AI-native systems is covered in Deep Theory §4.7.9 (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

**Ask for:** the relevant ADR or ADL entry with owner, source and freshness, status, review trigger, decision, rejected alternatives, consequences, and the course's Agent-Readable Summary.

###### Check your understanding

1. Your team chose PostgreSQL over MongoDB six months ago. Where should that decision live?
2. What is the difference between a decision record and meeting notes?
3. Name three events that should trigger a new ADR and two lightweight choices that should not.
4. A senior developer wants to rewrite ADR-012 because context changed. What is the correct approach?

###### Recap

- A decision record captures what, why, and what was rejected.
- The ADL is the project's decision audit trail.
- In AI-native delivery, ADRs live in the repo as structured Markdown.
- ADR status follows two paths in this course: `proposed → accepted → revoked`, or `proposed → rejected`.
- Accepted ADRs are superseded by newer ADRs. They are not rewritten.
- The Agent-Readable Summary is the course-specific extension that turns documentation into a concise agent constraint.
- Pattern decisions belong in ADRs too.

**Key terms:** ADR, ADL, Agent-Readable Summary, decision record, design pattern.

---

##### Block 4 — Non-Functional Requirements / enforceable NFRs (4.4)

Quality constraints begin in discovery and shape solution options and ADRs. This block appears after ADRs only as a learning sequence. It shows how to turn those early constraints into enforceable NFRs that tell Engineering what to build, QA what to prove, and Operations what to watch.

An NFR is a **Non-Functional Requirement** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`). It describes a quality property or invariant rather than a feature behaviour.

Each NFR entry in a governed set has six fields. Four describe its content:

1. **Metric or invariant** — what property is measured or must always hold.
2. **Target** — the threshold, range, or categorical rule.
3. **Conditions** — workload, region, data set, model version, failure state, or test environment under which the target applies.
4. **Enforcement** — automated check and its consequence, such as a continuous integration (CI) gate, runtime alert, degrade rule, or stop rule.

Add two lifecycle fields to that entry: **owner** and **review trigger**. The governed NFR set adds three shared metadata fields when all entries use the same values: **source**, **freshness**, and **status**. This gives one consistent completeness rule: six fields per NFR entry, plus three metadata fields for the governed set.

An **NFR budget** is the quantitative target or ceiling inside that model. Latency and cost often use budgets. Security may use an invariant such as “0 cardholder-data stores or flows exist outside the documented cardholder data environment.”

In this topic you will learn to:

- name five NFR families: latency, cost, quality, reliability, security & compliance;
- distinguish a wish, a target, and a complete enforceable NFR;
- explain why AI makes cost and quality first-class operating constraints;
- describe the enforcement and review chain.

###### Traditional NFRs

Teams often say:

- “Performance should be fine.”
- “Keep spend under control.”
- “The answer should be good.”
- “It must be compliant.”

Those are wishes. They give Engineering too little to build and QA too little to test.

Six weeks into production, a feature may respond in 28 seconds at the 99th percentile (p99). The target, workload, and enforcement were all missing.

An AI feature may cost a few dollars per request in the demo. At production volume, the monthly bill surprises everyone.

###### Enforceable NFRs

The rows below show the four content fields. Read across each row: property, target, conditions, then enforcement. Add the owner and review trigger from the lifecycle section above; record source, freshness, and status for the governed set.

| Family | Metric or invariant | Target | Conditions | Enforcement |
|---|---|---|---|---|
| **Latency** | 95th-percentile (p95) end-to-end response time | p95 < 3 s user-facing; p95 < 30 s background | named region, representative peak load, production model and tool chain | pull-request load test + runtime alert |
| **Cost** | cost per request and daily spend | < $0.05 / request; < $500 / day | stated model prices, token range, tool calls, and traffic volume | usage telemetry + budget alert + stop or degrade rule |
| **Quality** | versioned eval score and hallucination rate | > 85% on eval rubric; < 5% hallucination rate | named eval set, sample size, model version, prompt version | eval run in CI or release gate |
| **Reliability** | uptime, error rate, fallback recovery time | 99.5% uptime; < 2% error rate; fallback within 5 s | defined traffic window and dependency-failure scenarios | service-level objective (SLO) monitoring + fault test + incident trigger |
| **Security & compliance** | SCA-or-exemption coverage; cardholder-data boundary invariant | 100% of in-scope electronic payments either complete SCA or record a permitted exemption; 0 cardholder data (CHD) or sensitive authentication data (SAD) stores or flows outside the documented cardholder data environment (CDE) | transactions classified under current PSD2 rules; data flows assessed against the current PCI DSS scope | SCA/exemption audit + automated data-flow checks + release gate |

These are illustrative course targets, not universal production or legal requirements. Each project must set its own values and validate regulatory scope with the responsible compliance owner.

Cost and quality already exist in software architecture. AI changes their operating importance.

- **Cost becomes granular and variable.** Model, token, retrieval, and tool choices change unit cost per request.
- **Quality becomes statistical.** The team evaluates a sample against a versioned rubric instead of assuming identical output on every run.

Security and compliance often use invariants rather than budgets. “0 CHD or SAD stores or flows exist outside the documented CDE” is enforceable when the scope and check are named. A separate privacy invariant should govern personally identifiable information (PII). “Handle data safely” remains a wish.

The specialist treatment of trust boundaries, PII flow, and controls is in Deep Theory §4.7.10 (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`).

###### The enforcement and review chain

A complete NFR entry becomes operational over time only when the team records all six per-entry fields and maintains source, freshness, and status for the governed set.

```text
Metric or invariant + target + conditions
    → automated check (fitness function) + consequence
    → owner
    → review trigger when the source, workload, model, or architecture changes
```

A **fitness function** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#fitness-function`) is an automated check that tests whether an architecture property still holds.

Complete latency example:

> Metric: p95 end-to-end latency. Target: < 3 s. Conditions: 200 concurrent users, EU region, production model and tool chain. Enforcement: pull-request load test and runtime alert. Owner: Platform team. Review trigger: model, region, or request path changes. NFR-set metadata: source evidence, `last_reviewed`, and status are maintained once for the governed set.

![The NFR operating chain — metric or invariant, target, and conditions feed an automated check and consequence; an owner maintains the material and re-validates it when the source, workload, model, or architecture changes](diagrams/nfr-enforcement-chain.svg)

Why you care: if you build or test an AI feature, you need the target, conditions, and check. A number alone can pass in a toy environment and fail in production.

**Ask for:** an NFR statement with metric or invariant, target, conditions, and enforcement; per-NFR owner and review trigger; and collection-level source, freshness, and status.

###### Check your understanding

1. Rewrite “the chatbot should be fast” as an operational NFR with all six per-entry fields, then name the source, freshness signal, and status for its governed set.
2. Why are cost and quality existing architecture concerns that become more operationally visible in AI features?
3. Which part is missing from `p95 < 3 s` if the workload and region are unspecified?
4. Give one security invariant and the automated check that enforces it.
5. Write one cost or quality NFR with its conditions and enforcement.

###### Recap

- A complete NFR entry has six fields: metric or invariant, target, conditions, enforcement, owner, and review trigger.
- Its governed set also records source, freshness, and status.
- Five families matter: latency, cost, quality, reliability, security & compliance.
- Cost becomes per-request and variable; quality becomes statistical and eval-driven.
- Security and compliance often use invariants rather than numeric budgets.
- The full chain is definition → check and consequence → owner → review trigger.
- A target without conditions or enforcement is still incomplete.

**Key terms:** NFR, invariant, NFR budget, latency budget, cost ceiling, quality threshold, compliance invariant, fitness function.

---

##### Implementation example — EPAM Technology Copilot

The team produces the five core materials through the four activities above. On EPAM engagements, Technology Copilot is one implementation path for mining source context and drafting the outputs listed below.

**[EPAM Technology Copilot](https://epa.ms/copilot)** is an EPAM tool that supports this workflow. Treat it as an implementation example, rather than the architecture method itself.

It takes engagement inputs such as:

- requests for proposal (RFPs);
- requirements;
- call transcripts;
- existing architecture docs;
- engineering docs;
- URLs.

These inputs become four linked context sets:

| Context it builds | What is in it | Roles that consume it |
|---|---|---|
| **Business** | business drivers, goals, key performance indicators (KPIs), in-scope capabilities | Architects, Delivery Managers, QA Architects, Business Analysts |
| **Product** | functional and non-functional requirements | Architects, Business Analysts, QA Engineers, Software Engineers |
| **Architecture** | quality attributes, metrics, ADRs, solution strategy, diagrams in supported domain-specific languages (DSLs), role-specific governance recommendations | Architects, QA, System, DevOps, and Security Engineers |
| **Engineering** | an agentic team bundle wired to the other three contexts for spec-driven development | Software Engineers |

Here, an **agentic team bundle** means the packaged agent configuration and instructions that connect coding agents to the Business, Product, and Architecture sets. Its exact contents may vary by product version.

This is a product-output taxonomy, not the four-layer writing taxonomy from Discovery. Do not map the names one-to-one: the course layers organise discovery input, while the Technology Copilot sets organise generated outputs.

- Business + Product support Discovery.
- The product's Architecture set covers solution structure, decisions, and NFR inputs; it is not the same term as the course's architecture context.
- Engineering gives coding agents the build context.
- Regulatory constraints still need to be captured during Discovery and carried into the relevant diagrams, decisions, and enforceable NFRs.

It works in both directions:

- **AS-IS** — current system;
- **TO-BE** — target architecture.

![Technology Copilot mines project inputs into Business, Product, Architecture, and Engineering contexts for both AS-IS and TO-BE work.](diagrams/technology-copilot-contexts.svg)

The linked product materials also describe architecture-document assessment, Rapid EngX Assessment, and presales support.

###### How the context reaches your tools

Technology Copilot uses a shared workspace where the team co-works.

The mined context and generated outcomes are exposed through an **MCP server** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-server`). The server is the access mechanism. The separate boundary contract must still define authorised roles, tool permissions, data scope, rate limits, owner, and escalation path.

This makes Technology Copilot more than a document generator.

- A BA pulls Business and Product contexts into CodeMie, or another MCP-aware tool.
- QA, System, DevOps, and Security engineers read the product's Architecture set the same way.
- Software and System engineers load the Engineering bundle in the integrated development environment (IDE) for spec-driven development against the linked context sets.
- Any authorised role with ingestion permission can re-mine context by adding documents or URLs.

The shared context gets more complete as the engagement goes on.

![Technology Copilot exposes shared context through an MCP server to role tools; teams can re-mine when source documents or URLs change.](diagrams/technology-copilot-mcp.svg)

Why you care: this is one implementation path for drafting the context, diagrams, decisions, and NFR inputs named in its output table. The boundary contract that governs MCP access remains a separate architecture material.

The tool drafts. The architect reviews, corrects, and decides:

- which option;
- which trust boundary;
- which budget;
- which decision summary.

Judgment stays human-owned.

**Key terms:** EPAM Technology Copilot, AS-IS / TO-BE architecture, agentic team bundle.

---

#### Anti-patterns

Use these as review prompts.

A weak architecture material leaves a visible trace. Match the trace to the missing material, then ask for the precise fix.

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Starting design before discovery** | The team commits to a target diagram before mining constraints. | A hidden constraint appears later and unravels the design. | Build the context pack and challenge list before choosing the shape. |
| **Diagrams as slide images** | The source of truth is a PNG in a deck. | AI tools guess the system shape or read stale data. | Keep C4 diagrams as Mermaid, D2, or PlantUML in the repo. |
| **Decision records buried in a wiki** | The team made a choice, but authorised agents cannot reach it. | AI keeps re-proposing rejected options, causing review rework. | Store ADRs in an approved, version-controlled source with the course's Agent-Readable Summary extension. |
| **Incomplete NFRs** | A target such as `p95 < 3 s` appears without conditions, owner, or enforcement. | A toy test passes while production fails under a different load or region. | Record all six per-entry fields, plus source, freshness, and status for the governed set. |
| **Unowned or stale materials** | A diagram or contract has no owner, freshness signal, or review trigger. | The team and its agents trust a correct-looking file after its assumptions expire. | Add owner, source, `last_reviewed`, status, and change triggers. |
| **Integration knowledge as tribal memory** | “Ask Team B” is the boundary contract. | An agent calls the wrong endpoint or hits production. | Write explicit tool lists, scopes, owners, and escalation paths. |
| **Loose context packs** | The pack exists, but an agent cannot use it directly. | The tool falls back to defaults, so the pack buys little accuracy. | Structure context by layer and test whether output improves. |

---

#### Outcomes

After this Wide Theory, you can:

- explain why constraint discovery starts before solution choices and then continues iteratively;
- name two context types: architecture and engineering;
- name four context layers: business, product, engineering, regulatory;
- name four architecture activities and their five core materials: context pack, diagrams, boundary contracts, ADRs, and enforceable NFRs;
- distinguish the traditional and AI-native version of each material;
- explain why slide diagrams, inaccessible decisions, and tribal boundary knowledge are weak AI inputs;
- explain that MCP exposes tools, resources, and prompts while a boundary contract governs their use;
- distinguish protocol-delivered MCP features from portable Skills that package reusable guidance and supporting files;
- write an operational NFR with six per-entry fields and maintain source, freshness, and status for its governed set;
- tell an architect what material you need, in what format, and why;
- identify which context layer your own role's AI tool should consume;
- identify the owner, freshness signal, status, and review trigger for an architecture material;
- name four AI feature shapes: standard service, automation, workflow, agent;
- choose the simplest shape that fits;
- recognise that AI-in-product architecture is specialist work covered in Deep Theory.

![Wide Theory recap card — four iterative architecture activities produce five agent-accessible materials: discovery produces a version-controlled context pack, challenge list, and current-state architecture map; solution structure chooses the simplest feature shape, maintains that map, adds target-state views, and produces boundary contracts; decisions produce governed ADRs with lifecycle metadata and the course's Agent-Readable Summary extension; NFR work produces six-field entries in a governed set that records source, freshness, and status](diagrams/architect-materials-recap.svg)
