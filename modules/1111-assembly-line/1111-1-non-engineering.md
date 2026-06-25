---
type: assembly-path
module_id: 1111
title: "Final Assembly Line — Non-Engineering Path"
created: 2026-06-16
last_reviewed: 2026-06-25
status: review
audience: non-engineering
time_minutes: 130
tags:
  - assembly-line
  - ai-factory
  - non-engineering
  - factory-run-pack
---

# Final Assembly Line — Non-Engineering Path

This path is the guided version. You do not need to edit the factory wiring.

You bring whatever role specs you safely have, fill `feature.md`, run `/setup`, run `/run-factory`, and then read the evidence. If you have no usable specs, that is fine: `/setup` fills every slot from `fallback-specs/`, and the run still counts.

**Time:** ~130 min — ~100 for the factory run, plus ~30 for the required Destination 2 marketplace reuse (60–90 min on a first install).

**Output:** one **Factory Run Pack**:

- ten subagent outputs;
- `transcript.md` and `run-record.md`;
- `seam-ledger.md`, `human-gates.md`, `eval-report.md`, `cost-log.md`, `risk-note.md`, and `final-recommendation.md`;
- `improvement-suggestions.md` for the next run;
- one marketplace-factory adaptation note from Destination 2.

> Building and owning the wiring yourself (adapting specs into the subagent contract, hand-wiring runtime adapters, committing to a sandbox repo)? Use the Engineering Path — **1111:Engineering** (`./modules/1111-assembly-line/1111-1-engineering.md`). Both paths produce the same Factory Run Pack.

## Start in 60 seconds

Five moves:

| Move | What you do | Output |
|---|---|---|
| 1. Assess | Pick all specs / some specs / no specs. | Starting point chosen |
| 2. Prepare | Fill `feature.md` and `factory-run-brief.md`; place only safe specs. | Feature + optional slots |
| 3. Setup | Run `/setup`. | Ten wired subagents |
| 4. Run | Run `/run-factory`. | Transcript + subagent outputs |
| 5. Recommend | Read seams, mark gates, write evidence. | Factory Run Pack |

These map to the steps below: **Assess** → *How many of your own specs you bring*; **Prepare** → Steps 1–3; **Setup** → Step 4; **Run** → Step 5; **Recommend** → Steps 6–7.

> **Rule of thumb:** do not reconstruct missing course sources from memory. Use only what you actually have. If a source is missing or unsafe, let `/setup` use the fallback.

![Five-step run flow: Assess, Prepare, Setup, Run, Recommend — one honest pass through the factory.](diagrams/adaptive-run-map.svg)

## How many of your own specs do you bring?

| Starting point | Use when | What you do |
| --- | --- | --- |
| **All specs** | You have a safe-to-use Final Kata spec or course artefact for all ten roles. | Fill `feature.md` and `factory-run-brief.md`, place all ten specs in `subagent-slots/`, run `/setup`, run `/run-factory`. |
| **Some specs** | You have safe specs for some roles but not all. | Fill `feature.md` and `factory-run-brief.md`, place the specs you have, run `/setup` (fills the rest from `fallback-specs/`), run `/run-factory`. |
| **No specs** | You have none, your specs hold restricted data, or you want to see the factory run first. | Fill `feature.md` and `factory-run-brief.md`, run `/setup` (fills all ten from `fallback-specs/`), run `/run-factory`. |

![Decision flow for choosing your starting point: all specs, some specs, or no specs.](diagrams/scenario-chooser.svg)

The three differ only in **provenance**: `/setup` records which slots used your own spec (`own` or `own+overlay`) and which used a fallback (`fallback`).

> **Preview first? (Destination 0.)** Read a complete worked run before your own. **1111:Destination-0** (`./modules/1111-assembly-line/1111-0-reference-run.md`) points you to the examples in `factory-template/examples/`. It also tells you what to look for. Optional here; required on the Engineering Path.

## Pipeline subagent map

Each subagent is one role running one pass. The table gives its job, its read/write contract, and the typical break to watch for when you read the seams.

![Pipeline subagent map: all ten subagents in run order, each with its responsibility, I/O contract, and typical seam break.](diagrams/pipeline-subagent-map.svg)

| # | Subagent | What it does | Reads → Writes | Watch for |
| ---: | --- | --- | --- | --- |
| 1 | Consulting / SME | Frames the opportunity — worth building? | `feature.md` → `100-opportunity-brief.md` | Vague value prop downstream can't scope |
| 2 | Product / BA | Turns the brief into behaviour and acceptance criteria | `100-*` → `200-spec.md` | Missing acceptance criteria the design can't use |
| 3 | Design | Shapes states, flows, and user risks | `200-*` → `300-design.md` | Unstated error/empty states engineering must invent |
| 4 | Architecture | Sets boundaries, constraints, source-of-truth calls | `300-*` → `400-architecture.md` | NFR budget nobody set — downstream guesses |
| 5 | Engineering | Picks the build slice, dependencies, and risks | `400-*` → `500-implementation.md` | Build plan that ignores architecture constraints |
| 6 | Data | Names metrics, events, and data-quality concerns | `400-*` → `700-data-design.md` | Metric denominator undefined — QA can't verify |
| 7 | Infra/Ops | Flags release, environment, and operational risks | `400 + 500 + 700` → `800-infra.md` | Rollback plan that doesn't match the implementation |
| 8 | Security | Checks access, data handling, and abuse scenarios | `400 + 500 + 700 + 800` → `900-security-review.md` | Data-handling rule contradicting the design flow |
| 9 | QA | Designs the test focus and names failure modes | `200 + 500 + 700 + 800 + 900` → `600-test-plan.md` | Happy-path tests that skip upstream failure modes |
| 10 | Management / Delivery | Summarises plan, dependencies, decision readiness | all prior → `1000-release-plan.md` | Release plan that ignores open human gates |

The factory accepts whatever form your Final Kata produced: a **Skill** (`.claude/skills/`), a **subagent spec** (`.claude/agents/`), or a **plain prompt**. `/setup` wraps any of them in the same overlay contract: reads, writes, human gates, done-when. The overlay is the boundary. The factory does not care which form you built, only that the subagent reads its input and writes its output.

### What to place in each slot

Match your course work to the slots. If a row is missing or unsafe, leave that slot empty — `/setup` fills it from `fallback-specs/`.

| # | Subagent | Slot file | Course source to look for |
| ---: | --- | --- | --- |
| 1 | Consulting / SME | `subagent-slots/100-consulting.md` | Opportunity Brief; Consulting/SME Role-Agent Spec |
| 2 | Product / BA | `subagent-slots/200-product.md` | Spec Package; Product/BA Role-Agent Spec |
| 3 | Design | `subagent-slots/300-design.md` | Journey Redesign Pack; Agent-Ready Handoff; Design Role-Agent Spec |
| 4 | Architecture | `subagent-slots/400-architecture.md` | Architecture Pack; Architecture Role-Agent Spec |
| 5 | Engineering | `subagent-slots/500-engineering.md` | Feature Evidence Chain; Engineering Role-Agent Spec |
| 6 | Data | `subagent-slots/700-data.md` | AI-Built Data Pipeline & Served Metric; Data Role-Agent Spec |
| 7 | Infra/Ops | `subagent-slots/800-infrastructure.md` | Cloud Operations & Support Pack; Ops Role-Agent Spec |
| 8 | Security | `subagent-slots/900-security.md` | Evidence pack; Threat-Modeling Assistant Role-Agent Spec |
| 9 | QA | `subagent-slots/600-qa.md` | Eval Pack; QA Role-Agent Spec |
| 10 | Management / Delivery | `subagent-slots/1000-delivery.md` | Proposal Pack; 90-day adoption plan; Delivery PM Role-Agent Spec |

The strongest source is a Final Kata role-agent spec — it already describes how that role behaves as a subagent. A Wide or Deep artefact works if it answers the subagent's task without guesswork. If a source needs guesswork or holds restricted data, leave the slot empty.

## Step 1 — Copy the factory template

Copy `factory-template/` into your sandbox repo. See `START-HERE.md` for the 5-step launch guide or `QUICKSTART.md` for the compact technical checklist.

You only need `SUBAGENT_ADAPTER.md` if you're fitting a Final Kata spec into a slot that expects a different contract shape. If you have no specs, skip to Step 2 — every slot stays a placeholder and `/setup` fills them all.

## Step 2 — Fill `feature.md` and frame the run

Open `feature.md` and describe one feature. Use your running-case feature when it's safe to describe without restricted data. Keep the same shape as the starter file: a title, two or three sentences about who the feature is for, and a short acceptance-criteria list.

No safe feature? Use the sample:

```markdown
# Feature for the factory run

Trial Plan Upgrade: a workspace admin on a trial plan upgrades to a paid plan
before the trial expires. The admin selects a plan, confirms billing details,
and sees the workspace upgraded.

## Acceptance criteria
- Admin sees available plans with pricing and feature comparison
- Admin selects one plan and confirms billing details
- System shows upgrade confirmation and workspace status changes from trial to paid
- At least 70% of eligible trial admins who start the upgrade flow finish it
  without support contact
```

One small-to-medium feature. The point is to watch it travel the whole line, not to ship something large.

Then open `factory-run-brief.md` and answer the Delivery framing questions:

- what decision this run should support;
- who reviews it;
- which evidence would make the run useful;
- which decisions stay human-owned;
- which line-level **Human-in-the-Loop (HITL)** handoffs (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) need a trigger, owner, evidence packet, decision options, and return path.

This starts the run with Delivery without changing the subagent order.

## Step 3 — Place your specs, if you have any

For each role you completed, copy your Final Kata spec or course artefact into the matching `subagent-slots/` file, replacing the placeholder. Use the "What to place in each slot" checklist to map your outputs to the correct slot files.

- **All specs:** fill all ten slots.
- **Some specs:** fill the slots you have; leave the rest as placeholders — `/setup` fills them.
- **No specs:** skip this step; all ten slots stay placeholders.

**Stop if** any spec or artefact holds restricted, confidential, client, personal, or production-sensitive data — leave that slot empty and let `/setup` fill it from `fallback-specs/`.

## Step 4 — Run `/setup`

In Claude Code, run `/setup`. It does three things:

1. **Wires filled slots** — copies each slot holding a real spec into `.claude/agents/`.
2. **Fills empty slots** — copies the matching `fallback-specs/` file into any slot still starting with `# INVALID PLACEHOLDER`.
3. **Runs preflight** — validates all ten agents against `PREFLIGHT.md`.

It prints a 10-row report:

```
| Subagent | Source (own / own+overlay / fallback) | ✅ / ❌ + reason |
```

The report ends with `READY` or a numbered fix list. Fix any issues and re-run `/setup` until it says `READY`.

**Not on Claude Code?** Do the same by hand: copy each filled slot to `.claude/agents/`, copy `fallback-specs/` into empty slots, and check `PREFLIGHT.md` item by item.

## Step 5 — Run `/run-factory`

In Claude Code, run `/run-factory`. It drives `feature.md` through all ten subagents in order:

`100 → 200 → 300 → 400 → 500 → 700 → 800 → 900 → 600 → 1000`

Each subagent reads its upstream file(s), writes its output to `runs/<feature-slug>/`, and the next starts. A running log lands in `runs/<feature-slug>/transcript.md`.

![Two-row role-subagent flow: one feature moving through Consulting / SME, Product / BA, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Management / Delivery.](diagrams/role-subagent-flow.svg)

### Run tracker

Use the tracker in the Engineering Path if you want a copy-and-fill table. In this guided path, track the same fields: source from `/setup` (`own`, `own+overlay`, or `fallback`), status (`pending`, `done`, or `stalled`), output file, and seam mark (`clean`, `under-supply`, `over-supply`, `missing`, or `routing`).

**Guardrails.** One pass per subagent. Default or cheaper model. No background teams, parallel workers, or recursive calls.

**Don't hand-feed context.** When a subagent asks for context it should have received, record what it needed and which upstream subagent should have carried it. Do not supply new facts. Continue only if the subagent can produce its named output from saved artefacts plus a labelled training assumption. A stall is a finding, not a failure.

**Not on Claude Code?** Use `MANUAL_RUN_PROMPTS.md`: invoke each subagent in turn, paste the upstream file, save its output, move on. Same Factory Run Pack.

## Step 6 — Read the seams and mark human gates

Walk the transcript and subagent outputs in order. Mark each handoff:

| Mark | Means |
| --- | --- |
| clean | the downstream subagent got what it needed |
| under-supply | the upstream file missed something the downstream needed |
| over-supply | the upstream dumped more than the downstream could use |
| missing | no subagent owned the handoff |
| routing | the work went to the wrong subagent |

Record **at least 3 seam findings** in `seam-ledger.md`. Each one names the two subagents, the file, and the mark. Record **at least 2 human-gate observations** in `human-gates.md`: where the line paused correctly, should have paused but continued, or continued only on a labelled training assumption.

Gate statuses: `training-open`, `hard-stop`, `missed`, `paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

## Step 7 — Write the evidence pack

Fill the remaining templates in `runs/<feature-slug>/`. In Claude Code, `/run-factory` drafts these plus `run-record.md` from the run. Read `transcript.md` and confirm or sharpen anything left generic:

| File | What it captures |
| --- | --- |
| `seam-ledger.md` | At least 3 handoff findings (from Step 6) |
| `human-gates.md` | At least 2 gate observations (from Step 6) |
| `eval-report.md` | Quality of subagent outputs versus inputs |
| `cost-log.md` | Model usage and cost |
| `risk-note.md` | Unresolved risks or constraints |
| `final-recommendation.md` | Recommendation backed by run evidence |
| `improvement-suggestions.md` | What the factory should improve before the next run |
| `run-record.md` | Structured run record (`/run-factory` drafts it; confirm and sharpen) |

For the recommendation:

![Three recommendation cards: when to choose adopt, pilot with fixes, or defer.](diagrams/recommendation-cards.svg)

| Recommendation | Use when |
| --- | --- |
| `adopt` | Coherent outputs, manageable handoff issues, known human gates. |
| `pilot with fixes` | Useful run, but one to three handoff issues must be repaired before real delivery. |
| `defer` | The run depends on invented context, unsafe input, or unresolved decisions that change the feature. |

The recommendation must cite at least one seam finding and one human gate. `improvement-suggestions.md` must convert at least one seam or gate into a proposed factory change with owner and next-run validation. A clean-looking recommendation with no evidence is not complete.

## Destination 2 — Reuse a marketplace factory (required)

You don't build every factory by hand. Once your run passes, take the *same* feature to a ready-made factory from the EPAM marketplace and compare: which parts of the line get safer or clearer once the factory is packaged, and which still need a person to decide? The runbook — time budget, the one-subagent adaptation, the blocked-access fallback, and the pass check — is **1111:Destination-2** (`./modules/1111-assembly-line/1111-2-marketplace-reuse.md`).

## Pitfalls

| Pitfall | Symptom | Do this instead |
| --- | --- | --- |
| Make the run perfect | You keep re-prompting until every subagent sounds confident. | Run one pass per subagent and record the weak handoff. |
| Invent missing context | You fill gaps with assumptions because the output looks incomplete. | Mark the gap as a seam finding and assign a next action. |
| Skip /setup | You try to run `/run-factory` without wiring the slots first. | Run `/setup` first — it fills empty slots and validates all ten agents. |
| Recommend without evidence | The recommendation says `adopt` but cites no seam finding or human gate. | Add one seam finding, one human gate, and one subagent output as evidence. |

## Assessment

![Completion strip: all three starting points — all specs, some specs, no specs — producing the same Factory Run Pack.](diagrams/scenario-completion-strip.svg)

You pass this path when your Factory Run Pack holds enough evidence for one of the three result states below.

Every passing run contains:

- All ten subagent slots wired (`own`, `own+overlay`, or `fallback`).
- `feature.md` filled.
- `runs/<feature-slug>/transcript.md` (running log) and `run-record.md` (structured run record).
- Subagent output files in `runs/<feature-slug>/`.
- `seam-ledger.md` with at least 3 findings.
- `human-gates.md` with at least 2 observations.
- `eval-report.md`, `cost-log.md`, `risk-note.md`, `final-recommendation.md`, and `improvement-suggestions.md` filled.
- A recommendation backed by run evidence and one improvement to validate on the next run.

| Pass result | Use when |
| --- | --- |
| `complete-pass` | All 10 subagent outputs exist and evidence items pass. |
| `documented-stall-pass` | At least 6 outputs exist, the run stopped at a documented hard-stop or a too-narrow subagent, and the run record explains why continuing would be unsafe or fake. |
| `incomplete-fail` | Fewer than 6 outputs, missing run record, or undocumented stop. |

The most important check: your recommendation must cite evidence from the run. A clean-looking pack with no seam finding or human gate is not complete.
