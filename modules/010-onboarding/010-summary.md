---
type: module-summary
module: 010-onboarding
track: foundation
prerequisites: []
time_minutes: 65
last_reviewed: 2026-06-15
---

# Module 010 — Onboarding (Summary)

## What this module is about

Module 010 is the on-ramp. It sets the program goal — EPAM AI SDLC Maturity Level 3 (Frontier) — explains how the self-study course is built (Foundation → 10 role modules → Assembly Line, with a Wide path for every role and a Deep path for one), and walks you through the four tool setups every later kata depends on. You produce your first carry-forward artefact, the **Onboarding Baseline** (`onboarding.md`), which captures your identity, an honest L1 / L2 / L3 reading of your team across the AI Maturity Matrix, what you expect from the course, your verified tool setup, and the running case you keep across every module. Audience: every delivery role, any starting maturity.

## What you'll learn

- Read the AI Maturity Matrix and score your team at L1, L2, or L3 across its five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, DAU).
- Identify which parts of a role module belong to the Wide path and which to the Deep path, and pick the one role you take Deep.
- Choose one running case — your project, or one of Cases A / B / C — and keep it across every module.
- Set up and verify the four mandatory tools: a chat assistant (DIAL), an IDE with a coding agent, Claude via CodeMie, and a DIAL API key.
- Match each tool to the right tier — Personal, Client, or Company — before putting any data into it.
- Produce the Onboarding Baseline as `onboarding.md`, your first carry-forward artefact for Modules 020 and 1111.
- Run the kata habit at the right cadence — roughly one kata per working day plus one longer practical session per week.

## Key concepts & vocabulary

| Term | One-line meaning |
|------|------------------|
| [AI Maturity Matrix](../000-glossary.md#ai-maturity-matrix) | EPAM's L1 / L2 / L3 × 5-dimension model for placing a team's AI delivery maturity; the program goal is L3 (Frontier). |
| L1 / L2 / L3 | Foundation / AI-assistant / AI-native — the three maturity levels; at L3, humans write and review specs and agents draft and execute under checkpoints. |
| [Wide path](../000-glossary.md#wide-path) | Cross-role literacy — read, evaluate, and hand off the artefacts every role produces; you do this for all 10 roles. |
| [Deep path](../000-glossary.md#deep-path) | Specialist depth in one role — produce and defend its L3 artefacts; you do this for exactly one role. |
| [Kata](../000-glossary.md#kata) | A short timed exercise (15 min Wide, 30 min Deep) that ends in a saved artefact, not a closed chat. |
| [Final Kata](../000-glossary.md#final-kata) | The runnable agent / Skill spec that ends every role module; the ten chain into one AI Factory in Module 1111. |
| [Running case](../000-glossary.md#running-case) | The single scenario you keep across every module — your project, or one of the reference cases A / B / C. |
| [Carry-forward artefact](../000-glossary.md#carry-forward-artefact) | A named, formatted file a module produces that a later module consumes as input. |
| LLM | The model itself — drafts, reasons, signals tool calls; it cannot execute calls, persist memory, or take action without a harness. |
| [Agent harness](../000-glossary.md#agent-harness) | The scaffolding (context, tools, files, stopping rule) that turns an LLM into something that can do work. |
| [Agent](../000-glossary.md#agent) | An LLM plus a harness, specialised to a job, with a written spec for context, tools, and what good output looks like. |
| Context | Everything an agent reads before it acts — the conversation, loaded files, rule files, and prior tool outputs. |
| [Skill](../000-glossary.md#skill) | A reusable, named instruction pack a harness loads on demand for a category of task. |
| Specification (spec) | The written document that defines what an agent should do — the durable memory for AI work, not the chat log. |
| Tool tier | Personal / Client / Company — the three buckets that decide what data a tool may touch. |

## Core claims

1. The program goal is EPAM AI SDLC Maturity Level 3 (Frontier) — AI is part of how the team delivers, not a tool a few people use on the side.
2. The course is T-shaped: you do the Wide path for all 10 roles and the Deep path for exactly one — the role closest to your daily work.
3. Each module produces one named carry-forward artefact in a defined format that a later module consumes as input; Module 1111 wires the ten Final Kata specs into one runnable AI Factory.
4. At L3, the file is the memory, not the chat — the AI drafts the artefact, you hand-edit the `.md`, and you feed the edited file back as the AI's source of truth.
5. You keep one running case across every module so artefacts compound; switching cases mid-course breaks the chain.
6. Tier 1 personal tools (Claude Code, Cursor, Copilot on personal subscriptions) are training-only — never put client or customer data into them; real project work runs only on Tier 2 (client) or Tier 3 (EPAM: DIAL, CodeMie, ELITEA) infrastructure.
