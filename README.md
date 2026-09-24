# AI-Native SDLC Bootcamp — Learner Materials & AI Tutor

This repository holds the learner-facing modules of the AI-Native SDLC Bootcamp **and** doubles as a
personalized **AI tutor** that teaches them. Open the folder with your coding agent and it adapts the
course to your role and experience — speaking in the voice that fits your role, grounding every answer
in the curriculum, and coaching you through the hands-on katas.

> **What's owned where.** `modules/` and `inspirational_sessions/` are read-only mirrors, synced from
> an upstream `curriculum` repo and overwritten on each sync — don't edit them; changes belong
> upstream. This README and the tutor files (`tutor/`, `CLAUDE.md`, `AGENTS.md`, `.cursor/`) are owned
> here. Your personal profile at `.tutor/profile.md` is local to you and git-ignored.

---

## Use it as your AI tutor

### Start in 30 seconds

1. **Open this folder in your coding agent** — Claude Code, Cursor, Codex, Copilot, Gemini CLI, ….
2. **Say hi, or run `/setup`.** On a first session the tutor introduces itself and runs a short
   four-question interview (name, role, experience, running case), then saves your **profile** to
   `.tutor/profile.md`. It loads automatically every session afterwards, so the tutor remembers you and
   recalls where you left off.
3. **Then just ask** — or use the commands below.

### Commands

| Command | What it does |
|---------|--------------|
| `/setup` | Interview you and create/update your learner profile. |
| `/tutor` | Start or resume a session — recalls where you left off, suggests the next step, and walks you through the module's Wide and Deep stages. |
| `/explain <topic>` | Explain theory or answer a question, grounded in the modules and cited. |
| `/kata <which>` | Coach you through a kata — it won't solve it for you. |
| `/diagram <concept>` | Show a concept as a diagram — the module's own if it has one, otherwise a new one drawn from the cited text. |
| `/deck <module or topic>` | Build a slide deck of curriculum material — a single HTML file you can present or print to PDF. |

Slash commands work in **Claude Code** and **Cursor**. On other agents, just ask in plain language
("explain the Deep theory in module 500", "show me the ADR lifecycle as a diagram", "make me a deck
of the module 400 Wide theory", "where should I go next?") — the same behaviors apply.

### How it teaches

- **Grounded:** answers come from `modules/`, with the file and section cited so you can verify.
- **Adaptive:** it scaffolds to your level — more worked detail for beginners, more Socratic for advanced.
- **Coaches, doesn't solve:** in a kata it keeps you inside the time cap and your running case, and you
  produce the saved artefact — not the chat.
- **Honest:** it flags uncertainty instead of guessing, and will sometimes ask you to explain a concept
  back, since recalling it yourself is how it sticks.
- **Visual on request:** diagrams and slide decks of the curriculum, cited like any answer and saved
  to `.tutor/visuals/` (local, git-ignored). They cover course material, not your kata answers or
  team demo decks.

### A typical rhythm

1. **First time:** `/setup`.
2. **Each module:** `/tutor` to resume → `/explain` the theory → `/kata` to practice (it coaches; you
   produce the artefact).
3. **When unsure where to go:** `/tutor` — it picks up the in-progress module or suggests the next one.

Your profile carries over between tools, so you can switch between Claude Code and Cursor freely.

---

## How the curriculum is organized

Everything lives under `modules/`. Open a module's `NNN-index.md` first — it's the entry point and the
authoritative description of that module.

**Foundation — everyone, in order:**
- `010-onboarding/` — how the bootcamp works; set up tools and choose your running case.
- `020-fundamentals/` — AI-native SDLC fundamentals.
- `030-ai-factories-and-epam/` — AI factories and the EPAM context.

**Role modules — pick your role (numbered sparsely):**
`100-consulting-sme/`, `200-pm-ba/`, `300-design/`, `400-arch/`, `500-eng/`, `600-qa/`, `700-data/`,
`800-infra-oper/`, `900-security/`, `1000-management/`.

**Assembly:**
- `1111-assembly-line/` — composes the per-role Final Kata outputs into one pipeline.

**Shared references:**
- `000-glossary.md` — canonical terminology. Prefer these definitions.
- `001-reference-cases.md` — the standard practice projects (Case A/B/C) the katas build on.

The course is **T-shaped**: you build Wide literacy across all ten roles, and Deep capability in the one
role that matches your day job. You do Wide for every role; Deep for exactly one.

## Program sessions

`inspirational_sessions/` holds a summary of each weekly AI/Run Mission 2026 session — what was
presented, what was decided, and the dates that gate the program. Each session gets a directory
(`inspirational_session_1/`, `inspirational_session_2/`, …) containing `summary.md` and, when there
was one, the session deck as a PDF. The index with dates and topics is
[`inspirational_sessions/README.md`](inspirational_sessions/README.md).

Each summary stands on its own — if you missed a session, read it instead of chasing the recording.
The tutor can answer from them too ("what did session 2 cover?", "when does team registration
close?"), citing the file the same way it cites a module.

## How each role module is structured

Every role module follows the same order (full detail in its `NNN-index.md`):

1. **Objectives** — what you'll be able to do, and how it's tested.
2. **Role Context** — where the role sits in an AI-native SDLC.
3. **Theory** — a **Wide** path (shared ~45-min overview) and a **Deep** path (your role, several hours).
4. **Kata series** — hands-on practice. A Wide series chains short katas into one cross-role artefact; a
   Deep series goes to specialist depth. Each kata has a Challenge, an Input, and a Goal.
5. **Final Kata** — a runnable agent/skill spec you build; the ten role Final Katas chain into
   `1111-assembly-line/`.

Each kata carries one **reference case** end to end, so artefacts compose into a single portfolio.
