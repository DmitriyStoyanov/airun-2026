---
type: module-summary
module: 1000-management
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800, 900]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-06-18
---

# Module 1000 — Delivery & Project Management · Deep summary

## In a nutshell

At L2 the manager uses AI to draft the status memo and the estimate. This Deep track is for the Delivery/Project Manager who owns one or more teams' commitment, staffing, budget, and adoption — and who has to defend that adoption to a client. The durable anchor: **AI adoption is justified only by delivery outcomes — first define the project result, then adopt the AI practices that improve it, with evidence a client or sponsor can grade.** It builds on the Wide proposal pack and runs in two parts — Part A builds the project command system, Part B turns it into an outcome-tied adoption programme — across an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Delivery Manager / Project Manager specialists — the role-holder accountable for one or more teams' delivery commitment, staffing, budget, stakeholder reporting, and adoption of working practices.
- **What the role does.** Defines the project result and client outcomes; maps stakeholders by goal, influence, and reporting need; shapes staffing scenarios as cost/speed/risk bets; reconciles commercial, scope, and release signals; runs a governed second brain and a weekly status loop; baselines AI-SDLC maturity against outcomes; designs the operating model, gates, telemetry, and Champion network; and ships a 90-day customer-benefit adoption plan.
- **Where it sits.** Bookends the lifecycle — shapes and wins the bid before any other role starts, then carries the commitment and cadence through to rollout. Consumes the carry-forward packs of Modules 100–900; hands the project command system and adoption plan to the client and to Module 1111 subagent 10.
- **The L2 → L3 shift.** From "AI drafts my status memo and estimate" to "the project runs on AI first, and adoption is run only where it improves a delivery outcome a sponsor can grade" — maturity moves only when evidence proves the delivery system changed.
- **What they don't own.** Not the spec (PROD/BA), the architecture (Architecture), the code (Engineering), or the test pyramid (QA). The DM/PM owns the *commitment* on top of that work — the dates, the dependencies, the way handoffs happen, and the adoption the team is graded on.

## Why this matters for you

The Deep path has two connected jobs: run the project with AI, then run AI adoption only where it improves that project's outcomes for the client. Adoption without a project goal is internal theatre; adoption tied to cycle time, defect escape, cost, scope control, stakeholder confidence, and go-live readiness is delivery management. You do not need to become a technical specialist — you already own scope, staffing, risks, and reporting. AI helps you gather, compare, draft, search, and reconcile those artefacts faster; the judgment stays yours: the agent drafts, you decide and sign.

![Adoption as decoration versus adoption tied to delivery outcomes — the same manager and tools compared across the starting point, what gets measured, the win claim, how the maturity score moves, and what the 90-day plan commits to.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track runs in two parts over an Intermediate → Advanced → Expert arc — Part A builds the command system, Part B turns it into an adoption programme, and Expert makes it durable. Here is each block in brief.

**Part A — AI-assisted project management (Intermediate):**

- **Project context and client results (→ K 10.D.1).** The first specialist move is not maturity scoring — it is a one-page brief naming the client objective, in/out of scope, constraints, milestones, quality gates, business value, and the bootcamp win evidence. Without it, every later adoption target is generic.
- **Stakeholder map and goals (→ K 10.D.2).** Stakeholders are a delivery field, not a contact list: decision power, expectations, concerns, success measures, preferred evidence, and escalation thresholds. AI clusters notes into likely goals; the manager decides which expectation is real, which is noise, and which conflict needs an explicit trade-off.
- **Staffing and capability scenarios (→ K 10.D.3).** A scenario changes the cost/speed/risk bet — lean, balanced, fast, specialist-heavy, partner-assisted — not just the headcount. AI turns scope, backlog, and availability into candidate scenarios; the manager chooses the bet and names the capability gap and risk.
- **Commercial, scope, and release controls.** The financial and delivery controls a PM/DM already owns — budget burn, forecast, margin, rate-card exposure, scope-change backlog, change-request ageing, release-readiness, transition actions — reconciled by AI from Jira, finance extracts, and RAID logs into one control view. Every adoption target must answer what commercial or delivery risk it reduces, visible to the sponsor before day 90.
- **Project second brain and status loop (→ K 10.D.4).** A governed project memory — decisions, assumptions, risks, stakeholder goals, status signals, reusable prompts — each with an owner, a freshness rule, and a Safe Harbor boundary. The weekly test: can it produce a status report with current facts, open decisions, risk movement, and the customer-benefit signal without re-reading six chats? MCP servers give the assistant controlled access to sources; the manager controls what enters client reporting.

**Part B — AI-maturity adoption for project outcomes (Advanced):**

- **Maturity baselining as outcome diagnosis (→ K 10.D.5).** Score the team L0–L3 across intake, plan, build, validate, handoff, and learn — each score backed by an evidence statement (artefact, telemetry, repo path, observed behaviour) and linked to the project result it threatens or improves. A baseline with no low score was not measured; one with no outcome link cannot guide adoption.
- **Operating model with checkpoints (→ K 10.D.6).** A maturity gain not wired into how a phase runs decays by the next sprint. Per phase, name the ritual, cadence, AI checkpoint, inputs, outputs, single accountable owner, rollout stage, and exit gate — the checkpoint exists because it improves a named result, not because the team wants another AI ritual.
- **Quality, risk, and Safe Harbor gates (→ K 10.D.7).** A real gate names the required check, numeric threshold, enforcement mechanism, escalation path, and AI-use authorization rule. The AI Governance at EPAM Advisory pack turns policy into delivery checks: approved tool, permitted data class, client authorization, PII removal, no credentials, and a Legal trigger when scope is unclear.
- **Telemetry and status reporting (→ K 10.D.8).** Two metric families: adoption metrics each need a denominator and a source; outcome metrics each need a baseline. The weekly report carries both, plus the customer benefit the adoption work is expected to produce — preventing the vanity trap where "adoption is up" never shows in flow, quality, cost, risk, or readiness.

**Expert — benefits plan, portfolio proof, and durable knowledge:**

- **Champion network and enablement (→ K 10.D.9).** Good practice in one person's head never spreads. A Champion network spreads it with identification criteria, enablement, a demo-and-collect cadence, a reuse log, recognition, and budgeted protected time — measured by whether another team can reuse an asset without the original author in the room.
- **The 90-day customer-benefit plan (→ K 10.D.9).** The final deliverable: target maturity per phase, the client benefit behind each target, a falsifiable evidence statement, the owner, the gate and telemetry that prove it, the review cadence, the status-report audience, and the sponsor ask. It reads like delivery management — "reduce handoff decision reopens from 4 to 1 per release," not "raise handoff maturity to L2."
- **Portfolio-scale proof.** Above one team, the same workstream needs comparable maturity scoring, shared asset libraries, and AI-cost attribution with a denominator. A second brain becomes useful at portfolio scale only when it records source, owner, freshness, and reuse — measured by cross-team consumption and outcome reuse, not library size.

![From command system to commitment — Part A builds the five working facts into one cockpit, Part B turns them into an adoption programme (baseline → operating model → gates → telemetry), the 90-day customer-benefit plan is the commitment, and Champions plus portfolio proof keep it durable.](diagrams/deep-summary-command-to-plan.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [AI costs](../000-glossary.md#ai-costs) | Spend on AI tooling and tokens, attributed at team and feature level and read as a delivery metric. |
| [AI-SDLC Maturity Framework](../000-glossary.md#ai-sdlc-maturity-framework) | The L0–L3 rubric scoring how AI-native each SDLC phase is, with evidence per score. |
| [AI Champion](../000-glossary.md#ai-champion) | The person who spreads reusable AI practice across a role; at L3 every core role has one. |
| [Decision Memory](../000-glossary.md#decision-memory) | The durable record of why a choice was made and what was rejected, answerable months later. |
| [MCP server](../000-glossary.md#mcp-server) | A service that gives an AI assistant controlled access to a source — people search, artefacts, knowledge. |
| Safe Harbor | The data-tiering rule set governing which data class may enter which AI tool, and when Legal is triggered. |
| RAID log | The register of risks, assumptions, issues, and dependencies the control view reconciles. |
| Rate-card exposure | How much margin is at risk from the blended day-rate mix on the current staffing plan. |
| Cost-to-complete | The forecast remaining spend to finish the committed scope from today. |
| Denominator | The base a metric is divided by (e.g. AI-assisted PRs ÷ total PRs) so a count can't be gamed. |

## Key takeaways

1. Define the project result before any maturity target — name the client outcome, win criteria, top stakeholders, and constraints first; an adoption plan with nothing to optimize for is theatre.
2. The command system is five working facts — project context, stakeholders, staffing, second brain, and status loop — built before a single maturity score, with commercial and release controls keeping the plan deliverable.
3. Maturity is a hypothesis, not a starting number — it moves only when evidence shows the delivery system changed, and an all-L2 baseline with no honest L1 was not measured.
4. Every AI checkpoint needs one accountable owner, a gate, and a rollout stage; "the team owns it" means no one runs it.
5. Safe Harbor lives in the gate, not in a memo — approved tool, permitted data class, client authorization, and Legal trigger are checked before client data or AI output enters delivery work.
6. Telemetry must show customer benefit, not only usage — adoption metrics carry a denominator, outcome metrics carry a baseline, and a 90-day target with no benefit evidence is a slogan.
7. The boundary stays human — which outcome defines success, which staffing bet to commit, which commercial trade-off to make, whether data is authorized, and the day-90 benefit commitment are the manager's to sign; the agent drafts, the human decides.
