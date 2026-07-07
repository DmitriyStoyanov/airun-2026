### 1.1 — Wide Theory

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI Run — GenAI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is useful optional pre-work. It gives practical GenAI katas for non-technical specialists, a short view of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code.

#### Why this matters for you

Two questions sit under every PROD/BA handoff.

A Product Manager asks:

> Are we building the right thing?

A Business Analyst asks:

> Are we building it completely and correctly?

You may hold a different title. You still live downstream of both answers.

The role is shifting on two fronts at once:

- AI accelerates the requirements work itself.
- The spec gains new dimensions when the system it specifies *contains* AI — evals, quality thresholds, and a refusal contract become part of the spec, not a QA afterthought.

Both shifts point the same way: the spec now carries more, so a thin one costs more.

When the spec is thin, each downstream role pays for it:

- engineers build the wrong behaviour;
- QA tests behaviours outside the user's need;
- Design prototypes the wrong problem;
- agents amplify the ambiguity faster than humans can catch it.

The mental model for this module is simple:

> At L3, the spec is the contract between humans and agents.

AI amplifies whatever clarity or noise the spec carries. A bad spec produces fast garbage, confidently and at scale.

Forty-five minutes here gives you the vocabulary to:

- read a spec critically;
- name the four risks every spec must clear;
- push back on a thin handoff;
- direct AI to draft PROD/BA artefacts;
- recognize when the feature needs a real PM/BA.

#### Goal

After this Wide Theory, you can read and pressure-test the L3 PROD/BA artefacts a downstream role consumes:

- executable specs;
- embedded eval criteria;
- traceability chains;
- Decision Memory.

You are reading as a downstream collaborator. Specialist spec authorship belongs to the Deep path.

#### Time

~45 min.

#### Audience

Anyone outside PROD/BA specialization:

- consultants;
- designers;
- engineers;
- QAs;
- architects;
- data roles;
- infrastructure and operations roles;
- security roles;
- management roles.

#### Prerequisites

Complete these first:

- Onboarding;
- Fundamentals;
- Consulting/SME.

Bring one of these:

- the **Opportunity Brief** from Consulting/SME;
- a reference case standing in for it.

#### Must cover

> **The spec is the contract between humans and agents. A bad spec produces fast garbage — confidently, and at scale.**

The seven topics below follow the path of a spec.

First, inherited context becomes a framed product. Then that frame becomes an executable spec. The spec holds when it clears the right risks, survives the build handoff, and reaches the people who act on it.

- **Discovery & context** — what PROD/BA inherits: organizational context, the tech-landscape brief, stakeholder mapping and validation, and where AI helps versus where humans own the call.
- **Product framing** — product versus solution framing, persona, journey map, JTBD, vision above the spec, product AI capabilities, and outcome-driven delivery.
- **Requirements: the executable spec** — spec as context plus commands, acceptance criteria as behaviour, quality thresholds, NFRs, evals as requirements, Decision Memory, and traceability.
- **Cross-functional fluency** — the four SVPG risks, ownership configurations, Product Trio, PM ↔ Commercial, audience contract, and PM versus SME versus user.
- **The build-and-validate interface** — Definition of Ready, UAT-script review, defect triage, release readiness, and communication.
- **How to ask AI to do PROD/BA work** — the give-it-X, ask-for-Y pattern and the one check for each artefact.
- **When to pull in a real PM/BA** — the escalation triggers where AI-assisted coverage stops being safe.

#### Key messages

- Everything PROD/BA produces transforms inherited context.
- Discovery is a three-stage filter: synthetic pre-validation → prototype validation with real users → metrics validation.
- The spec is only as strong as the stakeholders you validate it against.
- Product / Solution Vision sits above the spec. It survives while specs change underneath.
- The PM proposes the product AI capabilities. Architecture confirms feasibility.
- Acceptance criteria are the highest-impact artefact because they downstream into design, code, tests, and evals.
- For an AI feature, evals are part of the definition. They are requirements.
- Every spec must address all four SVPG risks before delivery starts.
- The skipped risks are often viability and feasibility.
- PROD/BA work continues through Definition of Ready, UAT-script review, defect triage, and release readiness.
- AI drafts; you validate. Fluent output is still only a draft.
- Covering the role with AI has a boundary. Escalate on one-way-door decisions, stakeholder conflict, regulated domains, or a non-trivial safety contract.

#### Structure

Each block turns one topic into a review question a non-specialist can ask.

![The Wide-theory block spine: inherited context becomes a framed product, then the executable spec, which holds once it clears the four risks and reaches the right people](diagrams/prodba-block-spine.svg)

---

##### Block 1 — Discovery & context: what PROD/BA inherits

The thread: PROD/BA starts from inherited context. That context sets the constraints, names the stakeholders, and defines where AI can help before the spec begins.

PROD/BA starts downstream of Consulting/SME.

It receives the Opportunity Brief and turns it into a spec package. That transformation works only when the inherited context is clear.

Four inputs set the constraints for everything that follows.

| Input | What it gives PROD/BA | What can break |
|---|---|---|
| **Organizational context** | Goals, capabilities, drivers, policies. | The spec optimizes the wrong constraint. |
| **Tech-landscape brief** | The upstream AI-versus-classical framing. | PROD/BA redoes strategy instead of consuming it. |
| **Stakeholder mapping and validation** | A RACI plus a communication plan. RACI means responsible, accountable, consulted, informed. | The spec gets validated by the wrong people. |
| **AI-help / human-owned split** | AI handles synthesis and multi-source aggregation. Humans own problem selection, ethics, trust, and politics. | Fluent synthesis hides a weak decision. |

Discovery reaches PROD/BA through three filters:

1. synthetic pre-validation;
2. prototype validation with real users;
3. metrics validation.

Treat those filters as a chain. If one is missing, the spec inherits a weaker signal.

![The four inputs PROD/BA inherits — organisational context, the tech-landscape brief, stakeholder mapping with a RACI, and the AI-helps/human-owns split — feeding the transformation into everything PROD/BA produces downstream](diagrams/inherited-context-inputs.svg)

**Meridian example:** for the click-and-collect availability feature, validate with the store-operations lead who owns phantom-stock cancellations. Pick the wrong stakeholder and the spec solves a pain the real owner may reject.

**The point:** A spec starts as inherited context. Your first review question is: did PROD/BA validate the context with the stakeholder who owns the pain?

---

##### Block 2 — Product framing: PM core

The thread: inputs become useful when PROD/BA chooses the product frame. The frame names the user, the job, the vision, the AI capability, and the outcome the spec must protect.

Inputs are still short of requirements.

PROD/BA is where opportunity becomes executable. That translation starts with a product decision, then becomes a backlog.

| Frame | Plain meaning | Review question |
|---|---|---|
| **Product vs solution framing** | Consulting/SME owns problem framing. PM chooses what kind of product this is: assistant, agent, automation, decision-support, service, or app. | What product shape did the PM choose? |
| **Persona** | One-paragraph sketch of one user: goal, friction, current workaround. | Which user is this for? |
| **Journey map** | The user's path through the task, with pain points marked. | Where does the pain happen? |
| **JTBD** | Jobs-to-be-done: “When [situation], I want [action], so I can [outcome].” | Which job is the user hiring the product to do? |
| **Vision** | The stable product direction above the changing spec. | What should survive across iterations? |
| **Strategy and roadmap** | Where the product competes, what it leaves out, and the NOW / NEXT / LATER outcome path. | Which outcome comes first? |

Name the user before the vision.

When a story says “users can X,” ask:

> Which persona, in what moment, getting which job done?

![Vision sits above the spec: Product/Solution Vision, strategy, and a NOW/NEXT/LATER roadmap stay stable across iterations while the executable spec changes underneath them](diagrams/vision-above-spec.svg)

The product's AI capability also belongs in this frame.

The PM proposes the capability:

- chat;
- classification;
- retrieval;
- generation;
- agentic action;
- a mixed capability.

Architecture confirms feasibility, cost, and runtime guarantees.

Outcome-driven delivery closes the frame. The L3 PM measures outcome lift, rather than feature count.

**Meridian example:** the proposed capability is a stock-availability predictor. It tells a shopper whether an item is actually collectable before they drive over. That is a retrieval-plus-prediction call that Architecture must size.

**The point:** Product framing sits above the spec. If the frame is wrong, every later requirement inherits the wrong target.

---

##### Block 3 — Requirements: the executable spec

The thread: a framed product becomes buildable when it becomes an executable spec. That spec carries context, behaviour, thresholds, evals, decisions, and traceability.

A framed product is still intent.

It becomes useful when someone can build and verify it. That is the executable spec: the contract agents and humans act on at L3.

A clear acceptance criterion downstreams into one design, one test, and one eval. An ambiguous one downstreams into three guesses.

![How a spec propagates downstream: a clear AC produces one design, test, and eval; an ambiguous one produces three divergent guesses](diagrams/spec-downstream-amplification.svg)

###### What makes a spec executable

Use this checklist when you read a spec.

| Spec element | What it should contain | What to ask |
|---|---|---|
| **Context plus commands** | The ask and the reasoning behind it. | Can an agent act without booking a clarification call? |
| **Acceptance criteria** | Behaviour the feature must show. | Can a human or judge fail this criterion? |
| **Deterministic criteria** | Given / When / Then shape. | Does the expected behaviour have a clear pass state? |
| **AI criteria** | Behaviour, threshold, refusal or fallback contract, and quality target. | Does the spec define success for probabilistic output? |
| **NFRs** | Non-functional requirements such as latency, availability, factuality, and reliability. | Are quality thresholds part of “done”? |
| **Evals** | The tests that define working behaviour for an AI feature. | Is the eval part of the requirement? |
| **Decision Memory** | Decision, rationale, rejected alternative, owner, and review trigger. | Does the why stay with the spec? |
| **Traceability** | Opportunity → spec → design → implementation → tests → production signal → opportunity. | Can the team follow the chain forward and back? |

For deterministic features, an acceptance criterion can use Gherkin / Given–When–Then form.

For non-deterministic AI features, exact-string checks fail. The criterion names behaviour and threshold:

- complete;
- refuse;
- retry;
- delegate;
- fallback;
- stay within a quality threshold.

An **LLM-as-judge** is a language model used to score whether output meets a criterion.

Quality thresholds are acceptance criteria. Examples:

- latency: `p95 < 2s`;
- output quality: `factuality ≥ 85%` by LLM-as-judge.

For an AI feature, the eval is the acceptance criterion for a probabilistic system.

Decision Memory keeps the why with the spec. When AI drafts a Decision Memory entry, make it write the rationale, rejected alternative, and verdict.

![Traceability cycle: opportunity → spec → design → implementation → tests → production signal, closing back to opportunity](diagrams/traceability-cycle.svg)

###### Techniques, outputs, and consumers

The Deep path teaches the craft. Wide readers need the map.

| Supporting move | What it checks |
|---|---|
| Current → future → gap analysis | What changes from today to target state. |
| Cross-source conflict detection | Where notes, tickets, workshops, or policy disagree. |
| Backlog prioritisation | RICE ranks the backlog; MoSCoW sets scope (Must / Should / Could / Won't). Kano and WSJF are alternates. Each gives input; humans decide. |
| Prototype and synthetic-user validation | Whether the spec survives early pressure before engineering invests. |
| Velocity-grounded estimation | AI surfaces reference ranges from closed-story history. **AI does not estimate** — the team owns the number. |

PROD/BA outputs include:

- executable specs;
- user stories with acceptance criteria;
- eval criteria;
- Decision Memory;
- traceability matrices.

Those outputs feed downstream consumers.

| Consumer | What they consume |
|---|---|
| **Design** | User, job, scope, usability acceptance criteria. |
| **Architecture** | NFRs, AI capability scope, feasibility questions. |
| **Engineering** | Buildable behaviour and acceptance criteria. |
| **QA** | Tests, eval criteria, error paths, release gates. |
| **Management** | Portfolio rollup and decision rationale. |

**Meridian example:** the predictor's AC is falsifiable:

> phantom-stock cancellations at pickup ≤ 2%, p95 response < 1s, and a “stock unknown” fallback when confidence is low.

> 🏛 **EPAM perspective.** In an **AI Factory** — an AI-native delivery team — the spec is a version-controlled artefact that compounds across engagements. It carries prompts, evals, and Decision Memory. Traceability and Decision Memory are requirements because they let the next team reuse the spec instead of re-deriving it.

**The point:** The executable spec is the contract. It works when the behaviour, eval, decision, and traceability chain are all visible.

---

##### Block 4 — Cross-functional fluency: who works with whom

The thread: a spec becomes safe to build when it clears the four risks and reaches the right people. Ownership shape matters because each shape creates a different failure.

Your review question in this block is:

> Which risk or relationship did this spec fail to name?

![The four SVPG risks every spec must clear: Value, Usability, Feasibility, Viability](diagrams/svpg-four-risks.svg)

###### Clearing the four risks

The four SVPG risks are the minimum review surface for every spec.

| Risk | Question | Common failure |
|---|---|---|
| **Value** | Is the problem real and worth solving? | The feature ships because someone asked for it, while the outcome stays flat. |
| **Usability** | Will users adopt it and recover from errors? | The interface works in a demo, while users cannot fit it into daily work. |
| **Feasibility** | Can this team and technology build it? | The brief assumes “engineering will say if it is too hard.” |
| **Viability** | Does it work for the business: revenue, compliance, support cost, operations? | The brief assumes “legal will figure it out.” |

Most shipped-but-failed features skipped one risk. The skipped risks are often viability and feasibility.

###### Ownership configurations

Every project runs in one of four ownership shapes.

The shape changes what breaks.

| Configuration | Risk to watch |
|---|---|
| **PM only** | Edge cases get under-specified. |
| **BA only** | The team builds what the client asked for, while the needed outcome stays unclear. |
| **PM and BA** | Coordination breaks between strategy and requirement depth. |
| **PROD/BA absent** | The team lacks a clear owner for the right problem. |

At L3, AI compresses discovery and drafting enough that one person can cover more ground. You still need to know which ownership shape you are in before the project starts.

![Four role-ownership configurations and the risk each carries: PM only with edge cases under-specified, BA only with requested output built while needed outcome stays unclear, both with coordination breaks, and PROD/BA absent with ownership gap around the right problem](diagrams/ownership-configurations.svg)

###### Working with the rest of the team

The spec is a cross-functional contract.

| Relationship | Healthy pattern | Failure to spot |
|---|---|---|
| **Product Trio** | PM/BA, Designer, and Engineer collaborate from the problem statement forward. | Waterfall in disguise: constraints surface at the end. |
| **PM ↔ Commercial** | PM sends value proposition, target segment, and promise boundaries; Commercial sends win/loss and market signal. | Spec-by-demo: Sales promises a feature before PM has seen the request. |
| **Audience contract** | Each role sends PROD/BA input and gets back the spec slice it needs. | A feature list arrives instead of a problem statement. |
| **PM vs SME vs user** | SME explains the problem space; user explains the day-to-day pain; PM frames what is worth solving. | Discovery gets outsourced to SME knowledge alone. |

The Role Context table in `./modules/200-pm-ba/200-index.md` lists what each role sends PROD/BA and expects back.

**The point:** Specs fail through risk gaps and relationship gaps. Read the spec through both lenses.

---

##### Block 5 — The build-and-validate interface

The thread: PROD/BA work continues after the spec. The spec must survive sprint entry, UAT review, defect triage, and release readiness.

If you sit downstream, these gates tell you whether the spec survived contact with delivery.

| Gate | What PROD/BA checks | Failure when thin |
|---|---|---|
| **Definition of Ready (DoR)** | Story has a falsifiable AC, named user role, size, and eval rubric for an AI feature. | Ambiguous work enters the sprint and becomes rework. |
| **UAT-script review** | User Acceptance Tests cover every AC, error path, and NFR. | Tests cover the happy path and miss the behaviour that fails in production. |
| **Defect triage** | Defects are scored by business impact: severity × reach × strategic fit. | QA owns the fix but nobody owns the priority. |
| **Release readiness and communication** | Numeric release decision plus comms pack for each audience. | Stakeholders hear different versions of what shipped. |

Release communication needs audience-specific lines:

- delivery leads get scope and open risks;
- business stakeholders get behaviour change, benefit, and dates;
- release notes trace back to stories that actually shipped.

![The build-and-validate interface: after the spec, PROD/BA runs four gates — Definition of Ready, UAT-script review, defect triage (QA owns the fix, PROD/BA owns the priority), and release readiness and communication](diagrams/build-validate-interface.svg)

**The point:** The spec is alive through delivery. PROD/BA keeps the contract intact as the team builds, tests, triages, and releases.

---

##### Block 6 — How to ask AI to do PROD/BA work

The thread: when the team lacks a PM/BA, you can direct small PROD/BA tasks with AI. Give the input, name the artefact, then check the one thing fluent output often gets wrong.

At L3, you can cover thin slices of the role.

Use one repeatable pattern:

> Give AI X. Ask for Y. Check Z.

| Task | Give AI X | Ask for Y | Check Z |
|---|---|---|---|
| **Draft an acceptance criterion** | User story and outcome metric. | Given / When / Then plus one error path and one NFR. | It is falsifiable. A human or LLM-as-judge can fail it. |
| **Synthesize scattered inputs** | Tickets, notes, transcripts. | One structured requirement set. | Load-bearing details are preserved and sourced. |
| **Surface conflicts** | Two or more sources. | The contradictions between them. | AI surfaces conflicts; a human resolves against the real rule. |
| **Draft a Decision Memory entry** | The scope call. | Rationale and rejected alternative, plus the decision. | The reasoning is yours. The model only drafted it. |
| **Attack your own framing** | Vision or spec in a fresh session. | Weak, vague, or unfalsifiable parts. | You patch what the critique finds. |

![Directing AI on PROD/BA work as a two-lane flow: you give the input and name the artefact, AI drafts it, then you run the one check that fluent output tends to fail — AI drafts, you validate](diagrams/ai-drafts-you-validate.svg)

The rule under all five tasks:

> AI drafts; you validate.

Fluent output is still only a draft.

**The point:** AI can help you cover narrow PROD/BA moves. It does the draft. You own the check.

---

##### Block 7 — When to pull in a real PM/BA

The thread: AI-assisted coverage has a boundary. Escalate when the decision carries lasting cost, stakeholder politics, audit exposure, unclear problem fit, unanswered risks, or a serious safety contract.

Pull in a real PM/BA when any trigger below appears.

| Trigger | Why it needs a specialist |
|---|---|
| **Irreversible, high-impact decision** | Pricing, data model, or compliance commitment is a one-way door. AI can inform; a human owns the decision. |
| **Active stakeholder conflict** | The call is political rather than analytical. |
| **Regulated domain** | The traceability chain is audit evidence. |
| **Inherited goal is unclear** | The team lacks evidence that this is the right problem. |
| **Four SVPG risks remain unanswered** | The brief cannot support a safe build decision. |
| **Non-trivial AI safety or refusal contract** | The feature can cause harm, leak data, or must refuse whole request categories. |

> ⚠️ **Escalation rule:** covering the role with AI is useful for thin slices. It becomes unsafe when the feature needs accountable product judgment.

![The AI-coverage boundary: thin PROD/BA slices are safe to cover with AI, but any one of six triggers — a one-way-door decision, active stakeholder conflict, a regulated domain, an unclear inherited goal, unanswered SVPG risks, or a non-trivial AI safety or refusal contract — pushes the feature across into specialist-required territory where a human owns the call](diagrams/escalation-boundary.svg)

**The point:** Escalation is part of doing the role well. A confident spec for the wrong thing is still the wrong thing, built fast and at scale.

---

#### Anti-patterns

Use these patterns as review prompts.

A weak spec usually leaves a visible trace. Match the trace to the broken principle, then ask the precise question.

##### Spec-level patterns

| Anti-pattern | What breaks | Better move |
|---|---|---|
| **Polished prose without falsifiable ACs** | Every engineer interprets the feature differently. | Each story carries at least one criterion a human or judge can fail. |
| **“The output should be accurate”** | “Done” is undefined, and LLM-as-judge cannot score it. | Name behaviour, threshold, and gate or monitor label. |
| **AI-generated stories treated as finished** | Plausible-but-wrong requirements scale quickly. | Ground each story in real user signal, source, or validated assumption. |
| **Spec thrown over the wall** | Traceability to opportunity and evals disappears. | Link each meaningful story backward to opportunity and forward to a test or eval. |
| **Hidden prompt assumptions** | Agent behaviour becomes hard to reproduce. | Put every assumption the prompt relies on into the spec. |
| **Implementation specified too early** | Downstream teams lose design space. | State behaviour and constraints; Architecture decides implementation. |
| **Decision Memory skipped** | The team relitigates or reverses decisions later. | Record decision, rationale, rejected alternative, owner, and review trigger. |

##### Cross-role patterns

| Anti-pattern | What breaks | Better move |
|---|---|---|
| **Feature factory** | PM sends a feature list; Design and Engineering solve the wrong problem faster. | Start with the user problem and outcome metric. |
| **Discovery theatre** | Interviews happen, then the output becomes a feature list anyway. | Turn research into assumptions, risks, and a problem statement. |
| **PM as proxy** | PM “represents” users without recent user signal. | Cite the last real user signal or mark the assumption unvalidated. |
| **Scope creep via AI** | AI creates 50 stories; engineering load explodes. | Use AI to propose, then apply prioritisation and cut. |
| **Trio by name only** | PM, Design, and Engineering meet after the problem has hardened. | Involve Design and Engineering while the problem is still movable. |
| **Sales drives the roadmap** | Roadmap becomes a collection of deals. | Translate deal pressure into value, viability, and strategic-fit questions. |

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- name the four SVPG risks every spec must clear before delivery starts;
- tell a falsifiable acceptance criterion from an aspirational one;
- explain why evals are part of AI-feature requirements;
- read the spec as a human-agent contract;
- check whether a story carries behaviour, threshold, and traceability;
- direct AI to draft a PROD/BA artefact;
- validate the draft before downstream work starts;
- name when to pull in a real PM/BA instead of covering the role solo.

![Wide Theory recap — the spec is the contract between humans and agents, a bad spec produces fast garbage at scale, discovery transforms inherited context, vision sits above the spec, every spec clears the four SVPG risks, the work continues past the spec, AI drafts and you validate, and covering the role has a boundary](diagrams/wide-recap.svg)
