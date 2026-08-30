# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #09 — Summary

**Date:** 5 August 2026 · **Session:** Inspirational Session #09 (Week 9 of AI/Run Mission 2026) · **Duration:** ~35 min (scheduled 8:30–9:15 AM ET; finished early)
**Speakers:** Maksim Ramanau (host, program org team) · Rajat Srivastava (Senior Delivery Manager) · Piyush Bhatia (Solution Architect I) · Roman Kugot (Lead Software Engineer, AI coach)
**Sources:** slide deck (PDF) + Microsoft Teams meeting transcript

## TL;DR
Rajat Srivastava and Piyush Bhatia presented the AI SDLC Factory — an agentic pipeline built for a real client engagement, then generalized and published on the LEAP AI Assets Marketplace so any project can clone it. One prompt containing a Jira number starts an orchestrator that classifies the ticket, then drives specification → plan → critic review → implementation → critic review → verification gates → commit and pull request, with human approval available at every step. They claim ~90% of the framework is reusable as-is, that a project can adopt it in seven days instead of the three to four months an agentic pipeline usually takes, and they published per-story token costs ($0.06–$0.27) for transparency. In the hands-on block, Roman Kugot showed the course AI tutor guiding a learner through Kata 3 of the WIDE engineering module, where the real skill is checking AI-generated code against the spec without reading the code.

## Context
This was the ninth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide bootcamp to build end-to-end, AI-native delivery systems that are orchestrated by humans and running in production in 2026. Week 9 sits near the midpoint of Milestone 1 (teamwork), which runs July to 15 September 2026 alongside continuing self-study and team formation. The mid-checkpoint and interim report fall on 15 September 2026; Milestone 2 (teamwork and scaling) runs 16 September to November 2026, and the Grand Final winners are awarded in December 2026. The session had two blocks: a main talk and live demo on the AI SDLC Factory, then a hands-on block on solving a course kata with the AI tutor.

## Core message
A production-proven agentic SDLC pipeline can be generalized into a reusable asset and dropped into another project in about a week, rather than each team spending three to four months building its own — provided the upstream inputs (Jira, Confluence, design specs) are good enough for agents to work from, and provided humans stay in the approval loop at every stage.

## Key points

**Program status**
- **15,936 bootcamp participants** are registered; **10,073 have started self-study (63.2%)**; **512 have completed the WIDE part (3.2%)**; **431 have completed the full self-study course (2.7%)**. In the spoken update Maksim Ramanau gave these as "almost 16,000 participants" and **nearly 1,000 registered teams**.
- **Around 5,700 participants are currently on a team; more than 10,000 have not joined or formed one.** Maksim Ramanau acknowledged he repeats this point every session and asked people not to postpone — a team can still be formed, registered, or joined now.
- **The revised self-study course is available on LEARN.** Participants were asked to keep dedicating regular time to it and apply what they learn directly to their team project.
- **AI coaches are allocated to teams of 4+ members**, with the team's self-study completion ratio a stated factor in allocation priority.
- **Milestone 1 requires each team to submit evidence of the progress it has made toward building an AI factory.** Details and the submission template will be shared later.

**Week #9 focus**
- Keep building, testing, and improving your AI factory, and apply course learning directly to the project.
- Maintain regular, protected time for both teamwork and self-study.
- Resolve blockers early with the team and the AI coach; come to Q&A sessions with clear questions and specific areas needing support.
- Plan around summer vacations and team availability, and use every remaining week deliberately — 15 September will arrive quickly.

**AI SDLC Factory — what it is (Rajat Srivastava)**
- **It is not a proof of concept.** The pipeline was built and delivered in production for a client engagement, then abstracted into a generalized framework and published as a discoverable enterprise asset on the LEAP AI Assets Marketplace.
- **The scope is Jira story to merged pull request to deployed environment**, driven by a single prompt into an orchestrator-led set of agents.
- **Inputs arrive over MCP connections** — Jira (stories and backlog), Confluence (specs and knowledge), Figma (designs and UI specs). Rajat Srivastava stressed these three are examples: any number of MCP servers can be configured.
- **Six specialized agent roles** span the pipeline: Business Analyst, Architect, Developer, Reviewer, Tester, Release — across Requirements, Design, Development, Code Review, Testing, and Deployment.
- **An orchestrator decides the next step** and manages communication between agents, acting as the facilitator when a step fails.
- **Critic agents review at every stage** — the design against the requirements and acceptance criteria, the plan before implementation, and the code after it. Code-review comments loop back to the developer agent, which incorporates the changes and resubmits.
- **Human-gated approval is built into every step.** Rajat Srivastava stated explicitly that they **do not recommend production deployments by AI agents** — "that's not safe at all."
- **The framework is tool-agnostic.** Any coding agent and model can be configured behind it; GitHub Copilot and Cursor were named as examples.

**One-week adoption claim**
- **A seven-day onboarding path from assessment to go-live:** Day 1 assessment · Day 2 tool and connector setup · Day 3 prompt and standards customization · Day 4 knowledge ingestion · Day 5 validation · Day 6 pilot story execution · Day 7 project go-live.
- **~90% of the framework is reused as-is**; only project-specific prompts and standards need customizing. Rajat Srivastava put the customization effort at roughly 10%.
- **Governance, standards, approvals, and an audit trail are built in from day one** rather than added afterwards.
- **The claim is that this moves a project to AI maturity Level 3 in one to two weeks**, against the three to four months Rajat Srivastava said an agentic pipeline normally takes to build. The deck's maturity ladder is Level 1 Assisted (ad-hoc individual use), Level 2 Augmented (team-level practices), Level 3 Autonomous (orchestrated agents delivering end-to-end SDLC).
- **It is intended for both greenfield and brownfield projects**, with the brownfield caveat that the Jira story must carry the right data.

**Published run cost per user story**
- The deck publishes an indicative cost table, all rows on the **Composer 2.5** model:

  | Story size | Characteristics | Prompt / completion tokens | Total tokens | Cost | Execution time |
  |---|---|---|---|---|---|
  | Small | Minor enhancement or defect fix | 8,000 / 4,000 | 12,000 | $0.06 | ~40 sec |
  | Medium | New feature within an existing module | 18,000 / 9,000 | 27,000 | $0.14 | ~1.5 min |
  | Large | End-to-end feature spanning multiple modules | 35,000 / 18,000 | 53,000 | $0.27 | ~3 min |

- **The deck marks these as indicative**: actual values depend on the selected LLM and the project configuration. Rajat Srivastava presented the figures as the tokenomics actually consumed on their project, published for transparency.

**Input quality is the binding constraint**
- Rajat Srivastava answered chat questions directly: **if the Jira data, Confluence content, or designs are poor, the pipeline will not produce good output.** The fix belongs upstream. A team cannot conclude the factory does not work while feeding it bad tickets — fix the Jira first, then judge the output.

**Hands-on: Implement Against the Spec (Roman Kugot)**
- **The kata is Kata 3 from the WIDE part of the engineering module.** At first glance it reads as "write a program from a spec"; the actual task is to **check AI-generated code against the spec before approving it** — not "does the code run" but "does it produce correct results."
- **Why that skill matters:** in any AI factory the AI always produces something — code, a document, a plan — and no matter how good the tool is, your job is to verify that output. The kata is practice for exactly that.
- **Setup: two Claude Code sessions** — one open on the repository, one running the AI tutor. The tutor already knew his name and profile and where he had stopped previously.
- **The tutor has a dedicated skill for guiding a kata.** It gave a short description of what Kata 3 requires and asked where he wanted to start; he asked it for a prompt to proceed and pasted that prompt into the coding agent, which produced a Python script and sample events.
- **The verification step was the point of the demo.** Roman Kugot played a reader who cannot and does not want to read Python: he pasted the spec `.md`, the input file, and the output summary into the tutor and asked for a checklist to verify the result *without looking at the code*. The tutor returned a table of rules to check, and a follow-up request produced more detailed steps.
- **The tutor is grounded in the course learning materials**, guides through both katas and theory, and remembers where a learner stopped. Roman Kugot's framing: treat it as an attentive mentor who is always available, and ask it for more guidance whenever you are stuck.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| 5 August 2026 | This session — approaching the midpoint of Milestone 1 |
| 15 September 2026 | Milestone 1 deadline: mid-checkpoint and interim report; each team submits evidence of AI factory progress |
| 16 September – November 2026 | Milestone 2 — teams scale and advance solutions; submissions for the Grand Final |
| December 2026 | Grand Final; winners awarded, learnings promoted internally and externally |
| 12 August 2026 | Next inspirational session, same time (8:30–9:15 AM ET) |

- **The Milestone 1 submission template has not been published yet** — the org team said it will share details later.
- No new deadlines were set in this session beyond the existing program timeline.

## Action items
- **All participants not yet on a team — form, register, or join one now** via [epa.ms/ai-run-26-teams](https://epa.ms/ai-run-26-teams). Maksim Ramanau asked people not to postpone.
- **All teams — keep building, testing, and improving the AI factory**, and apply self-study material directly to the project.
- **All participants — maintain regular blocked time** for both teamwork and self-study, and plan around summer vacations and team availability.
- **All teams — raise blockers early** with the team and the AI coach, and bring specific questions to Q&A sessions rather than status reports.
- **Teams interested in the AI SDLC Factory — go to the LEAP AI Assets Marketplace, clone the repository, experiment, and tailor it.** Maksim Ramanau confirmed this as the next step for viewers; Rajat Srivastava and Piyush Bhatia offered direct support for production adoption and asked for feedback, noting the factory is not perfect and teams may hit issues.
- **All participants — use the AI tutor when stuck on a kata**, asking it for prompts, for more detailed guidance, and for verification checklists.

## Notable details
- **The demo ran live on a real reopened bug.** Piyush Bhatia triggered the pipeline with a Jira number; the orchestrator classified the ticket as a bug (previously fixed, then reopened because the earlier fix was invalid) and routed it through the bug workflow.
- **The pipeline lives in a `.cursor` folder** with subfolders for agents, commands, skills, and rules.
- **Four use cases share the pipeline:** developing a Jira story, fixing a bug, working an epic with multiple stories in parallel, and upgrading libraries.
- **Three workflows, shared assets.** Feature, bug, and library-upgrade workflows each have their own agents but refer to common skills and rule files, loaded dynamically as needed.
- **The bug workflow steps are B01 intake, triage and debug plan → B02 investigation → B03 fix**, with C0x critic agents entering after the plan is generated and after the code is implemented, and the orchestrator running between steps.
- **The feature workflow follows spec-driven development:** specification (what to do, impact area, functional and non-functional requirements) → plan (which front-end, back-end, or database files change) → critic review of the plan → a separate developer sub-agent implements the plan as written → critic review against the plan → verification gates (test execution, checks on the changes) → commit and pull request. Low-level designs and QA test plans are generated along the way.
- **The first step is currently manual by choice.** Adopters can switch it to run autonomously.
- **git worktrees enable parallel work** — multiple stories, bugs, or library upgrades developed at the same time in separate trees.
- **Library upgrades: 40–50 libraries were upgraded through the pipeline**, driven by a goal and an agentic ReAct loop that upgraded, retested, and validated each one. Piyush Bhatia said this previously took a couple of months and now completes in at most two weeks including testing.
- **The pipeline writes back to Jira** — populating labels and updating statuses — so the customer can track metrics from Jira itself.
- **The QA test-case execution pipeline is under analysis and explicitly not production-ready.** It is being extended to cover UI and manual test-case verification and to link to automation pipelines.
- **On the marketplace, `bundle.md` is the entry point.** It documents what the pipeline contains, the story SDLC pipeline and library upgrade pipeline workflows, the available skills, and the methodology. Adopters edit the skill `.md` files to drop phases, change which phases are human-gated, or adapt when not connected to Jira, and can modify or add agents in the agents section.
- **Client engagement results** (deck, drawn from Jellyfish): ~6 months live, kicked off early Q3 2025 · ~56 users (4 client, 52 EPAM IIQ) across 5 teams (1 client, 4 EPAM IIQ) · 18 AI Hours and Q&A sessions · **100% adoption rate by IIQ engineers** — Rajat Srivastava added that client team members adopted it too.
- **Reported deltas:** ~30% increase in PRs merged · ~35% increase in velocity · ~140% increase in Confluence creation (design documents now written there with AI help) · ~20% reduction in issue cycle time · ~31% increase in merged PRs year-to-date with significant ramp-up from August 2025.
- **Before/after figures quoted from the Jellyfish charts:** story points 27 → 49 per week (~80% more) · PRs merged 26 → 39 per week (~50%) · roughly 18 → 15 tickets per week on the quality side · defects resolved 6.5 → 7.
- **Rajat Srivastava qualified the PR-review chart himself.** The headline drop is an average skewed by tickets left open a long time; a more representative reading is 4–5 days of review time reduced by about one day.
- **Read the impact numbers with one caveat the deck states in its own labels:** the cycle-time comparisons are marked "Before GitHub Copilot" / "After GitHub Copilot", so they measure that engagement's overall AI adoption rather than the AI SDLC Factory pipeline in isolation.

## Open questions / Q&A
- **"Is the next step for viewers to go to the LEAP Marketplace, clone the repository, experiment and tailor it — and reach out to you if they want to adopt it in production?"** (Maksim Ramanau) — Yes, confirmed by Rajat Srivastava. The team offered to help directly with production adoption.
- **"How do you do evals — are they done by agents, or do you do manual reviews?"** (audience) — Piyush Bhatia: both, and human review is non-negotiable. Alongside it they run the repository's existing unit and integration tests after code changes. That takes time but gives a good read on the impact areas. Those two together are the quality gates checked before accepting that the changes satisfy the functional and non-functional requirements.
- **Chat questions on input quality** (paraphrased by Rajat Srivastava rather than read out) — if Jira, Confluence, or design inputs are weak, the output will be weak; fix the upstream data before judging the factory.
- **Unresolved:** the Milestone 1 submission template and evidence format were not shown. The QA/UI test execution extension has no stated release date. No numbers were given for how many projects have adopted the factory from the marketplace so far, and the client's name was not disclosed (referred to as "Client X").
- The session ran ahead of schedule and closed without a further open Q&A round.

## Glossary
- **AI SDLC Factory** — the agentic pipeline presented in this session: an orchestrator plus specialized agents that take a Jira ticket through specification, planning, implementation, review, testing, and a pull request, published as a reusable asset on the LEAP AI Assets Marketplace.
- **LEAP AI Assets Marketplace** — EPAM's internal catalogue (`leap.epam.com`) of production-proven factories, agents, and skills that teams can discover and clone.
- **Orchestrator** — the top-level agent that classifies the incoming ticket, decides the next step, routes work between agents, and handles failures.
- **Critic agent** — an agent whose only job is to review another agent's output (a design, a plan, an implementation) against the requirements before the pipeline continues.
- **Human-gated approval** — a checkpoint where a person must approve before the pipeline moves to the next stage; in this factory, available at every stage.
- **Spec-driven development** — the working method used for features: turn the ticket into an explicit written specification, then a file-level plan, then code, with a review gate after each artefact.
- **git worktree** — a Git feature that checks out several branches of one repository into separate directories at the same time, used here to run multiple stories or library upgrades in parallel.
- **ReAct loop** — an agent pattern of alternating reasoning and action steps; used here to upgrade a library, retest, and validate before moving to the next one.
- **MCP (Model Context Protocol)** — the connector standard that lets agents read from and write to external systems such as Jira, Confluence, and Figma.
- **L1 / L2 / L3 AI maturity** — Level 1 Assisted (ad-hoc individual AI usage), Level 2 Augmented (team-level AI practices), Level 3 Autonomous (orchestrated agents delivering end-to-end SDLC).
- **Tokenomics** — tracking and publishing the token consumption and money cost of running AI work, here expressed per user story.
- **AI tutor** — the course assistant that guides a learner through katas and learning materials, grounded in the course content and remembering where the learner stopped.
- **Kata** — a short, time-capped practical exercise in the self-study course; the WIDE part is the shared path all roles take, the DEEP part the specialist path for your own role.
- **Jellyfish** — the engineering-metrics product the client engagement's productivity and cycle-time figures were extracted from.

## Where to follow up
- AI SDLC Factory on the marketplace: [leap.epam.com — AI SDLC Factory](https://leap.epam.com/ai-assets-marketplace/ai-sdlc-factory?tab=factories) (link posted in the meeting chat by Rajat Srivastava). The artefacts are also published on EPAM Git.
- For help adopting or customizing the factory, or to send feedback: contact Rajat Srivastava or Piyush Bhatia directly.
- Program information and registration: [epa.ms/ai-run-2026](https://epa.ms/ai-run-2026)
- Find a team, or find participants to join yours: [epa.ms/ai-run-26-teams](https://epa.ms/ai-run-26-teams)
- Program AI assistant, for questions about the bootcamp: [epa.ms/ai-run-mission-assistant](https://epa.ms/ai-run-mission-assistant)
- Questions the assistant cannot answer — email the org team: [OrgAIDeliveryProgram@epam.com](mailto:OrgAIDeliveryProgram@epam.com)
- The self-study course, in its revised version: EPAM LEARN
- Next session: Wednesday 12 August 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST
