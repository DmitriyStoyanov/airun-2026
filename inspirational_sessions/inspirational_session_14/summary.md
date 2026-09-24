# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #14 — Summary

**Date:** 9 September 2026 · **Session:** Inspirational Session #14 (Week 14 of AI/Run Mission 2026) · **Duration:** 49 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Illia Hrybko (host, program org team) · Roman Sinyakov (Director, Delivery Management) · Saniya Jeswani (Product Manager I, HiveMind) · Riyaj Shaikh (Systems Architect I, HiveMind). Akyl Zholonov (Senior Software Engineer, AI Coach) is credited on the deck for the HiveMind demo but did not speak.
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
Two ways to get governed AI into a team's hands. Roman Sinyakov showed how **one shared CodeMie project becomes a team's AI gateway** — a project-level budget approved once by the Client Partner instead of a licence approval per person, plus a **CodeMie Proxy that puts CodeMie's enterprise models inside VS Code with no GitHub Copilot licence**, using the BYOK support a June VS Code update added. He built that proxy integration himself as an outside contributor, because CodeMie is open source. Then the program's **first team demo**: the HiveMind team (engagement 0426-CTCO-AMS) presented an AI factory with a shared UI, where a **context library** built from Jira, Confluence and existing code carries one context across requirements → planning → development → deployment → QA, a human approves at every handoff, and per-story, per-model **tokenomics** is visible to the project. On the program side, **Milestone 1 submissions open 15 September and close 30 September 2026.**

## Context
This was the fourteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program to build end-to-end, AI-native delivery systems that run in production in 2026. Week 14 sits **six days before** the 15 September 2026 mid-checkpoint that closes Milestone 1 (teamwork). Milestone 2 (teamwork and scaling) runs 16 September to November 2026; the Grand Final winners are awarded in December 2026.

The session ran in three blocks: Illia Hrybko on program status, the Milestone 1 submission window and the Week 14 focus; Roman Sinyakov on making LLM access work for AI/Run teams, with a live demo; then the first team demo of the program — Saniya Jeswani and Riyaj Shaikh presenting HiveMind. The HiveMind demo was cut short for time before it reached the end of the flow.

## Core message
Two threads, one per talk.

**On LLM access (Roman Sinyakov):** the blocker for most teams is not tool availability but the shape of the access. EPAM has plenty of AI tooling, but no consolidated way to give a *team* budgeted, tracked, client-safe model access. One shared CodeMie project supplies all four — permissions, budget, model access and usage analytics in one place — and the CodeMie Proxy extends it to the IDE the team already uses.

**On HiveMind (Saniya Jeswani):** when several people deliver one project with AI, the questions a client asks are not about code quality — they are "how was this task's context established, who approved it, what did it cost, and how is this factory governed." HiveMind answers those by making the factory a shared UI with one context library underneath, a human approval at every handoff, and a recorded trail of what happened and why.

## Key points

**Program status (Illia Hrybko; deck figures dated 9 September 2026)**
- **1,059 teams registered**, with **6,305 people on a team** and an **average team size of 6.0**. **10,297 registered participants are still not on a team.**
- **Team size breakdown:** 104 teams with one person (9.7%), 71 with two (6.6%), 98 with three (9.1%), and **804 teams (74.7%) with four or more members** — the bar that qualifies a team for AI coach support.
- **138 AI coaches** support the program. **32 qualifying teams are still waiting for a coach**; the **next assignment wave is Thursday 10 September 2026**.
- **The most recent wave ran Thursday 3 September 2026** and assigned **12 additional AI coaches supporting 60 teams**.
- **Self-study completion ratio inside a team remains a stated factor in AI coach allocation priority.**
- **Self-study: 16,783 total participants.** 10,835 have started the course (64.5%); 3,786 have completed onboarding (22.5%); 965 have completed the WIDE part (5.7%); **878 have completed the full self-study course (5.2%)**.
- **The self-study course stays open to all participants** through the teamwork phase. Illia Hrybko's stated message on the numbers was to keep going and apply the course directly to the team's AI factory.

**Milestone 1 (Illia Hrybko)**
- **The submission window opens 15 September and closes 30 September 2026.** During that period the team completes the Milestone 1 check-in form as an HTML file and uploads it to LEAP, with any supporting artifacts that demonstrate progress.
- **Review the form as a team before submitting**, so the answers reflect the current state of the AI factory and project delivery.
- **It is a check-in, not an evaluation.** Its purpose is to show the org team where a team currently stands and — Illia Hrybko's stated main question — where support would be most useful.
- **Book up to one hour** with the team to fill it in; the deck states one hour should be enough.
- **Start reviewing the [check-in template](https://epa.ms/milestone-1-guide) now**, so everyone knows what information the team will need to provide.

**Week #14 focus**
1. **Prepare for the Milestone 1 check-in** — review the template, book the meeting, gather the current state: what is working, what is not, and where extra support is needed.
2. **Strengthen your team** — invite at least one new member from your project or account, and look for additional hands, skills and perspectives.

**Make LLM Access work for AI/Run teams (Roman Sinyakov)**
- **The problem, stated as three frictions on the deck:** educational licences cannot be used for client code and carry very limited budget capacity; business licences require Client Partner approval **for every team member**; and small teams have no simple user management or clear budget tracking.
- **His own context:** the team delivers for Telefónica Germany, a highly regulated client with a narrow set of capabilities on the client side. The team works in VDIs, so most AI enablement has to happen on the EPAM side — which is what pushed him to look for a shared, governed approach rather than per-person tooling.
- **The solution is one shared CodeMie project as the team's AI gateway**, with budget, permissions and model access all aligned to the project. Three steps: **create the project** in CodeMie as the team's shared home; **request budget** — get Client Partner approval and have it assigned to the project; **add team members**, at which point the project becomes a CodeMie profile.
- **Name the CodeMie project exactly as the project is named in staffing.** Roman Sinyakov called this out as important for budget assignment to work.
- **Budget approval is semi-manual today.** A Confluence page carries a template: fill in the mail defining the budget amount, get account manager approval, then take that approval to the CodeMie team for allocation.
- **Members are added with roles** and can be unassigned and reallocated by the project admin.
- **The missing piece was the IDE.** CodeMie CLI, CodeMie Code and CodeMie Codex covered terminal work, and CodeMie Proxy already supported Claude Desktop — but the team was used to Visual Studio Code, where the normal path is GitHub Copilot.
- **A June Visual Studio Code update added BYOK** (bring your own keys), which allows API-based access to any custom-configured LLM. That is what made a CodeMie-backed VS Code possible.
- **So he built it himself.** CodeMie is open source, so he went into the codebase and added the VS Code capability to CodeMie Proxy — as a contributor, not a member of the CodeMie team.
- **With this path you need no GitHub Copilot licence.** Authentication is automatic through CodeMie SSO and the models are the ones CodeMie provides.
- **A CodeMie profile bundles two things:** how you authenticate (personal or project) and the default model. Profiles are reusable across other CLI tools, including CodeMie Claude Terminal — Anthropic's Claude CLI wrapped to authenticate directly against the CodeMie backend.
- **Token lifetime after CodeMie SSO authentication is 24 hours.**
- **`CodeMie profile switch`** moves between profiles — the stated use is charging learning work to your personal budget and project work to the project budget.
- **`CodeMie proxy connect vscode`** starts a small local proxy server that passes calls through to CodeMie, and prints the setup instructions. The CodeMie model list then loads into VS Code's custom-model panel, where you set the API key from the instruction and can hide models you don't need. Models appear marked as CodeMie in the picker.
- **All coding activities and agentic flows are supported** — the capabilities already available through GitHub Copilot.
- **One stated limitation: inline tab completion is not supported.** Roman Sinyakov's framing: that is not what AI factories are for — AI/Run targets autonomous work with a human in the loop, which this path does support.
- **CodeMie Analytics closes the loop.** Select the project and see tokens spent per person and per period, which models were used, and spend per person over a longer window. He stated it is available to every user.
- **Client production code is in scope where agreed**, because CodeMie runs on enterprise LLMs.
- **The closing ask: contribute.** CodeMie is open source — review the code, star the repositories, fork the project. He suggested using your own agentic system on the codebase to have it explain how things work before proposing a change. That contribution path is how he came to the project himself.

**HiveMind — an AI factory for software development (Saniya Jeswani, Riyaj Shaikh; engagement 0426-CTCO-AMS)**
- **The problem is not whether AI works — it is what a larger team cannot answer about it.** Saniya Jeswani listed the client-facing questions: how was the context of this task established, who approved it, what did it cost to deliver this task using AI, and how is the factory governed.
- **Three recurring gaps:** *context collaboration* — specs and prompts sit on individual machines, so finding a project's context means checking several sources; *process discipline* — collaborators use the same agent in different ways, so a single factory produces inconsistent artifacts with no evidence of consistency; *AI spend* — no way to explain cost per story or per feature, or to check whether similar tasks consume similar tokens.
- **HiveMind is a factory with a shared UI.** Agents do the development work; people are involved at every handoff; the whole factory carries the same context forward.
- **The context library is built first, at project start.** The project manager loads whatever exists — Jira, Confluence, existing code, or just the presentation explaining why the sponsor funded the project — and the platform builds a context library that underlies all downstream work.
- **The same context is handed along the chain:** the business analyst writes epics and stories on it, the developer receives both the stories and the same context and moves into solutioning, design, code and review, and QA tests and verifies against it.
- **The platform flags context drift.** If a stakeholder change makes the answers change, the model raises it — "this seems to be changing the context, do you still want to do this?"
- **Five stages after discovery:** requirements, planning, development, deployment, QA. Discovery is deliberately not counted as a stage — it is where the context library is established.
- **A human reviews and approves or rejects at each handoff**, gated by role and access, and every step is recorded as evidence of what happened and why.
- **On tokenomics, the goal is learning, not capping.** You can see which model, for which feature, on which story, consumed how many tokens, and set a project cap — but the stated intent is to notice that a similar feature might run on a cheaper model, and to optimise cost per run alongside output quality.
- **Architecture, as presented:** a shared web portal, an API gateway connecting to project materials, context discovery, and planner, developer and QA agents. Agents run in per-run pods with model APIs that can be swapped and skills that can be updated per project.

**HiveMind — the live platform (Riyaj Shaikh)**
- **Status: "MVP plus ready"** — being fine-tuned and upgraded, with deployment to customer premises planned but not done.
- **Admin console** shows active projects, token consumption (including the last seven days), pipelines executed and their success rate, cost of tokens per project, which phase consumes the most tokens, and phase-level observability including which phases are failing in which projects.
- **Service health view:** the platform's own microservices, each with an independent lifecycle — environment uptime, which branch is deployed, which merge request was deployed, and the last merged pull request per service.
- **Users are imported through the Confluence integration.** A project administrator is granted permission and onboards the project; everyone in Confluence or Jira receives an invitation email, and on accepting **inherits their Jira/Confluence role inside HiveMind** — a developer can develop, a BA can edit BA files.
- **Integrations today: Jira, GitHub, GitLab, Confluence**, with more planned. Each can be live-tested, synced, retested and disconnected from the admin view.
- **System settings are project-overrideable:** API keys per project, feature flags to switch off features a project doesn't need, and security settings — session management, maximum login attempts, SSO.
- **Daily limits are enforced per project:** approved pipelines per day and tokens per day. Crossing the limit blocks the project, so AI spend cannot overrun.
- **Models are registered with their pricing**, which is what makes per-model tokenomics possible. A configurable confidence score governs the context library.
- **An audit log** records who logged in, when, and which project they accessed.
- **The analytics layer doubles as the evaluation surface:** every LLM call and phase-wise execution is analysed, and agent evaluations run on failure rate, confidence and uptime. Riyaj Shaikh's framing: this data is what you use to fine-tune the agents and skills everyone else is using.
- **Spend is shown in dollars** — per service, per phase, per project, and per model.
- **Onboarding is a wizard** that branches on **greenfield versus existing codebase**. Greenfield: upload or link a PRD and the project starts. Brownfield: configure Confluence, Jira and GitHub, and the platform pulls the detail from there.
- **Project health status runs before the project is onboarded.** It surfaces known gaps and tech debt, because these will otherwise degrade agent execution — inconsistency, operational tech debt, poor test coverage. Riyaj Shaikh's stated reason: "instead of blaming AI to not produce good results," you see the known issues you have to fix first.
- **You can act on a gap from the report:** create a Jira ticket directly from a high alert with context on why the gap exists and how to fix it, or accept the risk and have it listed under accepted risks. You can also interrogate a gap conversationally to understand why it matters.
- **The context library is built on OpenSpec and Spec Kit.** It syncs on every code merge and can be re-synced manually from Git; all specs are visible in the UI.
- **Keeping the spec current is what pays off.** On the next execution the AI points to inconsistencies against it — the demo showed contradictions raised during design and planning because the context library and the Jira ticket disagreed: the code says one thing and the BA spec another.
- **A story runs through explicit phases** — discovery, then design and planning (interrogation, spec generation, design, implementation planning) — each requiring an explicit next/approve. The Q&A is recorded: the questions the AI asked and the answers the human gave during story development.
- **Specs are approvable artifacts:** spec generation, design spec, and implementation planning with task-by-task tracking — a UI over what OpenSpec and Spec Kit do in files.
- **Stories are auto-classified.** A story classified as small skips SDLC phases it doesn't need.
- **During development the agent raises a reconciliation report** — the conflicts it finds between requirement and code. The human reads it and responds, choosing from dynamically generated options such as accepting the recommendation.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **Thursday 10 September 2026** | Next wave of AI coach assignment to qualifying teams (32 teams waiting). |
| **15 September 2026** | Milestone 1 mid-checkpoint and interim report; the submission window **opens**. |
| **15–30 September 2026** | Milestone 1 submission window. The check-in HTML plus supporting artifacts are uploaded to LEAP. |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final; winners awarded, learnings promoted internally and externally. |
| **Wednesday 16 September 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **HiveMind deployment to customer premises** — stated as planned and hoped for ("soon"), with no date.
- **No date was set** for the additional HiveMind integrations beyond Jira, GitHub, GitLab and Confluence.

## Action items
- **All teams** — review the [Milestone 1 check-in template](https://epa.ms/milestone-1-guide) now, and book up to one hour with the team to fill it in between **15 and 30 September 2026**. Upload the HTML plus supporting artifacts to LEAP.
- **All teams** — before submitting, review the answers together so they reflect the real current state of the AI factory and delivery, and name where support would help most.
- **All teams** — invite at least one new member from your project or account via [the participants list](https://epa.ms/ai-run-26-participants); look specifically for missing hands, skills and perspectives.
- **Participants not on a team (10,297)** — join an existing team or form one via [the team finder](https://epa.ms/ai-run-26-teams).
- **All participants** — keep setting aside regular time for the self-study course and apply it directly to the team's work and AI factory.
- **Team leads who need governed LLM access** — create a CodeMie project named exactly as the project is named in staffing, request Client Partner budget approval using the template on the CodeMie budget-allocation Confluence page, take the approval to the CodeMie team for allocation, then add members with roles.
- **Engineers on those teams** — install CodeMie CLI, add a profile for the project (CodeMie SSO authentication, then pick the project from the list it returns), and run `CodeMie proxy connect vscode`, then set the API key in the VS Code custom-models panel per the printed instruction.
- **Anyone with an idea for CodeMie** — review the code on GitHub, star the repositories, fork and contribute. Roman Sinyakov's suggestion: point your own agentic tooling at the codebase first to have it explain how the part you want to change works.

## Notable details
- **This was the program's first team demo.** Illia Hrybko opened by marking it as a milestone for the program — teams going through the bootcamp now presenting their own work rather than only hearing from EPAM's AI practices.
- **An outside contributor shipped the feature.** Roman Sinyakov stated plainly that he is not part of the CodeMie project: he wanted a centralised way of working, CodeMie was open source, VS Code had just added BYOK, so he built the VS Code path into CodeMie Proxy himself. He described the CodeMie CLI as the change that made this class of solution possible.
- **The regulated-client angle is what makes the pattern general.** Telefónica Germany gives the team little room on the client side and VDI-based work, so AI enablement has to be EPAM-side, budgeted and auditable — the same constraints most regulated engagements face.
- **A budget you can actually see.** The stated value of CodeMie Analytics is not the report itself but that spend per person, per model and per period is visible to the project without a separate tracking exercise.
- **HiveMind's health check is a pre-condition, not a report.** Running gap and tech-debt analysis *before* onboarding is framed as protecting the agents from a codebase that will make them look wrong: known inconsistency, operational tech debt and poor test coverage are surfaced as things to fix rather than as reasons the AI underperformed.
- **The specs are the enforcement mechanism.** Riyaj Shaikh's point about OpenSpec: a maintained spec looks like documentation but functions as a contradiction detector — every subsequent execution compares against it and raises where the code, the spec and the Jira ticket disagree.
- **The demo ran out of time.** Illia Hrybko stopped Riyaj Shaikh at roughly the 46-minute mark, before the flow reached the end. Riyaj Shaikh's closing line on the development run — reconciliation report, dynamic options, human response — was "it's pretty much like a dark factory."
- **Deck arithmetic to be aware of.** On the participation slide the team-size breakdown (104 + 71 + 98 + 804) totals **1,077**, and the stated percentages are computed against that figure, while the headline reads **1,059 total teams**. The two figures on the slide do not reconcile. Separately, the transcript states 12 additional coaches were assigned in the 3 September wave, while the deck shows 138 coaches in total.
- **Slides 14–18 of the deck are the HiveMind screenshots** and carry no extractable text; the platform detail in this summary comes from the recording.

## Open questions / Q&A
There was **no Q&A segment** in this session. The scheduled Q&A slide was reached but not worked through — the HiveMind demo overran and the host closed the session directly after it. Threads left open in the material itself:

- **Budget approval is still semi-manual.** Roman Sinyakov described the template-mail-then-CodeMie-team route as "a kind of semi-manual approach for now." No timeline was given for automating it.
- **Is CodeMie Analytics open to every user, or role-gated?** Roman Sinyakov said it is available to every user, with the qualifier "as far as I remember." Not confirmed.
- **Inline tab completion in VS Code is not supported** through CodeMie Proxy. Whether that changes was not addressed.
- **When does HiveMind reach customer premises?** Stated as planned and "hopefully" soon; no date.
- **Which integrations come next for HiveMind**, beyond Jira, GitHub, GitLab and Confluence — "we will be adding more" with nothing named.
- **How HiveMind relates to the wider dark-factory pattern** — invoked twice, at the start as the governance question and at the close as the comparison, but not worked through in the time available.
- **Akyl Zholonov's role in HiveMind** — credited on the deck, but he did not present, so his part of the work is not described in the sources.

## Glossary
- **CodeMie** — EPAM's AI software-delivery platform. Provides projects, budgets, member management, enterprise LLM access and usage analytics; the platform is open source.
- **CodeMie project** — the unit that holds a team's budget, members and model access. Adding members turns the project into a shared CodeMie profile.
- **CodeMie profile** — a named bundle of an authentication path (personal or project) and a default model, reusable across CodeMie CLI tools.
- **CodeMie CLI** — the command-line client and the prerequisite for the VS Code path; also the host of `CodeMie proxy` and `CodeMie profile switch`.
- **CodeMie Proxy** — a small local proxy that gives VS Code and other compatible tools a controlled API boundary onto CodeMie-backed models and project budgets.
- **CodeMie Claude Terminal** — Anthropic's Claude CLI wrapped to authenticate directly against the CodeMie backend.
- **BYOK (bring your own keys)** — the Visual Studio Code capability, added in a June update, that lets you configure access to any LLM through its own API rather than through a GitHub Copilot licence.
- **VDI (virtual desktop infrastructure)** — the remote desktop environment a regulated client provides; it constrains which tools a delivery team can install locally.
- **HiveMind** — the AI factory platform demoed by the 0426-CTCO-AMS team: a shared UI over the SDLC with one context library, human approval at each handoff, and per-story tokenomics.
- **Context library** — HiveMind's store of the project's founding context (Jira, Confluence, code, or a sponsor deck), built at discovery and carried through every downstream stage.
- **Reconciliation report** — HiveMind's list of conflicts the agent finds between the requirement and the code during a development run, presented to a human with response options.
- **OpenSpec / Spec Kit** — the spec-driven development libraries HiveMind's context library is built on; HiveMind provides a UI over them.
- **Tokenomics** — the per-model, per-story, per-feature accounting of token consumption and its cost, used to optimise which model runs which work.
- **Dark factory** — an AI factory running with most or all human quality gates removed. HiveMind was framed against it: the agents produce, but a human approves at every handoff.
- **Milestone 1** — the mid-program check-in on 15 September 2026, submitted 15–30 September as an HTML artifact plus supporting materials on the team's LEAP page.
- **LEAP** — the internal portal hosting the program: team pages, the participants list, and artifact upload.
- **AI coach** — an assigned mentor supporting a team of four or more members through the program.
- **WIDE / DEEP** — the two parts of the bootcamp self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **AI Factory** — the end-to-end, AI-native delivery system each team is building; the subject of the Milestone 1 check-in.

## Where to follow up
- **CodeMie budget allocation, the VS Code proxy setup and the plugin** — the deck links to the CodeMie Budget Allocation Guide, "Connect VSCode through CodeMie Proxy", the VSCode BYOK overview, and the CodeMie VSCode plugin. Open the deck (in this directory) for the live links.
- **Contributing to CodeMie** — the deck links to CodeMie on GitHub, the "How to contribute" guide, and developer onboarding. Questions on the VS Code path go to Roman Sinyakov (Director, Delivery Management).
- **HiveMind** — the 0426-CTCO-AMS team: Akyl Zholonov, Riyaj Shaikh, Saniya Jeswani. No public link or repository was given in the session.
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
- Next session: Wednesday 16 September 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
