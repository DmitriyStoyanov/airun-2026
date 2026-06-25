## 2 — Materials and Links

### Required Materials

**Templates the module uses (copy-paste skeletons).** Each template's full copy-paste skeleton is in the Prompt Library below, and the kata that uses it names the relevant skeleton. You copy the skeleton and fill it in during the kata — the filled-in result is the artefact you carry forward.

- **RFP skeleton** — Buyer · Decision · Objective · Scope · Constraints · Evaluation criteria with weights · Timeline · Submission rules. *(K 10.W.1 · skeleton below.)*
- **Qualification memo** (one page) — Fit score (1–5) with rationale · Win themes · Deal-breakers · Top 3 risks · Recommendation (bid / no-bid / bid with conditions). *(K 10.W.2 · skeleton below.)*
- **Solution outline** — High-level approach · 3–4 phases each with entry/exit/duration · Key assumptions · Client-side dependencies · Out-of-scope statement. Includes a deliberately outsourced capability with integration and governance plan. *(K 10.W.3 · skeleton below.)*
- **Staffing variant sheet** — One tab per variant (lean / balanced / fast). Rows: role × level × ramp-up profile × monthly capacity. Bottom row: total FTE-months + the cost / speed / risk bet the variant makes. *(K 10.W.4 · skeleton below.)*
- **Estimate sheet** — Effort per role × phase · Delivery impacts (ramp, dependencies, outsourced capability) · Contingency (separate from margin) · Margin · Risk register (likelihood × impact + active mitigation) · Assumption register · Recommended commercial model (T&M / fixed / hybrid). *(K 10.W.5 · skeleton below.)*
- **Implementation & rollout plan** — Milestones with dates · Governance cadence (steering, sprint, retro) · Change-management plan (resistance + adoption tracking + champions, not training alone) · Comms plan per audience. *(K 10.W.6 · skeleton below.)*
- **AI-native delivery section** — Target L1–L3 **maturity** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-sdlc-maturity-framework`) per SDLC phase (intake, plan, build, validate, handoff, learn) · Per-phase adoption metric · Tooling baseline · Risks · How measured. *(K 10.W.7 · skeleton below.)*
- **Proposal pack** — Executive summary · RFP response matrix · Solution · Staffing · Estimate · Plan · AI-native section · Open items log. One reconciled, internally consistent artefact. *(K 10.W.8 · skeleton below.)*

**Deep-path templates (specialists only).** The nine Deep katas (K 10.D.1–9) first build the project command system, then the 90-day customer-benefit adoption plan. Their copy-paste skeletons are in the Deep Prompt Library below, in the same fill-and-carry-forward form as the Wide templates above:

- **Project context and client-results brief** → `00-project-context.md` *(K 10.D.1 · skeleton below.)*
- **Stakeholder map** → `01-stakeholders.md` *(K 10.D.2 · skeleton below.)*
- **Staffing and capability scenario** → `02-staffing-scenario.xlsx` or `02-staffing-scenario.md` *(K 10.D.3 · skeleton below.)*
- **Project second brain and status loop** (an LLM-wiki page) → `03-command-center.md` *(K 10.D.4 · skeleton below.)*
- **Outcome-tied maturity baseline** → `04-maturity-baseline.md` *(K 10.D.5 · skeleton below.)*
- **Outcome-tied operating model** → `05-operating-model.md` *(K 10.D.6 · skeleton below.)*
- **Quality, risk, and Safe Harbor gates** → `06-gates.md` *(K 10.D.7 · skeleton below.)*
- **Telemetry and status report** → `07-telemetry-status.md` *(K 10.D.8 · skeleton below.)*
- **90-day customer-benefit adoption plan** → `08-90day-benefits-plan.md` *(K 10.D.9 · skeleton below.)*

**Tools for AI-native delivery & PM work** — pick one per row. EPAM teams confirm allow-list status against the internal Data Classification Matrix before pasting non-public material; external learners pick whichever vendor in each row they can access.

> ⚠️ **Mandatory before you paste anything.** On EPAM engagements, confirm a tool's allow-list status against the EPAM GenAI policy and the internal Data Classification Matrix **before** any non-public client material goes into it. [DIAL](https://chat.lab.epam.com/), GitHub Copilot, Office 365 Copilot and CodeMie are among the EPAM pre-approved tools; other tools take the approval path. This gate applies to every kata in the module.

| Capability | Tools | Use in this module |
|---|---|---|
| RFP / qualification / proposal drafting | Claude; ChatGPT; Gemini; Copilot | K 10.W.1–3, K 10.W.7–8 |
| Staffing & estimation spreadsheets | Google Sheets; Excel; Smartsheet | K 10.W.4–5 |
| Rollout planning & milestone diagrams | Whimsical; Miro; FigJam; Mermaid; Lucidchart | K 10.W.6 |
| Fresh-session adversarial review | A second Claude / ChatGPT tab in a clean session | K 10.W.3 |
| Delivery telemetry & cost attribution | Jira + AI; Confluence; Power BI; Looker; Tableau; FinOps platforms; the Module 800 gateway logs | K 10.W.5, K 10.W.7 (AI-costs source) |
| Asset / Skill / agent governance | Git repo (`/.claude/skills`, `/.claude/agents`, `/.claude/commands`); Cursor rules; team prompt library | K 10.3 (Final Kata) |
| Meeting capture & action management | Otter; Fireflies; Granola; Read.ai; native Teams / Zoom transcripts | §0.3 operational automation; K 10.D.4 source input |
| People, team, and knowledge discovery | EPAM Radar MCP server where available; EPAM people-search paths; Telescope; approved internal knowledge search | K 10.D.3–4 |
| Project second brain and status reporting | Confluence; Git repo; SharePoint; Jira; DIAL; approved MCP-connected sources (incl. a filesystem/Git MCP pointed at `artefacts/1000-deep/` — no EPAM licence) | K 10.D.4, K 10.D.8 |
| Maturity assessment | The [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) rubric (canonical EPAM model) | K 10.W.7 |
| Role-agent build (Final Kata) | Claude Skills; Claude Code sub-agents; OpenAI Agents SDK | K 10.3 |

### Internal Knowledge (EPAM-specific)

> 🎓 EPAM Learn: everything in this block is EPAM-internal knowledge. The LEAP **SDLC Maturity Programme** and the **Delivery Manager** playbook (linked below) are the courseware behind the module's maturity and metrics material.

- LEAP — SDLC Maturity Programme deep links (the L1–L3 rubric the AI-native section sets targets against, plus the metrics vocabulary):
  - [SDLC Maturity Program — Framework](https://leap.epam.com/sp/ai-maturity-program/framework)
  - [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)
  - [AI Adoption Journey — Phase 0 / Essential Learning](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/ai-adoption-phase0)
  - [Productivity Metrics](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/productivity-metrics)
  - [AI Adoption Measurement](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/adoption-metrics)
  - [AI Tools Cost Tracking](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/ai-tools-cost-tracking)
  - [AI Champion Playbook](https://leap.epam.com/ai-maturity-program/ai-champion-playbook)
- [EPAM AI Tools Catalog](https://telescope.epam.com/ai/search) (Telescope) — ELITEA, CodeMie, Query, DIAL.
- EPAM Radar MCP server / people and team search paths (where available) — use for candidate people, related teams, and capability discovery; validate availability, permission, and client fit before treating a result as staffing input.
- [EPAM Gen AI policy](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai) (and the [Mandatory Process Guidelines](https://kb.epam.com/spaces/EPMMACD/pages/1976786498/Mandatory+Process+Guidelines+Acceptable+use+of+AI+at+EPAM)) — pre-approved tools (DIAL, GitHub Copilot, Office 365 Copilot, CodeMie, among others) and the [Data Classification Matrix](https://kb.epam.com/spaces/EPMCORE/pages/2832496593/1.+AI-Policy).
- AI Governance at EPAM Advisory pack (curriculum repo: `./modules/1000-management/AI-Governance-at-EPAM-Advisory/`) — the Advisory unit's mandatory usage protocol: approved ecosystem, project-member input rules, Delivery Manager authorization checks, Safe Harbor data-tier matrix, and Legal consultation triggers.
- [GenAI-X Hub](https://epa.ms/AI-X-Accelerate) — internal case studies of L2 and L3 teams.
- The Module 800 (Infrastructure & Operations) gateway logs — the canonical source for AI-costs attribution at team / feature / model granularity.

### External References (Optional)

The course is self-contained — the vocabulary below is taught in-module. These two official industry references are the only external sources worth keeping on hand:

- [EPAM — Agentic Development Lifecycle (ADLC) paper](https://www.epam.com/insights/ai/blogs/agentic-development-lifecycle-explained) — the AI-native delivery lifecycle this module's maturity targets map onto.
- [DORA — State of DevOps Report](https://cloud.google.com/devops/state-of-devops) — the canonical delivery-metrics vocabulary (throughput, lead time, change-failure rate, time to restore).

### Reference Cases and task menu

Practice runs against real project material. **First choice is always your own current opportunity / team.** Otherwise pick **one** of the three RFP scenarios below and stay on it across all eight Wide katas — the artefacts only compound if the case stays fixed. Full reference-case detail lives in the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`); the three RFP scenarios below are module-1000-specific and complement, not replace, the standard cases.

#### Scenario 1 — Mid-market manufacturing modernization

**Buyer:** A €600M EU industrial-machinery manufacturer (1,200 employees across 9 EU sites).
**Decision they're making:** Replace a 14-year-old custom ERP-integration layer with a modern integration platform, plus a customer self-service portal, plus an AI assistant for sales-ops (quote generation, lead triage, order-status answers).
**Constraints:** 12-month delivery (hard — tied to expiry of legacy support contract); fixed-price commercial model preferred; GDPR-compliant; one supplier (no multi-vendor); must run on Azure (existing tenant).
**Evaluation criteria (weights):** Solution fit 35 · Price 25 · Team & references 20 · AI governance & responsible-AI approach 10 · Delivery risk 10.
**Timeline:** RFP issued day 0 · Q&A window day 14 · Proposals due day 30 · Shortlist day 45 · Defence day 60 · Award day 75 · Kickoff day 90.

#### Scenario 2 — Regional healthcare-insurer data platform

**Buyer:** A US regional health insurer (2.1M members across four states).
**Decision they're making:** Build a unified claims + customer + provider data platform with an AI fraud-detection layer (claims-anomaly scoring) and an AI-powered member-services assistant. Replaces three siloed legacy systems.
**Constraints:** HIPAA scope (PHI handling, BAA required); SOC 2 Type II in flight; phased delivery over 18 months (no Big Bang); reference customers required (must name 2 comparable insurers); blended on-shore / near-shore team; client retains IP on AI models.
**Evaluation criteria (weights):** Compliance & governance 30 · Solution fit 25 · References & past performance 20 · Price 15 · Team named in proposal 10.
**Timeline:** RFP issued day 0 · Pre-bid conference day 10 · Q&A close day 21 · Proposals due day 45 · BAFO (best and final offer) day 60 · Award day 75.

#### Scenario 3 — Consumer fintech greenfield AI product

**Buyer:** A Series-B consumer fintech (8M users, €110M ARR, growing 60% YoY).
**Decision they're making:** Build a financial-wellness AI assistant from scratch (web + iOS + Android) — coaching on spending, savings, debt, with safety-rated advice. MVP in 6 months; phased feature rollout over the following 12.
**Constraints:** Greenfield (no legacy to integrate); the assistant must not give regulated financial advice (compliance line is hard); supplier owns the build, client owns the runtime; T&M with capped MVP price preferred; founder-led buyer, fast decisions, hates boilerplate proposals.
**Evaluation criteria (weights):** Prototype quality 30 · AI safety & responsible-AI governance 25 · Time-to-market 20 · Team & culture fit 15 · Price 10.
**Timeline:** Short RFP day 0 · Bidders' day 7 · Proposals + 10-minute prototype demo day 21 · Shortlist day 28 · Onsite defence day 35 · Award day 42.

#### Role-specific task menu

When a kata says *"use a real, recurring task,"* pick from this menu — tasks the Delivery Manager / Project Manager would actually own on each scenario.

**Scenario 1 — Manufacturing modernization (DM/PM):**
- Qualify the opportunity: score fit on the 5 criteria, name the deal-breaker (fixed-price + the GDPR scope on the AI assistant pull in opposite directions — call it).
- Draft the solution outline with a deliberately outsourced capability (your shop has no Azure Integration Services depth — sub-vendor it, show integration + governance).
- Build three staffing variants (lean: 8 FTE pure on-shore; balanced: 14 FTE blended; fast: 22 FTE blended + sub-vendor) — bet a different mix of cost / speed / risk in each.
- Estimate with a 6-week ramp impact, the sub-vendor coordination cost, contingency (a 15–20% rule of thumb, not an industry norm) separate from margin, and a risk register that names the legacy-contract expiry as the critical path.
- Write the AI-native delivery section: target L2 for intake / plan / handoff in 6 months, L3 for build / validate by month 12; per-phase adoption metric.

**Scenario 2 — Healthcare-insurer data platform (DM/PM):**
- Qualify: HIPAA + a never-deployed AI fraud model + a client that wants names of staff in the proposal — score fit, name the top 3 risks, name what would be a no-bid.
- Solution outline: phased (claims first, then customer, then provider; AI fraud detection in phase 2 with eval gates); outsourced capability = the SOC 2 readiness assessment (named sub-vendor).
- Staffing: HIPAA-cleared on-shore lead + blended near-shore delivery + a named AI/ML lead (the proposal will be scored on whether this person is real).
- Estimate: split run-cost vs. build-cost; AI-costs line item for the fraud-detection inference; risk = the third state's regulator changing scope mid-flight (assumption that bounds it).
- AI-native section: per-SDLC-phase maturity with HIPAA-compliant tooling baseline (DIAL, allow-list only); adoption metric per phase; explicit "model outputs reviewed by a human before any claim is denied" gate.

**Scenario 3 — Consumer fintech (DM/PM):**
- Qualify: a founder who hates boilerplate × a regulated-advice line that's a hard compliance wall — name the deal-breaker (no, this is a bid-with-conditions: confirm advice boundaries in week 1 or no-bid).
- Solution outline: an MVP in 6 months on a pre-existing AI-assistant pattern, then a phased product roadmap; outsourced capability = the responsible-AI evaluation (sub-vendor that runs the safety eval and certifies).
- Staffing: fast variant only (founder wants speed); lean lead pod + a senior prompt engineer + a safety reviewer who has veto.
- Estimate: capped MVP (fixed) + T&M for the roadmap; AI inference cost per active user as a line; contingency on the safety-eval failing the first pass.
- AI-native section: L3 for build (the prototype is the proof) + L2 for the rest at MVP; adoption metric = % of features behind a measured safety threshold before launch.

#### Deep-path task menu (specialists only)

The Deep path does not run against the RFP scenarios above. It runs against the learner's **own real team** (or the supplied sample team — the 14-person blended ERP-modernization team in `./modules/1000-management/artefacts/1000-deep/_fallbacks/`). You score and plan a team you can name, not a prospect you are bidding for.

**Stay on one project/team across all nine Deep katas** — the artefacts only assemble into a useful command system if the project context stays fixed. **D.1–D.4 are the mandatory Monday-doable PM core; D.5–D.9 turn that context into maturity adoption tied to customer benefit.** Run them in order:

1. **Project context and client results (K 10.D.1)** *(on-ramp)* — capture objectives, constraints, scope boundaries, delivery milestones, bootcamp win evidence, and the first AI-adoption hypothesis.
2. **Stakeholder map (K 10.D.2)** *(on-ramp)* — map goals, influence, concerns, evidence needs, reporting cadence, and escalation triggers.
3. **Staffing and capability scenario (K 10.D.3)** *(on-ramp)* — compare cost / speed / risk staffing variants, capability gaps, AI-assisted work assumptions, and candidate people/team-search notes.
4. **Project second brain and status loop (K 10.D.4)** *(on-ramp)* — build the governed knowledge map, MCP/Radar search notes where available, Safe Harbor source boundaries, and weekly status-report skeleton.
5. **Outcome-tied maturity baseline (K 10.D.5)** — score the team L0–L3 across the six SDLC phases with evidence and a project-outcome link per weak phase.
6. **Outcome-tied operating model (K 10.D.6)** — per phase, name ritual, cadence, AI checkpoint, owner, rollout stage, exit gate, and project outcome improved.
7. **Quality, risk, and Safe Harbor gates (K 10.D.7)** — per phase, name required check, threshold, enforcement, escalation, AI-use authorization, and customer risk prevented.
8. **Telemetry and status report (K 10.D.8)** — define adoption and outcome metrics with denominator/source/reviewer/cadence, then wire them into a stakeholder-ready status report.
9. **90-day customer-benefit adoption plan (K 10.D.9)** — set target maturity per phase, customer benefit per target, falsifiable evidence, Champion/enablement support, status audience, 30/60/90 cadence, bootcamp win evidence, and sponsor ask.

---

### Prompt Library

Copy-paste and adapt; mark placeholders with `{{ }}`. These are the templates the theory and katas reference.

**RFP (procurement-grade skeleton)**
```
# {{BUYER}} — {{PROJECT NAME}} RFP
## Buyer & Decision
The buyer is {{BUYER}}. The decision they are making is {{DECISION}}.
## Objective
{{ONE PARAGRAPH — what success looks like for the buyer}}
## Scope
In scope: {{LIST}}. Out of scope: {{LIST}}.
## Constraints
Timeline · commercial model · regulatory · technology · sourcing.
## Evaluation criteria (with weights)
{{CRITERION}} ({{WEIGHT}}%) · ... — total 100%.
## Timeline
RFP issued · Q&A window · Proposals due · Shortlist · Defence · Award · Kickoff.
## Submission rules
Format · length · contact · channel · anything that would disqualify a response.
```

**Qualification memo (one page)**
```
# {{OPPORTUNITY}} — qualification memo
## Fit (1–5) with rationale
Capability fit: {{n}} — {{1 sentence}}
Delivery fit:   {{n}} — {{1 sentence}}
Commercial fit: {{n}} — {{1 sentence}}
Strategic fit:  {{n}} — {{1 sentence}}
## Win themes (3)
1. {{theme}} — proof: {{...}}
2. ...
## Deal-breakers (at least 1)
{{the one thing that would make us no-bid if not resolved}}
## Top 3 risks
| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
## Recommendation
Bid / no-bid / bid with conditions. One paragraph.
```

**Solution outline + fresh-session review**
```
# {{PROJECT}} — solution outline
## High-level approach (1 paragraph)
## Phases
| # | Phase | Entry | Exit | Duration |
| --- | --- | --- | --- | --- |
## Outsourced capability
We do not have {{X}} in-house. We will sub-vendor it to {{N&N}}.
Integration: {{how their work plugs into ours}}.
Governance: {{how we hold them accountable — gate, evidence, escalation}}.
## Key assumptions
## Client-side dependencies
## Out of scope
```
Then, in a **fresh AI session**, paste the outline and prompt: *"You are a sceptical bid-review director. Attack this outline. Where is it weakest? What would a competitor exploit? Name the 3 sharpest concerns, no praise."* Patch the weakest part.

**Staffing variant (per variant tab)**
```
Variant: {{LEAN / BALANCED / FAST}}
Bet:     {{the cost / speed / risk trade-off this variant makes — 1 sentence}}

| Role | Level | Month 1 | M2 | M3 | ... | Total FTE-months |
| --- | --- | --- | --- | --- | --- | --- |

Ramp-up profile: {{1 sentence — when each role starts and ramps to 100%}}
Timeline impact: {{1 sentence — what milestones this variant moves}}
```

**Estimate with impacts, risks, assumptions**
```
Estimate basis: bottom-up, role × phase, off variant {{X}}.

| Phase | Role A | Role B | ... | Total |
| --- | --- | --- | --- | --- |

Delivery impacts (separate from base effort):
- Ramp:                {{%}} of base
- Outsourced capability coordination: {{%}}
- Dependency wait:     {{%}}

Contingency: {{15–20%}} of (base + impacts).  ← NOT margin.
Margin:      {{%}} of (base + impacts + contingency).

| Risk | L | I | Mitigation (active) |
| --- | --- | --- | --- |

Assumptions (each bounds liability):
- {{1}}
- {{2}}
- ...

Recommended commercial model: T&M / fixed-price / hybrid. Rationale: {{...}}
```

**Implementation & rollout plan**
```
# {{PROJECT}} — implementation & rollout plan
## Milestones
| Milestone | Date | Entry criterion | Exit criterion | Owner |
| --- | --- | --- | --- | --- |
## Governance cadence
Steering (monthly) · Sprint (biweekly) · Retro (biweekly) — attendees + decision rights for each.
Name the executive sponsor with written authority to unblock policy / budget / escalation.
## Change management (not training alone)
- Resistance handling: {{2–3 likely scenarios + the response pattern for each}}.
- Adoption tracking:    {{2–3 behaviours that signal real adoption + how each is measured}}.
- Champion network:     {{who · role · protected time %}}.
## Stakeholder map
| Stakeholder | Interest | Influence (H/M/L) | Key concern | Engagement signal to monitor |
| --- | --- | --- | --- | --- |
## Comms plan (cadence derived from the map, not from politeness)
| Audience | What they get | Channel | Cadence | Owner |
| --- | --- | --- | --- | --- |
```

**AI-native delivery section**
```
# AI-native delivery on {{PROJECT}}
| SDLC phase | Target maturity (by month {{N}}) | Adoption metric | Tooling baseline | Key risk |
| --- | --- | --- | --- | --- |
| Intake     | L{{n}} | {{%, denominator}}  | {{tool}} | {{...}} |
| Plan       | L{{n}} | ... | ... | ... |
| Build      | L{{n}} | ... | ... | ... |
| Validate   | L{{n}} | ... | ... | ... |
| Handoff    | L{{n}} | ... | ... | ... |
| Learn      | L{{n}} | ... | ... | ... |

How measured: {{telemetry source per metric — gateway logs, Jira, version control, audit}}.
How governed: {{quality gates per phase + escalation path}}.
What is *not* automated: {{human-owned decisions named explicitly}}.
```

**Proposal pack (reconciled)**
```
# {{BUYER}} — {{PROJECT}} proposal
## Executive summary (1 page)
What we propose · why we win (3 themes) · commercial model · top risk + mitigation · team lead + 1 named reference.
## RFP response matrix
| Criterion | Weight | How we meet it | Evidence (named artefact / section) |
| --- | --- | --- | --- |
## Solution · Staffing · Estimate · Plan · AI-native section
Pull each in — link the Sheets (staffing, estimate); inline the Markdown summaries.
## Open items log
{{anything unresolved going into the bid defence}}

Reconcile before submitting: estimate matches the chosen staffing variant · plan matches the phases · AI-native tools match the budget. Patch every mismatch — staple ≠ synchronise.
```

**Weekly status memo (the agent's output — see K 10.3)**
```
# {{PROJECT}} — week of {{DATE}}
## RAG per workstream
| Workstream | RAG | Why | Action |
## Top 3 risks
## Top 3 decisions needed (this week)
## AI adoption progress
Per-phase L1–L3, evidence reference, biggest gap.
## AI costs
Spend this week · cost per feature · YTD vs. budget · alert if a threshold tripped.
```

### Deep Prompt Library (specialists)

Copy-paste and adapt; mark placeholders with `{{ }}`. These are the nine skeletons the Deep kata series (**1000-MANAGEMENT:Deep:Katas**, curriculum repo: `./modules/1000-management/1000-deep-katas.md`) builds against — one per kata, in the order they chain into the project command system and 90-day customer-benefit adoption plan. Stay on **one** project/team across all nine.

**Project context and client-results brief** *(K 10.D.1 · skeleton below)*
```
# {{PROJECT}} — project context and client-results brief
## Client objective
{{what the client needs delivered and why}}
## Business/result outcomes
| Outcome | Baseline / current signal | Target / win evidence | Source |
| --- | --- | --- | --- |
| {{e.g. go-live readiness}} | {{...}} | {{...}} | {{source}} |
## Scope boundaries
In scope: {{list}}.
Out of scope: {{list}}.
## Constraints
Timeline · commercial model · staffing · regulatory · technology · client-side dependencies.
## Delivery milestones
{{milestone}} · {{date/window}} · {{evidence}}
## Known quality/risk gates
{{gate}} · {{owner}} · {{evidence}}
## Bootcamp win evidence
{{artefact or metric that proves AI-native delivery improved this project}}
## First AI-adoption hypothesis
If we improve {{phase/practice}}, then {{client outcome}} should improve because {{reason}}.
```

**Stakeholder map** *(K 10.D.2 · skeleton below)*
```
# {{PROJECT}} — stakeholder map
| Stakeholder / role | Goal | Influence | Concern | Decision owned | Evidence they trust | Reporting cadence | Escalation trigger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{role/name}} | {{goal}} | high / medium / low | {{concern}} | {{decision}} | {{metric/demo/gate/status line}} | {{cadence}} | {{trigger}} |
```
Names without goals do not guide delivery. Every high-influence stakeholder needs an evidence line and escalation trigger.

**Staffing and capability scenario** *(K 10.D.3 · skeleton below)*
```
# {{PROJECT}} — staffing and capability scenarios
| Scenario | Roles / capacity | Capability gap | AI-assisted work assumption | Cost / speed / risk bet | People/team search notes | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| Lean | {{roles}} | {{gap}} | {{assumption}} | {{bet}} | {{Radar/MCP/manual search note + validation status}} | {{yes/no}} |
| Balanced | ... | ... | ... | ... | ... | ... |
| Fast | ... | ... | ... | ... | ... | ... |

Decision: recommend {{scenario}} because {{reason}}.
Risk accepted: {{risk}}.
```
Treat Radar/MCP or people-search output as candidate evidence until availability, permission, and client fit are validated.

**Project second brain and status loop** *(K 10.D.4 · skeleton below)*
```
---
title: {{PROJECT}} — project second brain (LLM wiki)
project_id: {{slug}}
updated: {{date}}
owners: {{role per section}}
tags: [second-brain, status-loop]
---
# {{PROJECT}} — command center (your project second brain · LLM-wiki page)
## Source map
| Source | Location | Owner | Freshness rule | Privacy / Safe Harbor boundary | Used in status? |
| --- | --- | --- | --- | --- | --- |
| {{source}} | {{path/tool}} | {{role}} | {{cadence}} | {{boundary}} | yes/no |

## MCP / Radar / knowledge-search notes
| Query | Source path | Result | Validation status | Follow-up |
| --- | --- | --- | --- | --- |
| {{query}} | {{tool/source}} | {{result}} | candidate / validated / rejected | {{next step}} |

## Weekly status-report skeleton
Delivery health · milestone movement · risk/issue movement · decisions needed · staffing/capability notes · AI-adoption signal · customer-benefit evidence · next action.

## Approved-source prompt
Draft the weekly status report using only these approved sources: {{sources}}. Flag missing or stale evidence instead of inventing it.
```

**Outcome-tied maturity baseline** *(K 10.D.5 · skeleton below)*
```
# {{TEAM / PROJECT}} — AI-SDLC maturity baseline tied to outcomes
Levels: L0 = no AI in the phase · L1 (At Risk) · L2 (Baseline) · L3 (Frontier).

| SDLC phase | Score | Evidence statement | Weak/strong signal | Project outcome affected | First adoption hypothesis |
| --- | --- | --- | --- | --- | --- |
| Intake | L{{n}} | {{artefact / repo path / telemetry line}} | {{signal}} | {{outcome}} | {{hypothesis}} |
| Plan | ... | ... | ... | ... | ... |
| Build | ... | ... | ... | ... | ... |
| Validate | ... | ... | ... | ... | ... |
| Handoff | ... | ... | ... | ... | ... |
| Learn | ... | ... | ... | ... | ... |

Two weakest phases: {{phase}} and {{phase}}.
At least one L0/L1 unless evidence proves otherwise: {{phase}} — {{evidence}}.
```

**Outcome-tied operating model** *(K 10.D.6 · skeleton below)*
```
# {{TEAM}} — per-phase AI operating model
| SDLC phase | Ritual | Cadence | AI checkpoint (+ gate) | Inputs | Outputs | Owner | Rollout stage | Exit gate | Project outcome improved |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Intake | {{ritual}} | {{cadence}} | {{checkpoint}} | {{input}} | {{output}} | {{one role}} | pilot / expand / standardize | {{evidence}} | {{outcome}} |
```
One accountable role per checkpoint. A checkpoint with no project outcome is adoption theatre.

**Quality, risk, and Safe Harbor gates** *(K 10.D.7 · skeleton below)*
```
# {{TEAM}} — quality, risk, and Safe Harbor gates
| Phase gate | Required check | Numeric threshold | Enforcement mechanism | Escalation path | AI-use authorization row | Customer risk prevented |
| --- | --- | --- | --- | --- | --- | --- |
| {{phase}} | {{check}} | {{threshold}} | CI / review / signoff | {{decider}} | {{approved tool · data class · client authorization source · Legal trigger}} | {{risk}} |

## Safe Harbor rules
Public/Internal · Confidential · Strictly Confidential · PII · credentials/secrets · source code — permitted handling, authorization required, Legal trigger.
```

**Telemetry and status report** *(K 10.D.8 · skeleton below)*
```
# {{PROJECT}} — telemetry and weekly status
## Adoption metrics
| Metric | Denominator | Source | Reviewer | Cadence | Stakeholder |
| --- | --- | --- | --- | --- | --- |
| {{metric}} | {{denominator}} | {{source}} | {{role}} | {{cadence}} | {{stakeholder}} |

## Outcome metrics
| Metric | Baseline | Target / movement | Source | Reviewer | Cadence | Customer benefit |
| --- | --- | --- | --- | --- | --- | --- |
| {{metric}} | {{baseline}} | {{target}} | {{source}} | {{role}} | {{cadence}} | {{benefit}} |

## Weekly status report
Health · movement since last report · risks/issues · decisions needed · AI-adoption signal · customer-benefit evidence · next action.
```

**90-day customer-benefit adoption plan** *(K 10.D.9 · skeleton below)*
```
# {{PROJECT}} — 90-day customer-benefit AI adoption plan
| SDLC phase | Current maturity | Day-90 target | Customer benefit | Falsifiable evidence | Owner | Gate / telemetry proof | Champion or enablement support | Status audience |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{phase}} | L{{n}} | L{{n}} | {{benefit}} | {{artefact + metric + threshold}} | {{role}} | {{gate + metric}} | {{support}} | {{stakeholder}} |

## 30/60/90 review cadence
Day 30: {{evidence}}.
Day 60: {{evidence}}.
Day 90: {{evidence}}.

## Bootcamp win evidence
{{artefact / metric / demo that proves the learning outcome}}

## Sponsor ask
{{funding, policy, staffing, decision, or escalation needed}}
```
Every target needs customer benefit and falsifiable evidence. A maturity target with no benefit is internal theatre.
