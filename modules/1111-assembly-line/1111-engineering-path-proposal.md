---
type: module-proposal
module_id: 1111
title: Engineering Path Proposal
created: 2026-06-16
last_reviewed: 2026-06-16
status: draft
audience: engineering
related_module: 1111-assembly-line
---

# Module 1111 Engineering Path Proposal

> Authoring note: this is a proposal for splitting Module 1111. It is not yet learner-facing course content.

## Proposal in one sentence

The Engineering Path should make Architecture, Engineering, Data, Infrastructure/Ops, Security, and QA learners wire the full factory themselves, prove that every accumulated role artefact can launch as a subagent input, run one feature end to end, and commit a Factory Run Pack plus a hardening plan.

## Design stance

Module 1111 should stay one factory with two learner paths. Engineering learners take responsibility for the runtime contract: file layout, adapter fit, preflight, handoff graph, run integrity, stop conditions, cost bounds, and version-controlled evidence. Non-engineering learners use the same factory, but their path focuses on stakeholder framing, human gates, seam reading, and recommendation quality.

The split should not create two factories. Both paths use the same `factory-template/`, the same ten subagent slots, the same `handoff-map.yaml`, and the same run evidence shape. The difference is depth of ownership.

## Learner profile

**Primary audience:** Architecture, Engineering, Data, Infrastructure/Ops, Security, QA, and any learner who can work in a sandbox repo, edit Markdown/YAML, run an approved agent runtime, and commit evidence.

**Prerequisites:**

- Module 020 and Module 030 vocabulary: AI Factory, System of Agency, subagent, human gate, seam.
- At least one learner-owned role-agent spec from a role module Final Kata.
- Access to the accumulated role artefacts from Modules 100-1000, or the matching fallback specs for missing roles.
- A sandbox repo and an approved runtime: Claude Code, Cursor, Codex, or approved chat/manual mode.

**Out of scope:** production writes, secrets, client-confidential data, live deployment, parallel autonomous workers, recursive agent calls, and enterprise-wide redesign.

## Factory launch contract

The engineering path should add a required **Factory Intake Manifest** before the first run. The manifest is the missing bridge between the course portfolio and the factory runtime.

Recommended location: `factory-template/factory-intake.md`.

| Manifest field | Purpose |
|---|---|
| Factory slot | The target subagent slot: 100, 200, 300, 400, 500, 700, 800, 900, 600, or 1000. |
| Course artefact source | The learner's Final Kata spec, skill, subagent, prompt, or fallback spec. |
| Source state | `own`, `own+overlay`, `fallback`, or `fallback-after-gap`. |
| Adapter decision | How the source maps into `subagent-slots/<slot>.md` and, when used, `.claude/agents/<slot>.md`. |
| Launch status | `ready`, `needs-overlay`, `fallback-used`, `blocked`, or `not-applicable`. |
| Human-owned decisions | Decisions this slot must surface rather than decide. |
| Evidence path | The output file this slot must write under `runs/<feature-slug>/`. |

This manifest should become the first check in `PREFLIGHT.md`: every accumulated artefact is either adapted into a slot, explicitly overlaid, or replaced by a named fallback. Nothing stays as an undocumented folder of prior work.

## Proposed time budget

Target: ~165 minutes.

| Block | Time | Learner work |
|---|---:|---|
| Shared theory | 15 min | Read the line, seams, System of Agency parts, and human gates. |
| Golden reference inspection | 15 min | Inspect `factory-template/examples/meridian-cart-lookup/` and note the evidence shape. |
| Intake and wiring | 25 min | Fill Factory Intake Manifest; adapt available role-agent specs into subagent slots; mark fallbacks. |
| Preflight | 15 min | Validate registry, handoff map, placeholder removal, safe-data boundary, and output paths. |
| Factory run | 30 min | Run one feature in low-cost mode, one pass per subagent, no hand-fed missing context. |
| Seam and gate review | 30 min | Mark handoffs, record at least 3 seam findings and at least 2 human-gate observations. |
| Run pack and hardening plan | 25 min | Complete the Factory Run Pack, commit it, and name the first 3 seams to harden. |
| Assessment | 10 min | Answer retrieval questions and write the final reflection. |

## Proposed practice flow

### 1. Inspect the reference run

The learner opens the complete reference run before touching their own factory. The point is to see the expected run pack size, file order, and evidence quality:

`100 -> 200 -> 300 -> 400 -> 500 -> 700 -> 800 -> 900 -> 600 -> 1000`.

The learner records one example each of a clean handoff, an under-supply handoff, and a human gate.

### 2. Build the Factory Intake Manifest

The learner maps every accumulated artefact into the ten slots:

| Slot | Expected accumulated artefact |
|---|---|
| 100 Consulting | Opportunity brief / consulting role-agent spec. |
| 200 Product / BA | Product spec / BA role-agent spec. |
| 300 Design | Design flow / design role-agent spec. |
| 400 Architecture | Architecture decision flow / architecture role-agent spec. |
| 500 Engineering | Implementation plan / engineering role-agent spec. |
| 700 Data | Data design / data role-agent spec. |
| 800 Infrastructure/Ops | Runtime, deployment, observability, and operations role-agent spec. |
| 900 Security | Security review and governance role-agent spec. |
| 600 QA | Test strategy and evidence role-agent spec. |
| 1000 Delivery | Release, staffing, risk, and delivery role-agent spec. |

The manifest should make gaps visible before the run. A missing technical role does not block the training run; it uses the matching fallback and records that fact. A missing learner-owned role does block the claim that the learner's own portfolio launched fully.

### 3. Wire the line

The learner copies `factory-template/` into a sandbox repo, adapts every available role-agent spec through `SUBAGENT_ADAPTER.md`, and keeps every slot visible in `subagent-slots/`. The path should require the learner to check:

- no slot contains the invalid placeholder;
- every slot names its input and output file;
- every fallback is recorded in the manifest and passport;
- `subagent-registry.yaml` and `handoff-map.yaml` agree on slot names and output paths;
- the feature is small enough to run once through all ten slots.

### 4. Run preflight

Preflight should be a learning object, not a hidden script. The learner should read each failed check and fix the factory before spending model calls. Required preflight checks:

- all ten subagent slots exist;
- the Factory Intake Manifest has one row per slot;
- `feature.md` has a bounded feature and acceptance criteria;
- the safe-data boundary is stated;
- stop conditions are visible in `COST_GUARDRAILS.md`;
- the runtime path is selected: Claude Code command path, Cursor/Codex guided path, or manual prompts.

### 5. Launch the factory

The learner runs one feature end to end. In Claude Code, `/run-factory` is acceptable. In Cursor, Codex, or approved chat, the learner uses `MANUAL_RUN_PROMPTS.md` and saves each output file.

The line must run from saved artefacts. If a downstream subagent asks for context that an upstream file should have carried, the learner records an under-supply finding instead of adding fresh context. A documented stall can pass when it produces enough evidence to identify the handoff to harden.

### 6. Read the seams and gates

Engineering learners should inspect both the outputs and the runtime mechanics:

- Where did the next subagent lack required context?
- Which file carried more than the downstream subagent could use?
- Did the routing graph send a file to the wrong role?
- Which human gate fired, and which one should have fired?
- Which part of the System of Agency needs hardening first: registry, handoff graph, context substrate, protocol, gates, verification, or telemetry?

### 7. Commit the Factory Run Pack

The Engineering Path deliverable should be the full Factory Run Pack:

- `factory-intake.md`
- `factory-passport.md`
- `subagent-registry.yaml`
- `handoff-map.yaml`
- `feature.md`
- adapted subagent slots and runtime adapters
- `runs/<feature-slug>/transcript.md`
- subagent output files
- `runs/<feature-slug>/seam-ledger.md`
- `runs/<feature-slug>/human-gates.md`
- `runs/<feature-slug>/eval-report.md`
- `runs/<feature-slug>/cost-log.md`
- `runs/<feature-slug>/risk-note.md`
- `runs/<feature-slug>/final-recommendation.md`
- `runs/<feature-slug>/run-record.md`

Add one engineering-specific file: `runs/<feature-slug>/hardening-plan.md`.

The hardening plan names the first 3 fixes to make before a team bootcamp uses the factory. Each fix names the slot, file, owner, and validation check.

## Assessment proposal

Pass states should stay compatible with the current module:

- `complete-pass`: all ten outputs exist, evidence files exist, and the hardening plan names the next 3 fixes.
- `documented-stall-pass`: at least 6 subagent outputs exist, the stop condition is documented, the seam ledger explains why continuing would fake the run, and the hardening plan names the repair.
- `incomplete-fail`: fewer than 6 outputs, missing run record, undocumented stop, unrecorded fallback, or hand-fed missing context.

Engineering-specific review criteria:

| # | Criterion |
|---|---|
| 1 | Factory Intake Manifest maps all ten slots to course artefacts or fallbacks. |
| 2 | No invalid placeholder reaches the first model call. |
| 3 | Registry, handoff map, and output paths agree. |
| 4 | The run uses one feature and one pass per subagent. |
| 5 | At least 3 seam findings name the two slots and the file. |
| 6 | At least 2 human-gate observations name the decision owner. |
| 7 | Cost log names model tier, pass count, and any premium-model exception. |
| 8 | Hardening plan names 3 concrete repairs before team use. |

## Changes needed in the current module

1. Keep the current theory as the shared theory for both paths.
2. Add a path chooser after the opening context:
   - Non-Engineering Path: read, launch, interpret, recommend.
   - Engineering Path: intake, wire, preflight, run, harden.
3. Move the current full practical flow under the Engineering Path with the 165-minute budget.
4. Add `factory-template/factory-intake.md` and reference it from `PREFLIGHT.md`, `factory-passport.md`, and the run record template.
5. Keep Lane 2 as optional for the Engineering Path; non-engineering learners can read the comparison but should not need to install the optional engine.
6. Update the Final Assembly Line summary (**1111:Summary**, curriculum repo: `./modules/1111-assembly-line/1111-summary.md`) so the two paths, budgets, and deliverables match the module body.
