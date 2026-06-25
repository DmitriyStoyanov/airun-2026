# AI/Run HyperFactory — Overview

> Background reading for Final Assembly Line (**1111:Assembly**, curriculum repo: `./modules/1111-assembly-line/1111-assembly-line.md`) — the production framework your hand-wired factory is a scale model of.

**Time:** ~7 minutes · optional background reading, counted **outside** the practical time. The Engineering Path itself runs ~240 minutes end to end, including the required Destination 2 marketplace reuse.

---

In this module you build a small factory by hand: ten role-agents, one feature, one run record.

That line is a scale model of EPAM's production framework, the **AI/Run HyperFactory**. This page shows the full-size version: five pillars, a marketplace of ready-made factories, and the shared vocabulary behind both.

The HyperFactory is tool-agnostic. It does not require Claude Code, Cursor, Codex, Gemini CLI, or one specific runtime. It answers five practical questions:

- How do features ship?
- How is security woven into the line?
- Where does the factory run?
- Who owns which decisions?
- How does a team ramp up?

---

## AI Factory, HyperFactory, and the flywheel

The HyperFactory is **not** a single AI factory. It is the productized portfolio that makes factories installable and reusable. Three terms sit at different scales:

- **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) — the delivery operating model: one work item flowing through every role end to end. This is the thing you build by hand in this module.
- **HyperFactory** — EPAM's productized, installable engine. Instead of building AI-delivery capability from scratch, a client receives a factory adapted to its technology stack: specifications and delivery blueprints, specialized agents and orchestrated workflows, governance and quality gates, delivery playbooks, and team onboarding. Adoption runs **Discovery** (scan the codebase, backlog, docs, tests) → **Foundation** (calibrate the factory and prove it on real tickets with human review) → **Delivery** (run requirements → plan → test-driven build → review → merge). Within AI/Run, it is the software-transformation pillar alongside AI Strategy & Transformation and Applied AI Solutions.
- **AI Factory Flywheel** — the broader system connecting client demand, reusable assets, delivery learning, talent, and commercial models so each engagement makes the next one faster.

So: you build one **AI Factory**; the **HyperFactory** is the catalogue you install one from; the **Flywheel** is how the whole thing compounds.

![Three nested scales — the AI Factory you build by hand sits inside the HyperFactory catalogue you install from, which sits inside the AI Factory Flywheel that compounds across engagements.](diagrams/factory-hyperfactory-flywheel.svg)

---

## The five pillars

AI-native delivery is organised as five interdependent domains. Together they describe a team producing software *and* producing reusable artefacts that compound across engagements — the **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) standard.

![The five HyperFactory pillars — Factory Pipeline highlighted as the pillar this module models, supported by Security First, Agentic Environment, AI-Native People, and Team Jump-Start, each labelled with the one question it answers.](diagrams/hyperfactory-five-pillars.svg)

### 1 — Factory Pipeline

**How features are designed and shipped.** The pipeline is the delivery line itself: one feature travelling from Discovery to Delivery across Product, Dev, and QA, each role handing its output to the next. This is the pillar your factory models — wire the subagents, run a feature, read the handoffs. The other four pillars exist to keep this line running.

### 2 — Security First

**How security is woven into every gate.** Security is profile-driven and native to the line — each gate carries its evidence by default, instead of a single review bolted on before release. It is the **secure-by-design** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#secure-by-design`) pattern from the Security module applied to the whole factory: requirements drive the spec, a check rides every stage, and a person gates the irreversible calls.

### 3 — Agentic Environment

**Where the factory runs.** The environment is the team's actual toolchain — runtimes, repos, agents. The HyperFactory's posture is to assess what a team already runs, recommend an agent setup, and integrate into that stack rather than replace it. Every environment is assembled from the same six primitives (below).

### 4 — AI-Native People

**Who does what, and at which level.** Role profiles are paired with an 8-competency matrix that scores each person's AI-native skill, competency by competency. A team can see where it stands and what to build next, role by role. It is the people side of the **AI Maturity Matrix** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-maturity-matrix`).

### 5 — Team Jump-Start

**How a team ramps up.** Jump-Start is an 8-week trajectory from kickoff to self-sustaining flow — a team running its own line without external scaffolding. The self-study course you are finishing is the individual version of this; Jump-Start is the team version.

---

## The AI Factories marketplace

A pillar describes the model; a **Factory** is a packaged, runnable instance of it. EPAM's [AI Assets Marketplace](https://leap.epam.com/ai-assets-marketplace?tab=factories) on LEAP is the catalogue — **17 factories** today, alongside 7 standalone agents and 107 skills.

The marketplace's own definition is the one this module teaches: a factory is *a curated collection of agents, skills, rules, and conventions packaged for a specific project archetype, spanning multiple roles and SDLC phases*. It **stitches the work of multiple agents into a cross-role, cross-phase workflow** — the way a BA agent's requirements feed a developer agent that implements, whose output feeds a QA agent that tests. That cross-role line is what you build by hand here; an Agent or a Skill on its own is one piece of it.

A sample of the catalogue:

| Factory | Scope | Built for | What it does |
|---|---|---|---|
| **CodeMie — AI Native Delivery** | Entire SDLC | Eng, Test, BA | Skill-first SDLC orchestrator for coding agents — requirements → spec → plan → TDD → code review → QA → branch-ready handoff, with deterministic guardrails before any model call and three modes — **Human-in-the-Loop (HITL)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`), autonomous, and lightweight. The recommended factory for Destination 2. |
| **QE AI Blueprints Collection** | QA & Testing | Test, Eng, Architect | Tool-agnostic quality-engineering blueprints (the *what*) paired with per-platform guides (the *how*) for Claude Code, Cursor, CodeMie, ELITEA, and Copilot — test plan, case, and script generation, plus coverage analysis. |
| **LEAP — Front-end Delivery** | Frontend | Eng, Test, BA, PM | Ships frontend features end to end — draft requirements, prepare test cases, implement Figma-to-code with built-in review, and apply AQA automation. |
| **AICE AIR — Discovery & Modernization** | Discovery | Architect, Eng, BA, DevOps | Provider-aware agents, skills, and templates for evidence-first discovery, modelling, extraction, and spec generation in modernization projects. |
| **Claude Code Security Guard-railed PDLC** | Security | Eng, Architect, DevOps, Test | A security guard-railed, configurable end-to-end product-delivery pipeline on Claude Code. |
| **AI SDLC Starter Kit** | Entire SDLC | Eng, Architect, Test, Delivery | Architecture diagrams, onboarding docs, unit tests, and Playwright E2E generation for any new project or team. |
| **Feature Development** | Cross-platform | Eng, BA, Delivery, Test | A cross-platform delivery team — pick any mix of developer roles (web JS/TS + Python, iOS Swift/SwiftUI); shared core roles auto-tune to the stack. |
| **Talent Acquisition Desk (TAD)** | Entire SDLC | DevOps, Eng, Architect | A CodeMie-as-Code bundle — assistants and workflows deployed declaratively from YAML. |
| **Test Automation Team** | Test Automation | Test, Eng, Delivery | Turns test-management-system cases into merged, honest automated tests via an analyst → implementer → reviewer pipeline. |
| **XD Intelligence Engine** | Design | Designer, PM, BA | A reusable AI design-intelligence engine for starting and governing design projects with a structured project "Brain". |

More packs, plus a decision tree for choosing among them, are in flight.

At **Destination 2** of this module you install and run one of these against your own work item — we recommend **CodeMie — AI Native Delivery** (the `sdlc-factory` engine). The marketplace runs both ways: if you build a factory worth reusing, you can publish it back so other teams install yours.

---

## Factory primitives — the shared vocabulary

The Agentic Environment pillar assembles every factory from six primitives. They are the words the rest of the ecosystem — and your own `factory-template/` — is written in.

| Primitive | What it is | Where it's declared | Tool support |
|---|---|---|---|
| **Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#skill`) | A reusable playbook that teaches an agent one workflow — *review a PR*, *write a spec* — pulled in on demand, often via a slash command (`/tech-lead`). | `.claude/skills/` (Claude Code); adapted in `AGENTS.md` for Codex. | Claude Code, Gemini CLI |
| **Subagent** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#subagent`) | A focused worker dispatched to finish one well-defined task on its own while the main agent stays in charge. Your factory's role-agents are subagents. | `.claude/agents/` | Claude Code, Codex |
| **Hook** | An automatic trigger that fires a shell command at a lifecycle event (`PostToolUse`, session start) — it enforces formatting, linting, or bootstrap without relying on the agent to remember. | `settings.json` (Claude Code) | Claude Code; partial elsewhere |
| **Command** | A slash-command shortcut (`/spec`, `/tech-lead`) that loads a pre-written instruction, so you don't rephrase the same request each time. | `.claude/commands/` | Claude Code, Gemini CLI |
| **Context File / Guide** | A markdown knowledge file the agent reads before it touches code — domain knowledge, conventions, architectural decisions. Plain markdown, so it moves between tools unchanged. | `.ai-run/guides/` | Every runtime |
| **Rule** | The project-level file the agent reads first at session start — the factory's entry point, routing each task to the right agent or skill. Your factory's orchestrator is a Rule. | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` | Every runtime |

Your factory uses these directly: the orchestrator you wire is a **Rule** (`CLAUDE.md`, `AGENTS.md`, or `.cursor/rules/ai-factory.mdc`), and each role-agent you adapt into `subagent-slots/` becomes a subagent. In Claude Code, those subagents are copied into `.claude/agents/` as **Subagents**. The optional `sdlc-factory` engine (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#sdlc-factory`) adds **Context Files** under `.ai-run/guides/` — the guides you copy each role-agent's rules into.

![The six factory primitives as a 2×3 grid — Skill, Subagent, Hook, Command, Context File / Guide, and Rule — each with what it is and where it is declared, with Subagent and Rule marked as the two the factory uses directly.](diagrams/factory-primitives.svg)

---

## How this maps to your factory

Your hand-wired factory is a ten-subagent scale model of pillar 1, the Factory Pipeline. You assemble it from a rule file, visible subagent slots, runtime adapters, and a handoff map, then run one feature down the line to find its seams.

The HyperFactory is what that model grows into: the other four pillars wrap the pipeline in security, environment, people, and ramp-up; the marketplace is where a team installs a finished pipeline instead of wiring one; and the `sdlc-factory` engine in Destination 2 is one such installable factory.

Build the small one by hand first. The seams you find at its handoffs are the same ones the production framework spends five pillars closing.

---

> **Source.** Distilled from [EPAM's AI/Run HyperFactory overview](https://codemie-preview.lab.epam.com/hyperfactory/) and the [AI Maturity Program framework](https://leap.epam.com/sp/ai-maturity-program/framework) on LEAP. The tools named here (Claude Code, Cursor, Codex, Gemini CLI) are examples of runtimes the framework supports, not requirements of it.
