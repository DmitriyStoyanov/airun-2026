---
type: assembly-module
module_id: 1111
title: Final Assembly Line — Engineering Path
audience: engineering
last_reviewed: 2026-06-11
status: review
total_minutes: 165
tags: [assembly-line, ai-factory, capstone, engineering, subagents, seams, tokenomics]
---

# Final Assembly Line — Engineering Path

> For **Architecture, Engineering, QA, Data, Infra/Ops, and Security** roles (levels 400–900). You
> build the back of the line. This is the full capstone: wire your role-agent
> [subagents](../000-glossary.md#subagent) into one factory, run a feature through the whole SDLC end
> to end, read the seams, and commit a run pack. Non-technical specialists take the
> [Non-Engineering Path](1111-non-engineering.md).

⏱ ~165 minutes core (+ optional factory evaluation, 30 min). **By the end you can** wire ten subagent
slots into a hand-wired factory, run one feature end to end, read its seams (≥3 findings), and keep
the run inside a token budget.

You arrive with the **role-agent specs you produced as each module's Final Kata** — a
[Skill](../000-glossary.md#skill) or subagent per role, grounded to your
[running case](../000-glossary.md#running-case). No orchestration framework is required; the starter
repo is the contract. Run it in Claude Code, Cursor, Codex, or an approved chat.

---

## Theory — the line and the seams

⏱ ~20 min

> EPAM frames an [AI Factory](../000-glossary.md#ai-factory) as the delivery line, not the toolbox:
> the value shows up when one feature flows through every role end to end, not when one role's agent
> runs well alone.

**The line is the product.** Each role-agent works on its own — the consulting agent writes a brief,
the architecture agent picks a structure, the QA agent designs a test plan. None of them is a
delivery system. A delivery system is what you get when one feature travels through all of them in
order. Ten faster specialists don't move team velocity; a running line does.

![The ten subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — chained left to right, each arrow a handoff seam.](diagrams/assembly-line-subagents.svg)

**A System of Agency has seven visible parts.** This is the layer that turns role specs into a
governed workflow — and the handoff files are the learning object. You're not building an autonomous
robot; you're making the work inspectable enough to see which subagent, handoff, or gate to harden next.

| # | Part | What you can inspect |
|---|------|----------------------|
| 1 | Subagent registry | `subagent-registry.yaml` + `.claude/agents/*.md` name the ten subagents |
| 2 | Handoff graph | `handoff-map.yaml` + `CLAUDE.md` define order and read/write files |
| 3 | Context substrate | `feature.md`, subagent specs, saved upstream artefacts |
| 4 | Run protocol | `CLAUDE.md` says how to start, route, stop, and record a run |
| 5 | Human gates | `human-gates.md` records decisions the line must not make alone |
| 6 | Verification layer | `eval-report.md`, tests, critiques, policy checks, seam review |
| 7 | Telemetry / run record | `transcript.md`, `cost-log.md`, `run-record.md`, subagent outputs |

![Hub-and-spoke of the System of Agency: a central hub surrounded by its seven visible parts, each labelled with the file you can inspect.](diagrams/system-of-agency-parts.svg)

**Seams break first.** A line rarely breaks *inside* a subagent — it breaks at the **seam**, the
handoff where one subagent's output becomes the next one's input: a spec that lands with no acceptance
criteria, an NFR budget nobody set, a test for behaviour the design never described. You see it only
by following the artefact and asking *did the next subagent get what it needed, or did it improvise?*

This is why the **honest run** beats the clean demo. A demo where you quietly hand each subagent the
context the previous one should have carried proves nothing. A run that stalls because the design
agent can't start without missing acceptance criteria tells you exactly which handoff to harden
first. **A stall is a finding, not a failure.** Mark each seam: **clean**, **under-supply**,
**over-supply**, **missing** (no subagent owns it), or **routing** (wrong subagent).

![A staged demo hand-feeds context and reports every seam clean; the honest run uses saved artefacts only, stalls on missing context, and names the handoff to harden first.](diagrams/honest-vs-staged-run.svg)

![The five seam marks — clean versus the four break types under-supply, over-supply, missing, and routing — each with its one-line meaning.](diagrams/seam-marks.svg)

**Human gates stay yours.** An AI-native line is not autonomous. A **human gate** is a point where
the line pauses and you decide — cut scope, accept a risk, clarify an ambiguous requirement before
the spec hardens around a guess. A gate that should have fired and didn't is as much a finding as a
broken seam.

![What the line does versus what the human decides: the line carries work and surfaces decisions; the human cuts scope, accepts risk, and clarifies ambiguity.](diagrams/human-gates-split.svg)

---

## Factory vs vibe coding

*Vibe coding* — live, unstructured prompting until something looks right — is fine for a throwaway
prototype. It's the wrong tool for delivery, because of what it leaves out. The factory optimises the
*line*; vibe coding optimises one step. When the run stalls, the factory tells you *which handoff to
fix*; a vibe-coding session that stalls tells you nothing more than *try another prompt*.

![Vibe coding versus an AI factory across handoffs, evidence, decisions, repeatability, reviewability, and scope: vibe coding keeps each implicit with no trail, while the factory makes each explicit and inspectable.](diagrams/factory-vs-vibe-coding.svg)

The factory idea is not engineering-only — the same registry, handoffs, and gates run a non-code
deliverable (brief → spec → rollout) equally well; that's the [Non-Engineering Path](1111-non-engineering.md).
EPAM ships ready-made, production-grade factories for both on its **AI Factories Marketplace**:
[EPAM AI Factories Marketplace](PLACEHOLDER-MARKETPLACE-URL) *(URL to be added)*; the
[Hyperfactory overview](hyperfactory_overview.md) catalogues a dozen, and the optional ⭐ engine below
is one of them.

---

## Tokenomics

⏱ ~10 min

A run is not free. Every subagent call sends its context — the role spec, the upstream files, plus
every loaded skill and connected MCP definition — to the model and pays per token in and out. A
ten-subagent run is ten context loads; cost scales with **passes × context size × model tier**. Keep
the required run cheap and inspectable (full boundary in
[`factory-template/COST_GUARDRAILS.md`](factory-template/COST_GUARDRAILS.md)):

- **One pass per subagent, one feature, ten calls max.** Re-running a subagent until it looks clean
  is the fastest way to multiply cost — record the seam instead.
- **Default or cheaper model first.** Reserve a premium model for one named, human-reviewed decision.
- **Turn off MCPs and skills the run doesn't use** — each one spends tokens on its definitions before
  the first word of work.
- **`/clear` between unrelated runs, `/compact` a long one.** Watch spend with `/cost`, downshift with
  `/model`. On other runtimes: fresh session + the account usage screen.

![Run cost levers: cost is roughly passes times context size times model tier, controlled by fewer passes, a cheaper model, smaller context (disable unused MCPs and skills), and resetting often with /clear and /compact.](diagrams/run-cost-levers.svg)

> **EPAM anchor.** [EPAM DIAL](https://chat.lab.epam.com/) is a multi-model chat: pick a cheaper
> model for routine subagents and keep the premium tier for the one decision that needs it.

---

## The streamlined run

⏱ ~125 min · One feature, end to end. The run that exposes where the line breaks is the deliverable —
not a clean demo.

![The engineering flow's three lanes: inspect the golden reference run (Step 1), build and run the hand-wired factory (Steps 2–6, the required core), and the optional evaluation of an existing EPAM factory.](diagrams/three-lanes.svg)

> **The SME subagent does research, not build.** The Consulting/SME subagent (slot 100) is the line's
> researcher: it investigates the domain, users, prior art, and regulatory landscape and hands the
> build subagents a *research-grounded* brief. Keep that focus when you wire it (or take its fallback).

**Prerequisites.** The Theory and Tokenomics read. Module 020/030 vocabulary in mind. Your role-agent
files accessible. A sandbox repo you can commit to. Your running case and one small-to-medium feature
picked. Fallback specs cover roles you didn't complete, so the run always has all ten slots.

> ⚠️ Keep client-confidential material out of every spec, prompt, and artefact. Use a representative
> case if the real one carries restricted data.

**Step 1 — Inspect the reference run (~15 min).** Open
[`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/);
read `README.md`, `transcript.md`, `run-record.md`, and the outputs in run order
`100 → 200 → 300 → 400 → 500 → 700 → 800 → 900 → 600 → 1000`, then scan the evidence pack. Your run
copies the evidence shape, not the domain.

**Step 2 — Wire the line (~20 min).** Copy [`factory-template/`](factory-template/) into your repo and
follow [`START-HERE.md`](factory-template/START-HERE.md). Adapt each completed role's wrapper under
[`subagent-slots/`](factory-template/subagent-slots/) with
[`SUBAGENT_ADAPTER.md`](factory-template/SUBAGENT_ADAPTER.md). In Claude Code, run
[`/setup`](factory-template/.claude/commands/setup.md) — it copies filled slots into `.claude/agents/`,
drops fallbacks into empty slots, and runs [`PREFLIGHT.md`](factory-template/PREFLIGHT.md). Keep all
ten slots; record each source as `own`, `own+overlay`, `fallback`, or `fallback-after-gap`.

**Step 3 — Add the feature (~10 min).** Pick the running-case feature that touches the most subagents
and fill [`feature.md`](factory-template/feature.md) — two or three sentences plus acceptance
criteria. One feature, small-to-medium: the point is to watch it travel the line.

**Step 4 — Run it end to end (~30 min).** In Claude Code, run
[`/run-factory`](factory-template/.claude/commands/run-factory.md) (low-cost mode: one pass, default
model, no background teams); outside it, drive the same line by hand with
[`MANUAL_RUN_PROMPTS.md`](factory-template/MANUAL_RUN_PROMPTS.md). **Don't steer the line past its own
seams** — when a subagent asks for context it should have received, record what it needed and which
upstream subagent should have carried it; don't answer with new facts. The stall is the finding.

**Step 5 — Read the seams (~25 min).** Walk the transcript and outputs in run order; mark each handoff
(clean / under-supply / over-supply / missing / routing). Distil **≥3 seam findings** — each names the
two subagents and the file — and **≥2 human-gate observations**.

**Step 6 — Write the run pack and hand it off (~25 min).** Fill the evidence pack from the templates
in [`factory-template/runs/`](factory-template/runs/) — seam ledger, human gates, eval, cost, risk,
recommendation, run record. In Claude Code, `/run-factory` drafts these; sharpen anything generic,
then commit the whole repo.

**Optional ⭐ — Evaluate an existing EPAM factory.** After the hand-wired run, evaluate
[sdlc-factory](../000-glossary.md#sdlc-factory) with
[`star-challenge-run-on-sdlc-factory.md`](star-challenge-run-on-sdlc-factory.md) (30 min if the
environment exists; 60–90 for a first install, outside core). Don't migrate the course into it —
adapt one subagent, compare to your hand-wired run, and produce `sdlc-factory-adaptation-note.md`
recommending adopt / pilot / defer.

### What to produce

A version-controlled **Factory Run Pack** in your sandbox repo: `factory-passport.md`,
`subagent-registry.yaml`, `handoff-map.yaml`, `feature.md`, and under `runs/<feature-slug>/` the
`transcript.md`, the ten subagent output files, `seam-ledger.md`, `human-gates.md`, `eval-report.md`,
`cost-log.md`, `risk-note.md`, `final-recommendation.md`, and the run record (+ optional
`sdlc-factory-adaptation-note.md`).

### Failure modes

- **Staged as a demo, every handoff "clean."** The findings become marketing. Re-read asking *"where
  did a subagent improvise what the upstream file should have carried?"*
- **You hand-feed missing context to keep it green.** That hides the under-supply finding. Let it
  stall; continue only from saved artefacts.
- **A raw placeholder treated as a real subagent.** Use your spec or the fallback; record which.
- **Generic findings** (*"better cross-role communication"*). Force each to name the two subagents and
  the file.

### Review criteria

All items ✅ for a `complete-pass`.

| # | Criterion | | # | Criterion |
|---|-----------|---|---|-----------|
| 1 | All 10 subagent slots present | | 7 | ≥2 human gates |
| 2 | Subagent registry valid | | 8 | Eval report complete |
| 3 | Handoff map explicit | | 9 | Cost log complete |
| 4 | Feature scoped | | 10 | Risk note complete |
| 5 | Subagent outputs produced or documented stop | | 11 | Final recommendation complete |
| 6 | ≥3 seam findings | | 12 | Factory-evaluation note complete or n/a |

**Result states.** `complete-pass`: all 10 outputs exist and items 1–11 pass. `documented-stall-pass`:
≥6 outputs, stopped at a documented `hard-stop` or a contract that proved too narrow, with the run
record explaining why continuing would be unsafe or fake. `incomplete-fail`: fewer than 6 outputs,
missing run record, or undocumented stop. (A raw placeholder found at preflight is not a documented
stall — replace it first.) **Human-gate statuses:** `training-open`, `hard-stop`, `missed`,
`paused-approved`, `paused-blocked`, `recorded-open`, `n/a`.

---

## Carry-Forward

- **Artefact:** the **Factory Run Pack** — passport, registry, handoff map, feature, transcript,
  subagent outputs, seam ledger, human gates, eval, cost log, risk note, final recommendation, run record.
- **Consumer:** **your delivery team** — the team you take this back to. Its first session clones the
  factory, runs a different feature, and decides which seam to harden first.
- **Format:** a version-controlled directory at the root of the sandbox repo.

## Assessment

⏱ ~10 min

**Knowledge check.** (1) Name the seven parts of a System of Agency and a file for each. (2) Name the
five seam marks; describe an under-supply break at one handoff, citing the file the upstream subagent
should have carried. (3) Name one human gate in your line and the decision a person makes there.

**Self-reflection.** (1) Which handoff broke first, and what would close it? (2) Which one seam does
your delivery team harden first, and why this one? (3) Which token lever cut your run cost most —
model choice, one pass per subagent, `/clear`, or disabling unused MCPs and skills?

---

## Materials

| Resource | Where | Used in |
|----------|-------|---------|
| Starter repo + run-record template | [`factory-template/`](factory-template/) | Steps 1–6 |
| EPAM DIAL (multi-model chat) | [chat.lab.epam.com](https://chat.lab.epam.com/) | Tokenomics, Steps 2/6 |
| EPAM AI Maturity Program Framework | [leap.epam.com/sp/ai-maturity-program/framework](https://leap.epam.com/sp/ai-maturity-program/framework) | Theory |
| EPAM AI Factories Marketplace | [link](PLACEHOLDER-MARKETPLACE-URL) *(URL to be added)* · [Hyperfactory](hyperfactory_overview.md) | Factory vs vibe coding |
| System of Agency appendix + evaluation worksheet | [`system-of-agency-use-cases.md`](system-of-agency-use-cases.md) | Steps, ⭐ |
| sdlc-factory (optional ⭐ engine) | [README](sdlc-factory/README.md) · [INSTALL](sdlc-factory/INSTALL.md) | ⭐ challenge |
| Claude Code: [sub-agents](https://code.claude.com/docs/en/sub-agents) · [Skills](https://code.claude.com/docs/en/skills) · [cost management](https://code.claude.com/docs/en/costs) | docs | Steps 2, 4; Tokenomics |
| [OpenAI Codex CLI](https://developers.openai.com/codex/cli) · [Cursor Rules](https://docs.cursor.com/en/context) | docs | alt runtimes |

![Recap: an AI Factory is the delivery line, not the toolbox — the line is the product, the system has seven inspectable parts, seams break first, and human gates stay yours.](diagrams/assembly-line-recap.svg)
