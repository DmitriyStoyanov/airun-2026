# AI-Native SDLC Bootcamp — Learner Modules

NOTES:
* IH: Write to conserve tokens; do not use Opus or expensive models.

This repository holds the learner-facing modules of the AI-Native SDLC Bootcamp.
It is a **read-only mirror** — content is authored upstream and published here;
edits made here are overwritten on the next sync.

## Use this with your coding agent

Copy or rename this file to the context file your agent reads:

- **Claude Code** → `CLAUDE.md`
- **Other agents (Cursor, Copilot, Codex, …)** → `AGENTS.md`

Then open this folder with your agent and ask about the curriculum — e.g.
"explain the Deep theory in module 500", "walk me through the first kata for QA",
"which modules feed the assembly line", "define <term> from the glossary". The map
below keeps the agent's answers grounded in these files.

## How the curriculum is organized

Everything lives under `modules/`.

**Foundation — everyone, in order:**
- `010-onboarding/` — how the bootcamp works.
- `020-fundamentals/` — AI-native SDLC fundamentals.
- `030-ai-factories-and-epam/` — AI factories and the EPAM context.

**Role modules — pick your role (numbered sparsely):**
`100-consulting-sme/`, `200-pm-ba/`, `300-design/`, `400-arch/`, `500-eng/`,
`600-qa/`, `700-data/`, `800-infra-oper/`, `900-security/`, `1000-management/`.

**Assembly:**
- `1111-assembly-line/` — composes the per-role Final Kata outputs into one pipeline.

**Shared references:**
- `000-glossary.md` — canonical terminology. Prefer these definitions.
- `001-reference-cases.md` — the standard practice projects (Case A/B/C) the katas build on.

## How each role module is structured

Open the `NNN-index.md` in a module directory first — it's the entry point. Every
role module follows the same order:

1. **Objectives** — what you'll be able to do, and how it's tested.
2. **Role Context** — where the role sits in an AI-native SDLC.
3. **Theory** — a **Wide** path (shared ~45-min overview) and a **Deep** path (your role, several hours).
4. **Kata series** — the hands-on practice. A Wide series chains short katas into one
   cross-role "superpower" artefact; a Deep series goes to specialist depth. Each kata
   has a Challenge, an Input, and a Goal.
5. **Final Kata** — a runnable agent/skill spec you build; the ten role Final Katas
   chain into `1111-assembly-line/`.

Each kata carries one **reference case** end to end, so artefacts compose into a single portfolio.

## How to help me (notes for the agent)

- Ground answers in these files and cite the module/file you used.
- Use `000-glossary.md` for terminology before inventing your own.
- When I'm working a kata, keep me inside its time cap and reference case — don't expand scope.
- This is read-only reference material. If I ask to change curriculum content, remind me
  that edits belong in the upstream `curriculum` repo.

_The source commit for the current snapshot is in `.source-commit`._
