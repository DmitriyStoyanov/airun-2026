# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #06 — Summary

**Date:** 15 July 2026 · **Session:** Inspirational Session #06 (Week 6 of AI/Run Mission 2026) · **Duration:** ~47 min (8:30–9:15 AM ET)
**Speakers:** Illia Hrybko (host, organizer) · Maksim Karaban (Business Analysis Manager) · Vamsikrishna Hari (Lead Systems Engineer)
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal)

## TL;DR
Agent pipelines cost $5–$50 per ticket and ship with no built-in breakdown of which agent spent what — Vamsikrishna Hari presented the **GitHub Copilot Observability Bundle**, a reusable OpenTelemetry + Prometheus package installed by four AI agents from a single `/onboard` prompt, that produces per-agent cost, token, latency and tool-call reports plus team and leadership HTML dashboards without changing agent code. Maksim Karaban showed the other half of the week's practice: solving Wide and Deep katas from the self-study course inside CodeMie by pasting the kata text into an assistant generator, for about six cents of token spend per kata. Program-side, the first 150 teams have been assigned AI coaches, ~900 teams and 15,558 participants are registered, and coach assignment continues weekly for teams that qualify.

## Context
This was the sixth weekly inspirational session of AI/Run Mission 2026, EPAM's program to build end-to-end, AI-native, self-improving delivery orchestrated by humans and running in production in 2026. Week 6 sits inside Milestone 1 (teamwork), which runs July to 15 September 2026; self-study and team formation continue in parallel, and the mid-checkpoint interim report is due 15 September. Milestone 2 (teamwork and scaling) runs 16 September to November, and the Grand Final winners are awarded in December.

The session ran in three parts: program status and the week's focus (Illia Hrybko), a live walkthrough of solving a self-study kata with CodeMie (Maksim Karaban), and the main talk on the Copilot Agents Observability Bundle (Vamsikrishna Hari), closing with a short Q&A that was cut for time. The next session is the following Wednesday, 22 July 2026.

## Core message
Agentic pipelines are being built and run without any measurement of what they cost or how they behave, so teams see the invoice before they see the breakdown. The fix Vamsikrishna Hari presented is not per-project instrumentation work but a packaged observability layer that an AI installer wires into any agent repo through VS Code hooks — so the same telemetry (per-agent cost, tokens, latency, tool calls, health) arrives at three levels, individual, team and leadership, without anyone editing agent code. His framing of the payoff was operational, not aspirational: the bundle saves a team two to three weeks of setup effort, because the underlying scripts are not straightforward and the documentation is not clear.

## Key points

**Program status**
- **Scale:** 15,558 bootcamp participants; 9,457 have started self-study (60.7%); 354 have completed the WIDE part (2.2%); 285 have completed the full self-study course (1.8%).
- **About 900 teams** and more than 15,000 participants have registered for the program.
- **The first 150 teams have received their AI coaches.** From the following month, further coaches are assigned each week to teams that qualify. Coaches go to teams of 4+ members.
- **Coach assignment priority** goes to teams that registered earlier, whose members completed the self-study course, and that described their project in sufficient detail. Self-study completion ratio within the team is a stated factor.
- **Teams do not search for a coach.** Once assigned, the coach contacts the team directly.
- **Many participants still have no team.** Illia Hrybko directed them to leap.epam.com to find others from their project or account — create a team, offer support, or join an existing one — and asked them not to postpone, because the teamwork phase is approaching.
- **Completing self-study is recommended before teamwork**, on the argument that a better-prepared team moves faster from discussing an idea to building a solution.

**Week #6 focus (deck slide 5)**
- **Build an AI kata routine:** block 20 minutes in the calendar every day this week for a kata, and make one of those sessions collaborative — invite 1–2 colleagues, work the same kata together for 20 minutes, and exchange ideas.
- **Prepare for the teamwork phase:** register the team, bringing diverse roles and experience together; meet as a team, agree what you want to achieve, and capture the goals as a living artifact so everyone shares the same understanding; prepare for the client conversation and do a dry run; meet your AI coach once assigned.

**The problem the Observability Bundle solves**
- **$5–$50 is the typical cost per ticket for one multi-agent run**, per the deck, against **zero built-in visibility** into which agent spent what.
- **Three blind spots are named:** cost (which model or agent is burning the budget), performance (which agent or tool dominates wall-clock time), and health (is the run healthy or silently failing — including whether the hooks themselves ran).
- **The target case is a project where agentic SDLC pipelines are already enabled but telemetry is not** — cost, token usage, tool calls and LLM calls are not visible, and there is no direct way to fetch that data without building something custom.

**The requirement: three levels of reporting**
- **Individual telemetry (per engineer / ticket):** per-agent tokens, cost and duration; LLM p50/p95 latency; tool usage and verify→fix loops; human interactions and human wait time.
- **Team pipeline report (per engineering team):** KPI cards for cost, tokens and duration; an A0–A6 agent coverage grid; charts for cost by model, tokens and tools; sprint and date filtering.
- **Leadership report (per org):** total spend and cost per day; cost by team and by model; adoption in users, teams and tickets; delivery health at a glance.

**What the bundle is**
- **A reusable OpenTelemetry + Prometheus package for VS Code Copilot agent pipelines** — point it at any agent repo and get per-agent metrics, cost, latency and team dashboards.
- **Not dependent on the agents.** It is wired via VS Code hooks, not manual instrumentation, so agent logic is untouched.
- **Architecture-agnostic.** It fits orchestrator→subagent, agent-to-agent handoff, single-agent, and mixed patterns.
- **100% local and off by default.** No phone-home; metadata only, never prompt content.
- **Installed by an AI agent** — an interactive installer, not a README to follow.
- **Published on the LEAP Portal**, with links promised after the session.

**The four installer agents**
1. **Observability Setup Agent** (entry point) — interviews you, scans, and orchestrates the subagents into one tailored install.
2. **Repo Scanner** (read-only) — inventories the target repo: agents, hooks, state files, VS Code settings. Modifies nothing, and can work out the execution pattern if you do not know it.
3. **Telemetry Configurator** (installer) — installs configs, hooks and scripts, wires agents by pattern, and generates `observability-config.json`.
4. **Report Generator Setup** (reporting) — builds the team-level HTML dashboard generator plus team/sprint config.

Run via prompts: `/onboard`, `scan-repo`, `verify-setup`, `setup-reports`.

**The onboarding flow: five phases, one prompt**
1. **Interview** — 10 questions: workspace path, execution pattern, aggregation level, reporting, models used.
2. **Scan** — the Repo Scanner inventories agents, hooks, state files and settings in the target repo.
3. **Configure** — the Telemetry Configurator installs configs, wires hooks, writes `observability-config.json`.
4. **Reports** (optional) — the Report Generator Setup builds HTML dashboards plus team/sprint config.
5. **Summary** — a manifest of files created and modified, plus copy-paste next steps.

The Configurator is **pattern-aware**: based on the interview answer it modifies the orchestrator only, every agent in a handoff chain, or nothing at all (single agent).

**How the telemetry actually flows**
- **VS Code / GitHub Copilot emits metrics in OpenTelemetry-compatible format by default** — the bundle captures that stream rather than inventing one.
- **An OpenTelemetry Collector and a Prometheus time-series database run locally as downloaded binaries** — nothing is installed system-wide or on a shared server. They are started when the pipeline starts and stopped before it ends, by the hooks.
- **Two hooks do the work.** The **observability hook** runs at pipeline start and end, bringing the collector and Prometheus processes up and down. The **OpenTelemetry hook** runs per agent, on pre-tool-use and post-tool-use, and computes the delta between the metrics before the agent started and after it stopped — that delta is what becomes the per-agent numbers.
- **Every run produces two reports in a common workspace folder:** a JSON file (machine-readable, consumed by the aggregation scripts) and a Markdown file (human-readable, showing per agent the LLM calls, duration, input/output tokens, model used, tool calls, and cost).
- **Two generated scripts close the loop.** `auto push report` pushes the artifacts to shared storage — a Git repository or SharePoint — after the pipeline completes; `generate report` runs from that central location, aggregates all the JSON files, and produces the HTML dashboards.
- **Onboarding is a one-time, one-person job per project.** An architect or lead runs it once; every other engineer only runs the `install dependencies` script to download the two binaries, which can be folded into the project's existing setup script.

**Outcomes claimed (deck slide 17)**
- **Cost visibility** — spend broken down by model, agent and pipeline phase, before the invoice.
- **Performance tuning** — p50/p95 latency, to find the slowest agent and the priciest LLM call, then tune tool calls or instructions.
- **Budget control** — cumulative spend tracked across sprints; actual vs. expected tokens.
- **Team dashboards** — self-contained HTML with per-team tabs and sprint filters, no server needed.
- **Audit trail** — every run produces JSON + Markdown, written incrementally, never overwriting.
- **Zero friction** — one install, no code changes, roughly 5 minutes to first metrics. Vamsikrishna Hari put the saving at **two to three weeks of effort** per project.

**Deliberate design choices**
- **Local-first** — all telemetry stays on the machine; data leaves only via a configured push, and every process started for telemetry is temporary.
- **AI-driven installation** — the install adapts to any repo and pattern rather than assuming one.
- **Zero agent-code changes** — hooks plus the OTel SDK; agent logic is untouched (minimal changes only where pipeline state must be read).
- **Non-blocking hooks** — a hook failure degrades telemetry, never the pipeline.
- **Config-driven and pattern-agnostic** — one JSON file drives it.

**Stated limitations**
- **VS Code Copilot only** — it relies on Copilot's OTel SDK, not arbitrary agent frameworks. The hooks themselves can be made cross-compatible, but the default settings and scripts assume VS Code.
- **macOS / Linux** — no Windows-native path at the time of the session; Vamsikrishna Hari said the Windows version is ready and expected within the week or the following one (by ~24 July 2026).
- **Local stack per developer** — collector and Prometheus run per machine, not as a shared cluster.
- **Cost is an estimate**, derived from configured or dynamic pricing. It is not a billing source of truth.
- **Attribution needs discipline** — feature IDs and patterns must be set correctly for clean rollups.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| Week of 15 July 2026 | Coach assignment continues weekly for teams that qualify; the first 150 teams already have coaches. |
| This week (by ~22 July 2026) | Register your team if you have not; meet as a team and capture goals; prepare and dry-run the client conversation. |
| ~24 July 2026 ("this week or next") | Windows compatibility for the Observability Bundle expected to ship. |
| 22 July 2026 | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |
| 15 September 2026 | End of Milestone 1; mid-checkpoint and interim report. |
| 16 September – November 2026 | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| December 2026 | Grand Final; winners awarded, learnings promoted internally and externally. |

No deadline was set for team registration itself in this session, and no date was given for the LEAP Portal links to the Observability Bundle beyond "post the session".

## Action items
- **All participants — block 20 minutes daily this week for an AI kata**, and make one of those sessions collaborative with 1–2 colleagues.
- **All participants without a team — go to leap.epam.com** and find others from your project or account; create a team or join one. Do not postpone.
- **Teams — register at** [epa.ms/ai-run-26-team-registration](https://epa.ms/ai-run-26-team-registration) if not yet registered, bringing diverse roles together.
- **Teams — meet, agree participation goals, and capture them as a living artifact.**
- **Teams — prepare for the client conversation and do a dry run**, using [epa.ms/ai-run-26-how-to-speak-with-your-client](https://epa.ms/ai-run-26-how-to-speak-with-your-client).
- **Teams — wait for the AI coach to make contact**; do not go looking for one.
- **All participants — like and repost Dmitry Tovpeko's LinkedIn post** on the AI/Run Mission 2026 launch. Illia Hrybko's stated reason: more clients discovering the program creates conversations and new opportunities.
- **Participants using CodeMie for katas — control token consumption.** Maksim Karaban's warning: hitting the account limit blocks access to some models.
- **Projects running Copilot agent pipelines without telemetry — an architect or lead runs `/onboard` once** from the bundle repo; every other engineer then runs only the `install dependencies` script.

## Notable details

**Solving a kata with CodeMie (Maksim Karaban)**
- **The premise:** solving katas with EPAM's existing AI tools "is not a big deal" — it is mostly a question of how you operate the tools you already have.
- **The method:** create an assistant/agent in CodeMie, but generate its instruction with AI rather than writing it by hand. He pasted the kata's Challenge and Input into the instruction generator, then the Goal, Superpower moment, Steps, Tips and Outcome, and hit *Generate with AI*. The tool produced the description, conversation starters and the instruction itself — short, and covering the task asked of it.
- **Model choice:** he recommended **Sonnet 4.6** as fully satisfying the output quality he needed. Sonnet 5.0 and Opus are available, but per-account limits apply in CodeMie.
- **The chain:** with the assistant saved, he pasted the kata content into chat and it produced the required `feature.md`, which can then be revised or reformatted on request. He then ran the next kata in the series through the same assistant, and a Deep kata after that, to show the approach scales past the Wide series.
- **Three ways to improve the output:** review it manually and tell the agent what to change; build a pipeline of agents that review each other; or take the output into another tool — DIAL, ELITEA, or a project-specific set such as Kiro or Cursor.
- **A named limitation:** CodeMie cannot currently generate Markdown files. It can produce Excel files and presentations; Markdown is "a bit more complicated".
- **Cost of the demo:** roughly **six cents** for the task shown. Frontier models like Opus consume more.
- **Human in the loop is required**, especially when working with real project data — supply the context correctly, including a high-level overview of the project or the feature.
- He offered to answer questions directly, and pointed to recorded AI/Run + CodeMie team events and BA community events where he explains CodeMie's capabilities in detail.

**Sample individual report — ticket NWR-4210 (deck slide 11)**
- **Headline numbers:** $48.41 pipeline cost · 24.84M total tokens · 11 human interactions · 44m 55s human wait.
- **Cost by agent, across 6 runs (Enhancement / High):** A3b Builder $13.48 · A1 Decomposer $10.39 · A4 Re-verify $10.36 · A4 Verifier $6.00 · A0 Analyzer $5.67 · A3c Fixer $2.51.
- **Three readings the deck draws from it:** the Builder is the cost driver at $13.48 and a candidate for a cheaper model; the verify→fix loop cost real money, since the Verifier ran twice ($6.00 + $10.36) after a single fix; and wall clock is not work — of 2h 27m elapsed, 44m 55s was human wait, not agent time.

**Sample team & leadership view — 42 tickets, 6 teams (deck slide 12)**
- **Headline numbers:** $299.41 total cost · $7.13 average per ticket · 81% completion · 17 active users.
- **Cost by model:** gpt-5.3-codex $106 · claude-opus-4.6 $102 · claude-sonnet-4 $69 · gpt-4.1 $22.
- **Three readings:** spend is concentrated — two premium models account for roughly 70% of cost, which the deck calls a standardization lever; adoption is real — 17 users across 6 teams, 42 tickets automated; delivery is healthy at 81% completion, with partial runs visible rather than hidden.

**The ten interview questions, as demonstrated live**
Vamsikrishna Hari ran the onboarding against a purpose-built demo project holding agents but no telemetry. The questions he showed cover: the agents' workspace path; the execution pattern (orchestrated sub-agent, agent-to-agent handoff, or "I don't know" — in which case the Repo Scanner works it out); the agents directory; the hooks directory; the aggregation level (per ticket, per prompt, or per agent — this shapes the whole telemetry configuration); how pipeline state is tracked (completed, in progress, stopped mid-run, resumed), which the hooks read when starting telemetry; and where reports should be stored centrally (Git repository or SharePoint). After answering, the operator waits while the agents run.

**Prerequisites**
VS Code; Python; macOS or Linux; the agents repository cloned locally *before* cloning the bundle, so it can be given as a reference; then clone the bundle repo and run `/onboard`.

**The demo repository shape**
The example wired an orchestrator agent running three sub-agents — Builder, Analyzer and Verifier. The OpenTelemetry hook attaches to each of the three; the observability hook attaches at the pipeline boundary. A macOS-compatible install directory holds the downloaded OpenTelemetry and Prometheus binaries.

**Reports shown were sample data.** Vamsikrishna Hari stated explicitly that the individual, team and leadership dashboards on screen were generated for a demo project a couple of days before the session, not from a production engagement — though the bundle itself is already implemented on some of their projects.

## Open questions / Q&A
The session ran out of time for a full Q&A; Illia Hrybko noted that most questions had already been answered in the chat, and Vamsikrishna Hari answered five live. The chat answers are not captured here, so this list is incomplete.

- **How is this custom telemetry different from the setup described in the document link shared in chat?** — It leverages the same setup and the same OpenTelemetry metrics VS Code emits by default. What the bundle adds on top is customized hooks that are compatible across different usage patterns.
- **How do these hooks affect pipeline performance?** — The hooks are deliberately built to fail silently: a hook failure never stops the pipeline. It does produce a hook failure report, so when telemetry is missing you can see which hook failed and why.
- **Has it been tested / is it in use anywhere?** — It is already implemented on some of their projects. The reports shown in the session were generated for a demo project a couple of days beforehand.
- **Git or SharePoint for central storage?** — Git is preferred. SharePoint means dealing with GraphQL authentication, which he described as tricky, whereas agents already have Git access, so artifacts can be pushed automatically.
- **What does the onboarding itself cost, compared to just prompting an agent at the repositories?** — Cost is relative to how many agents the installer must read through. There is no clear metric yet. His demo onboarding — a simple, non-enterprise dummy project — took **39 credits**; cost amplifies with project complexity and agent count.
- **Does it work with VS Code Insiders?** — It should work for both VS Code and VS Code Insiders, though "maybe not perfectly" — it needs some customization.
- **Not answered in the session:** the LEAP Portal links to the bundle repository were promised for after the session but not shown on screen; no date was given for team registration closing.

## Glossary
- **AI Factory** — a governed, repeatable delivery setup where AI agents do defined parts of the SDLC work under human orchestration. Vamsikrishna Hari used "bundle" and "factory" interchangeably for his observability package.
- **AI kata** — a short, time-capped practice exercise from the self-study course. The **WIDE** part covers all roles broadly; the **DEEP** part goes into your own role. Each kata has a Challenge, Input, Goal, Superpower moment, Steps, Tips and Outcome.
- **CodeMie** — EPAM's AI software-delivery platform, used here to create an assistant that solves katas.
- **DIAL** — EPAM's enterprise AI / LLM orchestration platform.
- **ELITEA** — an EPAM internal AI tooling platform.
- **LEAP / LEAP Portal** — EPAM's internal learning and capability platform (leap.epam.com), used here for finding teammates and for publishing the Observability Bundle.
- **OpenTelemetry (OTel)** — a vendor-neutral standard and SDK for emitting traces, metrics and logs. VS Code and GitHub Copilot emit metrics in this format by default.
- **OpenTelemetry Collector** — a cross-platform process that receives telemetry from an application and forwards it onward. Here it runs as a downloaded local binary.
- **Prometheus** — a time-series database, common in DevOps and SRE work, which scrapes and stores the collected metrics. Here it also runs as a local binary, started and stopped with the pipeline.
- **Hook (pre-tool-use / post-tool-use)** — a script the agent runtime runs automatically before and after a tool call. The bundle uses this pair to capture the metric delta for each agent without touching agent code.
- **p50 / p95 latency** — the median and 95th-percentile response time across LLM calls. p95 exposes the slow tail that an average hides.
- **Orchestrator → sub-agent vs. agent handoff** — two pipeline shapes. In the first, one parent agent calls subordinate agents; in the second, agents pass work to each other in a chain. The Configurator instruments the orchestrator only in the first case, every agent in the second.
- **A0–A6 agent grid** — the coverage grid on the team report, one column per pipeline stage agent (Analyzer, Decomposer, Builder, Verifier, Fixer and so on), showing which stages actually ran for each ticket.
- **Verify→fix loop** — the cycle where a Verifier agent rejects work, a Fixer agent repairs it, and the Verifier runs again. Each pass costs tokens, which is why the sample report separates "A4 Verifier" from "A4 Re-verify".
- **Feature ID** — the identifier that ties a pipeline run to a ticket or feature, so costs roll up correctly by ticket, team and sprint. Setting it wrong breaks the aggregation.
- **Credit** — the CodeMie / Copilot consumption unit reported for an agent run; the demo onboarding consumed 39 of them.
- **Milestone 1 / Milestone 2** — the two teamwork phases of the program. Milestone 1 (July – 15 September 2026) designs delivery workflows on L3 principles; Milestone 2 (16 September – November 2026) scales and advances them toward the Grand Final.
- **L3 (AI-native)** — the target maturity level of the program: delivery workflows designed and run around AI agents under human orchestration, rather than AI used as an assistant alongside unchanged process.

## Where to follow up
- Program information and registration:
  [epa.ms/ai-run-2026](https://epa.ms/ai-run-2026)
- Team registration:
  [epa.ms/ai-run-26-team-registration](https://epa.ms/ai-run-26-team-registration)
- How to speak with your client about the program:
  [epa.ms/ai-run-26-how-to-speak-with-your-client](https://epa.ms/ai-run-26-how-to-speak-with-your-client)
- Program AI assistant (first stop for questions):
  [epa.ms/ai-run-mission-assistant](https://epa.ms/ai-run-mission-assistant)
- Find teammates on your project or account:
  [leap.epam.com](https://leap.epam.com)
- Org team, if the assistant does not have the answer: `OrgAIDeliveryProgram@epam.com`
- Session recording:
  [videoportal.epam.com/video/dYo2mB4a](https://videoportal.epam.com/video/dYo2mB4a)
- The Observability Bundle is published on the LEAP Portal; Vamsikrishna Hari said he would share the direct links after the session, and invited follow-up questions on the setup.
- Maksim Karaban invited direct contact on CodeMie questions, and pointed to recorded AI/Run + CodeMie team sessions and BA community sessions covering CodeMie's capabilities in detail.
- Next session: Wednesday 22 July 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
