# Block 3 — AI Maturity Matrix: 5 Dimensions, L1 → L2 → L3

⏱ 60 minutes (5 min video + 30 min LEAP pre-read + 25 min reading) | Learning Outcome: **W3**

---

## 📺 Watch before reading (5 min)

Before diving into the details — watch this official EPAM walkthrough of the AI Maturity Model. It covers L1, L2, and L3 with role-specific examples from real delivery teams.

> **EPAM AI Maturity Model — Official Video** https://videoportal.epam.com/video/2JwQzQla
> ~5 minutes | Internal EPAM resource

Come back here after watching. The sections below give you the structure and diagnostic tools to apply what you just saw.

---

## 🧭 Spend 30 minutes on LEAP before going further

The **EPAM AI Maturity Program** on LEAP is the living source of truth for the maturity framework used in this block — definitions, dimensions, level criteria, and team-level guidance. It is updated continuously as the program evolves.

Before you score your own project below, invest **~30 minutes** browsing the program landing page and the framework section. Treat LEAP as your primary reference — this block gives you the working model and the diagnostic, but the authoritative definitions live there.

> 📎 **EPAM AI Maturity Program (LEAP):** https://leap.epam.com/sp/ai-maturity-program
> 📎 **Framework section:** https://leap.epam.com/sp/ai-maturity-program/framework

---

## 3.1 Why a matrix, not a single score

Most maturity models give you one number. One number hides the real problem.

A team can have excellent AI tooling (high AI Capabilities) and zero shared prompts (low Reusability). A team can have a strong AI Champion and no metrics whatsoever. A single score averages these out and tells you nothing actionable.

The **AI Maturity Matrix** measures five dimensions independently. Each dimension has three levels. Your team's maturity profile is a pattern across all five — not a single number.

> 📎 EPAM AI Maturity Program Framework (internal): https://leap.epam.com/sp/ai-maturity-program/framework

---

## 3.2 The five dimensions

### Dimension 1 — AI Capabilities

*What is AI actually doing on your project?*

| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Assisted | AI used for individual tasks. Usage is inconsistent and not always efficient. This is the exploration stage — teams are learning what works. No big productivity gains expected yet, but it is an essential step. |
| 2 | L2 | Augmented | >50% of deliverables produced with AI assistance. AI is used not occasionally but for real production deliverables. Examples by role: BAs produce user stories, user guides, mapping files with AI. QAs create test cases and test scripts with AI. Developers write code, unit tests, and perform code reviews with AI. PMs prepare reports, dashboards, and meeting notes with AI. |
| 3 | L3 | Agentic | Teams create deliverables using novel AI capabilities beyond standard practices. Examples: multi-agent workflows, spec-driven development, experimental AI-driven automation frameworks. Agents handle sub-tasks autonomously. Human role shifts to oversight and validation. |

**Two things to notice:**

First — L1 is not a failure. It is a necessary stage. Every team passes through it. The risk is staying there too long.

Second — L2 does not mean every role uses AI for everything. Some roles (developers) may use AI for nearly everything. Others may use it less frequently. What matters is that overall, more than half of the team's work is substantially AI-assisted.

#### Token economy as an operational signal of AI Capabilities

The Capabilities level is not only *what* AI is doing — it is *how the bill is shaped*. As the capability matures, the shape of token spend changes. Use this as a verifier of the score above, not a separate score.

| | Level | Where the spend goes | Observable in repo / billing |
|---|-------|----------------------|------------------------------|
| 1 | L1 | Ad-hoc chats, full-price input on every turn, no caching, no model routing | Spiky bills with no attribution; tools default to the largest model; no `AGENTS.md` or `CLAUDE.md` |
| 2 | L2 | Some prompt reuse, automatic caching kicks in on long prompts, one default model team-wide | `copilot-instructions.md` or equivalent exists; monthly rollups per team; some shared prompts |
| 3 | L3 | Deliberate `cache_control` placement, model routing by task class, batch and background jobs for repeatable work, declared token budgets per workflow | `AGENTS.md` / `CLAUDE.md` / Skills under source control; cache hit rate measured; cost-per-PR or cost-per-artefact tracked |

**Why this is a sub-signal, not its own dimension:** a team can downgrade every prompt to a cheaper model and post low bills while specs, evaluators, and reusability stay at L1. Token economy is a *consequence* of mature AI Capabilities, not a replacement for them. If your team scores L3 on token-economy signals while scoring L1 on Reusability, you are optimizing the bill, not the practice.

---

### Dimension 2 — Reusability

*Does AI knowledge stay with one person, or does it belong to the team?*

| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Siloed | Prompts live in personal notes, browser history, or someone's head. Every developer uses a different assistant or random prompts. Not transferable. |
| 2 | L2 | Shared | Shareable artefacts exist: prompt libraries, rules files, instruction files. Onboarding materials explain which AI tools are used, how, when, and what prompts or agents are available per role. Every new team member can find and use these from day one. |
| 3 | L3 | Codified | All shareable artefacts — agents as code, prompt libraries, workflow files, rule sets, skill definitions — exist for all core roles, are stored in version control, and are integrated into project workflows. Example: cursor rule files stored and maintained as part of the codebase, so everyone works with the latest version and artefacts are continuously improved. |

This dimension is where most teams underestimate their gap. Having good prompts is not enough — they need to be in the repository, under version control, accessible to every role.

---

### Dimension 3 — AI Champions

*Who carries AI knowledge on the team — and is that sustainable?*

| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Sporadic | Enthusiasts exist but have no mandate. AI adoption depends on individual motivation. No structured support for the team. |
| 2 | L2 | Designated | At least one Champion per team with a formal role. At L2, one Champion who covers their own role and possibly one adjacent role is enough. Accountable for AI adoption, setup, and training. |
| 3 | L3 | Embedded | All core roles covered by at least one Champion. Core roles are defined by the PM — typically developers, QAs, and BAs on a standard project. Champions are connected through a network. The delivery manager organizes Champions and defines clear areas of responsibility. |

A Champion is more than someone who likes AI tools. A Champion is a hands-on senior practitioner who:

- Keeps up with AI trends and tools
- Understands the project context
- Helps the delivery manager identify good use cases
- Assists the team with setup and training
- Can create agents for other roles — the mechanics are the same, only the context differs

> From EPAM delivery experience: the Champion is the single most critical success factor in AI adoption. Without a Champion, a project cannot realistically move from L1 to L2.

**Important:** A Champion who has not made themselves partially redundant within 90 days is not functioning as a Champion. The goal is to make the team capable of AI delivery without depending on one person.

> 🎓 EPAM Learn: *Advisory service for AI Champion Candidates* — the official EPAM enablement track for AI Champions, covering role expectations, maturity assessment, and Champion network practices.
> https://learn.epam.com/catalog/detailsPage?id=58165d5d-1cb4-48df-bdb9-55a75bc27c2a

---

### Dimension 4 — Performance Tracking

*Can you answer "what are your AI productivity gains?" with real numbers?*

| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Partial | Anecdotal. "It feels faster." No metrics defined or tracked. |
| 2 | L2 | Tracked | Productivity metrics defined and measured from system sources — not surveys. Examples: throughput, flow time (cycle time or lead time), quality. Alternatively: DORA metrics (deployment frequency, MTTR, throughput, defect containment). AI adoption metrics also tracked: daily active users for AI tools. |
| 3 | L3 | Governed | Same metrics as L2, but as teams adopt more advanced tools they gain access to richer telemetry and deeper analytics. AI cost tracking in place. Regular reviews. ROI reported at delivery level. |

Metrics must be grounded in system data — Jira, Git, CI/CD telemetry. Never anecdotes, never self-reported surveys.

---

### Dimension 5 — DAU (Daily Active Usage)

*How many people on the team actually use AI tools every working day?*

| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Low | Occasional usage. Some team members never open an AI tool. |
| 2 | L2 | Majority | >70% of team members use AI tools daily — as part of their normal daily workflow, not occasionally or experimentally. |
| 3 | L3 | Prevalent | >80% daily usage across all roles. |

DAU is the simplest signal of adoption health. If your team has Copilot, Cursor, Claude, or Claude Code licenses but DAU is below 50% — something is blocking adoption. It is usually one of the anti-patterns you will see in Block 5.

![The AI Maturity Matrix: five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, DAU) each scored at L1, L2, or L3 with a label and short descriptor per cell](diagrams/ai-maturity-matrix.svg)

---

## 3.3 How levels are scored

Each dimension is scored 1, 2, or 3. The average across all five dimensions gives your level:

| | Score | Level | Label |
|---|-------|-------|-------|
| 1 | 1.0 – 1.9 | L1 | At Risk |
| 2 | 2.0 – 2.9 | L2 | Baseline |
| 3 | 3.0 | L3 | Frontier |

Assessment is **required** at L2 and L3. At L1, it is not required — but the score still matters for tracking progress.

**L0 — No AI Usage** exists as a reference point: teams not using AI at all. In 2025–2026, this is not a neutral position. It is an active risk to delivery competitiveness.

> Real data from EPAM Insurance BU:
> - Q3 baseline: 56 projects at L0, 23 at L1, very few at L2, 0 at L3
> - Q4: L0 reduced to 31, L1 grew to 43, L3: one team (Travelers — Kubernetes migration)
> - Q1 2026 target: L0 down to 10, L2 at 35, L3 at 4
> - Timeline to move one level: 3–4 months of focused work with delivery teams

---

## 3.4 Reading your maturity profile

A score of 2.3 tells you very little. A profile tells you everything.

**Example A — Uneven profile (common):**

| # | Dimension | Score |
|---|-----------|-------|
| 1 | AI Capabilities | 2 |
| 2 | Reusability | 1 |
| 3 | AI Champions | 2 |
| 4 | Performance Tracking | 1 |
| 5 | DAU | 2 |
| 6 | **Average** | **1.6 → L1** |

This team uses AI regularly (Capabilities: 2, DAU: 2) and has a Champion. But prompts are siloed and there are no metrics. The average pulls them to L1. The fix is targeted: build a shared prompt library and define two tracking metrics. Not a new tool.

**Example B — Fragile L2:**

| # | Dimension | Score |
|---|-----------|-------|
| 1 | AI Capabilities | 3 |
| 2 | Reusability | 2 |
| 3 | AI Champions | 1 |
| 4 | Performance Tracking | 1 |
| 5 | DAU | 3 |
| 6 | **Average** | **2.0 → L2** |

This team scores L2 on average. But AI Champions is at 1 — one enthusiast, no mandate. Performance Tracking is at 1 — no metrics. When that enthusiast leaves, this team drops to L1 within a sprint. This is a fragile L2, not a stable one.

The matrix forces you to look at the pattern, not only the average.

---

## 3.5 How this maturity model could be executed at large org scale

The 5 dimensions above are your **diagnostic tool for a team**. At the organization level, EPAM rolls out the L1 → L2 → L3 movement through a structured program with differentiated tracks — different starting points, different team profiles, different goals.

![Enterprise-Wide AI SDLC/PDLC Scaling](assets/enterprise-ai-pdlc-scaling-matrix.png)
*Source: EPAM AI Run Framework*

In parallel, enterprise-wide capabilities mature alongside the tracks: from licenses and initial governance (L0 → L1), through a Living Library of shared artefacts and a Champion Network (L1 → L2), to a standardized enterprise library of prompts, agents, workflows, and MCP servers — and a Federated AI Agent Marketplace at L3.

**Why this matters for you:** the 5-dimension diagnostic tells you **where your team is**. Knowing **which track applies** tells you what the realistic next step looks like — and which enterprise capabilities you can lean on instead of building from scratch.

---

## 🤖 Useful: AI Maturity Advisor as CodeMie Agent

Once you have scored your team, an assistant can translate that score into project-specific improvement steps — what to set up, which artefacts to start with, which Champions to recruit, and how to plan a systematic path toward higher maturity.

> 📎 **AI Maturity Advisor** (EPAM AI/Run, on CodeMie) — analyzes AI maturity survey responses and recommends actionable improvement steps and strategies for advancing to higher levels.
> https://codemie.lab.epam.com/#/assistants/feefc3a2-afdb-43fe-b338-1455dedf1f67

**How to use it** (no extra prompt needed — paste and send):

1. Paste your **project code** (e.g., `ADI-PAPS`, `SAP-WEB`). ⚠️ This does **not** work for internal projects.
2. Or paste your **AI Maturity Survey answers** (from DC or Radar).

Treat it as a working tool, not a one-off. Re-run the same prompt every sprint or two — "here is our updated profile, here are our gaps, what is the next 30-day move" — as the team progresses.

---

## 📌 Recap & next

**What you covered in Block 3:** the AI Maturity Matrix — five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, DAU), three levels each, and how to read your team as a profile rather than a single number; the token-economy sub-signal that verifies your Capabilities score; and the program-level rollout context (enterprise tracks, Living Library, Federated AI Agent Marketplace).

**Next — Block 4:** how individual, team, and organizational AI gains compound (or fail to), and why the team is the primary unit of measurement on the way from L1 to L3.

---

## 🔍 Check your thinking — Block 3

Return to the three questions you answered before Block 0. Now score your current project:

1. Score each of the 5 dimensions (1, 2, or 3). Calculate your average. What level are you at?
2. Which single dimension, if improved by one level, would have the biggest impact on your team's delivery?
3. Is your current L2 stable or fragile? What would happen to your team's AI adoption if your most active AI user left tomorrow?

You will use this self-assessment in **Kata 3: Maturity Gap Analysis**.
