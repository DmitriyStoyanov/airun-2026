---
type: module-summary
module: 1000-management
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800, 900]
time_minutes: 45
page_budget: 1.5-a4
last_reviewed: 2026-06-18
---

# Module 1000 — Delivery & Project Management · Wide Summary

## In a nutshell

Two delivery teams both call themselves "AI-native." One says so in a steering meeting — usage is high, things feel faster. The other hands over a one-page maturity profile: which SDLC phase sits at which level, the artefact behind each score, the owner closing each gap, and what the AI tooling cost per feature. That gap is the whole track: **a delivery commitment is only as strong as the evidence behind it — at L3 the three levers a manager runs (Direction, Economics, Conditions) are measured, not asserted.** Delivery & PM is the last role module before assembly, and it threads through every phase, consuming what Modules 100–900 produced. The Wide path is for the whole cohort: recognise a well-run delivery system and read its warning signs, without taking the manager's word for it.

## Role Context

- **Who it's for.** All roles. The whole cohort reads this together — the proposal pack is where every role's work meets, and anyone can end up covering the delivery-lead role with AI when no dedicated manager is in the room.
- **What the role does.** Qualifies opportunities, shapes the proposal (solution, staffing, estimate, rollout, AI-native section), commits dates and budgets, runs the governance and reporting cycle, owns adoption of AI-native practices on the team, runs lessons-learned that produce artefacts, and escalates when delivery, quality, scope, cost, or governance moves off track.
- **Where it sits.** Beside every phase rather than inside one. It receives carry-forwards from Modules 100–900, owns the cadence, the dates, and the way handoffs happen, and hands the proposal pack off to the client and to the Module 1111 assembly line.
- **The L2 → L3 shift.** At L2, AI drafts the status memo and the estimate. At L3, the proposal commits the team to a measured future state — AI costs named as a delivery metric, per-phase maturity targets a buyer can grade in six months, and the human-owned decisions named rather than implied.
- **What they don't own.** Not the spec (PROD/BA), the architecture (Architecture), the code (Engineering), or the test pyramid (QA). The DM/PM owns the *commitment* on top of that work — the dates, the dependencies, the handoffs, and the adoption the team is graded on.

## Why this matters for you

Every role works inside the system the manager runs. When it's healthy the work barely shows — risks are handled before they become crises, stakeholders stay aligned, the sprint rhythm holds. When it breaks, the damage lands on everyone: unclear scope, unresolved dependencies, commitments no one can trace. This Wide path shows what the role actually does, so that whatever your role you can recognise a well-run delivery system, name what it needs from your own work, and read the warning signs when it's failing.

![Two delivery teams contrasted — an asserted "AI-native" claim voiced in a steering meeting with no evidence behind it, a claim a buyer cannot grade, versus a measured one: a one-page maturity profile naming the SDLC phase, level, artefact, owner, and AI cost per feature that a buyer can grade in six months.](diagrams/wide-summary-asserted-vs-measured.svg)

## Topic recap

The track runs in six short blocks — here's each in brief.

- **What the role actually does (Block 1).** The daily job is a set of activities that recur every sprint, not a milestone event. Three run continuously: scope/risk/issue management (a live register scored probability × impact, not written at kick-off and forgotten), customer and stakeholder relations (a comms plan with named cadences), and delivery execution (sprint management, blocker removal, tracked actions). They interlock — a scope change arrives as a stakeholder problem that blocks a sprint, and the manager works all three at once.
- **The three levers (Block 2).** A DM/PM operates Direction (on track?), Economics (does it pay?), and Conditions (can the team work?) — and at L3 all three are measured, not claimed. Direction needs a roadmap, a status report with a go-to-green action per red item, and a maturity roadmap; Economics reads AI costs as a delivery metric and keeps contingency separate from margin; Conditions are the standards, the Champion network, and a fast onboarding path. Each depends on inputs the manager doesn't produce alone.
- **Reading the stakeholder field (Block 3).** Map stakeholders by interest × influence, not the org chart — the same title can sit in two quadrants and needs a different cadence. Name a key concern and an engagement signal per stakeholder; two missed signals in a row is the early warning, and waiting for the escalation is too late. The communication plan is the output of that map — one weekly email to everyone means the map was skipped.
- **Where AI helps, and where the human owns the call (Block 4).** AI now assists every recurring deliverable that has a template — status memos, risk surfacing, estimation drafts, RFP and proposal sections. It does not make the call on strategic direction, resourcing, escalation, performance conversations, contract changes, or portfolio risk acceptance — those travel through the human, because the failure mode is real harm to a person, a client, or a regulatory obligation. "The agent recommended it" is not a defence that survives a review.
- **How the team is graded (Block 5).** Two models sit behind every maturity claim. What gets scored: the five dimensions of the AI-SDLC Maturity Framework — AI Capabilities, Reusability, AI Champions, Performance Tracking, Daily Active Usage — each rated L1 (At Risk) → L2 (Baseline) → L3 (Frontier), read as a profile not one number, and only honest when the artefacts behind each exist. Who drives the change: three named roles — Enthusiast/Champion, Manager, Executive Sponsor — and adoption stalls when any one is missing.
- **The two-way contract (Block 6).** L3 delivery runs both ways. The manager owes the team a maturity roadmap with named owners, adoption metrics with defined denominators, AI cost in the dashboard, clear escalation paths, and a named sponsor with authority to unblock. In return every role gives back, each sprint: version-controlled carry-forwards, clear acceptance criteria, documented decisions, honest maturity evidence, and retros that produce artefacts. A manager cannot honestly claim L2 if no artefacts exist.

![The three delivery levers a DM/PM operates — Direction (on track?), Economics (does it pay?), and Conditions (can the team work?) — each with the evidence it needs and its characteristic failure mode, under the rule that at L3 all three are measured, not asserted.](diagrams/wide-summary-three-levers.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| RFP (Request for Proposal) | A buyer's formal request for a bid; the document the proposal pack answers. |
| proposal pack | The assembled bid — solution, staffing, estimate, rollout, AI-native section — reconciled into one synchronised artefact. |
| [contingency reserve](modules/000-glossary.md#contingency-reserve) | Budget held against named risks, kept as a separate line from profit margin. |
| margin | The profit line on an estimate; conflate it with contingency and the risk reserve goes invisible. |
| RAG status | A red/amber/green health rating; a colour alone, with no corrective action, isn't management. |
| go-to-green action | The named corrective step, owner, and date attached to every red item in a status report. |
| [Decision Memory](modules/000-glossary.md#decision-memory) | A written record of a decision with its alternatives and rationale, not "we agreed in a chat." |
| [AI Champion](modules/000-glossary.md#ai-champion) | The named person who pilots AI tools on a team and builds reusable assets. |

## Key takeaways

1. A maturity claim is only as good as the artefact behind it — "we're at L2" with nothing in version control collapses the moment a buyer asks for proof.
2. AI cost is a delivery metric, read beside throughput and quality; without per-team, per-feature attribution no one knows what the L2 jump cost.
3. Keep contingency and margin on separate lines — conflate them and the risk reserve goes invisible while the profit line flatters.
4. Map stakeholders by interest × influence and read engagement signals every week; a stakeholder who escalates surprised the manager first.
5. The decision still travels through the human — "the agent recommended it" is not a defence that survives a review.