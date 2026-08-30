# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #05 — Summary

**Date:** 8 July 2026 · **Session:** Inspirational Session #05 (Week 5 of AI/Run Mission 2026) · **Duration:** ~46 min (8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, organizer) · Zoltan Radanyi (Director, Experience Design) · Iryna Shkarovska (Associate Director, Experience Design)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
EPAM's Experience Design practice showed a working AI Factory for the design stage of the SDLC: the **XD Intelligence Engine Repository**, a Git repo holding three "brain" files (CONTEXT.md, SPEC.md, SKILLS.md), 19 governed skills chained into seven steps, and a decision layer that preserves the reasoning behind every choice. The point of the demo was not that AI produces a checkout flow — it was that the agent checks what evidence exists before generating, writes to known locations, and stops to ask a human when a new stakeholder requirement contradicts a recorded decision. Program-side, over 700 teams have formed, team registration has been extended, and coach assignment starts the following week.

## Context
This was the fifth weekly inspirational session of AI/Run Mission 2026, EPAM's program to build end-to-end, AI-native, self-improving delivery — orchestrated by humans — running in production in 2026. Week 5 sits inside Milestone 1 (teamwork), which runs July to 15 September; self-study and team formation continue in parallel. Maksim Ramanau opened it by naming the recurring audience request the session answers: show more examples of what an AI Factory actually is, how it is built, and how it operates. The session ran in three parts — program status and a guide to talking to your client about the program (Maksim Ramanau), the Intelligence Engine's structure and a live demo (Zoltan Radanyi), and how it runs on a live production engagement (Iryna Shkarovska) — closing with Q&A. The next session is the following Wednesday, 15 July 2026.

## Core message
Project knowledge exists; it does not survive the handoffs. Research loses insight on the way to UX, UX loses rationale on the way to UI, design loses intent on the way to development — and a generic AI working from a prompt makes this worse, because it produces something plausible that is disconnected from project reality. The Intelligence Engine's answer is not a better prompt but a control system: AI reads from known places, follows defined skills, writes structured outputs, and preserves the reasoning behind decisions. Zoltan Radanyi's framing for it is **governed acceleration** — evidence control, scenario structure, decision traceability, and human ownership — not AI that designs for you.

## Key points

**Program status**
- **Scale:** 15,083 bootcamp participants; 9,013 have started self-study (59.7%); 290 have completed the WIDE part (1.9%); 231 have completed the full self-study course (1.5%).
- **Over 700 teams** had formed as of the session date.
- **Team registration has been extended.** Maksim Ramanau stated the deadline is extended because many participants still need time to build a team; no new date was given on the deck or in the recording.
- **Coach assignment starts the week of 15 July 2026** (stated as "next week"). Coaches go to teams of 4+ members; larger teams and teams whose members have finished the self-study get priority.
- **Winning criteria restated.** The goal is L3 maturity — the team has transitioned to an "AI Factory" delivery approach and demonstrates Novel/Experimental capabilities per LEAP definitions across the participating roles. Winning criteria: scale achieved beyond a single team; confirmed improvement in profitability; the solution incorporated back into EPAM as an "AI Factory" bundle; artefacts and learnings published on LEAP.
- **Bonus points are on offer for two things.** Commercial model: fixed fee **+1 pt**, managed output (pricing not tied to labour cost) **+2 pts**. Customer case studies: case study under NDA with logo **+1 pt**, public case study **+2 pts**.
- **A structured guide to the client conversation ships by the end of the week** (by ~10 July 2026), published on the program KB page.

**How to talk to your client about the program (deck slides 7–8)**
- **The elevator pitch has three beats:** share the program ("Our team is joining AI/RUN Mission 2026: Build Your AI Factory, an EPAM educational, hands-on program for delivery teams across all roles and levels"), share the goal (end-to-end, AI-native, self-improving delivery, orchestrated by humans, in production in 2026), and share the format (self-study builds skills broadly then deeply by role; teamwork designs and runs agentic delivery on real delivery scenarios with an AI coach).
- **Four reassurances to give the client:** no additional cost — EPAM covers the program; it will not affect current project work — everything is done on top of regular delivery; compliant — only AI tools approved in the customer environment are used; outcomes are win-win — EPAM people become AI-native and the client receives more efficient delivery that creates business value.
- **Four guidelines while running the program:** be the communication link (keep the client involved through governance they already use — status call, sprint review, the regular delivery forum); update regularly with working increments (what changed, what the team learned, what decision is needed next); act proactively (take blockers to your Delivery Manager or AI coach early); capture broader interest (pass client interest in EPAM's wider AI-native view to your Delivery Manager to reach the AI/Run team).
- **A great outcome is when the client understands the program and its benefits, engages with the team's ideas, and explicitly supports the work.** Support at any level helps.
- **Your engagement setup shapes the conversation.** Where EPAM owns delivery: move quickly, adopt AI-native practices through existing governance, measure what improves for both sides. Where EPAM leads engineering capacity but others hold key roles: persuade first — show what you want to change, why it matters, and what support you need. In staff augmentation: prove it through output, do noticeably better work with AI, share tools with EPAM peers, and treat client adoption as the win.
- **Six preparation steps before the conversation:** decide what you would build (align on 2–3 client-specific ideas, avoid generic AI slides); inventory what is already approved and permitted (tools, security rules, AI policies — the Delivery Manager can help assemble this); name the gaps as concrete asks ("if we had X, we could do Y"); know the AI maturity model (refresh self-study Modules 0.2 and 0.3, explain what L3 would mean for this project); check the LEAP Marketplace for an existing factory that fits before designing your own; and rehearse with EPAM colleagues on the account first — if colleagues do not see the value, the client likely will not either, and colleagues will tell you why.

**The problem the Intelligence Engine solves (Zoltan Radanyi)**
- **It is not a prompt library and not a folder structure.** It is an operating model for how AI works with real project context.
- **Four leaks are named on the deck:** insight loss between research and UX; a rework loop between UX and UI; rationale loss between UI and the design system; intent drift at handoff. What reaches delivery is isolated components, code snippets, and implementation drift.
- **The shift is from linear to connected.** Old way — work moves stage to stage, context is reconstructed by hand or lost, someone has to remember why a decision was made, search meeting notes, re-explain a constraint, or check whether a new direction contradicts an earlier one. New way — shared context indexed from day one, evidence-based traceable source material, repeatable governed skills, and decision memory.
- **The value claimed is not speed.** Zoltan Radanyi stated it explicitly: the work becomes more consistent, more explainable, and easier to continue.

**The operating model and the brain**
- **Five stages:** inputs (requirements, research, analysis, prior decisions) → brain (CONTEXT · SPEC · SKILLS) → skills (19 governed workflows) → artifacts (screens, specs, patterns, tokens) → decisions (reasoning preserved in decision records). Decisions carry the reasoning, not just the answer.
- **Three files make the brain.** `CONTEXT.md` — what matters: project brief and objectives, users and audience, goals, constraints, stakeholders, current direction, decision records. `SPEC.md` — what rules apply: design system rules, accessibility standards, component guidelines, platform constraints, token contracts. `SKILLS.md` — how work runs: the 19 skill definitions, invocation conditions, output contracts, review triggers.
- **The repo is operational context for the AI, not documentation for humans.** Zoltan Radanyi's instruction to the audience for the demo: watch not only what Claude generates, but what it checks before generating, where it writes the output, and how it handles uncertainty or conflict.
- **19 skills chained into seven steps:** Collect (source audit, intake check) → Understand (evidence analysis, gap detection) → Structure (UX priorities, flow mapping) → Deliver (component specs, UX copy) → Review (conflict check, accessibility) → Hand off (dev specs, documentation) → Maintain (decision log, context update). Each skill has a trigger, an expected output, and review criteria; skills invoke other skills, so the chain compounds.
- **It is deliberately customizable and model-agnostic.** Teams add their own skills on top of the chain; the framework does not depend on a particular AI tool. The stated design goal was a light onboarding with room to adapt, because no two design-heavy projects are the same.
- **An indexing layer cut token usage by roughly 45–50%** on those workflows. Design projects carry many inputs — research documents, analytics, various source material — so every input is indexed and tagged, and the AI reads the index first to select what it needs rather than reading everything.

**The live demo — three things to prove (Zoltan Radanyi)**
- **Scenario:** the client says they are losing mobile shoppers at checkout and asks for a better UX direction. The default move is to jump straight to flows and screens; the setup forces a check of evidence, constraints, and decisions first.
- **1. Evidence control.** Before generating any UX direction, the input-collection skill reports what inputs exist, what quality they have, what is missing, and what needs human review. In the demo it flagged that all personas were synthetic and assumption-based, stakeholder information was limited, some research data existed, and there was no existing or previous flow. Run time is typically 2–3 minutes.
- **2. UX prioritisation.** With the designer explicitly acknowledging the gaps and asking it to proceed, the engine transformed the messy source material into priority scenarios linked back to available evidence — in the checkout case, payment recovery, delivery-cost visibility, and guest-checkout pressure. It produces a draft, not a final answer; the designer can review, challenge, accept, or ask for more evidence, and every uncertain point stays annotated.
- **3. Governance challenge.** Zoltan Radanyi injected a mid-flight stakeholder change: account sign-in should be mandatory before checkout, which was never discussed in the first meeting. Asked to check this against current context, inputs, and decision records, the engine surfaced the conflict against the decision layer — sign-in was originally not mandatory — and reported how the change affects the various user goals rather than silently rewriting the rules. The decision is left to the human or the team; once made, it is recorded and propagates to everyone working on the project.
- **The downstream payoff of the decision layer:** when a designer later asks for the two key personas to storyboard an error scenario like a mistyped password, the engine brings the full recorded context with it, and prototype generation runs against `SPEC.md` or the existing design system.

**Running it on a real engagement (Iryna Shkarovska)**
- **The project is a mobile banking application**, with Iryna Shkarovska as design and delivery manager and development teams working their own streams on the same project. Client details were not shown.
- **The live repository is "not perfect, not ideal, but useful."** It holds raw data alongside already-structured material: stakeholder requirements, capture from working sessions, and consolidated structured information, worked in VS Code.
- **Project-specific skills sit on top of the foundational ones.** Two examples: a skill that uses Playwright to turn a read-only Miro board shared by the client into structured Markdown snapshots captured as use cases; and a jobs-to-be-done sub-skill inside the UX skills that emits both a structured Markdown file for AI processing and an HTML version that is readable enough for the team to discuss around.
- **Three repository layers.** The **intelligence repository** is the core layer that drives the chain. The **design system repository** lives as its own Git repo but is cloned inside the intelligence repository; it reads context from the overall goals and requirements through to approved visuals, and holds design styles, semantic tokens, naming conventions, and component structure fitted to the project's framework and technical requirements. It mirrors the **development repository**, with quality-gate bridging on code style and structure — connecting components not only visually through Figma MCP and Storybook but also as preliminary, adoptable React Native code in this project's case.
- **The process is not waterfall.** The step-by-step chain can be mixed and matched during discovery and ongoing concept iteration with the team.
- **One hygiene rule was named explicitly:** have a single maintainer who checks updates, merges, and pushes to the Git repository.
- **The shape is a choice, not a mandate.** The intelligence repository can be one connected rich repository as on this project, a polyrepo arrangement, or a base layer connecting separate segments — sized to the project's needs.

## Decisions & deadlines
| Date | What it gates |
|---|---|
| 8 July 2026 | This session ("we are here"); Week 5 of the program |
| ~10 July 2026 | Structured guide to the client conversation published (stated as "by the end of the week"), on the program KB page |
| Week of 15 July 2026 | AI Coach assignment starts (stated as "next week") |
| Extended, date not stated | Team registration deadline — extended at this session; no replacement date given |
| July 2026 | Recommended (not required) completion date for the full self-study course |
| July – 15 Sept 2026 | Milestone 1 (teamwork): teams design delivery workflows on L3 principles; coaching, inspirational and demo sessions |
| 15 September 2026 | Mid-checkpoint / interim report |
| 16 Sept – November 2026 | Milestone 2 (teamwork and scaling): teams scale solutions and submit for the Grand Final |
| September 2026 | Self-study course closes |
| December 2026 | Grand Final; winners awarded; learnings promoted internally and externally |

## Action items
- **All participants — complete the WIDE part and start the DEEP part.** The course stays open until September, but finish in July so the rest of the time goes to teamwork.
- **All participants — register your team**, bringing diverse roles: more people and roles means larger impact and more team resiliency.
- **All teams — meet and agree your program participation goals, and capture them as a living artefact.**
- **Teams under 4 members — recruit** to qualify for an AI coach, and raise the team's self-study completion ratio to improve allocation priority.
- **Anyone preparing the client conversation — do the six preparation steps first** (2–3 client-specific ideas, an inventory of approved tools and policies, named gaps as concrete asks, a refresher on Modules 0.2 and 0.3, a LEAP Marketplace check, and a rehearsal with account colleagues).
- **Anyone wanting to use the Intelligence Engine — read the guide, then clone the repository.** The framework ships empty; you pull your own project data into it to grow the engine. Zoltan Radanyi is available directly for questions.
- **Anyone short on time — point an agent at the repository instead of reading it.** Iryna Shkarovska recommended enabling Claude or another agent inside the cloned repo and using it as interactive wiki-style guidance.

## Notable details
- **The framework is published on LEAP** as the *[Leap] XD Intelligence Engine Repository*, with guides and explanations of how it works.
- **The engine is built against a live engagement, not in isolation.** Zoltan Radanyi and Iryna Shkarovska sync almost daily; the indexing layer and other improvements came from feedback on the running project, and the engine is updated continuously.
- **Non-designers query the brain too.** On Iryna Shkarovska's project, the front-end mobile lead, data lead, and architects were added to the intelligence repository — not to run design skills, but to ask what discovery already covered and what the design stage plans, while the phase is still ongoing and nothing is finalized.
- **The Junior Design Lab in Ukraine uses the Intelligence Engine for educational projects.** Juniors work from day one on feeding real requirements into the repository and building a design system from scratch in a safe environment, without production commitment — learning AI-orchestrated working practice as part of the learning curve.
- **A defining negation, stated twice:** the engine does not have AI "magically design a checkout flow." It works inside a control system that humans control, and the demo's third act exists specifically to show the engine refusing to act alone on a requirement change.
- **Zoltan Radanyi's personal framing:** a few years ago he would not have expected to be working deeply inside a repository as a design director; design as a discipline now has to find how to use AI both to work more efficiently and to build AI solutions for clients.
- **A live glitch worth noting for future demos:** chat feedback said the demo font was too small, and the screen could not be zoomed further because it was already full screen.

## Open questions / Q&A
- **How do you control the architecture of software artifacts produced as part of the AI SDLC workflow?** (asked from the chat during the demo). Zoltan Radanyi: the Intelligence Engine is aimed at the heavy design section of product design — UI, UX, visual design, creative and motion design, research and strategy working in parallel from day one — so the goal is not the final product architecture. Iryna Shkarovska answered the other half in her segment: the design system repository is the bridge, mirroring the development repository, reading its framework and technical requirements, and passing components through quality-gate bridging on code style and structure.
- **A participant likes the idea and sees the opportunity to implement this design factory on their own project — what do they do next?** (Maksim Ramanau). Zoltan Radanyi: read the guide first — it was written so designers without repository experience can follow it, and engineers and architects will find it easy — then clone the framework, which is empty, and grow it by adding your project data in your own Git project. Direct contact with him is welcome. Iryna Shkarovska added the faster route: open the cloned repository with Claude or another agent and let it explain itself interactively.
- **Not stated:** the new team registration deadline. The extension was announced but no replacement date was given in the deck or the recording.
- **Not covered:** the number of teams that will receive a coach, and how many coaches are available. Coach assignment was said to start the following week, with priority rules but no capacity figure.

## Glossary
- **AI/Run** — EPAM's AI-native delivery program and the platform family behind it.
- **AI Factory** — a governed, end-to-end delivery system where AI agents do the repeatable work inside human-set rules and gates; the thing each team is asked to build.
- **L3 (AI-native)** — the maturity level the program targets: delivery workflows built around AI agents with humans orchestrating, beyond L2 assistant-style usage.
- **WIDE / DEEP** — the two self-study tracks: WIDE covers every role at a working level; DEEP goes to specialist depth in your own role.
- **LEAP** — EPAM's internal capability and learning platform; hosts the maturity definitions (Novel/Experimental), the Marketplace of reusable factories, and the published Intelligence Engine repository.
- **Novel / Experimental** — LEAP capability levels; demonstrating them across the participating roles is part of the program's L3 goal.
- **Intelligence Engine** — the Experience Design practice's AI Factory for the design stage: a repository combining project context, rules, governed skills, and decision records so AI works from known material rather than from a prompt.
- **Governed skill** — a repeatable workflow definition with a trigger, an expected output, and review criteria, as opposed to an ad-hoc prompt.
- **Decision record (DDR)** — a stored record of a design decision that keeps the reasoning, status, and rationale, so later work can be checked against it and conflicts surface automatically.
- **Context loss** — knowledge that exists at one stage of the workflow but does not survive the handoff to the next.
- **Governed acceleration** — Zoltan Radanyi's term for the goal: faster work that still carries evidence control, decision traceability, and human ownership.
- **MCP (Model Context Protocol)** — the interface standard used here to connect tools such as Figma to an AI agent.
- **Jobs to be done** — a UX framing of what a user is trying to accomplish; here, a sub-skill producing both a Markdown file for AI processing and an HTML version for team discussion.
- **Semantic tokens** — named design values (colour, spacing, type) that carry meaning rather than raw values, shared between design system and code.
- **T&M (time and materials)** — billing by effort spent; the program awards bonus points for moving off it to fixed fee or managed output.
- **Managed output** — a commercial model where pricing is not tied to labour cost; worth +2 bonus points in the program's winning criteria.

## Where to follow up
- Program information and registration:
  https://epa.ms/ai-run-2026
- Team registration:
  https://epa.ms/ai-run-26-team-registration
- Program AI Assistant, for questions:
  https://epa.ms/ai-run-mission-assistant
- Org team, if the assistant doesn't have the answer: OrgAIDeliveryProgram@epam.com
- The XD Intelligence Engine Repository and its guides are published on LEAP; search LEAP for *XD Intelligence Engine Repository*, or contact Zoltan Radanyi directly.
- **Next session:** Wednesday 15 July 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST
