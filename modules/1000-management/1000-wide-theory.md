### 1.1 — Wide Theory

#### Why This Matters for You

Two delivery teams both call themselves "AI-native." The first manager says so in a steering meeting: usage is high, the team likes the tools, things feel faster. The second hands over a one-page maturity profile — which SDLC phase sits at which level, the artefact behind each score, the named owner closing each gap, and what the AI tooling cost per feature last quarter. Same words, two different worlds: the first claim is an opinion, the second is something a buyer can grade in six months.

![Two delivery teams contrasted — an asserted "AI-native" claim (an opinion voiced in a steering meeting, no evidence behind it, a claim a buyer cannot grade) versus a measured one (a one-page maturity profile naming the SDLC phase, level, artefact, owner, and AI cost per feature, which a buyer can grade in six months)](diagrams/asserted-vs-measured.svg)

Every role works inside the system that second manager runs. When it is healthy the work barely shows — risks are handled before they become crises, stakeholders stay aligned, blockers clear, the sprint rhythm holds. When it breaks, the damage lands on everyone: unclear scope, unresolved dependencies, commitments no one can trace. The Delivery Manager or Project Manager (DM/PM) owns that system. The next forty-five minutes show what the role actually does — so that, whatever your role, you can recognise a well-run delivery system, name what it needs from your own work, and read the warning signs when it is failing, without taking the manager's word for it.

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. You could take this learn course as additional study.

#### Goal

After this Wide Theory you can describe the three levers a DM/PM operates, name the evidence each lever needs from every role, and tell a measured L3 commitment from an asserted one.

#### Time

~45 min.

#### Audience

All roles. The whole cohort reads this together — the proposal pack is where every role's work meets, and anyone can end up covering the delivery-lead role with AI when no dedicated manager is in the room.

#### Prerequisites

Onboarding (**010-ONBOARDING**, curriculum repo: `./modules/010-onboarding/010-onboarding.md`) and Fundamentals (**020-FUNDAMENTALS**, curriculum repo: `./modules/020-fundamentals/`) for the shared AI-native vocabulary and the maturity model. Because a DM/PM consumes what every prior role produced, the carry-forwards from 100 Consulting, 200 PROD/BA, 300 Design, 400 Architecture, 500 Engineering, 600 QA, 700 Data, 800 Infrastructure, and 900 Security are the inputs the role assembles — read each role's Wide part first if you can.

#### Must Cover

> *A delivery commitment is only as strong as the evidence behind it — at L3, Direction, Economics, and Conditions are measured, not asserted.*

This section covers:
- What the DM/PM role actually does — the activities that recur every sprint
- The three levers — Direction, Economics, Conditions — and the evidence each one needs
- Reading the stakeholder field — interest × influence, not the org chart
- Where AI helps, and where the human owns the call
- How the team is graded — the five maturity dimensions, and the three change-management roles
- What the delivery system needs from every role — the two-way contract

#### Key Messages / Ideas

- **The DM/PM job is a set of activities that recur every sprint, not a milestone event.** Scope and risk management, stakeholder relations, and delivery execution run continuously; a risk register written at kick-off and left to age is a management failure waiting to surface.
- **A DM/PM runs three levers — Direction (on track?), Economics (does it pay?), Conditions (can the team work?)** — and at L3 all three are measured, not claimed.
- **The team's artefacts are the evidence behind every maturity claim.** A manager cannot defend L2 to a buyer or programme lead without them.
- **Stakeholder management is cadence, not crisis response.** A stakeholder who escalates surprised the manager first; the manager reads engagement signals every week.
- **AI costs are a delivery metric** — cost per feature, per defect resolved, per maturity jump — not a finance line. Without per-team, per-feature attribution, no one knows what the L2 jump cost.
- **The human-owned column is where accountability lives.** *"The agent recommended it"* is not a defence that survives any review.

#### Structure (Per-topic context blocks)

Each block below elaborates one topic from the list above — mental model first, then the detail.

##### Block 1 — What the role actually does

The DM/PM owns the surface between *"the team should do this work"* and *"the work delivered, the team learned, and there is evidence of both."* The daily job is a concrete set of activities that recur every sprint, not a quarterly event. Three run continuously:

- **Scope, risk & issue management** — a live risk register, scored by probability × impact and updated on a cadence, not populated at kick-off and forgotten. A risk that surfaces in week 8 and reaches a stakeholder in week 11 is a management failure, not bad luck.
- **Customer & stakeholder relations** — a communication plan with named cadences, run every week, not one status email to everyone. Silence is not evidence the relationship is healthy — only evidence the manager has stopped reading it.
- **Delivery execution** — sprint management, blocker removal, and meeting summaries with tracked actions. A blocker that sits three days with no removal attempt is an unmanaged risk.

The three are not separate: a scope change arrives as a stakeholder problem that blocks a sprint, and the manager works all three at once.

![The three delivery activities a DM/PM runs every sprint — scope/risk/issue management, customer/stakeholder relations, and delivery execution — each with its cadence and its characteristic failure signal, and all three interlocking](diagrams/recurring-delivery-activities.svg)

##### Block 2 — The three levers

A DM/PM operates three levers, and the L3 distinction is that all three are *measured*, not merely claimed.

![Three levers a DM/PM operates — Direction (on track?), Economics (does it pay?), Conditions (can the team work?) — each with its characteristic failure mode](diagrams/three-levers.svg)

*Source: EPAM AI Run program team*

- **Direction** — the team knows where it is going and whether it is on track, on evidence rather than the manager's assurance. Three artefacts supply that evidence: the roadmap names artefacts and owners, not only phases and dates; the status report carries a go-to-green action per red item, not a RAG colour alone; the maturity roadmap names which SDLC phase sits at which level, cites the artefact behind the score, and assigns a named owner to each gap. The characteristic failure is the commitment nobody can grade — a risk register with no treatment owner, a maturity claim with no artefact behind it.
- **Economics** — the manager knows what delivery costs, what it produces, and whether the trade-offs are defensible. **AI costs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-costs`) are read as a delivery metric in the dashboard, beside throughput and quality — what a maturity jump cost per team, per feature, per model — not buried in a finance sheet. The characteristic failure is **contingency reserve** disguised as margin (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contingency-reserve`): conflate the two and the risk reserve becomes invisible while the profit line flatters.
- **Conditions** — the environment that makes the other two possible: context-engineering standards (rule files, prompt libraries, reusable templates), artefact standards (what is version-controlled, who reviews it, when it is deprecated), the named **AI Champion** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-champion`) network, and an onboarding path that reaches productive AI use in days, not weeks. The characteristic failure is mistaking access for adoption — a team where everyone holds a licence but prompts live in private chat histories is at L1, not L2, whatever the invoice says.

All three depend on inputs the manager does not produce alone. Direction needs planning assumptions, honest maturity self-assessments, and capacity numbers from the roles doing the work. Economics needs role-level data — approximate timesheets turn the cost-per-feature figure into fiction. Conditions improve every time a role version-controls its prompts, acceptance criteria, and carry-forward artefacts. A manager who invents these inputs is flying blind; the [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) only scores honestly when the artefacts behind it exist.

##### Block 3 — Reading the stakeholder field

Stakeholder work is a core daily activity, not a soft skill the manager happens to have. Three habits keep it honest at L3.

First, **map stakeholders by *interest × influence*, not by org chart**. A high-influence, low-interest VP needs a different cadence than a high-interest, low-influence product owner — the same title can sit in two different quadrants. The grid implies four postures: manage the high-interest, high-influence quadrant closely; keep the high-influence, low-interest quadrant satisfied; keep the high-interest, low-influence quadrant informed; and monitor the rest.

Second, **name a *key concern* per stakeholder** — the specific thing that would make this person block or escalate ("a regulator audit in Q3 with no evidence of test coverage", not "quality").

Third, **name an *engagement signal* per stakeholder** — the observable behaviour that says the relationship is healthy or drifting: response time on reviews, attendance at the steering call, a tone shift in written feedback. Two missed signals in a row is the early warning; waiting for the escalation is too late.

The communication plan is the output of that map — one weekly email to everyone means the map was skipped. Stakeholder failure usually starts upstream: when a stakeholder hears about a scope change from someone other than the manager, the trust cracks. Information that belongs in the stakeholder loop has to reach the manager early enough to manage it.

![Stakeholder interest-by-influence matrix with four working postures: manage closely (high interest, high influence), keep satisfied (high influence, low interest), keep informed (high interest, low influence), and monitor the rest — with the high-influence VP and high-interest product owner placed](diagrams/stakeholder-interest-influence.svg)

*Source: EPAM AI Run program team*

##### Block 4 — Where AI helps, and where the human owns the call

AI now assists every recurring delivery deliverable that has a template. What it does not do is make the call on the right-hand column below.

| AI assists                                                     | Human-owned (non-negotiable)                                                        |
| -------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Drafting status memos, meeting summaries, retro analysis       | Strategic decisions on team direction, client positioning, programme scope          |
| Risk identification and dependency surfacing from project data | Resource and capacity decisions (who works on what, at what cost)                   |
| Estimation drafts and historical-comparable lookups            | Escalation calls on cost, quality, governance, or client risk                       |
| Backlog clustering, defect dedup, action tracking              | Performance-management conversations                                                |
| Onboarding-doc drafting, FAQ surfacing                         | Contract changes and client commitments                                             |
| Dashboard commentary, weekly readout assembly                  | Risk acceptance at portfolio level                                                  |
| RFP drafting, proposal-section writing                         | Hiring, team composition, **AI Champion** designation                               |
| Anomaly detection in delivery and product metrics              | What a metric anomaly means for the client relationship                             |

The right-hand column is not where AI is blocked — it is where the manager owns the outcome and signs the call. AI drafts options, surfaces precedent, and summarises context on every item there; the decision still travels through the human, because the failure mode of getting one wrong is real harm to a person, a client, or a regulatory obligation. *"The agent recommended it"* is not a defence that survives a review. And as agents take on more of the left-column sub-tasks, they run on the rest of the team's specifications, acceptance criteria, and context documents. Vague inputs produce unreliable output that needs human rework; clear, version-controlled context produces output the next agent can build on instead of redo.

##### Block 5 — How the team is graded

Two models sit behind every maturity claim. The first is *what* gets scored: the five dimensions of the [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework), each rated L1–L3. The scale runs **L1 (At Risk) → L2 (Baseline) → L3 (Frontier)**; a phase or team not using AI at all sits at **L0**, below the ladder. The bands in the table below — including the >70% daily-active-usage threshold at L2 and >80% at L3 — are the framework's, not numbers invented here. A maturity score is a *profile* across the five dimensions, scored at team level, not a single number — and it is only honest when the artefacts behind each dimension exist. At L3 the framework adds two more dimensions, Novel Tools and AI Costs, so an L3 profile spans seven.

| Dimension | What it measures | L1 (At Risk) | L2 (Baseline) | L3 (Frontier) |
| --- | --- | --- | --- | --- |
| **AI Capabilities** | how far AI runs the work | assisted (deliverables made with AI help, results vary) | augmented (>50% of core-role deliverables made and verified with AI) | agentic (agents handle sub-tasks; new ways of working) |
| **Reusability** | whether assets compound | siloed (local prompts and scripts used by individuals) | shared (prompts, rules, context, custom agents reused; onboarding materials updated) | codified (rules and custom agents maintained as code; automated improvement loops) |
| **AI Champions** | who drives adoption on the team | sporadic (enthusiasts acting without a mandate) | designated (at least one champion per team) | embedded (all core roles represented; a champions network) |
| **Performance Tracking** | whether adoption is measured | partial (anecdotal evidence, no standard metrics) | tracked (productivity metrics defined and measured consistently) | governed (AI cost tracked; reviews drive optimisations to output per total cost) |
| **Daily Active Usage (DAU)** | how routine AI use is | low (occasional use) | majority (>70% DAU) | prevalent (>80% DAU) |

Most projects should aim for L2. An assessment is not required at L1, but is required at L2 and L3 — the level a team claims has to be scored against the rubric with the artefacts behind it.

![The AI-SDLC maturity rubric as an L1→L3 ladder across the five dimensions — AI Capabilities (assisted→augmented→agentic), Reusability (siloed→shared→codified), AI Champions (sporadic→designated→embedded), Performance Tracking (partial→tracked→governed), and Daily Active Usage (low→majority >70%→prevalent >80%) — with L1 At Risk, L2 Baseline, L3 Frontier, and assessment required at L2+](diagrams/maturity-ladder-dimensions.svg)

The second model is *who* drives the change. Adoption needs three named roles, and it stalls when any one is missing:
- **Enthusiast** — the **AI Champion** who pilots tools and builds reusable assets; missing, and good practice never spreads past the person who found it.
- **Manager** — the DM/PM who runs adoption as measured delivery; missing, and adoption is a side project no one is accountable for.
- **Executive Sponsor** — the executive or client sponsor with written authority to unblock policy or budget; missing, and the first policy question stalls the team because no one can change the rule.

![AI adoption as a hub needing three named roles, stalling if any one is missing — the Enthusiast/AI Champion who pilots tools and builds reusable assets, the Manager/DM-PM who runs adoption as measured delivery, and the Executive Sponsor with written authority to unblock policy or budget](diagrams/three-change-roles.svg)

##### Block 6 — The two-way contract

L3 delivery runs both ways. The manager owes the team a maturity roadmap with named owners, adoption metrics with defined denominators, AI cost visible in the dashboard, clear escalation paths, and a named **executive sponsor** with written authority to unblock policy or budget. In return, the system needs evidence that lands in every role's own work, every sprint:

- **Carry-forwards in version control**, not personal drives — if the manager has to book time to recover context, the artefact does not exist yet.
- **Clear acceptance criteria** — testable and unambiguous; the agent that drafts the next sprint backlog relies on them.
- **Documented decisions** — a **Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) entry with alternatives and rationale, not "we agreed in a chat"; a scope choice cannot be defended to a sceptical stakeholder from a private conversation.
- **Honest maturity self-reports with evidence** — the framework's dimensions can only be scored if the artefacts exist; the work is the evidence.
- **Retros that produce artefacts** — a retro that ends with no written output does not compound; a bi-weekly cadence × ≥1 artefact is 26 reusable artefacts a year.

![The two-way L3 delivery contract — what the manager owes the team (a maturity roadmap with named owners, adoption metrics with defined denominators, AI cost in the dashboard, clear escalation paths, a named executive sponsor) and what every role gives back each sprint (version-controlled carry-forwards, clear acceptance criteria, documented decisions, honest maturity evidence, artefact-producing retros)](diagrams/two-way-contract.svg)

A manager cannot honestly claim L2 if no artefacts exist; a team that produces them makes the claim defensible. The contract is concrete per role:

| Your role | What your work gives the delivery system | Lever it feeds |
| --- | --- | --- |
| PROD / BA | testable acceptance criteria; documented scope decisions | Direction |
| Design | journey and usability requirements | Direction |
| Architecture | decision records with rationale and rejected options | Direction / Conditions |
| Engineering | version-controlled specs and context; PR evidence | Conditions / Economics |
| QA | test evidence, golden sets, coverage numbers | Direction |
| Data | feature definitions; data-quality numbers | Economics |
| Infrastructure | gateway logs (the AI-costs source); runbooks | Economics |
| Security | the scored risk register and evidence pack | Direction |

#### Anti-Patterns

- **The kick-off risk register.** Written in week one and never updated, with no cadence, owner, or probability score → risks surface as crises because nobody was watching. *Done right:* score probability × impact and review on a fixed cadence, with a named owner per risk.
- **RAG without a route back to green.** A red item carries a colour but no corrective action → the report records the problem and changes nothing. *Done right:* every red carries a named go-to-green action, an owner, and a date.
- **Maturity claims without artefact evidence.** "We're at L2" with nothing in version control → the claim collapses the moment a buyer asks for proof. *Done right:* cite the artefact behind each level.
- **One cadence for all stakeholders.** A single weekly email to everyone → the high-influence exec and the low-interest reviewer are both served badly. *Done right:* derive the cadence from the interest × influence map.
- **Contingency absorbed into margin.** Risk reserve and profit on one line → when a risk materialises both vanish together and neither was visible beforehand. *Done right:* keep contingency and margin as separate lines.
- **Decisions that live in chat.** Scope agreed verbally and never written down → the rationale is gone when the question resurfaces, and no record exists for anyone who was not in the room. *Done right:* capture a **Decision Memory** entry with alternatives and rationale.

#### Outcomes

By the end of Wide Theory you can:

1. Name the three levers a DM/PM operates (Direction, Economics, Conditions) and the evidence each one requires.
2. Describe the DM/PM's recurring activities and why they run every sprint rather than at project milestones.
3. Identify the five things every role's work owes the delivery system (carry-forwards, clear acceptance criteria, documented decisions, honest maturity evidence, artefact-producing retros).
4. Tell a measured L3 commitment from an asserted one, and name what a sceptical reviewer would attack first.

![Wide Theory recap card — the mental model that a delivery commitment is only as strong as its evidence, with Direction, Economics, and Conditions measured not asserted at L3, above the six Key Messages of the section](diagrams/wide-theory-recap.svg)
