---
type: module-summary
module: 1111-assembly-line
track: foundation
prerequisites: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
time_minutes: 165
last_reviewed: 2026-06-15
---

# Final Assembly Line — Summary

## What this module is about

Every role module ends with a role-agent spec — a consulting brief-writer, an architecture agent, a QA test-planner. On their own, ten faster specialists don't move team velocity. This capstone wires those specs into one [AI Factory](../000-glossary.md#ai-factory) and runs a single feature through the whole line end to end, so you stop optimizing individual steps and start delivering through a running line. The lesson is that a line breaks at its **seams** — the handoffs between agents — not inside any one agent, and the honest run that stalls on a missing handoff teaches more than a clean demo that proves nothing. You pick one of two paths by role: a ~85-min Non-Engineering Path (Consulting, Product, Design, Delivery) that reads a finished run and launches one task by hand, or a ~165-min Engineering Path (Architecture through Security) that wires all ten subagents and commits a Factory Run Pack.

## What you'll learn

- Wire ten role-agent [subagent](../000-glossary.md#subagent) slots into one hand-wired factory from the `factory-template/` starter repo
- Run one feature end to end through the line — in Claude Code, Cursor, Codex, or an approved chat, no orchestration framework required
- Read a run's seams and mark each handoff clean, under-supply, over-supply, missing, or routing
- Identify the human gates a line must pause for — cut scope, accept a risk, clarify an ambiguous requirement — and spot a gate that should have fired and didn't
- Produce ≥3 seam findings and ≥2 human-gate observations that each name the two agents and the file
- Keep a run inside a token budget by controlling passes, model tier, and context size
- (Non-engineering) Read a finished factory run and explain it to a stakeholder, then launch one task from your own spec
- (Optional ⭐) Evaluate the existing EPAM [sdlc-factory](../000-glossary.md#sdlc-factory) engine and recommend adopt, pilot, or defer

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [AI Factory](../000-glossary.md#ai-factory) | The delivery line itself — one feature flowing through every role end to end, not the toolbox any single agent uses. |
| [Subagent](../000-glossary.md#subagent) | A focused AI worker with one job, one input, and one output; the ten role-agents you wire are subagents. |
| The line is the product | The value appears when a feature travels through all roles in order, not when one role's agent runs well alone. |
| System of Agency | The seven inspectable parts that turn role specs into a governed workflow — registry, handoff graph, context, run protocol, human gates, verification, telemetry. |
| Seam | A handoff where one agent's output becomes the next one's input; the place a line breaks first. |
| Seam marks | The five labels for a handoff: clean, under-supply, over-supply, missing (no agent owns it), routing (wrong agent). |
| [Human gate](../000-glossary.md#hitl-gate) | A point where the line pauses and a person decides — cut scope, accept risk, clarify ambiguity. |
| Honest run | A run driven only from saved artefacts, allowed to stall where context is missing — the opposite of a hand-fed clean demo. |
| Vibe coding | Live, unstructured prompting until something looks right; fine for a throwaway prototype, wrong for delivery because it leaves no trail. |
| Tokenomics | The cost model of a run: cost scales with passes × context size × model tier. |
| Factory Run Pack | The version-controlled deliverable — passport, registry, handoff map, feature, transcript, ten outputs, seam ledger, gates, eval, cost log, risk note, recommendation, run record. |
| [Hyperfactory](hyperfactory_overview.md) | EPAM's production framework (five pillars) that your hand-wired line is a scale model of. |
| [sdlc-factory](../000-glossary.md#sdlc-factory) | An installable EPAM factory engine, used in the optional ⭐ evaluation challenge. |

## Core claims

1. A delivery system is a feature traveling through all ten roles in order — ten faster specialists working alone don't move team velocity.
2. A line rarely breaks inside an agent; it breaks at the seam, the handoff where the next agent didn't get what it needed and improvised.
3. An honest run that stalls on a missing handoff names exactly which seam to harden first; a staged demo where every handoff reads "clean" proves nothing.
4. A stall is a finding, not a failure — and a human gate that should have fired and didn't is as much a finding as a broken seam.
5. An AI-native line is not autonomous: it carries work and surfaces decisions, but a person cuts scope, accepts risk, and clarifies ambiguity.
6. A run is not free — cost scales with passes × context size × model tier, so one pass per agent, a cheaper default model, and a smaller context keep it cheap and inspectable.
