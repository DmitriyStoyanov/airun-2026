### 1.1 — Wide Theory

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. You could take this learn course as additional study.

#### Why This Matters for You

Two questions sit under everything a PROD/BA does: a Product Manager asks *are we building the right thing?* and a Business Analyst asks *are we building it completely and correctly?* You may never hold either title, but you live downstream of both answers — so the first job here is to make those two questions yours.

The role is shifting on two fronts at once — AI accelerates the requirements work itself, and the spec takes on new dimensions when the system being specified *contains* AI. Index §0.5 covers both shifts; what matters here is the consequence for you. When the spec is ambiguous, engineers build the wrong thing, QA tests behaviours nobody wanted, and Design prototypes the wrong problem. So here is the one mental model to carry out of this module: at L3 the spec is the **contract between humans and agents**. AI amplifies whatever clarity or noise you ship — so a bad spec produces fast garbage, confidently and at scale.

Forty-five minutes here gives you the vocabulary to read a spec critically, name the four risks every spec must clear before delivery starts, push back when a handoff is thin, direct AI to draft the role's artefacts, and recognise when a feature is past what you should cover alone.

#### Goal

Build literacy with what L3 PROD/BA work produces — executable specs, embedded eval criteria, traceability chains, Decision Memory — and how to consume those artefacts as a downstream role. You leave able to *recognise and pressure-test* a spec, not to author a specialist one (that's the Deep path).

#### Time

~45 min.

#### Audience

Anyone not specialising in PROD/BA — consultants, designers, engineers, QAs, architects, data, infra, security, management.

#### Prerequisites

The Onboarding, Fundamentals, and Consulting/SME modules completed; the [Opportunity Brief](../000-glossary.md#opportunity-brief) from Consulting/SME in hand (or a Reference Case to stand in for it).

#### Must Cover

> **The spec is the contract between humans and agents. A bad spec produces fast garbage — confidently, and at scale.**

This section covers seven topics. The first four run in dependency order — what PROD/BA inherits becomes a framed product, which becomes the executable spec, which only holds once it clears the right risks and reaches the right people; the last three cover what you do with a spec once it exists.

- **Discovery & context** — what PROD/BA inherits: organisational context, the tech-landscape brief, stakeholder mapping and validation, and where AI helps and where it doesn't.
- **Product framing** — product vs solution framing, naming the user (persona, journey map, JTBD), the vision that sits above the spec, the product's AI capabilities, and outcome- over feature-driven delivery.
- **Requirements: the executable spec** — the spec as context not only commands, acceptance criteria as behaviour, quality thresholds and NFRs, evals as part of the requirements, Decision Memory, and traceability.
- **Cross-functional fluency** — the four SVPG risks, who owns the role, the Product Trio, PM ↔ Commercial, the audience contract, and PM vs SME vs user.
- **The build-and-validate interface** — Definition of Ready, UAT-script review, defect triage, and release readiness and communication.
- **How to ask AI to do PROD/BA work** — the give-it-X, ask-for-Y pattern and the one thing to check on each artefact.
- **When to pull in a real PM/BA** — the escalation triggers where covering the role with AI stops being safe.

#### Key Messages / Ideas

- **Everything PROD/BA produces is a transformation of inherited context** — discovery is a three-stage filter (synthetic pre-validation → prototype validation with real users → metrics validation), not a single "go talk to users" event, and the spec is only as good as the stakeholders you validate it against.
- **Product / Solution Vision and framing sit *above* the spec** — they survive iterations while specs change underneath; the PM proposes the AI capabilities and Architecture confirms feasibility.
- **The spec is the contract between humans and agents — a bad spec produces fast garbage.** Acceptance criteria are the highest-impact artefact (they downstream into designs, code, and tests), an AI feature's evals are part of its definition not a QA afterthought, and outcome-driven delivery names how you'll know it worked *in production*.
- **Every spec must address all four SVPG risks** before delivery starts — the most-skipped are viability and feasibility, and the PROD/BA project configuration changes *what* breaks, not *whether* something breaks.
- **PROD/BA work doesn't stop at the spec** — Definition of Ready, UAT-script review, defect triage, and release readiness are how the spec survives contact with the build and reaches the people who act on it.
- **AI drafts, you validate** — AI doesn't change what makes a good story (clear, testable, valuable); it changes how *often* you can produce one and how *dangerous* a bad one becomes, so fluent output is not correct output.
- **Covering the role with AI has a boundary** — escalate to a specialist on one-way-door decisions, stakeholder conflict, regulated domains, or a non-trivial safety contract; the cost of not escalating is a confident spec for the wrong thing, built fast and at scale.

#### Structure (Per-topic context blocks)

Each block elaborates one topic from the list above — mental model first, then the precise definition.

##### Block 1 — Discovery & context (what PROD/BA inherits)

*The thread: everything PROD/BA produces is a transformation of what Consulting/SME hands over — so the spec is only ever as good as the context you carry forward and the stakeholders you validate it against.* Four inputs set the constraints every later block inherits:

- **Organisational context** — goals, capabilities, drivers, policies.
- **Tech-landscape brief** — the AI-vs-classical framing, produced upstream. Consume it; don't redo it.
- **Stakeholder mapping & validation** — a [RACI](../000-glossary.md#raci) plus a communication plan naming who hears what, through which channel, how often. AI drafts the matrix; you own the relationship calls.
- **Where AI helps and where it doesn't** — synthesis and multi-source aggregation: yes; problem selection, ethics, stakeholder trust, and organisational politics: human-owned.

*On Meridian (Case A),* the stakeholder you validate the click-&-collect availability feature against is the store-operations lead who owns the phantom-stock problem — name the wrong stakeholder and the spec solves a pain nobody has.

##### Block 2 — Product framing (PM core)

Inputs aren't requirements yet. PROD/BA is **where opportunity becomes executable**, and that translation starts with a product decision, not a backlog — frame the product wrong and every requirement in Block 3 inherits the error.

- **Product vs solution framing** — Consulting/SME owns *problem* framing; the PM picks what kind of product this is (e.g. assistant, agent, automation, decision-support) and the shape of the solution.
- **Name the user before the vision** — a **persona** is a one-paragraph sketch of one user (goal, friction, current workaround — not demographics); a **journey map** traces that user's path through the task with the pain points marked; **[JTBD](../000-glossary.md#jobs-to-be-done)** frames the underlying job in one sentence — *"When [situation], I want to [action], so I can [outcome]."* When a story says "users can X," ask *which persona, in what moment, getting which job done?* (How to build these is the Deep path.)
- **Vision sits above the spec** — the Product / Solution Vision survives across iterations while the spec changes underneath it. It pairs with a **strategy** (where you compete and what you will *not* build) and a **roadmap** that lists outcomes (NOW / NEXT / LATER), not features.

![Vision sits above the spec: Product/Solution Vision, strategy, and a NOW/NEXT/LATER roadmap stay stable across iterations while the executable spec changes underneath them](diagrams/vision-above-spec.svg)

- **AI capabilities of the product** — the PM *proposes* which capabilities the product offers (chat, classification, retrieval, generation, agentic action) and at what autonomy; **Architecture confirms** feasibility, cost, and runtime guarantees.
- **Outcome-driven, not feature-driven** — the L3 PM measures outcome lift, not feature count.

*On Meridian,* the proposed capability is a stock-availability predictor that tells a shopper whether an item is really collectable before they drive over — a retrieval-plus-prediction call Architecture has to size.

##### Block 3 — Requirements: the executable spec (BA core)

A framed product is still only intent until it's written down as something buildable. Block 3 is where it becomes the **executable spec** — the contract agents act on at L3. A clear acceptance criterion downstreams into a design, a test, and an eval; an ambiguous one downstreams into three guesses.

![How a spec propagates downstream: a clear AC produces one design, test, and eval; an ambiguous one produces three divergent guesses](diagrams/spec-downstream-amplification.svg)

###### What makes a spec executable

- **The spec is context, not only commands** — agents work better with the *reasoning* behind the ask. The executable spec carries the why, so an agent can act on it without re-asking you.
- **Acceptance criteria name behaviour, not output** — for a deterministic feature an AC reads in **[Gherkin](../000-glossary.md#gherkin)** / Given–When–Then form; for a non-deterministic one there is no exact string to match, so the AC names *behaviour* (refuse, retry, delegate, complete) plus a threshold. *(How to author one is the Deep path.)*
- **Quality thresholds are acceptance criteria** — the AC also names the **[non-functional requirements](../000-glossary.md#nfr)**: latency (`p95 < 2s`), output quality (`factuality ≥ 85%`) by [LLM-as-judge](../000-glossary.md#llm-as-judge). For AI features these are acceptance criteria, not QA afterthoughts.
- **Evals are part of the requirements** — every AI feature ships with the evals that define "working." The eval *is* the acceptance criterion for a probabilistic system.
- **[Decision Memory](../000-glossary.md#decision-memory)** — a short entry per significant scope call: the decision, the rationale, and the rejected alternative. The rationale and the rejected option are the point — they keep the *why* with the spec instead of in someone's head. When AI drafts the entry, make it write that reasoning too, not only the verdict.
- **Traceability** — a continuous chain: opportunity → spec → design → implementation → tests → production signal → back to opportunity.

![Traceability cycle: opportunity → spec → design → implementation → tests → production signal, closing back to opportunity](diagrams/traceability-cycle.svg)

###### Techniques, outputs, and consumers

- **The supporting moves** (named here, learned in Deep) — current → future → gap analysis, cross-source conflict detection, backlog prioritisation (RICE for ranking, MoSCoW for scope; Kano and WSJF as alternates), prototype and [synthetic-user](../000-glossary.md#synthetic-persona) validation, and velocity-grounded estimation, where AI suggests ranges from your team's own closed-story history and the team owns the number. AI does not estimate.
- **Outputs PROD/BA produces:** executable specs, [user stories](../000-glossary.md#user-story) with acceptance criteria, eval criteria, Decision Memory, traceability matrices. **Consumers:** Design (prototypes), Architecture (NFRs), Engineering (implementation), QA (tests/evals), Management (portfolio rollup).

*On Meridian,* the predictor's AC is falsifiable: phantom-stock cancellations at pickup ≤ 2%, p95 response < 1s, and a "stock unknown" fallback when confidence is low.

> 🏛 **EPAM perspective.** In an [AI Factory](../000-glossary.md#ai-factory) — an AI-native delivery team — the spec is not a one-off document but a version-controlled artefact that compounds across engagements, alongside the prompts, evals, and Decision Memory it carries. That is why traceability and Decision Memory are *requirements*, not paperwork: they are what lets the next team reuse the spec instead of re-deriving it.

##### Block 4 — Cross-functional fluency (who works with whom)

A spec is only as good as the risks it clears and the people who act on it.

![The four SVPG risks every spec must clear: Value, Usability, Feasibility, Viability](diagrams/svpg-four-risks.svg)

###### Clearing the four risks

- **[SVPG Four Risks](../000-glossary.md#risk-gates)** — every spec must address **Value** (is the problem real and worth solving?), **Usability** (will users adopt it?), **Feasibility** (can this team and tech build it?), and **Viability** (does it work for the business — revenue, compliance, support cost?). Most "shipped but failed" features skipped one — usually viability ("legal will figure it out") or feasibility ("engineering will say if it's too hard").
- **Who owns the role** — every project runs in one of four configurations, each with a named risk: PM only (edge cases under-specified), BA only (the team builds what the client *asked for*, not what they *need*), both (coordination breaks), or neither (no one owns the right problem). At L3, AI compresses discovery and drafting enough that one person can cover both jobs — know which you're in before the project starts.

![Four role-ownership configurations and the risk each carries: PM only (edge cases under-specified), BA only (builds what was asked, not what is needed), both (coordination breaks), neither (no one owns the right problem)](diagrams/ownership-configurations.svg)

###### Working with the rest of the team

- **The Product Trio** — PM/BA + Designer + Engineer collaborate from the problem statement forward, not sequentially. The classic failure is waterfall in disguise: the constraints that would have changed the hypothesis surface only at the end, when change is most expensive.
- **PM ↔ Commercial** — the PM sends the value proposition, target segment, and "do-not-promise" boundaries, and receives win/loss patterns and market signal. Red flag — **spec-by-demo**: sales promises a feature before the PM has seen the request.
- **The audience contract** — what each role sends PROD/BA and expects back is the §0.4 interfaces table. If a PM hands you a feature *list* instead of a problem *statement*, discovery wasn't done.
- **PM vs SME vs user** — SMEs tell you *how the problem space works*; users tell you *what their day is like*; the PM frames *what's worth solving*. Outsourcing discovery to the SME produces a technically accurate spec for the wrong user problem.

##### Block 5 — The build-and-validate interface

PROD/BA work doesn't stop at the spec — you sit on the other side of every build handoff, and the Wide audience (QA, engineers, management) *receives* these artefacts:

- **Definition of Ready (DoR)** — a story that fails the gate (no falsifiable AC, no named user role, unsized, no eval rubric for an AI feature) goes back to refinement, not into the sprint.
- **UAT-script review** — PROD/BA checks the User Acceptance Tests cover every AC, error path, and NFR, not only the happy path.
- **Defect triage** — defects are scored by business impact (severity × reach × strategic fit) and called release-blocker / ship-with-known-issue / defer; QA owns the fix, PROD/BA owns the priority.
- **Release readiness & communication** — a numeric go/no-go, plus a comms pack: delivery leads get scope + open risks, business stakeholders get the behaviour change + benefit + dates, and every line of the release note traces back to a story that actually shipped.

![The build-and-validate interface: after the spec, PROD/BA runs four gates — Definition of Ready, UAT-script review, defect triage (QA owns the fix, PROD/BA owns the priority), and release readiness and communication](diagrams/build-validate-interface.svg)

##### Block 6 — How to ask AI to do PROD/BA work

At L3 you direct the role's work even when no PM/BA is on the team. For each ask, give AI the input, name the artefact you want back, and check the one thing fluent output gets wrong:

| Task | The ask (give it X → ask for Y) | What you check |
|---|---|---|
| **Draft an acceptance criterion** | the user story + the outcome metric → Given/When/Then plus one error path and one NFR | it's falsifiable — could an [LLM-as-judge](../000-glossary.md#llm-as-judge) score it? |
| **Synthesise scattered inputs** | the tickets, notes, and transcripts → one structured requirement set | nothing load-bearing was dropped or invented |
| **Surface conflicts** | two or more sources → where they contradict | each candidate against the real rule — AI surfaces, you resolve |
| **Draft a Decision Memory entry** | the scope call → the rationale and the rejected alternative, not only the verdict | the reasoning is yours, not the model's |
| **Attack your own framing** | in a **fresh session**, your vision or spec → what's hand-wavy or unfalsifiable | you patch what it finds |

The pattern under all five: AI drafts, *you* validate. Fluent output is not correct output.

##### Block 7 — When to pull in a real PM/BA

> ⚠️ **Covering the role with AI has a boundary.** Escalate to a specialist when any of the conditions below holds — the cost of not escalating is a confident spec for the wrong thing, built fast and at scale.

- an **irreversible, high-impact decision** is in play — pricing, the data model, a compliance commitment (a 1-way door; AI informs, a human owns it);
- **more than one stakeholder group is in active conflict** and the call is political, not analytical;
- the spec is for a **regulated domain** where the traceability chain *is* the audit evidence;
- you **can't tell whether an inherited goal is the right problem** to solve;
- the **four SVPG risks can't all be answered** from the brief in front of you;
- the **AI feature's safety or refusal contract is non-trivial** — it can cause harm, leak data, or must refuse whole categories of request.

#### Anti-Patterns

**Spec-level (the PROD/BA's own work):**

- Polished prose with no falsifiable acceptance criteria — it passes a read-through but every engineer interprets it differently, so the build diverges and the rework lands in QA.
- ACs like "the output should be accurate" — an [LLM-as-judge](../000-glossary.md#llm-as-judge) can't evaluate them, so "done" is never defined and the feature ships on a vibe.
- Treating AI-generated stories as finished without grounding in real user signal — you scale plausible-but-wrong requirements faster than anyone can catch them.
- "Throw the spec over the wall" — no traceability back to the opportunity brief, no eval criteria forward to QA, so nobody can tell whether what shipped was what was asked for.
- Hidden assumptions baked into prompts but not in the spec — the agent acts on context no human reviewed; lose the prompt and the behaviour is unreproducible. Done right: every assumption the prompt relies on appears as a spec line.
- Specifying *how* (implementation) instead of *what* (behaviour) — strips downstream of design space and locks in a solution before Architecture has weighed in.
- Skipping Decision Memory because "we'll remember why we made that call" — three months on no one does, and the team relitigates the decision or silently reverses it.

**Cross-role (visible to other teams):**

- **Feature factory** — PM sends a feature list, not a problem statement. Design and Eng solve the wrong problem faster.
- **Discovery theatre** — interviews happen, but the output is a feature list anyway.
- **PM as proxy** — PM "represents" users without talking to them in months.
- **Scope creep via AI** — PM generates 50 stories with AI and adds them all; engineering load explodes, nothing ships.
- **Trio by name only** — three people exist but never meet until sprint planning.
- **Sales drives the roadmap** — the roadmap becomes a collection of deals, not a product strategy.

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- Name the four SVPG risks every spec must clear before delivery starts.
- Tell a falsifiable acceptance criterion from an aspirational one.
- Direct AI to draft a PROD/BA artefact, then validate the draft rather than ship it.
- Name when to pull in a real PM/BA instead of covering the role solo.

![Wide Theory recap — the spec is the contract between humans and agents (a bad spec produces fast garbage at scale), plus the seven key messages: discovery transforms inherited context, vision sits above the spec, the spec is the human–agent contract, every spec clears the four SVPG risks, the work continues past the spec, AI drafts and you validate, and covering the role has a boundary](diagrams/wide-recap.svg)
