---
type: assembly-worksheet
module_id: 1111
title: System of Agency Worksheet
created: 2026-06-18
last_reviewed: 2026-06-25
status: review
tags: [assembly-line, system-of-agency, worksheet, sdlc-factory]
---

# System of Agency Worksheet

Use this worksheet when you need to compare a hand-wired factory with an existing factory implementation. It keeps the comparison grounded in inspectable parts instead of tool preference.

## Scenario A - Hand-Wired Factory Run

Use this for the required Engineering Path in Final Assembly Line (**1111:Assembly**, curriculum repo: `./modules/1111-assembly-line/1111-assembly-line.md`). You assemble the factory from the starter repo, run one feature, and commit the Factory Run Pack.

| System part | What to inspect | Evidence to save |
|---|---|---|
| Subagent registry | Do all ten role subagents exist and name their source? | `subagent-registry.yaml`, subagent headers |
| Handoff graph | Does each role write the file the next role reads? | `handoff-map.yaml`, orchestrator rule file |
| Context substrate | Does the Delivery frame, feature, and source pack give the line enough safe context? | `factory-run-brief.md`, `feature.md`, role specs, fallback notes |
| Run protocol | Can another learner repeat the route without guessing? | `START-HERE.md`, `PREFLIGHT.md`, transcript |
| Human gates / **Human-in-the-Loop (HITL)** handoffs (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) | Where does the line pause for a person, and how does the decision return to the run? | `factory-run-brief.md`, `human-gates.md` |
| Verification layer | How does the run prove useful output instead of fluent output? | `eval-report.md`, seam review |
| Telemetry / run record | Can a reviewer see what happened and what it cost? | `transcript.md`, `cost-log.md`, `run-record.md` |

## Scenario B - Marketplace Factory Reuse (Destination 2)

Use this at the required **Destination 2**, after your hand-wired run, to evaluate a marketplace factory (we recommend `sdlc-factory`). The question is not "which tool is better?" The question is: *which System of Agency parts become safer, clearer, or harder to inspect when the factory is packaged?*

| System part | Compare | Write in the adaptation note |
|---|---|---|
| Subagent registry | How does the packaged engine name roles and stand-ins? | Which learner subagent maps cleanly, and which one needs rewriting |
| Handoff graph | Can you see the route from requirement to delivery evidence? | One handoff that becomes clearer, and one that becomes less visible |
| Context substrate | Where does the engine expect project knowledge to live? | Which guide, context file, or source bundle you had to create |
| Run protocol | What command or skill starts the run, stops it, and resumes it? | The exact start command and one stop condition |
| Human gates / HITL handoffs | Which decisions stay with a person, and how does each decision return to the run? | One gate the engine surfaces and one return path you still need to add |
| Verification layer | What checks or reviews does the engine produce? | Whether evidence improved, weakened, or stayed the same |
| Telemetry / run record | What run trace can a team review later? | The saved transcript, output folder, or missing record |

## Recommendation Rule

Use one of three outcomes:

| Outcome | Use when |
|---|---|
| `adopt` | The packaged factory preserves the hand-wired evidence shape and reduces manual wiring risk. |
| `pilot with fixes` | The packaged factory is useful, but one to three handoffs, gates, or evidence records need hardening first. |
| `defer` | The packaged factory hides too much of the run, needs unsafe context, or cannot produce reviewable evidence for this feature. |

Write the result in `runs/<feature-slug>/sdlc-factory-adaptation-note.md`.
