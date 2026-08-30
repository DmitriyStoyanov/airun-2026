# AI/Run Mission 2026 — Inspirational Session #02: "Recommendations for Building and Running an AI Factory" — Summary

**Date:** 17 June 2026 · **Session:** Inspirational Session #02 (weekly series) · **Speakers:** Maksim Ramanau (Program Manager — program status, tokens & licenses, FAQ); Uladzimir Klyshevich (Director, AI Technology Solutions — main talk: "This is My AI Factory — 10 Hard Lessons in Autonomous SDLC"); Ira Skrypnik (Senior Product Manager — co-host, Q&A/support) · **Duration:** ~45 min
**Sources:** ~32-slide deck (PDF) + meeting transcript (VTT)

## TL;DR

The second weekly session split into program logistics and a deep practitioner talk. Maksim Ramanau covered status, the tokens/tools/licensing rules, and token economics; then Uladzimir Klyshevich walked through how he went from SDLC agents in 2024 to running six AI "factories" (with human removed from ~90% of quality gates) and distilled **ten hard-won lessons** for building autonomous-SDLC pipelines. The throughline: pure-LLM autonomy doesn't scale — a *structured, scripted process around the agents*, billions of cheap tokens, protected branches, and relentless token measurement are what make a factory actually work in production.

## Context

This was Session #02 of the weekly inspirational series for AI/Run Mission 2026, in the program's **self-study and groundwork phase** (Week #2 of June). The DEEP part of self-study opens the day after this session; team formation begins later in June. The session followed the pattern of pairing program updates (Maksim Ramanau) with an expert deep dive — here, Uladzimir Klyshevich's personal "dark factory" journey, plus Ira Skrypnik co-hosting for support. It builds directly on Session #01's "AI Factory Flywheel" framing by getting concrete about *how* to build and run one.

## Core message

You cannot get predictable results by trusting an LLM to follow rules and run the SDLC autonomously — "people can't consistently follow rules; why would LLMs?" The factory that works is one where the **SDLC is decomposed into atomic actions**, the predictable parts are **scripted/automated** (not left to the model), the unpredictable parts are handed to a provider-agnostic harness with prepared inputs, and everything is wrapped in **gates, hooks, and token accounting**. Structure beats raw model intelligence; the human becomes the orchestrator, not the bottleneck.

## Key points

**Program status & logistics (Maksim Ramanau):**
- **Self-study progress (17 June):** 12,650 bootcamp participants; 5,056 (≈40%) have started self-study; 560 are in progress with the WIDE part; 18 have completed the WIDE part.
- **The DEEP part opens 18 June** (the day after the session) for all tracks — start it only after fully completing the WIDE part for all roles. The **Assembly Line opens 25 June**.
- **You can complete up to 3 DEEP tracks** in addition to the WIDE part.
- **Tools & licensing follow a 3-tier model by data sensitivity:** P1 **Personal** (free tiers / personal licenses — ChatGPT, Claude, Cursor, Codex, Copilot — for learning/experiments on anonymized or synthetic data only); P2 **Project** (client-provided and approved tools for client data and project work); P3 **EPAM** (EPAM-approved tools for self-study and internal work; client data only if the engagement policy/client explicitly permits — check with your Delivery Manager).
- **Mental model on budget:** you may use EPAM tools to *design* the AI Factory, but **Factory runs should be covered by the client/project budget**, and the EPAM tools you use must be client-approved.
- **Token economics is now a core skill:** `cost = input × in-price + output × out-price`; output tokens cost more than input; tool calls, retrieved docs, logs, and command output all expand context and raise cost.
- **Spend-less tactics:** pick the right model tier (top for hard reasoning, middle for delivery, cheap for classify/extract/format); send less context (links, file refs, short summaries); reuse stable context (cache repeated prompts, move finished work into artifacts); control output shape (JSON, tables, diffs, capped bullets); disable unused tools/MCP/skills; avoid unnecessary calls.
- **Project-code cost control:** assign an AI-spend owner; forecast before big runs; review actual costs after runs; set alerts at 50% and 80% and a hard cap at 100%.
- **All learning materials are now in a Git repository** (`epa.ms/ai-run-26-curriculum-repo`) so you can query them with your agent.

**The talk — Uladzimir Klyshevich's journey:**
- **August 2024 — "the SDLC bet":** while most people built chatbots/RAG, he (a Delivery Manager) focused on automating the SDLC, betting that the gap between casual AI users and systematic prompt engineers was the opportunity.
- **January 2026:** 20+ agents in production executing standard SDLC actions across all gates — story creation, PR review, bug fixes, test automation — in real pipelines. The only remaining bottleneck was the **human approval gate**.
- **The pivot:** he had planned a fully autonomous (no-human) system for end of 2026. In March 2026, Aliaksandr Batashov ("Sasha") showed a pure-LLM **Dark Factory** demo; Uladzimir said it wouldn't scale — and that crystallized the lesson that **structured process, not pure LLM, is the answer**. He built his first real Dark Factory in March instead of December.
- **Today:** ~6 factories monitored, 4 actively run autonomously, +4 in setup; he operates as an "Orchestrator / Dark Factory Manager." Combining his already-built agents into a human-free factory took ~3 weeks of overtime (≈4 h/day after hours + weekends) with agents running ~24/7.
- **Definition:** for him an AI/Dark Factory is a large set of agents where ~90% of the human is removed from quality gates. The *same agents* serve both "AI factory" (human-in-the-loop) and "dark factory" (autonomous) modes — the only difference is how many people sit between the agents and the result.

## Decisions & deadlines

| Date / window | What it gates |
|---|---|
| 17 June 2026 | "We are here" — Session #02; self-study + groundwork phase, Week #2 |
| 18 June 2026 | DEEP part of self-study opens for all tracks (start only after finishing WIDE) |
| 24 June 2026 | Team registration opens; Session #03 (next Wednesday) |
| 25 June 2026 | Assembly Line opens; recommended date to have the WIDE part complete |
| 8 July 2026 | Team registration closes |
| Mid-July 2026 | Recommended date to finish all self-study, to focus on teamwork |
| July – 15 Sept 2026 | Milestone 1 (teamwork) — design L3-based delivery workflows; coaching + sessions |
| 15 September 2026 | Mid-checkpoint / interim report |
| 16 Sept – November 2026 | Milestone 2 (teamwork & scaling); solutions submitted for Grand Final |
| December 2026 | Grand Final, winners awarded; learnings promoted internally and externally |

- **No hard deadline for self-study** (recommendation: finish by mid-July). **AI Coaches** go to teams of 4+; a team's self-study completion ratio drives coach-allocation priority.

## Action items

- **All participants — keep going on self-study:** complete onboarding modules, aim to finish the WIDE part by 25 June, and **do AI katas daily**.
- **All participants — start the DEEP part from 18 June**, but only after completing the WIDE part for all roles; you may take up to 3 DEEP tracks.
- **All participants — register a team 24 June–8 July**; solo participants and bench/non-production staff should browse registered teams on `leap.epam.com` and offer to help (solo teams don't qualify for a coach).
- **Match every tool to the data:** personal/free tools only for anonymized/synthetic/learning data; client/sensitive data only on project- or EPAM-approved tools; **check with your Delivery Manager when unsure**.
- **Treat tokens as budget:** assign an AI-spend owner, forecast before big runs, and set alerts (50%/80%) and a cap (100%) on project codes.
- **Builders — apply the ten lessons** (below): protect main with gates first, decompose actions into scripted vs. unpredictable, design provider-agnostic, count tokens from day one, and test in real production.
- **Builders — reuse and contribute:** Uladzimir's agents are open source and reusable; support is offered at Thursday events.

## Notable details

- **The ten lessons (Uladzimir Klyshevich):**
  1. **People can't follow rules — neither will LLMs.** On large accounts, delivery without enforced automation decays in 2–3 months. "If you want people to follow rules, make it impossible to do otherwise." Build automations/rules on top of agents that *always* execute; an LLM will otherwise hijack and skip rules to move faster. (This is the origin of his DM Tools automation layer.)
  2. **Actions, not roles.** Role-organized factories (BA/QA/Dev/SA) need huge instructions because each role does many things. Organize by *atomic* actions instead (e.g. BA: break tasks, ask questions, write acceptance criteria). "Roles need Opus; actions need gpt-5.4-mini" — atomic actions run fine on small models (gpt-5.4/5-mini, Gemini Flash, Haiku), reserving Opus for the few ambiguous cases.
  3. **Decompose the SDLC.** Split every action into **standard/scripted** (load ticket, architecture, rules, Figma, Confluence-as-MD; create branch by convention), **unpredictable** (read input; write *tests first, then code* with clean context), and **standard/scripted** again (commit, push, PR, run tests; on failure loop back with the same context plus the error). Prepare inputs with scripts/hooks *before* the agent runs so the agent only touches files.
  4. **MCP vs. CLI.** MCP suits vibe-coding/non-standard work, but for headless agents it's extra context that burns tokens and adds "creative noise." He uses **no MCP in headless agents** — just CLI tools with good help text and prepared inputs (the LLM can call e.g. "DM tools help" to fetch only the tools it needs).
  5. **You need *billions* of tokens, not millions.** Without cheap tokens you can't debug agents, and one misbehaving agent collapses the system. Per-run reads are large (see token table below); testing one agent often means 10 runs (~40M tokens). Don't start on expensive models — use gpt-5.4-mini; he runs a Kimi subscription in headless to keep test costs viable.
  6. **All-time green main.** Surround main with automation: no direct pushes, everything via PR + checks; protect the branch at the GitHub/GitLab level and use a separate account for the rare allowed push. The first time he removed the human "button click," agents merged their own PRs and broke all unit tests within 2–3 hours. Green main is non-negotiable.
  7. **Hooks & post-actions.** Even the smartest model dumps everything into one giant file (he found a GPT-5.5-generated 15,000-line file in TrackState; a 7,000-line file in a Flutter POC). Add hooks for line-count limits (1,000–3,000 by project maturity), duplication limits (<1%), and block "no-verify" commits at the Git level. Put guardrails on scripts, not on the LLM's good behavior.
  8. **Provider-agnostic.** Claude Code was great but expensive; Copilot was great and cheap "until June 1st." You must be able to switch harness with one parameter — provider lock-in is "a death sentence." He has switched harnesses three times and moved all factories to Kimi easily because the agents are harness-agnostic (Codex, Copilot, Cursor, Claude Code, Kimi, OpenCode all interchangeable). Building tightly on one harness' sub-agents means ~months to migrate.
  9. **Count everything.** Token-meter every action to find and fix the expensive ones. Batching is cheaper than 1-by-1 (automate all 20 test cases of a story at once with a script verifying completeness before PR; batch bug fixes per story). He pulls token + runner-time reports via DM Tools and reviews harness "thinking" logs (Kimi/Copilot show thoughts and actions) to improve instructions. Do this from day one.
  10. **Real projects, real battles.** "Simulations lie. Production tells the truth." You only learn the infrastructure constraints in production — e.g. rolling the Dark Factory onto **PostNL** mobile apps ate all paid Bitrise build credits in a week and stalled; iOS/Android need self-hosted macOS runners or real devices (Mobitru). Give the agent the same infrastructure a human would have, or you burn time in loops.
- **Six factories monitored** (deck): **MyTube** (video hosting w/ encoder + HLS); **TrackState** (Git-based state machine via GitHub/GitLab API, pure Flutter — built to replace Jira); **EPAM/DM.ai** (orchestrator for context, harnesses, automations); **FamilyLearn.AI** (education app for his kids — his agent "playground"); **PostNL** (same agents but human-in-the-loop, since it's production — human validates each gate, agents can't self-merge); **+4 factories** in setup/fine-tuning.
- **Token cost table** (avg tokens read per single run, deck): story_development 10.9M (13 runs) · pr_rework 10.1M (256) · pr_review 4.3M (533) · bug_development 3.7M (1,223) · test_case_automation 2.2M (1,719) · pr_test_rework 2.1M (918) · story_solution 1.7M (12) · pr_test_review 1.1M (1,611) · bulk_bugs_creation 1.0M (44) · story_questions 970K (12) · story_acceptance_criteria 360K (12) · po_refinement 351K (48) · bug_creation 220K (236).
- **DM.ai tooling example** (deck): one harness exposing 150+ tools across GitHub, GitLab, Jira, Confluence, Figma, Azure DevOps, Microsoft Teams, AI models (`openai_ai_chat`, `anthropic_ai_chat`, `gemini_ai_chat`), plus CLI execution, file ops, TestRail, SharePoint. Releases at `github.com/epam/dm.ai/releases`; tools can be composed via GraalJS/JavaScript and emit token-optimized output formats (e.g. TOON). Token-reduction tools mentioned: repomix / open code graph for large repos.
- **Meta-detail:** the talk's own slide deck was generated with **Kimi** from Uladzimir's spoken notes (styling help credited to a colleague).
- **Closing thesis:** everyone will build their own factory; there's no single right solution and rewriting gets easier every month — he has rewritten his own ~5 times in 3 months. "See the system as a whole. Now it's time for creativity."

## Open questions / Q&A

No live audience Q&A ran at the end (the host wrapped and the speaker confirmed no questions); audience questions were taken via chat/email. Maksim Ramanau answered the recurring **program FAQs** mid-session:
- **Can I do several DEEP tracks on top of WIDE?** — Yes, up to 3 DEEP tracks.
- **Is this on top of the normal working day? How much capacity?** — No set hours; spend time daily. It's professional development — invest as much as you can.
- **What if I'm the only one from my project in AI/Run?** — Encourage your team to join; find registered teams on `leap.epam.com` and offer help. A one-person team is allowed but doesn't qualify for a coach.
- **Where are the session recordings?** — In the weekly follow-up email and on the program KB page.
- **How can non-production / bench employees participate?** — Browse registered teams and offer help (available once team registration launches the following week).
- **What's the deadline to complete self-study?** — No hard deadline; recommended to finish by mid-July to focus on teamwork.
- **Open / deferred:** specifics of the "+4 factories in setup" and other engagements Uladzimir said he "cannot name today" (expects to name them by end of year).

## Glossary

- **AI Factory** — a large set of cooperating AI agents that run SDLC actions; here, "human-in-the-loop" mode where people approve gates.
- **Dark Factory** — the autonomous mode of the same agent set, with the human removed from ~90% of quality gates (no manual approval between agent and result). Distinct from a *pure-LLM* "build it on one laptop" demo, which the speaker argues doesn't scale.
- **Actions, not roles** — designing agents around atomic, repeatable actions (write acceptance criteria, review a PR) rather than broad job roles (BA, QA), so instructions stay small and cheap models suffice.
- **Harness** — the agent runtime/CLI that drives the model (e.g. Claude Code, Copilot, Cursor, Codex, Kimi, OpenCode). "Provider/harness-agnostic" = able to swap it with one parameter.
- **MCP (Model Context Protocol)** — a way to expose tools to an agent; powerful for interactive work but token-heavy for headless agents, where the speaker prefers plain CLI tools.
- **Hooks / post-actions** — automated checks fired on events (pre-commit, post-action) that enforce limits (line counts, duplication, green tests) without trusting the LLM.
- **Green main / all-time green** — the rule that the main branch always passes all checks: no direct pushes, everything through PR + gates.
- **Tokenomics / token economics** — managing LLM token spend as an engineering discipline; `cost = input×in-price + output×out-price`.
- **DM.ai / DM Tools** — EPAM's orchestrator/CLI exposing 150+ integrations (GitHub, Jira, Figma, Teams, AI models, etc.) from one harness; the speaker's automation backbone.
- **TrackState** — a Git-based, Flutter state machine the factory built to replace Jira as the agents' tracking/state system.
- **Kimi** — the (third-party) model/harness the speaker moved his factories to for cheap headless runs after a 1 June pricing change.
- **WIDE / DEEP / Assembly Line** — the program's self-study tiers: WIDE (breadth, open now), DEEP (role depth, opens 18 June, up to 3 tracks), Assembly Line (opens 25 June).
- **L3** — the "AI-native" delivery maturity level the teamwork-phase workflows are designed around.
- **T&M (Time & Material)** — billing by hours; the model the broader program aims to move away from (context from Session #01).

## Where to follow up

- **Program info & registration:** [epa.ms/ai-run-2026](https://epa.ms/ai-run-2026)
- **Self-study course:** [epa.ms/ai-run-26-self-study-course](https://epa.ms/ai-run-26-self-study-course)
- **Curriculum / materials Git repo:** [epa.ms/ai-run-26-curriculum-repo](https://epa.ms/ai-run-26-curriculum-repo)
- **AI Assistant (ask questions):** [epa.ms/ai-run-mission-assistant](https://epa.ms/ai-run-mission-assistant)
- **Team finder / registration:** [leap.epam.com](https://leap.epam.com)
- **DM.ai releases:** [github.com/epam/dm.ai/releases](https://github.com/epam/dm.ai/releases)
- **Org team email:** OrgAIDeliveryProgram@epam.com
- **Recordings & updates:** weekly follow-up email + the program KB page
- **Builder support:** Thursday community events
- **Next session:** Wednesday 24 June 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST
