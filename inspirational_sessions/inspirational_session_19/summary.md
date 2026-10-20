# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #19 — Summary

**Date:** 14 October 2026 · **Session:** Inspirational Session #19: Team Demo (Week 19 of AI/Run Mission 2026) · **Duration:** ~40 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Vishal Tyagi (Lead Software Engineer) and Kartikeya Sharma (Software Architect) — .exe, also called Turbo Flux, 0277-COXA-CIDA · Saken Alimbayev (Engineering Manager I) and Serhii Yukhymyk (Project Manager) — InnovateNext, 0162-PHME-CMS · Narasimharaju Datla (Lead Software Engineer) and Ankan Banerjee (Senior Software Engineer) — Team Healers and ITT, 0894-EBS-RDA
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal). The recording labels speakers only as "Speaker 1–6". The names above come from the deck and from the hand-overs between speakers. The host is addressed as "Maxim" in the recording and is taken to be Maksim Ramanau, who hosted earlier sessions; the deck does not name him. Narasimharaju Datla is addressed as "Raju". Kartikeya Sharma and Serhii Yukhymyk are on the deck but did not speak. One short turn ("Speaker 6") could not be attributed.

## TL;DR
Three teams showed AI factories in which agents do the work of each stage and a person approves every move to the next stage. **.exe (Turbo Flux)** runs a five-stage pipeline of BMAD skills that takes a Rally story to a reviewed pull request for a shared Cox Automotive component. Its build cost **$404.61 at list price for 49 sessions (about $58 per story)**, and the team calculates that AI saves **$5,344 per sprint, or $128K a year**, mostly because **caching and model routing cut the token bill by 88%**. **InnovateNext** uses separate BA, QA and Dev agents in ELITEA on a Philips CMS rebuild; **100% of PRs get an AI code review and all test cases come from the QA agent**, and its next step is an orchestrator that connects the agents. **Team Healers and ITT** runs a gated pipeline for EBSCO that takes feature text through breakdown, build, security audit and review; over 8 sprints, **velocity rose 20.7%, code review lead time fell 36.8% and production defects fell 65%**. On the program side, **only 18 qualifying teams are still waiting for an AI coach** (down from almost 200), and the **Milestone 2 submission window opens on 15 November 2026**.

## Context
This was the nineteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program in which teams build AI-native delivery systems. It ran on 14 October 2026, four weeks into **Milestone 2** (teamwork and scaling, 16 September to November 2026). The Milestone 1 mid-checkpoint window (15–30 September 2026) had closed two weeks before. The Grand Final and winners' award follow in December 2026.

The session had four parts:
1. Maksim Ramanau on program status: Milestone 1 feedback, Milestone 2 dates, AI coach coverage, the winning criteria, the Coach Consulting Service, self-study progress and the focus for week 19.
2. The first team demo: Vishal Tyagi on a five-stage BMAD pipeline for the Bridge Support Menu at Cox Automotive.
3. The second team demo: Saken Alimbayev on BA, QA and Dev agents in ELITEA for the Philips CMS rebuild.
4. The third team demo: Narasimharaju Datla and Ankan Banerjee on the Agent SDLC Runner for EBSCO.

This was the third of ten weekly sessions announced in Session 16, each with three team demo slots, running until 2 December 2026. The host said only a few demo slots are left. Audience questions for the first team were posted in the Q&A chat; none were read out in the recording.

## Core message
All three teams let agents do the work inside a stage — planning, writing code, writing tests, reviewing — and keep a person at every transition between stages. Vishal Tyagi stated the rule as "AI drives the stage, and a person authorizes the move." InnovateNext's agents "never approve or merge", and in the Healers pipeline "nothing advances without a click." Each team's next step is to remove some of the manual hand-offs carefully: .exe wants one unattended move in non-production only, InnovateNext wants an orchestrator that still keeps a person at each gate, and Healers wants new execution modes that keep the gates.

The teams were also clear about what their numbers do not prove. .exe has no pre-AI baseline and reports list-price cost, not cash. InnovateNext has no baseline for defects, cycle time or hours saved. Healers has a small sample of 8 sprints, and its token-cost savings are estimates.

## Key points

**Program status (Maksim Ramanau; deck figures dated 14 October 2026)**
- **No feedback on Milestone 1 is normal.** If the org team has not contacted your team, there are no issues with your submission.
- **Milestone 2 dates (host, as transcribed):** the deadline is "November 3"; the submission window opens on **15 November 2026**, "giving you around two weeks to submit". **Artifact requirements will be published in early November.** Submit as early as possible after the window opens, so the org team has time to review and ask for clarifications. The two dates as transcribed conflict; see *Open questions*.
- **New teams:** use the Quick Start Guide to plan the next steps. **Teams with a working AI factory:** schedule demos, gather feedback, explore wider adoption, and publish reusable artifacts to AI Marketplace.
- **1,474 teams (−11 since last week)**, with **8,765 people on a team (−8)** and an **average team size of 6.6**. The average is 9,798 team memberships divided by 1,474 teams; 496 people belong to more than one team.
- **10,558 registered participants are not on a team (+12).**
- **Team size breakdown:** 145 teams with one person (9.8%), 102 with two (6.9%), 127 with three (8.6%), and **1,100 teams (74.6%, +0.1 pp) with four or more members** — the size that qualifies a team for a dedicated AI coach.
- **AI coach coverage:** 1,100 qualifying teams, **171 coaches**, **1,082 teams with a coach assigned** and **18 teams without one**.
- **The host said 11 new coaches joined since last week,** and the gap almost closed: last week almost 200 qualifying teams were waiting for a coach, now 18. If your team qualifies but has no coach yet, tell the org team.
- **Self-study:** 12,450 people have started the course; **1,462 have completed the full course**, **45 more than last week**. **533 of 1,474 teams (36.2%)** have at least one member who has completed it.
- **To be eligible to win, at least one member of the team must finish the full self-study course.**

**Winning criteria (Maksim Ramanau; deck)**
- **The official winning criteria are published.** The host said they are a good starting point while the org team prepares the Milestone 2 artifact requirements. Use them to check where your team stands.
- **Three mandatory criteria to qualify:**
  1. The team has moved to an AI factory delivery approach in production.
  2. The team has confirmed and measured its impact and its AI cost.
  3. Milestones 1 and 2 were submitted on time.
- **All three must be met before any additional points count.**
- **Additional points (host):** wider adoption, publishing reusable artifacts, and business impact.

**Coach Consulting Service (Maksim Ramanau; deck)**
- **For teams still waiting for an AI coach, or teams that do not qualify for a dedicated coach.**
- **What you get:** a one-time consultation with an AI coach to discuss a challenge, get recommendations and agree practical next steps for your AI factory.
- **How to ask:** fill in the form with (1) your team code, which you find in LEAP, and (2) the topic or challenge you want to discuss. The org team matches requests by coach expertise and availability.

**Week 19 focus (Maksim Ramanau; deck)**
- **Keep building and scaling your AI factories.**
- **Revisit the winning criteria with your team and set priorities** for the coming weeks.
- **Keep a regular rhythm:** block recurring time for team sessions, and agree each week on a concrete outcome and who will work on what.

**.exe (Turbo Flux) — the project and the problem (Vishal Tyagi; deck)**
- **The client is Cox Automotive,** which makes dealer and consumer software. The team has four people and started the repository in May 2026.
- **They build the Bridge Support Menu,** the help component in the Bridge Bar. Vishal Tyagi called it the most critical component, because it appears across all Cox products.
- **The hard part is not writing the change but proving it is safe.** The component has **eight hard rules, enforced in CI**, and nobody holds all eight in their head. Before the pipeline, an engineer re-read the ADRs, re-derived the rules and checked the diff by hand.
- **Scale (deck, May–July 2026):** 9 weeks, 4 people, **20 Rally stories and 128 merged PRs**, and each one had to prove itself. (The talk said 29 stories and 126 PRs; see *Open questions*.)
- **The team presents the pipeline as an AI factory that other teams can plug into their own workflows.**

**.exe — how it works (Vishal Tyagi; deck)**
- **Five stages, each one a BMAD skill run as a command, with 15 named agents in total.** The deck's rule: AI drives the stage; a person authorizes the move.
  1. **Intake** (Haiku; `bmad-rally-intake`) — pulls the Rally story, its objective and its acceptance criteria in Gherkin over MCP, and saves a snapshot. Nothing later in the run asks Rally again: one story, one version for the whole run. **Human gate:** a person confirms the story is in scope.
  2. **Planning spec** (Opus) — three agents write one plan together: *Mary* (business analyst, acting as product owner; checks the story against the PRD and architecture), *Winston* (system architect; lists the files to touch, using a knowledge graph of the code) and *Murat* (test architect; a risk-based test strategy and fixtures). *Sally*, a UX designer agent, joins only when the story has a Figma link — the AI makes that call. A self-validation loop re-reads the plan and fills gaps. **Gate:** proceed, or "blocked" stops the run.
  3. **Story creation** (Sonnet) — Winston, Amelia and Murat review whether the plan is ready to build and give architecture, development and test verdicts. The story file lists tasks and subtasks, each tagged with the acceptance criterion it answers. The verdicts are written back to Rally over MCP. **Human:** the Rally state stays owned by a person.
  4. **Implementation** (Sonnet; `bmad-dev-story`) — *Amelia*, the developer agent, works red–green–refactor. It writes the code, an audit rule, an ESLint rule, tests and docs, then runs the tests, reads the failures, edits and runs again, with **no person between iterations**. A test-architect suite of 8 skills supports it. **Gate:** six CI steps (deck); the talk named lint, type check, coverage, build and audit. The audit runs after the build on purpose, because code can compile and still break one of the eight rules.
  5. **Adversarial review** (Sonnet and Opus; `bmad-code-review`) — *Blind Hunter* sees only the code change, with no plan and no context, "so it cannot talk itself into agreeing"; *Edge Case Hunter* checks every branch and boundary; *Acceptance Auditor* checks the diff against the Gherkin acceptance criteria; *ARGUS* guards security, performance and architecture. Then a PR is raised. **Human:** two approvals, and no automatic merge.
- **Systems touched (deck):** Rally WSAPI and the cai-mcp gateway; a graphify knowledge graph, `project-context.md` and the eight hard rules; `rally-mapping.yaml`; Vitest with happy-dom and Playwright; `audit.mjs` and `pr-check-component.yaml`; Veracode, Codecov, jscpd and knip; and a two-tier Terraform → CloudFront → NR deployment.
- **Every output is a file in the repository, not a chat log** — the plan, the corrections and the review findings can all be opened later.

**.exe — outcomes (deck and Vishal Tyagi)**
- **Every AI session writes its own cost to a ledger file** (`cost-ledger.jsonl`). Figures for May–July 2026, at **list-price equivalent, not cash** — the team pays flat seat licenses:

| Measure | Value | Evidence (deck) |
|---|---|---|
| Total AI cost, 49 sessions over 11 active days | **$404.61** | Cost ledger |
| Share of cost attributed to a story (from the branch name) | 85.2% | Cost ledger |
| Cost per story, overhead included (7 stories) | **$57.80** | Observed, cost ledger |
| Cost per engineer-day | ≈ $21 | Derived: $57.80 ÷ 2.7 active days per story |
| Committed vs delivered | **24 points → 24 points** | Observed, Rally 2026Q2-4 board |
| Tokens read from cache | **94.8% of 468M** | Cost ledger |
| Unattended stage move | None today; target is a non-production auto-fix | Proposed next step, not built |

- **Why a story costs about $58 (deck):** 94.8% of tokens are cache reads. The AI re-reads the same project rules again and again, and cached reading costs a fraction of the normal price.
- **What this does not prove (deck):** the cost is list-price equivalent, not cash, and there is no pre-AI baseline to compare against.

**.exe — return on AI (deck and Vishal Tyagi; Sprint 2026Q3-4, 3-engineer team, token figures are actuals, licenses excluded)**

| Box | Line | Value |
|---|---|---|
| **1. People** | Team cost per sprint ($36K a month ÷ 2 sprints) | $18K |
| | Cost per story point ($18K ÷ 24 SP: 8 stories × 3 SP) | $750 |
| | Cost without AI (8 stories × 4 SP = 32 SP × $750) | $24K |
| | Human saving ($24K − $18K) | $6,000 |
| | **Net saving per sprint** (after the AI bill) | **$5,344** |
| **2. AI bill** | Token volume (1,015M cache read · 33M write · 6M output) | 1.05B |
| | Model mix by tokens | ~61% Opus 5 / 4.8 · ~39% Sonnet 5 |
| | Cache hit rate (1,015M of 1,015.6M input tokens) | 100% |
| | Effective rate ($656 ÷ 1,054M tokens) | $0.62 per million |
| | **Actual token cost** | **$656** |
| **3. Tokenomics** | Without tokenomics (same tokens, no cache, all Opus 5) | $5,385 |
| | Saved per sprint (caching $4,527 + routing $202) | $4,729 |
| | Saved per year ($4,729 × 24 sprints) | $113K |
| | Next: Opus 5.5 + Haiku, projected cost per sprint (−40%) | $395 |
| | **Cost avoided** | **−88%** |

- **Headline claims (deck):** cost per story −22%; the same team ships 33% more, which over a year is **+48 stories and $128K net saving**; tokens are **under 4% of team cost** ($656 of AI spend unlocked $6,000 of engineering capacity).
- **Tokenomics is what makes AI pay.** Without caching and model routing the AI bill would be about $5,400, and the net saving would drop from $5.3K to $0.6K per sprint.
- **Achieved (deck):** +33% throughput; agents delivered 16 of 24 story points (67%); 100% cache hit on more than 1B tokens; model routing live.
- **Assumptions (deck footnote):** the 4-SP-per-story baseline without AI is a team estimate. The without-tokenomics figure and the projection use list prices; Opus 4.8 is priced as Opus 5; the token split is calibrated to the $656 bill; the projection moves all Opus use to Opus 5.5 and half of Sonnet use to Haiku.

**.exe — next steps (deck; owner Vishal Tyagi)**
- **The goal is to cross one stage edge without a person, in non-production.** Today every move between stages needs a person, so when CI goes red overnight nothing happens until morning.
  1. **Non-production CI failure → auto-fix agent → re-test** (next sprint). Done when a seeded red build goes green with no person involved, inside a spend cap.
  2. **A cycle-time baseline from a Cox repository that does not use AI** (before the next demo). Done when a measured non-AI number fills the baseline gap on the outcomes slide.
  3. **Model routing to Opus 5.5 and Haiku** (next sprint). Done when the cost per sprint lands near $395, a 40% cut, with no regression.
- **The lesson behind item 1 (deck):** the AI once re-scoped a story to redo work that was already merged to main. A person running `git fetch` caught it. The team added that check to the agent's standing rules (the demo route now includes a "scope checked against main" step), and this is why item 1 runs in non-production only.
- **What the team needs:** a Cox repository that does not use AI, to measure cycle time, and an agreed spend ceiling.

**InnovateNext — the project and the problem (Saken Alimbayev; deck)**
- **The team is rebuilding the Philips CMS platform** from Adobe Experience Manager (AEM) to ContentStack. In the talk the team called itself Team Philips Medical.
- **The challenge is a very large scope against a very aggressive timeline.** The client's two biggest problems are quality and time to market.
- **The team used AI from day one** — not to cut scope or quality, but to deliver faster without giving up either.
- **Where they are today:** BA, QA and Dev agents already run in EPAM ELITEA, but each works alone, and a person carries the work from one agent to the next by hand. Closing that gap is the team's goal for the mission.

**InnovateNext — how it works (Saken Alimbayev; deck)**
- **One story passes through several agents, with a person at every gate.** Each agent drafts one SDLC artifact into Azure DevOps, and people approve every output.
  1. **BA agent** — the business analyst gives it a high-level requirement; it produces a user story in Azure DevOps with links and subtasks.
  2. **QA agent** — the QA engineer gives it the story ID; it writes test cases, BDD scenarios and an accessibility (A11y) checklist and publishes them to the test plan.
  3. **Dev agents** — an *Implementor* agent, added during AI/Run Mission 2026, takes the same story ID and can start in parallel with QA; it produces a pull request. A PR webhook starts a review agent that comments on the PR and proposes fixes.
- **Boundary (deck): agents never approve or merge.** The BA, the QA engineer and the developer approve each output, and the developer accepts or rejects each review finding.
- **The missing piece is an orchestrator.** Today people make the hand-offs between agents; that is what the team will build next.

**InnovateNext — outcomes (deck and Saken Alimbayev)**
- **The project started AI-native,** and coverage is visible in Azure DevOps through AI tags.

| Measure | Value | Evidence (deck) |
|---|---|---|
| Pull requests with AI code review (sprints 31 to 39) | **100%** | Observed: an ELITEA tag on each review comment; review enforced by PR policy |
| Test cases written by the QA agent | **All test cases on the project,** from the start | Observed: team statement and Azure DevOps AI tags |
| Review comments accepted by developers | **About 80%** | Estimate: Azure DevOps comment resolution; the split is still being counted |

- **What the team cannot claim yet:** there is no baseline for the defect backlog, cycle time or hours saved, so it does not claim an improvement today. Setting that baseline is part of the next step. The deck adds that the backlog size and baseline period are not yet recorded (source: the team's Milestone 1 record, 1 September 2026).
- **What they learned:** start with the big picture. Draw the full factory before writing a single agent, then break it into the smallest deliverable pieces.

**InnovateNext — next steps (deck)**
1. **Build the orchestrator for one story** (Saken Alimbayev, within two months — by about mid-December 2026). Done when one story runs from requirement to reviewed PR with no manual hand-off and a human approval at each gate.
2. **Adoption by other teams** (Serhii Yukhymyk, November–December 2026). Done when the factory is scaled across the Philips account so other teams can use it.
3. **Publish the factory to EPAM's AI Assets Marketplace** (Saken Alimbayev, November–December 2026). Done when client-anonymized artifacts are published and others can reuse them.
- **What the team needs:** Philips's approval to publish the case study.

**Team Healers and ITT — the project and the problem (Narasimharaju Datla; deck)**
- **The client is EBSCO; the account is EBS-RDA,** with delivery teams in India. The pipeline is called the **Agent SDLC Runner**. The host's introduction described it as coordinating more than 20 specialized agents across planning, story breakdown, development, code review, testing, security validation and documentation, across React, Node.js and Java.
- **Developers lose hours switching tools.** One feature means moving context by hand across Rally, Confluence, GitHub and VS Code.
- **Review and security come late.** Code review happens after the code is written and takes several rounds; security audits often happen after the code is merged to master, which causes rework.
- **The goal is to run these checks before the code reaches review or master.** The deck notes that the account context comes from the team's L3 case presentation, and no time study per engineer was supplied.

**Team Healers and ITT — how it works (Narasimharaju Datla, Ankan Banerjee; deck)**
- **One pipeline from feature text to gate-approved code.** An engineer submits feature text or a file. An orchestrator routes a seven-phase flow, picking the skill or agent that suits the task:
  - *Gate 0* (entry) → **Stage 1, breakdown:** a plan and user stories → *Gate 1* (plan)
  - **Stage 2, build:** code for each story → *Gate 2* (code)
  - **Stage 2.5, security audit** by a specialist agent → *Gate 2.5* (audit)
  - **Stage 3, review** by a senior reviewer agent → *Gate 3*, then the engineer accepts at *Gate 4*.
- **Boundary (deck): only the build and the routing are automated.** Every gate is a human click: approve, revise or abort.
- **Stages are iterative.** The user can send any stage back until satisfied with the result.

**Team Healers and ITT — outcomes (deck and Narasimharaju Datla)**
- **The workflow has been in place for about three months.** The deck compares 5 sprints after AI with 3 baseline sprints, measured from Rally, cycle-time and code-review systems:

| Measure | Before (3 sprints) | After (5 sprints) | Evidence (deck) |
|---|---|---|---|
| Velocity | 78.47 SP per sprint | **94.71 SP (+20.7%)** | Observed, Rally |
| Code review lead time | 6.33 hours | **4.00 hours (−36.8%)** | Observed, same 8 sprints |
| Production defects | 1.33 per sprint | **0.47 per sprint (−65%)** | Observed, same 8 sprints |

- **Review acceptance was 100% in both periods,** so the team concludes that speed did not cost quality (deck).
- **In the talk:** static code analysis metrics also improved substantially. Figures for human effort saved are being collected and should be shown in future presentations.
- **What this does not prove (deck):** the sample is small (8 sprints); token-cost savings are estimates not yet measured against a baseline; and AI spend is not the same as human effort saved.

**Team Healers and ITT — next steps (deck)**
1. **Use knowledge graphs to reuse context better** (October 2026). Done when the same feature uses fewer tokens per story. In the talk: Graphify is already in place, and the team is extending it to other skills, agents and pipelines, and to other teams.
2. **Add execution modes for more autonomy** (November 2026). Done when one feature runs in a new mode with the gates kept. In the talk: modes that can automate some manual reviews at the gates where needed.
3. **Reduce re-tokenization of generated context** (continuous). Done when token cost per stage is measured before and after.
- **What the team needs:** feedback and guidance that can improve its cost efficiency.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **16 September – November 2026** | Milestone 2 (teamwork and scaling). Teams scale their solutions and submit them for the Grand Final. |
| **October 2026** | Healers: knowledge graphs for context reuse. .exe: next-sprint items (non-production auto-fix agent, Opus 5.5 + Haiku routing). |
| **Before .exe's next demo** | .exe: a cycle-time baseline from a Cox repository that does not use AI. |
| **Early November 2026** | Milestone 2 artifact requirements published. |
| **"November 3" (as transcribed)** | Milestone 2 deadline, as the host's words were transcribed. It conflicts with the window below; see *Open questions*. |
| **15 November 2026** | Milestone 2 submission window opens (host: "around two weeks to submit"). |
| **November 2026** | Healers: execution modes for more autonomy. |
| **November – December 2026** | InnovateNext: adoption by other Philips teams; factory published to AI Assets Marketplace. |
| **By about mid-December 2026** | InnovateNext: orchestrator for one story ("within two months"). |
| **To 2 December 2026** | Remaining weekly sessions with team demo slots; only a few slots are left. |
| **December 2026** | Grand Final and winners' award. |
| **Wednesday 21 October 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **Eligibility:** at least one team member must finish the full self-study course; no new date was given in this session.

## Action items
- **All teams** — read the [winning criteria](https://epa.ms/ai-run-2026-win-criteria) with your team, check where you stand against the three mandatory criteria (AI factory in production, measured impact and AI cost, both milestones on time), and set priorities for the coming weeks.
- **All teams** — prepare for Milestone 2: watch for the artifact requirements in early November, and submit as early as possible after the window opens on 15 November 2026.
- **All teams** — make sure **at least one member finishes the full self-study course**, or the team cannot win.
- **All teams** — keep a regular rhythm: block recurring time for team sessions, and agree each week on a concrete outcome and who will work on what.
- **Teams with a working AI factory** — schedule demos, gather feedback, explore wider adoption, and publish reusable artifacts to AI Marketplace.
- **New participants and new teams** — use the [Quick Start Guide](https://epa.ms/internal/ai-run-2026-101-guide) to plan your next steps.
- **Qualifying teams (four or more members) without an assigned AI coach** — tell the org team, and they will resolve it.
- **Teams waiting for an AI coach, or teams that do not qualify for one** — request a one-time consultation through the [Coach Consulting Service form](https://epa.ms/ai-run-26-coach-consulting-service). Have your team code from LEAP and a short description of your topic ready.
- **Teams that did not hear back about Milestone 1** — no action needed; no contact means no issues with your submission.
- **Participants without a team** — find teammates with [the team finder](https://epa.ms/ai-run-26-teams).
- **Teams that want to demo** — book a slot through your AI coach, or contact the org team directly if you have no coach. Only a few slots are left.
- **Anyone with ideas on token-cost efficiency** — Team Healers and ITT asked for feedback and guidance.

## Notable details
- **The .exe demo was a recorded terminal session** for story US2028002, cut to 5 minutes 18 seconds. The deck's route: Rally intake, then planning (0:00); scope checked against main (0:43); story file, then implementation (1:35); adversarial review, with two findings fixed (3:30).
- **Real run times in the .exe demo (talk):**
  - Intake needed no typing from the developer; the story already had five acceptance criteria in Gherkin, and the snapshot froze its state ("In Progress") on 6 July.
  - Planning took about 15 minutes. Sally, the UX agent, stayed out because the story had no Figma link.
  - Story creation took about 10 minutes and wrote the implementation spec into the repository.
  - Implementation took more than an hour and changed close to 50 files.
  - Code review took about 30 minutes; Vishal Tyagi said it applied 16 patches and added several new files, and everything ended green.
- **Vishal Tyagi called the closed test-and-fix loop "what people mean by agentic"** — it is the one part of the pipeline that runs with no person in it.
- **The factory code is available to clone,** according to Vishal Tyagi, through a link "in the artifact". The link is not in the deck.
- **The InnovateNext demo was a guided walkthrough in ELITEA's playback mode,** not a live run (6 minutes 30 seconds on the deck):
  - *BA agent:* the analyst types a "create wiki" command linked to the high-level requirement. The agent proposed three user stories; the analyst picked one ("create wiki for user story number one") and got a skeleton with a definition, high-level technical details and acceptance criteria. The analyst refined it with feedback (for example, naming the page the component goes on), typed "approved", and the agent created the Azure DevOps ticket. Further commands created subtasks for development, QA and automated QA, so the story meets the definition of ready.
  - *QA agent:* the QA engineer types "create test case" with the story ID. The agent writes test cases, BDD scenarios and an accessibility checklist; the automated-QA team later reuses the BDD scenarios. After editing, the engineer types "approved" with the plan ID and suite ID, and the agent creates the test cases and links them to the Azure DevOps test plan.
  - *Dev Implementor agent:* takes the story ID, reads the requirements, acceptance criteria and constraints, and first drafts a plan for the developer to correct and approve. Then it implements and opens a PR. Its output is a dev delivery report: story ID, branches, changed files, how each acceptance criterion was covered, known risks and limitations, and the next step required. The playback could not show the full implementation flow.
- **The Healers demo was a recording,** because one end-to-end run takes about 1.5 to 2 hours (the deck had planned a 6-minute-30-second live demo, with prepared screenshots as a fallback):
  - The pipeline tried to fetch the story details over MCP and failed because of a client restriction. It then offered options, including entering the feature context by hand or retrying the fetch; the team entered the context by hand.
  - Its first task was to read the repository and build a graph of it, to reduce token use later in the run.
  - It read the acceptance criteria and asked **six questions**, which a developer answered at the human gate.
  - At gate 1.5 it split the feature into **four user stories** and asked whether to start the first one. It then created a separate branch and started agents in parallel for that story.
  - For each story it writes a status file with "confirmed goals", builds the code, and writes and runs unit tests to check that the goals are met. A developer reviews the code, tests and status files, then approves or sends the work back.
  - At gate 2 the security audit gives three options: pass, fix or abort. The team's rule: fix critical and major vulnerabilities. The demo found none, so it passed. A separate code review agent adds a "third eye" report on critical issues and clean-code fixes.
  - Only one of the four stories was run, because of time.
- **Demo slots on the deck:** 10 minutes for .exe and 11 minutes each for InnovateNext and Healers.

## Open questions / Q&A
- **Audience questions for .exe were posted in the Q&A chat.** The host asked Vishal Tyagi to answer them there; the questions and answers are not in the recording. No other questions were taken.
- **Milestone 2 dates conflict as transcribed.** The host was transcribed saying the deadline is "November 3" and that the submission window opens on 15 November with "around two weeks to submit". A window cannot open after its deadline. One reading that fits both is a deadline of 30 November (two weeks after 15 November, and the end of Milestone 2 on the deck timeline), but this was not confirmed. Check the artifact requirements in early November, or ask the org team.
- **What Milestone 2 requires** was not described; the requirements come in early November.
- **.exe story and PR counts differ by source.** The deck says 20 Rally stories and 128 merged PRs in 9 weeks; the talk said 29 stories and 126 PRs. The cost ledger covers 7 stories. The deck figures are used above.
- **.exe team size differs by slide:** four people for the May–July build window, a three-engineer team for the Sprint 2026Q3-4 ROI calculation.
- **.exe's $128K a year rests on an estimate.** The outcomes slide says no pre-AI baseline exists; the ROI slide's saving depends on the team's estimate that each story would take 4 SP without AI instead of 3. The team's next step 2 (a measured cycle-time baseline) is meant to replace that gap.
- **.exe's two windows have different cache figures:** 94.8% of 468M tokens from cache in May–July, and a 100% cache hit rate on 1.05B tokens in Sprint 2026Q3-4. They measure different periods.
- **.exe review findings:** the deck route says two findings were fixed; the talk said the review applied 16 patches. These may count different things; it was not explained.
- **The .exe factory link** was mentioned but is not in the deck.
- **InnovateNext's 80% acceptance figure is an estimate,** and the team has no baseline for defects, cycle time or hours saved yet.
- **InnovateNext's publication** to AI Assets Marketplace depends on Philips approving the case study.
- **Healers' period is unclear.** The talk said the workflow has been in place for about three months and that improvement was consistent "over a period of six months"; the deck compares 3 baseline sprints with 5 sprints after AI. The difference was not explained.
- **Healers' agent count and telemetry:** the host's introduction mentioned more than 20 agents and OpenTelemetry insights. Neither the deck nor the demo showed the agent count or telemetry.
- **Healers' AI cost** was not given; token-cost savings are estimates and figures for human effort saved are still being collected.
- **AI coach numbers:** the host said 11 new coaches joined since last week; the deck shows 171 coaches, against 159 in the Session 18 deck (+12). Teams with a coach rose from 911 to 1,082.

## Glossary
- **AI/Run Mission 2026** — EPAM's company-wide program in which teams build AI-native delivery systems ("AI factories"), running June to December 2026.
- **AI Factory** — the AI-native delivery system a team builds: agents, pipelines and human gates that produce working results.
- **Milestone 1** — the mid-program check-in; teams submitted it on LEAP by 30 September 2026.
- **Milestone 2** — the teamwork-and-scaling stage, 16 September to November 2026, ending in Grand Final submissions.
- **Grand Final** — the program's final round in December 2026, where winners are awarded.
- **Winning criteria** — the three mandatory requirements, plus the areas that earn additional points, for the program's final award.
- **LEAP** — the internal portal hosting the program: team pages, team codes and milestone submissions.
- **Team code** — a team's identifier in the program, such as 0277-COXA-CIDA, shown in LEAP.
- **AI coach** — an assigned mentor supporting a team of four or more members.
- **Coach Consulting Service** — a one-time consultation with an AI coach for teams without a dedicated coach.
- **Quick Start Guide** — the program's guide with role checklists, the AI factory roadmap, milestone guidance and links.
- **AI Assets Marketplace (AI Marketplace)** — EPAM's internal catalog where teams publish reusable AI artifacts for other teams.
- **Self-study course** — the program's role-based course; at least one team member must finish it for the team to be eligible to win.
- **AI maturity Level 3 (L3, AI-native)** — the level the program trains toward, where agents carry out delivery work under human governance.
- **SDLC** — software development life cycle: the stages from requirements to release and support.
- **ELITEA** — EPAM's internal platform for building and running AI agents and pipelines.
- **BMAD** — a spec-driven development method with a set of named agents and skills; .exe runs each pipeline stage as a BMAD skill.
- **Claude / Opus / Sonnet / Haiku** — Anthropic's AI models; Opus is the most capable and most costly tier, Haiku the fastest and cheapest.
- **Skill** — a packaged set of instructions an AI coding tool can run as a command.
- **Orchestrator** — the part of a pipeline that starts agents in order, checks gates and passes work between them.
- **Human gate** — a step where a person must approve before the pipeline continues.
- **Human on the loop** — the person watches and approves at gates, rather than doing each step.
- **Adversarial review** — review agents that try to find faults in a change, each from a different angle.
- **Blind review** — a reviewer that sees only the code change and not the plan, so it is not influenced by what the change was meant to do.
- **Closed loop (red–green–refactor)** — the agent writes a failing test, makes it pass, cleans up the code, and repeats with no person in between.
- **MCP (Model Context Protocol)** — a standard way for AI agents to call tools such as Rally, Jira or Azure DevOps.
- **Rally / Rally WSAPI** — Broadcom's agile project-management tool and its web services API.
- **Azure DevOps (ADO)** — Microsoft's platform for boards, test plans, repositories and pull requests.
- **Jira / Confluence** — Atlassian's issue tracker and wiki.
- **Figma** — a design tool; a Figma link in a story tells the .exe pipeline that UX work is needed.
- **User story / acceptance criteria (AC)** — a short description of a feature from the user's view, and the conditions that must be true for it to be done.
- **Gherkin** — a structured "Given / When / Then" format for writing acceptance criteria.
- **BDD (behavior-driven development)** — writing test scenarios in plain structured language, often in Gherkin.
- **Definition of ready** — the checklist a story must meet before the team starts work on it.
- **Story point (SP)** — a relative unit teams use to estimate the effort of a story.
- **Velocity** — the number of story points a team completes in a sprint.
- **Code review lead time** — how long a change waits from opening the review to its completion.
- **PRD** — product requirements document.
- **ADR (architecture decision record)** — a short document that records one architecture decision and why it was made.
- **Pull request (PR) / PR policy / PR webhook** — a proposed code change submitted for review; a repository rule that a PR must meet before merge; an automatic call that starts a job when a PR event happens.
- **CI (continuous integration)** — automatic checks (lint, type check, tests, build) that run on every change.
- **Non-production (non-prod)** — test and staging environments, where a mistake does not affect users.
- **Spend cap / spend ceiling** — a limit on how much AI cost an unattended agent may use.
- **Knowledge graph (graphify, Graphify)** — a map of the code and its relationships that agents query instead of reading every file again.
- **Cost ledger** — a log file in which every AI session records its own token use and cost.
- **List-price equivalent** — what the tokens would cost at the provider's published prices; .exe pays flat seat licenses, so this is not its actual cash spend.
- **Flat seat license** — a fixed monthly price per user, regardless of how many tokens are used.
- **Tokens / tokenomics** — the units AI models read and write, and the practice of measuring and reducing what they cost.
- **Prompt caching / cache read** — re-using text the model has already read, such as project rules, at a fraction of the normal price.
- **Model routing** — sending each task to the cheapest model that can do it well.
- **Re-tokenization** — feeding the same generated context to a model again, paying for those tokens more than once.
- **Execution mode** — a setting that decides how much of the pipeline runs without a person approving.
- **Vitest / happy-dom / Playwright** — a JavaScript test runner, a simulated browser for tests, and a browser-automation tool for end-to-end tests.
- **ESLint** — a tool that checks JavaScript code against rules.
- **Veracode / Codecov / jscpd / knip** — a security scanner, a test-coverage service, a duplicate-code detector, and a tool that finds unused code and dependencies.
- **Terraform / CloudFront** — a tool that defines infrastructure as code, and Amazon's content delivery network.
- **Static code analysis** — automatic checks that read code without running it, to find bugs, risks and style problems.
- **Security audit** — a check of the code for vulnerabilities; the Healers pipeline grades findings by severity (critical, major and lower).
- **CMS / AEM / ContentStack** — content management system; Adobe Experience Manager (the old platform); the new headless CMS the Philips site moves to.
- **A11y** — accessibility.
- **QA / AQA** — quality assurance, and automated quality assurance.
- **BA / PO** — business analyst; product owner.
- **OpenTelemetry** — an open standard for collecting traces, metrics and logs from software.
- **Copilot Chat / VS Code** — GitHub Copilot's chat window, and Microsoft's code editor.

## Where to follow up
- **.exe (Turbo Flux)** — Vishal Tyagi and Kartikeya Sharma, Cox Automotive account (0277-COXA-CIDA). Vishal Tyagi said the factory code can be cloned from a link "in the artifact"; the link is not in the deck. Answers to the audience questions were given in the session's Q&A chat.
- **InnovateNext** — Saken Alimbayev and Serhii Yukhymyk, Philips account (0162-PHME-CMS). The factory is planned for AI Assets Marketplace in November–December 2026, subject to Philips approval.
- **Team Healers and ITT** — Narasimharaju Datla and Ankan Banerjee, EBSCO account (0894-EBS-RDA). Contact them with feedback on token-cost efficiency.
- **Demo slots** — ask your AI coach; if you have no coach, contact the org team.
- Session recording (EPAM VideoPortal):
  https://videoportal.epam.com/video/mYR3Py2J
- AI/Run Mission 2026 winning criteria:
  https://epa.ms/ai-run-2026-win-criteria
- Coach Consulting Service request form:
  https://epa.ms/ai-run-26-coach-consulting-service
- AI/Run Mission 2026 Quick Start Guide:
  https://epa.ms/internal/ai-run-2026-101-guide
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Program AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Program information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 21 October 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
