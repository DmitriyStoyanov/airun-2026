---
type: assembly-module
module_id: 1111
title: Final Assembly Line
created: 2026-05-29
last_reviewed: 2026-06-25
status: review
prerequisites: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
consumes_from: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
carries_forward_to: []
total_minutes: 240
tags: [assembly-line, ai-factory, role-agents, seams, learner-paths]
---

# Final Assembly Line

> *From the EPAM AI Run Mission program team.*

Welcome to the final integration module.

Until now, you have built role-agents one at a time. Here you connect them into one delivery **line**: Consulting → Product → Design → Architecture → Engineering → Data → Infra/Ops → Security → QA → Delivery.

Then you run one feature through that line and inspect what happens.

The goal is not a perfect demo. The goal is a useful run record: where the handoffs held, where they broke, and where a person still had to decide.

**Core idea:** ten faster specialists do not create team velocity by themselves. A working line does. The line, not any single agent, is the product.

> Useful background: **020 — AI-Native SDLC Fundamentals** explains the AI Factory vocabulary. **030 — AI Factories & EPAM** explains the factory-network framing and the **Module 030 Factory Network Map**.

## Start here: your route through the module

If you only read one section before starting, read this one.

You will produce a **Factory Run Pack**. It holds the Delivery frame, the feature, the ten role outputs, the transcript, seam findings, human gates, a team-reviewable recommendation, and improvement suggestions for the next run.

![Participant route through Module 1111: preview a finished run, choose a route, run the factory, read evidence, and compare with a marketplace factory. Missing role specs are not a blocker because setup can fill fallback slots.](diagrams/participant-entrypoint.svg)

### The participant path

| Step | What you do | Time | Required? |
|---:|---|---:|---|
| 0 | Look at a finished reference run, so you know what "done" looks like. | ~10 min | Required for Engineering; recommended for everyone |
| 1 | Pick your route: guided or engineering. | ~2 min | Yes |
| 2 | Build and run one factory line on one feature. | ~100–210 min | Yes |
| 3 | Read the seams and human gates. | included | Yes |
| 4 | Reuse a marketplace factory and compare it with your run. | ~30 min | Yes |

![Participant entry map showing the path from Start Here to reference run, route choice, spec check, factory run, Factory Run Pack, and Destination 2 comparison.](diagrams/participant-entry-map.svg)

### First decision: which path should I open?

If you are unsure, choose the **Non-Engineering Path**. It is the guided route and still produces the full Factory Run Pack.

| Open this | Choose it when... | You will... |
|---|---|---|
| **1111:Non-Engineering** (`./modules/1111-assembly-line/1111-1-non-engineering.md`) | You want the guided run, or you do not want to edit YAML and factory internals. | Fill `feature.md`, run `/setup`, run `/run-factory`, and read the evidence. |
| **1111:Engineering** (`./modules/1111-assembly-line/1111-1-engineering.md`) | You want to inspect and change the wiring. | Edit the registry, handoff map, adapters, and commit a sandbox repo. |

Both paths use the same `factory-template/`. Both produce the same Factory Run Pack. The difference is how much of the machinery you touch.

Before either path, inspect the Example Run — **1111:Destination-0** (`./modules/1111-assembly-line/1111-0-reference-run.md`). It shows the expected evidence shape before you spend model calls.

### Do not get stuck on missing role specs

Your first step in either path is to answer one question: how many safe role specs do you have?

| What you have | What to do |
|---|---|
| All ten specs | Use them. |
| Some specs | Use the safe ones; `/setup` fills the rest. |
| No specs, or specs with restricted data | Use fallbacks for every slot. This still counts. |

A run built entirely from `factory-template/fallback-specs/` is a valid completion. The learning is in the line and its seams, not in proving that every role spec is custom.

### What "done" means

You are done when your Factory Run Pack answers five questions:

1. What feature went through the line?
2. Which subagents ran, and what did each write?
3. Which handoffs broke or carried too little, too much, or the wrong thing?
4. Which decisions stayed with a human?
5. What should the factory improve before the next run?

![Factory Run Pack contents: feature input, factory wiring, ten role outputs, and evidence files combine into one reviewable pack.](diagrams/factory-run-pack.svg)

After that, complete **Destination 2**: reuse a marketplace factory, preferably **sdlc-factory**, on the same feature. Compare its evidence with your hand-wired run. If marketplace access or install setup is blocked, a documented evaluation still completes the destination. Runbook: **1111:Destination-2** (`./modules/1111-assembly-line/1111-2-marketplace-reuse.md`).

![The three destinations: inspect the Example Run, build and run your factory line, then reuse a marketplace factory for comparison.](diagrams/three-lanes.svg)

## What you bring into the run

If you finished the role modules, wire each module's Final Kata spec into its slot. If a spec is missing, incomplete, or unsafe to paste into an AI tool, copy the matching fallback from `factory-template/fallback-specs/`. **A run built partly or wholly from fallbacks is a valid completion.**

| Input | Preferred source | If you don't have it |
|---|---|---|
| Course baseline | Onboarding Baseline — tool access, data-safety notes, sandbox repo boundary | Use sandbox defaults; record missing access as a run constraint |
| Role-agent specs | Final Kata outputs — a **Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#skill`), **subagent** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#subagent`), or plain role prompt | Use the matching fallback in `factory-template/fallback-specs/` and record it |
| Role work products | Wide outputs from all roles plus your one Deep path, grounded to your **running case** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) | Leave the slot as a placeholder; `/setup` fills the fallback |
| Delivery frame | Management/Delivery Proposal Pack (`07-proposal-pack.md`, `03-staffing.xlsx`, `04-estimate.xlsx`) when tied to a real opportunity | Use the template card; mark the missing pack as a handoff issue |
| One feature | A small-to-medium feature with enough cross-role surface for all ten subagents to produce useful evidence. | Use the bundled `Trial Plan Upgrade` or `Meridian cart lookup` sample if you do not have a safe feature. |
| Safe context | Sanitised project material approved for your AI tool | Use the templates; don't reconstruct restricted context from memory |

---

## Learning outcomes

**Theory (~15 min)**
- **O1.** Name the seven visible parts of a System of Agency and point to the file representing each in the starter repo.
- **O2.** Define a seam and the five marks (clean / under-supply / over-supply / missing / routing), and explain why an honest run that stalls beats a clean demo.
- **O3.** Define a human gate / **Human-in-the-Loop (HITL)** handoff (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) and identify, for your role, one decision the line must pause for and how that decision returns to the run.
- **O4.** Explain how a self-improving pipeline turns run evidence into a human-approved factory change for the next run.

**Practice (Destinations 0–1: ~100 min Non-Engineering Path or ~210 min Engineering Path; Destination 2: ~30 min)**
- **S1.** Choose a scenario (all specs, some specs, or none) based on source quality, data safety, and the evidence you can produce.
- **S2.** Inspect the Destination 0 reference run and identify the expected evidence pack before building your own.
- **S3.** *Engineering Path:* wire ten subagent slots into a hand-wired factory using your own or fallback specs, with a subagent registry and handoff map.
- **S4.** *Non-Engineering Path:* run one feature through ten subagents using `/setup` and `/run-factory`, producing a Factory Run Pack that cites seam findings and human-owned decisions.
- **S5.** Write `improvement-suggestions.md`: convert one seam or gate finding into a proposed factory change with owner and next-run validation.
- **S6.** Reuse a marketplace factory: run the same feature on it and write a comparison note (or a documented evaluation if access is blocked).

---

## Theory — The line and the seams

**Time:** ~15 minutes

> EPAM frames an **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) as the delivery line, not the toolbox. The value appears when one work item (a feature, task, process, deliverable, SoW, and so on) flows through every role end to end — not when a single role's agent runs well alone.

### 1. The line is the product

Each role-agent works on its own: consulting writes a sharp brief, architecture picks a clean structure, QA designs a real test plan. None of them is a delivery system.

A delivery system appears only when one feature travels through all of them in order — consulting → product → design → architecture → … → delivery. That chain is the line, and the line is what a team ships with. This module wires your role-agents into one factory, drops in a single feature, and runs the whole SDLC end to end.

![The ten subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — each arrow a handoff seam.](diagrams/assembly-line-subagents.svg)

### 2. A System of Agency has seven visible parts

A **System of Agency** is the layer that turns role-specific agent specs into a governed delivery line. In this module you can inspect all seven parts as files:

| # | Part | File(s) you inspect |
|---|------|---------------------|
| 1 | Subagent registry | `subagent-registry.yaml` + agent-definition files (name the ten subagents) |
| 2 | Handoff graph | `handoff-map.yaml` + orchestrator rule file (order and read/write files) |
| 3 | Context substrate | `factory-run-brief.md`, `feature.md`, subagent specs, safe project notes, saved upstream artefacts |
| 4 | Run protocol | orchestrator rule file (how to start, route, stop, and record a run) |
| 5 | Human gates / HITL handoffs | `factory-run-brief.md`, `human-gates.md` (decisions the line must not make alone, and how they return to the run) |
| 6 | Verification layer | `eval-report.md`, tests, critiques, policy checks, seam review |
| 7 | Telemetry / run record | `transcript.md`, `cost-log.md`, `run-record.md`, subagent outputs |

The parts are runtime-independent. The **orchestrator rule file** is whatever your agent reads first: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `copilot-instructions.md`, or `.cursor/rules`. The **agent-definition files** are whatever your runtime reads for per-subagent specs. Because the factory is plain Markdown and YAML, it moves between tools unchanged.

The handoff files are the learning object. You're not building an autonomous delivery robot — you're making the work inspectable enough that a team can see which subagent, handoff, or gate needs hardening next.

![Hub-and-spoke of the seven parts: registry, handoff graph, context substrate, run protocol, human gates, verification layer, telemetry — each labelled with its file.](diagrams/system-of-agency-parts.svg)

### 3. Seams break first

A line rarely breaks inside a subagent — the consulting agent doesn't forget how to write a brief. It breaks at the **seam**: the handoff where one subagent's output becomes the next subagent's input.

A seam is a file moving between two subagents. Typical breaks are concrete: the spec lands on the design agent with no acceptance criteria; the architecture agent invents an NFR budget nobody set; QA tests behaviour the design never described. You catch them by following the artefact, not by reading subagents one at a time. Ask: *did the next subagent get what it needed, or did it improvise?*

This is why you don't stage the run. A clean demo quietly gives each subagent the context the previous one should have carried. It proves the line can produce outputs, but it hides whether the handoffs hold on their own.

A run that stalls because the design agent needs missing acceptance criteria tells you which handoff to harden first. **The honest run is the deliverable; a stall is a finding, not a failure.**

Mark each seam as you read it:
- **clean** — the handoff carried what was needed
- **under-supply** — upstream missed something downstream needed
- **over-supply** — upstream dumped more than downstream could use
- **missing** — no subagent owns the handoff
- **routing** — the work went to the wrong subagent

![A staged demo hand-feeds context and reports every seam clean; the honest run uses saved artefacts only, stalls on missing context, and names the handoff to harden first.](diagrams/honest-vs-staged-run.svg)

![The five seam marks — clean versus the four break types: under-supply, over-supply, missing, routing.](diagrams/seam-marks.svg)

### 4. Human gates stay yours

An AI-native line is not autonomous. Some decisions stay with a person: cut this from scope, accept this risk, clarify an ambiguous requirement before the spec hardens around a guess. The line should stop and wait for those decisions. Each role module named what its role does not hand to the agent; the line inherits all of those gates.

When you run your factory, watch for the moments it rolled past a decision that should have been yours. **A gate that should have fired and didn't is as much a finding as a broken seam.**

![What the line does versus what the human decides: the line carries work and surfaces decisions; the human cuts scope, accepts risk, clarifies ambiguity. A gate that should fire but doesn't is itself a finding.](diagrams/human-gates-split.svg)

### 5. The line learns from its runs

A factory does not improve because agents magically remember the run. It improves because the run leaves evidence a team can inspect: seam findings, human gates, transcript, cost log, eval report, and recommendation. A self-improving pipeline is governed, not autonomous. The line proposes what to harden; a human owner decides what changes.

Use this loop:

```text
Run → Evidence → Improvement proposal → Human decision → Factory patch → Next run
```

![The self-improving loop as a six-step cycle — Run, Evidence, Improvement proposal, Human decision, Factory patch, Next run — with the human decision marked as the human-owned governance gate.](diagrams/self-improving-loop.svg)

#### 5.1 — Design HITL handoffs at the line level

Human-in-the-loop is not only a button inside one tool. In a factory, HITL is a **line design** question.

Design the point where work leaves the agent line: who receives it, what evidence they see, and what answer lets the line continue. If that handoff is missing, the line either keeps moving on an invented assumption or stops with no owner.

Design each human handoff as a small contract:

| HITL design question | Line-level answer |
|---|---|
| **Trigger** | Which signal pauses the line: missing context, risk acceptance, scope change, budget, compliance, release approval? |
| **Owner** | Which human role receives the handoff and has authority to decide? |
| **Evidence packet** | Which saved artefacts must the person read before deciding? |
| **Decision options** | What choices are allowed: approve, block, narrow scope, request upstream clarification, defer? |
| **Return path** | Which file records the decision, and which subagent reads it next? |
| **Audit trail** | How does `human-gates.md` show whether the line paused, missed the pause, or continued on a labelled training assumption? |

For this module, `factory-run-brief.md` names the expected human-owned decisions before the run. During the run, `human-gates.md` records the actual handoffs to people. After the run, `improvement-suggestions.md` turns missed or weak HITL points into factory changes: add a gate, clarify the owner, require evidence, or change the return path.

**Rule of thumb:** every HITL point needs both a **stop condition** and a **resume condition**. “Ask a human” is not enough; the line must know what decision it is waiting for and how that decision re-enters the run.

Each finding points to a different kind of factory change:

| Evidence from the run | What the team can improve |
|---|---|
| Seam under-supply | Add a required field to the upstream subagent output contract. |
| Over-supply | Tighten the downstream read contract so the subagent ignores noise. |
| Missing handoff | Add an edge in `handoff-map.yaml` or create a named output section. |
| Routing issue | Change which subagent owns the decision or file. |
| Missed human gate | Add a gate to the subagent slot, run protocol, or `human-gates.md` template. |
| Repeated QA gap | Add an eval check or a test-plan requirement. |
| High cost or long run | Reduce context, split an output, choose a cheaper model, or stop earlier. |

Delivery closes this loop. At the start, `factory-run-brief.md` frames the decision the run should support. At the end, the Delivery subagent writes two files: the release plan (`runs/<feature-slug>/1000-release-plan.md`) for the feature, and `improvement-suggestions.md` for the factory. The first file says what to do with this run; the second says what to change before the next run.

**Mini-task.** Pick one seam or HITL finding from your run and convert it into one improvement proposal:

```markdown
## Pipeline improvement proposal

- Finding:
- Evidence file:
- Pipeline part to improve: subagent slot / handoff map / human gate / eval check / run protocol / context file
- Proposed change:
- Owner:
- How we will know it worked on the next run:
```

**Recap.**
- **The line is the product** — ten role-agents become a delivery system only when one feature runs through all of them.
- **Seven inspectable parts** — registry, graph, context, protocol, gates, verification, telemetry.
- **Seams break first** — the value of a run is the handoffs it exposes; the honest run beats the clean demo.
- **Human gates stay yours** — name where the line should have paused and didn't.
- **The line learns from its runs** — evidence becomes an improvement proposal, a human-approved patch, and a better next run. HITL handoffs are designed at the line level: trigger, owner, evidence, return path.

![Recap: an AI Factory is the delivery line, not the toolbox — the line is the product, seven inspectable parts, seams break first, human gates stay yours, and the line learns from its runs.](diagrams/assembly-line-recap.svg)

---

## Practical — Run the factory

**Time:** Destinations 0–1: ~100 min (Non-Engineering Path) or ~210 min (Engineering Path). Destination 2 adds ~30 min (or 60–90 min for a first install).

The practical work is a self-contained runbook — pick your route:

- **Non-Engineering Path** — **1111:Non-Engineering** (`./modules/1111-assembly-line/1111-1-non-engineering.md`). Spec inventory (all/some/none), `feature.md`, spec placement, `/setup`, `/run-factory`, seam reading, evidence pack.
- **Engineering Path** — **1111:Engineering** (`./modules/1111-assembly-line/1111-1-engineering.md`). Destination 0 inspection, slot wiring with the subagent overlay contract, runtime adapters, `/setup`, `/run-factory`, seam reading, committing the version-controlled run pack.

Both use the same `factory-template/` and produce the same Factory Run Pack. The Engineering Path makes the Destination 0 inspection required; the Non-Engineering Path previews it.

The lesson is identical: Delivery frames the run, the line exposes seams and gates, and Delivery closes the loop with a recommendation plus `improvement-suggestions.md`. The honest run that exposes a seam beats the clean demo.

Then **Destination 2** has you reuse a marketplace factory and compare it against your hand-wired run — runbook **1111:Destination-2** (`./modules/1111-assembly-line/1111-2-marketplace-reuse.md`).

---

## Assessment

**Time:** ~10 minutes

**Knowledge check**
1. *(O1)* Name the seven visible parts of a System of Agency and one starter-repo file for each.
2. *(O2)* Name the five seam marks. Pick one handoff in your line and describe an under-supply break at it, citing the file the upstream subagent should have carried.
3. *(O3)* Give one human gate in your line — where it should fire, and the decision a person makes there.
4. *(O4)* Name the five-step loop that turns a run into an improved factory, and give one example of evidence → improvement.

**Self-reflection**
1. Which handoff broke first, and were you surprised? What would the upstream subagent have to carry to close it?
2. Which seam does your team harden first, and why this one?
3. Which row in `improvement-suggestions.md` should your team validate on the next run, and why?
4. At Destination 2, what did the marketplace factory make safer than your hand-wired run, and what still needs human ownership?

---

## Materials

- **Run guides** — **1111:Non-Engineering** (`./modules/1111-assembly-line/1111-1-non-engineering.md`) and **1111:Engineering** (`./modules/1111-assembly-line/1111-1-engineering.md`).
- **Starter repo** — `factory-template/`, including `factory-run-brief.md`, `START-HERE.md`, `QUICKSTART.md`, and `MANUAL_RUN_PROMPTS.md` (for runtimes that can't dispatch subagents automatically).
- **System of Agency worksheet** — **1111:SoA-Worksheet** (`./modules/1111-assembly-line/1111-system-of-agency-worksheet.md`), for the Destination 2 comparison.
- **Background** — AI/Run HyperFactory Overview (`./modules/1111-assembly-line/1111-hyperfactory-overview.md`): the production framework your hand-wired factory is a scale model of. The AI Factory framework is in **020 — AI-Native SDLC Fundamentals** §7.
- **Glossary** — definitions of the key terms (AI Factory, Skill, subagent, running case, sdlc-factory) in `./modules/000-glossary.md`.

## The EPAM AI Factory marketplace

You don't build every factory from scratch. EPAM runs the [AI Assets Marketplace](https://leap.epam.com/ai-assets-marketplace?tab=factories) on LEAP: ready-made AI factories, each a packaged delivery line already in production. You browse it, pick one, run your own work through it, and publish your own factory back when you build something reusable.

EPAM defines a factory exactly as this module teaches: a curated collection of agents, skills, rules, and conventions that **stitches the work of multiple agents into a cross-role, cross-phase workflow** — the line you wired by hand.

**Destination 2 uses it.** Where `factory-template/` is the scaffold you copy and wire by hand, `sdlc-factory/` is a packaged engine you install. Recommended factory: **CodeMie — AI Native Delivery** (the `sdlc-factory` engine — see `sdlc-factory/README.md` and `sdlc-factory/INSTALL.md`). It drives a coding agent from requirements → spec → plan → TDD → code review → QA → branch-ready handoff.

Run the same feature you ran by hand, then compare: which System of Agency parts get safer, clearer, or harder to inspect once the factory is packaged? Record the result in `sdlc-factory-adaptation-note.md` and recommend adopt / pilot / defer.

As of June 2026, the marketplace offers 17 factories (with more being added over time), along with standalone agents and skills across discovery, modernization, QE, security, front-end, design, and other areas. For the full catalogue and an explanation of how an installed factory differs from the surrounding HyperFactory framework, see the HyperFactory Overview (`./modules/1111-assembly-line/1111-hyperfactory-overview.md`).
