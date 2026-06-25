---
type: assembly-destination
module_id: 1111
title: Destination 2 — Reuse a Marketplace Factory
created: 2026-06-18
last_reviewed: 2026-06-25
status: review
tags: [assembly-line, sdlc-factory, marketplace, evaluation, destination-2]
---

# Destination 2 — Reuse a Marketplace Factory

Destination 2 is required.

After your hand-wired or guided run passes, take the same feature to the EPAM [AI Assets Marketplace](https://leap.epam.com/ai-assets-marketplace?tab=factories). Pick one ready-made factory (recommended: **sdlc-factory**) and compare it with your own line.

You are not trying to prove the marketplace factory is "better." You are checking a narrower question: does a packaged factory make the same System of Agency evidence safer, clearer, or harder to inspect?

The steps below use `sdlc-factory` as the worked example, but you may use any approved marketplace factory.

## Goal

Compare your hand-wired run with a marketplace factory (we recommend `sdlc-factory`), adapt one role subagent, and recommend `adopt`, `pilot with fixes`, or `defer`.

![The Destination 2 arc: the same feature run two ways — your hand-wired run and a marketplace factory — compared across the seven System of Agency parts, then one subagent adapted and a recommendation of adopt, pilot with fixes, or defer.](diagrams/marketplace-comparison.svg)

## Time

| Situation | Budget |
|---|---:|
| Environment already has the plugin host and marketplace access | ~30 min |
| First-time install or access setup | 60-90 min |

Do not let install or access setup become the main work. If a full run is blocked, a documented evaluation of the factory you chose — its System of Agency parts mapped from its docs and compared with your run — still completes this destination; record `evaluated-without-run - access/setup` in `sdlc-factory-adaptation-note.md`.

## Before you start

You need:

- a completed Factory Run Pack from your hand-wired or guided run (Destination 1);
- one small feature already used in that run;
- one role-agent spec you are allowed to adapt;
- access to an approved plugin host;
- the System of Agency worksheet: **1111:SoA-Worksheet** (`./modules/1111-assembly-line/1111-system-of-agency-worksheet.md`).

Do not use client-confidential material, secrets, production data, credentials, or live writes.

## Steps

### 1. Install or confirm access

Use the local install note `sdlc-factory/INSTALL.md`.

If you cannot install within the time budget, stop here and record the access blocker.

### 2. Map the System of Agency parts

Open Scenario B in the System of Agency Worksheet (`./modules/1111-assembly-line/1111-system-of-agency-worksheet.md`). Fill one row per System of Agency part:

- what the hand-wired run made visible;
- what `sdlc-factory` makes visible;
- what becomes safer, weaker, or harder to inspect.

### 3. Adapt one subagent

Choose one role-agent spec from your required run. Copy only the rules needed for the role, not the whole run pack. The adaptation is enough when the packaged engine can use the role's rules without asking you to restate the full module.

Record:

- source role;
- rule or guide location;
- what transferred cleanly;
- what needed rewriting;
- what human gate must stay explicit.

### 4. Run one bounded pass

Use the same feature as your required run. Keep the boundary:

- one feature;
- one pass;
- default or cheaper approved model;
- no background agent teams;
- no live writes;
- stop when the engine needs unsafe or missing context.

### 5. Write the adaptation note

Save `runs/<feature-slug>/sdlc-factory-adaptation-note.md` with this shape:

```markdown
# sdlc-factory Adaptation Note

Feature:
Destination 1 run result: complete-pass / own-sources-pass / template-pass / documented-stall-pass

## System of Agency comparison
| Part | Hand-wired evidence | sdlc-factory evidence | Change |
|---|---|---|---|

## One subagent adaptation
- Source role:
- What transferred:
- What needed rewriting:
- Human gate preserved:

## Risks and constraints
- Customer repository risk:
- Data or access risk:
- Evidence gap:

## Recommendation
adopt / pilot with fixes / defer

Reason:
Next action:
```

## Pass check

Destination 2 is complete when the adaptation note names:

- all seven System of Agency parts;
- one subagent adaptation;
- one preserved human gate;
- one risk or constraint;
- one recommendation backed by evidence.
