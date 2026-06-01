# Stage 2 — Product Management / BA
## AI-Native Product Discovery, Validation, and Spec

**Prerequisites:** 0.1 Introduction and Onboarding completed (tooling verified, running case committed to sandbox repo); 0.2 AI-Native SDLC Fundamentals completed.

**Total learner time:** ~15h actual (~60 min Wide Theory + ~420 min Deep Theory + ~120 min Wide Kata + ~300 min Deep Kata)
> Time budget note: Deep Theory exceeds the original 180 min cap. Intermediate layer (I.1–I.13) is mandatory (~180 min). Advanced (A.1–A.10) and Expert (E.1–E.7) are selective — complete the layer that matches your current maturity level. A learner doing Intermediate only hits ~9h total, within the 40h bootcamp budget.

**Carry-forward chain (bootcamp):** Consulting/SME carry-forward → **[PM/BA]** → Discovery Pack → Design
**Real-world note:** In live projects the PM's primary context source is client stakeholders, sponsors, and management directly — not a packaged brief. In this bootcamp, the Consulting/SME carry-forward represents that brief. Treat it as a starting point to validate, not a final answer.

---

# MODULE OUTLINE

## THEORY WIDE (~60 min) — for everyone
1. What a PM actually does (and doesn't do)
2. Where PM/BA sits in the SDLC value stream (PM receives from client stakeholders/sponsors — not a packaged brief)
3. How PM work changes at L3 vs. L1/L2
4. PM interfaces — what to send, what to expect back
5. Four risks every PM must address (SVPG: value, usability, feasibility, viability)
6. Key principles (outcome over output, discovery before delivery)
7. Anti-patterns visible to other roles
8. PM and BA — same stage, different ownership (4 project configs; BA expanded roles: Feature Owner, PO, Data Analyst)
9. Product Trio — PM + Designer + Engineer, and where BA fits (4 trio configurations)
10. PM + SMEs (domain validation vs. user research — why they're different)
11. PM + Commercial stakeholders (marketing, sales, pre-sales — two-way interface, PM's role in pre-sales/solution shaping)
12. Stakeholder mapping — power/interest map, hidden stakeholders, AI-assisted mapping

## THEORY DEEP (~420 min total) — for PM/BA specialists
> Intermediate (I.1–I.13) is mandatory (~180 min). Advanced (A.1–A.10) and Expert (E.1–E.7) are selective by maturity level. Doing Intermediate only keeps total module time ~9h, within the 40h bootcamp budget.

### Intermediate — AI-Accelerated Discovery and Core PM Practice
- I.1 Your discovery stack at L3 (chat + coding + research tools)
- I.2 PM/BA collaboration in L3 (ownership split per phase, the join point, solo coverage with AI)
- I.3 AI-assisted interview synthesis (prompt template)
- I.4 AI-powered competitive/market research (review mining prompt)
- I.5 AI-assisted PRD writing (PRD vs spec terminology, BMAD agentic workflow, co-writing process, what AI can't do)
- I.6 Setting up your weekly AI discovery rhythm
- I.7 PM + Designer collaboration in practice (co-discovery model, handoff checklist, challenge model)
- I.8 Goal-based planning and OKRs (goal hierarchy, OKR structure, common failure modes)
- I.9 Prioritization frameworks (RICE, ICE, Kano, MoSCoW, Opportunity Scoring — when to use which)
- I.10 Decision making and Decision Memory (decision types matrix, 2-way/1-way door test, pre-mortem, living decision log)
- I.11 Vision creation — exercise (before/after map, 3 drafts, 4-question filter, vision hierarchy)
- I.12 PM data literacy (AARRR funnel, North Star + input metrics, retention curves, A/B results; AI-assisted SQL; PLG connection)
- I.13 UX literacy for PMs (reading user flows; Nielsen's 10 heuristics; HEART metrics; usability acceptance criteria)

### Advanced — Validation, Strategy, and Delivery
- A.1 What synthetic research is — and what it isn't
- A.2 Synthetic user panels (how to build, when to use, prompt template)
- A.3 Assumption mapping + AI stress testing (extraction + prioritization prompt)
- A.4 Rapid prototyping with AI coding tools (PM builds functional prototype in hours)
- A.5 The 3-stage validation loop (synthetic → prototype → live experiment; Build-Measure-Learn framing; MVP definition corrected)
- A.6 Outcome roadmapping (outcome vs. feature roadmaps, horizon planning, anti-patterns)
- A.7 Product strategy (strategic bets, differentiation, what you will NOT do, falsifiability)
- A.8 GTM and launch — the PM's role (pre-launch, launch, post-launch, AI-assisted positioning)
- A.8a PLG — Product-Led Growth (four motions, PLG metrics stack, aha moment discovery, PLG in enterprise context)
- A.9 Tech debt management (visibility, capacity reservation, business case, Decision Memory)
- A.10 Ship to Learn — validating without a team (build-to-validate loop, indie founder pattern, enterprise adaptation, limits)

### Expert — Building a PM AI Factory
- E.1 Discovery as a system, not an event (continuous discovery infrastructure)
- E.2 Context architecture for AI-native PMs (the context pack)
- E.3 Designing a discovery agent (automated opportunity signals)
- E.4 PM as system architect (designing the artifact chain + feedback loops)
- E.5 Context engineering and Team AI Operating System (shared team repo vs. personal PM workspace, repo structure, context hygiene)
- E.6 Killing features (kill criteria, kill analysis, migration path, Decision Memory)
- E.7 AI-native requirements — spec patterns for probabilistic systems (behavior over output, eval rubrics, non-determinism, evaluator loops)

## PRACTICE

### Wide Kata (~120 min) — for non-PMs/BAs
- Write a Problem Brief for the PM (for the running case)
- Review a sample Discovery Pack from your role's perspective
- Produce: PM Collaboration Contract (what you send, what you expect, red flags)

### Deep Kata (~300 min) — for PM/BA specialists
- Phase 1: Problem Framing (45 min) — structured problem statement with AI assist
- Phase 2: Synthetic Research (60 min) — user panel + assumption stress test
- Phase 3: Opportunity Map (30 min) — prioritized opportunities with evidence
- Phase 4: Solution Hypothesis + Prototype (75 min) — AI-built functional prototype
- Phase 5: Discovery Pack Assembly (90 min) — the carry-forward artifact

## CARRY-FORWARD
Discovery Pack → consumed by Stage 3 (Design)
Contains: Problem Statement + Research Synthesis + Opportunity + Hypothesis + Metrics + Design Constraints + Prototype link
Format: markdown, committed to sandbox repo, same running case as onboarding.md

## ASSESSMENT
- 6 knowledge-check questions (four risks, synthetic research limits, trio model, opportunity maps, validation loop, context packs)
- 3 self-reflection questions (current practice gaps, unvalidated assumptions, where AI output felt off)

---

# 1 — THEORY

---

## BLOCK 1.1 — Theory: Wide
**For cross-functional audience (non-PMs and non-BAs)**
**Goal:** Know what PMs and BAs do in L3 AI delivery, how they split work, how to collaborate with them, and what breaks when you don't.
**Time:** ~45 min

---

### 1.1.1 What a PM Actually Does (and Doesn't Do)

A PM owns one question: **are we building the right thing?**

Not how fast. Not how. Not with what tech. Whether the thing being built is worth building at all — for the user, and for the business.

In an AI-native team, that question doesn't get easier. It gets faster to answer — and easier to answer wrong.

**The PM's core job in L3 AI delivery:**
- Define and frame the problem (from the consulting/SME carry-forward)
- Run discovery: understand users, validate the opportunity, test solution hypotheses
- Write the spec: translate validated discovery into something Design and Engineering can act on
- Own the metrics: define what "working" looks like, and measure it
- Carry forward a validated opportunity to Design — not assumptions, not feature lists

**What a PM does NOT do in L3:**
- Write code (they may prototype — see Deep section)
- Design UI/UX (they provide the problem, Design provides the solution shape)
- Manage engineers' tasks (that's Delivery Management)
- "Gather requirements" (that's a factory PM pattern — L3 PMs run discovery, not intake)

---

### 1.1.2 Where the PM Sits in the AI SDLC Value Stream

```
Client / Sponsor / Management
        ↓
   Business brief
   (goals, constraints, budget, politics)
        ↓
  [Consulting/SME stage]          ← packages client context into a structured brief
        ↓
      [PM/BA]  ←── PM also works directly with client stakeholders — the brief is a starting point, not the truth
        ↓
     Design → Architecture → Engineering → Quality
```

**What PM receives:**

In real projects, the PM's primary source of context is **client stakeholders, sponsors, and management** — not a packaged brief from a consulting team. The PM works the room: business owner meetings, sponsor calls, sales handoff notes, previous project post-mortems.

In this bootcamp, the consulting/SME stage produces a structured business brief that the PM receives. Treat it as a starting point, not a final answer. The PM's first job is always to go back to the source and validate what's in that brief.

| Source | What PM extracts |
|---|---|
| Client business owner | Strategic goals, political constraints, definition of success |
| Project sponsor | Budget authority, escalation path, non-negotiables |
| End users | Actual problems, workarounds, behavioral context |
| IT / technical stakeholders | Existing systems, integration constraints, compliance |
| Sales / pre-sales | What was promised, what the client actually asked for vs. what they said |
| Consulting team brief | Synthesized context — validate every assumption before accepting it |

**What PM produces (handed to Design):**
- Validated opportunity with evidence
- User research synthesis
- Solution hypothesis
- Success metrics
- Design constraints and open questions

**The PM is the bridge between business problem and product solution.** Everything upstream is "what the business needs." Everything downstream is "how to build it." The PM's job is to translate one into the other — with evidence, not with a brief taken at face value.

---

### 1.1.3 How PM Work Changes in L3 (AI-Native)

| Dimension | L1/L2 (Traditional) | L3 (AI-Native) |
|---|---|---|
| Research | Monthly user interviews, quarterly surveys | Continuous — weekly synthetic + monthly real |
| Synthesis | Manual notes → Confluence doc (days) | AI synthesis in hours, PM validates |
| Validation | Run a test → wait 2 weeks for data | Synthetic pre-validation → real test only when hypothesis survives |
| Prototyping | Designer mockup → dev spike (weeks) | PM builds functional prototype with AI coding tools (hours) |
| Spec writing | PM writes PRD over 3 days | PM co-writes with AI, iterates in real-time with team |
| Discovery cadence | Event-based (when project starts) | Continuous — opportunity signals never stop |

**What AI accelerates:** synthesis, research, prototyping, spec drafting, pattern recognition across large data sets.

**What AI cannot replace:** real human interviews (to catch what you didn't know to ask), viability judgment (business trade-offs require human context), ethical decisions, stakeholder politics.

A PM who uses AI only for spec-writing is operating at L2. A PM who runs a discovery cycle in a week using AI research, synthetic validation, and a functional prototype is operating at L3.

---

### 1.1.4 PM Interfaces — What to Send, What to Receive

**What you should send to a PM:**

| From your role | What the PM needs from you |
|---|---|
| Consulting/SME | Problem brief: business context, stakeholder map, success criteria, constraints |
| Engineering | Feasibility signals: what's hard, what's impossible, what's already built |
| Architecture | Technical constraints and non-negotiables before discovery goes deep |
| Design | Usability signals from prior research; existing patterns to reuse or break |
| Data | Existing behavioral data; analytics access; what's measurable |
| Quality | Definition of "done" signal: how will we know the spec is testable? |

**What you should expect back from a PM:**

- A **Problem Statement** (crisp, evidence-backed, user-centered)
- A **Research Synthesis** (user segments, JTBD, key pain points — not a 40-page doc)
- A **Solution Hypothesis** (the bet being made, with rationale)
- **Success Metrics** (how we'll know if we're right)
- A **Handoff Brief** appropriate for your role (Design gets UX context; Arch gets constraints; Eng gets acceptance criteria)

**If a PM hands you a feature list instead of a problem statement — ask why.** That's a sign discovery wasn't done.

---

### 1.1.5 Four Risks Every PM Must Address (SVPG Framework)

Before any solution goes to Design or Engineering, a PM must answer four questions:

1. **Value risk** — Will users actually want this? (Is the problem real and worth solving?)
2. **Usability risk** — Can users figure out how to use the solution? (Will they discover and adopt it?)
3. **Feasibility risk** — Can we build this with our current team and tech? (Are there blockers?)
4. **Viability risk** — Does this work for the business? (Revenue, compliance, support, cost structure)

In L3, AI accelerates the speed of addressing all four. But the PM still has to answer them — AI just helps gather and process evidence faster.

**Anti-pattern:** Shipping a spec that hasn't addressed all four risks. The most common failure is skipping viability ("legal will figure it out") or feasibility ("engineering will say if it's too hard").

---

### 1.1.6 Key Principles — What L3 PMs Live By

1. **Outcome over output.** A shipped feature that no one uses is a failure, not a success.
2. **Discovery before delivery.** If you're speccing a solution before you've validated the problem, you're running a feature factory.
3. **Assumptions are debts.** Every assumption in a spec that isn't validated is a risk that compounds downstream.
4. **Synthetic first, real when it matters.** Use AI to filter 10 hypotheses to 2, then test the 2 with real users.
5. **The spec is not the end of discovery.** Discovery continues into delivery — PMs don't disappear after the PRD.
6. **Context is a competitive advantage.** The PM with the best context — user, market, technical — makes better decisions. AI amplifies context quality.

---

### 1.1.7 Anti-Patterns Visible to Other Roles

| Anti-pattern | What you see | Why it breaks the pipeline |
|---|---|---|
| Feature factory mode | PM sends a feature list, not a problem statement | Design and Eng solve the wrong problem faster |
| Discovery theater | Interviews happened, but output is a feature list anyway | Discovery didn't change anything — it was a checkbox |
| Spec freeze | PRD written once, never updated as team learns | Engineering builds against stale assumptions |
| Synthetic overreliance | All research is AI-generated, no real users ever spoke | Synthetic research confirms biases, doesn't challenge them |
| Missing metrics | No definition of success in the spec | Team can't declare done; PM can't demonstrate value |
| PM as proxy | PM "represents" users without talking to them in months | Decisions based on assumptions, not evidence |
| Scope creep via AI | PM generates 50 user stories with AI and adds them all | Engineering load explodes; nothing ships |

---

### 1.1.8 PM and BA: Same Stage, Different Ownership

This module covers both roles because they often share a stage — and because real projects are never clean.

Some projects have a PM. Some have a BA. Some have both. Some have neither and expect one role to absorb the other. Understanding where the boundary sits — and what happens when it's missing — is part of L3 fluency for every role on the team.

---

**The core distinction:**

| Question | Who owns it |
|---|---|
| Are we solving the right problem? | PM |
| Is this the right opportunity for the business? | PM |
| What does success look like at the product level? | PM |
| What exactly does the system need to do? | BA |
| Are the requirements complete, consistent, traceable? | BA |
| What are the edge cases and business rules? | BA |
| What process changes does this create? | BA |
| Are all stakeholder needs represented in the spec? | BA |

**Simplified:** PM owns the "why" and "what to build." BA owns the "what exactly" and "complete enough to build."

Both are required for a spec to be production-ready. PM without BA ships underspecified work. BA without PM specifies the wrong thing in detail.

---

**Four project configurations — and what they mean for you:**

**Config 1: PM only (no BA)**
Common in: product companies, startups, early-stage digital products.
The PM runs discovery AND writes detailed specs. AI makes this more feasible at L3 — synthesis, story generation, and edge case extraction compress significantly with AI assistance.
Risk: spec completeness suffers. PMs tend to under-specify edge cases and business rules.
Mitigation: PM uses AI to generate edge cases and challenge spec completeness before handing off.

**Config 2: BA only (no PM)**
Common in: IT delivery/consulting projects, enterprise system implementations, client-driven engagements.
The BA translates client requirements into specs. Discovery (is this the right problem?) may not happen at all.
Risk: team builds exactly what the client asked for, not what the client needs.
Mitigation: BA explicitly raises the "is this the right problem?" question with the client/sponsor. If no one owns it, the BA should surface it — even without formal PM authority.

**Config 3: PM + BA (both present)**
Common in: large enterprise product teams, complex multi-stakeholder programs.
The PM runs discovery and owns the opportunity + metrics. The BA owns detailed requirements, process mapping, and spec completeness.
Coordination risk: if PM and BA don't share a working model, they produce conflicting artifacts and slow down delivery.
The split that works: PM owns the Discovery Pack (carry-forward from this stage); BA owns the detailed spec that Engineering builds from.

**Config 4: Neither PM nor BA**
Common in: dev-led projects, consulting engagements where "PM" isn't a named role.
Someone is doing PM/BA work informally — usually a tech lead, delivery manager, or senior consultant.
Risk: no one owns the "right problem" question and no one owns spec completeness. Assumptions compound.
Mitigation: explicitly assign the PM and BA responsibilities to named people, even if they're not PM/BA by title.

---

**How AI changes the PM/BA split at L3:**

The traditional argument for having both roles is capacity: one person can't do discovery AND detailed spec work in parallel. AI compresses both activities significantly:
- Discovery synthesis: hours instead of days
- PRD generation: hours instead of days
- Edge case extraction: minutes instead of hours
- Process mapping: AI can scaffold from a conversation

This means a strong L3 PM can cover BA-level spec work on smaller products without a separate BA. And a strong L3 BA can surface "is this the right problem?" questions using AI-assisted opportunity mapping, even without a PM.

Neither is ideal — but at L3, it's operationally feasible in a way it wasn't at L1/L2.

---

**PM/BA anti-patterns (visible to other roles):**

| Anti-pattern | What you see | Why it breaks |
|---|---|---|
| PM/BA gap | PM produces Discovery Pack; BA produces a spec; they never sync | Spec doesn't match the opportunity; Design gets conflicting signals |
| BA without discovery | BA writes detailed stories for a problem no one validated | Detailed spec for the wrong thing |
| PM without completeness | PM hands Design a 1-page "spec" missing edge cases and business rules | Design and Eng constantly back-fill; delivery slows |
| Duplicated work | PM and BA both write requirements independently | Two conflicting sources of truth; Eng picks the wrong one |
| Ownership vacuum | Neither PM nor BA owns the carry-forward artifact | Discovery Pack either doesn't exist or has two versions |

**For every other role:** If you don't know who owns the Discovery Pack on your project — ask. If no one can name a person, that's a signal to raise with the Delivery Manager.

---

**BA's expanded roles — beyond requirements**

In enterprise and consulting contexts the BA frequently takes on one or more roles beyond classic requirements work. These are not scope creep — they are recognized patterns with real delivery accountability.

**BA as Feature Owner**
When a product is large enough to be split across feature areas, the BA can own a specific feature area end-to-end: requirements, acceptance criteria, traceability, and sign-off. The PM owns product-level direction; the BA owns everything within the feature boundary.
- Works best when: the product has clearly separable features with distinct user populations or business processes
- BA's accountability: the feature ships complete, correct, and traceable back to the original opportunity

**BA as Product Owner (Scrum)**
In Scrum, the Product Owner owns the backlog — prioritizes it, refines it, accepts work. In many EPAM engagements there is no embedded PM from the client side. The BA fills this role.
- Works best when: there is a clear client business context, the BA has access to client stakeholders, and the engagement is delivery-focused rather than strategy-focused
- Risk: BA-as-PO can drift into pure delivery management without maintaining the "is this the right thing to build?" question. Must actively surface discovery even when no one asks for it.
- The L3 difference: BA-as-PO uses AI to maintain continuous backlog refinement, synthetic validation of new requests, and automated assumption checking — not just manual story-writing

**BA as Data Analyst**
BAs with analytical skills increasingly own the data side of product decisions: defining metrics, analysing usage, building lightweight dashboards, interpreting experiment results.
- Works best when: there is no dedicated analyst, the BA has SQL/data tooling access, and the data questions are product-focused (adoption, engagement, drop-off) rather than infrastructure-focused
- The L3 difference: AI dramatically lowers the bar for BA data work — SQL generation, chart interpretation, cohort analysis, and NPS synthesis can all be AI-assisted. A BA who couldn't write SQL at L1 can produce meaningful analysis at L3 with Claude and basic data access.

**The important constraint:** taking on an expanded role does not mean abandoning core BA work. A BA who becomes the PO but stops maintaining traceability and spec completeness creates delivery risk. Expanded roles add to the BA's accountability — they don't replace it.

---

### 1.1.9 The Product Trio — PM, Designer, and Engineer

The Product Trio is the smallest unit of empowered product work. Three roles — PM, Designer, Engineer — own discovery and delivery together. Not sequentially. Together.

This is not a RACI. It's an operating model.

| Role | Contribution to discovery |
|---|---|
| PM | Problem framing, opportunity prioritization, business viability judgment |
| Designer | Solution shape, usability validation, design research, prototyping |
| Engineer | Feasibility assessment, technical constraints, implementation options, effort estimation |

**Why all three matter in discovery (not just delivery):**

The classic failure mode is waterfall in disguise: PM discovers → hands to Designer → Designer designs → hands to Engineer → Engineer builds. The problem is that Engineer and Designer constraints that would have changed the PM's hypothesis only surface at the end — when the cost to change is highest.

In L3, the trio collaborates from the problem statement forward. The Engineer says "that's technically infeasible" in week one, not week six. The Designer says "users won't find that flow" before the spec is locked. The PM adjusts the hypothesis while it's still cheap.

**What good trio collaboration looks like at L3:**

- Weekly discovery check-in: 30 min — PM shares opportunity updates, Designer shares usability signals, Engineer shares feasibility findings
- Shared assumption log: all three contribute risks; all three review before committing to delivery
- Co-designed prototype: PM defines the flow to test; Designer shapes it; Engineer validates it's buildable before putting it in front of users
- Joint spec review: before hand-off, all three read the spec and sign off on their domain (PM: right problem; Designer: usable; Engineer: buildable)

**PM's job in the trio:**
- Set the direction (problem + hypothesis + metrics)
- Protect the trio from stakeholder pressure to skip discovery
- Synthesize inputs from Designer and Engineer back into the opportunity map
- Make the call when the trio disagrees — with reasoning, not authority

**Anti-patterns in trio dynamics:**

| Anti-pattern | What happens |
|---|---|
| PM as gatekeeper | PM runs discovery alone, presents conclusions to Designer and Engineer — they execute, don't contribute |
| Designer excluded from discovery | Designer first sees the problem when the spec lands — usability risks surface too late |
| Engineer consulted only for estimates | Engineer never inputs on feasibility during discovery — spec contains unbuildable assumptions |
| Trio by name only | Three people exist but never actually meet until sprint planning — no shared context |

**In AI-native delivery:** The trio can collaborate asynchronously more than at L1/L2. PM publishes a discovery update; Designer and Engineer read it and add comments via Claude or a shared doc before the sync. The sync is a decision meeting, not a status update.

**Where BA fits in the trio:**

The classic trio is PM + Designer + Engineer. In enterprise delivery the BA frequently joins or replaces the PM seat depending on project configuration:

| Trio configuration | When it applies |
|---|---|
| PM + Designer + Engineer | Product company or engagement with embedded client PM |
| BA + Designer + Engineer | Consulting delivery where BA acts as PO; no PM on the team |
| PM + BA + Designer + Engineer | Complex program; PM owns strategy, BA owns feature detail — both participate in discovery |
| BA (Feature Owner) + Designer + Engineer | Large product split by feature area; BA owns one area end-to-end |

When the BA is in the PM seat of the trio, they carry the same discovery responsibilities: they must bring the problem, not just the spec. They must protect the trio from building the wrong thing, not just from building it incompletely.

When both PM and BA are in the trio, agree explicitly on who makes the call when the trio disagrees. Ambiguous authority in a four-person trio creates slower decisions, not better ones.

---

### 1.1.10 PM Collaboration with Subject Matter Experts

Subject Matter Experts (SMEs) are not users. They are domain specialists — the people who know how the problem space works deeply: clinical specialists, financial analysts, legal experts, logistics operators, data scientists.

The PM needs SMEs to calibrate their understanding of the problem domain. The SME needs the PM to translate domain knowledge into product decisions.

**What PMs typically need from SMEs:**
- Domain constraints the PM doesn't know (regulations, professional norms, workflow dependencies)
- Validation of the problem framing ("Is this actually how practitioners experience this?")
- Edge cases that don't surface in user interviews ("You'll have a problem when X is in state Y")
- Evaluation of solution hypotheses ("Would a real practitioner actually trust this output?")

**What SMEs need from PMs:**
- A clear question — not "tell me everything about your domain" but "I'm trying to understand X, does this framing match your experience?"
- Their constraints respected in the spec (no solutions that violate professional norms)
- Feedback when their domain knowledge was used and how it shaped the product

**Practical PM/SME working pattern:**
1. PM prepares a structured SME brief before the session (problem framing + specific questions)
2. SME interview runs like a user interview — goal: understand constraints and validate assumptions, not gather requirements
3. PM synthesizes SME input into the assumption log and adjusts the hypothesis
4. SME reviews relevant spec sections for domain accuracy before the spec is locked
5. SME is credited in the Discovery Pack as a validation source

**AI-assisted SME collaboration:**
- Feed SME interview transcript to Claude: "Extract domain constraints, edge cases, and assumption challenges from this transcript. Flag anything that contradicts our current hypothesis."
- Before the session: "I'm going to interview an SME about [domain]. Here's my current hypothesis. What questions should I ask to stress-test it?"
- After the session: "Here's what we learned from the SME. Does this change our opportunity map? What should we update in the spec?"

**Anti-patterns:**

| Anti-pattern | Consequence |
|---|---|
| SME as requirements source | PM outsources discovery to the SME — produces a technically accurate spec for the wrong user problem |
| SME never sees the spec | Domain violations discovered in QA or after launch |
| PM ignores SME input | Solution fails in professional context — practitioners don't trust it or can't use it legally |
| SME replaces user research | SME knows the domain; users know their lived experience — these are different things |

---

### 1.1.11 PM + Commercial Stakeholders — Marketing, Sales, Pre-Sales

The PM does not exist in a delivery bubble. Commercial teams — marketing, sales, pre-sales — interact with the product and the market every day. They generate some of the richest product signals available. And they need inputs from the PM to do their jobs.

**What each commercial stakeholder needs from the PM:**

| Role | What they need |
|---|---|
| Marketing | Value proposition, target segment, differentiation vs. competitors, launch timing, messaging pillars |
| Sales | Deal-blocking gaps ("customers won't buy because X is missing"), objection handling, roadmap visibility (within reason), use case clarity |
| Pre-sales / Consultants | What's configurable vs. custom, technical fit constraints, demo-ready features, what not to promise |

**What the PM needs from each:**

| Role | What PM extracts |
|---|---|
| Marketing | Market positioning signals, campaign performance, ICP refinement from campaigns |
| Sales | Win/loss patterns, deal blockers, feature requests with revenue context ("we lose 3 deals/month because of X") |
| Pre-sales / Consultants | Gap analysis from real customer conversations, edge cases from implementation, what clients actually use vs. what they asked for |

**PM's role in commercial activities — not just delivery:**

In EPAM's consulting context, PMs frequently participate in:
- **Pre-sales:** Reviewing solution designs for product fit, advising on scope, flagging unrealistic commitments. The PM's job is to protect delivery from promises that can't be kept.
- **Solution shaping:** Working with pre-sales consultants to define what the engagement will actually build — before the contract is signed.
- **Client discovery workshops:** Running structured discovery with the client to validate the problem before the project starts.
- **Demos and reviews:** Providing product context during client reviews, explaining tradeoffs, managing expectation gaps.

**The PM boundary in commercial conversations:**
- What PM can commit to: what the current product does, what's on the validated roadmap
- What PM cannot commit to without team input: custom features, timelines, architecture changes
- Red flag: sales promises a feature in a demo before PM has seen the request — this creates a spec-by-demo problem that forces bad decisions downstream

**AI-assisted commercial collaboration:**
- Sales call synthesis: feed call transcripts to Claude — "Extract product gaps, feature requests, and deal blockers from these sales calls. Group by frequency and revenue impact."
- Win/loss analysis: "Here are 10 win/loss notes from sales. What product patterns emerge? What's the top reason we lose deals?"
- Positioning check: "Here's our current value proposition. Here's what our sales team actually says in calls. Where are the gaps?"
- Pre-sales brief: "Given this client's industry and stated problems, what are the likely product fit gaps we should proactively address before the demo?"

**Anti-patterns:**

| Anti-pattern | Consequence |
|---|---|
| PM isolated from commercial teams | Roadmap built on internal assumptions, not market signals; sales can't articulate product value |
| Sales drives roadmap directly | Feature factory — roadmap becomes a collection of individual deals, not a product strategy |
| Pre-sales over-promises | Delivery inherits impossible commitments; PM forced to spec features on a sales timeline |
| PM never in a customer conversation | PM loses touch with real market context; discovery becomes synthetic-only |

---

### 1.1.12 Stakeholder Mapping — Understanding Who Has What

Before a PM can discover the right problem, they need to understand the human system around the product. Stakeholder mapping is not a one-time kick-off activity — it's an ongoing part of how a PM maintains context.

**The stakeholder types a PM must always map:**

| Stakeholder | What they control | What PM needs from them | Risk if ignored |
|---|---|---|---|
| Business sponsor / exec | Budget, priority, project survival | Strategic goals, success criteria, political constraints | Scope changes late, funding pulled |
| Client business owner | Domain authority, user access | Problem validation, internal process context | Building the wrong solution |
| End users | Adoption | Behavioral context, real pain points, workarounds | Solution that no one uses |
| IT / architecture owner | Technical access, integration approval | Constraints, existing systems, compliance requirements | Spec that can't be built |
| Legal / compliance | Risk approval | Regulatory constraints, data handling rules | Feature blocked post-build |
| Procurement / finance | Contract and vendor approval | Budget cycles, procurement rules | Dependencies missed |
| Internal champions | Influence within client org | Who will advocate for the product internally | No internal adoption engine |

**The power/interest map:**

Plot all stakeholders on two axes: how much power they have (to approve, block, or change direction) and how much interest they have in the outcome.

```
High power, high interest  → Manage closely. These are your primary partners.
High power, low interest   → Keep satisfied. One surprise can kill the project.
Low power, high interest   → Keep informed. They become champions or detractors.
Low power, low interest    → Monitor only. Don't spend PM time here.
```

The most dangerous stakeholder is **high power, low interest** — they don't show up to meetings, then veto the outcome at the last review.

**The hidden stakeholders PMs most often miss:**

- **Legal / compliance** — not invited to discovery, but owns the "no" on data handling, AI outputs, user consent
- **Customer success / support** — deals with user problems every day; has the richest behavioral signal; almost never consulted in discovery
- **Finance** — pricing and packaging decisions always have finance implications that emerge at the worst moment
- **Future users who don't exist yet** — the segment you're trying to acquire, not just the one you already have

**AI-assisted stakeholder mapping:**
```
Here is the project context: [paste brief]
Help me build a stakeholder map:
1. List likely stakeholder roles for this type of project
2. For each: suggest their probable interest, power level, and primary concern
3. Identify which stakeholders are most commonly overlooked in this type of engagement
4. Suggest the 3 most important stakeholder conversations to have in week 1
```

**Anti-patterns:**

| Anti-pattern | Consequence |
|---|---|
| Stakeholder map done once at kick-off, never updated | Stakeholder landscape shifts; PM operating on outdated map |
| Only talking to the project sponsor | Missing user reality and hidden veto holders |
| Treating all stakeholders equally | Wasted PM time on low-power/low-interest stakeholders |
| No champion inside the client org | Product delivered with no internal advocate; adoption fails |

---

## BLOCK 1.2 — Theory: Deep
**For PM and BA specialists**
**Goal:** Enable real AI usage in PM discovery, validation, and spec work as part of L3 delivery.
**Time:** ~180 min
**Structure:** Intermediate (60 min) → Advanced (60 min) → Expert (60 min)

---

### INTERMEDIATE — AI-Accelerated Discovery (~60 min)

**Prerequisites:** You run discovery in some form today. You know what a PRD is. You've used ChatGPT/Claude at least for writing.

---

#### I.1 Your Discovery Stack in L3

At L3, the PM has three types of AI tools in play:

| Tool type | Purpose | Examples |
|---|---|---|
| Chat assistant | Synthesis, brainstorming, drafting, questioning assumptions | Claude, ChatGPT, Gemini |
| AI coding assistant | Building functional prototypes fast | Claude Code, Cursor, Copilot |
| Research/data tools | Processing large datasets, transcripts, reviews | Perplexity, NotebookLM, custom Claude pipelines |

You don't need all three on day one. Start with a chat assistant for synthesis. Add the others as your workflow matures.

**Principle: AI is not a replacement for thinking. It's a multiplier for your context.** The quality of AI output in PM work is directly proportional to the quality of context you give it. A vague prompt produces vague research. A structured problem brief produces useful analysis.

---

#### I.2 PM/BA Collaboration in L3 — Who Does What and When

When both roles are on the same project, the biggest risk isn't duplication — it's a gap. PM hands off a Discovery Pack; BA starts writing stories; they never explicitly agree on where one's work ends and the other's begins.

In L3, AI makes it possible to close that gap asynchronously. Here's the working model.

**Ownership split across the stage 2 pipeline:**

| Phase | PM owns | BA owns | Shared |
|---|---|---|---|
| Problem framing | Problem Statement, opportunity framing | Process context, stakeholder constraints | Research inputs, interviews |
| Discovery | Opportunity map, solution hypothesis | Requirements elicitation, process mapping | User interviews, assumption log |
| Validation | Prototype, synthetic research | Acceptance criteria definition | Edge case identification |
| Spec | PRD (problem, hypothesis, metrics) | User stories, business rules, edge cases | Open questions, scope decisions |
| Carry-forward | Discovery Pack structure | Detailed spec appendix | Handoff brief for Design |

**The join point:** PM's Discovery Pack feeds into BA's detailed spec. The BA takes the Solution Hypothesis and Success Metrics from the PM and expands them into complete, testable requirements. If this handoff is sloppy, the spec drifts from the validated opportunity.

**In practice — the L3 PM/BA working loop:**

```
PM frames the problem and runs discovery
    ↓
PM produces Discovery Pack (hypothesis + metrics + constraints)
    ↓
BA reviews Discovery Pack — flags missing process context,
stakeholder gaps, compliance constraints
    ↓
PM updates Discovery Pack
    ↓
BA expands into detailed spec (stories, rules, edge cases)
    ↓
PM reviews spec — validates it still matches the hypothesis
    ↓
Joint handoff to Design
```

This loop ideally runs in 1-2 weeks at L3, not 1-2 months at L1/L2. AI compresses the drafting phases. The review loops are where human judgment is irreplaceable.

**AI-assisted PM/BA collaboration:**

- **Async spec review:** BA writes stories; PM feeds them to Claude with the Discovery Pack and asks: "Do these stories implement the solution hypothesis? What's missing or misaligned?"
- **Edge case extraction:** PM writes the core flow; BA feeds it to Claude: "For a [user segment] in [context], what edge cases and business rule variations does this flow need to handle?"
- **Conflict detection:** When PM and BA have written separate documents, feed both to Claude: "Identify contradictions, scope conflicts, or unstated assumptions between these two documents."
- **Handoff validation:** Before handing to Design, feed the Discovery Pack + detailed spec to Claude: "Does this spec fully implement the solution hypothesis? Does Design have everything they need to start without asking questions?"

**When only one role is present:**

*PM without BA:*
- After writing the PRD/Discovery Pack, run this prompt: "Act as a senior BA reviewing this spec. What edge cases are missing? What business rules are underspecified? What would cause an engineer to ask a question before they can build this?"
- Iterate until the spec holds up to that challenge

*BA without PM:*
- Before writing requirements, run this prompt: "I have a requirements brief. Before I spec the details, challenge me: Is this the right problem? Who validated that users actually have this problem? What's the expected business outcome? What's the riskiest assumption in this brief?"
- If no one has answered those questions, surface them explicitly — don't silently spec an unvalidated problem

**When BA is in an expanded role (Feature Owner, PO, or Data Analyst):**

The L3 working model shifts based on which hat the BA is wearing. These are not just title changes — they change what the BA owns in the shared context repo and what they hand off downstream.

*BA as Feature Owner:*
- Owns `/specs/[feature-name].md` in the team repo — full spec lifecycle from requirements to acceptance
- Represents that feature in trio sessions — brings the user and business context for their area
- Acceptance sign-off is the BA's call, not the PM's, within the feature boundary
- AI prompt to use before handing to Engineering: "Review this feature spec as a senior engineer. What's ambiguous? What's missing? What edge case will cause a bug in the first sprint?"

*BA as Product Owner (Scrum PO):*
- Owns the backlog and prioritization — which means owning the discovery questions, not just the refinement sessions
- Must maintain an active Assumption Log and challenge new backlog items against it
- Weekly AI-assisted backlog health check: "Here is our current backlog with priority ranking. Here are our active OKRs. Which items don't map to any OKR? Which items are based on assumptions that haven't been validated?"
- Risk to watch: BA-as-PO under sprint pressure defaults to pure intake — "writing stories for whatever comes in." That's L1 behavior in an L3 role. Continuous discovery must be protected even when delivery pressure is high.

*BA as Data Analyst:*
- Owns the metrics layer in the team repo: `/context/metrics.md` — current performance, trend analysis, experiment results
- Feeds data signals into the PM's (or their own) opportunity map
- AI-assisted analysis workflow: paste usage data + ask Claude to identify patterns, anomalies, and feature adoption gaps before drawing conclusions manually
- Important boundary: BA-as-analyst owns the analysis, PM (or BA-as-PO) owns the decision about what to do with it. Don't conflate the two.

---

#### I.3 AI-Assisted Interview Synthesis

**The problem it solves:** You've done 8 user interviews. You have 6 hours of transcripts. Synthesizing them manually takes a day and produces a deck no one reads.

**The L3 workflow:**

1. Transcribe interviews (auto-transcription: Otter, Fireflies, Zoom)
2. Structure each transcript with a consistent template (problem, current behavior, pain, desired outcome, alternatives used)
3. Feed all transcripts to Claude with a synthesis prompt
4. Get: theme clusters, JTBD statements, contradiction flags, evidence-backed insights
5. PM validates — the AI finds patterns, the PM decides what matters

**Synthesis prompt template (adapt to your context):**
```
You are analyzing [N] user interview transcripts for a PM discovery phase.
Context: [problem domain + target user segment]
For each transcript, identify:
- Primary job-to-be-done (functional + emotional)
- Key pain points with direct quotes
- Current workarounds or alternatives
- Signals of willingness to change behavior
Then synthesize across all [N] transcripts:
- Top 3 theme clusters with supporting quotes
- Contradictions or segment splits worth noting
- Assumptions the team has that the interviews support or challenge
Output format: structured markdown, 1 page max, no padding
```

**What to watch for:** AI will hallucinate quotes if transcripts are unclear. Always verify citations against the source. The synthesis is a starting point, not the final output.

---

#### I.4 AI-Powered Competitive and Market Research

**The problem it solves:** Competitive research takes days. App store reviews, Reddit threads, G2/Capterra, LinkedIn posts, competitor changelogs — there's too much signal to process manually.

**The L3 workflow:**

1. Define your research frame (competitors, time range, signal sources)
2. Use Perplexity or Claude web search to pull recent competitor activity
3. Paste competitor app store reviews into Claude with an extraction prompt
4. Get: top user complaints, requested features, NPS drivers, gaps vs. your product

**Review mining prompt template:**
```
Here are [N] user reviews for [competitor product], pulled from [source].
Context: I'm a PM evaluating the market for [problem space].
Extract:
1. Top 5 recurring pain points (with frequency estimate and representative quotes)
2. Top 3 features users praise most (and why)
3. Top 3 gaps users mention your competitor doesn't address
4. Any signals of users switching to/from this product and why
Output: structured list, no summaries of summaries, direct quotes where possible
```

**Limitation:** Public review data skews toward frustrated users. Balance with direct user interviews for a complete picture.

---

#### I.5 AI-Assisted PRD Writing

**Terminology note — Spec, PRD, and what to call it:**
"Spec," "PRD" (Product Requirements Document), and "product brief" are used interchangeably in different orgs. In this module: PRD = the PM-owned document that describes the problem, solution hypothesis, success metrics, scope, and acceptance criteria. BA-owned detailed requirements (user stories, business rules, edge cases) extend the PRD — they don't replace it. When someone says "write the spec," they usually mean the PRD. When they say "write the stories," they mean the BA layer on top.

**The problem it solves:** PRDs take too long to write and often don't get read. The format fights the content.

**The L3 workflow:** Don't start with a blank PRD. Start with a structured context dump and let AI scaffold the structure.

**PRD co-writing process:**

1. Write your Problem Statement (1 paragraph, no AI yet — this is your thinking)
2. Feed: problem statement + research synthesis + solution hypothesis + success metrics + constraints
3. Ask AI to generate a PRD skeleton with these sections:
   - Problem context (why now, why us)
   - User segments and JTBD
   - Solution hypothesis
   - Scope (in / out of scope)
   - Success metrics (primary + guardrail)
   - Open questions (assumptions still unvalidated)
   - Acceptance criteria per user story
4. PM rewrites and challenges every section — AI generates, PM owns
5. Share with Engineering/Design for feasibility/usability review before locking

**What AI cannot do:** make the viability call, resolve scope trade-offs, decide which user segment to prioritize. Those are PM decisions. AI will generate a PRD for any hypothesis you give it — including bad ones. Your job is to feed it validated hypotheses, not just any hypothesis.

**BMAD — AI-native agentic PRD workflow:**

BMAD (bmad-method) is an open-source framework that structures AI-assisted product and engineering work as a sequence of specialized agents: Business Analyst → Product Manager → Architect → Developer. Each agent has a defined system prompt, a defined input, and a defined output that feeds the next.

Applied to the PM layer specifically:
- The BA agent takes a rough brief and produces structured user stories with acceptance criteria
- The PM agent takes those stories plus discovery context and produces a full PRD
- The Architect agent takes the PRD and produces technical design decisions
- The Developer agent takes the full context and implements

**Why this matters for enterprise PMs:** BMAD demonstrates that the PM's PRD is not an isolated document — it's a node in an agentic pipeline. The quality of what you write determines the quality of everything downstream, including what the AI agents produce. Bad PRD = bad architecture decisions = bad code.

You don't have to use the BMAD tooling to adopt the mindset: treat your PRD as the context that agents will read, not as a document humans will skim. Write it with precision. Every ambiguity in your PRD becomes an assumption in the architecture and a bug in the code.

Reference: [github.com/bmad-method](https://github.com/bmad-method) — use as a reference for structuring AI-native PM/BA workflows, not as a mandatory tool.

---

#### I.6 Setting Up Your AI Research Habit

The difference between occasional AI use and L3 AI-native PM work is a **structured habit**, not just knowing the tools.

**Weekly discovery rhythm at L3:**
- Monday: Pull automated signals (review spikes, support ticket themes, competitor activity) — AI-processed overnight
- Tuesday: Synthesize signals into opportunity candidates (30 min with Claude)
- Wednesday: One real user touchpoint (call, session, Slack message) — no AI can replace this
- Thursday: Update opportunity map and assumptions log
- Friday: Prepare inputs for next week's sprint planning — specs, metrics, open questions

**The PM who doesn't run this rhythm** ends up building from assumptions that compound into expensive mistakes. The PM who does run it ships fewer features and has more impact.

---

#### I.7 PM + Designer — How the Collaboration Actually Works

This is one of the most important interfaces in the product trio — and one of the most misunderstood.

The failure mode: PM writes a spec, hands it to the Designer, Designer designs it, PM reviews the mockup. This is sequential, not collaborative. It produces usability surprises at the end of each cycle and trains both roles to work in silos.

The L3 model: PM and Designer are co-discoverers. Discovery doesn't end when the spec is written. It continues through design.

---

**The PM/Designer interface at each stage:**

**During discovery (before spec):**
- PM shares the Problem Statement and early research with Designer before the spec is written
- Designer contributes: existing UX research, patterns that do/don't work for this segment, early reaction to the problem framing ("users tell us that's not actually their pain")
- Together they agree on: the core user flow to focus on, what needs to be learned through prototyping vs. what's already known

**During spec:**
- PM writes the problem context, solution hypothesis, success metrics, and scope
- Designer reviews before it's locked — specifically for: missing usability context, implicit UX assumptions in the spec, flows that assume behavior users won't actually do
- PM and Designer agree on: what the Designer owns (interaction design, visual design, UX research) vs. what the PM owns (scope, metrics, business rules)

**During prototyping:**
- PM defines what to test and what success looks like
- Designer shapes the prototype — or co-builds with PM using AI tools
- Both are present in user testing sessions — PM listens for problem validation, Designer listens for usability signals

**During delivery:**
- Designer flags when Engineering implementation drifts from the design intent — PM decides whether the drift is acceptable or a scope issue
- PM flags when user behavior data challenges the design assumptions — Designer adjusts

---

**What PM should never hand to Designer without:**

| Missing item | Consequence |
|---|---|
| No user segment definition | Designer designs for an imagined user, not the target one |
| No JTBD | Design solves for aesthetics, not for the job to be done |
| No success metric | Designer can't make trade-off decisions about complexity vs. simplicity |
| No scope boundary | Designer designs a system; PM wanted a feature |
| No open questions flagged | Designer makes assumptions about unresolved problems — wrong ones |

---

**What Designer should never accept from PM without challenging:**

- A spec that describes a UI ("add a button here") rather than an outcome ("user needs to be able to X from this context")
- A scope that hasn't accounted for empty states, error states, or edge cases
- A solution hypothesis that wasn't tested with any users before design started
- A timeline that skips design research entirely ("just make it look good")

---

**AI-assisted PM/Designer collaboration:**

- **Shared prototype review:** Both PM and Designer feed the prototype to Claude: "Here is a prototype for [flow]. We're testing whether users can [task]. What usability issues do you predict? What would you measure?"
- **Design brief generation:** PM feeds the Discovery Pack to Claude with: "Generate a design brief for the Designer from this Discovery Pack — problem, user, JTBD, core flow to design, constraints, open questions."
- **Spec + design alignment check:** After Design produces mockups, PM feeds spec + mockup description to Claude: "Does this design implement the solution hypothesis? What's missing or misaligned with the success metrics?"
- **Handoff completeness check:** Before handing to Engineering, feed spec + design to Claude: "What questions will an engineer have that aren't answered here?"

---

#### I.8 Goal-Based Planning and OKRs


PMs who plan by features ship features. PMs who plan by goals ship outcomes. The difference is not philosophical — it changes every prioritization decision you make.

**Goal-based planning in practice:**

The PM translates business strategy into a goal hierarchy before touching the roadmap:

```
Company objective (1 sentence — the bet the business is making)
    ↓
Product goal (what the product must achieve to support that bet)
    ↓
Discovery focus (what user problem, if solved, moves the product goal)
    ↓
Delivery outcomes (what behavioral change in users confirms we solved it)
    ↓
Features / experiments (the bets on how to create that behavioral change)
```

Features appear last. Everything above them is the context that makes feature decisions defensible.

**OKRs — the PM's planning instrument:**

- **Objective:** Qualitative, inspiring, direction-setting. "Make onboarding fast enough that users reach value in their first session."
- **Key Result:** Quantitative, time-bound, measurable. "Reduce median time-to-first-value from 14 days to 3 days by Q3."
- **Initiative:** What you'll build or change to move the KR. This is where features finally appear.

OKRs are not a reporting tool. They are a decision filter. When a stakeholder requests a feature, the first question is: which KR does this move? If the answer is "none," the feature doesn't belong in this quarter.

**Where PMs fail with OKRs:**

- Writing output KRs instead of outcome KRs ("ship 3 features" vs. "reduce churn by 10%")
- Setting OKRs after the roadmap is already decided (OKRs become post-hoc justification)
- Too many KRs — 3-4 per quarter maximum; more means no real prioritization happened
- No connection between individual discovery work and the active OKRs

**AI-assisted OKR work:**
```
Here is our company strategy for next quarter: [paste]
Here is the current product performance data: [paste]
Suggest 1 objective and 3 key results for the product team.
For each KR, explain what user behavioral change it measures and
what we'd need to stop doing to actually hit it.
Flag where the KRs conflict with each other.
```

---

#### I.9 Prioritization Frameworks


Every PM uses prioritization frameworks. Most use one framework for everything. That's wrong — different situations require different approaches.

**The frameworks and when to use them:**

**RICE** (Reach × Impact × Confidence / Effort)
- Best for: large backlogs where you need a quick relative ranking
- Weakness: "Confidence" is subjective; rewards optimistic scorers
- Use when: sprint planning with 10+ candidates and no clear winner

**ICE** (Impact × Confidence × Ease)
- Best for: early-stage when data is thin and speed matters
- Weakness: easy things get prioritized over important things
- Use when: startup or MVP phase, need to move fast with limited information

**Kano Model** (Must-have / Performance / Delighter)
- Best for: understanding which features drive satisfaction vs. which are table stakes
- Weakness: requires real user input; can't be done analytically
- Use when: deciding what to cut without losing users, or what delighters to invest in

**MoSCoW** (Must / Should / Could / Won't)
- Best for: scope negotiations with stakeholders and constrained delivery timelines
- Weakness: "Must" becomes everything if stakeholders aren't disciplined
- Use when: release scoping, stakeholder alignment on what ships in this cycle

**Opportunity Scoring** (JTBD-based: importance × satisfaction gap)
- Best for: identifying underserved needs in a validated problem space
- Weakness: requires real user research — synthetic data distorts the output
- Use when: deciding which problem to solve next within a known user segment

**AI-assisted prioritization:**
```
Here is our backlog of [N] items with RICE scores: [paste]
Here are our current OKRs: [paste]
1. Identify items that don't map to any active KR — these are candidates to cut or defer
2. Flag items where Confidence scores look inconsistent with available evidence
3. Identify dependencies that the RICE ranking ignores
4. Suggest the top 5 for this sprint with rationale
```

**The prioritization trap to avoid:** frameworks produce a ranked list, not a decision. The PM makes the call — the framework informs it. When the framework says "build X" but your gut says "that's wrong for users right now," trust the gut, document the reasoning, and check your assumptions.

---

#### I.10 Decision Making and Decision Memory


PMs make dozens of decisions per week. Most are undocumented. Six months later, no one remembers why the product works the way it does — and the team debates the same decisions again.

**Decision types — not all decisions are equal:**

| Type | Description | Who decides | How to decide |
|---|---|---|---|
| Reversible + low impact | UX copy, minor scope | PM alone | Default bias — just decide |
| Reversible + high impact | Feature scope, release timing | PM + trio input | 1-page writeup, 24h async review |
| Irreversible + low impact | Naming, URL structure | PM + stakeholder | Brief consult, document rationale |
| Irreversible + high impact | Architecture, pricing, data model | PM + Arch + DM | Full structured debate, ADR |

Most PMs over-index on consensus for reversible decisions (slow) and under-invest in process for irreversible ones (dangerous). Separate the two.

**Decision Memory — the artifact most teams don't maintain:**

Decision Memory = a living log of significant product decisions, the options considered, and the rationale for the choice made.

Format per entry:
```
Decision: [What was decided]
Date: [YYYY-MM-DD]
Context: [What situation forced this decision]
Options considered: [List with 1-line pros/cons each]
Decision rationale: [Why this option, what evidence supported it]
Trade-offs accepted: [What we're giving up]
Reversibility: [Easy / Hard / Irreversible]
Owner: [PM name]
Review trigger: [What would cause us to revisit this]
```

This lives in `/decisions/` in the team repo. When a new engineer asks "why does the API work this way?", the answer is in the repo — not locked in one person's memory.

**AI-assisted decision making:**
```
I need to decide between [Option A] and [Option B].
Context: [situation]
What we know: [evidence]
Constraints: [time, budget, technical, user]
Play devil's advocate for each option. What does the team choosing Option A get wrong?
What does the team choosing Option B get wrong?
What's the riskiest assumption in each choice?
```

Use AI to stress-test your decision, not to make it. The PM owns the call.

**2-way vs 1-way door test (Bezos):**

Before any significant decision, ask: is this reversible?

- **2-way door** — you can walk back through it. Low cost to reverse. Decide fast with available information. Slow deliberation here is waste.
- **1-way door** — once through, hard or impossible to reverse. Architecture choices, pricing model, deprecating a core feature, public commitments. Slow down. Bring more people in. Demand more evidence.

Most PMs do the opposite: they over-deliberate 2-way decisions (bikeshedding) and under-invest in 1-way ones (optimism bias). The test takes 30 seconds and saves weeks.

In Decision Memory, tag every logged decision with its door type. Patterns in your 1-way door decisions are your biggest career risk.

**Pre-mortem — the decision tool most teams skip:**

Before committing to any bet that's 3+ months of work: run a pre-mortem.

- Set the scene: "It's 6 months from now. This shipped. It failed. Walk me through what happened."
- Go around the room. Every person names one failure mode they've been afraid to say out loud.
- Collect all failure modes. Categorize: Which are real risks? Which are paper tigers? Which are elephants (real risks nobody wants to own)?
- For every real risk: what's the mitigation? Who owns it? What would cause us to stop before shipping?

The pre-mortem surfaces what your team knows but won't say. It takes 30 minutes. It regularly prevents 6-month mistakes.

Run it before: major launch, irreversible architecture decision, entering a new market, killing a feature.

---

#### I.11 Vision Creation

A product vision is the one thing that tells everyone — team, stakeholders, users — what future you're trying to create and why it matters. It is not a feature list. It is not a mission statement. It is not a company slogan.

A good vision is:
- **Inspiring** — people want to work toward it
- **Long-term** — 3-5 years, not this quarter
- **Specific enough to guide decisions** — when two options conflict, the vision breaks the tie
- **Not about features** — it describes a future state of the world, not what the product does

**What a bad vision looks like:**
> "Become the leading AI platform for enterprise data management."

This is a market position statement, not a vision. It's about the company, not about the user or the world.

**What a good vision looks like:**
> "A world where any operations team can answer 'why did this break?' in minutes, not days — without needing a data analyst on call."

Specific user. Specific problem. Specific future state. Testable: you'll know when you've achieved it.

**The vision creation exercise:**

This is a structured 3-step exercise. Run it with the founding team or trio — not alone.

**Step 1: The Before/After map (15 min)**
For your target user, describe:
- Before: what their day looks like today around the problem you're solving
- After: what their day looks like if the problem is fully solved
- The gap between Before and After is the core of your vision

**Step 2: Draft 3 vision candidates (15 min)**
Write three versions of the vision — each from a different angle:
- User-centric: "A world where [user] can [do something they can't do today]..."
- Problem-centric: "Eliminate [specific friction] for [segment]..."
- Impact-centric: "When [your product is successful], [this changes in the world]..."

**Step 3: Apply the 4-question filter (10 min)**
For each candidate:
1. Does it describe a future state, not a feature?
2. Could your team make a daily decision by asking "does this bring us closer to the vision?"
3. Would a user care about this future? Would they tell someone about it?
4. Is it achievable in 3-5 years with significant effort — not trivially easy, not impossible?

Pick the one that survives all four. Rewrite it until it's a single sentence.

**AI-assisted vision drafting:**
```
Here is our target user: [segment]
Here is the core problem we're solving: [problem statement]
Here is what they do today (workarounds, pain): [research synthesis]
Draft 5 product vision statements.
Each should: describe a future state (not a feature), be specific enough to guide decisions,
be inspiring to both the user and the engineering team, and fit in one sentence.
Then critique each one: where is it too vague? Too feature-focused? Too internal?
```

**Vision vs. strategy vs. roadmap — the hierarchy:**

```
Vision     "What future are we creating?" — 3-5 years, qualitative, inspiring
   ↓
Strategy   "What bets are we making to get there?" — 12-18 months, directional
   ↓
Roadmap    "What outcomes this quarter?" — 3-month horizons, measurable
   ↓
Backlog    "What are we building?" — sprint-level, specific
```

The vision doesn't change every quarter. Strategy changes annually. Roadmap changes monthly. Backlog changes weekly. If your vision is changing monthly, it's not a vision — it's a plan.

---

#### I.12 PM Data Literacy — Reading the Product

A PM who can't read data is dependent on others to tell them whether the product is working. At L3, that dependency is eliminated — not because the PM becomes a data engineer, but because AI dramatically lowers the barrier to extracting insight from data.

**What data-literate PMs read routinely:**

| Data type | What it tells you | Key questions to ask |
|---|---|---|
| Activation funnel | Where new users drop off before reaching first value | Where is the biggest drop? Has it changed this week? |
| Retention curves | Whether users come back (D1, D7, D30 retention) | At which day does retention flatten? What's driving churn before that? |
| Feature adoption | Which features are used, by whom, how often | What % of active users have tried feature X? What's the adoption trend? |
| Session/engagement | How deeply users engage per session | Are power users different from average users? What do they do differently? |
| Revenue/conversion | Free → paid, trial → subscription, expansion | Where does conversion stall? Which user segments convert best? |
| Error and support signals | What breaks, what confuses users | What are the top 5 support ticket categories this week? |
| A/B experiment results | Whether a change moved the metric | Did variant B beat control with statistical significance? |

**The PM doesn't need to write SQL.** At L3, the PM describes what they want to understand and uses AI to generate the query, interpret the output, and flag anomalies.

```
Here is the schema for our analytics database: [paste schema or table descriptions]
I want to understand: [specific question — e.g., "which user segments have the highest D30 retention?"]
Write a SQL query to answer this question.
Then explain what the results would look like if the hypothesis is true vs. false.
```

**What PMs should be able to do without a data analyst:**
- Pull a feature adoption report using a BI tool or AI-assisted SQL
- Read a retention curve and identify the inflection point
- Interpret an A/B test result (significance, effect size, guardrail metrics)
- Identify a spike or drop in a key metric and form 3 hypotheses about the cause
- Distinguish between correlation and causation in a product dashboard

**What PMs should escalate to a data analyst or BA-as-analyst:**
- Statistical model design for complex experiments
- Data pipeline issues (why is the data wrong or missing)
- Cohort analysis across multiple intersecting segments
- Attribution modelling (which channel drove the conversion)

**AI-assisted data interpretation:**
```
Here are last week's product metrics: [paste dashboard data or export]
Context: we shipped [feature] on [date] and ran [experiment] since [date].
Identify: (1) any metrics that changed meaningfully post-ship,
(2) whether the changes are consistent with our hypothesis,
(3) any unexpected movements I should investigate,
(4) what I should report to stakeholders and what I should investigate further first.
```

**AARRR — the funnel that tells you where you're leaking:**

AARRR (Dave McClure / "Pirate Metrics") maps the five stages of the customer lifecycle. Before optimizing anything, identify which stage is the bottleneck.

| Stage | Question | Key metric example |
|---|---|---|
| **Acquisition** | How do users find you? | Signups, traffic by channel, CAC |
| **Activation** | Do they have a good first experience? | % reaching aha moment, onboarding completion |
| **Retention** | Do they come back? | D7/D30 retention, churn rate |
| **Referral** | Do they tell others? | Viral coefficient, NPS, invite rate |
| **Revenue** | Do you make money? | Conversion rate, ARPU, LTV |

The diagnostic use: calculate the conversion rate between each stage. The biggest drop is where to focus. A PM who fixes the wrong stage — improving revenue conversion when activation is broken — wastes everyone's time.

**North Star Metric + Input Metrics:**

The North Star is the one metric that best captures the core value your product delivers to users. It is a leading indicator of long-term business health — not revenue (lagging) and not a vanity metric (meaningless).

Examples: Spotify — time spent listening. Airbnb — nights booked. Slack — messages sent per active team.

The North Star alone is not enough. It moves slowly and doesn't tell you what to do. Input metrics are the 3-5 leading indicators your team can actually influence this quarter that, if moved, will predictably move the North Star.

```
North Star: [one metric]
Input metrics:
  - [metric 1] — owned by [team/initiative]
  - [metric 2] — owned by [team/initiative]
  - [metric 3] — owned by [team/initiative]
```

Guardrail metrics sit alongside: things you must not break while moving input metrics (e.g., "we can grow activation, but not at the cost of support ticket volume above X").

**PLG and data literacy — the direct link:**

In Product-Led Growth (PLG) products, data is not a reporting tool — it is the primary discovery channel. User behavior in the product tells you who is getting value, where they get stuck, which features drive expansion, and which users are about to churn. The PM who can read this data continuously has a permanent discovery loop that doesn't require scheduling interviews.

---

#### I.13 UX Literacy for PMs

A PM doesn't design UX. That's the Designer's job. But a PM who can't evaluate UX is a passenger — they accept whatever the Designer produces because they have no framework to push back.

Usability risk is one of the four risks a PM must address before committing to delivery. To do that, you need two tools: the ability to read a user flow, and a checklist to evaluate it against. Nielsen's heuristics are that checklist.

---

**How to read a user flow**

A user flow is a diagram showing the sequence of screens, decisions, and actions a user takes to complete a task. PMs receive these from Designers and need to evaluate them — not aesthetically, but functionally.

When reviewing a user flow, ask:

1. **Entry point** — where does the user start? Is this where they actually are in context, or is it where the Designer assumed they'd be?
2. **Happy path** — does the main flow make sense step by step? Does each step lead logically to the next?
3. **Decision points** — at every branch, is it clear what the user is deciding? Are the options labeled in user language, not system language?
4. **Error states** — what happens when something goes wrong? Are error states defined, or are they blank?
5. **Exit points** — where does the flow end? Is the user in a good state at the end, or stranded?
6. **Dead ends** — are there screens with no clear next action? These are drop-off points.
7. **Missing flows** — what flows aren't shown? Empty states, first-time vs. returning user, mobile vs. desktop, low-data conditions.

**Red flags that should trigger a spec conversation:**
- A flow that assumes users will read instructions before acting
- A decision point with more than 3 options at once
- An error state that says "something went wrong" with no recovery path
- A flow that doesn't show what happens when the user's data isn't ready

---

**Nielsen's 10 Usability Heuristics — the PM evaluation checklist**

Jakob Nielsen's heuristics are 10 principles for evaluating interface usability. As a PM, use them to critique a design before it goes to Engineering — not after.

| # | Heuristic | What to check as PM |
|---|---|---|
| 1 | **Visibility of system status** | Does the user always know what's happening? Loading states, progress indicators, confirmations. |
| 2 | **Match between system and real world** | Does the product use language and concepts the user already knows? No internal jargon in the UI. |
| 3 | **User control and freedom** | Can users undo, go back, or exit without losing their work? No trapped states. |
| 4 | **Consistency and standards** | Do similar things look and behave the same way throughout the product? No surprising deviations. |
| 5 | **Error prevention** | Does the design prevent errors before they happen? Confirmation dialogs for destructive actions, format hints on inputs. |
| 6 | **Recognition rather than recall** | Can users act without remembering context from another screen? Options visible, not hidden in memory. |
| 7 | **Flexibility and efficiency** | Do power users have shortcuts? Does the default serve novices without blocking experts? |
| 8 | **Aesthetic and minimalist design** | Does every element on screen earn its place? Remove anything that doesn't help the user act. |
| 9 | **Help users recognize, diagnose, and recover from errors** | Are error messages in plain language? Do they tell the user what went wrong and what to do next? |
| 10 | **Help and documentation** | If users get stuck, is there help? Is it findable without leaving the flow? |

**How to use this as a PM:**

Don't run all 10 at every review. Run them at two moments:

- **Before the design starts:** in your spec, flag which heuristics are most at risk for this feature. If the feature has complex state changes, heuristic 1 (visibility) is critical. If it involves destructive actions, heuristic 5 (error prevention) is critical. Put it in your acceptance criteria.

- **When reviewing the mockup:** do a 20-minute heuristic pass. For each of the 10, write one sentence: pass, fail, or "needs discussion." Any fail goes back to the Designer with a specific question, not a general "this doesn't feel right."

---

**Writing usability into acceptance criteria**

Most acceptance criteria describe functional behavior: "User can submit the form." Usability criteria describe the quality of that behavior:

| Functional only | With usability criteria |
|---|---|
| "User can upload a file" | "User can upload a file; progress is shown during upload (H1); upload errors display the reason and a retry option (H9)" |
| "User can delete an account" | "User can delete account; action requires explicit confirmation naming what will be lost (H5); action is reversible within 30 days (H3)" |
| "System displays search results" | "Results appear within 2 seconds; if loading, a progress indicator is shown (H1); if no results, a message explains why and offers alternatives (H9)" |

The heuristic numbers in parentheses are not for the user — they're shorthand for the Designer and QA to know which principle the criterion references.

---

**AI-assisted heuristic review:**
```
Here is a description of the user flow for [feature]: [paste flow or mockup description]
Evaluate it against Nielsen's 10 usability heuristics.
For each heuristic: pass, fail, or flag.
For each fail or flag: describe the specific problem and suggest one fix.
Output as a table: Heuristic | Status | Issue | Suggested fix
```

Use this before your design review meeting. Go in with a prepared list, not a vague feeling.

**HEART metrics — measuring UX quality at scale (Google):**

When you can't run a heuristic review on every feature (because you're shipping fast), HEART gives you a quantitative signal that something in the UX is breaking.

| Dimension | What it measures | Example metric |
|---|---|---|
| **Happiness** | Subjective satisfaction | CSAT, NPS, in-app rating |
| **Engagement** | Depth of interaction | Sessions per user, features used per session |
| **Adoption** | New users or features picked up | % of users who used feature X in first 7 days |
| **Retention** | Users returning over time | D30 retention, churn rate |
| **Task success** | Can users complete the job? | Task completion rate, error rate, time on task |

HEART pairs with AARRR: AARRR tells you where the funnel leaks, HEART tells you whether the UX is the cause. If retention drops and Task success also drops, the UX broke. If retention drops but Task success holds, look elsewhere.

For each feature launch, define one HEART metric before shipping. Measure it at D7 and D30. If it's below baseline — the UX needs a heuristic review before you add more features on top.

---

### ADVANCED — Synthetic Research and Rapid Validation (~60 min)

**Prerequisites:** You've done AI-assisted synthesis. You run some form of continuous discovery. You're comfortable with assumption mapping.

---

#### A.1 What Synthetic Research Is — and What It Isn't

**Synthetic research** = using AI to simulate user responses, validate hypotheses, or generate behavioral data before running real experiments.

It is a **filter**, not a replacement.

Use synthetic research to:
- Kill weak hypotheses fast (before spending budget on real tests)
- Identify which hypotheses are worth real-user validation
- Explore edge cases your team didn't think of
- Generate a broad set of personas to check coverage before recruiting

Do NOT use synthetic research to:
- Replace real qualitative interviews (AI doesn't know what it doesn't know)
- Validate pricing or willingness-to-pay (synthetic users don't have real economic stakes)
- Prove that a solution works (proof requires real behavior, not simulated response)
- Present to stakeholders as "user research" without flagging it as synthetic

**The risk:** Synthetic research confirms the biases in your prompts. If you ask "what would a frustrated project manager think of this feature?", you'll get frustrated project manager responses. Garbage in, garbage out — but it looks like data.

---

#### A.2 Synthetic User Panels

A synthetic user panel = a set of AI-generated personas used to stress-test a solution hypothesis across different user types before recruiting real users.

**When to use:** Early-stage hypothesis testing. You have a solution concept and want to check for obvious segment mismatches before building a prototype.

**How to build one:**

1. Define your target segments (3-5 is enough — don't over-engineer)
2. For each segment, write a persona brief: role, JTBD, current tools, risk tolerance, technical sophistication
3. Feed the brief + your solution hypothesis to Claude with this prompt:

```
You are [persona: Senior Data Engineer at a 500-person B2B SaaS company, technically sophisticated, skeptical of new tools, primary JTBD: reduce pipeline incident time].
I'm going to describe a product concept. Respond as this persona would in a product discovery interview.
Concept: [your solution hypothesis in 2-3 sentences]
Questions:
1. What's your immediate reaction?
2. What problem does this solve for you — if any?
3. What would make you try it? What would stop you?
4. What are you currently using instead, and how does this compare?
5. What's missing from this concept for it to be worth your time?
Stay in character. Be specific. Don't be polite — be honest.
```

4. Run for each persona. Collect responses. Look for: shared objections, segment-specific blockers, missing use cases.
5. Use output to sharpen your hypothesis before recruiting real users.

**Output:** A synthetic validation brief — 1 page per hypothesis showing which personas reacted how, what objections surfaced, and what you changed as a result.

---

#### A.3 Assumption Mapping + AI Stress Testing

Every product hypothesis rests on a stack of assumptions. Most teams never make them explicit.

**The L3 PM practice:**

1. Write your solution hypothesis explicitly: "We believe that [user] will [do X behavior] because [reason], which will result in [outcome]."
2. Extract assumptions: list every claim in that statement that isn't proven
3. Rank by: impact (if wrong, how bad?) × uncertainty (how confident are we?)
4. Top 3 high-impact/high-uncertainty assumptions = your discovery priorities

**AI prompt for assumption extraction:**
```
Here is our product hypothesis: [hypothesis]
Here is the evidence we have so far: [research summary]
Identify all assumptions embedded in this hypothesis — explicit and implicit.
For each assumption, rate:
- Impact if wrong: High / Medium / Low
- Current evidence level: None / Weak / Moderate / Strong
Flag the top 3 most dangerous assumptions (high impact, low evidence).
For each of the top 3, suggest one fast experiment to test it.
```

**What you get:** A prioritized assumption log that drives your discovery work. Instead of "let's run some more interviews," you now have "we need to test assumption X because it's the thing most likely to kill this product."

---

#### A.4 Rapid Prototyping with AI Coding Tools

**This is the most underused PM capability at L3.**

A functional prototype — not a Figma mockup, but a working HTML/React app — can be built by a PM in 2-4 hours using Claude Code or Cursor. It doesn't have to be production-quality. It has to be real enough to test with.

**Why it matters:** A functional prototype reveals feasibility risks, usability issues, and edge cases that no mockup can. Users interact differently with something that "works" vs. something that looks like it might work.

**The L3 PM prototyping workflow:**

1. Identify the core interaction you need to test (one flow, not the whole product)
2. Write a one-paragraph brief for the prototype: what it does, what the user should be able to do, what you're testing
3. Use Claude Code to generate a working HTML/JS prototype
4. Test with 3-5 real users — observe, don't explain
5. Document: what worked, what failed, what surprised you
6. Update your hypothesis and spec accordingly

**What PMs typically prototype:**
- The core value moment (the "aha" interaction)
- The onboarding flow (where most products lose users)
- A controversial UI decision (before investing in full design)
- A data-heavy view (to check if the data model makes sense to users)

**Limitation:** AI-generated prototypes look real but have no backend. Don't use them to test performance, scale, or integration. Use them to test concept and flow only.

---

#### A.5 The Validation Loop

A disciplined L3 PM runs hypotheses through a three-stage filter before committing to delivery:

```
Hypothesis
    ↓
[Stage 1: Synthetic pre-validation]
AI panel + assumption stress test
→ Kill bad hypotheses fast (hours, not days)
→ Refine survivors
    ↓
[Stage 2: Prototype validation]  
Functional prototype + 3-5 real user sessions
→ Test usability + core value moment
→ Validate or invalidate the top 2 risky assumptions
    ↓
[Stage 3: Metrics validation]
Live experiment (A/B, beta, feature flag)
→ Validate at scale with real behavior
→ Confirm or reject the outcome hypothesis
```

Most teams jump from hypothesis straight to Stage 3. The cost: 6-week sprints building something no one wanted.

The L3 PM uses Stage 1 to kill 70% of hypotheses in a week, Stage 2 to validate survivors with real users in another week, and only then commits to Stage 3.

**Build-Measure-Learn — the loop underneath the loop:**

The three-stage filter above is one cycle of the Build-Measure-Learn loop (Eric Ries / Lean Startup). Each stage is a mini BML cycle:

```
Build the smallest thing that tests the assumption
    ↓
Measure: did user behavior match the hypothesis?
    ↓
Learn: pivot (wrong hypothesis) or persevere (right hypothesis, keep going)
```

The key insight: "Build" does not mean "write production code." At Stage 1, "Build" is a Claude prompt that simulates a user interview. At Stage 2, "Build" is a Claude Code prototype. At Stage 3, "Build" is a feature flag behind a real release.

**MVP — what it actually means:**

MVP is the most misused term in product. Correct it when you hear it wrong.

| Wrong | Right |
|---|---|
| MVP = v1 with smaller scope | MVP = cheapest experiment that disproves the riskiest assumption |
| "We shipped MVP, now build features" | If you didn't measure and make a pivot/persevere call, you shipped a small product — not an MVP |
| MVP needs to be a working product | A landing page, Figma prototype, or concierge service can all be MVPs — the medium doesn't matter, the learning does |
| MVP = quick and dirty | The goal is learning, not quality. But ugly that hides the value isn't an MVP — it's a bad test |

The moment "MVP" becomes synonymous with "initial release," the team has stopped learning and started shipping. Those are different modes.

---

#### A.6 Outcome Roadmapping

A feature roadmap is a list of things to build. An outcome roadmap is a list of changes in user behavior you are betting will happen. The difference determines whether your team is a feature factory or a product team.

**What an outcome roadmap looks like:**

```
NOW (this quarter)
  Outcome: First-time users reach their first successful workflow within 3 days
  Hypothesis: Guided onboarding reduces time-to-value
  Success signal: 60% of new users complete setup in session 1

NEXT (next quarter)
  Outcome: Power users reduce report generation time by 50%
  Hypothesis: AI-assisted template library eliminates manual setup
  Success signal: Avg. report creation time < 8 min

LATER (6+ months)
  Outcome: Teams collaborate on shared projects without PM bottleneck
  Hypothesis: Real-time co-editing removes handoff friction
  Success signal: 40% of projects have 2+ active contributors
```

Features are the initiatives under each outcome — not the roadmap itself. Stakeholders debate features. The PM defends outcomes.

**Horizon planning:**

- **Now (0-3 months):** High confidence, detailed spec, committed. Features are locked.
- **Next (3-6 months):** Medium confidence, outcome-level commitment. Features are directional.
- **Later (6+ months):** Low confidence, strategic signals. Features are placeholder bets.

Never let stakeholders treat "Later" items as committed delivery. "Later" means "we think this matters — we haven't validated it yet."

**AI-assisted roadmap generation:**
```
Here are our current OKRs: [paste]
Here are our top validated opportunities from discovery: [paste]
Here are current delivery commitments: [paste]
Generate a 3-horizon outcome roadmap.
For each outcome: suggest the riskiest assumption and one way to validate it before committing the team.
Flag any outcome that doesn't map to an active OKR.
```

**Roadmap anti-patterns:**

| Anti-pattern | Consequence |
|---|---|
| Feature roadmap presented as outcome roadmap | Stakeholders argue about features, not outcomes |
| "Later" items treated as commitments | Team builds against unvalidated strategy |
| No success signal per outcome | Can't declare done; roadmap never gets updated |
| Roadmap never changes | Discovery is happening but not informing strategy |

---

#### A.7 Product Strategy

Strategy is not a vision statement. It's the set of choices that define where you will compete, how you will win, and what you will not do.

A PM without a strategy is a feature dispatcher. Every request looks equally valid. Prioritization becomes political.

**The product strategy structure (SVPG-informed):**

1. **Product vision** — the future you're working toward (inspiring, long-term, not a feature)
2. **Strategic bets** — 3-5 specific hypotheses about how the product will win in its market over the next 1-2 years
3. **Target customer** — precise segment definition (not "enterprise" — "ops managers at Series B logistics companies with 50-200 employees")
4. **Differentiation** — what you do that alternatives don't, and why that matters to the target customer
5. **What you will NOT do** — explicit trade-offs. Strategy without exclusions is not strategy.
6. **Success metrics** — how you'll know the strategy is working (not just product metrics — market metrics)

**Strategic bets — what they look like:**
> "We believe that embedding AI into the reconciliation workflow will eliminate the need for a dedicated analyst role in 90% of our target accounts. If true, we become the default tool for finance teams under 10 people."

A bet is falsifiable. You know what would prove it wrong. If your strategy can't be falsified, it's a slogan.

**AI-assisted strategy work:**
```
Here is our current product positioning: [paste]
Here are our top 3 competitors and their differentiation: [paste]
Here are our top 5 validated user insights: [paste]
Here is what we've tried and failed in the past 12 months: [paste]
Identify: (1) the most defensible strategic position we could take,
(2) where our current strategy is most exposed,
(3) what bet, if we win it, changes our competitive position most.
```

**Strategy ≠ roadmap.** The strategy explains why the roadmap looks the way it does. The roadmap is the operational expression of the strategy. If you can't explain your roadmap in terms of your strategy, either the strategy is wrong or the roadmap is.

---

#### A.8 GTM and Launch — The PM's Role

GTM is not Marketing's job with PM sign-off. It's a product responsibility that marketing executes.

The PM owns: what problem the product solves, for whom, why now, and why us. Marketing translates that into campaigns. Sales translates it into deals. If the PM doesn't own the core framing, no one does.

**PM's GTM responsibilities by phase:**

**Pre-launch (discovery phase):**
- Define the target segment precisely enough for marketing to reach them
- Write the value proposition from validated user research — not from internal positioning
- Identify the top 3 deal-blockers from sales conversations
- Define what "launch success" means in measurable terms

**Launch:**
- Brief sales and pre-sales on what the feature does, what it doesn't do, and what objections to expect
- Review all marketing materials for accuracy — marketing often oversells what's not built
- Define the launch metric: what user behavior in the first 30 days confirms the launch worked

**Post-launch:**
- Run a win/loss analysis at 30 and 90 days
- Feed marketing what's resonating with users (not what the PM assumed would resonate)
- Kill or adjust messaging that isn't landing

**AI-assisted GTM:**
```
Here is our validated value proposition: [paste]
Here is our target segment: [paste]
Here are 5 sales call transcripts from potential customers: [paste]
Generate: (1) positioning statement, (2) top 3 objections with responses,
(3) one-page sales brief, (4) launch announcement copy (email + in-app).
For each output, flag assumptions about the user that I should validate before using.
```

**The GTM failure mode most PMs create:** launching a feature with no distribution plan. The feature ships. The blog post goes out. Usage is flat. The team concludes users don't want it. Often the real failure was that no one reached the right users with the right message at the right moment.

---

#### A.8a PLG — Product-Led Growth

PLG is a growth model where the product itself is the primary driver of acquisition, activation, conversion, and expansion — rather than a sales team or marketing funnel. In PLG, users discover the product through usage, invite others through the product, and upgrade because the product demonstrated value before the purchase decision.

This is not just a B2C pattern. Slack, Figma, Notion, Linear, and Vercel all run PLG in B2B. And in enterprise AI products, PLG is increasingly the first wedge: one team adopts, gets value, expands to the department, then the organisation.

**The four PLG motions:**

| Motion | How it works | PM's job |
|---|---|---|
| Self-serve acquisition | Users sign up and start without talking to sales | Remove friction from activation; minimize time-to-first-value |
| Viral / collaborative | Product creates invitations or shared artifacts that pull others in | Design sharing moments; make collaboration a native feature, not an add-on |
| Freemium → paid conversion | Free tier demonstrates value; users hit a limit and upgrade | Define the right limit — too tight kills adoption, too loose kills conversion |
| Expansion revenue | Users or teams within an org expand usage over time | Identify natural expansion triggers; build in-product upgrade paths |

**The PLG metrics stack — what PMs must track:**

```
Acquisition     → Sign-up rate, source breakdown, CAC
Activation      → % users reaching "aha moment" within N days (define the moment)
Retention       → D7, D30, D90 retention curves by cohort
Engagement      → DAU/MAU ratio, feature adoption depth
Conversion      → Free → paid rate, time to convert, trial completion
Expansion       → Net Revenue Retention (NRR), seat expansion, tier upgrades
Referral        → Viral coefficient, invite rate, word-of-mouth attribution
```

The North Star in PLG is almost always an **activation metric** — the moment the user first gets real value. Everything else flows from it. If you can't name your activation event, you don't have a PLG motion yet.

**The "aha moment" — the PM's most important discovery target:**

The aha moment is the specific action or outcome where a new user first experiences the core value of the product. It is empirical, not assumed.

To find it: compare retention curves between users who did X in their first session vs. those who didn't. If users who do X retain at 2× the rate of those who don't, X is a candidate aha moment. Then engineer the onboarding to get every new user to X as fast as possible.

**PLG in enterprise / consulting context:**

Pure PLG (fully self-serve, no human in the loop) is hard in regulated enterprise contexts. But the PLG mindset applies:
- Design for immediate value — even internal enterprise tools can have an "aha moment"
- Reduce activation friction — every step a new user must complete before getting value is a churn risk
- Build expansion paths — design so that one successful user naturally pulls in their team
- Use product data as the primary signal — if adoption is flat, the product experience is the problem, not the marketing

**What PLG changes for the PM's roadmap:**

In a sales-led product, roadmap is driven by deals and client requests. In a PLG product, roadmap is driven by the activation and retention data — specifically, what's preventing users from reaching the aha moment faster, and what's preventing activated users from expanding.

This makes PLG PMs more data-dependent and less stakeholder-dependent than sales-led PMs. The data is the customer voice.

---

#### A.9 Tech Debt Management — The PM's Role

Tech debt is not an Engineering problem. It's a product problem that Engineering reports on.

Every tech debt item represents a previous decision where speed was prioritized over quality. That decision was either made by the PM ("just ship it") or made without the PM knowing. Either way, the PM owns the consequences: slower delivery, more bugs, higher maintenance cost, and eventually a product that can't evolve.

**The PM's job in tech debt:**

1. **Make it visible.** Tech debt that isn't tracked isn't managed. PM should require Engineering to maintain a tech debt register with: description, affected components, delivery impact (how much slower does this make us?), and remediation cost estimate.

2. **Translate it to business impact.** "We have 400 hours of tech debt" means nothing to a stakeholder. "This debt is causing 30% of our bug reports and adding 2 weeks to every API integration" means something.

3. **Reserve capacity.** In every sprint, allocate a defined percentage of capacity to tech debt — typically 15-20%. This is non-negotiable. Not because engineering wants it, but because delivering sustainable velocity is a PM responsibility.

4. **Make the trade-off explicit.** When under pressure to cut tech debt work from a sprint, document the decision: "We are deferring X in favor of Y. Expected consequence: [specific impact]. Revisit: [date/trigger]." That's Decision Memory in practice.

**Tech debt vs. new features — the prioritization model:**

```
High delivery impact + low remediation cost → fix now (no discussion needed)
High delivery impact + high remediation cost → schedule as a project, not a sprint item
Low delivery impact + low remediation cost → batch with related work
Low delivery impact + high remediation cost → deprioritize, document, revisit
```

**AI-assisted tech debt analysis:**
```
Here is our tech debt register: [paste]
Here is our delivery velocity over the last 6 sprints: [paste]
Here are the top 5 bug categories from the last quarter: [paste]
Identify: (1) which debt items are most likely causing current delivery slowdowns,
(2) which items should be bundled for efficiency,
(3) what business case would make stakeholders approve a dedicated tech debt sprint.
```

**The PM red line:** never let tech debt become invisible. The moment Engineering stops reporting it and starts silently working around it, you've lost control of your delivery system.

---

#### A.10 Ship to Learn — Validating Without a Team or a User Panel

Traditional product validation: define hypothesis → recruit users → run test → wait for data → decide. This loop takes 2-4 weeks minimum. AI coding tools have made a different approach viable: build a functional thing → put it in front of real people with real stakes → let actual behavior tell you if the hypothesis is right.

This isn't new. Lean startup said "build an MVP." What's new is how fast and cheap the build is now — hours instead of weeks — and how accessible distribution channels are for quick signal.

**The approach — as it works for indie founders and solopreneurs:**

1. Identify one hypothesis to test (not a full product — one value moment)
2. Build a minimal functional version with AI coding tools in 2-8 hours
3. Put it somewhere real people will find it: Product Hunt, a Reddit thread, a Slack community, a LinkedIn post, a cold email to 20 people
4. Measure: do they sign up? Do they come back? Do they pay? Do they share it?
5. Read the behavior, not the survey responses — what people do matters, what they say they'd do doesn't

This "ship to learn" loop compresses from weeks to days. The PM who can do this can run 5 hypothesis tests per month instead of 1.

**Why this matters in enterprise context — and where it breaks:**

The direct consumer version doesn't translate cleanly to enterprise. You can't ship to a public marketplace and let enterprise procurement teams find it. But the underlying principle applies in modified form:

| Indie/consumer approach | Enterprise equivalent |
|---|---|
| Ship to Product Hunt | Deploy an internal tool to one team or one client |
| Measure signups | Measure adoption by a pilot group |
| Read Reddit comments | Run a structured demo with 3 real users and watch them use it |
| Charge $5 to test willingness-to-pay | Ask for a signed letter of intent or a small budget commitment |
| Iterate based on public feedback | Iterate based on pilot team usage data |

**What this changes for enterprise PMs:**

- You don't need Engineering to build a proof of concept. Build it yourself.
- You don't need a research plan to get signal. A working prototype in front of 3 real stakeholders for 30 minutes gives more signal than a survey of 300.
- You don't need a full sprint to test an integration concept. Claude Code can wire up a functional stub in hours.
- Internal stakeholders are your "market." If the ops team at the client uses the prototype without prompting — that's a stronger signal than any NPS score.

**The limits that enterprise PMs must respect:**

- **Data security:** don't put real client data into a prototype you built with AI tools on a personal account
- **Compliance:** some industries (finance, health, defence) have strict controls on what can be tested even internally
- **Expectation management:** a prototype that works in a demo can become a commitment if stakeholders don't understand it's a learning artifact
- **Engineering trust:** if PMs start shipping "real" code without engineering review, you create technical debt before the product exists

**When to use this approach:**

Use it when: you have a hypothesis about a core value moment and you want real behavioral signal fast, before committing a sprint to building it properly.

Don't use it when: the concept requires integration with production systems, involves sensitive data, or when the user population is too small to get clean signal from a public or semi-public release.

**The mindset shift:**

The old model: PM discovers → PM specs → Engineering builds → users test.
The new model: PM discovers → PM builds (fast, disposable) → real people validate → PM specs what to build properly.

This is not about replacing engineering. It's about answering "does this work in the world?" before asking "can we build this well?" Those are different questions answered at different speeds.

---

### EXPERT — Building a PM AI Factory (~60 min)

**Prerequisites:** You practice continuous discovery. You've built and validated a prototype. You're thinking about how to make your PM practice systematic rather than ad hoc.

---

#### E.1 Discovery as a System, Not an Event

The biggest gap between L2 and L3 PM practice is not the tools — it's whether discovery is **continuous or episodic**.

**Episodic discovery (L2):** Discovery happens at project kick-off. Interviews are done, a PRD is written, and the team goes into delivery mode. Discovery restarts when the next project begins.

**Continuous discovery (L3):** Discovery runs as a parallel track alongside delivery. Every week, there is some form of user contact, signal processing, or hypothesis testing. The PM always has an active opportunity map.

**Why this matters in AI-native delivery:** AI compresses the time cost of each discovery activity. What used to take a week (research synthesis, assumption mapping, prototype build) now takes a day. That freed time should go into cadence — more frequent discovery cycles, not fewer.

**The continuous discovery infrastructure a L3 PM maintains:**
1. **Opportunity map** — a living document of problems worth solving, ranked by evidence and strategic fit
2. **Assumptions log** — explicit list of current bets, their evidence level, and validation status
3. **Research repository** — synthesized insights from all interviews, reviews, and experiments, searchable
4. **Hypothesis backlog** — solution ideas linked to specific opportunities, not a feature wish list
5. **Metrics dashboard** — current product performance against the outcomes you committed to

**With AI:** Each of these can be maintained as a structured markdown file, continuously updated by AI synthesis, reviewed by the PM. The PM is the curator, not the data entry clerk.

---

#### E.2 Context Architecture for AI-Native PMs

At L3, the quality of your PM work is limited by the quality of context you can bring to AI interactions. **Context architecture** = how you structure and maintain the information you regularly need to bring AI up to speed.

**A PM context pack contains:**

```
1. Product context
   - Product vision (1 sentence)
   - Current strategy (the bet you're making for the next 6 months)
   - Target user segment (primary + secondary)
   - Top 3 user JTBD (with evidence sources)
   - Current North Star metric + why

2. Discovery context
   - Active opportunity (the problem you're working on now)
   - Current hypothesis (the solution bet)
   - Top 3 validated insights (with evidence)
   - Top 3 unvalidated assumptions (with risk rating)
   - What's been tried and failed (anti-hypothesis log)

3. Delivery context
   - What's in development now (1-sentence per item)
   - Definition of done for current sprint
   - Open questions blocking progress

4. Constraints context
   - Technical non-negotiables
   - Compliance/legal constraints
   - Business model constraints (pricing, packaging, support)
```

With this context pack as a system prompt, every AI interaction starts from the right place. You stop re-explaining the product. You start getting useful outputs from the first prompt.

**Build this once. Update it weekly. It is your most valuable PM artifact.**

---

#### E.3 Designing a Discovery Agent

A discovery agent = an automated system that continuously processes opportunity signals and surfaces them to you in a structured format.

**What it monitors:**
- App store reviews (your product + competitors)
- Support ticket themes (volume + sentiment shifts)
- NPS/CSAT responses
- Competitor changelog/product updates
- Social signals (Reddit, LinkedIn, Slack communities)
- Internal usage data (feature adoption, drop-off points)

**What it produces (weekly):**
- Top 5 emerging opportunity signals with evidence
- Assumption violations (things happening that contradict current hypotheses)
- Competitor moves that affect your strategy

**How to build a minimal version:**

1. Set up automated data collection (Zapier/Make to pull reviews, tickets, NPS into a structured format)
2. Create a Claude prompt that processes the weekly batch and outputs structured signals
3. Schedule weekly processing — PM reviews output in 30 min instead of spending 4h manually reading
4. Feed validated signals into the opportunity map

**This is not a replacement for user interviews.** It is a filter that tells you where to focus your interview capacity.

---

#### E.4 PM as System Architect

At Expert level, the PM is not just using AI tools — they are **designing the discovery-to-delivery system** for their team.

This means:

**Designing the artifact chain:**
- What format does your problem brief take, so Design can start without a call?
- What does your spec look like, so Engineering can start without ambiguity?
- What does your metrics dashboard look like, so stakeholders don't need status updates?

**Designing the AI handoffs:**
- Which AI tools does each team member use?
- What context does each tool need to produce useful output?
- Where does AI output get reviewed by a human before it moves downstream?

**Designing the feedback loops:**
- How does qualitative insight from Design make it back into your opportunity map?
- How does a failing Engineering test signal a flawed assumption in your spec?
- How does post-launch data update your hypothesis log?

**The PM AI Factory is a system where discovery feeds delivery, delivery feeds learning, and learning feeds discovery — continuously, with AI accelerating each loop.**

A PM who has built this system can onboard a new team member in hours (give them the context pack), hand off to another PM with full continuity (all artifacts are maintained), and demonstrate impact through metrics that existed before the feature shipped (because you defined them in discovery, not after launch).

---

#### E.5 Context Engineering — The PM's Most Underrated L3 Skill

Context engineering is the practice of structuring, maintaining, and distributing the information that AI systems need to produce useful output for your team.

At L1/L2, AI is a personal productivity tool. Each person has their own prompts, their own habits, and AI starts each conversation from scratch or from a personal system prompt. There is no shared AI layer.

At L3, the team operates on a **shared AI operating system** — a structured context repository that every team member's AI interactions pull from. The PM is usually the right person to architect this, because the product context (vision, strategy, user research, metrics) is the foundation everything else builds on.

---

**The difference in practice:**

| Dimension | AI-assisted (L1/L2) | AI-native (L3) |
|---|---|---|
| Context lives | In each person's head / personal notes | In a shared team repository |
| AI session start | Re-explained each time, or not at all | Context files loaded from repo |
| Team coherence | Each person's AI outputs are siloed | AI outputs share the same product understanding |
| Onboarding | New team member gets a meeting | New team member reads the context repo |
| Context updates | PM updates their own notes | PM publishes to the shared repo; whole team's AI is updated |
| Discovery output | PM's personal documents | Structured artifacts committed to the shared repo |

---

**The Team AI Operating System — repository structure:**

A L3 team maintains a shared context repository. Not a wiki. Not a Confluence space. A structured, version-controlled directory of markdown files that are designed to be loaded into AI context.

```
/context
  product.md          ← vision, strategy, target segments, JTBD, North Star metric
  discovery.md        ← current opportunity, active hypothesis, validated insights, assumption log
  users.md            ← persona briefs, behavioral patterns, key quotes
  metrics.md          ← success metrics, guardrails, current performance

/specs
  [feature-name].md   ← PRD per feature: problem, hypothesis, scope, stories, acceptance criteria

/decisions
  [decision-name].md  ← Architecture Decision Records, product decisions with rationale

/design
  principles.md       ← design principles, UX patterns, interaction constraints
  system.md           ← design system reference (for AI-assisted design work)

/research
  [date]-[topic].md   ← research synthesis outputs (interviews, reviews, experiments)

onboarding.md         ← what a new team member needs to read first
```

**Who maintains what:**
- PM owns: `/context/product.md`, `/context/discovery.md`, `/context/users.md`, `/context/metrics.md`, all `/specs/`
- Designer owns: `/design/`
- Engineering owns: `/decisions/` (ADRs), technical sections of specs
- Everyone contributes to: `/research/`

---

**The PM's personal repo vs. the team repo:**

These are two different things with different purposes.

**PM personal repo** (`/pm-workspace/` or equivalent):
- Discovery work in progress: hypothesis drafts, synthetic research runs, prototype iterations
- Pre-validated material that isn't ready to publish to the team
- Prompt libraries and personal AI workflows
- Working notes from stakeholder and user conversations

**Shared team repo** (`/context/`, `/specs/`, `/research/`):
- Only validated, team-relevant artifacts
- Information that other roles' AI interactions should pull from
- The source of truth for product decisions

**The PM's job is to act as the editorial gate between the two.** Raw discovery output stays in the personal workspace until it's validated and structured enough to publish. Publishing too early creates noise in the shared context — team members' AI starts citing half-baked hypotheses as if they were decisions.

The publishing cadence: when a hypothesis is validated (survives synthetic research + prototype test), PM promotes it to the shared context. When a decision is made, it goes into `/decisions/` immediately with a rationale.

---

**How team members use the shared context in practice:**

An Engineer starting on a new feature:
```
Read /context/product.md, /context/discovery.md, and /specs/[feature].md.
You are a senior engineer on this product team.
Based on this context, [specific engineering task].
```

A Designer generating layout options:
```
Read /context/users.md, /design/principles.md, and /specs/[feature].md.
You are a senior product designer.
The PM's hypothesis is [X]. Design 3 layout options for the core user flow.
```

A PM synthesizing new research:
```
Read /context/discovery.md and /context/users.md.
Here is a new batch of user interview transcripts: [paste].
Does this research support or challenge our current hypothesis?
What should I update in the discovery context?
```

**What this changes for the PM:** Instead of being the human bottleneck who re-explains the product to every person every time, the PM becomes the architect of a shared intelligence layer. The team's AI interactions are coherent with each other. New team members get up to speed from the repo, not from meetings. When the PM updates an assumption, the whole team's next AI interaction reflects the update.

---

**Context hygiene — the rules that keep the system working:**

1. **One source of truth per topic.** If `product.md` and an old slide deck say different things about the target segment, AI will cite both. Delete or archive the old one.
2. **Dated research outputs.** Tag every research file with a date. Stale research produces stale AI outputs.
3. **Decision rationale, not just decisions.** "We chose X" is less useful than "We chose X because Y — we considered Z and rejected it for W reason."
4. **Short files over long files.** AI context windows are finite. A 5-page `product.md` is better than a 50-page one. If a file grows, split it.
5. **PM reviews shared context monthly.** Old hypotheses become unchallenged assumptions. Outdated personas mislead the team. The PM is the context gardener.

---

#### E.6 Killing Features

Shipping features is celebrated. Killing them is career risk. That's why most products accumulate features no one uses until the product is too complex to navigate and too expensive to maintain.

At L3, the PM has the tools to make the case for killing features with evidence — and the obligation to do so.

**When to kill a feature:**

- Adoption below threshold for 6+ months with no growth trend
- Maintenance cost exceeds value delivered (measured, not estimated)
- Feature contradicts the current strategy — it was built for a segment you've since de-prioritized
- Better solution exists in the product that renders this one redundant
- Security or compliance liability that isn't worth the usage

**The kill analysis process:**

1. Pull usage data: DAU/MAU for the feature, segment breakdown, trend over 12 months
2. Pull maintenance cost: bug volume, support tickets, engineering time to maintain
3. Identify affected users: who uses it, how often, for what job
4. Identify alternatives: what will those users do instead? Can we migrate them?
5. Calculate: is the maintenance cost worth the value to the remaining users?

**How to make the case internally:**
- Never frame it as "no one uses this" — frame it as "this is costing us X and delivering Y, here's the trade-off"
- Propose a migration path before announcing the kill — solutions before problems
- Give users advance notice with an alternative — don't surprise them
- Document the kill in Decision Memory with the full rationale

**AI-assisted feature kill analysis:**
```
Here is 12 months of usage data for [feature]: [paste]
Here is the maintenance history (bugs, support tickets, eng time): [paste]
Here is our current product strategy: [paste]
Build the case for killing this feature:
- Quantify the cost vs. value
- Identify which user segment would be most affected
- Suggest a migration path
- Write the user communication (announcement + alternative)
Flag anything that would change the recommendation if I'm wrong about.
```

**The emotional reality:** someone built this feature. They're still on the team. Killing it feels personal. The PM's job is to make the decision on evidence, communicate it with respect for the work that went into the feature, and move fast once the decision is made.

---

#### E.7 AI-Native Requirements — Spec Patterns for Probabilistic Systems

Traditional requirements assume deterministic behavior: "Given input X, system produces output Y." AI features break this assumption. The output is probabilistic, context-dependent, and subject to model drift.

This is not an Engineering problem to hide in implementation. It's a spec problem the PM and BA must address before Engineering starts.

**The four differences that change how you spec AI features:**

| Traditional spec | AI-native spec |
|---|---|
| Output is exact | Output is probabilistic — define acceptable range |
| Behavior is deterministic | Behavior varies by context — define evaluation criteria |
| Pass/fail testing | Eval rubric testing — define what "good enough" means |
| Version-stable | Model drift — define monitoring and re-evaluation triggers |

**Behavior over output — what this means in practice:**

Instead of: "The system shall return the top 5 matching products."
Write: "The system shall return results that a domain expert would rate as relevant to the query in ≥80% of test cases, evaluated against the attached eval rubric."

Instead of: "The summary shall contain the key points of the document."
Write: "The summary shall preserve all factual claims from the source document, omit no information that changes the meaning of a decision, and be rated as 'accurate' by a reviewer in ≥90% of test cases."

**The eval rubric — the BA/PM artifact that makes AI features testable:**

Every AI feature spec must include an evaluation rubric defining:
- What dimensions are being evaluated (accuracy, relevance, tone, completeness, safety)
- What "pass" and "fail" look like per dimension — with concrete examples
- Who evaluates (human reviewers, automated tests, or hybrid)
- What threshold triggers a re-evaluation or rollback

**Non-determinism as a spec constraint:**
If the feature has a non-deterministic output, the spec must define:
- What variance is acceptable ("results may vary but must always include X")
- What user communication is required ("AI-generated, may contain errors")
- What the fallback is if the model produces an out-of-range output

**Evaluator loops — closing the quality gap:**

After launch, AI features need ongoing evaluation, not just launch-day testing:

```
Input collection → Model output → Human/automated eval → Score vs. rubric
                                                              ↓
                                                   Below threshold → retrain / adjust prompt / flag for review
                                                   Above threshold → continue, update baseline
```

The PM owns: the rubric definition and the threshold that triggers action.
Engineering owns: the pipeline that runs the eval loop.
BA owns: translating the rubric into testable acceptance criteria.

**AI-assisted spec writing for AI features:**
```
I'm speccing an AI feature: [description]
The feature will: [what it does]
The user context: [who uses it, for what job]
Help me:
1. Write behavior-based (not output-based) acceptance criteria
2. Draft an evaluation rubric with 3-5 dimensions and pass/fail examples
3. Identify the non-determinism risks I need to address in the spec
4. Write the user disclosure copy for probabilistic outputs
5. Define what would trigger a rollback or re-evaluation post-launch
```

---

## BLOCK 1.3 — Materials and Links

### Frameworks Reference

Tiered by how often they appear in a Staff+ PM's week. Full usage guidance in the companion cheat sheet.
**T1 = must know cold | T2 = strong to have | T3 = situational**

| Tier | Framework | What it's for | Where covered |
|---|---|---|---|
| T1 | JTBD | The unit of user thinking — people hire products to do a job | 1.1.4, Deep Kata Phase 1 |
| T1 | North Star + Input Metrics | One orienting metric + 3-5 leading indicators the team can move | I.12 |
| T1 | OKRs | Outcome-driven goal setting | I.8 |
| T1 | RICE / ICE | Backlog prioritization with a defensible score | I.9 |
| T1 | AARRR (Pirate Metrics) | Funnel diagnostic — find which stage is leaking | I.12 |
| T1 | SVPG Four Risks | Value / Usability / Feasibility / Viability | 1.1.5 |
| T1 | Opportunity Solution Tree | Outcome → Opportunities → Solutions → Experiments | A.3, Deep Kata |
| T1 | Pre-mortem | Surface failure modes before committing | I.10 |
| T1 | 2-way vs 1-way door | Reversibility test for decision speed | I.10 |
| T1 | Build-Measure-Learn / MVP | Lean loop — smallest test of riskiest assumption | A.5 |
| T2 | Kano Model | Must-have / Performance / Delight classification | I.9 |
| T2 | Customer Journey Map | End-to-end touchpoints, emotions, pain points | 1.1.11 |
| T2 | HEART (Google) | UX quality metrics — Happiness, Engagement, Adoption, Retention, Task success | I.13 |
| T2 | Growth Loops | Self-reinforcing acquisition — loops compound, funnels leak | A.8a |
| T2 | Nielsen's 10 Heuristics | Usability evaluation checklist | I.13 |
| T2 | Continuous Discovery | Weekly discovery cadence (Teresa Torres) | I.6, E.1 |
| T2 | Product Trio | PM + Designer + Engineer co-discovery | 1.1.9, I.7 |
| T2 | 3-Horizon Roadmap | Now / Next / Later outcome-based planning | A.6 |
| T2 | PLG | Acquisition, activation, expansion via the product | A.8a, I.12 |
| T3 | Power/Interest Map | Stakeholder prioritization | 1.1.12 |
| T3 | Porter's Five Forces | Industry competitive structure | A.7 |
| T3 | SWOT / Ansoff | Strategic planning and growth options | A.7 |
| T3 | ICP / Beachhead Segment | GTM — who to pursue first | A.8 |
| T3 | Cost of Delay / WSJF | Prioritization when time has a real cost | I.9 |
| T3 | MoSCoW | Scope negotiation — client/consulting work | I.9 |
| T3 | Decision Memory | Structured log of product decisions with rationale | I.10, E.5 |
| T3 | BMAD Method | AI-native agentic PRD pipeline | I.5 |
| T3 | Team AI OS | Shared context repository for AI-native teams | E.5 |

### Required Reading
- Teresa Torres — *Continuous Discovery Habits*
- Marty Cagan — *Inspired*
- Eric Ries — *The Lean Startup*
- Ash Maurya — *Running Lean*
- Rob Fitzpatrick — *The Mom Test*
- Alberto Savoia — *The Right It* (pretotyping)
- Wes Bush — *Product-Led Growth*

### Companion Reference
- **PM Frameworks - The Honest Cheat Sheet** (in course folder) — tiered framework guide with Staff+ PM perspective, prioritization mistakes, reading list, and interview frameworks. Read this alongside the module theory.

### AI Tools Referenced in This Module
- Claude / Claude Code — primary AI assistant and coding tool for prototyping
- Perplexity — research and competitor monitoring
- Otter.ai / Fireflies — interview transcription
- NotebookLM — research synthesis from uploaded documents

### EPAM Internal Resources
- EPAM AI Playbook — PM section (discovery practices at scale)
- EPAM AI SDLC Maturity Model reference card (L1/L2/L3 per dimension)
- Internal approved AI tools list with access process
- Running case document (shared across all modules — use this as the basis for katas)

### Templates (attach to this module)
- PM Context Pack template (markdown)
- Problem Statement template
- Assumption Log template
- Synthetic Validation Brief template
- Discovery Pack handoff template (the carry-forward artifact format)

---

# 2 — PRACTICE

---

## BLOCK 2.1 — Kata: Wide
**For non-specialists (everyone NOT a PM/BA)**
**Goal:** Learn to collaborate with a PM effectively — what to give them, what to expect back, how to recognize good vs. bad PM output.
**Time:** ~120 min
**Audience:** Consultants, Designers, Architects, Engineers, QA, Data, Delivery Managers

---

### Kata: "Write the PM a Problem Brief"

#### Context
You've just completed your role's section in the bootcamp. You have a carry-forward artifact from your own role. Now you're going to hand it to the PM — and do it properly.

Most cross-functional tension with PMs comes from bad handoffs. The PM gets a vague request, runs the wrong discovery, and returns something that doesn't match what the team needed. This kata makes you practice the handoff from your side.

#### Your Task

Using the bootcamp's **running case**, complete the following:

**Step 1: Write a Problem Brief for the PM (45 min)**

Using the template below, write a structured brief that gives the PM everything they need to start discovery. Write it as if you're actually handing it off — not as an exercise, but as a real artifact.

```
PROBLEM BRIEF FOR PM DISCOVERY

From: [your role]
Date: [today]
Running case: [name the running case scenario]

1. BUSINESS PROBLEM (2-3 sentences)
What is the business or user problem that needs solving?
What outcome does the business want?

2. WHAT WE KNOW (bullet list)
Facts, data, constraints already established.
Include what your role has already determined.

3. WHAT WE DON'T KNOW (bullet list)
Questions the PM's discovery needs to answer.
Be specific — not "understand users" but "do enterprise users need approval workflows?"

4. CONSTRAINTS (bullet list)
Technical, timeline, compliance, budget — whatever limits the solution space.

5. SUCCESS CRITERIA
How will we know the PM's discovery was successful?
What does a good output from the PM look like for your role?

6. WHO TO TALK TO (optional but valuable)
Any users, stakeholders, or SMEs the PM should include in discovery.
```

**Step 2: Review a Sample PM Output (30 min)**

Read the sample Discovery Pack (provided in Materials). For your role, answer:
1. Does this give you what you need to start your work?
2. What's missing or unclear?
3. What would you send back as a question before starting?

Write your review as a 1-page structured response.

**Step 3: The PM Collaboration Contract (45 min)**

Draft a one-page "collaboration contract" between your role and the PM role. This is a reusable artifact — you would use this on any project with a PM.

```
PM COLLABORATION CONTRACT: [Your Role] ↔ Product Management

WHAT I SEND THE PM:
- [item 1 with format and timing]
- [item 2 with format and timing]
...

WHAT I EXPECT FROM THE PM:
- [item 1 with format and timing]
- [item 2 with format and timing]
...

HOW WE STAY ALIGNED:
- [sync cadence]
- [how discovery findings get shared with my role]
- [how my role's constraints get back into PM's spec]

HOW I KNOW DISCOVERY WAS DONE WELL:
- [signal 1]
- [signal 2]
- [red flags that tell me to push back]
```

#### Mandatory Output
Your PM Collaboration Contract — a 1-page markdown document you could reuse on any team with a PM.

#### Checklist Before Submitting
- [ ] Problem Brief is specific enough that a PM could start discovery without a call
- [ ] Collaboration Contract covers: what you send, what you expect, how to stay aligned
- [ ] You've named at least 2 red flags that would tell you PM discovery wasn't done well
- [ ] The output is in markdown, committed to your sandbox repo

---

## BLOCK 2.2 — Kata: Deep
**For PM/BA specialists**
**Goal:** Run a complete AI-native discovery cycle for the running case and produce a reusable AI Factory building block.
**Time:** ~300 min (5h — this is the core PM deliverable of the bootcamp)
**Audience:** PMs and BAs

---

### Kata: "The AI-Native Discovery Cycle"

#### Context
You are the PM on the bootcamp's running case. You've received the Problem Brief from the Consulting/SME stage. Your job: run a full discovery cycle using AI-native methods and produce a validated Discovery Pack that Design can use to start work.

This is not a simulation. The Discovery Pack you produce will be the actual carry-forward artifact. Design will use it. Make it real.

#### Your Running Case Starting Point
Open your `onboarding.md` from the 0.1 kata. Your running case scope is defined there — use it as the basis for every phase below.

Your primary input is the carry-forward artifact from Stage 1 (Consulting/SME) — a structured business brief for your running case. If Stage 1 is not yet complete, use the sample Problem Brief in Materials and proceed; sync with the Stage 1 SME when their artifact is ready.

The running case you use here must be the same one you carry through every subsequent module. Do not switch cases mid-bootcamp.

---

#### Phase 1: Problem Framing (45 min)

**Task:** Transform the raw Problem Brief into a structured Problem Statement.

A good Problem Statement has:
- A specific user segment (not "users" — a named segment with characteristics)
- A specific JTBD (what they're trying to accomplish in their work/life)
- The current friction (what makes that JTBD hard today)
- The consequence (what happens because of that friction — to the user and the business)
- The opportunity (what changes if we solve this well)

**AI-assisted process:**
1. Feed the Problem Brief to Claude with this prompt:
```
You are a senior product manager doing discovery framing.
Here is the Problem Brief I received: [paste brief]
Help me:
1. Identify the core user segment (be specific — not "enterprise users" but "Procurement Manager at 500+ person manufacturing company")
2. Write their primary JTBD in this format: "When [situation], I want to [action], so I can [outcome]"
3. Name the friction: what specifically gets in the way today?
4. Quantify the consequence: what does the friction cost (time, money, risk, morale)?
5. Frame the opportunity: what changes if friction is removed?
Ask me clarifying questions if you need more context.
```
2. Review AI output critically — push back on anything that feels generic
3. Write your final Problem Statement (1 page max) in your own words

**Deliverable:** Problem Statement doc — 1 page, committed to repo.

---

#### Phase 2: Synthetic Research (60 min)

**Task:** Validate the Problem Statement using synthetic research before running real interviews.

**Part A: Synthetic User Panel (30 min)**
1. Define 3 user personas for your running case (using the brief + your domain knowledge)
2. Run each persona through the synthetic interview prompt (see Theory Deep, Advanced section A.2)
3. Document: which personas validated the problem? Which challenged it? What new angles surfaced?

**Part B: Assumption Extraction + Stress Test (30 min)**
1. Run the assumption extraction prompt on your Problem Statement
2. Identify your top 3 risky assumptions
3. For each, document: what would disprove this assumption? What's your plan to validate it?

**Deliverable:** Synthetic Research Brief — 2-3 pages: persona responses + assumption log with validation plan.

---

#### Phase 3: Opportunity Map (30 min)

**Task:** Map the problem space — don't jump to solutions yet.

An Opportunity Map (Teresa Torres' Opportunity Solution Tree, simplified) shows:
- The **desired outcome** (what the business/user wants to achieve)
- The **opportunities** (user needs/pain points that, if addressed, move toward the outcome)
- Evidence for each opportunity (research, data, quotes)
- Priority (which opportunities are most impactful + most underserved)

**Format:**
```
OUTCOME: [1 sentence — the north star for this discovery]

OPPORTUNITY 1: [pain point or unmet need]
  Evidence: [source + specific quote or data point]
  Impact if solved: High / Medium / Low
  Currently underserved: Yes / Partially / No

OPPORTUNITY 2: [pain point or unmet need]
  Evidence: ...
  ...

OPPORTUNITY 3: ...

PRIORITY: We are pursuing Opportunity [X] because [rationale linking to evidence + strategic fit]
```

**AI-assisted process:** Feed your Problem Statement and Synthetic Research Brief to Claude and ask it to generate an initial opportunity map. You review, restructure, and add evidence. The PM makes the priority call — AI cannot do this for you.

**Deliverable:** Opportunity Map — 1 page markdown.

---

#### Phase 4: Solution Hypothesis + Prototype (75 min)

**Task:** Generate solution hypotheses, select one, build a minimal prototype to test it.

**Part A: Solution Hypothesis Generation (15 min)**
Using your prioritized opportunity, generate 3 solution hypotheses. For each:
- What solution approach does it represent?
- Which of the four risks is it most exposed to (value / usability / feasibility / viability)?
- What would make this hypothesis wrong?

Select one hypothesis to pursue. Document your selection rationale.

**Part B: Prototype Build (60 min)**
Build a functional prototype for the core interaction of your selected hypothesis.

Requirements:
- Built with Claude Code or equivalent AI coding tool
- Tests one specific user flow (the core value moment)
- Functional enough to put in front of a real user — not a mockup
- Deployed or runnable locally

**Claude Code prototype prompt template:**
```
Build a minimal functional prototype for the following product concept:
[Paste your solution hypothesis in 2-3 sentences]
Core user flow to prototype:
1. [Step 1]
2. [Step 2]
3. [Step 3]
Constraints:
- Single HTML file or simple React app
- No backend needed — mock any data
- Focus on the core interaction, not styling
- Should be testable by a non-technical user in under 5 minutes
Output: working code I can open in a browser
```

**Deliverable:** Prototype link or local file + a 1-paragraph "what I'm testing with this prototype" brief.

---

#### Phase 5: Discovery Pack Assembly (90 min)

**Task:** Assemble all outputs into the carry-forward Discovery Pack that Design will consume.

The Discovery Pack is not a summary of what you did. It is an **input document for Design** — it contains everything they need to start their work without a call.

**Discovery Pack structure:**
```
DISCOVERY PACK — [Running Case Name] — [Date]
PM: [Your name]

1. PROBLEM STATEMENT (from Phase 1)
[1 page]

2. USER RESEARCH SYNTHESIS
2a. Target segment (who we're building for)
2b. Primary JTBD (with evidence)
2c. Key pain points (with evidence + direct quotes if available)
2d. Current workarounds (what they do today instead)

3. VALIDATED OPPORTUNITY
[The prioritized opportunity from Phase 3, with evidence]

4. SOLUTION HYPOTHESIS
We believe that [solution approach] will [solve opportunity X] for [user segment] because [rationale].
We'll know we're right when [success metric].
We'll know we're wrong when [disproof condition].

5. SUCCESS METRICS
Primary metric: [what moves if this works]
Guardrail metrics: [what we must not break]

6. CONSTRAINTS FOR DESIGN
Technical: [what can't change]
Business: [pricing/packaging/support constraints]
Scope boundaries: [what's explicitly out of scope]

7. OPEN QUESTIONS
[Assumptions still unvalidated — things Design should help us answer]

8. PROTOTYPE LINK
[Link to Phase 4 prototype + what we're testing with it]
```

**AI-assisted process:** Feed all your phase outputs to Claude with this prompt:
```
You are helping a PM assemble a Discovery Pack for their Design team.
Here are the outputs from my discovery cycle:
[paste all Phase 1-4 outputs]
Assemble a Discovery Pack following this structure: [paste structure above]
Fill in each section from my materials.
Flag anything that seems thin or unsupported — I'll add evidence.
Keep it tight — the whole thing should read in 20 minutes, not 2 hours.
```
PM reviews, tightens, and owns every word.

**Deliverable:** Discovery Pack — committed to repo in markdown format. This is your carry-forward artifact.

---

#### Kata Self-Check (before submitting)

Walk through all six artifact quality criteria from the SME brief:

| Criterion | Check |
|---|---|
| Reusable in real delivery | Could you use this Discovery Pack on a real project? |
| Understandable without extra context | Can a Designer read it without asking you anything? |
| Reproducible | Is the research process documented enough that another PM could repeat it? |
| Usable by another role | Does Design get what they need? Does Engineering see constraints? |
| Contributes to the pipeline | Does this feed Stage 3 (Design) without a gap? |
| Embeddable in the AI Factory | Are the prompts and templates reusable for future discovery cycles? |

All six must be "yes" before submitting.

---

# 3 — CARRY-FORWARD

**Artifact Name:** Discovery Pack

**What it is:**
A validated product opportunity document produced by the PM at the end of the Deep Kata. Contains: Problem Statement, User Research Synthesis, Validated Opportunity, Solution Hypothesis, Success Metrics, Constraints for Design, Open Questions, and Prototype link.

**Consuming stage:** Stage 3 — Design Experience

**What Design does with it:**
- Uses the User Research Synthesis + JTBD as input for design research
- Uses the Solution Hypothesis as the design brief
- Uses the Constraints section to scope the design problem
- Uses the Prototype as a concept reference (not a spec — Design will redesign, not copy)
- Responds to Open Questions through design research

**Format:** Markdown, committed to the learner's sandbox repo.
Filename convention: `discovery-pack-[running-case-slug].md`

**Format requirements:**
- Each section is a clearly labeled H2
- Evidence is cited (source + quote, not "users said")
- Success metrics are measurable (numbers, not adjectives)
- Reads in under 20 minutes
- No appendices — if something doesn't fit in 20 minutes of reading, cut it

---

# 4 — ASSESSMENT QUESTIONS

### Knowledge Check (4-6 questions)

1. A colleague says "I don't need PM discovery for this feature — the client already told us what they want." Using the four-risk framework, explain what risks this stance ignores and what the likely consequences are.

2. What is the difference between synthetic research and real user research? Name one scenario where synthetic research is sufficient and one where it must not replace real research.

3. A PM hands you (as a Designer) a feature list and a Figma requirement to "make it look good." What does this tell you about the state of their discovery? What should you ask for instead, and why?

4. What is an Opportunity Map, and how does it differ from a product backlog or a roadmap? Why does the distinction matter in L3 delivery?

5. Describe the three-stage validation loop (Synthetic → Prototype → Live Experiment). For a B2B SaaS feature targeting enterprise procurement teams, what would each stage look like concretely?

6. You are a PM maintaining a context pack. A new engineer joins the team and asks for a product briefing. Instead of a 1-hour meeting, you send them the context pack. What should they be able to answer after reading it? What would they still need to talk to you about?

---

### Self-Reflection (1-3 questions)

1. Looking at the L3 continuous discovery rhythm described in this module, which parts are you already doing? Which parts have you been skipping — and what has that cost you in past projects?

2. Where in your current PM practice do you rely most on assumptions rather than evidence? Name one specific assumption you've been treating as fact. How would you test it using the tools from this module?

3. The module argues that AI compresses discovery time but cannot replace the PM's judgment on viability, scope trade-offs, and user segment prioritization. Where in your own work have you felt that line — where AI started producing output but something felt off? What does that signal tell you about the boundaries of AI-assisted PM work?
