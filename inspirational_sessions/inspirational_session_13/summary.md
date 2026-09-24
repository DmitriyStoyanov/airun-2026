# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #13 — Summary

**Date:** 2 September 2026 · **Session:** Inspirational Session #13 (Week 13 of AI/Run Mission 2026) · **Duration:** ~40 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Illia Hrybko (lead coach — Milestone 1 walkthrough) · Sergey Krupenin (Project Manager, newly joined the program team) · Alex Goumans (Senior Product Manager, Applied AI, Amsterdam)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
The Milestone 1 submission process went live: hold one recorded team conversation against an 11-topic checklist, hand the transcript to the program AI assistant, and it generates the HTML submission you upload to your team page on LEAP — **the window opens 15 September and closes 30 September 2026**. Alex Goumans then presented **Discovery OS**, a Claude Code plugin of **50 vetted discovery skills and 12 playbooks** that scaffolds a client discovery engagement as a Git repo — a brief, a running state log, versioned artifacts, and client-ready outputs — so discovery work leaves a reviewable trail instead of a SharePoint comment thread. His framing throughout: there is no magic AI button. **You are the agent**; the skills only make you faster at work you still own.

## Context
This was the thirteenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program to build end-to-end, AI-native delivery systems orchestrated by humans and running in production in 2026. Week 13 sits **just under two weeks** from the 15 September 2026 mid-checkpoint that closes Milestone 1 (teamwork). Milestone 2 (teamwork and scaling) runs 16 September to November 2026; the Grand Final winners are awarded in December 2026.

The session ran in three blocks: Illia Hrybko walking through the Milestone 1 check-in process and demoing the submission flow end to end; Maksim Ramanau on program status, the Week 13 focus, and a welcome for Sergey Krupenin joining the program team; then Alex Goumans on Discovery OS with a live demo and Q&A.

## Core message
Two threads, one per block.

**On Milestone 1:** the check-in should cost a team one honest conversation, not a polished deck. Record the meeting, let the AI assistant turn the transcript into the submission artifact, and where you have no answer yet, say so — "don't invent anything." The point is for the org team to see the team's real status.

**On Discovery OS:** discovery work should be run the way engineers run code — in a repo, versioned, with history and lineage — because engineers solved the versioning problem long ago and the business side never adopted the fix. But the AI does not do discovery for you. Alex Goumans was asked to build agents that "magically do discovery" and concluded there is no magic button: skills are standard, vetted approaches to activities that amplify the consultant, who still owns the outputs and the outcomes.

## Key points

**Milestone 1 submission — how it works (Illia Hrybko)**
- **Announced in a program message on 1 September 2026** carrying two links: a step-by-step guide page and a short video demo of the process. An **instructions button is available throughout the guide** if you lose track of the step you are on.
- **Recommended path — record a team conversation.** Arrange a team meeting, invite your AI coach if one is assigned, enable Teams transcription (More → Record and transcribe → Start transcription), and talk through the guide's questions.
- **There are 11 topics in total** — basic information, client landscape, north star, and so on — each with prompt questions that show what the org team wants covered. Tick them off one by one.
- **No polished presentation is expected.** Illia Hrybko framed it as a conversation between the people actually building the solution. Maksim Ramanau added the one caveat: come prepared, review the questions up front.
- **If you don't have an answer yet, say so.** "Don't invent anything. Just say that you don't have the data." The goal is to understand the real status of the team, "nothing more."
- **Generate the artifact.** Open the program AI assistant, select your transcription, click **Generate HTML artifact for Milestone 1 submission**, and send. The assistant analyzes the conversation and produces the presentation automatically.
- **You can correct it two ways.** Edit the generated HTML directly (Edit → Save HTML), or give the assistant additional information or corrections in chat and have it regenerate the presentation.
- **Alternative path — do it by hand.** Download the presentation template, fill it in manually, and upload the resulting HTML.
- **Submit on LEAP.** Upload the HTML to your team page via **Add artifacts**. The LEAP team is still finalizing the upload functionality, so the button may not be on your team page yet — Illia Hrybko showed it from a development environment and expects it "shortly."
- **Don't stop at the HTML.** Raw artifacts, supporting documents, slides, architecture diagrams, video recordings, and demos are all welcome — anything that helps the org team understand the solution, the journey, and the current state of the implementation.
- **Questions go to your AI coach first**, if one is assigned; otherwise post them in the program chat.

**Program status (Maksim Ramanau; deck figures)**
- **1,041 teams registered** — **20 new teams** since the previous week's update.
- **6,138 people are on a team** (+147 in a week), with an **average team size of 5.9**. **10,068 registered participants are still not on a team.**
- **254 teams have fewer than four members** — 95 with one person (9.1%), 68 with two (6.5%), 91 with three (8.7%). **787 teams (75.6%) have four or more members** and so qualify for AI coach support — **13 more teams** crossed that bar this week.
- **134 AI coaches** support the program. **95 qualifying teams are still waiting for a coach**; the **next assignment wave is Thursday 3 September 2026**.
- **Self-study completion ratio inside a team remains a stated factor in AI coach allocation priority.**
- **Self-study: 16,257 total participants.** 10,591 have started the course (65.1%, +117); 3,601 have completed onboarding (22.1%, +134); 809 have completed the WIDE part (5%, +93); **716 have completed the full self-study course (4.4%)** — about 100 more than the previous week.
- **Team registration stays open until the end of September 2026.**
- **The program team is growing.** Sergey Krupenin, a project manager at EPAM since 2018, joined to contribute across program activities.

**Week #13 focus — strengthen your team**
- Invite more participants from your account to join your team, via [the participants list](https://epa.ms/ai-run-26-participants).
- Bring in additional skills and perspectives.
- Increase the team's capacity, resilience, and impact.
- Maksim Ramanau demoed the mechanic live: open the LEAP participants page, filter by account or by project, and a dash in the team column shows who is not yet on a team. One filtered account showed almost 500 registered participants. Look at project assignments, reach out personally, invite.
- **Milestone 1 is two weeks out.** Use the time to build, test what you have, and close the most important gaps, working with your team and your AI coach.

**Discovery OS — what it is (Alex Goumans)**
- **A Claude Code plugin for client discovery work**, built by Alex Goumans in EPAM's Applied AI team in Amsterdam — a team he described as an evolution of the product management practice, sitting between client, delivery, and engineering on a consultancy layer.
- **It contains:** ~**50 skills** (each a Markdown instruction file), **playbooks** (collections of skills matched to an engagement type — the host's introduction put the count at **12**), a **template** that scaffolds the engagement repo, a **vetting folder** holding the evaluation harness for new skills, **scripts** carrying his own writing style guide, and a **style-and-frameworks file** that records where each skill came from and how it should behave.
- **The skills are AI-built but rooted in named practice.** Alex Goumans wrote them with the Claude skill creator, pulling from MoSCoW prioritization, Eric Ries (Lean Startup), Google Design Sprints, Marty Cagan (the modern product operating model), Clayton Christensen (Jobs to Be Done), the Eisenhower Matrix, and Teresa Torres (opportunity solution trees).
- **Every skill passes an evaluation loop before it merges.** Write the initial skill file with the skill creator, push it through an evaluation set, have **two agents work it against a fictitious client case**, and merge only when it meets the criteria. Any new skill you add follows the same pattern in the same repo.
- **Playbooks are a matrix of engagement types**, not a workflow engine: strategic build versus strategic transformation, tactical (within a year) versus operational (right now), plus builds, transitions, transformations, and advisory. A playbook is nothing more than the list of skills worth running for that shape of engagement — and you can compose your own instead of picking one.
- **`/new-engagement` scaffolds the folder.** It creates `agents.md` (instructions for the harness), `brief.md` (where you start working), `playbook.md`, `state.md`, and `retro.md` — then artifacts and outputs accumulate as you run skills.
  - **`state.md`** is the piece he singled out: a running log of history, decisions, open points, and reversed decisions that you carry through the engagement — "you can really use this as a product tracker."
  - **Artifacts** are produced by skills and updated in place with version history and lineage — an intake frame that surfaces the jobs to be done, options and trade-offs, a stakeholder map built on Mendelow's matrix, personas, journey maps, product outcomes.
  - **Outputs** are the client-facing deliverables assembled from one or more artifacts — for example a recommendation, or a shaped program with a business case.
  - **`retro.md`** runs after the engagement and can turn what worked into updated or custom skills. Optional, "not super necessary to run."
- **The stakeholder map is the example of the working rhythm:** build it from a recorded intake discussion or first workshop, then after each subsequent meeting tell the agent to update it, and the table keeps track of itself.
- **Time claim: 4, 8, or 16 weeks compressed to five days.** Alex Goumans said a high-quality discovery that would typically run four to sixteen weeks can now be compressed to about five days, because there is so much less handover — with the caveat that **"just one-shotting that every time isn't the way."**
- **Distribution:** installed through the plugin marketplace in Claude Code, hosted on EPAM's internal, VPN-only Git (EPAM Next). It can be installed at user level or project level. It is clonable and rebuildable if you work in a different harness — "clone, abuse, reuse, make your own."
- **What it does not do yet:** no MCP connections to EPAM tooling; no automated ingestion of daily meeting VTTs or Copilot summaries into the artifacts (you still have to build those workflows yourself); tested only in Claude Code, not in Codex or other harnesses.
- **Define-by-negation:** it does not solve the "can you put this in a deck / can't we put this in SharePoint" problem. It works as long as the work lives in a repo. Alex Goumans was blunt about what he is replacing — "the whole SharePoint, working with comments, underscore version three, see my comments, read in line, email trail stuff."

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **Thursday 3 September 2026** | Next wave of AI coach assignment to newly qualifying teams (95 teams waiting). |
| **15 September 2026** | Milestone 1 mid-checkpoint and interim report; the submission window **opens**. |
| **15–30 September 2026** | Milestone 1 submission window. Artifacts are uploaded to the team page on LEAP; it remains open through 30 September. |
| **End of September 2026** | Team registration closes. |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final; winners awarded, learnings promoted internally and externally. |
| **Wednesday 9 September 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **LEAP's artifact-upload button is not live for every team yet.** The LEAP team is finalizing it; Illia Hrybko expects it "shortly" — no date was given.
- **Discovery OS on the LEAP Assets Marketplace:** Alex Goumans agreed to publish it when asked in the Q&A — "if requested, I have no problem with that." No date was set.

## Action items
- **All teams** — schedule the Milestone 1 conversation, enable transcription, walk the 11 topics, generate the HTML with the program AI assistant, and upload it to your team page on LEAP between **15 and 30 September 2026**.
- **All teams** — review the guide's questions before that meeting so the conversation is prepared, even though the artifact does not need to be polished.
- **Teams with an AI coach** — invite the coach to the Milestone 1 conversation.
- **All teams** — upload supporting materials alongside the HTML: raw artifacts, documents, slides, architecture diagrams, recordings, demos.
- **All teams** — where an answer does not exist yet, state that plainly instead of filling the gap.
- **Teams with fewer than four members (254 teams)** — recruit from your project or account to reach four, the bar for AI coach support. Use [the participants list](https://epa.ms/ai-run-26-participants).
- **Participants not on a team (10,068)** — join an existing team or form one before the end of September 2026, via [the team finder](https://epa.ms/ai-run-26-teams).
- **All teams** — use the two weeks before 15 September to build, test what exists, and close the most important gaps.
- **All participants** — keep dedicating regular time to the self-study course and apply it to the AI Factory.
- **Consultants, product managers, delivery managers** — install Discovery OS from the internal marketplace (VPN required), or clone and rebuild it for your own harness. Alex Goumans asked explicitly for feedback and improvements: "I'm sure many of you know this stuff a lot better than I do."

## Notable details
- **"You are the agent."** The origin of the plugin was a request for agents that would do discovery automatically. Alex Goumans' conclusion was that skills, not agents, are the unit that works: "You are still the agent. You're still in control of the situation. You have to own the outputs and the outcomes of however you're working with AI." He paired it with a second line — **"B2B is person to person"** — as the reason discovery cannot be fully delegated.
- **Every engagement is unique, so there is no single discovery method.** He described discovery as pattern recognition, frameworks, and experience applied fresh each time — which is why the plugin is a library of vetted approaches rather than one prescribed pipeline.
- **He rewrote the model's writing style.** Discovery OS ships his own style guide — simplified technical English — because he dislikes the default output: "without the load-bearing language and all this crap."
- **Fifty skills is arbitrary.** "I could make 180, it doesn't really matter. We have to see as we start using it, what's relevant and what's not."
- **A business-side author, deliberately.** Alex Goumans described himself as having no engineering background but having spent the past six to nine months inside repos, running spec-driven development and BMAD as a development method on real projects, which is where the Git-for-discovery idea came from.
- **The live demo hit demo effect.** The fresh `new-engagement` run on a fictitious client (Kestrel Europe) scaffolded too slowly to show end to end and landed in the wrong folder, so he walked through two prepared engagements instead (Brightside, Northwind) before returning to show the new one had completed.
- **Sergey Krupenin's introduction.** At EPAM since 2018, full-time project manager with BA, engineering, and architecture habits; he described himself as "a person who spent years chasing blockers and keeping teams from getting stuck," and as the author of internal products used by account, sales, and delivery managers — a move-detector tool and the client satisfaction program. On joining: "I got excited about the scale. Thousands of people trying to build real factories at the same time."
- **A dating caveat on the numbers.** The participation slide in the deck is date-stamped **26 August 2026**, but the figures are the 2 September update — Session #12 on 26 August reported 1,021 teams and 5,991 people in teams, and the transcript describes these as this week's movement.

## Open questions / Q&A
- **"For those who want to check it out, what's the next step?"** (Maksim Ramanau) — Alex Goumans posted two links in the session chat. Installation requires VPN, because the plugin lives on EPAM's internal Git (EPAM Next); he could not demonstrate the short link live because he was not on VPN at the time.
- **"Do you have plans to publish it to the Assets Marketplace on LEAP?"** (Maksim Ramanau) — "I can, yeah. If requested, I have no problem with that." No date was set.
- **"Could this apply to other stages of the SDLC and other roles — for instance project manager onboarding?"** (Maksim Ramanau) — "Totally." Alex Goumans drew the parallel to **DM Desktop** from Session #12: the same pattern of a skills collection, in that case with MCP integrations to the relevant source systems.
- **Why is Discovery OS separate from Dark Factory?** — The plugin started from Alex Goumans' work with **Karoly Olah** (solution architecture lead in Europe, based in Switzerland), who has been building Dark Factory, on what the *first* step of a Dark Factory looks like: "you can't just start building" — the what and the why have to be shaped first. They kept the two apart because **Dark Factory is a delivery and build space, while discovery is a figuring-out space**. Open thread: producing a specific Discovery OS output artifact that plugs into a Dark Factory or spec-driven development flow. Not built yet.
- **Open, unanswered in the session:** when MCP connections to EPAM tooling will exist; how to feed daily meeting transcripts and Copilot summaries into the artifacts automatically; whether harnesses other than Claude Code will be supported.
- **Open on the program side:** the exact date the artifact-upload control appears on every team's LEAP page.

## Glossary
- **Discovery OS** — the plugin presented in this session: ~50 vetted discovery skills, playbooks, a repo template, and an evaluation harness, distributed as a Claude Code plugin on EPAM's internal Git.
- **Discovery** — the pre-build phase of an engagement that establishes the *why* and the *what* with the client, before engineering takes on the *how*.
- **Skill** — a self-contained Markdown instruction file an AI harness loads on demand. In Discovery OS each skill is one vetted approach to one discovery activity.
- **Playbook** — a named set of skills matched to an engagement type (strategic build, transformation, transition, advisory). It lists what to run; it does not orchestrate.
- **`state.md`** — the running engagement log Discovery OS scaffolds: history, decisions, open points, reversed decisions.
- **Artifact vs output** — an *artifact* is internal work product a skill creates and keeps updating (stakeholder map, intake frame, personas); an *output* is the client-facing deliverable assembled from artifacts.
- **Claude Code** — the terminal-based AI coding harness Discovery OS is distributed for, via its plugin marketplace.
- **Spec-driven development** — a way of working where a written specification is the artifact agents build from, rather than ad-hoc prompting.
- **BMAD** — an agent-based development method Alex Goumans has been running on projects, named as one source of his repo-centric habits.
- **Dark Factory** — the autonomous, delivery-and-build side of the AI factory pattern, with the human removed from most quality gates. Discovery OS is deliberately kept separate from it, covering the shaping work that comes first.
- **Jobs to Be Done** — Clayton Christensen's framework for describing what a customer is trying to accomplish; the basis of the intake-frame skill.
- **MoSCoW** — a prioritization method sorting requirements into Must, Should, Could, and Won't have.
- **Mendelow's matrix** — a stakeholder mapping grid by power and interest; the basis of the stakeholder-map skill.
- **Opportunity solution tree** — Teresa Torres' technique for linking an outcome to opportunities and candidate solutions.
- **MCP (Model Context Protocol)** — the standard that lets an AI tool call an external system. Discovery OS has none wired to EPAM tooling yet.
- **Milestone 1** — the mid-programme check-in on 15 September 2026, submitted 15–30 September as an HTML artifact plus supporting materials on the team's LEAP page.
- **LEAP** — the internal portal hosting the programme: team pages, the participants list, and the Assets Marketplace.
- **AI coach** — an assigned mentor supporting a team of four or more members through the programme.
- **WIDE / DEEP** — the two parts of the bootcamp self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **AI Factory** — the end-to-end, AI-native delivery system each team is building; the subject of the Milestone 1 check-in.

## Where to follow up
- **Discovery OS** — the installation and repository links were posted in the session chat; the plugin installs from the marketplace on EPAM's internal Git and **requires VPN**. Questions and improvement suggestions go to Alex Goumans (Applied AI, Amsterdam).
- **Milestone 1 guide and video demo** — the two links shared in the programme message of 1 September 2026, also reachable from LEAP.
- Invite participants from your account to your team:
  https://epa.ms/ai-run-26-participants
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Programme AI assistant (also the tool that generates the Milestone 1 HTML artifact):
  https://epa.ms/ai-run-mission-assistant
- Programme information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Milestone 1 questions — your AI coach first, if one is assigned; otherwise the programme chat.
- Next session: Wednesday 9 September 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
