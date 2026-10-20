# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #18 — Summary

**Date:** 7 October 2026 · **Session:** Inspirational Session #18: Team Demo (Week 18 of AI/Run Mission 2026) · **Duration:** ~43 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Yuriy Babay (Quality Engineering Manager II) and Mariia Basiuk (Lead Business Analyst) — JohnWICK team, 0397-WICK-ECOM · Galina Makhotkina (Project Manager) and Mikhail Istomin (Lead Software Engineer) — Litmos SWAT Team, 0109-LTMS-SWAT · Igar Nakhvat (Delivery Manager) — Data Engineering Team, 0101-EPG-BID
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal). The recording labels speakers only as "Speaker 1–6". The names above come from the deck and from the hand-overs between speakers. The host is addressed as "Maxim" in the recording and is taken to be Maksim Ramanau, who hosted earlier sessions; the deck does not name him.

## TL;DR
Three teams showed AI factories that take routine work away from people while a person approves each important step. **JohnWICK** uses Atlassian Rovo agents to draft user stories and weekly BA reports for five Scrum teams at Wickes; it estimates about 10 BA hours saved per two-week sprint, at no extra cost to the client. **Litmos SWAT Team** runs a Claude Code multi-agent pipeline with human gates for customer escalations; defect capacity went **from 2.5 to 11.95 tickets per engineer per month** and cycle time **from 5.4 to 2.9 days**, at about **$17 of AI cost per defect**. The **Data Engineering Team** used seven Claude skills to move **1,016 legacy UC4 scheduler tasks to Astronomer Airflow** for Epic Games before the deadline, for about **$2,000 in total Claude cost**. On the program side, **963 teams submitted Milestone 1**, and teams without an AI coach can now ask for a one-time consultation.

## Context
This was the eighteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program in which teams build AI-native delivery systems. It ran on 7 October 2026, three weeks into **Milestone 2** (teamwork and scaling, 16 September to November 2026). The Milestone 1 mid-checkpoint window (15–30 September 2026) had closed the week before. The Grand Final and winners' award follow in December 2026.

The session had four parts:
1. Maksim Ramanau on program status: Milestone 1 results, AI coach coverage, the Coach Consulting Service, self-study progress, the Quick Start Guide, the winning criteria and the focus for week 18.
2. The first team demo: Yuriy Babay and Mariia Basiuk on Rovo agents for business analysis on the Wickes e-commerce platform.
3. The second team demo: Galina Makhotkina and Mikhail Istomin on a multi-agent pipeline that investigates and fixes customer escalations, and on QA agents, for the Litmos learning platform.
4. The third team demo: Igar Nakhvat on migrating legacy data workflows from UC4 to Astronomer Airflow for Epic Games.

This was the second session of the schedule announced in Session 16, with weekly sessions and three team demo slots each until 2 December 2026. No questions were taken from the audience.

## Core message
All three teams use agents for the high-volume, repeating part of the work — drafting and checking stories, investigating and fixing defects, converting a thousand scheduler tasks — and keep people at the decision points. JohnWICK's BAs review every story and report before it is created. Litmos engineers approve the root cause, the knowledge used and the fix plan. The data engineers resolve the cases the agent hands back and run every database change themselves.

The teams were also open about what their numbers do not prove. JohnWICK's savings are estimates, and capturing a baseline is still a next step. Litmos cannot separate the effect of AI from other changes in the SWAT process. The Data Engineering Team never ran the migration by hand, so its manual comparison is a model.

## Key points

**Program status (Maksim Ramanau; deck figures dated 7 October 2026)**
- **963 teams have submitted their Milestone 1 artifact.** The host thanked everyone who worked to meet the deadline.
- **1,485 teams (+47 since last week)**, with **8,773 people on a team (+200)** and an **average team size of 6.6**. The average is 9,810 team memberships divided by 1,485 teams; 510 people belong to more than one team.
- **10,546 registered participants are not on a team (+271).**
- **Team size breakdown:** 147 teams with one person (9.9%), 101 with two (6.8%), 131 with three (8.8%), and **1,106 teams (74.5%, −0.9 pp) with four or more members** — the size that qualifies a team for a dedicated AI coach.
- **AI coach coverage:** 1,106 qualifying teams (+22), **159 coaches**, **911 teams with a coach assigned** and **195 teams waiting for a coach**.
- **107 more teams were onboarded with an AI coach this week** (host). The org team is working with locations and practices to close the remaining gap.
- **Self-study: 19,435 total participants.** 12,450 have started the course (64%); 4,432 have completed onboarding (22.8%); 1,490 have completed the WIDE part (7.4%); **1,417 have completed the full course (7.3%)** — **85 more than last week**.
- **To be eligible to win, at least one member of the team must finish the full self-study course.**

**Coach Consulting Service (Maksim Ramanau; deck)**
- **For teams still waiting for an AI coach, or teams that do not qualify for a dedicated coach** (fewer than four members).
- **What you get:** a one-time consultation with an AI coach to discuss a challenge, get recommendations and agree practical next steps for your AI factory.
- **How to ask:** fill in the form with (1) your team code, which you find in LEAP, and (2) the topic or challenge you want to discuss. The org team matches requests by coach expertise and availability.

**Quick Start Guide and winning criteria (Maksim Ramanau; deck)**
- **The Quick Start Guide** is the place to start for new participants: choose your role and follow its checklist. It also holds the AI factory roadmap, milestone guidance and program links, so it is useful for teams that have worked together for a while.
- **Three mandatory criteria to qualify:**
  1. The team has moved to an AI factory delivery approach in production.
  2. The team has confirmed and measured its impact and its AI cost.
  3. Milestones 1 and 2 were submitted on time.
- **All three must be met before any additional points count**, and at least one team member must complete the full self-study course.
- **Additional points (host):** AI cost per work unit, adoption beyond your own team, reusable anonymized artifacts published to AI Marketplace, lower delivery costs, and a new revenue pipeline.
- **The detailed guide** explains step by step how to measure business value, gives examples of metrics to track, and says what it takes to win. The deck shows five criteria from it:
  1. *Designed for real processes and use cases* — start from real processes (the client's, your team's or your own). End-to-end is the target; at minimum the factory must solve several connected cases, with integrations to all key data sources. A single isolated task is too little.
  2. *A factory the team can actually use* — not a personal setup owned by one engineer. Artifacts and agents are on a platform or in git, integrated in CI/CD, support scheduling and automated actions, and are used by the team. The bus factor must be greater than one.
  3. *Context quality, coverage and integrations* — how good the context is, and how much of the total delivery runs through the factory across every role. Add evals and a feedback loop so you measure quality instead of assuming it.
  4. *Scaling and adoption* — who uses the factory, how often, how many people, and what the agents produce. Then extend it beyond the first team: another squad, stream or account.
  5. *Cost and efficiency tracking* — track AI and token cost, show the controls on autonomy (how far and how long the factory may run unattended, what limits and approvals exist, who supervises it), and compare that against the efficiency gains.
- **"Then: ready for L3" (deck):** a team that has all of this should be ready for EPAM AI R&D's L3 validation, which asks for supporting artifacts plus an interview. If your processes have changed significantly with AI, ask your DM to update the survey and follow the official AI Maturity Assessment guidance to raise the project's maturity level.

**Week 18 focus (Maksim Ramanau; deck)**
- **Teams with a working AI factory:** demo it to other teams and get feedback; scale it within your account or to other accounts; publish your artifacts to AI Marketplace so others can find and reuse them.
- **Teams still building (talk):** get one core workflow working end to end, test it against your team's success criteria, and work through the remaining gaps and blockers on the way to production use.

**JohnWICK — the project and the problem (Yuriy Babay, Mariia Basiuk; deck)**
- **The client is Wickes,** a UK home-improvement retailer, with a large e-commerce platform used by millions of UK customers.
- **Team:** on the EPAM side, 5 Scrum teams, 15 manual and automation QA engineers and 20+ developers; on the client side, 5 product owners, 3 engineering managers and 1 head of product. Scope changes often and teams depend on each other every sprint.
- **Tech stack (deck):** AWS Bedrock, Java Core, Gemini UI/API, Jira Rovo, GitLab Duo.
- **The goal, in Yuriy Babay's words:** not only to build AI agents that support the workflow, but to build a real AI factory embedded in the delivery process.
- **Why start with BA work:** BAs spend hours breaking down scope, writing and proofreading stories, and compiling status by hand. Stories differ in structure and completeness, and gaps against INVEST cause rework in development. Feature pages and release notes fall behind delivery. Weekly status is collected by hand from many tools.
- **Approach (deck):** people set the direction; Rovo agents do the repetitive work across the BA lifecycle. Target outcome: faster backlog readiness, fewer rework loops, and documentation and reports that are always current.

**JohnWICK — how it works (Mariia Basiuk; deck)**
- **23 agents across six areas** (BA, design, development, QA, release and docs, AI support). Seven were built in the 2025 AI/Run program, mostly for QA; nine are active in 2026; four are in the 2026 pipeline; three are blocked (see *Notable details*).
- **The BA agent chain:** WBS and story mapping → user story creation → story proofreading (a quality gate) → duplications checker → development (in progress). It links to QA agents (task estimation, test case generation, code review, defect reporting, priority definition) and release agents (feature pages, weekly reporting, Hybris release notes). All share the same delivery context.
- **All BA agents run on Rovo,** Atlassian's AI agent feature, which is already part of the client's Atlassian subscription, so they cost the client nothing extra.
- **Two ways to start the same agents:**
  - *Manually,* in Rovo Chat. A BA (or anyone who needs it) follows the instructions on Confluence and gives the agent a Jira ticket, a Confluence page or free-form text.
  - *Automatically,* through Jira automation rules: when an issue is created, when it changes status, or on a schedule. Example: when a story moves from *To Do* to *Ready for Refinement*, the story-proofreading agent runs, and the BA gets an email if it finds problems.
- **Outputs are real documents:** Jira user stories with acceptance criteria; Confluence feature pages, manuals and weekly status reports; INVEST proofreading feedback; release notes.
- **Agents are project-agnostic,** so any of the five teams can use them; the agent asks which project to work in.

**JohnWICK — outcomes and plans (deck and Mariia Basiuk)**
- **Estimated savings per two-week sprint** (5 Scrum teams, one BA per team; the talk calls them rough estimates):
  - ~10 hours of BA effort saved, returned to higher-value work.
  - ~5 hours of story rework avoided, because fewer INVEST defects reach development.
  - ~3 hours saved on documentation and release notes, which are up to date at every release.
  - ~2 hours saved on reporting; the weekly status report used to take about two hours and is now generated in seconds.
- **£0 cost to the client:** Rovo is included in the Atlassian subscription.
- **What made adoption work (talk):** working with the teams, collecting their feedback, and making sure each team finds the agents useful. A Confluence page lists all agents so anyone can find and use them.
- **Next steps (deck):**
  1. Move all in-progress BA agents to steady-state production use.
  2. Roll out the user story creation agent to all five teams.
  3. Capture baseline-versus-AI metrics for the remaining BA agents.
  4. Extend the same pattern to development, QA and reporting.
- **Plan: from BA story to merged MR for Node.js 26 upgrades (deck, marked "plans"):**

| Step | Trigger | Before | After (planned) |
|---|---|---|---|
| BA — Rovo drafts the story | Jira status change | 3–5 hours of manual drafting | <30 min (80% of BA time saved) |
| DEV — Node.js 26 upgrade agent runs the full upgrade | Story moves to *Ready* | ~2 days plus full QA regression | ~20 min (90% of developer time saved) |
| HUMAN — developer reviews and merges the AI-generated MR | MR opened | Full QA cycle every time, a few days | 2–4 hours, QA smoke test only |

- **Headline figures for the plan (deck):** 90% developer time saved, 98% faster upgrade cycle, **$0.50 per service run**, up to 50 runs a year, and no manual QA regression.

**Litmos SWAT Team — the project and the problem (Galina Makhotkina; deck)**
- **Litmos is a business-to-business learning management platform.** It is old, and much of its business logic sits in stored procedures. It also integrates with Salesforce, Teams, HRIS and SSO systems, so it is hard to tell where a defect starts.
- **Reproducing and investigating a complex defect took 3–5 days per ticket.** Engineers traced stored procedures, logs and integration layers by hand.
- **Baseline (deck, SWAT Jira metrics July–September 2025):** a backlog of 642 issues, 90 completed, a median cycle time of 5.4 days, and 2.5 tickets per engineer per month. Serious bugs competed with feature requests filed as defects.

**Litmos SWAT Team — how it works (Galina Makhotkina, Mikhail Istomin; deck)**
- **Three pipelines, each a chain of agents with one job each.** They run in Claude Code from a plugin; the engineer calls a skill and passes a Jira ticket link. Every agent writes its result as a Markdown file.
- **1. Defect validation (before development):** a customer support engineer opens a defect → a *ticket quality reviewer* scores the description (the recording showed a score of 68, too low) → a *defect precondition writer* rewrites it with all the preconditions needed to reproduce it, and a person checks the changes → a *defect reproducer* checks that the defect really reproduces and sends it back to the reporter if not → the engineer approves the plan → the defect is ready for development. **Boundary (deck): no Jira updates happen before the engineer approves the plan.**
- **2. Bug fixing:**
  - *Root Cause Detective* (Opus) reads the ticket and the code and writes a Markdown explanation of the root cause and the bug flow. It does not suggest or make code changes.
  - *Gate 1:* the orchestrator checks that a root cause was found; without one, the run stops.
  - *Docs Explorer* (Haiku, because the task is simple) searches AI-written short summaries of pre-downloaded Litmos public documentation pages and picks the articles related to the bug.
  - *Architect* (Opus) takes the ticket, the root-cause report and the selected articles, and writes a fix plan only. Its prompt tells it not to guess: when it lacks information or cannot prove a hypothesis, it asks the engineer through the orchestrator.
  - *Developer* (Opus) implements the approved plan and commits to the local repository. Mikhail Istomin plans to test Sonnet here, a cheaper and faster model, using the team's eval pipeline to check that quality stays the same.
  - *Code Reviewer* checks the changes and sends findings back to the developer, for **up to three iterations**. The orchestrator then reports success and lists the artifacts it created.
  - **Boundary (deck): three gates need human approval — root cause, knowledge and plan.** After the plan is approved, the AI implements, tests and iterates without a person watching.
- **3. QA, manual and automated:** for a deployed fix, agents plan the tests, generate TestRail test cases, verify the ticket in the browser through Playwright MCP, select cases for automation, write end-to-end tests in Playwright .NET and review them. Test results, evidence and status go into the Jira ticket.

**Litmos SWAT Team — outcomes (deck and Galina Makhotkina)**

| Measure | Before (Jul–Sep 2025) | Now (Jul–Sep 2026) | Evidence |
|---|---|---|---|
| Tickets per engineer | 2.5 / month | **11.95 / month (4.8×)** | Jira metrics |
| Cycle time | 5.4 days | **2.9 days** | Jira metrics |
| AI cost | — | **~$17 per defect** | Deck |

- **In the talk:** investigation that used to take up to five days now takes a couple of hours, and one full run took about four hours, from preparing a proper description to the ticket moving to *Done*.
- **What they learned (deck):** the three gates prevent bad fixes; the three-iteration loop balances quality and cost.
- **What this does not prove (deck):** the metrics reflect optimization of the SWAT process plus AI. The effect of AI alone was not measured.

**Litmos SWAT Team — next steps (deck)**
1. **Build an AQA maintainer agent** that heals failing tests and reports defects (QA Team, November 2026). Done when it heals 3 flaky tests and reports 2 valid defects.
2. **Start agents automatically on Jira status changes** (DevOps Team, December 2026). Done when the pipeline launches on *In Progress* and reports to Jira.
3. **Make the agents reusable on similar projects** (Platform Team, January 2027). Done when deployed to one project with less than 2 days of setup.
- **What the team needs:** introductions to EPAM teams that use C# .NET and Playwright and want to pilot this automation; they need 1–2 projects to validate reuse. All agents and skills shown are in a plugin that is ready to install, and the team offered to share it.

**Data Engineering Team — the project and the problem (Igar Nakhvat; deck)**
- **The client is Epic Games,** the studio behind Unreal Engine, the Epic Games Store and Fortnite. Two years ago Fortnite peaked at 14 million players online at the same time. For the data team this means a petabyte-scale data warehouse with thousands of unique events.
- **UC4 ran the scheduled analytics jobs for many years.** It is a scheduler from the 1990s, deployed more than ten years ago, and it is configured entirely through its user interface ("ClickOps"), so data engineers cannot use AI for their daily work on it.
- **The team and the client decided to move to Astronomer Airflow,** a standard data-engineering tool that is 100% code-based.
- **Scope: 1,016 UC4 tasks.** Each task hides its real script (shell, Python, PySpark, Databricks SQL or Snowflake SQL) and its downstream dependencies. The hard deadline was 20 November 2026, when the UC4 vendor contract expires. Analytics had to keep running, so the migration had to be invisible to end users.
- **Why AI (deck):** the client had never started the migration because of the manual volume.

**Data Engineering Team — how it works (Igar Nakhvat; deck)**
- **Input: a workflow name. Output: a reviewed Airflow DAG and a list of hand-offs.** A data engineer gives the *uc4-migrator* agent a UC4 workflow name. Built from **seven Claude skills**, it reads the UC4 XML export and the legacy ETL repository, then exports, classifies and migrates each task and builds the DAG.
- **It never guesses.** Anything ambiguous becomes a hand-off with its reason, for the engineer to resolve.
- **It applies the team's latest code and naming conventions** to everything it produces. Igar Nakhvat said the migration was a good moment to remove technical debt left by generations of engineers who used different standards.
- **Outputs:** the DAG (with notebooks and sensors) and an HTML report. The engineer reviews the report, resolves hand-offs and decides on table drops.
- **Two more agents:** *dag-code-reviewer* runs in GitHub Actions and applies a 16-point check to every PR; *migration-summarizer* uses Jira and Git MCP servers to track progress.
- **Boundary (deck): the agents have no Databricks or Snowflake access.** Humans own edge cases, table deletion and deployment. A data engineer runs all scripts against the production databases — "We don't want AI to drop and delete objects."

**Data Engineering Team — outcomes (deck and Igar Nakhvat)**
- **The migration backlog reached zero on 30 September 2026,** before the 20 November hard deadline.
- **About three times faster than a manual migration,** according to the team's modelled projection. The host's introduction put it as about one third of the estimated manual cost.
- **The whole Claude bill was about $2,000.** That covers writing and polishing the agents and migrating the full scope. The deck puts it as about 50 hours of the engineer it replaced 1,960 hours of.
- **What they learned (deck):** AI cost is negligible next to labor cost — but only if you track it properly. In the talk: you can make this comparison only if you have the telemetry and costs in place.
- **What this does not prove (deck):** there is no pre-AI baseline. The manual effort timeline is modelled; nobody ran the migration by hand.

**Data Engineering Team — next steps (deck)**
1. **Demo an AI Backfiller on one DAG with its upstream dependencies** (mid-October 2026). Done when a date-range request runs the DAG and its upstream DAGs in dependency order, after a human approves.
2. **Pilot the Backfiller with a first team across Astronomer deployments** (November 2026). Done when one pilot team completes a real backfill across several Astronomer deployments.
- **What the team needs:** a volunteer team with a real historical backfill that crosses deployments, to be the first pilot.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **30 September 2026** | Milestone 1 deadline (passed). 963 teams submitted. |
| **16 September – November 2026** | Milestone 2 (teamwork and scaling). Teams scale their solutions and submit them for the Grand Final. |
| **October 2026** | All inspirational-session demo slots for October are booked. |
| **Mid-October 2026** | Data Engineering Team: AI Backfiller demo on one DAG. |
| **November 2026** | Litmos SWAT Team (QA Team): AQA maintainer agent. Data Engineering Team: first Backfiller pilot. |
| **20 November 2026** | UC4 vendor contract expires — the Data Engineering Team's hard deadline, met early on 30 September. |
| **December 2026** | Litmos SWAT Team (DevOps Team): agents start on Jira status changes. Grand Final and winners' award. |
| **January 2027** | Litmos SWAT Team (Platform Team): agents reusable on a new project with <2 days of setup. |
| **Wednesday 14 October 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **JohnWICK:** no dates were given for its next steps or for the Node.js 26 upgrade plan.
- **Eligibility:** at least one team member must finish the full self-study course; no new date was given in this session.

## Action items
- **Teams still building their AI factory** — get one core workflow working end to end, test it against your team's success criteria, and work through the remaining gaps on the way to production use.
- **Teams with a working AI factory** — demo it to other teams and ask for feedback; look for ways to scale it within your account or to other accounts; publish your artifacts to AI Marketplace.
- **Teams waiting for an AI coach, or with fewer than four members** — request a one-time consultation through the [Coach Consulting Service form](https://epa.ms/ai-run-26-coach-consulting-service). Have your team code from LEAP and a short description of your topic ready.
- **All teams** — read the [winning criteria guide](https://epa.ms/ai-run-2026-win-criteria) and check your team against the three mandatory criteria: AI factory in production, measured impact and AI cost, both milestones on time.
- **All teams** — make sure **at least one member finishes the full self-study course**, or the team cannot win.
- **Teams whose processes have changed significantly with AI** — ask your DM to update the maturity survey and follow the AI Maturity Assessment guidance (deck).
- **New participants** — open the [Quick Start Guide](https://epa.ms/internal/ai-run-2026-101-guide), choose your role and follow its checklist.
- **Participants without a team** — find teammates with [the team finder](https://epa.ms/ai-run-26-teams).
- **Teams that want to demo** — book a slot through your AI coach, or contact the org team directly if you have no coach. October is full, so do not wait.
- **EPAM teams using C# .NET and Playwright that fix defects in legacy code** — contact the Litmos SWAT Team to pilot their plugin; they need 1–2 projects.
- **Data teams with a real historical backfill across Astronomer deployments** — volunteer as the first pilot for the Data Engineering Team's AI Backfiller.

## Notable details
- **The JohnWICK agent map shows status by colour** (deck):
  - *Built in 2025 AI/Run (7):* Duplications Checker, Code Reviewer, AI Test Case Gen, AI Code Reviewer, Priority Definer, Chatbot Testing (LIAM), Project Knowledge Guru.
  - *Active in 2026 (9):* WBS & Story Mapping, User Stories Creation, Story Proofreading, A/B Test Report Writer, HTML prototype → JSP, AI Defect Reporter, Feature Page Creator, Release Notes Hybris, Weekly Reporting.
  - *2026 pipeline (4):* Node.js MS Upgrader, Product Calculator, Task Estimator Agent, Defect Prediction.
  - *Blocked in 2026 (3):* Hybris API Generation, UI Analyser, A11y Auto-Fixer. The reason was not stated.
- **The JohnWICK user story demo** (a recording, about one minute long):
  - In Rovo Chat, Mariia Basiuk gave the *User story builder* agent a link to a solution architect's document.
  - The agent proposed a user story with acceptance criteria in Gherkin format (a project requirement) and pre-filled fields.
  - It asked which of the five projects the story belongs to. After she confirmed, it opened a Jira *Create work item* form with the fields filled in and a *Refine* button for changes. Pressing *Create* created the story in Jira.
- **The JohnWICK weekly report demo:** typing "report" makes the *BA Weekly Report* agent build one table for all five teams from the sprint and Scrum of Scrums pages. After confirmation ("yes, please create the page") it creates the Confluence page in a few seconds. A BA still reviews the page; the team says the agent gets better with each round of feedback.
- **The Litmos demo was a recording sped up 16 times,** with Mikhail Istomin pausing at key points. The deck had planned a live demo with the recording as a fallback.
- **The Architect agent's questions in the Litmos demo:** it asked about expected results that the ticket did not cover, stated its assumptions for confirmation, and pointed out that the expected result in the ticket contradicted the product documentation, asking which to follow. Mikhail Istomin said he sometimes opens a separate session to work out the answers before typing them in.
- **The Litmos QA demos:**
  - The ticket-verification skill gives a "fixed / not fixed" verdict with the list of checks it ran. If the QA engineer agrees, it posts the report to Jira as a comment.
  - The TestRail skill generates test cases for a Jira ticket. After the QA engineer reviews them, it posts them to TestRail through MCP.
  - The end-to-end test skill generates the test code from test case descriptions and opens a PR in the team's GitHub autotest repository.
- **The Data Engineering Team demo** used workflow WF.AIRUN_DEMO with 23 UC4 objects (deck):
  - Export, parse, classify and migrate took 247 seconds (the talk said a migration takes three to five minutes). The agent runs on Sonnet.
  - The result: 20 migrated tasks, plus 3 cross-job dependencies left as explained stubs (hand-offs), for about $1.28 of model spend.
  - The HTML report shows the agent's run time and estimated cost, and a table that maps each UC4 task to its new Airflow parts (the source script found, the conventions applied, the new location).
  - The report also lists next steps for the engineer: a script that finds candidate tables for deprecation, to be agreed with stakeholders before anything is deleted; scripts to create test objects; and help with the manual steps still needed in UC4.
  - The generated DAG is almost 500 lines, written to the team's coding standards. Each task loads one Databricks or Snowflake table, and the agent set its downstream dependencies as inlets and sensors.
  - After the agent: run the DAG on a test environment, validate the data with data-quality scripts, then deploy. On GitHub, an engineer adds a comment to start the review agent, which returns findings and a verdict; if it is ready, the engineer presses *deploy*.
- **Each demo slot was 11 minutes on the deck** (problem 1:00, architecture 1:30, demo 6:30, outcomes 1:00, next steps 1:00).

## Open questions / Q&A
- **No audience questions were taken** in this session.
- **JohnWICK savings are rough estimates.** It was not stated whether the ~10 hours of effort saved include the other three figures, or whether the figures are per BA or for all five teams together. Capturing baseline-versus-AI metrics for the remaining agents is still a next step.
- **JohnWICK's Node.js 26 upgrade pipeline is marked as plans.** It is not clear which of its before/after figures have been measured.
- **JohnWICK's three blocked agents** (Hybris API Generation, UI Analyser, A11y Auto-Fixer): what is blocking them was not stated.
- **Litmos cycle time differs by source.** The deck shows 2.9 days in Jira; the talk described about four hours for one full pipeline run. The two may measure different things (Jira cycle time against one run's working time); this was not explained. The talk rounded capacity to "12 tickets against almost 3"; the deck says 11.95 against 2.5.
- **Litmos human gates:** the deck says root cause, knowledge and plan all need human approval. In the demo, gate 1 was an automatic orchestrator check that a root cause was found, and the engineer answered the Architect's questions. Exactly where a person approves at each gate was not shown.
- **Litmos AI's own share is not measured** (deck): the gains combine SWAT process changes with AI. The ~$17 per defect is on the deck only and was not discussed. The Code Reviewer's model was not named.
- **Litmos output:** the deck says the pipeline produces a merge-ready PR; in the demo the developer agent committed to the local repository. When the PR is opened was not shown.
- **Data Engineering Team has no pre-AI baseline:** the 1,960 manual hours and the "three times faster" figure are modelled. The host's "about one third of estimated manual costs" and the speaker's "almost three times faster" describe cost and time; they were not reconciled.
- **AI coach numbers:** the host said 107 more teams were onboarded with a coach this week, which matches the deck (911 assigned now against 804 in the Session 17 deck). The number of coaches rose from 152 to 159.
- **Milestone 1:** what happens to teams that did not submit was not stated.
- **What Milestone 2 requires** was not described in this session.

## Glossary
- **AI/Run Mission 2026** — EPAM's company-wide program in which teams build AI-native delivery systems ("AI factories"), running June to December 2026.
- **AI Factory** — the AI-native delivery system a team builds: agents, pipelines and human gates that produce working results.
- **Milestone 1** — the mid-program check-in; teams submitted it on LEAP by 30 September 2026.
- **Milestone 2** — the teamwork-and-scaling stage, 16 September to November 2026, ending in Grand Final submissions.
- **LEAP** — the internal portal hosting the program: team pages, team codes and milestone submissions.
- **AI coach** — an assigned mentor supporting a team of four or more members.
- **Coach Consulting Service** — a one-time consultation with an AI coach for teams without a dedicated coach.
- **Quick Start Guide (101 guide)** — the program's guide with role checklists, the AI factory roadmap, milestone guidance and links.
- **Winning criteria** — the three mandatory requirements, plus the areas that earn additional points, for the program's final award.
- **AI Marketplace** — EPAM's internal catalog where teams publish reusable AI artifacts for other teams.
- **AI maturity Level 3 (L3, AI-native)** — the level the program trains toward, where agents carry out delivery work under human governance. **L3 validation** is EPAM AI R&D's check of that level, based on artifacts and an interview.
- **AI Maturity Assessment** — EPAM's process for rating a project's AI maturity level, updated through the DM's survey.
- **DM** — delivery manager.
- **Bus factor** — how many people could leave before a system can no longer be run; greater than one means it does not depend on a single person.
- **Evals** — automated tests that score an AI agent's output, so a change (such as a cheaper model) can be checked for quality loss.
- **WIDE / DEEP** — the two parts of the self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **SDLC** — software development life cycle: the stages from requirements to release and support.
- **BA** — business analyst.
- **Rovo / Rovo agent / Rovo Chat** — Atlassian's AI feature inside Jira and Confluence; a Rovo agent is a configured assistant with its own instructions and skills, started from the Rovo Chat window or from automation.
- **Jira automation rule** — a Jira setting that runs an action when an event happens, such as a status change or a schedule.
- **User story / acceptance criteria** — a short description of a feature from the user's view, and the conditions that must be true for it to be done.
- **INVEST** — a checklist for good user stories: Independent, Negotiable, Valuable, Estimable, Small, Testable.
- **Gherkin** — a structured "Given / When / Then" format for writing acceptance criteria.
- **WBS (work breakdown structure) / story mapping** — splitting scope into a hierarchy of epics and stories.
- **Epic** — a large piece of work split into several user stories.
- **Scrum of Scrums** — a regular meeting, with its notes, where several Scrum teams align their work.
- **Feature page / release notes** — Confluence documentation of a feature, and the list of changes in a release.
- **Hybris** — SAP's e-commerce platform, part of the Wickes stack.
- **Node.js** — a JavaScript runtime; JohnWICK plans an agent that upgrades its services to Node.js 26.
- **SWAT team** — Litmos's team that handles customer escalations and complex defects.
- **Customer escalation** — a defect or complaint raised by a customer that needs urgent engineering attention.
- **Stored procedure** — business logic written in SQL and stored inside the database.
- **HRIS / SSO** — human resources information system; single sign-on.
- **Root cause** — the underlying reason for a bug, not only its symptom.
- **Orchestrator** — the part of a pipeline that starts agents in order, checks gates and passes work between them.
- **Human gate (HITL, human in the loop)** — a step where a person must approve before the pipeline continues.
- **AFK (away from keyboard)** — the deck's term for the part of the Litmos pipeline that runs without a person watching.
- **Claude Code / skill / plugin** — Anthropic's AI coding tool; a skill is a packaged instruction set the tool can run; a plugin bundles skills and agents for installation.
- **Opus / Sonnet / Haiku** — Anthropic's Claude model tiers, from most capable (and most costly) to fastest and cheapest.
- **MCP (Model Context Protocol)** — a standard way for AI agents to call tools such as Jira, Git, TestRail or a browser.
- **TestRail** — a test case management tool.
- **Playwright / Playwright .NET** — a browser-automation tool and its .NET version, used for end-to-end tests.
- **End-to-end (E2E) test** — an automated test that runs a full user flow through the real application.
- **Flaky test** — an automated test that sometimes passes and sometimes fails without any code change.
- **AQA / MQA** — automated and manual quality assurance.
- **Smoke test** — a short set of tests that checks the main functions still work after a change.
- **Regression testing** — re-testing old features to make sure a change did not break them.
- **A11y** — accessibility.
- **UC4** — a legacy enterprise job scheduler from the 1990s, configured through its user interface.
- **ClickOps** — operating a system by clicking through a user interface instead of using code.
- **Astronomer / Apache Airflow** — Airflow is a code-based tool for scheduling data workflows; Astronomer is a managed Airflow platform.
- **DAG (directed acyclic graph)** — in Airflow, a workflow written as code: tasks and the order they depend on.
- **Sensors / inlets** — Airflow features that make a task wait for, or declare, the data it depends on.
- **Hand-off** — a case the migration agent does not decide itself and passes to an engineer, with its reason.
- **Backfill** — re-running a workflow for a past date range to reload historical data.
- **ETL** — extract, transform, load: the jobs that move and reshape data.
- **Databricks / Snowflake** — cloud data platforms that hold the Epic Games data warehouse.
- **PySpark** — the Python interface to Apache Spark, used for large-scale data processing.
- **GitHub Actions** — GitHub's built-in automation that runs jobs on events such as a new PR.
- **Pull request (PR) / merge request (MR)** — a proposed code change submitted for review before it is merged; GitHub says PR, GitLab says MR.
- **Jira / Confluence / GitLab Duo** — issue tracker, wiki, and GitLab's AI assistant.
- **AWS Bedrock / Gemini** — Amazon's managed service for AI models, and Google's AI model family; both are in the Wickes tech stack.

## Where to follow up
- **JohnWICK** — Yuriy Babay and Mariia Basiuk, Wickes account (0397-WICK-ECOM). The team keeps a Confluence page of its agents for the client teams. No public link was given.
- **Litmos SWAT Team** — Galina Makhotkina and Mikhail Istomin (0109-LTMS-SWAT). Contact them to pilot the plugin on a C# .NET and Playwright project. No repository link was given.
- **Data Engineering Team** — Igar Nakhvat, Epic Games account (0101-EPG-BID). Contact them to volunteer as the AI Backfiller pilot.
- **Demo slots** — ask your AI coach; if you have no coach, contact the org team.
- Session recording (EPAM VideoPortal):
  https://videoportal.epam.com/video/VYG9Npx7
- Coach Consulting Service request form:
  https://epa.ms/ai-run-26-coach-consulting-service
- AI/Run Mission 2026 winning criteria:
  https://epa.ms/ai-run-2026-win-criteria
- AI/Run Mission 2026 Quick Start Guide:
  https://epa.ms/internal/ai-run-2026-101-guide
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Program AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Program information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 14 October 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
