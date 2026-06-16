---
type: assembly-module
module_id: 1111
title: Final Assembly Line
created: 2026-05-29
last_reviewed: 2026-06-08
status: review
prerequisites: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
consumes_from: [010, 020, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
carries_forward_to: []
total_minutes: 150
tags: [assembly-line, ai-factory, capstone, role-agents, seams]
---

# Final Assembly Line

> *From the EPAM AI Run program team:*
>
> *This is the integration capstone of the AI Run 2026 bootcamp. You arrive with a role-agent spec from each role module you completed. You wire them into one factory, run a single feature from your running case through the whole line end to end, and write a short run record for the team bootcamp. The honest run that exposes where the line breaks is worth more than a clean demo that proves nothing.*

> **Total time:** ~150 minutes core (15 min Theory + 125 min Practical + 10 min Assessment) + optional 30 min Lane 2 evaluation
>
> **Audience:** Everyone who completed the role modules. No role split. This is the capstone.

**How to use this section.** Read the short Theory, then complete the Build-and-Launch practical. You arrive with the **role-agent specs you produced as each role module's Final Kata** — a **Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#skill`) or **sub-agent** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#subagent`) per role, grounded to your **running case** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`). You wire them into a factory contract, drop in one feature, and run the line end to end. No additional orchestration framework is required. You may run the line in Claude Code, Cursor, Codex, or manually in an approved chat. The starter repo is the orchestration contract. It ships with this module at [`factory-template/`](factory-template/); its 5-step launch guide is [`factory-template/START-HERE.md`](factory-template/START-HERE.md), with a non-developer path in [`factory-template/QUICKSTART.md`](factory-template/QUICKSTART.md).

Module 020 and Module 030 are conceptual prerequisites for the AI Factory vocabulary and EPAM factory-network framing. The validated carry-forward graph remains the role-agent spec chain from Modules 100-1000.

The learner journey has three lanes:

1. **Lane 0 — Golden Reference Run.** Before you build, inspect the complete worked reference run at [`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/). It shows all ten subagents — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Management/Delivery — and the evidence pack a reviewer should see.
2. **Lane 1 — Hand-Wired Factory Run.** Build your local factory from your own specs. Use [`factory-template/SUBAGENT_ADAPTER.md`](factory-template/SUBAGENT_ADAPTER.md) to adapt a Skill, sub-agent, or plain prompt into the subagent contract. If you are missing a role spec, copy the matching fallback from [`factory-template/fallback-specs/`](factory-template/fallback-specs/) so all ten subagent slots exist. Run one feature, one pass per subagent, no background swarm, no parallel agent army, no enterprise transformation.
3. **Lane 2 — Existing Factory Evaluation (optional).** After Lane 1, evaluate an existing EPAM factory implementation such as **sdlc-factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#sdlc-factory`). Do not migrate the course into it. Map the implementation, adapt one subagent, compare against the hand-wired run, name risks, and recommend adopt / pilot / defer.

![Timeline of the three learner lanes: Lane 0 inspect the golden reference run, Lane 1 build and run the hand-wired factory (the required core), and the optional Lane 2 evaluate an existing EPAM factory.](diagrams/three-lanes.svg)

**Three ways to run a factory.** Lanes 1 and 2 give you three concrete run paths — the first two are the same custom factory in [`factory-template/`](factory-template/); the third is a ready-made EPAM product you evaluate:

1. **Custom factory, by hand (Lane 1).** Wire your role-agent specs into the ten subagent slots and drive the feature subagent by subagent yourself, with full control over every handoff. This is the required capstone — the Practical below walks it.
2. **Custom factory, by command (Lane 1).** The same factory, launched with two slash commands instead of by hand: `/setup` wires and preflights the subagents, `/run-factory` drives the feature down the line and drafts the run pack. Pick the path that fits you — [`START-HERE.md`](factory-template/START-HERE.md) (5 steps), [`QUICKSTART.md`](factory-template/QUICKSTART.md) (non-developer), or [`MANUAL_RUN_PROMPTS.md`](factory-template/MANUAL_RUN_PROMPTS.md) (paste-by-hand in any chat).
3. **SDLC Factory, an EPAM-built alternative (Lane 2).** **sdlc-factory** is one of the ready-made factories EPAM builds and runs on real delivery teams, published on its AI Factories Marketplace — background in the [Hyperfactory overview](hyperfactory_overview.md), source in the [CodeMie public-skills repository](https://gitbud.epam.com/epm-cdme/codemie-public-skills.git). Instead of wiring subagents, you install it as a plugin and drive it with its own skills — `/plugin install sdlc-factory@sdlc-factory`, then `Use the sdlc-start skill for "<your feature>"` ([install steps](sdlc-factory/INSTALL.md)). It stays optional here: you evaluate it against your hand-wired run and recommend adopt / pilot / defer, not run it as the main path.

---

## Learning outcomes

**Theory (~15 min)**

- **O1.** Name the seven visible parts of a System of Agency and point to the file or section that represents each one in the starter repo.
- **O2.** Define a seam and the five marks (clean / under-supply / over-supply / missing / routing), and explain why an honest run that stalls is worth more than a clean demo.
- **O3.** Define a human gate and identify, for your role, one decision the line must pause for rather than decide on its own.

**Practical (~125 min)**

- **S1.** Inspect the complete Lane 0 reference run and identify the expected evidence pack before building your own run.
- **S2.** Wire ten subagent slots into a hand-wired factory using your own specs or fallback specs, with a subagent registry and handoff map.
- **S3.** Run one running-case feature through the line end to end, saving the transcript, subagent outputs, seam ledger, human gates, eval report, cost log, risk note, and final recommendation.
- **S4.** Optionally evaluate one existing EPAM factory implementation by adapting one subagent and writing a comparison note, not by migrating the course into it.

---

## Theory — The line and the seams

⏱ ~15 minutes

> EPAM frames an **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) as the delivery line, not the toolbox: the value shows up when one feature flows through every role end to end, not when a single role's agent runs well on its own.

### 1 — The line is the product

You finished the role modules with a set of role-agents — one per role, each built as that module's Final Kata: a runnable Skill or sub-agent, grounded to your running case. Each one works on its own. The consulting agent writes a sharp opportunity brief. The architecture agent picks a clean structure. The QA agent designs a real test plan.

None of them is a delivery system.

A delivery system is what you get when one feature travels through all of them in order — consulting hands a brief to product, product hands a spec to design, design hands a flow to architecture, on down to delivery. That chain is the line. The line is what a team ships with, and the line is what this capstone produces: you wire your role-agents into one factory, drop in a single feature, and run the whole SDLC end to end.

This is the shift the rest of the course has been building toward. Ten faster specialists do not move team velocity — a running line does.

![The ten factory subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — chained left to right, each arrow a handoff seam.](diagrams/assembly-line-subagents.svg)

### 2 — A System of Agency has seven visible parts

A working line needs more than role prompts. In this module, a **System of Agency** means the layer
that turns role-specific agent specs into a governed delivery workflow.

| # | Part | What you can inspect in this module |
|---|------|-------------------------------------|
| 1 | Subagent registry | `subagent-registry.yaml` and `.claude/agents/*.md` name the ten subagents |
| 2 | Handoff graph | `handoff-map.yaml` and `CLAUDE.md` define order and read/write files |
| 3 | Context substrate | `feature.md`, subagent specs, safe project notes, and saved upstream artefacts |
| 4 | Run protocol | `CLAUDE.md` says how to start, route, stop, and record a run |
| 5 | Human gates | `human-gates.md` records decisions the line must not make alone |
| 6 | Verification layer | `eval-report.md`, tests, critiques, policy checks, and seam review |
| 7 | Telemetry / run record | `transcript.md`, `cost-log.md`, `run-record.md`, and subagent outputs |

The handoff files are the learning object. You are not building an autonomous delivery robot; you
are making the work inspectable enough that a team can see which subagent, handoff, or human gate
needs hardening next.

![Hub-and-spoke of the System of Agency: a central hub surrounded by its seven visible parts — subagent registry, handoff graph, context substrate, run protocol, human gates, verification layer, and telemetry/run record — each labelled with the file you can inspect.](diagrams/system-of-agency-parts.svg)

### 3 — Seams and the honest run

When a line breaks, it rarely breaks inside a subagent. The consulting agent does not suddenly forget how to write a brief. It breaks at the **seam** — the handoff where one subagent's output becomes the next subagent's input.

A seam is a file moving between two subagents. The spec the product agent wrote lands on the design agent's desk with no acceptance criteria. The architecture agent invents an NFR budget nobody set, because the spec never carried one. The QA agent tests behaviour the design never described. Every one of those is a seam break, and every one is invisible if you read the subagents one at a time. You see it only by following the artefact from subagent to subagent and asking: *did the next subagent get what it needed, or did it improvise?*

This is why the run you do not stage is the one worth doing. A clean demo — where you quietly hand each subagent the context the previous one should have carried — proves nothing and hides every seam. A run that stalls because the design agent cannot start without the acceptance criteria the spec never carried tells you exactly which handoff your team hardens first. The honest run is the deliverable. A stall is a finding, not a failure.

![Before-and-after contrast of a staged demo versus an honest run: the staged demo hand-feeds context and reports every seam clean, while the honest run uses saved artefacts only, stalls on missing context, and names the handoff to harden first.](diagrams/honest-vs-staged-run.svg)

You mark each seam as you read it — **clean**, **under-supply** (the upstream file missed something the downstream needed), **over-supply** (it dumped more than the downstream could use), **missing** (no subagent owns the handoff), or **routing** (the work went to the wrong subagent).

![The five seam marks used to grade each handoff — clean (good) versus the four break types under-supply, over-supply, missing, and routing — each with its one-line meaning.](diagrams/seam-marks.svg)

### 4 — Human gates

An AI-native line is not an autonomous one. Some decisions stay with a person, and the line should stop and wait for them.

A **human gate** is a point where the line pauses and you decide — cut this from scope, accept this risk, clarify this ambiguous requirement before the spec hardens around a guess. Each role module named the decisions its role does not hand to the agent; the line inherits all of them. When you run your factory, watch for the moments the line rolled past a decision that should have been yours. A gate that should have fired and did not is as much a finding as a broken seam.

AI does not decide everything. The line carries the work and surfaces the decision; you make the call, and you notice when the line forgot to ask.

![Split showing what the line does versus what the human decides at the gates: the line carries work and surfaces decisions, while the human cuts scope, accepts risk, and clarifies ambiguity; a gate that should fire but doesn't is itself a finding.](diagrams/human-gates-split.svg)

**📌 Recap.**

- **The line is the product** — ten role-agents become a delivery system only when one feature runs through all of them end to end.
- **The system has seven inspectable parts** — registry, graph, context, protocol, gates, verification, telemetry.
- **Seams break first** — the value of a run is the handoffs it exposes, not the artefacts it produces; the honest run beats the clean demo.
- **Human gates stay yours** — name where the line should have paused for a decision and didn't.

![Recap card for the Theory: the mental model that an AI Factory is the delivery line, not the toolbox, with the four key takeaways — the line is the product, seven inspectable parts, seams break first, and human gates stay yours.](diagrams/assembly-line-recap.svg)

---

## Practical — Build and launch your factory

⏱ 125 minutes core + optional Lane 2: 30 minutes if environment is already available; 60-90 minutes if installing for the first time, outside core.

> The capstone build, mandatory for everyone. You inspect a complete reference run, wire your own hand-run factory, drop in a single feature, and run the whole SDLC line end to end. No additional orchestration framework is required; the starter repo is the contract. The run that exposes where the line breaks is the deliverable.

### Goal

Inspect the Lane 0 reference, wire ten subagent slots into a hand-wired factory, run one feature from your running case, and commit a Factory Run Pack the team bootcamp can review.

### Prerequisites

The Theory read. Module 020 and Module 030 vocabulary in mind. Every role-agent file you produced (your Deep one plus the Wide ones from completed modules) accessible. A sandbox repo where you can commit. Your running case in hand, and one small-to-medium feature picked. Fallback specs are provided for roles you did not complete, so the required run still has all ten subagent slots.

### Tools

| # | Capability | EPAM option | Note |
|---|------------|-------------|------|
| 1 | Sandbox repo | Org-visible repo from Module 010 | Factory state commits here |
| 2 | Agent runtime | **Claude Code**, **Cursor**, **Codex CLI**, or approved chat | Claude Code ships `/setup` + `/run-factory` and auto-dispatches `.claude/agents/*.md`; Codex uses `AGENTS.md`; Cursor uses `.cursor/rules/ai-factory.mdc`; approved chat uses `MANUAL_RUN_PROMPTS.md` |
| 3 | Chat assistant | **EPAM DIAL** (chat.lab.epam.com) | Helps draft the orchestrator and the run record |
| 4 | Version control | Git on org hosting (e.g. **EPAM GitBud**) | Factory state commits here |

> ⚠️ Keep client-confidential material out of every spec, prompt, and run artefact. Use a representative case if the real one carries restricted data.

### Run bounds and cost guardrails

The required capstone is a **bounded hand-wired run**, not an autonomous multi-agent benchmark. Keep the first pass cheap and inspectable:

- Run **one feature** through the line.
- Run **one pass per subagent**. If the subagent under-supplies or asks for context it should have received, record the seam instead of rerunning until it looks clean.
- Use the default or cheaper model your approved runtime provides. Reserve premium reasoning models for one named human-reviewed decision, not the whole line.
- Do not run background agent teams, parallel autonomous workers, recursive subagent calls, or enterprise-transformation planning in the required path. Those belong outside the core run.
- In Claude Code, check session spend with `/cost`, switch models with `/model`, start unrelated work with `/clear`, and compact long sessions with `/compact`. In runtimes without those commands, use the equivalent account usage screen and start a fresh session between unrelated runs.
- Stop and write a finding when a subagent slot is invalid, asks for missing context the saved upstream artefacts should have carried, tries to make a human-owned decision, tries a live write, asks for secrets, or loops without producing its named file.

The target is a small piece of evidence a cohort lead can review, not a polished demo. If the run costs more than your local training budget or becomes hard to explain, switch to the manual path in [`factory-template/QUICKSTART.md`](factory-template/QUICKSTART.md): run each subagent one at a time, paste the upstream file, save the output, and keep the same seam marks.

### What to produce

A version-controlled **Factory Run Pack** in your sandbox repo:

- `factory-passport.md`
- `subagent-registry.yaml`
- `handoff-map.yaml`
- `feature.md`
- `runs/<feature-slug>/transcript.md`
- subagent output files directly under `runs/<feature-slug>/`
- `runs/<feature-slug>/seam-ledger.md`
- `runs/<feature-slug>/human-gates.md`
- `runs/<feature-slug>/eval-report.md`
- `runs/<feature-slug>/cost-log.md`
- `runs/<feature-slug>/risk-note.md`
- `runs/<feature-slug>/final-recommendation.md`
- Optional Lane 2: `runs/<feature-slug>/sdlc-factory-adaptation-note.md`

### Steps

#### Lane 0 — Inspect the Golden Reference Run (~15 min)

Open [`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/) before you wire your own run. Read `README.md`, `transcript.md`, `run-record.md`, and the subagent outputs in this order:

`100 → 200 → 300 → 400 → 500 → 700 → 800 → 900 → 600 → 1000`.

Then scan `seam-ledger.md`, `human-gates.md`, `eval-report.md`, `cost-log.md`, `risk-note.md`, and `final-recommendation.md`. Your own run does not copy the domain; it copies the evidence shape.

#### Step 1 — Wire the line (~20 min)

Copy the starter repo at [`factory-template/`](factory-template/) into your sandbox repo and follow its 5-step launch guide, [`factory-template/START-HERE.md`](factory-template/START-HERE.md) (non-developer path: [`factory-template/QUICKSTART.md`](factory-template/QUICKSTART.md)). For each role you completed, adapt the matching wrapper under [`subagent-slots/`](factory-template/subagent-slots/) with [`SUBAGENT_ADAPTER.md`](factory-template/SUBAGENT_ADAPTER.md), grounded to your running case.

In Claude Code, run [`/setup`](factory-template/.claude/commands/setup.md): it copies each filled slot into `.claude/agents/`, drops the matching `fallback-specs/` spec into any slot you left empty, and runs [`PREFLIGHT.md`](factory-template/PREFLIGHT.md). Outside Claude Code, do the same by hand. Do not delete subagent slots — the required run uses all ten, and each records its source as `own`, `own+overlay`, `fallback`, or `fallback-after-gap`.

#### Step 2 — Add the task (~10 min)

Pick the running-case feature with the richest carry-forward chain — the one that touches the most subagents — and fill in [`feature.md`](factory-template/feature.md):

```markdown
# Feature for the factory run

[Two or three sentences: what it is and who it's for.]

## Acceptance criteria
- [bullet]
- [bullet]
```

One feature, small-to-medium. The point is to watch it travel the whole line, not to ship a large feature.

#### Step 3 — Run the line end to end (~30 min)

In Claude Code, run [`/run-factory`](factory-template/.claude/commands/run-factory.md): it drives `feature.md` through all ten subagents in low-cost mode — one pass per subagent, default model, no background teams — each subagent writing its output file for the next to read, with the running log in `runs/<feature-slug>/transcript.md`. Outside Claude Code, drive the same line by hand with [`factory-template/MANUAL_RUN_PROMPTS.md`](factory-template/MANUAL_RUN_PROMPTS.md): invoke each subagent in turn, paste the upstream file, save its output, move to the next.

Do not steer the line past its own seams. When a subagent asks for context it should have received, **record what it needed and which upstream subagent should have carried it**. Do not answer with new facts. Continue only if the subagent can produce the named output from saved artefacts plus a labelled training assumption. When the line reaches an invalid subagent slot or a human gate, stop the automated pass and move to seam reading and the run record. The stall is the finding.

> **Need a model answer shape?** Re-open [`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/). It is intentionally small, but it contains all ten subagent outputs and the evidence pack.

#### Step 4 — Read the seams (~25 min)

Walk the transcript and subagent outputs in subagent order. For each handoff, mark how it went and name the file:

| Mark | Means |
|------|-------|
| clean | the downstream subagent got exactly what it needed |
| under-supply | the upstream file missed something the downstream needed |
| over-supply | it dumped more than the downstream could use |
| missing | no subagent owned the handoff |
| routing | the work went to the wrong subagent |

Distil **at least 3** into your **seam findings**. Each one is concrete (names the two subagents and the file), honest (a stall is more valuable than a hand-fed pass), and actionable in the bootcamp. Then record **at least 2 human-gate observations** — places where the line paused correctly, should have paused but continued, or continued only with a labelled training assumption.

#### Step 5 — Write the run pack and hand it off (~25 min)

When the run stops or completes, fill the evidence pack from the templates in [`factory-template/runs/`](factory-template/runs/) — seam ledger, human gates, eval, cost, risk, recommendation, and the run record at [`run-record.template.md`](factory-template/runs/run-record.template.md). In Claude Code, `/run-factory` drafts these from the run; read the transcript and confirm and sharpen anything left generic — at least 3 seam findings, at least 2 human-gate observations. Write the handoff statement, then commit the whole repo to the org-visible repo root.

#### Lane 2 — Existing Factory Evaluation (optional)

After Lane 1, evaluate one existing EPAM factory implementation. Use the optional guide at [`star-challenge-run-on-sdlc-factory.md`](star-challenge-run-on-sdlc-factory.md). Budget 30 minutes if environment is already available; 60-90 minutes if installing for the first time, outside core. The deliverable is not a migration. Produce `sdlc-factory-adaptation-note.md` with:

- a mapping against the seven System of Agency parts;
- one subagent adaptation;
- a comparison with your hand-wired run;
- risks and constraints for customer repositories;
- a recommendation: adopt, pilot, or defer.

### Failure modes that hit this build

- **The run is staged as a demo and every handoff reports "clean."** The findings become a marketing document. Re-read the transcript asking *"where did a subagent improvise something the upstream file should have carried?"* and the weak handoffs surface fast.
- **You hand-feed missing context to keep the line green.** That hides the under-supply finding the bootcamp needed. Let the line stall, record the gap, and continue only when the next subagent can run from the saved artefacts.
- **A raw placeholder is treated as a real subagent.** That hides a registry failure. Use your own spec or the provided fallback spec; record which one you used.
- **Findings are generic** (*"better cross-role communication"*). Force each one to name the two subagents and the file the break occurred on.

### Review criteria

All items must be ✅.

| # | Criterion | ✅ / ❌ |
|---|-----------|--------|
| 1 | All 10 subagent slots present | |
| 2 | Subagent registry valid | `subagent-registry.yaml` names the ten subagent slots |
| 3 | Handoff map explicit | `handoff-map.yaml` / `CLAUDE.md` make the handoff map explicit |
| 4 | Feature scoped | |
| 5 | Subagent outputs produced or documented stop | |
| 6 | At least 3 seam findings | |
| 7 | At least 2 human gates | |
| 8 | Eval report complete | |
| 9 | Cost log complete | |
| 10 | Risk note complete | |
| 11 | Final recommendation complete | |
| 12 | Lane 2 comparison complete or n/a | |

**Result states.**

- `complete-pass`: all 10 subagent outputs exist and evidence items 1-11 pass.
- `documented-stall-pass`: at least 6 subagent outputs exist, stopped at a documented `hard-stop` or a subagent contract that looked valid before the run but proved too narrow, and the run record explains why continuing would be unsafe or fake.
- `incomplete-fail`: fewer than 6 outputs, missing run record, or undocumented stop.

A raw shipped placeholder found during preflight is not a documented stall. Replace it with your
own spec, an `own+overlay` subagent, or the matching fallback before the first subagent call.

**Human gate statuses:** `training-open`, `hard-stop`, `missed`, `paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

**Pass threshold:** Items 1-11 are required for the core capstone. Item 12 may be `n/a` only when Lane 2 was not attempted.

### Carry-Forward

- **Artefact:** the Factory Run Pack — passport, subagent registry, handoff map, feature, transcript, subagent outputs, seam ledger, human gates, eval report, cost log, risk note, final recommendation, and run record.
- **Consumer:** the **team bootcamp** that follows the self-study. Its first session clones the factory, runs a different feature through the line, and decides which seam to harden first.
- **Format:** a version-controlled directory at the root of the sandbox repo.

---

## Assessment

⏱ ~10 minutes

### Knowledge check (3 retrieval questions)

1. *(O1)* Name the seven visible parts of a System of Agency and point to one file in the starter repo for each part.
2. *(O2)* Name the five seam marks. Pick one handoff in your line and describe what an under-supply break at it would look like, citing the file the upstream subagent should have carried.
3. *(O3)* Give one human gate in your line — where it should fire, and the decision a person makes there rather than the agent.

### Self-reflection (3 prompts)

1. Which handoff in your line broke first, and were you surprised by where it broke? What would the upstream subagent have to carry to close it?
2. What is the one seam your bootcamp team hardens first, and why this one over the others?
3. If you attempt Lane 2, what did the existing factory implementation make safer than the hand-wired run, and what still needs human ownership?

---

## Materials & links

**Legend:** 📌 **Required** — referenced directly in the module · 🔎 **Go deeper** — optional.

### Internal EPAM resources

| # | Resource | Path | Used in | Type |
|---|----------|------|---------|------|
| 1 | I-1 EPAM AI Factory framework (four pillars; the six Environment primitives) | Module 020 §7 | Theory | 📌 Required |
| 2 | I-2 EPAM AI Maturity Program Framework | [leap.epam.com/sp/ai-maturity-program/framework](https://leap.epam.com/sp/ai-maturity-program/framework) | Practical | 📌 Required |
| 3 | I-3 EPAM DIAL (multi-model chat) — drafting the orchestrator and the run record | [chat.lab.epam.com](https://chat.lab.epam.com/) | Practical Steps 1, 5 | 📌 Required |
| 4 | I-4 Starter repo + run-record template | [`factory-template/`](factory-template/) | Practical Steps 1–5 | 📌 Required |
| 5 | I-5 System of Agency appendix and Lane 2 worksheet | [`system-of-agency-use-cases.md`](system-of-agency-use-cases.md) | Practical + ⭐ challenge | 📌 Required |
| 6 | I-6 Bootcamp handoff format | Cohort workspace | Practical Step 5 | 📌 Required |
| 7 | I-7 sdlc-factory (the optional ⭐ engine) — [README](sdlc-factory/README.md) · [INSTALL.md](sdlc-factory/INSTALL.md) | Local notes + CodeMie marketplace | ⭐ challenge | 🔎 Go deeper |
| 8 | I-8 Wired-factory examples from prior cohorts | Cohort workspace (when available) | Practical | 🔎 Go deeper |

### External resources

**E-1 — [Claude Code: sub-agents](https://code.claude.com/docs/en/sub-agents)** — How role-agents load and run as subagents.
- 📌 Required — Practical Step 1 · ⏱ ~15 minutes

**E-2 — [Anthropic: Agent Skills (overview + best practices)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)** — Background for specs packaged as Skills.
- 🔎 Go deeper — Practical Step 1

**E-3 — [superpowers (Jesse Vincent, "obra")](https://github.com/obra/superpowers)** — Prerequisite for the optional ⭐ engine only.
- 🔎 Go deeper — ⭐ challenge

**E-4 — [sdlc-factory marketplace (CodeMie AI Native Delivery)](https://gitbud.epam.com/epm-cdme/codemie-public-skills.git)** — The optional ⭐ engine.
- 🔎 Go deeper — ⭐ challenge

**E-5 — [Matthew Skelton & Manuel Pais, *Team Topologies*](https://teamtopologies.com/book)** — Reference for cross-role flow.
- 🔎 Go deeper — Theory

**E-6 — [Claude Code: cost management](https://code.claude.com/docs/en/costs)** — Use `/cost`, model choice, context management, and subagent model routing to keep the required run bounded.
- 📌 Required — Practical Step 3

**E-7 — [Claude Code: Skills](https://code.claude.com/docs/en/skills)** — Current reference for `SKILL.md`, on-demand loading, project skills, and supporting files.
- 📌 Required — Practical Step 1

**E-8 — [OpenAI Codex CLI](https://developers.openai.com/codex/cli)** — Alternative runtime for learners using Codex rather than Claude Code.
- 🔎 Go deeper — Practical Step 3

**E-9 — [Cursor Rules](https://docs.cursor.com/en/context)** — Current reference for `.cursor/rules/*.mdc` and `AGENTS.md`-style persistent instructions.
- 🔎 Go deeper — Practical Step 1

---

> **Going further (optional ⭐).** Once the line runs by hand, [evaluate it against sdlc-factory](star-challenge-run-on-sdlc-factory.md) by adapting one subagent and comparing the implementation against your hand-wired run. ~30 minutes, counted outside the core capstone budget.
