# Install sdlc-factory for Destination 2

Run these commands in a supported plugin host such as Claude Code or Codex CLI:

```text
/plugin marketplace add obra/superpowers
/plugin install superpowers
/plugin marketplace add https://gitbud.epam.com/epm-cdme/codemie-public-skills.git
/plugin install sdlc-factory@sdlc-factory
```

Then return to the Destination 2 guide:

1. Open [`../1111-2-marketplace-reuse.md`](../1111-2-marketplace-reuse.md).
2. Use Scenario B in [`../1111-system-of-agency-worksheet.md`](../1111-system-of-agency-worksheet.md).
3. Choose one role-agent spec and copy only the role rules the packaged engine needs.
4. `Use the sdlc-start skill for "<your feature>"`
5. Write `runs/<feature-slug>/sdlc-factory-adaptation-note.md` with mapping, one subagent adaptation,
   comparison, risks, and an adopt / pilot / defer recommendation.

Use the same low-cost boundary as your hand-wired run: one feature, one pass through the line, and
default or cheaper approved models unless a named human-reviewed decision needs a premium model.
