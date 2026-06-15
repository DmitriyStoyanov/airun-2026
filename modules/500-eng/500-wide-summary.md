---
type: module-summary
module: 500-eng
track: wide
prerequisites: [10, 20, 100, 200, 300, 400]
time_minutes: 60
last_reviewed: 2026-06-15
---

## What this Wide track is about

Two engineers run the same AI-assisted task and use about the same amount of AI. The difference that matters comes afterwards: can anyone outside the engineer's head reconstruct what happened — what the AI was told, what was checked, against what? One engineer leaves that trail; the other does not. This track gives you the vocabulary and the questions to act on AI-assisted code without writing it yourself: scheduling it, selling it, securing it, testing it, deploying it, or building the next feature on top of it. The one durable anchor is *AI-assisted work is only trustworthy if someone outside the author's head can reconstruct what was checked, by whom, against what.* This track is for every non-engineering role on a delivery team — PROD/BA, design, architecture, QA, data, infrastructure, security, delivery, management.

## What you'll learn

- Distinguish a hot, warm, and cold context layer, and name the staleness risk each one carries.
- Identify when a rule file is missing, stale, or contradicts the repo, and explain the cost.
- State why writing a brief before asking the AI to build anything produces better, more auditable output.
- Pick the model tier (fast / mid / capable) appropriate to the task at hand, and explain why the most capable model is not always the right one.
- Apply the four cross-role review lenses — behaviour preservation, hidden assumptions, drift from spec or architecture, confirmation without evidence — when reading any AI-assisted change, ticket update, or status report.
- Distinguish a workstation hook from a CI required check, and explain why only one is enforcement.
- Match the provenance an AI-assisted PR carries to what the change can break.
- Ask your own codebase grounded, source-backed questions with approved tools, and tell a useful answer (sources, honest gaps, conflicts flagged) from a decorative one.
- Recognise the difference between a supervised AI session (a human watching throughout) and an async one (the agent works alone), and calibrate review depth accordingly.
- Ship a small log-summariser CLI end-to-end without writing code by hand — first as a supervised loop, then as an agent replay — and produce `by-hand-vs-agent.md` naming where the agent saved time and where it went wrong.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| [PR (pull request)](../000-glossary.md#pr-pull-request) | The unit of work Engineering submits for review before it merges into the main codebase. |
| [repo](../000-glossary.md#repo) | The folder of code under version control — usually GitHub or GitLab — and the single source of truth for the team's work. |
| [spec](../000-glossary.md#spec) | The written acceptance criteria the code must satisfy; the ground truth tests are written against. |
| [CI / CI/CD](../000-glossary.md#ci-cd) | Continuous Integration / Continuous Deployment — automated checks that run on every push, on a shared server rather than one workstation. |
| [ADR](../000-glossary.md#adr-architecture-decision-record) | Architecture Decision Record — a short document capturing one architectural choice and the reasoning behind it. |
| [context](../000-glossary.md#context) | The set of files, instructions, and reference material an AI tool reads before it writes code or answers a question. |
| [rule file](../000-glossary.md#rule-file) | A repo-specific instruction file an AI tool reads automatically — `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `copilot-instructions.md`. |
| [hot / warm / cold context](../000-glossary.md#layered-context) | The three context layers — always-loaded, loaded by task, loaded on demand for history. |
| [model tier](../000-glossary.md#model-tier) | A category of AI model defined by speed, cost, and capability — every major provider offers a fast, mid-range, and capable tier. |
| [supervised vs async agent](../000-glossary.md#supervised-vs-async) | Two modes of AI work — a human watches each step (supervised) or the agent works in the background and returns a result (async). |
| [skill](../000-glossary.md#skill) | A packaged procedure an AI agent follows on demand — defined once, invoked repeatedly. |
| [MCP (Model Context Protocol)](../000-glossary.md#mcp) | A standard way to connect an AI tool to a live system so it reads current data instead of a pasted copy. |
| [provenance](../000-glossary.md#provenance) | The record of where work came from and how it was produced — model, context, verification, human decisions. |
| [hook vs CI required check](../000-glossary.md#hook-vs-ci) | A hook runs on the engineer's workstation; a CI required check runs server-side and applies to every change regardless of tool. |

## Core claims

1. Trustworthy AI work is reconstructable by someone else — the shared vocabulary exists so any role can tell what was checked, by whom, against what, without taking the author's word for it.
2. Context is infrastructure, not a prompt — what the AI has loaded before it starts shapes its output more than how the request is phrased.
3. A written brief before any code gives you something concrete to check the output against; without one, the only review question available is "does this look right?", and AI output almost always looks right on the surface.
4. Hooks help, CI required checks enforce — a control on one workstation breaks the moment someone switches tools, and provenance scales with what the change can break.
5. Independent verification is workflow, not a tool feature — tests generated in the same session as the implementation share its blind spots, and the question is who wrote the tests against what, not which framework was used.
6. A useful repo answer cites files and lines, names what it could not verify, and flags conflicting evidence — a confident summary with no sources is a hypothesis, not a finding.
