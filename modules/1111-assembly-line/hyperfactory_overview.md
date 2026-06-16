# AI/Run Hyperfactory — Overview

> Background reading for the [Final Assembly Line](1111-assembly-line.md) capstone — the production framework your hand-wired factory is a scale model of.

⏱ ~7 minutes · optional · counted **outside** the 150-minute core capstone. With the optional factory evaluation,
the planned learner time is about 180 minutes when the environment already exists.

---

The capstone has you wire your role-agents into one factory by hand and run a single feature through it end to end. That hand-wired line is a scale model of a production framework EPAM ships under one name: the **AI/Run Hyperfactory**. This page is the map of the full-size version — its five pillars, where teams install ready-made factories instead of building them, and the vocabulary the whole ecosystem shares.

The Hyperfactory is tool-agnostic: it describes how an AI-native team delivers without binding the team to Claude Code, Cursor, or any single runtime. It answers five questions — how features ship, how security is woven in, where the factory runs, who does what, and how a team ramps up — one per pillar.

---

## The five pillars

AI-native delivery is organised as five interdependent domains. Each answers one question; together they describe a team that produces software *and* the reusable artefacts that compound across engagements — the **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) standard.

![The five Hyperfactory pillars: Factory Pipeline (the delivery line the capstone models) on top, with Security First, Agentic Environment, AI-Native People, and Team Jump-Start beneath it, each answering one question.](diagrams/hyperfactory-pillars.svg)

### 1 — Factory Pipeline

**How features are designed and shipped.** The pipeline is the delivery line itself: one feature travelling from Discovery to Delivery across Product, Dev, and QA, each role handing its output to the next. This is the pillar your capstone models — wire the subagents, run a feature, read the handoffs. The other four pillars exist to keep this line running.

### 2 — Security First

**How security is woven into every gate.** Security is profile-driven and native to the line — each gate carries its evidence by default, instead of a single review bolted on before release. It is the **secure-by-design** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#secure-by-design`) pattern from the Security module applied to the whole factory: requirements drive the spec, a check rides every stage, and a person gates the irreversible calls.

### 3 — Agentic Environment

**Where the factory runs.** The environment is the team's actual toolchain — runtimes, repos, agents. The Hyperfactory's posture is to assess what a team already runs, recommend an agent setup, and integrate into that stack rather than replace it. Every environment is assembled from the same six primitives (below).

### 4 — AI-Native People

**Who does what, and at which level.** Role profiles paired with an 8-competency matrix that scores each person's AI-native skill competency by competency — so a team can see where it stands and what to build next, role by role. It is the people side of the **AI Maturity Matrix** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-maturity-matrix`).

### 5 — Team Jump-Start

**How a team ramps up.** An 8-week trajectory from kickoff to a self-sustaining flow — a team running its own line without external scaffolding. The self-study bootcamp you are finishing is the individual version of this; the Jump-Start is the team version.

---

## The AI Factories Marketplace

A pillar describes the model; a **Factory** is a packaged, runnable instance of it. EPAM's AI Factories Marketplace is a catalogue of these packs — each one in production use on a real delivery team, installed from LEAP rather than built from scratch. The catalogue spans the whole SDLC and several role slices:

| Factory | Scope | Built for | What it does |
|---|---|---|---|
| **QE AI Blueprints Collection** | QA & Testing | Engineer, QA, DevOps | Tool-agnostic quality-engineering blueprints (the *what*) paired with per-platform guides (the *how*) for Claude Code, Cursor, and others — test plan, case, and script generation, plus coverage analysis. |
| **CodeMie – AI Native Delivery** | Entire SDLC | Engineer, Architect, QA, DevOps | An SDLC orchestrator for coding agents: requirements → spec → plan → TDD → code review → QA → branch-ready handoff. |
| **LEAP – Front-end Delivery** | Frontend | Engineer, QA | Ships frontend features end to end — draft requirements, prepare test cases, and implement Figma-to-code with built-in review. |
| **Talent Acquisition Desk (TAD)** | Entire SDLC | Engineer, Architect, DevOps | A CodeMie-as-Code bundle — assistants and workflows deployed declaratively from YAML. |
| **Security Guard-railed PDLC** | Security | Architect, Engineer, DevOps | A security guard-railed, configurable end-to-end product-delivery pipeline on Claude Code. |
| **AI SDLC Starter Kit** | Entire SDLC | Engineer, Architect, QA, Delivery | Architecture diagrams, onboarding docs, unit tests, and Playwright E2E generation for any new project or team. |
| **Web Development Team** | Web | Engineer, QA, Delivery | A fullstack web team — JS/TS frontend, Python backend, QA, and core roles. |
| **Web Testing Team** | QA & Testing | QA | A standalone agentic manual-QA team — onboard, author cases, run live via Playwright MCP, and report. |
| **iOS Development Team** | iOS | Engineer, DevOps, Delivery | An iOS team — Swift/SwiftUI development, QA, and core roles. |
| **AI-SDLC** | Entire SDLC | BA, Architect, Engineer | A private Claude Code plugin marketplace — BA → Arc → Scaffold → Eng — wired to Jira and Confluence via the Atlassian MCP. |
| **AICE AIR** | Discovery | Engineer, Architect, DevOps | Agents, skills, and templates for evidence-first discovery, modelling, and extraction. |
| **Test Automation Team** | Test Automation | QA, DevOps, Engineer | Turns test-management-system cases into merged, honest automated tests via an analyst → implementer → reviewer pipeline. |

More packs, plus a decision tree for choosing among them, are in flight.

---

## Factory primitives — the shared vocabulary

The Agentic Environment pillar assembles every factory from six primitives. They are the words the rest of the ecosystem — and your own [`factory-template/`](factory-template/) — is written in.

| Primitive | What it is | Where it's declared | Tool support |
|---|---|---|---|
| **Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#skill`) | A reusable playbook that teaches an agent one workflow — *review a PR*, *write a spec* — pulled in on demand, often via a slash command (`/tech-lead`). | `.claude/skills/` (Claude Code); adapted in `AGENTS.md` for Codex. | Claude Code, Gemini CLI |
| **Subagent** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#subagent`) | A focused worker dispatched to finish one well-defined task on its own while the main agent stays in charge. Your capstone's subagents are subagents. | `.claude/agents/` | Claude Code, Codex |
| **Hook** | An automatic trigger that fires a shell command at a lifecycle event (`PostToolUse`, session start) — it enforces formatting, linting, or bootstrap without relying on the agent to remember. | `settings.json` (Claude Code) | Claude Code; partial elsewhere |
| **Command** | A slash-command shortcut (`/spec`, `/tech-lead`) that loads a pre-written instruction, so you don't rephrase the same request each time. | `.claude/commands/` | Claude Code, Gemini CLI |
| **Context File / Guide** | A markdown knowledge file the agent reads before it touches code — domain knowledge, conventions, architectural decisions. Plain markdown, so it moves between tools unchanged. | `.ai-run/guides/` | Every runtime |
| **Rule** | The project-level file the agent reads first at session start — the factory's entry point, routing each task to the right agent or skill. Your capstone's orchestrator is a Rule. | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` | Every runtime |

Your capstone factory uses these directly: the orchestrator you wire is a **Rule** (`CLAUDE.md`,
`AGENTS.md`, or `.cursor/rules/ai-factory.mdc`), and each role-agent you adapt into
`subagent-slots/` becomes a subagent. In Claude Code, those subagents are copied into
`.claude/agents/` as **Subagents**. The optional ⭐ engine,
**sdlc-factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#sdlc-factory`), adds **Context Files** under `.ai-run/guides/` —
the guides you copy each role-agent's rules into.

![The six factory primitives that make up the shared vocabulary — Skill, Subagent, Hook, Command, Context File/Guide, and Rule — each with what it is and where it is declared.](diagrams/factory-primitives.svg)

---

## How this maps to your capstone

Your hand-wired factory is a ten-subagent scale model of pillar 1, the Factory Pipeline. You assemble
it from a rule file, visible subagent slots, runtime adapters, and a handoff map, then run one
feature down the line to find its seams. The Hyperfactory is what that model grows into: the other
four pillars wrap the pipeline in security, environment, people, and a ramp; the marketplace is
where a team installs a finished pipeline instead of wiring one; and the sdlc-factory engine in the
⭐ challenge is one such installable Factory.

Build the small one by hand first. The seams you find at its handoffs are the same ones the production framework spends five pillars closing.

---

> **Source.** Distilled from [EPAM's AI/Run Hyperfactory overview](https://codemie-preview.lab.epam.com/hyperfactory/) and the [AI Maturity Program framework](https://leap.epam.com/sp/ai-maturity-program/framework) on LEAP. The tools named here (Claude Code, Cursor, Codex, Gemini CLI) are examples of runtimes the framework supports, not requirements of it.
