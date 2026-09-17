# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #15 — Summary

**Date:** 16 September 2026 · **Session:** Inspirational Session #15 (Week 15 of AI/Run Mission 2026) · **Duration:** ~45 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Iryna Yatskevich (Associate Chief Software Engineer, Strategic Agentic Synergy Department, 0418-JAJ-MTIR) · Jit (AI coach for the AIOps team; full name not stated in the sources) · Rahul Grover (Delivery Manager, AIOps team, 0303-CLGX-COMS) · Akshay Kulkarni (Systems Architect I, AIOps team)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal). The recording labels speakers only as "Speaker 1–5"; the names above come from who was introduced and who handed over to whom.

## TL;DR
Two team demos, both about AI agents running long, multi-step work with a human approving each stage. **Iryna Yatskevich's team had a working iOS app (Johnson & Johnson Lens Coach) with no specification**, so they started AI adoption with documentation: agents recovered **71 stories with acceptance criteria** from the code. After that, a three-agent migration pipeline ported **43 stories to React Native in 7 working days for $326.31 of AI spend — $2.77 per story point**, against a hand estimate of 472 hours. **The AIOps team (Rahul Grover, Akshay Kulkarni) showed Service Bay**, a platform that is live for one Cotality business unit. It runs multi-day server-rebuild ("repave") workflows through MCP tools and AI agents, keeps a human approval on key steps, and the team expects 50–60% faster service delivery. On the program side, **Milestone 1 submissions close 30 September 2026, and the completed check-in template is mandatory.**

## Context
This was the fifteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program in which teams build AI-native delivery systems. The session ran on 16 September 2026, the first day of **Milestone 2** (teamwork and scaling, 16 September to November 2026). The Milestone 1 submission window was open (15–30 September 2026). The Grand Final and winners' award follow in December 2026.

The session had three parts:
1. Maksim Ramanau on program status, Milestone 1 submissions and the Week 15 focus.
2. The first team demo: Iryna Yatskevich on a documentation-first AI factory that ports an iOS app to web and React Native.
3. The second team demo: introduced by the team's AI coach, Jit, then presented by Rahul Grover and Akshay Kulkarni on Service Bay, an autonomous operations platform for compute and database infrastructure.

Session 14 carried the program's first team demo (HiveMind), so this session added the second and third. No questions were taken at the end.

## Core message
Two threads, one per demo.

**Lens Coach (Iryna Yatskevich):** if a product has no specification, write the specification from the code first. Ports, tests and estimates can only be built once a specification exists. After that, porting to a new platform becomes a repeatable pipeline with a known price. The factory itself was a one-off cost (about 12 people-weeks), and each extra target platform costs only its AI spend plus one config file.

**Service Bay (Rahul Grover, Akshay Kulkarni):** move infrastructure operations from manual work, through automation, to autonomous operations. MCP tools run the deterministic steps, AI agents do the parts that need judgement (reading build logs, root-cause analysis), and a workflow engine orchestrates both across days or weeks. Humans stay in the loop as a governance step — "non-negotiable" for production — rather than doing the work by hand.

## Key points

**Program status (Maksim Ramanau; deck figures dated 16 September 2026)**
- **1,288 teams registered (+229 since last week)**, with **7,441 people on a team (+1,136)** and an **average team size of 6.3**. The average is 8,076 team memberships divided by 1,288 teams; 379 people belong to more than one team.
- **10,576 registered participants are not on a team (+279).**
- **Team size breakdown:** 121 teams with one person (9.4%), 90 with two (7.0%), 133 with three (10.3%), and **944 teams (73.3%, −1.4 pp) with four or more members** — the size that qualifies a team for AI coach support.
- **AI coach coverage:** 944 qualifying teams (+140), **142 coaches**, **753 teams with a coach assigned** and **191 teams waiting for a coach**. The self-study completion ratio inside a team is still a stated factor in coach allocation priority.
- **Self-study: 18,139 total participants.** 11,453 have started the course (63.1%); 3,968 have completed onboarding (21.8%); 1,099 have completed the WIDE part (6%); **1,022 have completed the full course (5.6%)**.
- Maksim Ramanau marked two milestones: **more than 18,000 registered participants** and **more than 1,000 people who have completed the full self-study course**.

**Milestone 1 and eligibility (Maksim Ramanau)**
- **The program has entered the Milestone 2 stage.** The Milestone 1 submission window is open until **30 September 2026**.
- **The completed Milestone 1 check-in template is mandatory and is the main artifact of the submission.** Everything else uploaded is supporting material. Some submissions already received did not follow the template.
- **More than 30 teams have already submitted** their Milestone 1 artifacts.
- **Report honestly where the team is.** Building and deploying a working solution in a few weeks is hard, especially for teams that joined recently; the answers show where support is needed and set the starting point for measuring progress between Milestone 1 and Milestone 2.
- **For a team to be eligible to win, at least one team member must complete the self-study course.**
- **The self-study course stays open until the program ends in December 2026.** You can take it as modules on LEARN, or through the published course repository with the AI tutor. If you use the repository route, mark the course as complete on LEARN so the completion is recorded.
- **Team registration stays open until the end of September 2026.**

**Lens Coach — the product and the problem (Iryna Yatskevich)**
- **The product:** Johnson & Johnson Lens Coach, an AR app that teaches first-time wearers to insert and remove a contact lens. The front camera works as a mirror; ARKit and Vision track the face and hands, and the team's own ML models detect the lens and coach the user live.
- **It is R&D, not delivery against a fixed spec.** The proof of concept is a native iOS app with the full flow but without some enterprise features such as login. The experiment succeeded and the customer decided to take it to production on a stack closer to its own ecosystem: web or React Native. The React web app is live; React Native is the platform the client ordered next.
- **The iOS app keeps changing while the ports are in progress.** The team still takes feedback from end users and internal testing and distributes the iOS app for clinical testing.
- **The problem: the product had no specification.** There was working iOS code, Figma designs and fragments of documentation, but no structured description of the features. So AI adoption started with documentation, not code generation.
- **Three success metrics** (deck):
  - **Specification coverage** — 71 stories with acceptance criteria, recovered from the iOS code and mapped back to the source files.
  - **Quality** — the team records what the iOS app actually does (the real numbers) and checks every port against them, test by test.
  - **Cost per story point** — every agent run is priced in dollars automatically.

**Lens Coach — the two pipelines (Iryna Yatskevich)**
- **The first agent was `document-feature`**, which reverse-engineers code into documentation. It is guided: you tell it what to document, and it either decides whether to create a new epic or story, or follows your direction on which files belong to which story.
- **The team built an index that maps each story to the code files that implement it**, with future porting in mind. The migration agents use this index to find the code for a story.
- **Pipeline 1 builds a feature on iOS**, with a human gate between every stage:
  - *Intent* — `intake-feature`, in `feature` mode (the spec comes first) or `spike` mode (for a novel feature, the question comes first).
  - *Decide* — `architecture`, optional and run only on request.
  - *Build* — `implement-feature` for specified features; human exploration for novel ones (for example, detecting the distance between a finger and the eye).
  - *Prove* — `verify-feature`, in `acceptance` mode or `characterize` mode.
  - *Shared spine* — `commit`, then `document-feature`, which hands over to Pipeline 2.
- **Why `document-feature` runs at the end of Pipeline 1:** after an iOS change it documents the code in Confluence (if needed), updates the index, and updates the migration status boards. If the story has not been migrated yet, it leaves the board alone; if it has, it adds a delta story so the change is also ported to web and React Native.
- **Pipeline 2 carries a story to another platform** through three agents, each moving the Jira status:
  - `prepare-story` → *Ready to Migrate*. Analyses the iOS code and its internal and external dependencies, and writes the migration document: how to migrate, how to test, the acceptance criteria and any UI screenshots to check. When needed it also refactors the iOS code without changing logic (unclear model layers, missing tests); this is rare because the codebase was already prepared.
  - A *publish gate*, then `migrate-story` → *In Migration*.
  - A *migrate gate*, then `verify-story` → *In Verification*. The verifier gives a verdict: PASS moves the story to *Done*. A defect goes back to `migrate` or to `prepare`, depending on who owns it. A sequencing defect is a hard stop that goes to a person.
- **One command runs all three agents.** There is a human gate between every stage, and **a story can go back at most twice before it escalates** to a person.

**Lens Coach — the numbers for the React Native lane (deck)**
- **43 stories, 118 story points, 107 agent runs in 7 working days.**
- **$326.31 total AI spend** — **$3.05 per agent run** and **$2.77 per story point**. Iryna Yatskevich said a typical story is 3–5 story points.
- **27.7 hours of agent wall-clock time against a 472-hour human baseline.** The baseline was estimated by hand before the work started, at 4 hours per story point; the lane delivered at 0.23 hours per story point.
- **The whole platform was estimated at about 3 person-months by hand;** the lane took 7 working days and $326.
- **Where the money went, by stage:** `prepare-story` 45 runs, $126.12 ($2.80 per run) · `migrate-story` 44 runs, $179.87 ($4.09 per run) · `verify-story` ("the critic") 18 runs, $20.32 ($1.13 per run).
- **By model:** Sonnet 5 (mid tier) 94 runs, $319.38, 98% of spend · Haiku 4.5 (smallest tier) 12 runs, $6.92, 2% of spend. The team optimises its agents for Sonnet as its main model.
- **Run lead time:** median 12 minutes, mean 16 minutes.
- **What the factory cost:** about **12 people-weeks to build, one-off**, already paid for by the web lane. The React Native lane rebuilt none of it; its marginal cost was **$326 of AI spend and one config file**. The team expects the next target to cost less again.
- These statistics cover only the React Native lane, because the pipelines and agent logging were still being improved during the web migration.

**Lens Coach — lessons learned (Iryna Yatskevich)**
- **Give the agent a script wherever a script will do.** When an agent writes a metrics row, edits a table cell or finds a stub by hand, it tends to invent a column or reformat the file. Every task moved into a script made runs cheaper and more reliable, so tokens go on judgement rather than typing. A larger premium model might cope with broken files, but scripts give more predictable results for fewer tokens.
- **Long agent runs die of context exhaustion** — in the middle of a tool call, having published nothing. That is why every agent drafts to a local file first and publishes only at a gate, and why the rework loop is limited to two returns.
- **An agent definition is never written once; it is tuned against its own output.** Run it, read the result, find what went wrong, change the definition, run again. That loop turned eleven Markdown files into something the team can quote a unit cost for. The same applies to the **target architecture document**, which gains rules as mistakes appear. For example, navigation logic works differently in iOS and React Native; the mistake was seen once, one rule was added, and it did not repeat.
- **Plan phase 0 before the first port.** Design system and UI tokens, navigation, dependency injection and static assets: every story ported later depends on them, and changing one later means touching everything already migrated. The team named this as the thing it would do differently if starting again.

**Lens Coach — next steps (deck and Iryna Yatskevich)**
1. **Finish the migration.** 43 of about 87 stories were worked in the first week: 15 done and 28 in verification. The same five agents and one config file are used, so that one specification feeds three platforms.
2. **Maintain the specification and port the delta.** When iOS changes, the story page is edited in place and stays the current truth — one page per behaviour, one ID, never forked. The change is recorded as new acceptance criteria, and a delta row is added to the migration board so every platform picks it up. "The two pipelines are one loop, not two projects."
3. **The hyperfactory** — a factory that tunes its own agents. Every run already records its cost, how many corrections it took and the verdict it got. Today a person reads that record and edits the agent; the next step is for the record to do it.
4. **Share the solution:** the practices and approaches, the per-run token and cost counting, and the migration pipeline itself. One set of agents already serves two streams (web and React Native), so another project would be a next step rather than a rewrite.

**Service Bay — the account and the scope (Rahul Grover)**
- **The client is Cotality**, an EPAM account for almost 15 years. EPAM runs 24x7 operations there.
- **Scope: infrastructure management for compute and databases**, split into KTLO (keep the lights on: 24x7 monitoring, incident and problem management, upgrades) and KTSC (keep the system current: platform engineering). Four teams: Platform SRE, Platform Engineering, Database SRE and Database Platform Engineering.
- **Scale** (deck): **4,250+ compute servers, 3,300+ database servers and 24,000+ databases** on AWS, GCP and Azure, running Windows and Linux. Support covers the US plus global business units in Australia, the UK and New Zealand.
- **Technologies** (deck): compute — GCP, AWS, Terraform, Jenkins, Ansible, Python, Bash, Linux/Windows, NetApp, Control-M, RightFax, COBOL/Clarity; databases — SQL Server, Oracle, MySQL, CockroachDB, PostgreSQL, MongoDB.
- **Compliance shapes staffing** (deck): production databases for the US Credco and Canada Symbility business units need onshore staff, and the UK business unit needs EU-based staff. Rahul Grover also mentioned GDPR restrictions.
- **A repave rebuilds a server from scratch instead of patching it.** When new Windows or Linux images are released, the image management team takes the latest image, and the application VMs and required software are deployed on top. This runs frequently for every environment, from development up to disaster recovery, across more than 7,000 servers.
- **Three areas move from manual to autonomous** (deck):
  - *Service provisioning* — from ticket-based requests with many handoffs to self-service onboarding, modification and offboarding of compute and database services.
  - *Repave* — from long, error-prone manual work to zero-touch autonomous repave.
  - *Operations* — from reactive manual monitoring and troubleshooting to autonomous incident detection and correlation, AI-based root-cause analysis, and automated remediation and self-healing.
  - All three use workflow automation, runbook orchestration and governed AI agent operations.
- **Expected impact** (deck; Rahul Grover described these as envisioned and calculated, with the work in progress): **50–60% faster service delivery, 40–50% faster repave, 50–60% faster recovery**, 360° visibility for stakeholders, lower toil and operational cost, and continuous improvement. In the talk Rahul Grover put it as an expected **50–60% reduction in overall effort**.
- **Today the process is a black box:** during a repave or a self-service request, stakeholders cannot see what is happening. The platform shows every step to everyone involved.

**Service Bay — how it is built (Akshay Kulkarni)**
- **Built in about four to five months** following AI-native architecture standards. It is **in production with one MVP use case — repave — for one Cotality business unit**, and the team is now onboarding other business units.
- **Spec-driven development with GitHub Spec Kit is the base.** The team took the open-source framework and customised its define, design, build, test and deploy stages. The flow runs from requirements to implementation plan, tasks, code written with GitHub Copilot and Claude, testing and deployment.
- **Three layers of standards** (deck):
  - *Layer 1* — the platform development lifecycle on Spec Kit: define, design, build, test, deploy, operate.
  - *Layer 2* — domain agents and MCP servers (compute, database, storage, network, security, ITSM), generated from Spec Kit templates. Calls go through an agent/MCP gateway on LiteLLM (routing, load balancing, rate limiting, authentication, observability hooks), then Model Armor guardrails (input and output checks, PII protection, prompt-injection defence), then the agent/MCP runtime and the enterprise systems (ServiceNow, CMDB, monitoring, CI/CD, databases, cloud platforms, knowledge bases).
  - *Layer 3* — observability, security and governance across agents, MCP servers, models and workflows, including cost and token analytics.
- **It runs as a plugin inside Cotality's existing developer portal, Driveway** — a Backstage-based portal the client calls its "innovation garage". In the Driveway marketplace, Service Bay is listed as "Agentic Service Delivery for Compute and Database Infrastructure Operations".
- **The architecture slide separates what the team reuses, enriches and brings:**
  - *Reused from Cotality* — the platform users, and the shared services (LiteLLM as LLM gateway, Gemini and Claude models, Vertex AI Search for RAG, CMDB, Jenkins, Jira Service Desk, Confluence/SharePoint, PagerDuty, Elastic, GCP/AWS/Azure, Phoenix Arize, Model Armor, email, Slack/Teams).
  - *Enriched* — the Driveway experience layer and the existing automation pipelines (repave, service onboarding, service modification).
  - *Built by the team* — the core platform, the capability agents (Jira ITSM, Deep CMDB, RCA, self-service, service catalog extraction, service catalog RCA), the MCP servers (Jira ITSM, service catalog, Elastic, PagerDuty) and the operations platform metadata (service catalog, Jira change/SR templates, notification templates).
- **Persona-based portals:** developer (BU engineers), compute operations, database operations, tenant admin (leads) and platform admin.
- **The core platform is Python-first APIs and microservices on GKE Enterprise.**
- **MCP servers handle the deterministic flows; agents are used where AI is needed** — for example Jira, Jenkins, and root-cause analysis of build failures. The MCP servers create Jira service requests, trigger Jenkins pipelines and pull logs from Elastic.
- **Context comes from Cotality's existing operations metadata.** Akshay Kulkarni stressed that this context is what makes the agents and MCP servers work.

**Service Bay — lessons learned (deck and Rahul Grover)**
- **Enabling AI-native development takes retraining.** Spec-driven development with GitHub Spec Kit required retraining both people and processes, and developers had to put more effort upfront into intent, workflows and acceptance criteria. The breakthrough came when teams saw that better specifications produced better AI-generated designs, code and documentation, with fewer defects downstream.
- **Specialised agents work better than one general agent.** Separate ITSM, CMDB and RCA agents were more accurate than a single monolithic AI, and clear boundaries between agents made debugging easier.
- **Human-in-the-loop is non-negotiable.** In production, automated actions require human approval. Trust is earned step by step, and even correct recommendations need governance in critical operations. The team made a human check mandatory on all key steps.
- **Data integration is 80% of the challenge.** Building the agent logic was fast; connecting monitoring, evaluation tools and Jira APIs took longer. Rahul Grover: "agentic building is fast, data cleanup is tough". The team is working on knowledge graphs to make the data usable.

**Service Bay — roadmap (deck and Rahul Grover)**
1. **Now — production foundation:** compute and database repaves, live for one business unit. The team is working with the client on user-experience concerns.
2. **Scale adoption:** onboard more business units and services, with self-service, scheduled workflows and reusable templates. The full scope is 25 business units, planned **within the next four to six months** (roughly January to March 2027).
3. **Operationalise at scale:** dashboard, calendar, reporting and security, with visibility of execution, ownership and dependencies. Rahul Grover's claim: adding more repave cycles then means changing a value in the calendar, not adding people.
4. **Intelligent operations:** observability and AIOps — correlate, diagnose, remediate, using monitoring, CMDB, logs, metrics, traces, RCA and governed actions. Incident-analysis agents are in progress in parallel: find the anomaly, triage it, recommend a fix, and eventually heal automatically. Rahul Grover said some form of auto-healing might arrive "maybe in the next two, three months" (roughly mid-November to mid-December 2026).

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **15–30 September 2026** | Milestone 1 submission window. The completed check-in template (mandatory) plus supporting artifacts go to LEAP. |
| **16 September – November 2026** | Milestone 2 (teamwork and scaling) — entered on the day of this session. Teams scale their solutions and submit them for the Grand Final. |
| **End of September 2026** | Team registration closes. |
| **December 2026** | Program ends. The self-study course stays open until then. Grand Final and winners' award. |
| **Wednesday 23 September 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **Eligibility rule:** a team can win only if at least one team member has completed the self-study course.
- **Service Bay:** onboarding of all 25 business units is planned within four to six months (about January–March 2027); some form of auto-healing "maybe" within two to three months (about mid-November–mid-December 2026). Both are stated plans, not commitments.
- **Lens Coach:** no dates were given for finishing the migration of the remaining ~44 stories, for the hyperfactory, or for sharing the solution.

## Action items
- **All teams** — fill in the [Milestone 1 check-in template](https://epa.ms/milestone-1-guide) in a team session of up to one hour, then upload it with any supporting artifacts to LEAP **by 30 September 2026**.
- **Teams that have already submitted** — check the submission again: the provided template is used, all required sections are complete, and the answers reflect the team's current status.
- **All teams** — describe honestly where the solution stands, even if it is not built or deployed yet.
- **All teams** — make sure **at least one member completes the full self-study course**, or the team is not eligible to win.
- **Learners using the published course repository with the AI tutor** — when you finish, mark the course as complete on LEARN so the completion is recorded.
- **All teams** — invite at least one new member from your project or account via [the participants list](https://epa.ms/ai-run-26-participants). Use the list only to find colleagues from your own project or account, and look for missing skills, capacity, or someone who keeps the work moving when others are unavailable.
- **Participants not on a team (10,576)** — join an existing team or form one via [the team finder](https://epa.ms/ai-run-26-teams) before registration closes at the end of September.
- **All participants** — keep setting aside time for the self-study course and apply what you learn in your project.
- **Teams porting an application with agents** (advice from the Lens Coach team) — plan phase 0 (design system, navigation, dependency injection, static assets) before porting the first story, and move every mechanical step into a script.
- **Anyone who wants to go deeper on Service Bay** — contact Rahul Grover or Akshay Kulkarni, who offered to answer questions and share what they have learned.

## Notable details
- **The Lens Coach demo used a real change from user feedback.** The app has a practice mode before the user inserts the lens: it checks eye and hand position, eye gaze and blinking, and each of three items must turn green. The goal is to encourage the user rather than catch mistakes. The change shortened the last step from five seconds to three, and kept a hand-position label green once the hands were placed correctly instead of letting it turn grey again. The change was already committed to the iOS codebase.
- **`document-feature` run from VS Code:** Iryna Yatskevich selected it from the custom agents, passed the Git commit hash, and the agent first set up its telemetry (tokens). It drafted a review document describing how it would change the Confluence documentation; after the human review, she published and the agent continued. It then updated the story in Confluence and reported that no migration change was needed because that story had not been migrated yet. Its metrics log showed **about four minutes of work for a little over $1** (with input, cached and total cost broken out).
- **Two ways to run the agents:** from Visual Studio Code (WebStorm is also supported) or from the command line through Copilot CLI. The CLI route has no human review step; it is meant for automation and for triggering the agents from other systems. The demo ran `prepare-story` from the CLI and showed the preparation document and time log it produced, then the migrated web view.
- **The deck dates the first recorded agent run to 23 June 2026.**
- **Why novel features go to humans:** many iOS features are experiments (such as measuring the distance between a finger and the eye) that may be rejected, so the pipeline sends them to human exploration instead of `implement-feature`, and `verify-feature` characterises them instead of checking acceptance criteria.
- **Iryna Yatskevich cited a study** that a large share of potential contact-lens users give up after an unhappy first experience, which is the problem Lens Coach addresses. The exact figure is unclear in the transcript.
- **Jit described the AIOps team as already at "stage five"**, with a solution in production.
- **The live Service Bay demo** showed the tenant-lead view. The repave calendar holds scheduled entries per application — for example an application called Mercury, with development, integration and UAT environments. A workflow is an orchestrator that runs steps in sequence and calls an agent or MCP server where needed. The live workflow listed service-request creation (an MCP call to Jira), image migration, VM build, toggle (the blue-green switch), destroy, and service-request closure, with some steps done and others scheduled for the next day.
- **The recorded demo** (the platform is in production, so no live run was shown) set up a business unit with its services (MS SQL databases, compute, applications and their environments), then ran a workflow end to end:
  1. Prepare a runbook and publish it to Confluence.
  2. Create a service request in Jira.
  3. Build the VM, triggering a Jenkins pipeline through a custom MCP tool and monitoring the build status.
  4. Call a Google ADK-based agent to extract the build logs. If the build failed, the agent does root-cause analysis and says how to fix it.
  5. Toggle, send notifications, and destroy the old VM.
  6. Close the service request and notify all parties.
  - Custom notification MCP tools send email, Slack and Teams messages at each stage, because every team must know about production activity.
- **Workflows run for days or weeks — some for more than 30 days.** Done manually, one person had to track five or six separate dates and be available at specific times. Rahul Grover: "we have tried to bring the human in the loop only as a governance. Otherwise, everything is now system driven."

## Open questions / Q&A
- **No questions were asked during the session.** Rahul Grover opened the floor at the end of the AIOps demo and the host closed the session straight after. Rahul Grover and Akshay Kulkarni offered to answer questions offline.
- **Service Bay's impact figures are expectations, not measurements.** The 50–60% and 40–50% figures were described as "envisioned" and "calculated", with the work in progress; no measured results from the production MVP were given.
- **Which Service Bay steps need human approval** was not shown: human-in-the-loop is mandatory on "all key steps", but the demo did not show where the approval gates sit in the repave workflow.
- **What "stage five" means** in Jit's description of the AIOps team was not explained.
- **Lens Coach story counts differ across sources:** the deck gives 43 stories for the React Native lane, and Iryna Yatskevich said 44 in the talk. The deck also cites 71 stories in the recovered specification and "about 87" stories in the migration scope, without explaining how the two numbers relate.
- **Small inconsistencies on the cost slide:** the model breakdown lists 94 + 12 = 106 runs against 107 in total. The next-steps slide mentions "the same five agents" while Pipeline 2 shows three; the other two are not named.
- **The 472-hour human baseline was estimated by hand** before the work started, not measured on a human-only port.
- **How the hyperfactory would be governed** (when the run record edits an agent without a person) and when it would arrive were not stated.
- **How and where the Lens Coach team will share** its practices, cost-counting solution and migration pipeline was not stated.
- **The Service Bay data work** — data cleanup and the knowledge graphs being built — was named as the biggest challenge but not described in detail.

## Glossary
- **AI/Run Mission 2026** — EPAM's company-wide program in which teams build AI-native delivery systems ("AI factories"), running June to December 2026.
- **AI Factory** — the AI-native delivery system a team builds: agents, pipelines and human gates that produce working software or operations.
- **Milestone 1** — the mid-program check-in; teams submit the completed check-in template and supporting artifacts to LEAP between 15 and 30 September 2026.
- **Milestone 2** — the teamwork-and-scaling stage, 16 September to November 2026, ending in Grand Final submissions.
- **LEAP** — the internal portal hosting the program: team pages, the participants list and artifact upload.
- **LEARN** — EPAM's learning platform, where the self-study course runs and where completion is recorded.
- **AI tutor** — the course assistant that guides a learner through the published course repository.
- **AI coach** — an assigned mentor supporting a team of four or more members.
- **WIDE / DEEP** — the two parts of the self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **Story point (SP)** — a unit of estimated effort for a story; the Lens Coach team uses it to price agent work against a human estimate.
- **Human gate** — a point in a pipeline where a person reviews the agent's output before the next stage starts.
- **Spike** — an exploratory task for a novel feature, where the question comes before the specification.
- **Characterize mode** — a `verify-feature` mode that records what a novel feature actually does, instead of checking it against acceptance criteria.
- **Delta story / delta row** — the entry added to the migration board when an already-ported iOS feature changes, so every platform picks up the change.
- **Target architecture document** — the Lens Coach team's rules for the destination platform, extended whenever an agent makes a new kind of mistake.
- **Phase 0** — the groundwork a port depends on (design system, navigation, dependency injection, static assets), to be planned before the first story.
- **Context exhaustion** — an agent run failing because it has used up its context window, often in the middle of a tool call.
- **Lane** — one migration target stream, such as web or React Native, served by the same set of agents.
- **Hyperfactory** — here, a factory that tunes its own agents from the recorded cost, corrections and verdict of each run.
- **KTLO / KTSC** — Keep the Lights On (run and support) and Keep the System Current (upgrades and platform engineering).
- **Repave** — rebuilding a server from a fresh OS image with its applications redeployed, instead of patching it in place.
- **Toggle (blue-green switch)** — switching traffic from the old server to the newly built one before the old one is destroyed.
- **SR (service request)** — a ticket raised in Jira to request and track an operational change.
- **ITSM / CMDB** — IT service management (ticketing and change processes) / configuration management database (the inventory of infrastructure and how it relates).
- **RCA** — root-cause analysis: working out why something failed.
- **HITL (human-in-the-loop)** — a design where a person must approve key automated actions.
- **MCP (Model Context Protocol)** — a standard way for AI agents to call tools; Service Bay uses MCP servers for deterministic steps such as creating Jira tickets.
- **GitHub Spec Kit / spec-driven development** — an open-source framework where requirements, plans and tasks are written as specifications first and AI generates code from them.
- **Driveway** — Cotality's Backstage-based developer portal ("innovation garage"), into which Service Bay is built as a plugin.
- **Backstage** — an open-source framework for building internal developer portals.
- **Service Bay** — the AIOps team's autonomous operations platform for compute and database infrastructure.
- **LiteLLM** — an open-source gateway that routes calls to different LLMs and applies limits and access control.
- **Model Armor** — the guardrail layer in Service Bay's stack that checks model input and output (PII, toxicity, prompt injection).
- **Google ADK** — Google's Agent Development Kit, used to build Service Bay's agents.
- **GKE Enterprise** — Google Kubernetes Engine Enterprise, where Service Bay's core platform runs.
- **Phoenix Arize / Vertex AI Search** — an LLM observability tool / Google's search service used for retrieval (RAG); both are among the Cotality shared services Service Bay reuses.
- **AIOps / auto-healing** — using AI to detect, diagnose and fix operational incidents; auto-healing is the stage where the fix is applied automatically.

## Where to follow up
- **Lens Coach AI factory** — Iryna Yatskevich, Strategic Agentic Synergy Department (0418-JAJ-MTIR). No repository or public link was given; the team named sharing its approach, cost counting and migration pipeline as a next step.
- **Service Bay** — Rahul Grover and Akshay Kulkarni, AIOps team (0303-CLGX-COMS), who offered to answer questions offline; the team's AI coach is Jit. The platform runs inside the client's portal, so no public link was given.
- Session recording (EPAM VideoPortal):
  https://videoportal.epam.com/video/RYpvogA7
- Milestone 1 check-in template and guide:
  https://epa.ms/milestone-1-guide
- Invite participants from your account to your team:
  https://epa.ms/ai-run-26-participants
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Program AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Program information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 23 September 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
