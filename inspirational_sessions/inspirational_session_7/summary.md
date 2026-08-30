# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #07 — Summary

**Date:** 22 July 2026 · **Session:** Inspirational Session #07 (Week 7 of AI/Run Mission 2026) · **Duration:** ~45 min (8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Jitendra Kumar Gupta (Systems Architect II, AI coach) · Andrii Batiuk (AI & Data Solutions Architect)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
Andrii Batiuk walked through a real client engagement — 6 weeks, ~25 data engineers on Snowflake, dbt Core and Azure with GitHub Copilot — where an EPAM AI adoption program moved a squad from sporadic AI use to a repository-native operating model of 8 ADLC phases, 7 role-based agents and 33 reusable skills, measured against a 60-engineer control group. PR lead time fell 48% on average (35% median), rework rate fell 2 points, and 24% of usage shifted from chat mode to agent mode; the pilot's results won EPAM a larger follow-on engagement. His three lessons: the tool is 20% of the outcome and willingness plus process is 80%; do not automate a chaotic process, because AI just makes the same mess faster; and trace every skill and agent back to a validated pain point.

## Context
This was the seventh weekly inspirational session of AI/Run Mission 2026, EPAM's six-month, company-wide bootcamp to build end-to-end, AI-native, self-improving delivery systems orchestrated by humans and running in production in 2026. Week 7 sits inside Milestone 1 (teamwork), which runs July to 15 September 2026 alongside continuing self-study and team formation. Milestone 2 (teamwork and scaling) runs 16 September to November 2026, and the Grand Final winners are awarded in December 2026.

The session ran in four parts: a program status update and the week's focus (Maksim Ramanau), a narrated video introducing the self-study course, a live walkthrough of solving a self-study kata with an AI harness (Jitendra Kumar Gupta), and the main talk — a client-engagement case study on integrating AI into the analytics delivery lifecycle (Andrii Batiuk). Q&A was cut for time.

## Core message
An AI adoption program succeeds or fails on process and people, not tooling: the tool is roughly 20% of the result and a procurement decision, while the remaining 80% is willingness and the way the team already works. That is why the engagement's payoff came from making AI work explicit and inspectable in the repository — agents, skills, and committed evidence rather than chat history — and from measuring it from day one, pairing what engineers reported saving against telemetry from GitHub, Snowflake and Copilot. Automating a process that is still chaotic multiplies the chaos instead of the output.

## Key points

**Program status**
- **15,686 bootcamp participants** are registered; **9,671 have started self-study (61.6%)**; **406 have completed the WIDE part (2.5%)**; **338 have completed the full self-study course (2.1%)**.
- **141 more teams were assigned an AI coach last week**, bringing the total to **more than 300 teams with a coach**. The stated plan is to assign coaches to **150 additional teams every week**.
- **Coaches go to teams of 4+ members**, and the team's self-study completion ratio is a stated factor in allocation priority.
- **If a team has no coach yet, the fix is the project description.** Maksim Ramanau asked teams to make it complete and detailed — the problem being solved, the context, and the expected outcome — so the org team can match the right coach.
- **Self-study stays open until September 2026** and is **not a blocker for starting teamwork**, though completing it is strongly recommended before the teamwork phase.
- **The course is scoped at 40–60 hours** of study, practice and hands-on work, per the program video.

**Week #7 focus — establish your delivery rhythm**
- Treat the teamwork as a project in its own right, and **don't wait for an AI coach to get started**.
- Set up regular team syncs; align on scope, roles and ownership.
- Define a first milestone and the immediate next steps, and keep the milestone realistic — the goal is momentum and tangible progress.
- Keep a lightweight record of decisions and progress; track blockers and the questions for the AI coach, so the coach can pick up the current status when they join.
- **By the end of the week a team should have:** a regular meeting cadence, clear ownership, and a first milestone to work toward.
- Participants without a team were directed to the LEAP Portal to find others from their project or account, and to either invite them or offer to contribute to an existing team.

**The engagement at a glance (Andrii Batiuk's case study)**
- **Duration:** 6 weeks plus a short mobilization phase.
- **Participants:** ~25 data engineers, organized into newly-formed squads inside a company-wide client transformation.
- **Tech stack:** Snowflake · dbt Core · Azure. **AI tooling:** GitHub Copilot. **Foundation:** the EPAM AI/Run framework.
- **The goal was structured, not sporadic, AI use** — moving AI from something applied occasionally to a normal part of the daily data-engineering routine.
- **A measurement framework was set up from day one**, because quantifying impact was the hard part; it justified the investment and steered the program toward real production needs.
- **The pilot's results led to a new, larger engagement** — the client asked EPAM to scale the program.

**How the program was run**
- **Mobilisation began with Value Stream Discovery** — a series of workshops to understand the current way of working, define the program's use cases with the team (real ones, not invented), and set each squad's baseline.
- **Three weekly ceremonies:** *Workshops* (masterclass-style hands-on sessions covering fundamentals across all ADLC stages), *Coaching* (1:1 or small-group pair programming with an AI coach on real backlog items), and *Office Hours* (open sessions for troubleshooting, sharing wins and patterns, and building community).
- **Three artifacts the team kept:** a **Use Case Library** of ~120 catalogued, repeatable practical cases drawn from real engineering work; a **Skills & Prompt Library with reusable playbooks** (shared, governed prompts the team can apply across projects); and an **Agentic Framework for ADLC** — an end-to-end pattern for autonomous, multi-file Copilot workflows.

**The operating model: 8 phases · 7 roles · 33 skills**
- **Repository-native by design.** AI work lives in the repo, which makes execution explicit, inspectable and repeatable across the analytics lifecycle. ADLC = analytics development lifecycle.
- **8 ADLC phases:** Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.
- **7 role-based agents** under `.agent/agents/`: BA · Data Architect · Analytics Engineer · Data Quality Engineer · DevOps · Reviewer · Observability Lead.
- **33 reusable skills** under `.agent/skills/` — scoped prompt templates with declared inputs, outputs and phase bindings.
- **Evidence patterns:** artifacts are committed to the repo under `docs/evidence/`, not left in chat history.
- **Each phase has one owner, a skill and an artifact:** ① Learn — BA — glossary, KPI lineage · ② Plan — Architect — spec, data model · ③ Validate — BA + Architect — source-to-target mapping, gap report · ④ Build — AE + DQE — dbt models, DQ controls · ⑤ Verify — AE + Reviewer — tests, parity evidence · ⑥ Deploy — DevOps — CI/CD, release artifact · ⑦ Operate — DevOps + DQE — fix loops, gate health · ⑧ Observe — Observability Lead — KPI drift, next cycle.

**The four-step execution loop**
Every task, in any phase and any role, follows the same loop — and **every output is a file in the repo, not a message in a chat window**.
1. **Route** — pick a role-based agent or a direct skill; the agent declares its ADLC phase scope.
2. **Execute** — bind runtime inputs (spec · DDL · conventions), run the skill prompt against them, commit the output artifact to the repo.
3. **Validate** — a three-layer test suite (structural · contract · behavioral), with evidence captured under `docs/evidence/`.
4. **Hand off** — the phase boundary is crossed explicitly, and the next role picks up from the artifact rather than reconstructing a conversation.

Observe feeds the next Learn cycle, so the loop closes and the system learns from itself. The deck names four stated properties: explicit bindings (every skill declares inputs and outputs), phase ownership (an agent does not operate outside its phases), built-in governance (safe AI usage, secrets discipline and CI policy from the first run), and self-improvement.

**How impact was measured**
- **Two sources, deliberately paired: perceived productivity and telemetry.** The stated lesson: never trust a survey alone — enthusiasts overestimate and skeptics underestimate, so pair perception with telemetry.
- **Perceived (post-coaching survey, hours saved per week with GitHub Copilot):** Writing New Code **3.5h** · Reverse Engineering **2.6h** · Writing Documentation **2.0h** · Refactoring Code **2.0h** · Analysis & Data Modeling **1.8h** · Debugging **1.2h** · Testing **0.8h**.
- **Telemetry, four dimensions:** *Speed* — PR lead time, hours from PR opened to merged (GitHub) · *Quality* — PR rework rate, % of PRs reworked after first review (GitHub) · *Cost* — Snowflake credits wasted on failed queries (Snowflake) · *Adoption* — Copilot suggestion acceptance rate and agent-mode share (Copilot).

**Phase 1 results**
- **Test group: 25 data engineers in the program. Control group: 60 data engineers not in the program.** The comparison is what makes the change attributable to the program rather than to something else.
- **Measurement window: 4 weeks after.** Three data sources — telemetry, before/after surveys, and the control baseline — cross-validated.
- **PR lead time: −48% average, −35% median.** *(Deck figures; in the talk Andrii Batiuk stated the average as 38%.)*
- **PR rework rate: −2%** — quality held rather than degrading.
- **Adoption: 24% shift from chat mode to agent mode.**
- **The same framework carries into the next phase**, so scaling is measured with the same rigor rather than estimated.

**The metrics framework for scaling — four layers**
1. **Leading indicators (Adoption):** active AI usage rate · Copilot acceptance rate · asset library usage · champion session participation.
2. **Lagging indicators (Outcomes):** PR lead time reduction · PR rework rate reduction · Snowflake credits optimization · requirements-related rework.
3. **Cost:** cost of tokens — included so ROI can be discussed with the spend known, now that token-based billing is standard.
4. **Maturity:** each squad assessed before and after, from a Baseline of *Awareness* toward a Target of *Active Adoption*; the measure is the uplift, not a fixed percentage.

Cadence: continuous weekly measurement, with course-correct windows at Week 4, Week 8 and Week 12.

**Designing AI into the process: Pain Point → FR → Skill → Agent → Phase**
- **Discovery** — value stream analysis via interviews, observation and workshops, answering "what hurts the team today?" Output is a **Pain Points Register**: prioritised, evidence-tagged, owner-named, with attributes owner · severity · phase.
- **Requirements** — **Functional Requirements** state WHAT the system must do, in "The system SHALL …" form, traced to a pain point. **Non-Functional Requirements** state HOW WELL, in "SHALL … within … under …" form, across performance, security, cost, compliance, reliability and observability. NFRs constrain FRs, skills and agents orthogonally.
- **Skills** — the smallest deployable AI unit: atomic, single prompt, single step, stateless, reusable. `Skill = f(context) → output`; input is a ticket, PR, spec or log, output is a structured artefact. It is the unit of evaluation, reuse and testing.
- **Agents** — multi-step coordinators that orchestrate skills plus MCP tools and maintain context across steps. An agent owns a role and is anchored to one or more SDLC phases.
- **Surfaces** — both skills and agents run Desktop (Copilot), Headless (GitHub Actions / cron), or both.
- **Cardinality rules:** 1 pain point → 1…N FRs · 1 FR → 1…N skills · N skills → 1+ agents (per phase) · 1 agent → 1+ SDLC phases · 1 skill may be reused across N agents.
- **The method is stack-agnostic**, and the point of the chain is full traceability: Pain Point → FR → Skill → Agent → Phase → Deployed Capability. Nothing is random.

**The three lessons**
- **Conway's Law applies to AI-generated systems too.** "Systems mirror the communication structures of the organizations that build them" — messy teams build messy systems, and AI does not overcome that. Tooling (Copilot, Claude, Antigravity, whatever) is **~20% of success** and the easy part, a procurement decision; the other **80% is willingness and process**.
- **Don't automate a chaotic process.** A chaotic process × an AI force multiplier = the same mess, faster. The worked example: a team with no shared definition of done ships ambiguous PRs three times faster, review becomes the bottleneck, work is reviewed slower than it is generated, and the speed gained is eaten by the review step — with the token bill still to pay. Fix the process first, then add AI, in that order.
- **Build with traceability.** Every skill and every agent should trace back to a real pain point — solve real problems, not imaginary ones.

## Decisions & deadlines
| Date | What it gates |
|---|---|
| **22 July 2026** | This session — Week 7 of the program; teams should be establishing a delivery rhythm |
| **End of Week 7 (~26 July 2026)** | Each team should have a regular meeting cadence, clear ownership, and a first milestone |
| **Weekly, ongoing** | 150 additional teams assigned an AI coach each week (141 assigned in the week before this session; 300+ total) |
| **September 2026** | Self-study course remains open until September; participants are advised not to postpone |
| **15 September 2026** | Milestone 1 ends — mid-checkpoint and interim report |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final |
| **December 2026** | Grand Final; winners awarded, and learnings promoted internally and externally |
| **29 July 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST |

## Action items
- **All participants without a team — act this week.** Go to the LEAP Portal, find people from your project or account, and either invite them to your team or offer your skills to a team that is already forming.
- **All teams — set the delivery rhythm now**, without waiting for a coach: schedule regular syncs, confirm alignment on scope, agree roles and ownership, and define one realistic first milestone with its immediate next steps.
- **All teams — keep a lightweight record** of decisions, progress, blockers and questions, so an incoming AI coach can pick up the current status.
- **Teams still without a coach — complete the project description**: the problem being solved, the context, and the expected outcome.
- **All participants — keep going on self-study**, or start it; completion is not required to begin teamwork but is recommended before it.
- **Andrii Batiuk's closing "next move" for every participant:**
  1. **Look for the opportunity on your own project** — slow code review, undocumented legacy code, a painful migration. Find the friction and start there.
  2. **Don't wait for a big transformation.** Start using AI in everyday coding now.
  3. **Aim for Level 3** — add the capability to measure performance, usage and token cost from day one.
- **Unanswered questions go to the follow-up channels** — the program AI assistant or the org team email (see *Where to follow up*), since live Q&A was cut for time.

## Notable details

**Live kata walkthrough (Jitendra Kumar Gupta)**
- He solved **Kata K 4.D.1 — Build an Architecture Impact Analysis Agent**, the flagship Deep kata from Module 400 (Architecture) of the self-study course, using the CodeMie harness with Claude alongside the curriculum repo's built-in tutor.
- **The demo's point was the working method, not the answer.** Starting from "I don't know what the purpose should be", he asked the harness to explain the scenario, then to draft the purpose in a valid structure, then to extend it — arriving at an `AGENT.md` purpose covering what the agent does, which change types it handles (additions, replacements, removals of architecture components), and what it explicitly does *not* do (it does not approve architectural changes, and does not rewrite or create ADRs).
- **The tutor gates progress.** Asked to move to step two, it first validated that step one was actually complete before continuing.
- **Step two — inputs and outputs.** He asked the harness for the required formats rather than guessing them.
- **Practical advice:** ask the harness at every step for structure, format, or any unclear concept; and use the tutor's slash commands — the tutor resumes where you left off, and an explain command clarifies concepts or inputs you don't follow.
- The demo assumed participants had already cloned the curriculum repo and created their profile.

**Use-case examples from the engagement's participants**
- **Requirement vs legacy code** — understanding the transformation logic of undocumented existing metrics. **Days or weeks → ~30 minutes.**
- **Code review** — AI-assisted review plus daily development tasks. **A significant cut in manual PR review effort, and faster self-review.**
- **Migration** — accelerating the move from a legacy system to the target. **Weeks → days.**
- **The pattern Andrii Batiuk drew from these:** the biggest wins in this engagement were **not in writing brand-new code** but in *understanding and transforming what already existed* — which he noted is common in data work. That sits against the survey, where engineers reported writing new code as their single largest time saving (3.5h/week) — perceived and observed value pointed in different directions.

**The program video (shown mid-session)**
A narrated introduction to the self-study course, aimed at participants who have registered but not started. It framed the course as 40–60 hours across four phases — foundations, WIDE, DEEP, assembly line — with everyone completing WIDE for a shared baseline and each participant choosing at least one DEEP role specialization to become more T-shaped. Its stated point about DEEP: the goal is not only learning what AI can do, but understanding **what your role should delegate, supervise, evaluate and improve**. It described katas as short practical exercises that build AI-native habits through repetition — explicitly *not* tool demos — and the assembly line as the step where disconnected exercises are wired into one AI factory. Learners were pointed at learn.epam.com as the main self-study path, with the curriculum repository also available and a coding agent usable as a personal course tutor.

**Two small reading notes on the deck**
- Slide 14 shows **40%** against PR lead time and **2%** against PR rework rate in the telemetry column; neither was explained in the talk, and the phase-1 result slide gives −48% and −2% for those same measures.
- Andrii Batiuk described the program as "three weeks" at one point while walking through the approach; the deck and the rest of the talk state **6 weeks plus mobilization**.

## Open questions / Q&A
**No live Q&A took place** — Andrii Batiuk offered to take questions, but Maksim Ramanau closed the session for time and said answers may follow up in the Q&A session afterwards. Nothing was asked or answered on the recording, so the following remain open from the material itself:

- **What the 40% and 2% figures on the measurement slide represent** (see *Notable details*) was not stated.
- **Whether the −2% PR rework rate is 2 percentage points or 2% relative** was not specified.
- **The client and industry were not named** — the case study was presented anonymously.
- **What the follow-on engagement covers, and its scope**, was described only as "scale up to the data analytics organisation".
- **Snowflake credits wasted** appears in both the telemetry framework and the scaling metrics, but no phase-1 result was reported for it.
- **How the maturity uplift is assessed per squad** (the instrument behind Baseline/Awareness → Target/Active Adoption) was not described.

Because live Q&A was cut, this section is thin by circumstance rather than by omission.

## Glossary
- **ADLC (Analytics Development Lifecycle)** — the data-analytics counterpart of the SDLC, here split into eight phases: Learn, Plan, Validate, Build, Verify, Deploy, Operate, Observe.
- **AI/Run framework** — EPAM's framework for AI-native delivery, used as the foundation of the client engagement in this case study.
- **Agent** — a multi-step coordinator that orchestrates one or more skills plus MCP tools, keeps context across steps, and owns a role or SDLC phase.
- **Agent mode** — a Copilot usage mode where the assistant executes multi-step work across files, as opposed to chat mode where it answers in a conversation.
- **Antigravity** — Google's agentic coding IDE, named in passing as one of the tools a team might choose.
- **Champion** — a participant who runs sessions and promotes practice inside their team; session participation is a leading adoption indicator in the framework.
- **CodeMie** — EPAM's AI software-delivery platform, used in the session's live kata walkthrough.
- **Control group** — engineers *not* in the program (60 of them here), measured alongside the test group so that observed change can be attributed to the program.
- **Conway's Law** — the observation that systems mirror the communication structures of the organizations that build them.
- **dbt Core** — the open-source data build tool used to define and test analytics transformations; part of the engagement's stack.
- **DEEP part** — the self-study track where a participant goes deep in one role specialization.
- **Evidence patterns** — the practice of committing proof of AI work as artifacts in the repository (here under `docs/evidence/`) instead of leaving it in chat history.
- **FR (Functional Requirement)** — a discrete system obligation, written "The system SHALL …", traced to a pain point.
- **Kata** — a short, repeatable practical exercise in the self-study course, designed to build AI-native habits rather than demo a tool.
- **Leading vs lagging indicators** — leading indicators measure adoption behaviour now (usage rate, acceptance rate); lagging indicators measure the outcomes that follow (lead time, rework rate).
- **LEAP Portal** — EPAM's learning platform, used here to find other program participants from your project or account.
- **Level 3 (L3) / AI-native** — the program's target maturity: AI-native delivery with measurement of performance, usage and cost built in from the start.
- **MCP (Model Context Protocol)** — the protocol by which agents call external tools.
- **NFR (Non-Functional Requirement)** — a quality constraint written "SHALL … within … under …", covering performance, security, cost, compliance, reliability and observability; NFRs constrain FRs, skills and agents.
- **Pain Points Register** — the prioritised, evidence-tagged, owner-named list of validated frictions produced by value stream analysis.
- **Perceived vs telemetry-based productivity** — self-reported time savings from surveys versus hard data pulled from GitHub, Snowflake and Copilot; the framework pairs them because self-report is biased in both directions.
- **PR lead time** — hours from a pull request being opened to being merged.
- **PR rework rate** — the percentage of pull requests reworked after their first review.
- **Skill** — an atomic, stateless, single-step prompt-encoded capability: `Skill = f(context) → output`. The unit of evaluation, reuse and testing.
- **Snowflake credits** — Snowflake's unit of compute billing; credits burned on failed queries are the engagement's cost metric.
- **STM (source-to-target mapping)** — the artifact produced in the Validate phase, mapping source data fields to their target model.
- **Surface (Desktop / Headless)** — where a skill or agent runs: Desktop means inside the IDE assistant (Copilot); Headless means unattended, in GitHub Actions or on a cron schedule.
- **Value Stream Discovery / Analysis (VSA)** — the mobilisation activity — interviews, observation and workshops — that maps how a team actually works, sets the baseline, and surfaces the pain points.
- **WIDE part** — the shared self-study baseline every participant completes, covering AI factory concepts, L3 maturity, agent use, and end-to-end AI-native delivery.

## Where to follow up
- **Program information and registration**
  [https://epa.ms/ai-run-2026](https://epa.ms/ai-run-2026)
- **Find a team, or find participants from your project or account**
  [https://epa.ms/ai-run-26-teams](https://epa.ms/ai-run-26-teams)
- **Program AI assistant — for questions about the program**
  [https://epa.ms/ai-run-mission-assistant](https://epa.ms/ai-run-mission-assistant)
- **Org team, if the assistant doesn't have the answer** — OrgAIDeliveryProgram@epam.com
- **Self-study course** — learn.epam.com, with the curriculum repository as the companion reference
- **Session recording** — [EPAM VideoPortal](https://videoportal.epam.com/video/e738Brka)
- **Next session** — Wednesday 29 July 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST
