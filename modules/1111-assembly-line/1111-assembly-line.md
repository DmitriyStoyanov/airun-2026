---
type: assembly-module
module_id: 1111
title: Final Assembly Line
created: 2026-05-29
last_reviewed: 2026-06-11
status: review
prerequisites: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
consumes_from: [010, 020, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
carries_forward_to: []
total_minutes: 165
---

# Final Assembly Line

> *From the EPAM AI Run program team:*
> *This is the integration capstone of the AI Run 2026 bootcamp. You arrive with a role-agent spec from each role module you completed, wire them into one factory, and run a single feature through the whole line end to end. The honest run that exposes where the line breaks is worth more than a clean demo that proves nothing.*

The capstone has **two paths — pick the one that fits your role.** Both wire your role-agent
[subagents](../000-glossary.md#subagent) into one [AI Factory](../000-glossary.md#ai-factory) and run
one feature through it end to end; they differ in depth.

- **[Non-Engineering Path](1111-non-engineering.md)** — Consulting, Product, Design, Delivery
  (100 / 200 / 300 / 1000). ~85 min. Read a finished run, then launch one task from your own spec.
  Plain-language, no code.
- **[Engineering Path](1111-engineering.md)** — Architecture, Engineering, QA, Data, Infra/Ops,
  Security (400–900). ~165 min. Wire all ten subagents, run a feature end to end, read the seams, and
  commit a Factory Run Pack.

Everything you run lives in the starter repo, [`factory-template/`](factory-template/) — a 5-step
guide in [`START-HERE.md`](factory-template/START-HERE.md), a non-developer guide in
[`QUICKSTART.md`](factory-template/QUICKSTART.md). No orchestration framework is required; run it in
Claude Code, Cursor, Codex, or an approved chat. Module 020 and 030 give the AI Factory vocabulary.

**Optional deep-dives.** [Hyperfactory overview](hyperfactory_overview.md) — the production framework
your hand-wired line is a scale model of. [System of Agency worksheet](system-of-agency-use-cases.md)
— the operational and evaluation worksheet. [Evaluate sdlc-factory](star-challenge-run-on-sdlc-factory.md)
— the optional ⭐ existing-factory evaluation.
