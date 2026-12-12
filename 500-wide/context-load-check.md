---
kata: K 5.W.1
title: logsum-sandbox — context load check
running_case: Case A — Meridian Retail Group (service names only)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft — load check NOT passed, review pending
---

# Context load check

Rule file: `~/git/logsum-sandbox/CLAUDE.md` (23 lines, 4 sections).

## What the check showed
A fresh Haiku subagent was asked to "summarise the rule file you loaded, by section, cite the filename".
- It did **not** load `logsum-sandbox/CLAUDE.md` automatically. The rule files it had loaded came from the
  tutor repo (`curriculum-public/CLAUDE.md`, `tutor/base_agent.md`), because the subagent inherits this session's context.
- It then read the file directly and summarised it correctly (all four sections, no invented frameworks).

## What this does and does not prove
- Proves: the file is readable and its content is unambiguous to a fresh reader.
- Does **not** prove the kata's goal (a client opened in the repo root loads the file at start). That needs a real new session.

## To finish (yours, ~2 min)
1. `cd ~/git/logsum-sandbox`, start Claude Code (or your client) there.
2. Ask: `Summarise the rule file you loaded, by section, and cite the filename.`
3. Paste the answer below. If it does not cite `CLAUDE.md` from this repo, the file is not loading: check location and name.

### Your session's answer
Here is a summary of ~/git/logsum-sandbox/CLAUDE.md, by section.

Project context
- The project is a tiny CLI that summarises synthetic events.csv logs into a counted summary CSV.
- Input columns are timestamp, level, service and message.
- service values follow Meridian (Case A): checkout-service, cart-api, identity-service and inventory-api.
- It's a training sandbox. The data is synthetic only, with no production logs, names, emails or tokens.

Conventions
- Code goes in src/, tests in tests/ and data in data/.
- The project uses Python 3.11.
- Don't add new top-level files outside those folders. The exceptions are CLAUDE.md, spec.md and .gitignore.
- Keep stack detail out of CLAUDE.md. It belongs in spec.md.

Utilities to prefer
- Use the Python 3.11 standard library (csv, argparse).
- Use ruff for lint and pytest for tests.
- Don't use pandas or any third-party CSV library.

Escalation gates
- Stop and ask before adding any dependency.
- Stop if a file looks like real data, since only synthetic data is allowed.
- Never overwrite spec.md after sign-off without asking.
