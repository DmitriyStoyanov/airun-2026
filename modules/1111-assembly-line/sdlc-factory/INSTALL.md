# Install sdlc-factory for the Optional Evaluation

Run these commands in a supported plugin host such as Claude Code or Codex CLI:

```text
/plugin marketplace add obra/superpowers
/plugin install superpowers
/plugin marketplace add https://gitbud.epam.com/epm-cdme/codemie-public-skills.git
/plugin install sdlc-factory@sdlc-factory
```

Then return to the star challenge:

1. `Use the knowledge-foundation skill`
2. Approve the plan when the skill asks.
3. Choose one role-agent spec and copy its delimited chain rules into the guide named by that role's Final Kata.
4. `Use the sdlc-start skill for "<your feature>"`
5. Write `runs/<feature-slug>/sdlc-factory-adaptation-note.md` with mapping, one subagent adaptation,
   comparison, risks, and an adopt / pilot / defer recommendation.

Use the same low-cost boundary as the required capstone: one feature, one pass through the line, and
default or cheaper approved models unless a named human-reviewed decision needs a premium model.
