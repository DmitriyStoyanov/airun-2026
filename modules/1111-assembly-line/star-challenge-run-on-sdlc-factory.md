# ⭐ Optional — Evaluate sdlc-factory Fit

> Part of the [Final Assembly Line](1111-assembly-line.md) capstone — do this after you have run the line by hand.

⏱ Optional. Budget **30 minutes if environment is already available**; budget **60–90 minutes if installing for the first time**. Count this outside the 150-minute core capstone.

> You built and ran the line by hand. This optional challenge evaluates how one course subagent could
> fit into a structured engine — [sdlc-factory](../000-glossary.md#sdlc-factory), EPAM's AI-native
> delivery engine available through the CodeMie marketplace — and has you compare that environment
> against your hand-wired run.

---

## Why bother

Your hand-wired line made you the orchestrator: every handoff was your discipline, every gate your
judgement. An engine adds structure — phases, guides, gates, logs, and repeatable run commands.
Evaluating it shows which hand-found seams the implementation makes visible and which decisions it
still leaves to the team.

## Access preflight

Before you install or run anything, confirm:

- approved plugin host available: Claude Code or Codex CLI in a sandbox;
- CodeMie marketplace access available;
- permission to install plugins or skills in that sandbox;
- no client repository, production data, secrets, or restricted customer data in the run.

If access is missing, do the **no-access** path: inspect the available docs, write the missing-access
reason, ask one concrete question for the factory owner, and recommend `defer` in
`sdlc-factory-adaptation-note.md`.

## Run it

In your sandbox repo, in a plugin host (Claude Code or Codex CLI):

```text
/plugin marketplace add obra/superpowers
/plugin install superpowers
/plugin marketplace add https://gitbud.epam.com/epm-cdme/codemie-public-skills.git
/plugin install sdlc-factory@sdlc-factory
```

Full install detail, including the Codex CLI specifics, is in [INSTALL.md](sdlc-factory/INSTALL.md). Then:

1. **Bootstrap the guides** — `Use the knowledge-foundation skill`. It presents a plan and waits for your `approve` before writing.
2. **Select one subagent to adapt.** A spec built to the current Final Kata form carries a delimited `<!-- chain:rules:start guide="…" -->` block; copy the text between the delimiters into the `guide=` path it names.
3. **Run the same feature or a smaller equivalent** — `Use the sdlc-start skill for "<your feature>"`. Decide each gate as it fires.
4. **Compare.** Put the implementation beside your hand-run using the Scenario B worksheet in [System of Agency — Use Cases](system-of-agency-use-cases.md): which seams did the implementation surface, which gates became explicit, what did the one subagent adaptation need, and what would be unsafe on a customer repository?
5. **Write the note.** Save `runs/<feature-slug>/sdlc-factory-adaptation-note.md` with mapping, one subagent adaptation, comparison, risks, and an adopt / pilot / defer recommendation.

That adaptation note is the star deliverable. It is an evaluation of fit, not a claim that this is
the one implementation every team must use.

## Guide mapping

Use this table when adapting one Final Kata rules block.

| Course subagent or source | Candidate `guide=` value |
|--------------------------|--------------------------|
| Project framing / consulting / product | `.ai-run/guides/project.md` |
| Engineering practices | `.ai-run/guides/development/development-practices.md` |
| Architecture | `.ai-run/guides/architecture/architecture.md` |
| Data | `.ai-run/guides/data/database-patterns.md` |
| QA / quality gates / infra bounds | `.ai-run/guides/quality-gates.md` |
| Security | `.ai-run/guides/security/security-practices.md` |
| Delivery-local rules | `project-local` |

## No-access path

If install or marketplace access is unavailable, do not invent a run. Fill the no-access section of
`runs/<feature-slug>/sdlc-factory-adaptation-note.md`:

- missing access;
- docs inspected;
- one question for the factory owner;
- recommendation: `defer`.
