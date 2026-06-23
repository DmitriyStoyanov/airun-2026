---
type: role-module
module_id: 1000
title: Delivery & Project Management
created: 2026-05-28
last_reviewed: 2026-06-18
status: review
role_focus: [delivery-manager, project-manager]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800, 900]
consumes_from: [100, 200, 300, 400, 500, 600, 700, 800, 900]
carries_forward_to: [1111]
wide_theory_minutes: 45
wide_katas_minutes: 120
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 270
total_minutes_wide_only: 225
total_minutes_with_deep: 675
tags: [delivery-management, project-management, presales, rfp, proposal, estimation, staffing, governance, risk, rollout, change-management, ai-native-delivery, carry-forward]
---

# Module 1000 — Delivery & Project Management

**Focus:** The last role module before assembly, and the one role that threads through the whole delivery lifecycle. You generate an RFP and assemble the full proposal pack a delivery lead would defend in a bid review — solution, staffing, estimate, rollout, and AI-native delivery section, reconciled into one synchronised artefact. You build it on the carry-forward artefacts every prior role produced — the briefs, specs, design, architecture, engineering, QA, data, platform, and security packs from **Modules 100–900** (each mapped to its module in §0.4 below).

**Covers the role:** Delivery Managers, Project Managers. The Wide path is for the whole cohort — the proposal pack is where every role's work meets, and anyone may cover the delivery-lead role with AI when no dedicated manager is in the room.

**Deep for:** the Delivery Manager / Project Manager specialist who runs the project command system and the adoption programme the proposal commits to.

**Total time per learner:**
- *Wide path (all learners):* 45 min Theory + 120 min Katas (8 × 15) + 60 min Final Kata ≈ 3.75h
- *Deep path (DM/PM specialists):* + ~180 min Theory + ~270 min Katas (9 × 30) ≈ +7.5h (the Final Kata is universal — done once)

In a real engagement, Delivery & PM bookends the lifecycle: the manager shapes and wins the bid before any other role starts, then carries the commitment and cadence through to rollout. That is why this module sits at the end of the course — it owns the frame the whole team delivers inside. You work the front of that arc: turn the carried-forward artefacts into an RFP, then assemble the proposal pack that wins it.

The L2 distinction is "AI drafts the status memo and the estimate"; the **L3 distinction is that the proposal commits the team to a measured future state** — **AI costs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-costs`) named as a delivery metric, per-phase maturity targets a buyer can grade in six months, and the human-owned decisions named rather than implied. On the Wide path you leave able to assemble that proposal and pressure-test the maturity claim inside it; the Deep path takes the specialist one step further — running the project with AI first, then using adoption to improve client outcomes rather than maturity for its own sake.

**Objectives**
- **Learn to do:** generate an RFP and build the full proposal pack a delivery lead would defend in a bid review.
- **Skills (role):** qualification & solution outline (with outsourcing + fresh-session review); staffing variants & estimation (risks/assumptions); rollout & change-management planning; AI-native delivery section & artefact assembly.
- **Skills (tooling):** Sheets staffing/estimate, Markdown proposal, fresh-session review.
- **Outcome:** a synchronised proposal pack (RFP → solution → staffing → estimate → plan → AI-native section), assembled from the artefacts carried forward by Modules 100–900; **the Deep path adds a project command system and a 90-day customer-benefit adoption plan.**
- **Tested by:** the Wide artefact chain + the Deep project command system / customer-benefit adoption plan + the Final Kata.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

The role this module describes belongs to whoever owns the commitment and the cadence of one or more teams — the schedule, the budget, the staffing, and the way adoption of working practices happens day to day. Common job titles:

- **Delivery Manager (DM)** — accountable for delivery commitment, budget, margin, and adoption at the engagement level; usually owns one large team or several smaller ones.
- **Project Manager (PM)** — owns one project's plan, status, risk and change at the working level; usually closer to the day-to-day than a DM.
- **Scrum Master (PM-flavoured)** — when the cadence is run by an Agile practitioner; the duties below still apply, only with different ceremonies.

If your title varies, the test is functional: if you own delivery commitment, staffing, budget, and adoption of working practices for one or more teams, this role is yours. But the Wide path is written for **everyone on the team**, not only role-holders — every other role reads it to understand what the role does and what their own work feeds it, even without ever carrying the title. DM and PM are taught together because in an AI-native team they share the same craft surface — the proposal pack, the rollout plan, the weekly status memo — and the work splits by depth of accountability, not by job title.

### 0.2 — Role description and core duties

The DM/PM owns the surface between *"we should do this engagement"* and *"the engagement delivers, the team learns, and we have evidence of both."* In observable verbs:

- **Qualifies** opportunities — fit, win themes, deal-breakers, top risks — and recommends bid / no-bid / bid-with-conditions.
- **Shapes** the proposal — solution outline (with deliberate outsourcing where capability is missing), staffing variants, estimate with separate contingency and margin, rollout plan, AI-native delivery section.
- **Commits** delivery dates and budgets; runs the governance and reporting cycle; manages **scope** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#scope-change-management`), risk, and change against the baseline.
- **Owns adoption** of AI-native delivery practices on the team: conducts evidence-based **maturity** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-sdlc-maturity-framework`) assessment, defines targets per SDLC phase, protects the Champion network, tracks AI costs.
- **Runs lessons-learned** that produce version-controlled artefacts (the L3 retro standard — not "we discussed it").
- **Escalates** when delivery, quality, scope, cost, or governance moves off track — to the client, to the executive sponsor, to legal/compliance as required.

What this role does *not* own: the spec (PROD/BA owns it), the architecture (Architecture owns it), the code (Engineering owns it), the test pyramid (QA owns it). The DM/PM owns the *commitment* on top of that work — the dates, the dependencies, the way handoffs happen, and the adoption the team is graded on.

### 0.3 — Main processes

These are the recurring processes the role runs across an engagement — the cadence the rest of the team plugs into:

- **Intake / qualification** — opportunity review · fit scoring · win-theme identification · deal-breaker call · risk surfacing.
- **Solution shaping** — high-level approach · phases with entry/exit · outsourcing decisions · assumption and dependency capture.
- **Staffing & estimation** — variants with different cost / speed / risk bets · bottom-up estimate · contingency separate from margin · risk register · assumption register.
- **Bid review & handoff** — fresh-session review of the pack · executive defence · structured handoff from presales into delivery.
- **Delivery planning** — roadmap · milestones · governance cadence (steering, sprint, retro) · change-management plan · comms plan.
- **Governance & reporting cycle** — weekly status · monthly steering · health monitoring with thresholds · go-to-green actions.
- **Risk & change cycle** — register, score, plan, monitor; change requests against the scope baseline.
- **Release & rollout** — readiness · go-live · launch comms · transition to operations.
- **Post-rollout retrospective & improvement backlog** — feedback review · root cause · lessons learned producing version-controlled artefacts.
- **Cross-cutting: AI-native adoption loop** — baseline · operating model · asset governance · quality gates · telemetry · Champion network · maturity review.

### 0.4 — Role in SDLC

DM/PM sits beside every phase rather than inside one. The DM/PM does not own implementation but does own the **cadence**, the **dates**, and the **way handoffs happen**. Receives upstream:

| From module | Carry-forward consumed |
| --- | --- |
| [100 Consulting](../100-consulting-sme/100-index.md) | **Opportunity Brief** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#opportunity-brief`) |
| [200 PROD/BA](../200-pm-ba/200-index.md) | Spec Package (PRD, **Acceptance Criteria** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`), **AI Eval Card** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`), traceability) |
| [300 Design](../300-design/300-index.md) | Journey Redesign Pack (design system + flows + usability requirements) |
| [400 Arch](../400-arch/) | Architecture Pack (decision records + capability map) |
| [500 Eng](../500-eng/) | Feature Evidence Chain (engineering feature pack + repo conventions) |
| [600 QA](../600-qa/) | Eval evidence + test pyramid + golden set |
| [700 Data](../700-data/) | Governed Data Product Pack (data product + feature definitions) |
| [800 Infra](../800-infra-oper/) | Infra requirements + gateway logs (the AI-costs source) |
| [900 Security](../900-security/) | Security evidence pack (`04-evidence.md`) |

Hands off downstream to the client and to [Module 1111](../1111-assembly-line/) subagent 10 (the role-agent the assembly line plugs in).

### 0.5 — How the role changed with AI (general)

AI assists every recurring delivery deliverable that has a template: status memos, meeting summaries, draft estimates, risk-pattern surfacing, retro analysis, dashboards, onboarding docs, weekly readouts, RFP drafting, qualification memos. The output quality jumped from "junior PM draft" to "good first pass that needs editing" in the last 18 months — and that changed where the manager's time goes (less typing, more deciding).

What did *not* change: the commitment, the accountability, the escalation call, the performance conversation, the contract negotiation, the relationship work. Those still travel through the human, because the failure mode of getting them wrong is real harm to a person, a client, or a regulatory obligation.

### 0.6 — What changed at L2 (AI-assistant)

AI is a copilot. The manager uses AI to draft status updates, summarise meetings, draft estimates, cluster and dedupe incoming risks, draft retro analysis, populate dashboard commentary, draft client emails. The team has at least one **AI Champion** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-champion`), reusable prompts and rules are shared (often in a folder, not yet always in version control), and productivity and adoption metrics are defined and measured. More than half of the team's main role deliverables are AI-assisted; daily active AI usage is above 70%.

The manager owns the **commitment, escalation, client trust, and the call on what the AI draft actually says before it goes out.** AI does not yet handle documented sub-tasks end-to-end at L2 — the team is consistent, not autonomous.

### 0.7 — What changed at L3 (AI-native)

The team operates as an AI Factory: reusable context, prompts, playbooks, rules, and agent instructions live under **version control as code**, are reviewed on a cadence, and are deprecated on a policy. **Every core role has an AI Champion.** Daily active AI usage is above 80% and the metric is read alongside artefact-creation and cross-team-consumption rates so it can't be gamed. **AI costs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-costs`) is a **delivery metric** — attributed at team and feature level, read alongside throughput and quality. Agents handle named sub-tasks with documented gates: intake triage, dependency surfacing, draft-status assembly, retro clustering. Every retro produces ≥1 version-controlled artefact. **Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) operates at portfolio scale — the manager can answer *"why are we doing it this way?"* months later, with the rationale and the rejected alternatives.

The manager's job restructures from *doing the work* to **specifying the work, reviewing the agent's output, and governing the system.** The bid is shaped to that future state — the proposal pack names target maturity per SDLC phase and how adoption will be measured, not "we'll use AI."

---

## 1 — Theory

### 1.1 — [Wide Theory](1000-wide-theory.md) (~45 min, all learners)

What the DM/PM role does · the three delivery levers (Direction, Economics, Conditions) and the evidence each needs · reading the stakeholder field · where AI helps vs. where humans stay in charge · how the team is graded (the five maturity dimensions and the three change-management roles) · the two-way contract with every role. Opens with a "before you start" recommendation for managers with beginner-level AI experience.

### 1.2 — [Deep Theory](1000-deep-theory.md) (~180 min, DM/PM specialists)

For the role-holder who runs the project and adoption programme the Wide proposal commits to: project context and client outcomes · stakeholder goals · staffing and capability scenarios · project second brain and status loop with EPAM MCP/Radar-style search where available · maturity baselining tied to project outcomes · per-phase operating model · enforced quality & risk gates, including AI-use authorization and Safe Harbor data-tiering · telemetry · Champion enablement · the 90-day customer-benefit adoption plan. Layered Intermediate → Advanced → Expert.

---

## 2 — [Materials and Links](1000-materials-links.md)

Required templates · tools by capability · internal knowledge (LEAP, AI-SDLC Maturity Framework, AI Champion Playbook) · external references (DORA, ADLC, MIT CISR, Kotter, ADKAR, Team Topologies, Accelerate, FinOps, APMP, *PMBOK*) · the three RFP scenarios + per-scenario task menu · prompt library.

---

## 3 — Practice

### 3.1 — [Wide kata series](1000-wide-katas.md) — K 10.W.1–8 (~120 min)

Eight katas, each ~15 min, that chain into one synchronised proposal pack, assembled from the artefacts carried forward by Modules 100–900. *Goal:* generate an RFP, then build the full proposal pack a delivery lead would defend in a bid review.

### 3.2 — [Deep kata series](1000-deep-katas.md) — K 10.D.1–9 (~270 min, DM/PM specialists)

Nine katas, each ~30 min, that chain into the **project command system and 90-day customer-benefit adoption plan**: project context → stakeholder map → staffing scenario → second brain and status loop → maturity baseline → operating model → Safe Harbor gates → telemetry/status → 90-day benefits plan. *Specialist outcome:* adoption that improves project outcomes a customer or sponsor can grade.

### 3.3 — [Final Kata](1000-final-kata.md) — K 10.3 (~60 min)

Specify the **Delivery PM agent** — a runnable Claude Skill or Claude Code sub-agent that takes upstream carry-forwards (Modules 100–900) plus the learner's proposal pack and produces a weekly delivery-health + AI-adoption status memo with go-to-green actions. The artefact Module 1111 subagent 10 plugs in.

---

## 4 — Carry-Forward

After completing this module you'll hold the artefacts below — the ones the assembly line (Module 1111) and your own delivery work consume downstream.

- **Artefact name:**
  - **Proposal Pack** — `07-proposal-pack.md` plus `03-staffing.xlsx` and `04-estimate.xlsx`, all assembled into one synchronised directory, built on the carried-forward artefacts of Modules 100–900.
  - **Project Command System + 90-day Benefits Plan** (Deep path) — `08-90day-benefits-plan.md` with its `00-project-context.md` → `07-telemetry-status.md` chain (project context · stakeholder map · staffing scenario · second brain and status loop · maturity baseline · operating model · Safe Harbor gates · telemetry/status), in `artefacts/1000-deep/`. The artefact a delivery lead uses to improve client outcomes through AI adoption.
  - **Final Kata:** Delivery PM agent spec — a runnable Claude Skill at `.claude/skills/delivery-pm-status/SKILL.md` or a Claude Code sub-agent at `.claude/agents/delivery-pm.md`.
- **Source:** the **Proposal Pack** is assembled by the Wide kata series (K 10.W.1–8, reconciled in K 10.W.8); the **Project Command System + 90-day Benefits Plan** by the Deep kata series (K 10.D.1–9, assembled in K 10.D.9); the **Delivery PM agent spec** in the Final Kata (K 10.3).
- **Consuming stage(s):** [Module 1111 — Assembly Line](../1111-assembly-line/) subagent 10. The agent reads the upstream artefacts and produces the weekly delivery-health + AI-adoption memo; the proposal pack is the contract frame.
- **Format:** Version-controlled directory with Markdown proposal pack, `.xlsx` staffing and estimate, and the agent/skill spec. One reference case (or one real opportunity / team) across every kata so the chain holds.
- **Engine guide target:** none ships — delivery/PR rules integrate via the `mr-creator` skill + project-local configuration (a documented gap, not a failure). The Final-Kata spec's `<!-- chain:rules:start guide="project-local" topic="Delivery + PR rules" -->` delimiter keeps the engine-consumable pattern consistent; until a dedicated guide ships, Module 1111 copies the rule sections by hand and records the one-line gap. This line is the authoritative chain mapping; the spec's delimiter attributes mirror it, and on any disagreement this line wins.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. Sprint throughput is up 15% over last quarter, **and** change-failure rate is up 8% over the same window. What does the combination indicate, why is it a risk signal rather than a success signal, and what would you investigate before concluding the team has reached L2 on AI Capabilities?
2. You're handed three staffing variants that cost different totals but staff the same roles at the same ramp. Why is that a failed variant set, and what makes a variant a genuine cost / speed / risk bet rather than a headcount change?
3. A team's AI-SDLC maturity baseline comes back graded L2 on all six SDLC phases. Why should an all-L2 baseline make you *more* sceptical rather than less, and what evidence would you require before signing off any single phase at that level?

### Self-Reflection (2 prompts)

1. Score your team L1–L3 across the six SDLC phases (intake, plan, build, validate, handoff, learn) and write one artefact-level evidence statement per score. Which evidence is weakest — and what would a sceptical programme lead attack first?
2. Look at the proposal pack you assembled. Which assumption would a sceptical bid-review director attack first, and what data would you need to close it? If you can't name the data source, that's the next thing to fix.
