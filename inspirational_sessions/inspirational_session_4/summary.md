# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #04 — Summary

**Date:** 1 July 2026 · **Session:** Inspirational Session #04 (Week 4 of AI/Run Mission 2026) · **Duration:** ~47 min (8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, organizer) · Illia Hrybko (lead coach — repository walkthrough) · Rajeev Gupta (VP, AI Modernization) · Ivan Artsiomenka (Senior Delivery Manager, AI Modernization)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
EPAM's AI Modernization practice walked through how it takes legacy estates — mainframe, COBOL, Delphi, old Java/.NET — from discovery to production using agentic pipelines, across engagements from $65K to $5M+. The transferable lesson for teams: on codebases of millions of lines, coding agents pointed at raw source hallucinate badly, so discovery runs against a queryable code graph instead, a validation agent screens the output, and a human SME signs off at each step. Week 4 also opened the teamwork phase — over 200 teams have registered and registration closes 8 July.

## Context
This was the fourth weekly inspirational session of AI/Run Mission 2026, EPAM's program to build end-to-end, AI-native, self-improving delivery — orchestrated by humans — running in production by the end of 2026. Week 4 is the transition point: the self-study/groundwork phase gives way to Milestone 1 (teamwork), which runs July to 15 September. The session ran in three parts — program status from host Maksim Ramanau, a walkthrough of the curriculum repository by lead coach Illia Hrybko, then the main talk on legacy modernization from Rajeev Gupta and Ivan Artsiomenka, closing with audience Q&A. The next session is the following Wednesday, 8 July 2026.

## Core message
On large legacy systems the binding constraint is not generating new code — it is producing a trustworthy understanding of the current state. EPAM's approach inverts the obvious move: rather than pointing a coding agent at the source, it loads the code into a graph representation, queries that, and has agents plus human SMEs validate each extraction before any target design begins. Delivery then proceeds in waves — neither file-by-file nor whole-project-at-once — so each increment stays small enough for a human to review.

## Key points

**Program status**
- **Program goal restated:** build E2E AI-native self-improving delivery, orchestrated by humans, in production in 2026. This is the prerequisite for the December final submission.
- **Scale:** 13,762 bootcamp participants; 8,241 have started self-study (59.8%); 201 have completed the WIDE part (1.4%); 144 have completed the full self-study course (1%).
- **Over 200 teams** had registered as of the session date.
- **AI Coach assignment starts around 15 July 2026** (stated as "in two weeks"). Coaches go to teams of 4+ members, and a team's self-study completion ratio is a priority factor in allocation.
- **The full self-study course, including the Assembly Line track, is now published.** The course stays open until September, but participants are advised to finish in July to free the rest of the time for teamwork.
- **The participants page is live** on leap.epam.com — find other participants by primary project, account, location, primary skill, or team code. Maksim Ramanau credited the Leap team with shipping the most-requested feature quickly.

**The curriculum repository (Illia Hrybko)**
- The repository carries the same core theory and practice as the Learn Portal, plus three additions aimed at different learning styles and time budgets.
- **Module summaries** — key topics and main ideas per module, for orienting before a module or recapping after one.
- **Fallbacks** — completed kata outputs, i.e. solved versions of the practical tasks. Because katas chain into each other, a fallback lets a learner who skipped or got stuck on one task resume at the next step rather than abandoning the series. Illia Hrybko's stated preference order: do the kata yourself; failing that, read the fallback and understand the logic; skipping entirely is the worst option.
- **Agent-friendly structure** — the repository works as a knowledge base for AI coding agents (CodeMie Claude, CodeMie Codex, or other approved tools), with profile setup instructions in the README. Sensitive information has been removed, so personal subscriptions can be used.
- The agent can summarize modules, extract key messages, explain unclear parts, and walk through katas, and the learner can adjust tone, complexity, example density, or switch to their native language.
- **Live demo:** an agent asked to explain the L3 maturity level returned key messages, a short summary, an L2-vs-L3 comparison table, and a list of sources drawn from the repository.
- **The repository does not replace the Learn Portal.** Progress is still tracked there, and modules must be marked complete on the portal.
- A follow-up demo on using the agent against a specific topic or kata is planned for the next session.

**Why legacy modernization, and what EPAM offers (Rajeev Gupta)**
- **Legacy systems** are defined as: outdated technologies, no documentation, SMEs unavailable or retiring, tightly integrated with the rest of the estate, and monolithic. Examples given: mainframe, AS/400, Visual Basic, Delphi, old Java, old .NET, C/C++, PHP.
- **Observed symptoms at clients:** code that cannot be compiled quickly, releases only once every three to six months, time-to-market in months rather than weeks, and high cost of change because few people understand the system and any change has wide impact.
- **Business impact:** missed revenue opportunities, poor customer experience, inflexible product innovation, and a roadblock to digital and AI transformation.
- **Why now:** LLMs can read and reason about old languages, which is what makes modernizing them "faster, better and cheaper" (deck wording).
- **Three offerings.** *Portfolio Analysis & Disposition* — inventory and score applications, extract requirements, build the business case, and give a per-application disposition (modernize, migrate, sunset, move to SaaS, or re-platform). *Migration* — cloud (VMware→cloud, on-prem→cloud, CSP→CSP) and code (Java X→Y, .NET X→Y, Angular X→Y, tech debt; e.g. Java 8→17, .NET 4→current). *Modernization* — mainframe reimagine/rearchitect, and non-mainframe architecture shifts (monolith→microservices, event-driven), tech-stack shifts (C++→React, Delphi→.NET), and data modernization.
- **The EPAM Modernization Framework runs in three phases.** Phase 1 Portfolio Assessment: inventory systems, codebases, documentation and architecture decisions, then extract and refine source, data layer, business logic, integrations, UI/UX and infrastructure; prioritize and set disposition. Phase 2 Target Design: define target and transition architecture, set up the AI dev ecosystem, customize AI agents and workflows, define pilots. Phase 3 Modernize: run pilots, then Waves 1..n of AI-assisted build and testing, validation and verification, UAT, deployment and support.
- **Five framework milestones:** source and target defined; AI/Run customization complete; pilots complete; Wave 1 apps live with legacy decommissioned; and so on per wave.
- **Transition architecture matters** because large systems take years, not months. The old system stays in production while the new one arrives, so the bridge between them has to be designed to avoid business disruption.
- **A feedback loop is part of the design:** what works for one module may not work for the next ten, so the agentic ecosystem is expected to mature as parallel teams use it.

**Accelerators**
- **Four accelerator products:** the AI/Run platform; ACE (AI Code Explorer) for Java, Python, C, C++, .NET and others; MFLens, the mainframe explorer for COBOL, CICS, copybooks and JCL; and AI/Run DB Modernization.
- **21 agentic fleets/workflows** are listed as demo-ready, including .NET modernization, WPF, Delphi→Angular/C#, Java, Angular, C++ and QA agents, Vue 2→3, VBA→Python, MuleSoft→Apache Camel, DB2 (LUW)→PostgreSQL, SAS→PySpark, Clarion→C#, AEM→Drupal, SAP ECC→HANA, .NET 4.6.1→.NET 10, Java Spring Framework→Spring Boot + React, Angular→React, and IIB→Apache Camel.
- **Most are built on GitHub Copilot and Claude**, with some on agentic swarms. They deploy into the client's own infrastructure, so the client shares no code — which reduces security and governance approval delays.
- **They are not turnkey.** The deck and both speakers state that pipelines need tweaking, fine-tuning and contextualization once a client's codebase, guardrails and technology direction come into play. Demos run immediately; project deployment requires customization work.

**Practice and demo (Ivan Artsiomenka)**
- **Coding agents alone cannot handle millions of lines.** GitHub Copilot and Claude Code produce output, but on inspection it is "less meaningful" and contains hallucinations.
- **Discovery therefore runs on a code graph.** ACE ingests the code into a graph store with a "talk to your code" query interface exposed over MCP, so Claude Code or a GitHub agent queries the graph rather than the source. Ivan Artsiomenka reports "much, much, much less" hallucination this way.
- **A counter-intuitive finding:** feeding an agent *both* the extracted functional requirements and the source code produces worse results than requirements alone, because contradictions between the two trigger hallucination. On many projects they now don't provide the source code at all.
- **Structured output beats prose for review.** Analyzing millions of lines yields 2,000-line Markdown files no one can validate; diagrams, data structures and per-domain briefs are reviewable.
- **Validation agents sit alongside the human.** For a multi-million-line project, each domain generates hundreds of documents — too many for SME review — so a validation agent flags bottlenecks and gaps before human sign-off.
- **ACE Air** was recently announced: the same capability without a CodeMie deployment, running locally, adding forward engineering and architecture bundling for current and target state, and also exposed over MCP.
- **The wave approach sits between two extremes.** File-by-file editing with Copilot or Claude Code is one end; tools like AWS Q are the other — upload the whole project, wait ~40 minutes, receive a pull request with 2,000 changed files that is hard to navigate, review or accept.
- **Decomposition follows the domain model.** Microservice boundaries come from business capabilities identified during discovery, and each domain gets its own target architecture, detailed specification and architecture decision brief — sized for human review.
- **Implementation is phased and spec-driven:** architecture foundation first, then the API gateway, then one data model at a time, with generated epics and tickets carrying acceptance criteria in Gherkin format for end-to-end test generation, pushed to JIRA via the client's JIRA/Confluence integration.
- **Evaluate the agent, not only the output.** Frameworks such as Microsoft's AgentRC measure how effective an agentic flow is: loop count, which skills were used, how often it falls back to source code, and hallucination level.
- **An automated review gate** built on GitHub Actions and hooks performs AI code review and fixes, labelling PRs "need fix" / "need test" to check each change against the agreed specification and reduce human review load.

## Decisions & deadlines
| Date | What it gates |
|---|---|
| 24 June – 8 July 2026 | Team registration window |
| 1 July 2026 | This session ("we are here"); teamwork phase begins |
| ~15 July 2026 | AI Coach assignment starts (stated as "in two weeks") |
| July 2026 | Recommended (not required) completion date for the full self-study course |
| July – 15 Sept 2026 | Milestone 1 (teamwork): teams design delivery workflows on L3 principles; coaching, inspirational and demo sessions |
| 15 September 2026 | Mid-checkpoint / interim report |
| 16 Sept – November 2026 | Milestone 2 (teamwork and scaling): teams scale solutions and submit for the Grand Final |
| September 2026 | Self-study course closes |
| December 2026 | Grand Final; winners awarded; learnings promoted internally and externally |

## Action items
- **All participants — complete the WIDE part and start the DEEP part.** Finish in July if you can; the course stays open until September but the teamwork phase needs the time.
- **All participants — register your team** before 8 July 2026, bringing diverse roles: more people and roles means larger impact and more team resiliency.
- **All participants — track progress on the Learn Portal**, not only in the repository. Mark modules complete there.
- **Teams under 4 members — recruit** to qualify for an AI coach, and raise the team's self-study completion ratio to improve allocation priority.
- **Participants looking for teammates — use the participants page** on leap.epam.com, filtering by account, location or primary skill.
- **Anyone with migration or modernization experience — contact Rajeev Gupta and Ivan Artsiomenka.** They asked for practitioners to share experience so the accelerator pipelines can be enriched, and offered help to teams currently building in this space.
- **Teams with a production modernization case — propose it** to the AI Modernization practice; they offered to trial accelerators on real production cases.

## Notable details
- **Recent engagements shown (client names not disclosed on the deck):**

  | Engagement | Contract | Status |
  |---|---|---|
  | Multiple modernization engagements (mainframe/COBOL) | $5M+ fixed price | In progress |
  | Reverse engineering of a mutual fund accounting platform | $65K fixed price in 2026 | Completed |
  | Product re-architecture (.NET 8/AngularJS → .NET 10/Angular) | $750K T&M | Completed |
  | PLC modernization (C → structured text / function block / ladder logic) | $200K fixed price | In progress |
  | Equity modernization (Java, AWS) | $500K fixed price | In progress |

- **Outcomes on the completed mainframe/COBOL work:** reverse engineering of 5M+ lines of code, extracted business capabilities, generated PRD documents, established current/target/transition state architecture and low-level design.
- **The mutual fund accounting engagement** reverse-engineered 300K lines of code, mapped end-to-end processes, extracted business logic and requirements, and identified data and integration dependencies — a four-to-six-week engagement.
- **The PLC engagement** is driven by scarcity of C expertise: manufacturing machines run programmable logic controllers in C, and the industry is moving to structured text, function block and ladder logic.
- **"Most of them are fixed price, outcome-based"** — Rajeev Gupta's framing of the commercial shift, on the grounds that clients want a problem solved rather than time billed. Four of the five sample engagements are fixed price; one is T&M.
- **The live demo ran on an open-source banking project of more than one million lines**, decomposing "account and client management" into a microservice per business capability.
- **Deck slide 16 lists an "AI Modernization Pipeline Demo"** — this is the demo Ivan Artsiomenka ran live rather than separate material.

## Open questions / Q&A
- **Which workflows can be fully automated, and which need a human in the loop?** Rajeev Gupta: not full agent autonomy at this point. Enterprise applications run to millions of lines, not 20–30K, so a human validates at every step — particularly when reverse engineering extracts business rules, features or test cases. Agents can reach roughly 90%; the remaining 10% requires human effort to review, verify, validate and decide. Ivan Artsiomenka added that hallucination grows with project size, so the work is tuning agents alongside an SME.
- **Do the current-state exploration tools map business rules and flows from the existing codebase?** Rajeev Gupta: yes — business rules and process flows are among the most common client requirements, and current tooling extracts both. This is where clients start to understand their own monolith. He added a caveat: a validation check and an error condition can each be misclassified as a business rule, so SME input is needed to give the agent the context to tell them apart.
- **Are the accelerators production-ready, and can they be used on existing production projects?** Rajeev Gupta: some are in production — .NET upgrade, Angular upgrade, mainframe modernization, MuleSoft→Apache Camel. Others remain at demo/POC stage. Ivan Artsiomenka added ACE, ACE Air and MFLens to the production-ready list.
- **Unanswered:** further audience questions in chat were left for Ivan Artsiomenka to address after the session; those answers are not in the recording.

## Glossary
- **AI/Run** — EPAM's AI-native delivery program and the platform family behind it (AI/Run platform, AI/Run accelerators).
- **L3 (AI-native)** — the maturity level the program targets: delivery workflows built around AI agents with humans orchestrating, beyond L2 assistant-style usage.
- **WIDE / DEEP** — the two self-study tracks: WIDE covers every role at a working level; DEEP goes to specialist depth in your own role.
- **Assembly Line** — the self-study track covering the end-to-end assembled delivery workflow.
- **Kata** — a short, time-capped practical exercise in the self-study course; katas chain, each consuming the previous one's output.
- **Fallback** — a completed kata output published in the repository, usable as a reference or as a starting point when a kata was skipped or blocked.
- **Disposition** — the per-application decision on what to do with a legacy system: modernize, migrate, sunset, move to SaaS, or re-platform.
- **ACE (AI Code Explorer)** — EPAM's code-graph tool, deployed inside CodeMie; loads a codebase into a graph store queryable over MCP. **ACE Air** is the standalone build that runs locally and adds forward engineering.
- **MFLens** — EPAM's mainframe code explorer for COBOL, CICS, copybooks and JCL, used to reverse-engineer current state.
- **CodeMie** — EPAM's AI software-delivery platform.
- **Wave-based delivery** — modernizing in successive batches of applications or modules, each going live and decommissioning its legacy counterpart, rather than a single cutover.
- **Transition architecture** — the interim design that lets the legacy system and its replacement run together during a multi-year modernization.
- **Human in the loop** — a required human review, validation or sign-off step inside an otherwise automated flow.
- **PLC (programmable logic controller)** — the industrial controller running manufacturing machines; programmed in C, structured text, function block or ladder logic.
- **Gherkin** — the given/when/then syntax for acceptance criteria, used here to generate end-to-end tests.
- **PDLC / SDLC** — product and software development lifecycles.
- **T&M (time and materials)** — billing by effort spent, contrasted with fixed-price outcome-based contracts.

## Where to follow up
- Program information and registration:
  https://epa.ms/ai-run-2026
- Full self-study course (including Assembly Line):
  https://epa.ms/ai-run-26-self-study-course
- Curriculum repository (summaries, fallbacks, agent-as-tutor setup):
  https://epa.ms/ai-run-26-curriculum-repo
- Team registration:
  https://epa.ms/ai-run-26-team-registration
- Participants page (find people by account, location, skill):
  https://epa.ms/ai-run-26-participants
- Program AI Assistant, for questions:
  https://epa.ms/ai-run-mission-assistant
- Org team, if the assistant doesn't have the answer: OrgAIDeliveryProgram@epam.com
- **Next session:** Wednesday 8 July 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST
