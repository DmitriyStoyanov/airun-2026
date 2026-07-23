### 1.1 — Wide Theory

#### Why This Matters for You

Two delivery teams both call themselves “AI-native”.

The first manager says so in a steering meeting: usage is high, the team likes the tools, and work feels faster.

The second hands over a one-page maturity evidence view. Each row names the SDLC phase, its level, the supporting artefact, and the owner closing the gap. The same view also shows what AI tooling cost per feature last quarter.

Same words, two different worlds. The first claim is an opinion. The second is a commitment a buyer can grade in six months.

![Two delivery teams contrasted — an asserted "AI-native" claim (an opinion voiced in a steering meeting, no evidence behind it, a claim a buyer cannot grade) versus a measured one (a one-page maturity evidence view naming the SDLC phase, level, artefact, owner, and AI cost per feature, which a buyer can grade in six months)](diagrams/asserted-vs-measured.svg)

Every role works inside the system run by that second manager. When it works, risks move before they become crises. Stakeholders stay aligned, blockers clear, and the sprint rhythm holds.

When the system fails, the damage reaches everyone. Scope becomes unclear, dependencies remain unresolved, and commitments lose their evidence.

The Delivery Manager or Project Manager (DM/PM) owns that system. The Wide path helps every role read it, challenge it, and supply the evidence it needs.

> 🎓 **Managerial on-ramp.** New to AI in a managerial role? Start with the [EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs). It offers practical GenAI katas for non-technical specialists and an overview of EPAM GenAI services. It also introduces vibe coding with Lovable and Claude Code.

#### Goal

After this Wide Theory, you can read and challenge an AI-native delivery system. You can connect recurring work, three delivery levers, stakeholder signals, human-owned decisions, and maturity evidence. Together, these show whether an L3 commitment is measured or asserted.

#### Time

~45 min: about 25 minutes of reading, 15 minutes for diagrams and tables, and 5 minutes to inspect the delivery-evidence review prompt.

#### Audience

All roles. The proposal pack is where every role’s work meets.

Anyone may use AI to cover delivery-lead tasks when no dedicated manager is present. The Wide learner reads and challenges the evidence. A named accountable human — normally the DM/PM — still owns commitments, escalation, commercial calls, and client trust.

#### Prerequisites

Complete Onboarding (**010-ONBOARDING**, curriculum repo: `./modules/010-onboarding/010-onboarding.md`) and Fundamentals (**020-FUNDAMENTALS**, curriculum repo: `./modules/020-fundamentals/`).

The DM/PM consumes artefacts from Modules 100–900. Read each role’s Wide path first when possible.

#### Must Cover

> **A delivery commitment is only as strong as the evidence behind it. At L3, Direction, Economics, and Conditions are measured, not asserted.**

The six blocks form one delivery system:

- **Recurring delivery activities** — run scope, risk, stakeholder, and execution work every sprint instead of treating management as a milestone.
- **Three delivery levers** — measure Direction, Economics, and Conditions through named artefacts, owners, and failure signals.
- **Stakeholder field** — derive cadence from interest × influence, then watch each stakeholder’s concern and engagement signal.
- **AI and human decisions** — use AI for first-pass delivery work while keeping commitments, escalation, and people decisions human-owned.
- **Maturity and adoption** — score five framework dimensions, recognise L0–L3, and name the three roles needed for change.
- **Two-way contract** — connect what the manager owes the team with the evidence every role returns on its stated delivery cadence.

The first three blocks explain how delivery runs. AI, maturity, and the two-way evidence contract apply across all three.

The three delivery levers are not maturity dimensions. The levers test whether the delivery commitment is defensible; the framework dimensions score the team’s AI adoption.

![The six-block delivery system — three base blocks that run delivery (recurring activities, three levers, stakeholder field) under three cross-cutting layers that apply across all of them (AI vs human decisions, maturity and adoption, the two-way evidence contract)](diagrams/delivery-system-overview.svg)

#### Key Messages / Ideas

1. **The DM/PM job is a set of activities that recur every sprint, not a milestone event.**
2. **Three levers guide the system.** Direction asks “on track?”, Economics asks “does it pay?”, and Conditions asks “can the team work?”. At L3, all three are measured, not claimed.
3. **The team’s evidence records support every maturity claim.** A buyer cannot grade a level with no cited artefact or durable measured record behind it.
4. **Stakeholder management is cadence, not crisis response.** Read engagement signals weekly; an escalation is a late signal.
5. **AI costs are a delivery metric.** Measure cost per feature, per defect, and per maturity jump, rather than treating it as a finance line.
6. **The human-owned column is where accountability lives.** “The agent recommended it” is not a defence that survives any review.

In this module, **evidence** means a cited artefact or durable measured record, such as a file, log, metric query, or version-controlled output. An uncaptured observation is not evidence.

#### Structure

Each block starts with the mental model. It then names the evidence, failure signal, ownership boundary, and hand-off.

##### Block 1 — What the role actually does

A DM/PM turns intended work into delivered work, learning, and evidence.

The job is a recurring operating rhythm, rather than a quarterly event. Three activities run every sprint.

| Recurring activity | Every-sprint action | Evidence | Failure signal |
|---|---|---|---|
| **Scope, risk, and issues** | Score probability × impact; assign treatment, owner, and review cadence. | Live risk and issue register. | A risk identified in week 8 reaches the stakeholder in week 11 before the manager acts. |
| **Customer and stakeholder relations** | Run the communication plan and read engagement signals. | Stakeholder map, cadence, concern, and signal. | Silence is treated as proof that the relationship is healthy. |
| **Delivery execution** | Run the sprint, remove blockers, and track meeting actions. | Sprint status, blocker log, and action owners. | A blocker sits three days with no removal attempt. |

The activities are one system. A scope change becomes a stakeholder issue, blocks a sprint, and changes the delivery commitment. The manager works all three surfaces at once.

![The three delivery activities a DM/PM runs every sprint — scope/risk/issue management, customer/stakeholder relations, and delivery execution — each with its cadence and its characteristic failure signal, and all three interlocking](diagrams/recurring-delivery-activities.svg)

> 📎 **Every role → Delivery:** Surface changes, risks, decisions, and evidence early enough for the DM/PM to manage the commitment.

##### Block 2 — The three levers

The recurring activities keep delivery moving. The three levers tell the manager whether that movement remains defensible.

A mature delivery system measures all three.

![Three levers a DM/PM operates — Direction (on track?), Economics (does it pay?), Conditions (can the team work?) — each with its characteristic failure mode](diagrams/three-levers.svg)

*Source: EPAM AI Run program team.*

###### Direction — are we on track?

Direction turns plans and status into reviewable evidence.

**Evidence:** three artefacts:

- **Roadmap** — names artefacts and owners, rather than only phases and dates.
- **Status report** — uses red, amber, or green (RAG) and attaches a go-to-green action, owner, and date to every red item.
- **Maturity roadmap** — names the level of each SDLC phase, cites the evidence, and assigns an owner to every gap.

**Failure signal:** a commitment nobody can grade. A risk without a treatment owner and a maturity score without an artefact create the same problem: assertion without accountability.

###### Economics — does it pay?

Economics connects staffing, risk, throughput, quality, and cost.

**Evidence:** a delivery dashboard that reads **AI costs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-costs`) beside throughput and quality. Ask what one team, feature, resolved defect, model, or maturity jump cost.

Keep **contingency reserve** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contingency-reserve`) and margin separate:

- **Contingency** protects against named delivery risks.
- **Margin** records profit.

**Failure signal:** combining them hides the reserve while making the profit line look healthier. When negotiation cuts the line, the team cannot tell whether it lost risk protection or profit.

###### Conditions — can the team work?

Conditions make Direction and Economics repeatable.

**Evidence:** the operating conditions include:

- rule files, prompt libraries, and reusable templates;
- version-controlled artefact standards;
- review and deprecation rules;
- a named **AI Champion** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-champion`) network;
- onboarding that reaches productive AI use in days, rather than weeks.

**Failure signal:** access is mistaken for adoption. A team can own licences while prompts remain in private chat histories. That is L1 Reusability evidence, rather than L2, whatever the invoice says.

All three levers depend on evidence the manager does not produce alone:

- **Direction** needs planning assumptions, maturity evidence, and capacity numbers from the roles doing the work.
- **Economics** needs accurate role-level data. Approximate timesheets turn cost per feature into fiction.
- **Conditions** improve when every role versions prompts, acceptance criteria, and carry-forward artefacts.

A manager who invents these inputs is flying blind.

The [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) can only score what cited artefacts or durable measured records make visible.

> 📎 **Lifecycle connection:** Direction carries evidence through each lifecycle phase. Economics tests viability. Conditions let the next role or agent reuse the work.

##### Block 3 — Reading the stakeholder field

Stakeholder management is delivery work. The communication plan should follow the stakeholder field, rather than the organization chart.

Start with **interest × influence**.

- **High interest, high influence** — manage closely.
- **Low interest, high influence** — keep satisfied.
- **High interest, low influence** — keep informed.
- **Low interest, low influence** — monitor.

A high-influence, low-interest vice president needs a different cadence from a high-interest product owner. The same job title can sit in different quadrants on different engagements.

Then add two fields per stakeholder.

1. **Key concern** — the specific event that could make this person block or escalate.
2. **Engagement signal** — observable behaviour showing whether the relationship is healthy or drifting.

“Quality” is too broad for a concern. “A regulator audit in Q3 with no evidence of test coverage” names the actual risk.

Useful signals include:

- review response time;
- steering-call attendance;
- missed approvals;
- a tone shift in written feedback.

Treat two consecutive missed expected signals for the same stakeholder as the early warning. Waiting for escalation is waiting for the late signal.

The communication plan is the output of the map. Record the channel, content, frequency, and owner for each stakeholder; choose them from the quadrant, concern, and observed signal. One weekly email to everyone means the map was skipped.

Stakeholder failure often starts upstream. Trust cracks when a stakeholder hears about a scope change from someone other than the manager.

![Stakeholder interest-by-influence matrix with four working postures: manage closely (high interest, high influence), keep satisfied (high influence, low interest), keep informed (high interest, low influence), and monitor the rest — with the high-influence VP and high-interest product owner placed](diagrams/stakeholder-interest-influence.svg)

*Source: EPAM AI Run program team.*

> 📎 **Product, Design, QA, Security ↔ Delivery:** These roles often see drift first. Their evidence must reach the stakeholder loop before the client discovers it elsewhere.

An escalation is a late signal: the stakeholder was surprised first.

##### Block 4 — Where AI helps, and where the human owns the call

AI can draft any recurring delivery artefact with a stable template. The human still owns decisions that create commitments or harm.

| AI assists | Human-owned — non-negotiable |
|---|---|
| Status memos, meeting summaries, retros, dashboard commentary | Team direction, client positioning, and programme scope |
| Risk and dependency surfacing; estimation drafts and comparisons | Resource and capacity decisions; escalation on cost, quality, governance, or client risk; portfolio risk acceptance |
| Anomaly detection across delivery metrics | The meaning of an anomaly for the client relationship |
| Backlog clustering, defect deduplication, and action tracking | Performance-management conversations |
| Request for Proposal (RFP) and proposal-section drafts | Contracts, commercial commitments, and final client positions |
| Onboarding drafts and frequently asked question retrieval | Hiring, team composition, and AI Champion designation |

The right column does not ban AI assistance. AI may surface precedent, options, and consequences. A named accountable human makes and signs the call; for delivery commitments, that is normally the DM/PM.

These decisions can harm a person, a client relationship, or a regulatory obligation. That consequence keeps accountability with the human.

> **“The agent recommended it” is not a defence that survives review.**

Agents also depend on the rest of the team’s specifications, acceptance criteria, decisions, and context files. Vague input creates rework. Clear version-controlled input lets the next agent build instead of restart.

If the owner is “the agent”, the decision has no accountable owner.

> 📎 **Every role ↔ Delivery:** AI may draft the evidence. A named human still owns the decision and its consequences.

##### Block 5 — How the team is graded

A maturity claim needs two views: what gets scored and who moves the score.

###### What gets scored

The [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) scores five dimensions as a team-level profile.

The profile and the maturity roadmap are two different views:

- **Team-level profile** — scores each framework dimension separately.
- **Per-phase roadmap** — records the claimed level, evidence, and gap owner for each SDLC phase.

Do not collapse the team-level dimension profile into one average maturity number.

This Wide Theory does not define a formula that derives one phase level from the dimension scores. Do not invent an average; use the applicable assessment rubric and cite evidence for each phase-level claim.

A team with no AI use sits at **L0**, below the ladder. The ladder then runs:

```text
L1 — At Risk → L2 — Baseline → L3 — Frontier
```

| Dimension | What it measures | L1 — At Risk | L2 — Baseline | L3 — Frontier |
|---|---|---|---|---|
| **AI Capabilities** | How far AI runs the work | Assisted; deliverables use AI help and results vary | Augmented; >50% of core-role deliverables are made and verified with AI | Agentic; agents handle named sub-tasks and enable new ways of working |
| **Reusability** | Whether assets compound | Siloed; local prompts and scripts are used by individuals | Shared; prompts, rules, context, and custom agents are reused; onboarding materials are updated | Codified; rules and custom agents are maintained as code with automated improvement loops |
| **AI Champions** | Who drives adoption | Sporadic; enthusiasts act without a mandate | Designated; at least one Champion per team | Embedded; all core roles represented in a network |
| **Performance Tracking** | Whether adoption is measured | Partial; anecdotal evidence and no standard metrics | Tracked; productivity metrics are defined and measured consistently | Governed; AI cost is tracked and reviews optimise output per total cost |
| **Daily Active Usage (DAU)** | How routine AI use is | Low and occasional | Majority; >70% DAU | Prevalent; >80% DAU |

Read the profile in this order:

1. Score each dimension separately; do not hide a weak dimension inside an average.
2. Cite the artefact or durable measured record behind each score.
3. Define the denominator behind every percentage.
4. Assign an owner to each gap.

At L3, the framework adds **Novel Tools** and **AI Costs**, so the profile spans seven dimensions.

This Wide Theory introduces those additions but does not reproduce their detailed rubric. Use the linked framework when scoring them.

The Economics block above explains how to read AI Costs as a delivery metric.

Most projects should aim for L2. A formal assessment is not required at L1. L2 and L3 claims require scoring against the rubric and citing the supporting evidence.

The thresholds belong to the framework. They are not local targets invented for this module.

![The AI-SDLC maturity rubric as an L1→L3 ladder across the five dimensions — AI Capabilities (assisted→augmented→agentic), Reusability (siloed→shared→codified), AI Champions (sporadic→designated→embedded), Performance Tracking (partial→tracked→governed), and Daily Active Usage (low→majority >70%→prevalent >80%) — with L1 At Risk, L2 Baseline, L3 Frontier, and assessment required at L2+](diagrams/maturity-ladder-dimensions.svg)

###### Who moves the score

Adoption needs three named roles:

- **Enthusiast / AI Champion** — pilots tools and builds reusable assets. Without this role, practice stays with the person who discovered it.
- **Manager** — runs adoption as measured delivery. Without this role, adoption becomes an unowned side project.
- **Executive Sponsor** — an executive or authorised client sponsor who holds written authority to unblock policy or budget. Without this role, the first policy question stops the team.

![AI adoption as a hub needing three named roles, stalling if any one is missing — the Enthusiast/AI Champion who pilots tools and builds reusable assets, the Manager/DM-PM who runs adoption as measured delivery, and the executive or authorised client sponsor with written authority to unblock policy or budget](diagrams/three-change-roles.svg)

A mature profile does not remove human governance. Humans define denominators, review evidence, decide targets, and own the interventions that affect people.

The proposal commits to per-phase targets in the maturity roadmap. The manager uses evidence from every role to prove or revise them.

Review an all-L2 profile carefully. Uniform scores often hide weak evidence.

> 📎 **Every role → Maturity profile:** Return the evidence record, denominator, and owner behind the score. A self-rating alone is not evidence.

##### Block 6 — The two-way contract

Delivery evidence moves in both directions. The manager creates the operating conditions, and each role returns evidence into that system.

###### What the manager owes the team

- a maturity roadmap with named gap owners;
- adoption metrics with defined denominators;
- AI cost visible in the delivery dashboard;
- clear escalation paths;
- an executive or authorised client sponsor with written authority to unblock policy or budget.

###### What every role returns on its delivery cadence

The first four returns land each sprint. The retro output follows the bi-weekly retro cadence.

- **Version-controlled carry-forwards** — an artefact on a personal drive is unavailable to the next role or agent.
- **Clear acceptance criteria** — testable input for the next plan, implementation, and review.
- **Documented decisions** — alternatives and rationale preserved in **Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`).
- **Honest maturity evidence** — claims tied to files, logs, metric queries, or other durable measured records.
- **Retros that produce artefacts** — at least one reusable output on a bi-weekly cadence.

A private chat cannot defend a scope decision to a sceptical stakeholder. A retro every two weeks that produces at least one artefact creates about 26 reusable artefacts per year.

![The two-way L3 delivery contract — what the manager owes the team (a maturity roadmap with named owners, adoption metrics with defined denominators, AI cost in the dashboard, clear escalation paths, an executive or authorised client sponsor) and what every role gives back on its delivery cadence (the first four returns each sprint and an artefact-producing retro every two weeks)](diagrams/two-way-contract.svg)

The contract becomes concrete by role. Consulting returns the Opportunity Brief as a starting carry-forward, not as a recurring sprint return.

This Wide Theory does not assign it a lever or cadence; use the Consulting module (Module 100) for that role-specific detail.

The table lists the downstream evidence that elaborates the Opportunity Brief:

| Role | Evidence returned to delivery | Lever fed |
|---|---|---|
| **PROD / BA** | Testable acceptance criteria; documented scope decisions | Direction |
| **Design** | Journey and usability requirements | Direction |
| **Architecture** | Decision records with rationale and rejected options | Direction / Conditions |
| **Engineering** | Version-controlled specs and context; pull-request evidence | Conditions / Economics |
| **QA** | Test evidence, golden sets, coverage numbers | Direction |
| **Data** | Feature definitions and data-quality numbers | Economics |
| **Infrastructure** | Gateway logs, AI-cost source, runbooks | Economics |
| **Security** | Scored risk register and evidence pack | Direction |

A manager cannot honestly claim L2 if no evidence records exist. A team that produces relevant evidence makes the commitment reviewable.

> 📎 **Modules 100–900 → Delivery:** Every prior role contributes to the proposal’s evidence layer. The inputs begin with the Opportunity Brief, Spec Package, Journey Redesign Pack, and Architecture Pack. They continue through the Feature Evidence Chain, QA evidence, Governed Data Product Pack, Cloud Operations & Support Pack, and Security Evidence Pack.

If the manager must book a meeting to recover context, the artefact does not exist yet.

#### Pressure-Test One Project

Use one current project across all six questions:

- Which delivery lever is asserted rather than measured?
- Which red item lacks an action, owner, or date?
- Which stakeholder signal has been missed twice?
- Which maturity score has no artefact behind it?
- Which human-owned decision has no named owner?
- Which input from your role is missing from version control?

The answers show where the delivery system will fail first.

#### Copy-Ready Delivery Evidence Review Prompt

Use this prompt to test a delivery claim before it reaches steering or bid review.

```text
ROLE
You are reviewing a delivery commitment for evidence and internal consistency.
You draft findings. Accountable humans own commitments, escalation,
commercial decisions, staffing, contracts, and client risk.

APPROVED INPUTS
Use only the supplied artefacts:
- roadmap and status report;
- maturity roadmap or profile;
- stakeholder map and communication plan;
- staffing and estimate files;
- risk, assumption, and decision records;
- role carry-forwards from Modules 100–900;
- cited gateway, quality, security, and delivery metrics.

TASK
Determine whether Direction, Economics, and Conditions are measured,
mutually consistent, and supported by named evidence.

REQUIRED OUTPUT
Return these sections:
1. Source inventory and missing inputs.
2. Direction: commitment, status, red items, go-to-green owners and dates.
3. Economics: staffing, contingency, margin, AI cost attribution, conflicts.
4. Conditions: reusable assets, standards, Champions, onboarding evidence.
5. Stakeholders: quadrant, concern, signal, cadence, and missing owner.
6. Maturity: dimension, claimed level, evidence, denominator, gap owner.
7. Human-owned calls requiring a named decision-maker.
8. Contradictions across artefacts.
9. Verdict: MEASURED / PARTLY ASSERTED / ASSERTED, with ordered reasons.

EVIDENCE RULES
- Cite each claim as file:line, spreadsheet tab/cell, log path, or metric query.
- Separate direct evidence from inference.
- Mark absent proof as MISSING EVIDENCE — OWNER NEEDED.
- List assumptions, conflicts, stale dates, and undefined denominators.
- Never turn a manager statement into artefact evidence.

HUMAN DECISION BOUNDARY
Do not commit dates or budgets, accept client or portfolio risk,
choose staffing, approve contract changes, conduct performance decisions,
or make the final bid or escalation call.
Name the accountable human for each decision.
```

#### Anti-Patterns

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Kick-off risk register** | Writing the register once means risk is managed. | Risks surface as crises because no cadence or owner watched them. | Score probability × impact and review on a fixed cadence, with a named owner per risk. |
| **RAG without a route back to green** | A red colour is sufficient status. | The report records the problem without changing it. | Attach a corrective action, owner, and date. |
| **Maturity without artefacts** | “We are L2” is enough evidence. | The claim collapses under buyer or programme review. | Cite an artefact or durable measured record for every claimed dimension. |
| **One cadence for everyone** | One weekly email treats stakeholders equally. | High-influence and high-interest audiences both receive the wrong engagement. | Derive cadence from interest × influence and observed signals. |
| **Contingency inside margin** | One commercial buffer keeps the estimate simple. | Risk reserve and profit disappear together. | Keep separate lines and size contingency from named risks. |
| **Decisions in chat** | Everyone present remembers the rationale. | The decision cannot survive staff change or sceptical review. | Record alternatives and rationale in Decision Memory. |

#### Outcomes

By the end of Wide Theory, you can:

1. trace how recurring delivery activities feed Direction, Economics, and Conditions;
2. use stakeholder signals to test cadence, concerns, and escalation risk;
3. separate AI assistance from human-owned calls and challenge unsupported maturity scores;
4. name the five things every role returns, explain the two-way evidence contract, and use both to distinguish measured L3 from asserted L3.

![Wide Theory recap card — the mental model that a delivery commitment is only as strong as its evidence, with Direction, Economics, and Conditions measured not asserted at L3, above the six Key Messages of the section](diagrams/wide-theory-recap.svg)

#### Next Step — Assemble the Proposal Pack

Katas K 10.W.1–K 10.W.8 turn one opportunity into a synchronised Proposal Pack. Keep one case across the chain and save it under `./modules/1000-management/artefacts/1000-wide/`.

The carry-forward contains `07-proposal-pack.md`, `03-staffing.xlsx`, and `04-estimate.xlsx`.

> 📎 **Delivery → Module 1111:** Assembly Line subagent 10 reads the pack as its contract frame. The Final Kata supplies its Delivery PM agent specification.

If another person can trace the evidence, grade the commitment, and name the owner, the delivery system is working.
