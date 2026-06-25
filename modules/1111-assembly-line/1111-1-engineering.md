---
type: assembly-path
module_id: 1111
title: "Final Assembly Line — Engineering Path"
created: 2026-06-22
last_reviewed: 2026-06-25
status: review
audience: engineering
time_minutes: 240
tags:
  - assembly-line
  - ai-factory
  - engineering
  - internals
  - factory-run-pack
---

# Final Assembly Line — Engineering Path

An **AI factory** is a delivery line: one work item flows through ten subagents in order, with enough wiring to make every handoff visible.

This is the deep path. You open the box, read the orchestrator, registry, and handoff graph, wire the subagent contracts, edit the pipeline, run one feature, and inspect the breaks.

Keep one technical model in mind: the factory is a **file-based agent pipeline**. There is no hidden framework to install. The source is Markdown and YAML; the runtime reads those files; the run leaves an audit trail.

**Time:** ~240 min — ~70 min reading the internals (Parts 1–2), ~140 min building and running (Parts 3–4), ~30 min for the required marketplace reuse (Destination 2).

**Output:** a version-controlled **Factory Run Pack** with four groups:

- wiring files;
- Delivery frame + feature;
- transcript + ten subagent outputs;
- evidence pack: seams, gates, eval, cost, risk, recommendation, improvement suggestions.

> Not wiring it yourself? The Non-Engineering Path covers the same factory as a black box — **1111:Non-Engineering** (`./modules/1111-assembly-line/1111-1-non-engineering.md`).

> Missing role specs are not a blocker on this path.
>
> - Use your own or `own+overlay` specs where they are safe.
> - Let `/setup` fill missing or unsafe slots from `fallback-specs/`.
> - To see a concrete prepared shape first, inspect `factory-template/examples/meridian-cart-lookup/subagent-specs/` in Destination 0.
> - Do not copy example outputs as your run evidence.

## What you will be able to do

- Explain what an AI factory is and name its seven inspectable parts.
- Trace how one feature travels the line under the hood — dispatch, isolation, single-writer.
- Read and edit the three files that define the wiring: the registry, the handoff map, the adapters.
- Develop a subagent from a Final Kata spec, set its provenance, and widen a narrow spec.
- Change the pipeline — add, re-route, or remove a subagent — keeping the wiring in sync.
- Run one feature end to end, read the seams, and commit the evidence a team can harden.
- Convert one run finding into `improvement-suggestions.md` and, where safe, a factory patch to validate next time.
- Reuse a ready-made factory from the EPAM marketplace and compare it against your hand-wired run.

---

## Part 1 — What an AI Factory is

### The line is the product

You finished the role modules with one role-agent per role, each built as that module's Final Kata (a runnable Skill or subagent, grounded to your running case). Each works on its own: consulting writes a sharp brief, architecture picks a clean structure, QA designs a real test plan. None is a delivery system.

A delivery system appears when one feature travels through all of them in order — consulting → product → design → architecture → … → delivery. That chain is the line. An AI factory is the line **plus the wiring that makes it inspectable**: who runs, what each subagent reads and writes, how a run starts and stops, and where a human still decides.

Ten faster specialists don't move team velocity. A running line does.

![The ten subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — each arrow a handoff seam.](diagrams/assembly-line-subagents.svg)

### The building blocks: six factory primitives

Every AI factory in the EPAM ecosystem is assembled from six primitives — the vocabulary the rest of this path uses.

| Primitive | What it is | Declared in |
| --- | --- | --- |
| **Skill** | A reusable playbook teaching an agent one workflow (*review a PR*, *write a spec*), pulled in on demand. | `.claude/skills/` |
| **Subagent** | A focused worker dispatched to finish one well-defined task on its own. | `.claude/agents/` |
| **Hook** | An auto-trigger firing a shell command at a lifecycle event (format, lint, bootstrap). | `settings.json` |
| **Command** | A slash-command shortcut loading a pre-written instruction (`/setup`, `/run-factory`). | `.claude/commands/` |
| **Context File / Guide** | A markdown knowledge file the agent reads before acting — conventions, domain notes. | `.ai-run/guides/` |
| **Rule** | The file the agent reads first at session start — the factory's entry point. | `CLAUDE.md`, `AGENTS.md`, `.cursor/rules/` |

Your factory uses two directly: a **Rule** is the orchestrator, and ten **Subagents** are the roles. **Commands** drive the run. The rest appear as you extend it — a Hook to lint outputs, a Context File to carry shared conventions.

![The six factory primitives as a 2×3 grid — Skill, Subagent, Hook, Command, Context File / Guide, Rule — with Subagent and Rule marked as the two the factory uses directly.](diagrams/factory-primitives.svg)

### The System of Agency: seven inspectable parts

Role prompts alone are not a factory. A **System of Agency** is the layer that turns role-specific specs into a governed delivery workflow. Here it has seven parts, each a file you can open.

| # | Part | Inspect it in |
| ---: | --- | --- |
| 1 | Subagent registry | `subagent-registry.yaml` and `.claude/agents/*.md` |
| 2 | Handoff graph | `handoff-map.yaml` and the orchestrator rule file |
| 3 | Context substrate | `factory-run-brief.md`, `feature.md`, the subagent specs, saved upstream artefacts |
| 4 | Run protocol | the orchestrator rule file |
| 5 | Human gates / **Human-in-the-Loop (HITL)** handoffs (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) | `factory-run-brief.md`, `runs/<feature-slug>/human-gates.md` |
| 6 | Verification layer | `runs/<feature-slug>/eval-report.md`, tests, seam review |
| 7 | Telemetry / run record | `transcript.md`, `cost-log.md`, `run-record.md`, subagent outputs |

The **orchestrator rule file** is whatever your runtime reads first — `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `copilot-instructions.md`, or `.cursor/rules`. This path uses `CLAUDE.md` as the worked example; the parts themselves are runtime-independent.

The handoff files are the learning object. You're not building an autonomous delivery robot — you're making the work inspectable enough that a team can see which subagent, handoff, or gate to harden next.

![Hub-and-spoke of the seven parts: registry, handoff graph, context substrate, run protocol, human gates, verification layer, telemetry — each labelled with its file.](diagrams/system-of-agency-parts.svg)

---

## Part 2 — How it works under the hood

### Repo anatomy

You will use these files again and again:

| File | Why you care |
| --- | --- |
| `subagent-registry.yaml` | Inventory: which subagents exist and which file each writes. |
| `handoff-map.yaml` | Wiring: who reads which upstream output. |
| `subagent-slots/*.md` | Portable contracts: the role specs you edit. |
| `runs/<feature-slug>/` | Evidence: the transcript, outputs, seams, gates, and recommendation. |

Know what each file does before you edit it.

| File / dir | Role |
| --- | --- |
| `CLAUDE.md` | The **orchestrator** — subagent order, handoff map, run protocol. |
| `subagent-registry.yaml` | Subagent inventory: id, name, slot, adapter, fallback, output path. |
| `handoff-map.yaml` | The explicit graph: each subagent output → its downstream inputs. |
| `factory-passport.md` | Run scope, the seven System of Agency parts, source snapshot — filled before running. |
| `subagent-slots/*.md` | The visible subagent contracts — adapt these **first**. |
| `.claude/agents/*.md` | Claude Code runtime adapters — copies of the adapted slots, for auto-dispatch. |
| `.claude/commands/` | The `/setup` and `/run-factory` slash commands. |
| `AGENTS.md` · `.cursor/rules/ai-factory.mdc` | Runtime instructions for Codex and Cursor. |
| `fallback-specs/*.md` | Thin specs for roles you didn't complete. |
| `SUBAGENT_ADAPTER.md` | How to turn a Skill, subagent spec, or plain prompt into a slot. |
| `PREFLIGHT.md` · `COST_GUARDRAILS.md` | The checks and the cost boundary that gate the run. |
| `factory-run-brief.md` | The Delivery frame — decision, reviewer, constraints, and line-level HITL handoffs before the line starts. |
| `feature.md` | The **task** — the one feature you run through the line. |
| `runs/<feature-slug>/` | Where a run writes outputs, the transcript, and the evidence pack. |
| `examples/meridian-cart-lookup/` · `examples/trial-plan-upgrade/` | Complete worked reference runs. |

### The architecture: source of truth vs derived

No runtime engine of its own — plain Markdown and YAML that an agent runtime reads. Two files are the **source of truth**: `subagent-registry.yaml` (which subagents exist) and `handoff-map.yaml` (how they connect). Everything else is derived or instance data — the `.claude/agents/` adapters are copies of the slots; each `runs/<feature-slug>/` directory is one run's output.

This governs every change you make later: edit the source of truth and re-derive the adapters — never treat an adapter as the primary copy.

### Dispatch mechanics: how one subagent runs

The orchestrator (`CLAUDE.md`) doesn't reason over the whole SDLC at once. It runs a loop, one subagent per turn:

1. Read `factory-run-brief.md` and `feature.md`; pick a `<feature-slug>`; create `runs/<feature-slug>/`.
2. Take the next subagent in `execution_order` (`100, 200, 300, 400, 500, 700, 800, 900, 600, 1000`).
3. Dispatch its adapter (`.claude/agents/<subagent>.md`) as a fresh subagent — a focused worker with its own context window.
4. The subagent reads **only** the upstream files `handoff-map.yaml` grants it — not the whole repo, not other subagents' reasoning. For 100 that's `feature.md`; for 600 QA that's `200 + 500 + 700 + 800 + 900`.
5. It writes its named output to `runs/<feature-slug>/` (Delivery writes the release plan plus `improvement-suggestions.md`).
6. The orchestrator appends a line to `transcript.md` and moves to the next subagent.

Two properties make the line inspectable:

- **Isolation** — each subagent sees only its declared inputs, so a gap in an upstream file becomes a visible stall, not a silently filled guess.
- **Single-writer** — each artefact has one owning subagent, so every handoff is one file crossing one edge. Delivery owns two artefacts: the release plan and the next-run improvement suggestions.

What a subagent does *not* receive is as load-bearing as what it does receive: that absence surfaces the seam.

![Under the hood: the orchestrator reads feature.md, dispatches each subagent as a fresh context that reads only its handoff-map inputs and writes one output to runs/, appends a transcript line, and loops.](diagrams/factory-under-the-hood.svg)

### The handoff graph

`handoff-map.yaml` declares the order and the fan-in for the late subagents. Each edge names the exact file that crosses it:

```yaml
execution_order: [100, 200, 300, 400, 500, 700, 800, 900, 600, 1000]
edges:
  - { from: 400, to: 800, file: runs/<feature-slug>/400-architecture.md }
  - { from: 500, to: 800, file: runs/<feature-slug>/500-implementation.md }
  - { from: 700, to: 800, file: runs/<feature-slug>/700-data-design.md }
  # 900 reads 400 + 500 + 700 + 800; 600 reads 200 + 500 + 700 + 800 + 900;
  # 1000 reads every prior output.
```

**Run order is not numeric order.** The numbers are role IDs, not sequence; the sequence lives in `execution_order`.

- Data (700) runs before Infra/Ops (800) because the operational plan needs the data design.
- Security (900) runs after Infra/Ops because it reviews the infra surface.
- QA (600) runs near the end because a test plan needs the implementation, data, infra, and security outputs.
- Delivery (1000) runs last because it reads everything.

The graph also encodes the line's hard stops:

```yaml
human_gate_policy:
  stop_when:
    - a subagent tries to accept risk without named human approval
    - a subagent chooses scope beyond feature.md
    - a subagent asks for secrets, credentials, client-confidential data, or production data
    - a subagent needs a policy, compliance, budget, or release decision
```

![Pipeline subagent map: all ten subagents in run order, each with its responsibility, I/O contract, and typical seam break.](diagrams/pipeline-subagent-map.svg)

### The registry

`subagent-registry.yaml` is the inventory — one entry per subagent, naming its four files and its output:

```yaml
subagents:
  - id: 200
    name: Product / BA
    slot_file: subagent-slots/200-product.md
    claude_agent_file: .claude/agents/200-product.md
    fallback_file: fallback-specs/200-product.md
    writes: runs/<feature-slug>/200-spec.md
```

The registry says *what exists*; the handoff map says *how it connects*. Keep both in the canonical order `100,200,300,400,500,700,800,900,600,1000`.

### Runtime adapters: one contract, many runtimes

The subagent contract lives in `subagent-slots/`; everything else is an adapter. The same wiring runs in any of these — pick the one your tool reads:

| Runtime | Reads | Run mechanic |
| --- | --- | --- |
| Claude Code / CodeMie Claude | `.claude/agents/*.md` + `.claude/commands/` | `/setup`, then `/run-factory` |
| Codex CLI | `AGENTS.md` + `subagent-slots/` | drive the run protocol by prompt |
| Cursor | `.cursor/rules/ai-factory.mdc` + `subagent-slots/` | guided or manual |
| Approved chat | `MANUAL_RUN_PROMPTS.md` | paste each subagent in turn |

The visible slot is the portable contract; the adapter is the runtime-specific copy. A non-Claude-Code runtime loses nothing — it reads the same slot through a different door.

![Hub-and-spoke of the subagent slot as the portable contract, with four runtime adapters around it — Claude Code / CodeMie, Codex CLI, Cursor, approved chat — each naming the file it reads.](diagrams/runtime-adapters.svg)

---

## Part 3 — How to develop, adapt, and change it

You own three things: the subagent contracts, their provenance, and the wiring. Develop a slot, adapt it to where its spec came from, change the graph when the line needs re-routing — then run, read the seams, and fold what you learn back in.

![The engineer's loop — develop a slot, adapt its provenance, change the wiring, run the line, read the seams, feed a hardened seam into the next iteration.](diagrams/develop-adapt-change-run.svg)

### The subagent slot anatomy

Each slot ships as an invalid placeholder with the contract already stubbed:

```markdown
---
name: ai-run-100-consulting
description: Produces runs/<feature-slug>/100-opportunity-brief.md from feature.md. NOT for product scope, architecture, implementation, QA, security, or delivery decisions.
tools: Read, Write
---

# INVALID PLACEHOLDER -- DO NOT RUN

## Module 1111 subagent overlay
- Reads: feature.md
- Writes: runs/<feature-slug>/100-opportunity-brief.md
- Subagent source: own / own+overlay / fallback / fallback-after-gap
- Human gates: pause when the business goal is unclear or the feature expands beyond one slice.
- Done when: Product / BA can write scope and acceptance criteria without inventing the business reason.

## Role rules
Paste the role rules from your Consulting / SME Final Kata output here.
```

The overlay is the contract the line depends on. Each field carries weight:

- **Reads** — the exact upstream files this subagent consumes. Widening this is your main lever (below).
- **Writes** — the single named output the next subagent depends on. Rename it and you break the handoff edge.
- **Subagent source** — provenance (next section); it travels into the run record as evidence.
- **Human gates** — where the subagent must pause instead of deciding.
- **Done when** — the acceptance test for the handoff: the output exists and the next subagent can read it without new facts.

The `# INVALID PLACEHOLDER` line is a gate: `/setup` and `PREFLIGHT.md` both refuse to run while any slot still holds it.

![Annotated slot anatomy: the INVALID PLACEHOLDER gate line and the five overlay fields — Reads, Writes, Subagent source, Human gates, Done when — each with the contract it carries.](diagrams/subagent-slot-anatomy.svg)

### Develop: author a subagent

Wiring a slot means replacing the placeholder line with a real spec and filling the overlay. Two commands turn slots into a run:

- **`/setup`** copies filled slots into `.claude/agents/`, fills placeholder slots from `fallback-specs/`, runs `PREFLIGHT.md`, and prints a per-subagent readiness report ending in `READY` or a fix list.
- **`/run-factory`** drives `feature.md` through the ten subagents in `execution_order`, writes each output and a transcript line, and drafts the evidence pack when the line stops or completes.

Both are plain markdown with YAML frontmatter under `.claude/commands/` — read them; you can edit them.

### Adapt: provenance and the adapter paths

Every slot declares where its spec came from. Provenance is part of the evidence — a run built mostly from your own specs is a different artefact than one built from fallbacks.

| Source | Use when |
| --- | --- |
| `own` | Your Final Kata spec already covers the contract and output file. |
| `own+overlay` | Your spec is useful but narrower than the contract; keep it, add the overlay. |
| `fallback` | You did not complete that role, or the source is unsafe to use; leave the slot for `/setup` to fill from `fallback-specs/<subagent>.md`. |
| `fallback-after-gap` | You tried your own spec, hit a scope gap, and used the matching fallback to keep the run honest. |

Adapt by the shape of what you produced, using `SUBAGENT_ADAPTER.md`:

- **A Skill** — copy the `SKILL.md` instruction body into `## Role rules`; keep the overlay; set the source.
- **A subagent spec** — copy the file in; update `name`, `description`, `Reads`, `Writes`; add the overlay if the spec doesn't name the output.
- **A plain prompt** — paste it under `## Role rules`; keep the overlay.

**Widen the narrow specs.** Some Final Kata specs are useful at home but too narrow for the line. Use `own+overlay` and add the missing reads:

| Subagent | Common narrow source | Overlay usually needed |
| --- | --- | --- |
| 600 QA | Test-generation spec reading only Product or Engineering output | Add Data, Infra/Ops, Security reads before writing `600-test-plan.md`. |
| 700 Data | Data-quality or RAG-only spec | Add the Architecture read; require `700-data-design.md` as output. |
| 1000 Delivery | Status-report or project-plan spec | Read all prior outputs plus optional `transcript.md`, then write `1000-release-plan.md`. |

### Change: edit the wiring

The registry, the handoff map, and the adapters are three views of one wiring. Change one, re-sync the other two — `PREFLIGHT.md` fails the run if they disagree.

![One wiring, three files that must agree: subagent-registry.yaml (inventory), handoff-map.yaml (edges), .claude/agents (runtime copies), with PREFLIGHT.md as the consistency check.](diagrams/wiring-three-views.svg)

Common changes:

- **Widen a read** — add an upstream file to a subagent's overlay `Reads` and the matching edge in `handoff-map.yaml`. Example: give Security the data design with a `700 → 900` edge.
- **Re-route an edge** — change which upstream file a subagent reads when a handoff is going to the wrong place.
- **Add a subagent** — add an entry to `subagent-registry.yaml`, a slot in `subagent-slots/`, its edges in `handoff-map.yaml`, and (for Claude Code) the adapter in `.claude/agents/`. Place it in `execution_order` after every subagent it reads.
- **Remove a subagent** — drop it from all three views and re-point any edge that read its output. Leave no dangling edge.

The sync rule is the discipline: editing a slot means re-copying it to its adapter (`/setup` does this); adding or removing a subagent means editing all three files together. The non-numeric `execution_order` is the constraint — a subagent must run after everything it reads.

---

## Part 4 — How to run it

You run it across three destinations: inspect the Example Run, build and run your own line, then reuse a marketplace factory. Each step carries four fields: **What you do**, **Why this matters**, **Done when**, **Stop if**.

![The three destinations: inspect the Example Run, build and run the hand-wired factory, reuse a marketplace factory — Destinations 1 and 2 required, 0 prepares you.](diagrams/three-lanes.svg)

### Step 1 — Inspect the Example Run (Destination 0)

**What you do.** Read a complete worked run before you build. The full guide is **1111:Destination-0** (`./modules/1111-assembly-line/1111-0-reference-run.md`): which files to open in `factory-template/examples/`, in what order, and what to look for. Inspection is required before you wire your own line.

**Why this matters.** Your run copies the evidence shape, not the domain. Seeing a complete pack first shows what "done" looks like before you spend a model call.

**Done when.** You can name the files a run must produce and their order.

**Stop if.** You read the example as a clean demo to imitate — it isn't. Note where its seams are recorded; that's the point.

### Step 2 — Copy the template into a sandbox repo

**What you do.** Copy the template into a repo you can commit to (org hosting like EPAM GitBud works):

```bash
# from the root of your sandbox repo
cp -R /path/to/curriculum/modules/1111-assembly-line/factory-template ./factory
cd factory
git init   # if the sandbox is not already a repo
```

**Why this matters.** The factory lives in your repo, not the course — specs, run, and outputs are yours to commit and hand to a team.

**Done when.** `factory/` exists in a committable repo, and `git status` shows it as new.

**Stop if.** The only repo available holds client-confidential or production data — use a clean sandbox.

### Step 3 — Wire the subagent slots

**What you do.** For each role, replace the placeholder in the matching `subagent-slots/` file with a real spec and fill the overlay (Part 3 + `SUBAGENT_ADAPTER.md`); record each slot's source. Hand-wire one adapter once to see why the two files exist:

```bash
cp subagent-slots/100-consulting.md .claude/agents/100-consulting.md
```

For roles you did not complete, do not invent a spec:

- Leave the placeholder in `subagent-slots/<role>.md`.
- `/setup` copies the matching `fallback-specs/<role>.md` into that slot and records the source as `fallback`.
- If you tried your own spec and found a real gap, replace it with the fallback and record `fallback-after-gap`.
- Do not delete slots; the run uses all ten.

**Why this matters.** The slots are the contract the whole line runs on. A widened read or filled overlay here is what lets a downstream subagent work without guessing.

**Done when.** Every slot is either filled with a safe `own` / `own+overlay` spec or intentionally left as a placeholder for `/setup` to fill from `fallback-specs/`; no slot is deleted.

**Stop if.** A spec needs reads its overlay doesn't grant (widen with `own+overlay`), or a slot would carry restricted data (use the fallback).

### Step 4 — Fill `feature.md`

**What you do.** Pick the running-case feature with the richest carry-forward chain (it touches the most subagents) and a lowercase-hyphen slug (`cart-lookup`, `trial-plan-upgrade`). Fill `feature.md`:

```markdown
# Feature for the factory run

[Two or three sentences: what it is and who it is for.]

## Acceptance criteria
- [bullet]
- [bullet]
```

**Why this matters.** One small feature that travels the whole line exposes more seams than a large one that stalls at the first handoff.

**Done when.** `feature.md` names one feature and its acceptance criteria; the slug is lowercase-hyphen.

**Stop if.** The feature needs more than one slice or restricted data — shrink it, or run a bundled example feature as-is.

### Step 5 — Run `/setup`

**What you do.** In Claude Code, open the repo (`claude`) and run `/setup`. It copies every filled slot into `.claude/agents/`, drops the matching `fallback-specs/` file into any slot still starting with `# INVALID PLACEHOLDER`, and runs `PREFLIGHT.md`. It prints one row per subagent, a scenario summary, and either `READY` or a numbered fix list.

Not on Claude Code? Walk `PREFLIGHT.md` by hand — the same checks.

```text
/setup
```

**Why this matters.** One command turns ten placeholders into a runnable line and catches a broken slot, the wrong order, or a leaked secret before you spend a single model call. A failed setup is far cheaper than a failed run.

**Done when.** `/setup` prints `READY` and this returns nothing:

```bash
grep -rl "INVALID PLACEHOLDER" subagent-slots .claude/agents
```

**Stop if.** A slot still ships the placeholder after `/setup`, or a secret, credential, or production value appears in any file. A raw placeholder at preflight is not a documented stall — replace it first.

### Step 6 — Frame the run and run `/run-factory`

**What you do.** Fill `factory-run-brief.md` first. Name the decision this run should support, review owner, useful evidence, constraints, human-owned decisions, and line-level HITL handoffs: trigger, owner, evidence packet, decision options, return path.

Then run `/run-factory`. It drives `feature.md` through all ten subagents in handoff-map order. Each subagent reads its upstream file(s), writes its output to `runs/<feature-slug>/`, and appends a line to `transcript.md`.

```text
/run-factory
```

![Two-row role-subagent flow: one feature moving through Consulting / SME, Product / BA, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Management / Delivery.](diagrams/role-subagent-flow.svg)

Track the run as it goes:

#### Run tracker

| # | Subagent | Source | Status | Output file | Seam mark |
| ---: | --- | --- | --- | --- | --- |
| 1 | Consulting / SME | | pending | | |
| 2 | Product / BA | | pending | | |
| 3 | Design | | pending | | |
| 4 | Architecture | | pending | | |
| 5 | Engineering | | pending | | |
| 6 | Data | | pending | | |
| 7 | Infra/Ops | | pending | | |
| 8 | Security | | pending | | |
| 9 | QA | | pending | | |
| 10 | Management / Delivery | | pending | | |

**Why this matters.** This is the run whose seams you read next — the point of the exercise. Cost guardrails (`COST_GUARDRAILS.md`): one feature, one pass per subagent, ten subagent calls maximum, default or cheaper model first. Use a premium model only for one named, human-reviewed decision logged in `cost-log.md`. No background teams, parallel workers, or recursive calls. Watch spend with `/cost`; switch models with `/model`.

**Done when.** `factory-run-brief.md` is filled, ten subagent outputs plus `transcript.md` exist in `runs/<feature-slug>/`, or the line stopped at a point you can document.

**Stop if.** A subagent asks for context an upstream subagent should have carried (record it, don't hand-feed), tries a human-owned decision, asks for secrets, or you hit ten calls or a `hard-stop`. A stall is a finding, not a failure.

### Step 7 — Read the seams and mark human gates

**What you do.** Walk the transcript and subagent outputs in run order. Mark each handoff and record the breaks.

![The five seam marks for grading a handoff: clean, under-supply, over-supply, missing, routing.](diagrams/seam-marks.svg)

| Mark | Means |
| --- | --- |
| clean | the downstream subagent got exactly what it needed |
| under-supply | the upstream file missed something the downstream needed |
| over-supply | the upstream dumped more than the downstream could use |
| missing | no subagent owned the handoff |
| routing | the work went to the wrong subagent |

Record **at least 3 seam findings** in `seam-ledger.md` and **at least 2 human-gate observations** in `human-gates.md`. Gate statuses: `training-open`, `hard-stop`, `missed`, `paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

**Why this matters.** A line rarely breaks inside a subagent; it breaks at the seam where one output becomes the next input. The seams are the deliverable — they name what a team hardens first.

**Done when.** Each finding names the two subagents and the file (e.g. `200 Product -> 300 Design, 200-spec.md, under-supply: no empty-state requirement`); at least two gates are recorded.

**Stop if.** A finding is generic ("better cross-role communication") — rewrite it to name the seam; or a gate that should have fired and didn't goes unrecorded.

### Step 8 — Commit the run pack and improvement suggestion

**What you do.** Fill the evidence pack from the `runs/` templates. `/run-factory` drafts these, but you sharpen anything generic. Pick a recommendation, write `improvement-suggestions.md`, and commit the whole repo. If the improvement is safe and small, apply one factory patch too — tighten one subagent slot, add one human gate, or update one template.

![Three recommendation cards: when to choose adopt, pilot with fixes, or defer.](diagrams/recommendation-cards.svg)

| Recommendation | Use when |
| --- | --- |
| `adopt` | Coherent outputs, manageable handoff issues, known human gates. |
| `pilot with fixes` | Useful run, but one to three handoff issues must be repaired before real delivery. |
| `defer` | The run depends on invented context, unsafe input, or unresolved decisions. |

```bash
git add -A
git commit -m "factory run: <feature-slug>"
git push
```

**Why this matters.** The version-controlled directory is the deliverable — a team clones it, runs a different feature, and decides which seam to harden first.

**Done when.** The evidence pack is filled, the recommendation cites at least one seam finding and one human gate, `improvement-suggestions.md` names owner + next-run validation, and the repo is committed.

**Stop if.** The recommendation cites no evidence, or restricted data is staged for commit. A clean-looking pack with no seam finding or no next-run improvement is not complete.

---

## Part 5 — How to read the result

The evidence pack is the run made inspectable. Read it as a chain, not a pile:

- **`seam-ledger.md`** — the handoff breaks, each naming two subagents and a file. This is where the value is.
- **`human-gates.md`** — decisions the line paused for, missed, or carried on a labelled assumption.
- **`eval-report.md` · `cost-log.md` · `risk-note.md`** — output quality, model spend, unresolved risk.
- **`final-recommendation.md`** — adopt / pilot / defer, citing the evidence above.
- **`improvement-suggestions.md`** — the next-run improvement backlog: finding, pipeline part, suggested change, owner, validation.

**Self-improving loop.** Read the pack as `Run → Evidence → Improvement proposal → Human decision → Factory patch → Next run`. The line does not rewrite itself. It produces a concrete proposal a human owner can accept, edit, or reject. Pick one safe patch target from `improvement-suggestions.md` and state how the next run will prove it worked.

**Backtraces.** A seam you find at QA often started four subagents upstream. A backtrace reads the chain backward from the subagent that surfaced the problem to the one that created it. The root cause is the earliest subagent that could have carried the missing information forward. The worked example at `factory-template/examples/trial-plan-upgrade/backtrace-examples.md` traces four such chains. Use it to turn a downstream symptom into the upstream fix that removes the most breaks.

![A backtrace across Architecture, Engineering, Data, Security, QA — forward handoff arrows plus a reverse arrow tracing a symptom surfaced at QA back to the root-cause subagent that could have carried the missing context.](diagrams/backtrace-chain.svg)

---

## Part 6 — Extend and evaluate

### Destination 2 — Reuse a marketplace factory (required)

Once your hand-wired run passes, take the *same* feature to a ready-made factory from the EPAM marketplace and compare the two lines: which System of Agency parts get safer, clearer, or harder to inspect once the factory is packaged, and which still need a person to decide? The runbook — time budget, the one-subagent adaptation, the blocked-access fallback, and the pass check — is **1111:Destination-2** (`./modules/1111-assembly-line/1111-2-marketplace-reuse.md`); its `sdlc-factory-adaptation-note.md` deliverable is item 13 of the Assessment below.

---

## Pitfalls

| Pitfall | Symptom | Do this instead |
| --- | --- | --- |
| Stage the run as a demo | Every handoff reports "clean"; the findings become a marketing document. | Re-read the transcript asking where a subagent improvised something the upstream file should have carried. |
| Hand-feed missing context | You fill gaps to keep the line green, hiding the under-supply finding. | Let the line stall, record the gap, continue only from saved artefacts. |
| Treat a raw placeholder as a real subagent | A registry failure hides behind an unwired slot. | Use your own spec or the fallback; record which in the run record. |
| Edit a slot but not its adapter | The run dispatches a stale `.claude/agents/` copy. | Re-run `/setup`, or re-copy the slot to `.claude/agents/` by hand. |
| Leave the wiring out of sync | A new edge reads a file no subagent writes; PREFLIGHT fails or a subagent stalls. | Edit registry, handoff map, and adapters together; keep `execution_order` after every read. |
| Generic findings | "Better cross-role communication." | Force each finding to name the two subagents and the file. |

## Assessment

You pass this path when your version-controlled Factory Run Pack meets the review criteria.

| # | Criterion | Pass when |
| ---: | --- | --- |
| 1 | All 10 subagent slots present | Every slot is `own`, `own+overlay`, or `fallback` |
| 2 | Subagent registry valid | `subagent-registry.yaml` names the ten slots in canonical order |
| 3 | Handoff map explicit | `handoff-map.yaml` names every upstream file for 800, 900, 600, 1000 |
| 4 | Feature scoped | `feature.md` is one small-to-medium feature |
| 5 | Subagent outputs produced or documented stop | Output files exist in `runs/<feature-slug>/` |
| 6 | At least 3 seam findings | `seam-ledger.md` |
| 7 | At least 2 human gates | `human-gates.md` |
| 8 | Eval report complete | `eval-report.md` |
| 9 | Cost log complete | `cost-log.md` |
| 10 | Risk note complete | `risk-note.md` |
| 11 | Final recommendation complete | `final-recommendation.md`, citing evidence |
| 12 | Improvement suggestions complete | `improvement-suggestions.md`, naming owner and next-run validation |
| 13 | Marketplace-factory reuse complete | `sdlc-factory-adaptation-note.md` (a documented evaluation counts if access is blocked) |

**Result states.**

| Pass result | Use when |
| --- | --- |
| `complete-pass` | All 10 subagent outputs exist and evidence items 1–12 pass. |
| `documented-stall-pass` | At least 6 outputs exist, the run stopped at a documented `hard-stop` or a too-narrow subagent, and the run record explains why continuing would be unsafe or fake. |
| `incomplete-fail` | Fewer than 6 outputs, missing run record, or undocumented stop. |

Items 1–13 are required; at Destination 2 a documented evaluation stands in for a full run when marketplace access is blocked. The most important check: your recommendation must cite evidence from the run.

## Carry-forward

- **Artefact:** the version-controlled **Factory Run Pack** (full contents listed under *Output*, at the top), including `improvement-suggestions.md`.
- **Consumer:** your **project team** — the team you join after the self-study. Its first session clones the factory, runs a different feature through the line, and decides which seam to harden first.
- **Format:** a version-controlled directory at the root of the sandbox repo.
