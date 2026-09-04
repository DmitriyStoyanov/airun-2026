---
type: foundation-module
module_id: "010"
title: Onboarding
created: 2026-05-25
last_reviewed: 2026-09-04
status: review
prerequisites: []
carries_forward_to: ["020", "1111"]
total_minutes: 65
tags: [onboarding, running-case, t-shape, carry-forward, tooling]
---

# Module 010 — Onboarding

**Focus:** Understand the program goal, how the course is built (Theory and Practice), set up your tools, and choose the running case you use in every module.

**Total time:** ~65 min (~40 min Theory + ~20 min Practice + ~5 min Assessment). First-time tool setup adds 15–60 min of hands-on work, plus a possible wait for access grants — see §1.6 for what to request first.

**Audience:** All delivery roles, any starting maturity.

**On this page:**

| § | What's inside | Time |
|---|---------------|------|
| 1 | Theory: 1.1 the program and course structure · 1.2 what "agent" means · 1.3 how a module is built · 1.4 the kata habit · 1.5 carry-forward and the running case · 1.6 tooling and client-data care · 1.7 baseline and cadence | ~40 min |
| 2 | Materials: EPAM links, reference cases A / B / C, glossary | look-up |
| 3 | Practice: tool setup + your `onboarding.md` | ~20 min |
| 4 | Assessment: 3 questions + 2 reflections | ~5 min |

## About this course

This is the self-study course of **AI/Run Mission 2026: Build your AI Factory (Bootcamp 4.0)** — EPAM's ~6-month AI-native delivery program. You take the course first, on your own. The bootcamp itself is teamwork on a real account.

The program runs in four steps:

1. You complete this course individually.
2. You find a team on your account or project and register it for the bootcamp.
3. Your team works toward a delivery result (July–November 2026).
4. The bootcamp closes with finals and awards (December 2026).

The course also works on its own. If you are taking it outside the bootcamp — no team, no account work — ignore the references to bootcamp activities and complete the course parts.

## Objectives

- **Learn to do:** understand the program goal, pick a running case you keep for every module, and produce your first carry-forward artefact.
- **Skills (role):** read the AI Maturity Matrix; score your current project at L1 / L2 / L3; identify which parts of a role module belong to the Wide path and which to the Deep path.
- **Skills (tooling):** set up and verify a chat assistant, an IDE with a coding agent, Claude via CodeMie, and a DIAL API key; know which tier each tool sits in for client-data care.
- **Outcome:** an `onboarding.md` file — the Onboarding Baseline.
- **Tested by:** the running-case gut-check plus the Assessment in §4.

---

## 1 — Theory

⏱ ~40 min. Seven topics, in order.

### 1.1 — The program goal and the structure of the course

The program goal is a named level on the AI Maturity Matrix: **EPAM AI SDLC Maturity Level 3 (Frontier)** — AI is part of how the team delivers, not a tool a few people use on the side. You place your own project on the full maturity model in Module 020; for now, note the goal.

You do this course on your own to build personal fluency, captured as artefacts. In the bootcamp, your team applies the practices on real delivery. The aim of the course is to reach that team stage with artefacts your team can use and you could be ready and comfortable to build from scratch or reuse one of EPAM AI Factories for that.

**The self-study course has three parts, in order:**

| # | Part | Modules | What it does |
|---|------|---------|--------------|
| 1 | **Foundation** | 010, 020, 030 | Set the goal, set up tooling, choose your running case; the shared operating model, the AI Factory, the vocabulary, and how EPAM delivers as a network of AI Factories |
| 2 | **10 role modules** | 100 → 1000 | One module per delivery role — Wide for every role, Deep for your primary role |
| 3 | **Assembly Line** | 1111 | Wire your role-agents into one AI Factory and use it |

Modules 010, 020, and 030 are **foundation modules** — one shared introduction for everyone. The 10 role modules and the Assembly Line are where the T-shaped work happens.

![The three parts of the self-study course: Foundation (010, 020, 030), then ten role modules (100 to 1000), then the Assembly Line (1111)](diagrams/course-structure.svg)

**The course is T-shaped.** You build wide literacy across all 10 roles (the Wide path), so you can read what the next role produces and pass it work it can use. You build depth in your own role (the Deep path). You do Wide for every role; you do Deep for exactly one.

| # | Path | Scope | Goal | Time |
|---|------|-------|------|------|
| 1 | **Wide** | All 10 role modules | Fluency — read, evaluate, hand off across roles | ~3h per module |
| 2 | **Deep** | Your one role module | Capability — produce and defend the role's L3 artefacts | +~6h, once |

![The T-shaped curriculum: a Wide path of cross-role fluency across all ten role modules, with a Deep path of specialist capability in your one primary role](diagrams/t-shaped-curriculum.svg)

**Choose one primary skill** — the role that best matches your day job — and complete its Deep path in full. That is the one role you take Deep. You still do the Wide path for all 10 roles, including your own. You can move faster through the Wide path of your primary skill, but do it anyway, so you finish the program with the complete set of carry-forward artefacts.

For one learner doing every Wide path and one Deep path, the program runs about **40 hours**. The 10 roles, with what each contributes in AI-native delivery:

| # | Role track | What it contributes |
|---|------------|---------------------|
| 1 | **Consulting / SME** | Frames the AI opportunity, owns discovery quality, turns business signals into delivery scope |
| 2 | **Product Management / BA** | Hardens requirements with AI, owns stories and acceptance criteria as artefacts |
| 3 | **Design & Experience** | Co-designs human-AI interaction, validates AI-generated UX, owns experience artefacts |
| 4 | **Architecture** | Designs the system around AI capabilities and limits, owns ADRs and guardrails |
| 5 | **Engineering** | Builds with AI in the loop — code, tests, reviews — owns the context files agents read |
| 6 | **Quality** | Generates and curates tests with AI, owns evaluator definitions and quality gates |
| 7 | **Data** | Builds the data products that feed AI workflows, owns data quality and lineage |
| 8 | **Infrastructure & Operations** | Operates the platforms agents run on, owns AI cost, telemetry, and reliability |
| 9 | **Security** | Owns the policy boundary around AI usage, reviews agent permissions and outputs |
| 10 | **Delivery & PM** | Sets the operating model, sponsors champions, owns delivery and AI-ROI metrics |

As you read each Wide module, keep your own role in mind: *"What artefact does this produce for someone in my role?"* You name your primary skill in the Practice step.

### 1.2 — What "agent" means in this course

Six terms recur in every module. Get these straight:

- **LLM** — the model itself: a neural network that reasons, drafts, explains, synthesises, and can signal tool calls in its output. What it cannot do alone is execute those calls, persist memory across turns, or take any action in the world — that requires a harness around it.
- **Agent harness | Harness** — the scaffolding that turns a model into something that can do work: a context, a set of tools it can call, files it can read, a stopping rule, sometimes a sub-agent it can spawn. *GitHub Copilot*, *Claude Code*, *Cursor*, and *CodeMie Code* are harnesses.
- **Agent** — an LLM plus a harness, specialised to a job, with a written spec that says what it does, what context it reads, what tools it may call, and what good output looks like. A coding agent, an agentic browser, a deep-research agent, and a voice agent are all instances of this pattern.
- **Context** — everything the agent reads before it acts: the conversation, any files or documents loaded into the session, the rule file that describes the codebase conventions, and tool outputs from previous steps. Context determines what the agent knows. An agent with poor context produces plausible output that misses the actual requirements; an agent with well-engineered context produces output that fits the real system.
- **Skill** — a reusable, named instruction pack a harness can load on demand. A Skill defines how to approach a category of task — for example, "apply the house format to a curriculum module" or "run a seven-lens code review". Skills are the unit of repeatable workflow; the Deep path of the Engineering module produces one.
- **Specification (spec)** — the written document that defines what an agent should do. It can describe the agent itself (its role, tools, constraints, and success criteria), a task for it to execute, or a workflow it should follow. A spec turns intent into something a harness can run and a team can review, audit, and hand off.

![Agent anatomy: an LLM wrapped by an agent harness becomes an agent, with a specification defining its role, context, tools, constraints, and good output](diagrams/agent-anatomy.svg)

The Final Kata at the end of every role module is the *specification* of one such agent for that role. Those agents run inside an operating model — the AI Factory.

### 1.3 — How every module is built: Theory and Practice

Every role module has two halves: **Theory** — what you need to know — and **Practice** — what you produce. Each role module moves in the same order:

![How every role module is built: Role Context, then Theory (Wide and Deep), then the Kata series (Wide to Deep), then the Final Kata, ending in a carry-forward artefact that feeds the next module](diagrams/module-anatomy.svg)

**Theory has two parts.** You read the Wide part for every role; you read the Deep part only for the one role you take Deep.

| # | Theory | Who reads it | What it covers |
|---|--------|--------------|----------------|
| 1 | **Wide Theory** | All learners | Shared literacy for the role — enough to read its artefacts, judge them, and hand off |
| 2 | **Deep Theory** | Your one role | Specialist depth — the advanced moves, the anti-patterns, and the human-owned decisions AI does not make for you |

**Practice has three kata types.** A kata is a short exercise that ends in a saved artefact, not a closed chat. It is not a quiz and not a restatement of the theory. Katas chain: each one's output is the next one's input.

| # | Kata type | Who does it | Time cap | Output |
|---|-----------|-------------|----------|--------|
| 1 | **Wide kata** | All learners | 15 min | Something in that role you have not done end to end, in a form readable outside the role |
| 2 | **Deep kata** | Your one role | 30 min | The specialist artefact pack for real delivery |
| 3 | **Final Kata** | All learners | ~60 min | A runnable spec for the role's Agent or Skill — the full specification of one role-agent |

The Final Kata ends every role module — a non-specialist produces a thinner spec, a specialist a production-grade one. The ten role-agent specs chain into one pipeline: the AI Factory you wire and run in the Assembly Line (Module 1111).

Foundation modules (this one, 020, and 030) share a simpler shape: no Wide/Deep split and no Final Kata. This module ends in one mandatory practice step — the Onboarding Baseline in §3 below. Modules 020 and 030 use foundation katas instead: mandatory for everyone, counted separately from the 15/30-minute role-module caps.

**The delivery loop.** Beneath the learning cycle is the delivery pattern your artefacts feed. At L3, a human writes and reviews the spec; agents do the execution under human checkpoints:

![The L3 delivery loop: a human writes and reviews the spec, then Draft, Critic, and Implementation agents execute, with tests and QA running as a parallel flow off the same spec](diagrams/l3-delivery-loop.svg)

A chat log is not a deliverable; a spec is. Every role you study uses this same loop with its own context and tools.

### 1.4 — AI Kata: the core habit

The word "kata" comes from martial arts — a structured, repeatable movement sequence practised until it becomes automatic. In this course, a kata is a short, focused exercise: 15 minutes, one concrete output, one saved artefact.

Trust in an AI tool comes from using it — seeing where it helps, where it drifts, and how to steer it back. You cannot read your way to that.

**How to run a daily kata:**

- Pick one kata task and finish it in ~15 minutes
- If you finish early, don't skip ahead — vary the prompt, try a different output format, push an edge case.
- If you are still stuck at 15 minutes, stop, note what blocked you, and try a simpler version tomorrow.
- A small amount every day compounds faster than a long session once a week.

![Daily kata habit: pick one kata task, run it for about 15 minutes, save the artefact, vary the prompt or note the blocker, and repeat on the next working day](diagrams/daily-kata-habit.svg)

**Team kata (optional):** 3 people run the same kata for 10 minutes independently, then compare for 5. Three prompts, three outputs, three readings of what worked — that comparison is the learning.

Use your current account or client scenario as the kata input wherever you can. Where that is not possible, the reference cases in §2 are ready to use.

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

The goal of this course is to teach you how to integrate work components from different roles into a single pipeline — much like an AI Factory — along with all the skills needed to support that process. Katas are a concept, not a tool to be applied literally. For your specific work, adapt everything to your own setup and context. Use these katas as a source of inspiration and a way to refine your skills.

> ⚠️ **Client-data rule.** Katas reference a range of tools to show market options. If a tool is not EPAM-approved (DIAL, CodeMie, ELITEA, EPAM Digital Platform), do not use it with customer or sensitive EPAM information. Use a reference case or a non-confidential version of your running case. Follow the [EPAM Acceptable Use of AI Policy](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai) and the [mandatory process guidelines](https://kb.epam.com/spaces/EPMMACD/pages/1976786498/Mandatory+Process+Guidelines+Acceptable+use+of+AI+at+EPAM).

### 1.5 — Carry-forward and the running case

Keep one idea in mind for the whole program: you build one delivery system, one artefact at a time. Each module produces a labelled artefact and hands it to the next; Module 1111 wires them into one pipeline and runs it. This module produces the first input every later module builds on.

A carry-forward artefact is the one reusable thing a module produces that a later module consumes as input. It is not a certificate that you finished — it is a working input with a name, a format, and a downstream consumer. Module 100 produces an Opportunity Brief; Module 200 consumes it to write requirements. Each module's `consumes_from` is wired to an upstream module's `carries_forward_to`. Each hand-off is real: the artefact one module produces is the input the next one opens.

![The carry-forward chain: Foundation modules 010 (Onboarding), 020 (Fundamentals), and 030 (AI Factories) establish the running case shared across Role Modules 100–1000, whose ten role-agent specs feed the 1111 Assembly Line](diagrams/carry-forward-chain.svg)

For the chain to produce one coherent delivery system rather than 10 disconnected exercises, every module works on the **same scenario** — your running case. You choose it once, here, and keep it across every module. The best case is your own current project; if you have none, or an NDA blocks sharing project details, the course provides three reference cases — A (omnichannel retail), B (insurance cloud migration), and C (a data product, for the Data role) — detailed in §2. Most role modules accept either your running case or Case A / B as their Wide-kata input; pick one and stay on it. The case matters again at **Module 1111**, where you run one feature from it end to end through your assembled AI Factory. You check the case in the Practice step.

Every artefact in this course is produced the same way: the AI drafts the file, you hand-edit the `.md` to fix what is wrong or missing, then you feed the edited file back as the AI's source of truth. The file is the memory, not the chat. Keep your artefacts in a plain `.md` editor ([Obsidian](https://obsidian.md) works well as a viewer); you produce your first one in the Practice step below.

### 1.6 — Tooling, client-data care, baseline, and cadence

**All course materials are in the course repository.** Every module, theory file, kata, and template is at the repository link shared with your cohort. You can read them there, and you can point your own agents at them to work through the course faster.

**Set up your tools.** Before Module 020, get four things working. These four are the only mandatory setup — every other tool named in this section appears in later katas and needs nothing from you now. Which products you use depends on what your project and EPAM approve — start by asking on your project which AI tools you are allowed to use (see §3). File the DIAL API key request first: the grant can take a few days, and you can read on while it processes. CodeMie needs no request — every EPAM employee has access by default. The EPAM-standard options:

| # | Tool | Option | Why you need it |
|---|------|--------|-----------------|
| 1 | **Chat assistant** | **EPAM DIAL** (multi-model) | Chat-based katas, model comparison, drafting |
| 2 | **IDE with a coding agent** | Claude Code, GitHub Copilot, Cursor, Codex, Gemini, or Kiro — customer- or EPAM-requested. New to IDEs? Start with VS Code + GitHub Copilot, or Cursor | Build katas and the Practice step |
| 3 | **Claude via CodeMie** | **EPAM CodeMie — Claude** (Claude Desktop through the CodeMie proxy) | Agentic work on files with EPAM access |
| 4 | **DIAL API key** | Request via the EPAM Support Portal (personal or project usage pattern) | Call models programmatically from scripts and katas |

Version control is GitLab. You do not need to set up a repository for this module; keep your artefacts as local `.md` files for now.

**Tools used in the katas.** Across the program, katas draw on a wider set than the four above. You meet each category where the table says — nothing here needs setup now:

| Category | Examples | What you use it for in this course |
|----------|----------|-------------------------------------|
| General AI chat | EPAM DIAL, MS 365 Copilot, ChatGPT, Claude, Gemini | Drafting, critique, and comparing models — the workhorse of katas in every module |
| Diagrams & ideation | Miro, draw.io, Mermaid | Turning kata outputs into diagrams — journeys, architectures, pipelines; every module |
| Deep research | Perplexity, ChatGPT / Gemini / Claude deep research | Market, domain, and technology scans that feed kata inputs; every module |
| Coding agents | GitHub Copilot, Claude Code (CodeMie Claude), Cursor, Codex, Gemini CLI | Building, refactoring, and testing on your running case (7 of 10 role modules); your Final Kata agent spec targets one |
| EPAM Gen AI | DIAL, CodeMie, ELITEA | EPAM-approved by default — use them for EPAM-internal material; client material additionally needs your project's AI policy to allow it (see the tiers below). Katas in Consulting, PM/BA, Architecture, Engineering, Infra & Ops |
| Evaluation & observability | LangSmith, Braintrust, Arize Phoenix | Scoring agent output against criteria; katas in PM/BA, Quality, Infra & Ops, Security, Management |
| MCP servers | Model Context Protocol servers — e.g. Playwright MCP, EPAM Digital Platform MCP | Giving agents access to files, repos, and systems; Architecture, Engineering, Quality katas |
| Prototyping | Lovable, Bolt.new, Google AI Studio, Figma | Clickable prototypes; Design and Data modules |

Some examples in the table are commercial. Use a licensed tool only when your project or EPAM provides the licence — otherwise take the EPAM-provided or free option in the same row (DIAL instead of ChatGPT, Mermaid instead of Miro, CodeMie Claude instead of Cursor). No kata requires a personal purchase.

External and personal tools are for **training only — never client or customer data**. Use them on a reference case or a non-confidential version of your own project. (The data-tier rule below is the canonical version.)

**Where each tool may run.** Tools fall into three tiers by who owns them and what data they may touch. Match the tier to your running case *before* you start.

| # | Tier | What it is | Use it for |
|---|------|------------|------------|
| 1 | **Personal** | Claude Code, Cursor, Copilot, Gemini on your own subscription | Training and katas only — **never client or customer data** |
| 2 | **Client** | The engagement's own subscriptions and infrastructure | Real project work; ground katas here when your running case is a live project |
| 3 | **Company** | EPAM DIAL, CodeMie, org GitHub Copilot (request via support.epam.com) | The default for bootcamp work |

If your running case is a real client project, it runs at Tier 2 under that client's data rules; a reference case can run at Tier 1 or Tier 3. §3 walks you through the setup sequence — what to request, in what order, and how to verify each tool.

![The three data tiers for tools: Tier 1 Personal for training only and never client data, Tier 2 Client and Tier 3 Company (EPAM) for real project work](diagrams/tool-data-tiers.svg)

> **Client data is the rule with no exceptions.** Tier 1 personal tools are for training only — **never** put client or customer data into them. Real project work runs only on Tier 2 (client) or Tier 3 (EPAM: DIAL, CodeMie, ELITEA) infrastructure. Follow the current EPAM *and* client AI policies and use only the tools they authorise — both change, so check the live version and confirm with your Delivery Manager when in doubt. When you are unsure whether a tool may see a piece of content, use a non-confidential version of your running case.

### 1.7 — Baseline and cadence

**Take an honest baseline.** In the Practice step you record where your team sits today across the five dimensions of the AI Maturity Matrix, captured *before* the course changes how you think. Two rules: **score the team or project you work on, not yourself**, and **be honest, not aspirational**. You are not graded on your starting level; you are accountable for an honest reading. The full L1 / L2 / L3 diagnostic and scoring method live in Module 020 — §3 gives you a quick version so you can place yourself now and adjust there.

**Cadence.** Roughly **one kata per working day plus one longer practical session per week.** At that pace a role module's Wide path fits in a week and the program stays on its ~40h track.

---

## 2 — Materials and Links

### Internal Knowledge (EPAM)

📌 Required = you verify it in §3 before Module 020. 🔎 Optional = reference material; the course never blocks on it.

| # | Resource | Link | Type |
|---|----------|------|------|
| 1 | EPAM AI Run LEAP - consolidates EPAM's generative AI expertise, processes, tools, and methodologies  | [leap.epam.com](https://leap.epam.com/) | 📌 Required |
| 2 | EPAM AI Maturity Program Framework (the AI Maturity Matrix: L1/L2/L3 × 5 dimensions) | [framework](https://leap.epam.com/sp/ai-maturity-program/framework) | 📌 Required |
| 3 | EPAM DIAL — multi-model chat platform | [chat.lab.epam.com](https://chat.lab.epam.com/) | 📌 Required |
| 4 | EPAM CodeMie — coding-assistant platform | [codemie.lab.epam.com](https://codemie.lab.epam.com/) | 📌 Required |
| 5 | DIAL API Key — request via EPAM Support Portal (personal or project usage pattern); setup steps are on the DIAL knowledge-base page | [support.epam.com — "Request DIAL API Key"](https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c) · [kb.epam.com — Setting up access to DIAL's API](https://kb.epam.com/spaces/EPMPBI/pages/2577574158/DIAL#DIAL-SettingUpAccesstoDIAL'sAPI) | 📌 Required |
| 6 | CodeMie proxy + Claude Desktop — step-by-step CLI setup via EPAM SSO (no personal Claude license or API key needed), quick GitHub reference, and a recorded walkthrough | [kb.epam.com — How to setup Claude via CodeMie and use it](https://kb.epam.com/x/jdeypQ) · [github.com — Connect Claude Desktop via CodeMie Proxy](https://github.com/codemie-ai/codemie-code#connect-claude-desktop-via-codemie-proxy) · [videoportal.epam.com/video/M7kKp3L7](https://videoportal.epam.com/video/M7kKp3L7) 🔎 | 📌 Required |
| 7 | AI RUN — Gen AI Introduction for AMs/BDMs — useful for non-technical roles and those in EPAM service sales | [kb.epam.com — AMs/BDMs intro](https://kb.epam.com/spaces/EPMGPT/pages/2812808369/Curriculum+AI+RUN+Gen+AI+Introduction+for+AMs+BDMs) | 🔎 Optional |

### Reference cases

In most cases, take the scenario from your own production project — a real codebase, real constraints, and artefacts your team can use the day you finish. Fall back to a reference case only when that is blocked: an NDA or client AI policy restricts using project details, or you have no current project. Then pick ONE reference case and keep it across every module so artefacts compound.

| Case | Scenario | Best when your work is… |
|------|----------|--------------------------|
| **A — Meridian Retail** | An omnichannel commerce platform for a global retailer — unified identity, cart, and loyalty across 1,400 stores | Greenfield-heavy, customer-facing, design-rich. **Default if unsure** |
| **B — Kepler Insurance** | A cloud-to-cloud migration of 50 legacy insurance applications under tight compliance | Brownfield-heavy, internal-facing, governance- and risk-rich |
| **C — Nordstar Materials** | A Customer 360 data product on Databricks across 38 countries | **Data role only** — use it as your Data deep-dive, with Case A or B as the spine for your Wide work |

Full details: see **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`).

### On-page glossary

| Term | One-line meaning |
|------|------------------|
| Kata | A short timed exercise that ends in a saved artefact, not a closed chat. |
| Wide path | Cross-role literacy — read and hand off the artefacts every role produces. |
| Deep path | Specialist depth in one role — produce and defend its L3 artefacts. |
| Running case | The single scenario you keep across every module, up to the Assembly Line. |
| Carry-forward artefact | A named, formatted file a module produces and a later module consumes as input. |
| Harness | The scaffolding (context loop, tools, files, stopping rule) that turns a plain LLM into something that can act. |
| Agent | An LLM plus a harness, specialised to a job, with a written spec for context, tools, and good output. |
| Context | Everything an agent reads before it acts — the conversation, loaded files, rule files, and prior tool outputs. |
| Skill | A reusable, named instruction pack a harness loads on demand to handle a category of task. |

---

## 3 — Practice: the Onboarding Baseline

⏱ ~20 min — add 10–15 min if any tool is not yet set up.

> The foundation's single mandatory practice step: required for everyone, counted separately from the 15/30-minute kata caps. It is the one-time setup that makes every later kata possible.

**Goal.** Get your tooling working and produce your first carry-forward artefact — the Onboarding Baseline.

**Prerequisites.** Theory §1.1–§1.7 read; access to your approved AI tools obtained, or requested before you start.

### What to produce

An `onboarding.md` file with the sections below. This is your first run of the loop from §1.5: let the AI draft it, hand-edit the `.md`, then keep the edited file — not a pasted chat reply. Keep it as a local file for now.

1. **Identity.** Your name, your role, and the primary skill (one of the 10 roles) you will take Deep. "Role" is the job you do on your project today; "primary skill" is the one course track (out of 10) you choose for the Deep path. For most people it is the same thing — pick the track closest to your daily work: Business Analyst → Product Management / BA, Software Engineer → Engineering, QA / AQA → Quality, DevOps / SRE → Infrastructure & Operations, Delivery / Project Manager → Delivery & PM. If your job sits between two tracks — say, a Tech Lead between Engineering and Architecture — pick the one where you make most of your decisions.
2. **Maturity self-read.** An honest L1 / L2 / L3 reading on each of the five dimensions, scoring the team or project you work on — not yourself — with one sentence of evidence each. Use **Score where your team is today** below.
3. **What I expect.** One paragraph: what success looks like for you, in terms of how your work will be different — not in course terms.
4. **Tool setup.** Set up and verify your tools using the **Tool setup sequence** below. A "requested" tool is not a verified tool.
5. **Running case.** The scenario you carry through every module, scoped and passing the gut-check below.

![Onboarding Baseline anatomy: onboarding.md contains identity, maturity self-read, expectations, verified tool setup, and the running case that later modules consume](diagrams/onboarding-baseline-anatomy.svg)

### Score where your team is today

For each of the five dimensions, mark your team or project at L1, L2, or L3 and add one sentence of evidence. Score the team or project you work on, not yourself, and score where it is today — not where you want it to be. This is a quick reading; Module 020 has the full diagnostic, and the source data for some dimensions (AI Champions, Daily Active Use) lives in the LEAP framework linked in §2.

**The three levels:**

- **L1 — Foundation:** individuals use AI occasionally; no shared practices or metrics.
- **L2 — AI-assistant:** AI helps individuals day to day; the team shares a few tools and prompts, but delivery still happens the old way.
- **L3 — AI-native:** AI is part of how the team delivers — humans write and review specs, agents draft and execute under checkpoints, and adoption and outcomes are tracked.

**The five dimensions:**

| # | Dimension | What it measures |
|---|-----------|------------------|
| 1 | AI Capabilities | How widely and deeply the team uses AI in real delivery |
| 2 | Reusability | Whether AI work is captured as reusable assets (prompts, agents, templates) instead of one-offs |
| 3 | AI Champions | Whether named people drive AI adoption on the team |
| 4 | Performance Tracking | Whether the team measures AI's impact on delivery |
| 5 | DAU (Daily Active Use) | How many people actually use AI tools day to day |

A filled row looks like this: *Reusability — L2 — "Prompts are shared in a team channel, but nothing is versioned or has an owner."*

If you do not have evidence for a dimension yet (for example, no one tracks Daily Active Use), score it L1 and say so in the evidence column. That is itself an honest reading.

### Tool setup sequence

Work through these in order; verify each before moving on.

1. **Check what's approved.** Ask on your project which AI tools you are allowed to use. Request anything you don't already have through your engagement's catalog or the EPAM Support Portal. File requests early — some take a few days.
2. **Chat assistant (DIAL).** Sign in to EPAM DIAL. *Verify:* run one prompt and compare two models.
3. **IDE with a coding agent.** Set up your approved IDE and coding agent (e.g. VS Code + GitHub Copilot, or Cursor) and sign in. *Verify:* open a file and accept one AI completion.
4. **Claude via CodeMie.** Install the CodeMie CLI, configure your CodeMie SSO profile, and connect Claude Desktop through the CodeMie proxy — follow the KB guide [How to setup Claude via CodeMie and use it](https://kb.epam.com/x/jdeypQ) (SSO auth, no personal license needed) or the quick GitHub reference [Connect Claude Desktop via CodeMie Proxy](https://github.com/codemie-ai/codemie-code#connect-claude-desktop-via-codemie-proxy). *Verify:* send one message and confirm it routes through CodeMie.
5. **DIAL API key.** Request a DIAL API key through the EPAM Support Portal (personal or project usage pattern). *Verify:* call any DIAL-routed model with the key (one-line script or `curl`).

![Tool setup sequence: check approved project tools, verify DIAL chat, verify an IDE coding agent, route one Claude message through CodeMie, and make one DIAL API model call](diagrams/tool-setup-sequence.svg)

If you are not on an EPAM engagement, treat this as the shape of the sequence and substitute the equivalents from §1.6.

### Running-case selection

Pick one scenario and confirm it can carry the whole course. A workable running case has, at minimum:

- a clear value hypothesis (why it is worth building),
- something a user interacts with (even a minimal UI),
- a codebase, real or representative,
- some data behind it, and
- a real team context.

If your scenario is missing most of these, widen it or pick a reference case (A / B / C) instead — the summary table is in §2, the full write-ups are in **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). You do not need to map it to every role now — Module 020 onward revisits fit as you go. The reference cases are built for this course: each role module names the case its katas accept, and Case A or B works in all of them except the Data module, which runs on its own Case C. If you are not sure your own project will stretch across all 10 role modules, take Case A now — switching cases mid-course breaks your chain of artefacts.

> **If your Deep role is Data:** Case C (Customer 360 on Databricks) is data-centric and won't cover everything — a UI surface, for instance. Use Case A or B, or your own project, as the spine, and treat Case C as your Data deep-dive.

### Output template

Save this as `onboarding.md`. Fill in every section; do not delete any header.

```markdown
# Onboarding Baseline

**Date:** YYYY-MM-DD
**Name:** [Your name]
**Role:** [Your delivery role]
**Primary skill (Deep role):** [One of the 10 role tracks]

## Maturity Self-Read (project: [name — omit client-confidential details])

| # | Dimension | Level (L1 / L2 / L3) | Evidence (one sentence) |
|---|-----------|----------------------|-------------------------|
| 1 | AI Capabilities | | |
| 2 | Reusability | | |
| 3 | AI Champions | | |
| 4 | Performance Tracking | | |
| 5 | DAU (Daily Active Use) | | |

**Weakest dimension:** [Name + one sentence why]

## What I Expect From This Course

[One paragraph — how your work will be different, not in course terms.]

## Tool Setup

| # | Tool | Verified? (Y/N) |
|---|------|------------------|
| 1 | Chat assistant (DIAL): one prompt run | |
| 2 | IDE + coding agent: one AI completion accepted | |
| 3 | Claude via CodeMie: one message routed | |
| 4 | DIAL API key: one model call succeeded | |

## Running Case

**One-paragraph scope:** [Your scenario — one paragraph: value hypothesis, a user-facing surface, a codebase, data, and a team context.]

**Gut-check** — answer each question in one short line:

- Why build it? …
- Who uses it, and where? …
- Is there code? …
- Is there data? …
- Is there a team? …
- Anything missing? …
```

A filled gut-check looks like this:

- *Why build it?* Support agents will close claims 2× faster.
- *Who uses it, and where?* Support agents, in a web dashboard.
- *Is there code?* Yes — the team's `claims-api` repository.
- *Is there data?* Yes — five years of past claims.
- *Is there a team?* Yes — 6 developers and 1 QA.
- *Anything missing?* No design files yet. A gap, not a blocker.

**Done when:** your tools are set up and verified · you have a running case that passes the gut-check · `onboarding.md` is filled in and saved.

### Carry-Forward

- **Artefact name:** Onboarding Baseline (`onboarding.md`).
- **Formal consumers** (declared in this module's `carries_forward_to`):
  - **Module 020** — consumes the maturity self-read in its maturity-gap work.
  - **Module 1111** — runs one feature from the running case end to end through your assembled AI Factory.
- **Used as shared scenario** (not declared as a formal consumption):
  - **Every role module (100–1000)** — uses the running case as the scenario for its kata series. Some Wide katas instead use Reference Case A or B; your running case is always a valid substitute.
  - **The team bootcamp** — carries the maturity self-read forward as the honest "before" your team measures against.
- **Format:** Markdown (`.md`), kept as a local file.

---

## 4 — Assessment

⏱ ~5 min.

### Knowledge Check (3 questions)

1. What is the goal maturity level of this program, and what are the three parts of the self-study course, in order?
2. A role module's Theory has two parts and its Practice has three kata types. Name them, and say who does each and what the Final Kata produces.
3. What is a carry-forward artefact, and why does the course require one running case across all modules rather than a fresh example per module?

### Self-Reflection (2 prompts against the L3 standard)

1. Take one task you finished in the last week the old way — you in the editor, AI helping in a side chat at most. Map it onto this module's L3 delivery loop: a spec you write and review, agents that draft and execute under your checkpoints, the edited file as the source of truth instead of the chat. What concretely changes about how that task runs, and which single habit keeps you on the old way?
2. Your wide literacy only holds if you can read and judge what the role next to you produces. Name the one adjacent role whose Wide module you are most tempted to skip. What artefact passes between that role and yours, and what would you be unable to evaluate or hand off cleanly if you never built that literacy?
