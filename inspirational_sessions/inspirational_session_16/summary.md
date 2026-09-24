# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #16 — Summary

**Date:** 23 September 2026 · **Session:** Inspirational Session #16: Team Demo (Week 16 of AI/Run Mission 2026) · **Duration:** ~48 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Illia Hrybko (Lead AI Coach) · Vyacheslav Levchenko (Delivery Manager), Maksym Khalin (Software Architect) and Serhii Konoshenko (Software Engineer) — Cotality United Factory team, 0357-CLGX-SPRT · Natalya Nekazakova (Lead Software Engineer) and Vitali Kuzmenka (Senior Software Engineer) — Any Graph Factory team, 0178-PERI-DPA
**Sources:** slide deck (PDF; the Any Graph Factory slides are images and were read visually) + session recording transcript (EPAM VideoPortal). The recording labels speakers only as "Speaker 1–7"; the names above come from the deck and from who was introduced and who handed over to whom.

## TL;DR
Two team demos of configurable AI factories that take a Jira ticket to a pull request. **The Cotality United Factory team** built a factory on GitHub Copilot, the BMAD agents and Google ADK. In its first test on 30 real backlog tasks, **47% reached a mergeable pull request with no developer involved**, and a one-day task took about 40 minutes. The client has approved a run in one production team. **The Any Graph Factory team (Pernod Ricard Data Portal)** showed a MetaSkill that turns a JSON or YAML file into an agent pipeline, and a web app (Pipeline Hub) that non-technical users can run. For one large change across 59 microservices, the team estimates **142 story points with the factory against 318 without AI (55% less effort)**. On the program side, **Milestone 1 submissions close 30 September 2026**, and Illia Hrybko showed how to turn a recorded team discussion into the required HTML artifact.

## Context
This was the sixteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program in which teams build AI-native delivery systems. It ran on 23 September 2026, one week into **Milestone 2** (teamwork and scaling, 16 September to November 2026). The Milestone 1 submission window was open (15–30 September 2026). The Grand Final and winners' award follow in December 2026.

The session had four parts:
1. Maksim Ramanau on program status, the Milestone 1 priority, a new award for one-person teams, and how to book a demo slot.
2. Illia Hrybko, Lead AI Coach, on how to prepare and submit the Milestone 1 artifact.
3. The first team demo: Vyacheslav Levchenko, Maksym Khalin and Serhii Konoshenko on United Factory, an AI factory for the Cotality account.
4. The second team demo: Natalya Nekazakova and Vitali Kuzmenka on Any Graph Factory, built for the Pernod Ricard Data Portal project.

This continues the run of team demos that started in Session 14 (HiveMind) and Session 15 (Lens Coach, Service Bay). Service Bay was also a Cotality team, so this is the second Cotality factory in two weeks. The session ran about three minutes over time and no questions were taken.

## Core message
Two threads, one per demo, with one shared idea: a factory is a configuration, not a fixed pipeline.

**United Factory (Cotality):** give delivery teams on fixed-cost contracts a factory they configure from agents they already have. Low-complexity and repetitive tickets then go from Jira to a pull request that is ready for testing, with an evaluation score and a token and cost report attached to every run. The team is explicit about what the 47% result does *not* prove yet: that every type of work reaches the same autonomy, or that the output matches the quality of an experienced delivery engineer.

**Any Graph Factory (Pernod Ricard):** describe the factory as a declarative graph — steps, back loops, evaluation and human-in-the-loop steps — and let a MetaSkill build it, so the same tool fits different tasks and levels of complexity. Put it behind a web app and a Jira board so non-technical people can run it. The team expects full autonomy only on tickets of 1–5 story points; larger tickets and complex business logic stay with humans.

## Key points

**Program status (Maksim Ramanau; deck figures dated 23 September 2026)**
- **1,359 teams (+71 since last week)**, with **8,023 people on a team (+582)** and an **average team size of 6.6**. The average is 8,926 team memberships divided by 1,359 teams; 456 people belong to more than one team.
- **10,450 registered participants are not on a team (−126).**
- **Team size breakdown:** 118 teams with one person (8.7%), 91 with two (6.7%), 123 with three (9.1%), and **1,027 teams (75.6%, +2.3 pp) with four or more members** — the size that qualifies a team for AI coach support.
- **AI coach coverage:** 1,027 qualifying teams (+83), **142 coaches**, **745 teams with a coach assigned** and **282 teams waiting for a coach**.
- **Coaches are in short supply.** Maksim Ramanau described a surge in demand for coaches. The org team is working with locations and practices to onboard new coaches. As coaches join, teams are assigned by **registration date, the quality of the team description, and team size**. (The deck's timeline slide still names the self-study completion ratio in the team as a priority factor.)
- **Self-study: 18,557 total participants.** 11,776 have started the course (63.4%); 4,116 have completed onboarding (22.1%); 1,212 have completed the WIDE part (6.5%); **1,136 have completed the full course (6.1%)** — **114 more than last week**.

**Milestone 1, eligibility and awards (Maksim Ramanau)**
- **Submitting the Milestone 1 artifact is the main priority now.** The window is open until **30 September 2026**. Submitting early gives the org team time to check that the submission meets the requirements and to contact the team if something is missing.
- **72 teams have already uploaded** their Milestone 1 artifact.
- **For a team to be eligible to win, at least one team member must complete the full self-study course by the end of the program in December 2026.**
- **New: a separate award category and a dedicated prize for one-person teams.** 118 teams have a single member; the org team acknowledged that building an AI factory alone is hard and encouraged them to continue. Criteria and prize were not described.

**Demo slots (Maksim Ramanau)**
- **From 30 September to 2 December 2026 there are 10 weekly sessions with three demo slots each — 30 slots for more than 1,300 teams.** To request one, talk to your AI coach. Teams that are well prepared and ask early have the best chance.
- **The org team runs dry runs** with each demo team, so the team can get feedback and adjust the demo before the session.
- **Each demo is 10 minutes:** about one minute on what the team works on, one minute on the architecture, and the rest on the working solution, outcomes and next steps. The full guidelines are on the program's KB page.
- **The AI coaches built a skill that generates a PowerPoint presentation from your inputs.** You still need to review and adjust the slides, but it saves preparation time.

**How to prepare and submit Milestone 1 (Illia Hrybko)**
- **The submission shows the real current state of your team:** what you have built, the progress made, results, and the artifacts that show your journey.
- **There are two ways to prepare the HTML artifact.** The recommended one generates it from a recorded team discussion; the other is to fill in the template by hand.
- **Recommended path, step by step:**
  1. Arrange a Teams meeting with your team and start transcription (*More → Record and transcribe → Start transcription*). If your team has an AI coach, invite them too.
  2. Use the checklist on the guide page to structure the conversation. It has **11 topics**, including delivery context, pain points, available AI tools, impact, metrics and customer feedback. The questions under each topic are prompts, not a form. You do not need a polished presentation — talk the topics through with the people who build the solution.
  3. Save the meeting transcript as `.docx` or `.vtt`.
  4. Give the transcript to the program's assistant with the ready-made prompt. It generates the Milestone 1 artifact as HTML, which you can edit and download. A short video on the guide page shows the whole process.
- **If you have no answer for a topic yet, say so.** Illia Hrybko: "Just don't invent data." Saying that something is not available or not tracked yet is fine.
- **Manual path:** download and open the template, click *Edit*, add your information, then download and save it.
- **Both the template and the generated artifact have a presentation mode**, so the same artifact can be used for internal demos or for discussions with your customer.
- **To upload:** open LEAP, find your team, open *Milestone 1*, click *Add artifact*, add a short description of the team, results and journey, attach the HTML artifact, and submit.
- **You can add supporting material** on top of the mandatory artifact: slides, architecture diagrams, supporting documents, screenshots — anything that helps reviewers understand the solution and the team's journey.
- **Submit early** so reviewers can give feedback while there is still time for another iteration. Send questions to your AI coach first; if you have none, post in the program's general Teams chat.

**United Factory — the account and the goal (Vyacheslav Levchenko)**
- **The client is Cotality (formerly CoreLogic)**, a global provider of property data, analytics and business intelligence that tracks billions of real-time data signals across the life cycle of a property. EPAM has worked with Cotality for 15 years — the team marked the anniversary the week of the session — and **800+ EPAM employees** work on Cotality projects.
- **The goal is business-driven:** help delivery teams increase revenue and reduce delivery cost on contracts with a fixed cost, where revenue comes quarterly against predefined costs and milestones. If such a team can hand routine work to a factory, it delivers faster and frees time for other work.
- **What the factory takes on:** low-complexity tasks, some research, development work and repetitive work — **from a Jira ticket to a pull request that is ready for testing**.
- **It is configurable:** you build it from your existing agents, define several different flows, and use it for your own delivery needs.
- **The stack is the client's approved AI stack** (deck): GitHub Copilot and Copilot CLI (instructions, skills, agents) as the primary coding assistant; Google Agent Development Kit (ADK) as the graph-based multi-agent orchestrator; the BMAD spec-driven development framework inside; and self-evaluation plus an external evaluation harness. The deck states the team operates at **AI maturity Level 3**.

**United Factory — outcomes of the MVP (Maksym Khalin; deck)**
- **The first flow reused agents the account already had**, which do a developer's most common daily work: take a Jira task, carry it out and create a pull request. The team added agents for unit tests and quality gates.
- **The MVP was tested on 30 Jira tasks from the production backlog.** The tasks were chosen to be about **one day of work for a mid-level or senior developer**.

| Measure | Before | After (MVP test run, September 2026) | Status (deck) |
|---|---|---|---|
| Autonomous completions (story to mergeable PR with no developer involvement) | 0% — not possible from one prompt | **47%** | Observed |
| Pull-request quality gate | Not measured | Tests pass + evaluation score | Observed (30 completed PRs in the test run) |
| Developer time per story | 1 day | **40 minutes** | Partially observed during the MVP tests; a proper baseline is planned for the next cycle |

- **Lessons learned** (deck): on large legacy repositories, the factory's system instructions have to be adapted during an onboarding period. Many teams already have their own agents, so the factory lets them plug those in through a custom flow YAML configuration.
- **What this does not prove yet** (deck): that any type of development work reaches the same level of autonomy, or that the output reaches the quality a regular delivery expert produces.

**United Factory — architecture (Maksym Khalin; deck)**
- **GitHub Copilot is the entry point, host and runtime.** The team does not manage LLM access or the basic environment itself. The main environment is VS Code, but any IDE that Copilot supports also works.
- **Seven building blocks:**
  1. *Agentic core (BMAD)* — the main source of agents and skills, used verbatim. The team chose it as an existing, widely used practice to reuse rather than build from scratch; other agents and skills can be added.
  2. *Orchestration engine* — two modes: deterministic, using Google ADK 2.0 ("we are not reinventing the wheel"), or an LLM — any model from the Copilot model picker — orchestrating the flow.
  3. *Flow definitions* — a declarative graph of stages in the team's own syntax, plus skills that help you write a flow definition from your own agents and skills.
  4. *Customization points* — custom agents and skills, MCP servers, and extra quality gates inside a flow.
  5. *Onboarding and install* — an agent plus a script, packaged as a plugin, that sets the factory up in your repository, including multi-repo setups.
  6. *Tokenomics* — per-stage AI credits and input/output token use, and the price.
  7. *Evaluation harness* — set up, run, score and report. It uses the LLM-as-a-judge pattern and can run several evaluations in one flow.
- **Mocks for Jira and GitHub**, built as MCP servers, so the team can test new factory versions without changing real Jira tickets or pull requests.
- **Evaluation criteria** (deck, "some of"): requirements coverage, edge-case handling, acceptance-criteria traceability, backward compatibility, architecture and pattern alignment, security (OWASP) compliance, and Ready for Testing (cumulative).
- **Planned integration:** the client's internal AI system called Garage, shown on the deck under Driveway as a store for BMAD artifacts and marked as a future capability.

**United Factory — next steps (Vyacheslav Levchenko; deck)**
- **The client's AI adoption leadership team has seen the factory and approved a run in one production team.** The run was in progress at the time of the session.
- **The client asked for a comparison with native BMAD agents and flows**, because BMAD is approved across the client's whole organization. Vyacheslav Levchenko said the factory shows better results so far; no figures were given.
- **The strategic focus is to raise the autonomous-mode quality above 47%** and to onboard more teams. Three next steps, all marked *in progress* (owner on the deck: AI RnD Team):
  1. **Compare with BMAD over the next 20 production tickets** (October 2026). Done when BMAD and United Factory have each run independently on the same 20 tickets.
  2. **Enable a human-in-the-loop "SME-evaluator" gate for high-risk stories** (October 2026). A developer can leave comments before reviewing the pull request, which helps the factory improve itself and shows where it needs work. Done when at least one story has gone through an SME review triggered by the gate, with the review notes captured and approved.
  3. **Onboard more Cotality delivery teams** (November 2026). Done when a team completes its first autonomous story end to end and is ready for the next 10.
- **The team is also adding more evaluation criteria.**

**Any Graph Factory — the project and the team (Natalya Nekazakova)**
- **The project is the Data Portal for the Pernod Ricard account** — the deck calls it "the single stop-shop for Pernod Ricard to centralize data and make it widely available as a self-service". Users explore the data catalog, consume data from dashboards to the raw data lake, learn from the Data Academy, create and share insights, control data quality, and manage access and usage.
- **It is not a typical single-customer project:** the team works for an alliance of three customers.
- **The team is about 15 people**, including six developers, one solution architect, one DevOps engineer, QA engineers and business analysts.
- **Timeline:** experiments started in July 2026; the idea of the factory took shape in mid-August 2026.
- **The main obstacle was bureaucracy** — getting the required permissions.

**Any Graph Factory — how it works (Vitali Kuzmenka, Natalya Nekazakova)**
- **The factory is a JSON or YAML file that describes a graph.** It is declarative, so you can build any pipeline and keep several pipelines. A pipeline does not have to be a straight line: it can have back loops, self-improvement steps, human-in-the-loop steps and evaluation steps.
- **Each step can have knowledge files and skills, and each step produces artifacts** that go into the next step.
- **A MetaSkill builds the factory** — a skill that produces a canonical AI factory from that description, for whatever pipeline you need.
- **Input:** a Jira ticket number, or a plain-text description of the task.
- **Pipeline Hub** is the team's web app to run, monitor and control pipelines.
- **Waves set the order of work,** and each wave can run many subagents. The output of every step is visible, so you can see exactly what is passed to the next step and agent.
- **Scout agents build the implementation plan.** Scout frontend and Scout backend read the repositories and produce the plan. Natalya Nekazakova called the plan "the central point for each AI factory": the better the plan, the better the implementation.
- **Views in Pipeline Hub:** documentation of what each agent does; time spent per step; tokens used; the total cost of the run at the end; and a dependency graph that shows where the run is and which steps were skipped. A planned feature posts the cost of each run to its Jira ticket.
- **Model tiers with escalation:** steps use different model tiers (named in the talk as reasoning, balanced, fast and medium). If a fast model produces low-quality output, a decision node escalates the step to a stronger model. The number of escalations is limited, so the pipeline cannot loop.
- **Supervisor execute guard:** preprocesses prompts, checks for secrets, validates boundaries and paths, and stops the run if something breaks the configuration.
- **Logs and token alerts:** a log section streams logs from GitHub Copilot. After each step the factory checks how close the run is to the token limit and notifies the user if it is getting close.
- **All step outputs are stored** for later analysis and optimization.

**Any Graph Factory — Jira-board automations (Natalya Nekazakova)**
- **The goal is a dedicated Jira board where moving a ticket to a new status starts an automation.**
- **Refinement automation:** runs an agentic workflow that writes implementation notes, so developers come to refinement and estimation sessions with the questions and gaps already identified.
- **Test-case automation:** generates test cases, attaches them to the ticket and leaves a comment on it.
- **Cloud runs:** moving a ticket to *In Progress* starts a dedicated factory in the cloud that implements the ticket. This is built for non-technical users, who need no technical skills to run it.

**Any Graph Factory — results (deck and Natalya Nekazakova)**
- **Efficiency gains across the delivery team** (deck: approximate, pre-AI baseline vs AI-enabled ways of working):
  - Automated QA (AQA): **80%**, including about 60 points already achieved a year ago.
  - Maintenance (bug fixing): **75%**.
  - Business analysis: **45%**.
  - Development: **25%** — faster requirements, coding and code review.
  - Manual QA: **25%** — test-case generation.
- **Test coverage moved with it** (deck): front-end unit tests **13% → 80%**, back-end unit tests **72% → 80%**, manual test cases **~30% → 100%**.
- **Mila substitution across 59 microservices** (deck). Mila is an open-source microservice/Lambda plugin that a previous vendor had built into the project before EPAM; its functionality is spread across the projects and touches several SDLC stages. **The estimate without AI was 318 story points; with the AI factory it is 142 — a 55% efficiency gain.** These are estimates for planned work.
- **Gains are not the same for every type of work** (deck). The simpler and more straightforward the task, the higher the gain; technical debt and refactoring should gain the most. Business logic still needs more human involvement because of its complexity, the legacy code and current LLM capabilities.
- **Qualitative gains** (deck): better, more detailed documentation; greater test-case coverage; easier maintenance; higher front-end and back-end test coverage; more thorough security monitoring.
- **Where autonomy stops:** the team expects the factory to be fully autonomous on tickets of **1–5 story points**; larger tickets should be implemented by people.

**Any Graph Factory — future (Natalya Nekazakova)**
- **The customer wants to implement 1–5 story point tickets on its own**, which is why everything is automated for non-technical users.
- **The factory is already set up for multiple streams** within the account.
- **The team wants to make the approach a best practice across the client's IT organization.** The factory has given the team access to other client departments and to senior management.
- **The team is open to collaboration** and ready to set the factory up on other projects.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **15–30 September 2026** | Milestone 1 submission window. Upload the HTML check-in artifact (plus any supporting material) to LEAP. Submit early. |
| **16 September – November 2026** | Milestone 2 (teamwork and scaling). Teams scale their solutions and submit them for the Grand Final. |
| **30 September – 2 December 2026** | 10 weekly sessions with three 10-minute demo slots each (30 slots). Request a slot through your AI coach. |
| **October 2026** | United Factory: compare with BMAD on 20 production tickets; enable the human-in-the-loop SME-evaluator gate for high-risk stories. |
| **November 2026** | United Factory: onboard more Cotality delivery teams. |
| **December 2026** | Program ends. At least one member of each team must have completed the full self-study course by then for the team to be eligible to win. Grand Final and winners' award. |
| **Wednesday 30 September 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **New award:** a separate category and a dedicated prize for one-person teams. No criteria or date were given.
- **Any Graph Factory:** no dates were given for posting run cost to Jira tickets or for rolling the approach out across the client's IT organization.

## Action items
- **All teams** — complete the [Milestone 1 check-in](https://epa.ms/milestone-1-guide) together (set aside up to an hour) and upload the HTML artifact to LEAP **by 30 September 2026**, as early as you can.
- **All teams** — for the recommended path, hold a transcribed Teams meeting, walk through the 11-topic checklist, save the transcript as `.docx` or `.vtt`, and generate the artifact with the program's assistant. Review the result before uploading.
- **All teams** — report the real current state. Where you have no data yet, say so instead of inventing it.
- **All teams** — add supporting material (slides, architecture diagrams, documents, screenshots) if it helps reviewers understand your solution.
- **All teams** — make sure **at least one member completes the full self-study course** before the program ends in December 2026, or the team cannot win.
- **Teams that want to demo** — talk to your AI coach early to request one of the 30 slots, follow the demo guidelines on the KB page, and join the dry run. Use the AI coaches' presentation skill for a first draft of the slides, then adjust it.
- **One-person teams** — keep going; there is now a separate award category for you.
- **Anyone with Milestone 1 questions** — ask your AI coach first; if you have none, post in the program's general Teams chat.
- **Participants not on a team (10,450)** — find a team or teammates from your project through [the team finder](https://epa.ms/ai-run-26-teams).
- **Teams interested in Any Graph Factory** — contact the team (0178-PERI-DPA); they offered to set up their factory on other projects.

## Notable details
- **The United Factory demo was recorded**, because one factory run takes 20–30 minutes. Serhii Konoshenko narrated it:
  - The factory is distributed through the VS Code and Copilot CLI plugin marketplace. The plugin provides a skill and a script to install it, with three modules: factory, evaluations and mocks.
  - The default flow goes from Jira to pull request. You can change its stages, extend it, or write your own flow from your own agents and skills.
  - To run it, you pick one of two custom agents — one for graph (code-based) orchestration, one for LLM orchestration — and enter the flow ID (the file name) and parameters such as the Jira ticket number. In graph mode, code controls every step, not the LLM.
  - The stages were ingest, implement, verify, egress, evaluate and publish-artifacts. The run finished with status *complete*, and a pull request appeared in GitHub with Java code changes and the factory's artifacts attached.
  - The artifacts include the Jira ticket plus the LLM's analysis of its requirements (which the factory treats as the source of truth), the list of changed files, the test run, the pull-request link, the evaluation, and a run overview with start and finish times for every stage.
  - Two evaluators ran. One gives pass/fail per criterion and checks whether the pull request covers the ticket's acceptance criteria. The other gives each criterion a score from 0 to 1. More evaluators can be added.
  - Token and cost data comes out as JSON, CSV and a debug JSONL log, plus an HTML report. Per stage it shows the flow and stage name, status, start and end time, total time, model, input and output tokens, model calls, iterations within the session, and AI credits — per stage and in total.
- **Driveway, shown on the United Factory architecture slide, is the same Cotality developer portal** that hosts Service Bay (Session 15).
- **The Any Graph Factory demo ran on a real ticket:** add a third button, "Find documentation", to the data-asset cards in the Data Portal's AI chat, which already had two buttons. Natalya Nekazakova started the run live, then switched to a recording because the length of the implementation stage is hard to predict.
  - At wave 7 (*verify plan*), a human-in-the-loop step asked her to check the plan and tell the factory how to continue. The ticket needed no backend change, so she chose *skip backend step*.
  - The next wave built the frontend, served it locally and opened a browser on the local machine. The new "Find documentation" button appeared in the portal.
  - The factory then ran checks and tests, saved screenshots for later analysis, and checked that the button opens the data asset and inserts a prompt with the asset's name.
  - After the testing step returned its verdict, the factory opened a pull request and ran an automated code review on it.
- **Each demo was meant to be 10 minutes;** both ran longer. The host thanked both teams for preparing on short notice.

## Open questions / Q&A
- **No questions were asked during the session.** It ran over time and the host closed it straight after the second demo.
- **The United Factory counts do not line up exactly.** 47% of 30 tasks is about 14 mergeable pull requests, while the deck also lists "30 completed PRs in the test run". It was not said whether all 30 runs produced a pull request and 14 passed the quality bar.
- **The 1 day → 40 minutes figure is only partially measured.** The deck marks it "partially observed" and says a proper baseline is planned for the next cycle.
- **"Better results so far" against BMAD has no figures yet.** The formal comparison on 20 production tickets is due in October 2026.
- **No cost per run was given** for either factory. Both showed cost and token reports in the demos, but no numbers were read out.
- **Any Graph Factory figures are estimates or approximations.** The 55% Mila figure compares two estimates (318 vs 142 story points; the talk said "320"). The efficiency-gains slide is labelled "approximate", and the 80% AQA gain includes about 60 points achieved a year before the factory. How the gains were measured was not stated.
- **Which models the Any Graph Factory uses** for each tier, and what the tier names mean in practice, were not stated.
- **One-person team award:** the criteria and the prize were not described.
- **AI coach assignment criteria differ between sources:** the host named registration date, team description quality and team size; the deck's timeline slide names the self-study completion ratio. Compared with Session 15, teams with a coach assigned went from 753 to 745 and teams waiting from 191 to 282, with 142 coaches both weeks; no explanation was given beyond the surge in demand.
- **Small source mismatch:** the deck gives Natalya Nekazakova's role as Delivery Manager on the title slide and Lead Software Engineer on the team slide.
- **The name of the Milestone 1 assistant and its link** were not given in the talk; it was shown from the guide page.

## Glossary
- **AI/Run Mission 2026** — EPAM's company-wide program in which teams build AI-native delivery systems ("AI factories"), running June to December 2026.
- **AI Factory** — the AI-native delivery system a team builds: agents, pipelines and human gates that produce working software.
- **Milestone 1** — the mid-program check-in; teams upload an HTML check-in artifact and supporting material to LEAP between 15 and 30 September 2026.
- **Milestone 2** — the teamwork-and-scaling stage, 16 September to November 2026, ending in Grand Final submissions.
- **Check-in template / checklist** — the Milestone 1 form of 11 topics (delivery context, pain points, AI tools, impact, metrics, customer feedback and more), filled in by hand or generated from a team discussion transcript.
- **Presentation mode** — a view of the Milestone 1 artifact that shows it as slides for demos or customer discussions.
- **LEAP** — the internal portal hosting the program: team pages and artifact upload.
- **AI coach** — an assigned mentor supporting a team of four or more members.
- **Dry run** — a rehearsal of a team's demo with the org team before the live session.
- **WIDE / DEEP** — the two parts of the self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **AI maturity Level 3 (L3, AI-native)** — the level the program trains toward, where agents carry out delivery work under human governance.
- **Story point (SP)** — a unit of estimated effort for a ticket.
- **Pull request (PR)** — a proposed code change submitted for review before merging.
- **Ready for Testing** — the state where a change can go to QA; United Factory uses it as a cumulative evaluation criterion.
- **GitHub Copilot / Copilot CLI** — GitHub's AI coding assistant, in the IDE and in the terminal; United Factory uses it as host and runtime.
- **BMAD** — a spec-driven development framework with a set of agents and skills; approved across the Cotality organization and used as United Factory's agentic core.
- **Google ADK (Agent Development Kit)** — Google's framework for building and orchestrating agents; United Factory uses it for deterministic, graph-based orchestration.
- **Deterministic (graph) orchestration vs LLM orchestration** — in the first, code decides which step runs next; in the second, an LLM agent controls the flow.
- **Flow definition** — a declarative file describing the stages of a factory run and how they connect.
- **MCP (Model Context Protocol)** — a standard way for AI agents to call tools; United Factory uses MCP servers for customization and for its Jira and GitHub mocks.
- **Mock** — a stand-in for a real system (here Jira and GitHub), so a factory can be tested without changing real tickets or pull requests.
- **Evaluation harness** — the part of a factory that sets up, runs, scores and reports evaluations of each run.
- **LLM-as-a-judge** — using a language model to score another model's output against criteria.
- **OWASP** — the Open Worldwide Application Security Project, whose guidance is used as a security criterion.
- **Tokenomics** — tracking token use and cost per run and per stage.
- **AI credits (AIC)** — the usage and cost unit United Factory reports for each stage and for the whole run, alongside input and output tokens.
- **HITL (human-in-the-loop)** — a design where a person reviews or approves a step before the pipeline continues.
- **SME-evaluator gate** — United Factory's planned human-in-the-loop step where an expert reviews high-risk stories and their comments feed back into the factory.
- **Driveway / Garage** — Cotality's developer portal and the client's internal AI system inside it, which United Factory plans to integrate with for BMAD artifacts.
- **MetaSkill** — Any Graph Factory's skill that builds a factory from a declarative graph description.
- **Pipeline Hub** — Any Graph Factory's web app to run, monitor and control pipelines.
- **Wave** — a group of steps (with their subagents) that runs at one point in an Any Graph Factory pipeline; waves set the order of work.
- **Scout agents** — Any Graph Factory's frontend and backend agents that read the repositories and build the implementation plan.
- **Decision node / model escalation** — a step that sends a task to a stronger model when a cheaper model's output fails evaluation, with a limit on how often this can happen.
- **Supervisor execute guard** — Any Graph Factory's pre-run check that screens prompts for secrets and boundary violations and stops runs that break the configuration.
- **AQA** — automated quality assurance (automated testing).
- **Mila** — an open-source microservice/Lambda plugin in the Pernod Ricard project, being replaced across 59 microservices.
- **Refinement** — the team session where tickets are clarified and estimated before development.

## Where to follow up
- **United Factory** — Vyacheslav Levchenko, Maksym Khalin and Serhii Konoshenko, Cotality account (0357-CLGX-SPRT). No repository or public link was given; the factory runs inside the client's environment.
- **Any Graph Factory** — Natalya Nekazakova, Vitali Kuzmenka and Zhenya Sikirzhitsky, Pernod Ricard account (0178-PERI-DPA). The team offered to set up the factory on other projects; no repository or public link was given.
- **Demo guidelines** — on the program's KB page (no link given in the session). Ask your AI coach about demo slots.
- Session recording (EPAM VideoPortal):
  https://videoportal.epam.com/video/1Je1XNRJ
- Milestone 1 check-in template and guide:
  https://epa.ms/milestone-1-guide
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Program AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Program information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 30 September 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
