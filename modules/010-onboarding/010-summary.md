---
type: module-summary
module: 010-onboarding
track: foundation
prerequisites: []
time_minutes: 65
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 010 — Onboarding · Summary

## In a nutshell

The program has one goal: move your team from occasional AI use to AI-native delivery — EPAM AI SDLC Maturity Level 3, where a human writes and reviews the spec and agents draft and execute under checkpoints. This first module sets that goal, gets your tools working, and has you pick a running case. The anchor for the whole course: **you build one delivery system, one artefact at a time** — each module produces a named file the next module opens, and Module 1111 wires them into one pipeline. Onboarding is the first artefact in that chain, and it's for every delivery role at any starting level.

## Where this sits

- **What it covers.** The program goal and how the self-study course is built (Theory plus Practice, Wide plus Deep), the six words that recur in every module (LLM, harness, agent, context, skill, spec), the kata habit, the carry-forward chain, tool setup, and an honest maturity baseline.
- **Who it's for.** All ten delivery roles, at any starting maturity — this is the shared front door before the role modules.
- **Where it sits in the program.** The first of three foundation modules (010 → 020 → 030), ahead of the ten role modules (100–1000) and the 1111 Assembly Line. It has no Wide/Deep split and no Final Kata; it ends in one mandatory artefact, the Onboarding Baseline.
- **The shift it sets up.** From AI helping you in a side chat (L2) to AI being part of how the team delivers, with specs, reusable agents, and tracked outcomes (L3).

## Why this matters for you

This is the module that makes every later module add up instead of being ten disconnected exercises. The choices you lock in here — your Deep role, your one running case, your verified tools — are what let your artefacts compound into a working AI Factory by the end. Skip the setup or switch your case mid-course and the chain breaks; do it once, here, and the rest of the program builds cleanly on top.

![L2 today versus L3 by the end of the program, compared across four rows: how AI shows up, the deliverable, what gets reused, and how it's tracked](diagrams/summary-l2-vs-l3.svg)

## Topic recap

The Theory runs in seven short topics — here's each in brief.

- **The program goal and course structure (§1.1).** The goal is a named level — EPAM AI SDLC Maturity Level 3. The course is T-shaped: you do the Wide path for all ten roles to read and hand off across them, and the Deep path for the one role closest to your day job. It runs in three parts — Foundation (010/020/030), ten role modules (100–1000), then the 1111 Assembly Line — about 40 hours in total.
- **What "agent" means (§1.2).** Six terms recur everywhere: the LLM is the model that reasons and drafts; the harness is the scaffolding that lets it act; an agent is an LLM plus a harness with a written spec; context is everything it reads before acting; a skill is a reusable instruction pack; a spec is the document that defines what it should do. Each role module's Final Kata is the spec of one such agent.
- **How a module is built (§1.3).** Every role module is Theory (what you need to know, split Wide and Deep) plus Practice (what you produce). Practice is three kata types — Wide (15 min), Deep (30 min), and the Final Kata (~60 min) — and katas chain, each one's output feeding the next. Beneath it all is the L3 delivery loop: a human writes and reviews the spec, agents draft and execute under checkpoints.
- **The kata habit (§1.4).** A kata is a short timed exercise that ends in a saved artefact, not a closed chat — roughly one a working day. Trust in a tool comes from using it and seeing where it drifts, not from reading about it. Use your own client scenario as input where you can; otherwise use a reference case, and never put client data into an unapproved tool.
- **Carry-forward and the running case (§1.5).** A carry-forward artefact is the one reusable file a module produces that a later module consumes — Module 100's Opportunity Brief becomes Module 200's input. For the chain to cohere, every module works the same running case, which you choose once here. The file is the memory, not the chat: AI drafts, you hand-edit the `.md`, then feed the edited file back.
- **Tooling and client-data care (§1.6).** Four tools are the only mandatory setup before Module 020 — a chat assistant (DIAL), an IDE with a coding agent, Claude via CodeMie, and a DIAL API key (request that first; the grant can take days). Tools sit in three data tiers: Tier 1 personal is training-only and never client data, Tier 2 client and Tier 3 company (EPAM) are for real work.
- **Baseline and cadence (§1.7).** Record where your team sits today across the five AI Maturity Matrix dimensions — score the team, not yourself, and be honest, not aspirational. Hold a cadence of roughly one kata a working day plus one longer session a week to keep the program on its ~40-hour track.

![The carry-forward chain: foundation modules 010/020/030, then ten role modules producing role-agent specs, then the 1111 Assembly Line, all sharing the running case picked in 010](diagrams/summary-carry-forward-chain.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [AI Maturity Matrix](modules/000-glossary.md#ai-maturity-matrix) | The L1/L2/L3 model across five dimensions you score your team against. |
| L1 / L2 / L3 | Foundation (occasional individual use) / AI-assistant (helps individuals) / AI-native (part of how the team delivers). |
| [EPAM DIAL](modules/000-glossary.md#epam-ai-dial) | EPAM's multi-model chat platform — the default chat assistant for katas. |
| [CodeMie](modules/000-glossary.md#codemie) | EPAM's coding-assistant platform; you route Claude through its proxy for agentic work on files. |
| DIAL API key | A credential to call DIAL-routed models from scripts; request it via the EPAM Support Portal. |
| [AI Factory](modules/000-glossary.md#ai-factory) | The operating model the role-agent specs run inside — assembled in Module 1111. |
| [Final Kata](modules/000-glossary.md#final-kata) | The ~60-min exercise ending each role module: a runnable spec for that role's agent. |

## Key takeaways

1. Do the Wide path for all ten roles and the Deep path for exactly one — pick the role closest to your daily work.
2. Choose one running case now and keep it across every module; switching mid-course breaks the artefact chain (take Case A if you're unsure).
3. The file is the memory, not the chat — let AI draft, hand-edit the `.md`, then feed the edited file back as the source of truth.
4. Tier 1 personal tools are training-only and never see client data; real project work runs on Tier 2 (client) or Tier 3 (EPAM) infrastructure.
5. Score your team's maturity honestly today, not aspirationally — that "before" reading is what the bootcamp measures your team against later.
