# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #12 — Summary

**Date:** 26 August 2026 · **Session:** Inspirational Session #12 (Week 12 of AI/Run Mission 2026) · **Duration:** ~41 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Andrey Audzei (Senior Director, Delivery Management)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
Andrey Audzei presented **DM Desktop**, a plugin of six self-contained AI skills for EPAM delivery and project managers — to-do lists from Microsoft 365, project status snapshots, sprint decks, and the full staffing path from a signed SoW to live Staffing Desk positions. The design choice he kept returning to: **six skills, zero orchestrating agents, zero slash commands** — each skill gathers its own data and produces its own output, every write is previewed and confirmed by a human, and every figure traces back to a real system. In an alpha run with about 30 people, the staffing skills created **38 positions from one real SoW in under an hour**. Version 0.0.2 is published on internal Git today and the invitation is explicit: clone it, adapt it, and build your own.

## Context
This was the twelfth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide bootcamp to build end-to-end, AI-native delivery systems orchestrated by humans and running in production in 2026. Week 12 sits at the end of Milestone 1 (teamwork), **under three weeks** from the 15 September 2026 mid-checkpoint. Milestone 2 (teamwork and scaling) runs 16 September to November 2026; the Grand Final winners are awarded in December 2026. The session ran in two blocks: the program status update and Week 12 focus from Maksim Ramanau, then Andrey Audzei's DM Desktop talk, live demo, and Q&A.

DM Desktop itself came out of delivery-management workshops in EPAM's European delivery units. In May 2026 the team surveyed the DM/PM group for the use cases they most wanted automated, took the top answers, and built the first six as skills. The first version was built in June 2026 for Claude Desktop and Claude Code, then reworked so the skills are model-agnostic and also run in CodeMie.

## Core message
Delivery management drowns in tools and data sources, and the fix is not another central tool — it is a set of small, self-contained skills the delivery manager owns and edits. Andrey Audzei framed DM Desktop as a starting point rather than a product: no orchestrating agents, no hand-offs between skills, every skill fully readable and editable, and the human holding every decision that touches a real system. His closing line for the audience was to take the repository and make it better for their own project, people, and client.

## Key points

**Program status (Maksim Ramanau)**
- **1,021 teams are registered** — **17 new teams** since the previous week's update.
- **5,991 people are on a team** (+85 in a week), with an **average team size of 5.9**. **10,089 registered participants are still not on a team.**
- **Team registration has been extended to the end of September 2026.**
- **247 teams have fewer than four members** — 97 with one person (9.5%), 66 with two (6.5%), 84 with three (8.2%). A team needs **at least four members to qualify for AI coach support**; 774 teams (75.8%) already meet that bar.
- **136 AI coaches** support the program. Of the 774 qualifying teams, **698 have a coach and 76 are waiting.** Coaches are being assigned to newly qualified teams continuously, and more coaches are being onboarded.
- **Self-study: 16,267 total participants.** 10,474 have started the course (64.4%); 3,467 have completed onboarding (21%); 716 have completed the WIDE part (4.4%); **615 have completed the full self-study course (3.7%)**.
- **+145 full-course finishers and 160+ new WIDE finishers** since the previous week's update.
- **Self-study completion ratio inside a team is a stated factor in AI coach allocation priority.**
- **Milestone 1 is a check-in, not a final evaluation of your AI factory.** Maksim Ramanau said it twice: the org team is designing it to be lightweight, teams should not divert significant time from project work to prepare for it, and detailed instructions will follow.

**Week #12 focus — keep building your AI Factory**
- Continue building toward a working AI Factory.
- Identify and close the most important gaps, one at a time.
- Maintain a consistent rhythm.
- Bring blockers and decisions to your AI coach — show what you have already built and come with specific questions.
- Record progress for the Milestone 1 check-in.
- By 15 September, aim to demonstrate progress and the value the team is working to create.

**DM Desktop — the shape of it (Andrey Audzei)**
- **An AI plugin for EPAM delivery managers: 6 self-contained skills, 0 orchestrating agents, 0 slash commands.**
- **Each skill gathers its own data and produces its own output.** No hand-offs between skills are required.
- **The six cases were chosen from a survey**, not invented: the team asked the DM/PM group in May 2026 which scenarios they most wanted automated and preselected the first six from the top answers.
- **Human-in-the-loop is the stated principle.** Every skill previews before it writes; nothing is created, sent, or published without explicit confirmation.
- **Traceable data, no invented numbers.** Every figure in an output traces back to a real source — Jira, Delivery Central, Microsoft 365, or an uploaded document.
- **Built for Claude first, then made agnostic.** The June 2026 version targeted Claude Desktop and Claude Code because that was the fastest way to test whether the approach worked at all; the skills were then reworked to run in Claude Code, CodeMie, or another orchestrator.
- **More than 20 further skills are in progress**, drawn from use cases collected from other projects and people doing the same thing.

**The six skills**

| Skill | Connector(s) | Output |
|---|---|---|
| `make-to-do-list` | Microsoft 365 | Excel workbook — `# · Action · Priority · Description`, sorted High → Low, color-coded rows |
| `managed-service-light` | *Not detailed on the deck* | *Named in the agenda; no detail slide and not demoed* |
| `project-status-retriever` | Delivery Central + Jira + Microsoft 365 | PDF — EPAM-branded Project Snapshot, one section per data source |
| `report-build-deck` | Atlassian Rovo (Jira) | PowerPoint (.pptx) — native editable charts, on-brand fonts and colors |
| `staffing-prepare-roles` | None — reads an uploaded SoW | JSON + Markdown role profiles |
| `staffing-create-position` | Staffing Desk | A live Staffing Desk position (Draft or Open), or a `cannot_create` reason |

- **`make-to-do-list`** pulls from all four M365 sources — Outlook email, calendar/meetings, Teams chats and channels, and meeting transcripts — then filters to genuine action items, dropping FYI notes and pure discussion points, dedupes across sources, and prioritizes High/Medium/Low with ties broken by earliest deadline. Guardrails: a source returning 0 results is logged and the run continues; 0 action items still exports a file with a "none found" row; an Excel write failure retries once, then falls back to a chat table.
- **`project-status-retriever`** resolves the project by code or name, then pulls health/KPIs, team, and risks from Delivery Central; active sprint status, blockers, and carryover from Jira; and decisions, action items, and escalations from the last 7 days from M365. Guardrails: steps 1–4 are **strictly read-only** across all three systems; missing data is labeled "Not available" rather than guessed; if all three sources fail it stops instead of building an empty PDF; communications are surfaced as facts, with no sentiment spin. Andrey Audzei framed this skill as the way to **set the context for a session**, not only to produce a report — run it first, then run a staffing or planning skill inside the project context it just established.
- **`report-build-deck`** queries Jira directly for committed/completed, blockers, and velocity, structures it, lays out an 8-slide sprint template, and applies EPAM brand formatting (mode, icon style, visual tone). Guardrails: one message per slide; never pastes a raw JQL or issue table onto a content slide; every figure links back to its Jira issue URL; gaps such as "no story points configured" are flagged, never fabricated. It can be branded to EPAM or to a client's brand.
- **`staffing-prepare-roles`** classifies the SoW as time & materials, fixed-price, or hybrid, extracts roles and deliverables, flags ambiguities and stops for review, optionally proposes a draft team shape (never a final decision), and builds catalog-aligned role profiles with ranked skills. Guardrails: **post-signing execution planning only — it declines estimation and pre-sales questions**; never invents roles, headcount, deliverables, or dates; commercial data such as rates and budgets never enters a profile ("absolute"); the customer name is stripped from every role description.
- **`staffing-create-position`** resolves every Staffing Desk ID — skills, role, billing type, location — through live MCP calls, previews everything including low-confidence or missing fields, confirms English level, staffing channels, and seniority, and only then writes. Guardrails: never calls create-position without explicit confirmation; **every ID must come from a live MCP response, never invented**; if Staffing Desk is unreachable it stops and reports rather than faking a preview; on any API error it stops, reports, and waits — no silent retry.
- **The staffing problem it solves is translation, not typing.** What the client and the delivery manager mean by a role does not match what EPAM's internal systems call it, and creating one position asks 25–30 questions about skill sets, job descriptions, and primary skills — roughly half an hour of work per position by hand.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **15 September 2026** | Milestone 1 check-in and interim report. A check-in, not a final evaluation; detailed approach and instructions to be shared "soon" (no date given). |
| **End of September 2026** | Extended deadline for team registration. |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final; winners awarded, learnings promoted internally and externally. |
| **2 September 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **DM Desktop v0.0.2 is published now** on internal Git. Publication to the **LEAP marketplace** was described as "a matter of days" from 26 August — no firm date was given.
- **v0.0.3 is open for contributors.** Andrey Audzei invited anyone with issues, questions, suggestions, or the wish to participate to reach out to him, to Maksim Ramanau, or to the six named team members.

## Action items
- **All participants** — keep building the AI Factory, close the most important gaps one at a time, maintain a consistent rhythm, and record progress for the Milestone 1 check-in.
- **Participants not on a team (10,089)** — find participants from your project or account and register a team before the end of September 2026. Use [the team finder](https://epa.ms/ai-run-26-teams).
- **Teams with fewer than four members (247 teams)** — invite participants from your project or account until the team reaches four, which is the bar for AI coach support.
- **Teams with a coach (698)** — use the support actively: bring progress, blockers, and focus questions to coaching sessions.
- **Teams waiting for a coach (76)** — keep building, and keep a record of decisions, progress, and questions so an assigned coach can start helping immediately.
- **All participants** — continue dedicating regular time to the self-study course and apply it directly to the AI Factory; self-study and project work should reinforce each other.
- **Delivery managers and project managers** — clone [the DM Desktop repository](https://git.epam.com/epmd-wedo-inner-source/dm-desktop), install the plugin (ZIP download or the Git link), try the skills, and edit them for your own project. Both speakers made the same closing ask: if the functionality you need doesn't exist, open a PR.

## Notable details
- **38 positions from one real SoW in under an hour.** DM Desktop was tested with an alpha group of around 30 people and with Igor Zakharchenko's delivery group in Germany; that run produced 38 real positions from a real-case SoW in less than an hour. By hand, the speaker put one position at roughly half an hour of matching questions.
- **The full staffing lifecycle takes 20–30 minutes end to end**, depending on data quality and on model and MCP performance — which is why the demo used a run prepared the day before.
- **The demo used a deliberately flawed mock SoW.** It carried a 2024 date and an inconsistent client name, both planted on purpose. The skill caught both and raised them, and some personnel descriptions were written to *not* match EPAM's role catalog so the audience could see how the matcher reports low confidence and asks for clarification rather than guessing.
- **Positions are created as Draft by default** — a deliberate choice so the delivery manager validates before moving them to Open. Andrey Audzei ran the skill live in one window while refreshing the Staffing Desk project in another, watching nine positions appear.
- **Radar search for candidates.** Beyond creating positions, a skill can search Radar for the best-fit candidates currently on the bench or coming to the bench soon, filtered by location and role. It ran live during the session and returned a best-match candidate for a test data engineer position — with the caveat that the profile link needed a prompt fix the speaker had not made yet.
- **A weekly status report in about one minute**, generated half an hour before a meeting from M365 history. The AI rated the project status **amber** where the speaker judged it green — which he offered as the argument for human validation rather than as a defect.
- **The skills are fully editable in place.** Install the plugin, open customize, go to any skill, switch to edit mode, and change it. "It's fully transparent and public."
- **`managed-service-light`** appears in the deck's agenda as one of the six skills but has no detail slide and was not covered in the talk or the demo.
- **The team behind it (six people, named on the deck):** Richard Lewis (Senior Director, Program Management), Igor Zakharchenko (Senior Director, Delivery Management), Eugenia Meiser (Project Manager), Olha Bondar (Senior Project Manager), Klimentiy Misyuchenko (Associate Operations Manager), Dmytro Kryvko (Lead Software Engineer). Andrey Audzei described it as a small team brainstorming every day for a couple of months.

## Open questions / Q&A
- **What are the limitations and failure scenarios?** (Maksim Ramanau) — Three were named. **Connectivity:** the same six skills exist in CodeMie, but Microsoft 365 hit a limitation there that Claude Code does not have, because Claude Code uses the MCP connector directly while CodeMie needs a workaround through a CLI or a different MCP; the team is still working out a better approach. **Internal MCP quality:** the skill-match problem — a client's idea of a skill versus EPAM's catalog — used to send the model into 5–15 iterations and about 20 minutes for a single position, until the MCP team supplied the right prompt guidance; it now settles in 1–3 loops. **MCP performance:** models and internal MCPs are sometimes slow, and the team is working on it. Nothing was described as critical: "there are only two limitations — your imagination and MCP functionality."
- **Is there documentation in the repository for all the skills?** — Yes. Each skill has its own description and there are overall README files for navigation. The plugin installs from a ZIP or straight from the Git link, and any skill can be opened in edit mode and customized.
- **How is it different from OneHub?** — DM Desktop is a set of plugins you own and customize for your own project and need, not a new central tool. Andrey Audzei was explicit that it is not an attempt to replace OneHub, Telescope, or Delivery Central — Delivery Central is already integrating some of these skills and DM Desktop may end up integrated inside it. His framing: OneHub will always be a tool built for 60,000 people at EPAM, while DM Desktop's execution and prompting are tuned to a production day-to-day need. "I'm not saying OneHub is bad. It's just different."
- **Is Opus 5 High a reasonable choice for such straightforward automations?** — He used Opus for the demo, but said comparable results are reachable without it and that straightforward automations sometimes run faster and cheaper on a lighter model, at a lower cost. His answer was to test it: "give it a try and find your best."
- **Is the DM-related information in the skills available on DM knowledge-base pages?** — The content came from the DM KB: templates, SoW templates, and the skills themselves. It is not synced automatically today, but the team wants to automate that.
- **Jira** — Examples of pulling Jira items and Jira context exist but could not be shown live in the session. The Jira part of the plugin works and the speaker asked the audience to try it.

## Glossary
- **DM Desktop** — the plugin presented in this session: six self-contained AI skills for EPAM delivery and project managers, published on internal Git as v0.0.2.
- **Skill** — a self-contained instruction package an AI orchestrator loads on demand. In DM Desktop each skill gathers its own data, produces its own output, and needs no hand-off to another skill.
- **Plugin** — the installable bundle that carries the skills and their required connectors into Claude Desktop, Claude Code, or CodeMie.
- **MCP (Model Context Protocol)** — the standard that lets an AI tool call an external system. DM Desktop uses MCP connectors for Microsoft 365, Jira, Delivery Central, Staffing Desk, and Radar.
- **Human-in-the-loop** — the design rule that a person reviews and confirms before anything is created, sent, or published. Every DM Desktop skill previews first.
- **CodeMie** — EPAM's AI software-delivery platform; one of the orchestrators DM Desktop's skills run in.
- **LEAP** — the internal marketplace DM Desktop is being published to.
- **Staffing Desk** — the EPAM system where staffing positions are created and tracked.
- **Delivery Central (DC)** — the EPAM system holding project health, KPIs, team, and risk data.
- **Radar** — the EPAM system used to search for available and soon-available people and match them to open positions.
- **OneHub** — an existing EPAM delivery tool serving roughly 60,000 people, raised in the Q&A as the comparison point for DM Desktop.
- **Atlassian Rovo** — the Atlassian AI layer the `report-build-deck` skill uses to query Jira.
- **SoW (Statement of Work)** — the signed contract document that defines scope, dates, and deliverables. It is the input to `staffing-prepare-roles`.
- **T&M (time & materials)** — a contract type billed on time spent, as opposed to fixed-price; the SoW classifier distinguishes T&M, fixed-price, and hybrid.
- **AI Factory** — the end-to-end, AI-native delivery system each bootcamp team is building; the object of the Milestone 1 check-in.
- **WIDE / DEEP** — the two parts of the bootcamp self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **Milestone 1** — the mid-programme check-in on 15 September 2026, reporting on the AI Factory a team has built so far.
- **AI coach** — an assigned mentor supporting a team of 4+ members through the programme.

## Where to follow up
- DM Desktop repository (clone, install, customize, open a PR):
  https://git.epam.com/epmd-wedo-inner-source/dm-desktop
- DM Desktop questions — reach out to Andrey Audzei, Maksim Ramanau, or any of the six team members named on the deck. Publication to the LEAP marketplace was expected within days of the session.
- Programme AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Programme information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 2 September 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
