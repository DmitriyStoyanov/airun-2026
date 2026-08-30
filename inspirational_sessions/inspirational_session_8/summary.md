# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #08 — Summary

**Date:** 29 July 2026 · **Session:** Inspirational Session #08 (Week 8 of AI/Run Mission 2026) · **Duration:** ~48 min (8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Illia Hrybko (lead coach) · Maksim Karaban (Business Analysis Manager, AI coach and course contributor) · Raghunadh Sanam (Senior Delivery Manager)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
Raghunadh Sanam presented Pipeline Observer, a Claude Code plugin that installs two hooks and answers two questions no built-in tool answers together: what did this session cost, and how much of the agent's code survived the human edit. A `PostToolUse` hook snapshots agent-versus-human lines of code on every Write or Edit; a `Stop` hook sweeps the session transcript for token counts, prices them from a local `token-pricing.json`, and computes a survival rate of `(agent_added − human_removed) / agent_added`. The output is one self-contained HTML dashboard, and because cost and survival roll up per AI Factory pipeline phase, teams can spot the expensive phase and the risky phase and retune models per phase instead of across the whole pipeline. It is already running on an active EPAM client engagement.

## Context
This was the eighth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide bootcamp to build end-to-end, AI-native, self-improving delivery systems that are orchestrated by humans and running in production in 2026. Week 8 sits inside Milestone 1 (teamwork), which runs July to 15 September 2026 alongside continuing self-study and team formation. The mid-checkpoint and interim report fall on 15 September 2026; Milestone 2 (teamwork and scaling) runs 16 September to November 2026, and the Grand Final winners are awarded in December 2026.

The session ran in four parts: a program status update and the week's focus (Maksim Ramanau), a coaching-program update (Illia Hrybko), a live hands-on walkthrough of feature scoping for an AI sales agent kata (Maksim Karaban), and the main talk on Pipeline Observer (Raghunadh Sanam). The planned 15-minute hands-on demo of Pipeline Observer was cut for time, and Q&A was reduced to a single question. The next session is the following Wednesday, 5 August 2026.

## Core message
Claude Code is effective and financially invisible: every model call has a price, but nothing shows the running total across sessions and models, and nothing shows how much of what the agent wrote actually survived review. Pipeline Observer's argument is that both signals must be captured with **no manual step** — any tracking that depends on someone remembering to log something will eventually stop happening — and that once cost and survival rate are attributed per file, per ticket and per pipeline phase, model choice stops being a preference and becomes a measurable decision: did cost drop more than survival rate did?

## Key points

**Program status**
- **15,832 bootcamp participants** are registered; **9,931 have started self-study (62.7%)**; **464 have completed the WIDE part (2.9%)**; **384 have completed the full self-study course (2.4%)**. In the spoken update these were given as "more than 15,500 participants" forming **over 950 registered teams**.
- **The revised self-study course is now live on LEARN.** Two months of participant feedback were collected and incorporated; Maksim Ramanau described the result as more approachable while keeping the theoretical depth and hands-on practice needed for the teamwork phase.
- **Participants already partway through should keep going** on the revised materials rather than restart, and should apply what they learn to their team's project immediately. The stated goal is not to mark the course complete but to gain the knowledge, practical experience and confidence.
- **AI coaches are allocated to teams of 4+ members**, and the team's self-study completion ratio is a stated factor in allocation priority.
- **Teams still waiting for a coach should check their team information and project description** are complete and up to date — that is what the org team matches on.

**The AI Coach program (Illia Hrybko)**
- **121 AI coaches recruited** across **three recruiting waves**, with recruiting still open; **561 teams already have an assigned AI coach** (given in the talk as "more than 500").
- **Coach profile:** seniority index **4.98**, **14 years** average experience in IT, **2.1 years** average hands-on experience with AI.
- **90.1% have shipped AI to production.** **62%** have owned AI adoption for a team and measured the result.
- **Coaches already use agents in 5.9 of 8 SDLC stages on average** (median 6).
- **Coverage spans 12 time zones and 14 spoken languages**, so teams can be supported in nearly any time zone and not only in English. Location, language and experience are all inputs to the team-coach matching.
- **The point Illia Hrybko stressed as most important: this is a community, not a roster of individual experts.** Coaches share knowledge, discuss cases and solve problems together, so a coach facing a hard question can draw on the whole group.

**Week #8 focus — turn consistency into progress**
- **Consistency beats occasional bursts of effort.** Block recurring calendar time for three things — team syncs, focused project work, and self-study — and treat those slots as real commitments.
- **Commit to one tangible team outcome every week**: a decision, a prototype, an experiment, an updated project artifact, or a validated assumption. A small completed outcome beats a large unfinished plan.
- **Keep a lightweight record** of decisions, progress, blockers and open questions.
- **Prepare focused questions before each coaching session**, so the session is spent problem-solving and unblocking rather than reporting status.
- **Teams without a coach should keep the same rhythm and not wait** to start making progress.
- **Review the week at its end** — what was achieved, what slowed the team down, and what to adjust next.

**Hands-on: feature scoping for an AI sales agent kata (Maksim Karaban)**
- **The setup was deliberately the opposite of the previous session's.** In Session #06 he solved katas with CodeMie without reviewing the outputs, which produced LLM slop. This time he reviewed every output critically, using a real case from his own project.
- **Tooling: GitHub Copilot on a free licence inside plain VS Code** — no Claude Code extension. Requests were routed to **GPT-5 mini**, chosen for fast responses.
- **The case:** a telco client's sales advisor agent that greets visitors navigating the website, recommends the best tariff, and suggests bundles — for example offering a mobile phone alongside an internet package.
- **The input was a real business requirements document**, roughly **60% written manually and 40% derived from client-supplied artifacts**, containing purpose, background, scope, definitions, business requirements, an ethics section and high-level user stories.
- **Kata 1 — fill in `feature.md`** with product, feature, target user, expected behavior, success signal, and out of scope, using the business requirements as the source.
- **The write failed live, twice.** The model reported saving successfully but the file stayed empty. After two retries Maksim Karaban moved on and worked through the content manually.
- **His review of the generated content found three problems and one success.** "Conversational guided needs analysis advisor" as the feature name was too long and needed rephrasing to a plain statement of what the advisor does. The target user was over-differentiated — distinguishing a private customer from a new customer added nothing. Three of the success-signal lines were slop: only eligible-user engagement and conversion rate mattered. Out of scope was correct, and correctly captured existing-customer functionality as the important exclusion.
- **Kata 2 — create `vision.md` and diff it against a hand-written `product-vision.md`.** The comparison surfaced a real gap: conversion rate appeared in `feature.md` but was missing from the vision document.
- **His three takeaways for reviewers:** review outputs before applying them; be careful which model you use, because smaller models are not always the right option; and make sure the inputs you give the model are not themselves purely generated, or you compound slop.

**Pipeline Observer — the problem (Raghunadh Sanam)**
- **Cost is a black box.** Every model call has a price tag, but nothing shows the running total across sessions and models. The Claude web UI shows total consumption and remaining credit against a corporate $50 or $100 allowance, and little more.
- **Authorship is unknown.** Claude drafts code and humans revise it; without attribution you cannot say how much of the codebase the agent actually authored.
- **No manual step should exist.** Any tracking that depends on someone remembering to log something will eventually stop happening.
- **Model comparison is guesswork.** New models ship every few months, and without per-run input, output, cache-read and cache-write token counts there is no basis for choosing the new model over the old one.

**The alternatives, compared honestly**
- **`/usage` and `/stats`** — built-in, real-time quota and rate-limit view in the terminal. Answers "am I about to hit my limit right now?" Terminal-only with no export, no per-model cost with live pricing, no LOC attribution, no cross-repo rollup.
- **`/insights`** — a monthly HTML report on personal usage patterns and friction points.
- **OpenTelemetry** — native OTel metrics, logs and beta traces, streamable to Grafana, Datadog, Prometheus or SigNoz. **Pros:** a standard protocol that plugs into stacks teams already run, org-wide fleet visibility enforced through managed settings, and distributed traces in beta for full request correlation. **Cons:** it needs a collector and a backend that someone owns and operates; it tracks lines-changed rather than authorship, so there is no agent-versus-human attribution; setup and export tuning is an ops job; and price changes have to be maintained there too.
- **The bundle's answer is a different question, not a better one.** `/usage` answers "am I about to hit a limit?"; the bundle answers "what did this cost, and how much of it survived?" The deck's stated position is that both are worth having.

**Best fit — which tool when**
- **Personal development work → the plugin in "all" mode.** Every session recorded automatically; that is the whole setup.
- **An AI Factory pipeline run → the plugin in pipeline-only mode.** Gated by `CLAUDE_TRACK_TOKENS=1` plus an active-ticket file, feeding `pipeline_state.json` phase by phase.
- **Org-wide fleet oversight → OpenTelemetry**, streamed into the observability stack security and platform teams already run.
- **These are not mutually exclusive** — the deck notes teams running the plugin locally and OTel centrally at the same time.

**The architecture: two hooks, one reporter**
- **Hook 1 — `track-loc-changes.py`, on `PostToolUse`.** Fires immediately after every Write or Edit call, in four steps: ① read Claude's intent from `tool_input`; ② read what is actually on disk, since the developer may already have edited it in the diff view; ③ diff both ways — `ndiff()` catches immediate human edits, a unified diff against `HEAD` gives Claude's net LOC change; ④ snapshot to `loc-state.json`, a running per-file ledger for the session.
- **Tracked per file:** `agent_added` / `agent_removed` · `immediate_human_added` / `immediate_human_removed` · `last_agent_content` · `agent_writes`.
- **Hook 2 — `track-token-usage.py`, on `Stop`.** One sweep when the session ends, doing two jobs. **Token tracking:** read the session transcript JSONL at `transcript_path`, extract input, output, cache-write and cache-read tokens per turn, aggregate totals by model, load live rates from `token-pricing.json`, compute cost, and append one record to `token-usage.jsonl`. **LOC sweep:** read `loc-state.json`, run `git diff HEAD` for every touched file to catch human edits made after the diff view closed, combine immediate and post-write edits into a total human delta, calculate the survival rate, append to `loc-usage.jsonl`, then delete `loc-state.json`.
- **Survival rate = `(agent_added − human_removed) / agent_added`.**
- **The reporter — `pipeline-report.py`** reads every `.jsonl` and summary file and generates one self-contained, interactive HTML dashboard with three views: **Pipeline Runs** (per-ticket table of phases, cost, agent LOC, survival rate, duration), **Token Usage** (KPI cards, model-share donut, daily cost bar chart, full session table), and **Agent vs Human LOC** (survival-rate KPI, daily stacked bar chart, per-file breakdown).
- **Installation is one `install.sh` after a clone**, which adds the hooks to `~/.claude` in the user profile. Data stays in the local workspace. One `.claude/` aggregates every repo, so multi-repo work rolls up without a monorepo.

**Why authorship is worth tracking**
- **Review effort** — a pull request that is 90% agent-authored needs a different review lens than one that is 90% hand-edited.
- **Quality signal** — a low survival rate means agent output is being rewritten heavily, which flags a prompt or specification problem before it ships rather than after.
- **Trust and disclosure** — organizations and clients are now asking what percentage of a codebase was AI-generated, and this answers with data rather than a guess.
- **Model ROI** — paired with cost data it answers whether an expensive model is earning its keep or a human is quietly rewriting half of what it produces. As Raghunadh Sanam put it: hundreds of dollars a day are being spent, and how many lines a human rewrites on top of that should be deterministic, not estimated.

**Turning the data into pipeline decisions**
- **Spot the expensive phase** — sort pipeline runs by cost per phase, and an Opus-heavy phase stands out immediately.
- **Spot the risky phase** — a low survival rate means agent output is not sticking, so tighten that phase's spec rather than the whole pipeline.
- **Right-size the model** — swap a boilerplate phase to Sonnet or Haiku, keep Opus where it earns its cost, re-run and compare.
- **The comparison question is a ratio, not a total:** did cost drop more than survival rate did? That is the signal.
- **Because the data is per-file and per-ticket, it trends over months** rather than being one run someone eyeballs once.

## Decisions & deadlines
| Date | What it gates |
|---|---|
| **29 July 2026** | Week 8 — the program's current position on the timeline. |
| **July – 15 September 2026** | Milestone 1 (teamwork). Teams design delivery workflows on L3 principles, supported by coaching, inspirational and demo sessions. |
| **15 September 2026** | Mid-checkpoint and interim report. |
| **16 September – November 2026** | Milestone 2 (teamwork and scaling). Teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final — winners awarded, learnings promoted internally and externally. |
| **5 August 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

No new registration windows or submission deadlines were announced in this session.

## Action items
- **All participants — block recurring calendar time** for team syncs, focused project work and self-study, and treat those slots as real commitments.
- **All teams — agree one tangible outcome at the start of each week** and review at the end of the week what was achieved, what slowed you down, and what to adjust.
- **All teams — keep a lightweight record** of decisions, progress, blockers and open questions.
- **All teams — prepare specific questions and decisions before each AI coaching session**, rather than using it for status reporting.
- **Teams without a coach — do not wait.** Keep the same rhythm and keep making progress.
- **Teams waiting on coach assignment — complete and update the team information and project description**, which is what the org team matches on.
- **Participants who have not started self-study — start now** on the revised version; those partway through should continue on the updated materials and apply what they learn to their team project immediately.
- **Participants without a team — find one** through the team-finding page.
- **Anyone interested in Pipeline Observer — clone it, run one phase and watch the numbers move.** The deck's suggested first experiment: run a phase on the default model, open the HTML report, note cost and survival rate, swap the model in config, re-run the same phase on the same ticket, and compare. No expensive model is needed — the point is to watch the numbers move when one setting changes.

## Notable details

**The 15-minute hands-on that did not happen.** The deck reserved 15 minutes for a live walkthrough — clone and install, run a phase on the default model, open the report, tweak the model in config, re-run, compare. Raghunadh Sanam offered to start the VS Code session; the host declined because the session was already out of time. Viewers were pointed to the published plugin and its documentation instead.

**Honest limits — what is not tracked.** The deck was explicit about the boundary:

| Situation | What gets recorded |
|---|---|
| Agent edits a file, you accept it as-is | Agent LOC only |
| Agent edits, you tweak it in the diff view first | Human delta captured immediately |
| Agent edits, you change it again later | Captured at session end by the `Stop` hook |
| You edit a file the agent never touched | **Not tracked — by design** |

Raghunadh Sanam gave the worked case: if an agent touches file A and never touches file B, human changes to file B are invisible to the plugin, because file B was never in the agent's scope. The deck states the only fix would be an independent filesystem watcher — a different architecture entirely.

**Inside an AI Factory run.** A ticket opens, the orchestrator steps through phases, and the developer runs `/clear` and resumes between them while the observer keeps tracking regardless. Because each phase gets its own cleared context, one phase's tokens never bleed into the next even inside a single developer session. Three writes happen:

| Data | Written by | Destination |
|---|---|---|
| Tokens per session | `Stop` hook | `.claude/token-usage.jsonl` |
| Tokens per phase | Orchestrator JSONL scan | `pipeline_state.json` → `phases[phase].tokens_used` |
| LOC per phase | `Stop` hook (reads active-ticket) | `pipeline_state.json` → `phases[phase].loc` |

With no active-ticket file present, the hook silently skips the pipeline writes and session tracking continues unaffected.

**Edge cases already handled.** Force-quitting a session leaves no entry, because `token-usage.jsonl` is append-only, and `loc-state.json` carries a `session_id` guard so the next session discards a stale file and starts clean. A new model or a price change is a direct edit to `~/.claude/token-pricing.json` with no code change and no redeploy, and model matching is prefix-fuzzy, so `claude-opus-4` covers every minor version. Two sessions ending at once are safe because every summary write takes an `fcntl.flock`, and a per-session `.tracked` marker guards against a hook running twice.

**Already in production.** The deck states the bundle is adopted on an active EPAM client engagement, tracking real pipeline runs rather than a lab demo, and Raghunadh Sanam confirmed it is actively used across different EPAM projects.

**Multi-agent pipelines are the intended target.** In an agentic pipeline several agents work together — one writing code, another adding test cases — and the plugin captures token usage and LOC per agent and per phase, which is how per-ticket and per-agent consumption becomes visible.

## Open questions / Q&A
The session ran out of time, so only one audience question was taken; the remainder were left to follow-up.

- **"Is it possible to use this AI Factory on client projects? Do we need special approval, or can we just copy-paste it?"** — Raghunadh Sanam: it is allowed in any client environment. It only adds hooks on top of the existing Claude Code setup, installs nothing else, and requires no server or backend — two Python scripts plus the hooks that call them.
- **"Can the presentation be shared with viewers?"** — the host directed viewers to the marketplace where the AI Factory is published together with its documentation, rather than distributing the deck separately. The specific marketplace location was not stated in the session.
- **The live hands-on demo was deferred, not answered.** Raghunadh Sanam offered to walk through the VS Code session and the host declined for time; no rescheduled slot was announced.
- **Whether the sales-advisor file-write failure was a Copilot bug, a GPT-5 mini limitation, or a workspace issue** was never determined — Maksim Karaban retried twice, then continued manually.

## Glossary
- **AI Factory** — a delivery pipeline where agents execute the SDLC phases under human orchestration, with the artifacts and telemetry of each phase captured in the repository. Building one is the goal of AI/Run Mission 2026.
- **AI/Run Mission 2026** — EPAM's company-wide bootcamp running June to December 2026: self-study by role, team formation, two teamwork milestones, and a Grand Final.
- **WIDE part / DEEP part** — the two halves of the self-study course. WIDE covers every role at working depth; DEEP goes to specialist depth in the learner's own role.
- **Kata** — a short, time-capped practical exercise in the self-study course. Katas chain, so each one's output feeds the next.
- **Hook** — a script Claude Code runs automatically at a defined point in a session. `PostToolUse` fires after each tool call, such as a Write or Edit; `Stop` fires once when the session ends.
- **LOC** — lines of code. Here, split into agent-written and human-written to show authorship rather than just volume of change.
- **Survival rate** — the share of agent-written lines still standing after human edits, computed as `(agent_added − human_removed) / agent_added`. A low rate signals the prompt or specification, not just the code.
- **Cache-read / cache-write tokens** — token categories billed at different rates when a model reuses previously processed context instead of re-reading it. Tracking them separately is what makes per-model cost comparison meaningful.
- **`pipeline_state.json`** — the AI Factory pipeline's own state file, holding per-phase data. Pipeline Observer writes `tokens_used` and `loc` into each phase's entry.
- **Active ticket** — the file marking which ticket a pipeline run is working on. Without it the hooks skip pipeline writes and record session data only.
- **OpenTelemetry (OTel)** — a vendor-neutral standard for emitting metrics, logs and traces to an observability backend such as Grafana, Prometheus, Datadog or SigNoz. Claude Code supports it natively.
- **Slop** — low-value generated text that looks plausible and adds nothing. Feeding generated content back in as a model's input compounds it.
- **LEARN** — EPAM's internal learning platform, where the self-study course is published.
- **L3 (AI-native)** — the maturity level where agents run delivery workflows end to end under human orchestration, as distinct from L2, where AI assists individuals task by task.

## Where to follow up
- Program information and registration: [epa.ms/ai-run-2026](https://epa.ms/ai-run-2026)
- Find a team, or find participants to join yours: [epa.ms/ai-run-26-teams](https://epa.ms/ai-run-26-teams)
- Program AI assistant, for questions about the bootcamp: [epa.ms/ai-run-mission-assistant](https://epa.ms/ai-run-mission-assistant)
- Questions the assistant cannot answer — email the org team: [OrgAIDeliveryProgram@epam.com](mailto:OrgAIDeliveryProgram@epam.com)
- Pipeline Observer questions and support: the **#pipeline-observer** channel
- The self-study course, in its revised version: EPAM LEARN
- Next session: Wednesday 5 August 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST
