# AGENTS.md — AI Tutor bootstrap

> **Read `tutor/base_agent.md` first** — it contains the full shared tutor instructions.
> If you cannot read that file, the fallback is: read `tutor/guide.md`, read `.tutor/profile.md`,
> and ground all answers in `modules/`.

This file is auto-loaded by Codex, Cursor, Copilot, and similar agents. Claude Code uses `CLAUDE.md`;
Gemini CLI uses `GEMINI.md`. All three reference the same `tutor/base_agent.md`.

Tools with custom slash-command support (Cursor, Codex) expose the tasks above as `/setup`,
`/explain`, `/kata`, `/diagram`, `/deck`, `/progress`.
