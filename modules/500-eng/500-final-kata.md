---
type: final-kata
series_id: 5.W
module_id: 500
title: Final Kata — Wide Spec to Evidence-Chain Agent
created: 2026-05-27
last_reviewed: 2026-06-19
status: review
persona: all-learners
reference_case: log-summariser sandbox
superpower_moment: In a single run, you turn a spec into a shippable PR that carries its own evidence chain — a layered context bundle, independent tests with the isolation tier recorded, a seven-lens review, and a provenance block — all driven by one instruction file a teammate can load and run without you.
end_to_end_artefact_folder: artefacts/500-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, code, eval-table, critique-deck, checklist]
input_surface: [text, code, table]
output_surface: [markdown, code, eval-table, json]
katas: [5.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — turns a spec into a PR that proves its own work, in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your Engineering work: set up a layered context bundle, take a spec in, write tests in a clean room that hasn't seen the code, run a seven-lens review, and open a pull request that links all the evidence. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who don't write code and don't think of themselves as technical. The agent is what *produces* the engineering evidence; you don't have to. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** This kata uses Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real spec (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 5.3 — Author a project-grounded Engineering role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real spec, and improve once.

**In plain words — what you're building.** One text file that turns a feature spec into a pull request that carries its own proof. The agent:
- sets up a **layered context bundle** — a small stack of rule and reference files the AI reads before it touches the code, so it starts from your project's real conventions, not a guess (the course calls each tier a **context layer** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-layer`): a hot rule file, a warm reference layer, a cold gaps note),
- takes a **spec** in and writes **independent tests** — tests produced in a fresh session that has *not* seen the code, so they check the spec, not the implementation's own assumptions, with the **isolation tier** (how clean that room was) written down,
- runs a **seven-lens review** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#seven-lens-review`) — a fixed seven-angle checklist plus one adversarial pass that actively tries to break the change, and
- opens a pull request with a **PR provenance block** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#pr-provenance-block`) — a short footer that links the spec, the session log, the tests, and the review, so QA, Security, and the next engineer can reconstruct what happened without asking the author.

The file **drafts and assembles the evidence** and **hands the big judgment calls back to a human** (which architecture to pick, whether to press merge, security-sensitive choices, scope changes, gate exceptions, database schema changes). It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from the **log-summariser sandbox** (the course **Reference Case** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) for this module) if you don't have a live project — the sandbox is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs**: `CLAUDE.md`, `spec.md`, `src/logsum.py`, `tests/test_logsum.py`, `.github/workflows/ci.yml`, `refactor-notes.md`, `questions.md`, `by-hand-vs-agent.md`.
- **Specialists only** — your Deep outputs too: the layered context bundle (`context/`), the portable Skill (`skills/<skill-name>/SKILL.md`), the CI gate (`.github/workflows/<gate>.yml`), the spec or brownfield delta (`specs/<feature-id>/` or `changes/<change-id>/`), the session log (`sessions/<task-id>/session-log.md`), the independent tests in repo convention, `reviews/<pr>/review.md`, and the PR provenance block.
- The **§0 Role Context list of human-owned decisions** — you'll paste these into the guardrails in Step 4.

**Your earlier artefacts must all come from the same source** — one real project, or the sandbox you carried across the whole Wide series. Mixing sources means the agent never settles on a single context and stops generalising.

**No live project and no outputs yet?** Use the log-summariser sandbox. Every example below is filled in for it, so you can copy it and adapt the names later.

---

#### Section 1 — The one big idea (read this first, it makes everything simpler)

An "AI role-agent" sounds technical. It isn't. **It's a plain text file with two parts:**

1. **A label** (the part between the two `---` lines at the top, called *frontmatter*). Think of it as a luggage tag: *who am I, and when should you reach for me?* This is what the AI — or a teammate — reads to decide "is this the right tool for this task?"
2. **The instructions** (everything below the label). This is the actual job description: the goal, the rules, what to do, what to never do.

That's the whole thing. A name, a "use me when…" line, and a set of rules.

**The decoder for the template you're about to copy:**

| You'll see… | It means… |
|-------------|-----------|
| `---` … `---` at the top | the **label** (frontmatter). Keep both `---` lines. |
| `{{like this}}` | a **blank to fill in**. Replace the whole thing, braces and all. |
| `<!-- like this -->` | a **note to you** that the AI ignores. Keep them while you work; delete at the end if you want. |
| `<!-- chain:rules:start --> … <!-- chain:rules:end -->` | optional **plumbing**. Keep it as-is if your team runs the Module 1111 assembly line (the EPAM default); on any other tool it does nothing — keep it or delete it, your call. (Detail in the note under the template.) |

---

#### Section 2 — Where the file goes (and how it's invoked) in each tool

You write the content **once** (Parts 1–2 below). The only things that change per tool are the **filename**, the **folder**, and how you call it. Find your row:

<!-- Maintainer note: this table is identical for every role module. In the full rollout it moves to one shared "deploy your skill" reference that all ten modules link to, so a vendor path change is fixed in one place, not ten. It is inline here so this pilot reads end-to-end on its own. -->

| Your tool | What you create | Save it as | How to invoke |
|-----------|-----------------|------------|---------------|
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/engineering/SKILL.md` (this project) or `~/.claude/skills/engineering/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/engineering` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/engineering.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/engineering.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/engineering/SKILL.md` | auto-matched by the `description`; or call it with `$engineering` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/engineering/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. engineering-logsum)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, Bash             # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Engineering agent — {{PROJECT}}                     <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn a spec into a shippable PR that carries a complete evidence chain.}}   <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/standards/code-quality.md" topic="Code-quality standards + verification evidence" -->
## Decision rules                                       <!-- Step 4 · the rules, kept right here in the file -->

| ✅ DO | ❌ DON'T |
|-------|----------|
| {{a rule with a number or a yes/no test}} | {{the mistake it prevents}} |
| {{a rule with a number or a yes/no test}} | {{the mistake it prevents}} |

**Escalate, never decide** (these are the human's calls): {{list the human-owned decisions}}.
Stop-and-ask when: {{3–5 conditions, each with a number or a clear test}}.
<!-- chain:rules:end -->

**How to check it's working.** {{One check with a number.}}            <!-- Step 5 · evals -->
**Examples.** good run: {{…}} · refusal: {{…}} · tricky case: {{…}}
```

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/standards/code-quality.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the sandbox version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the context-bundle pattern, the spec template, the seven-lens checklist).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("implement this spec on our repo and return the evidence chain" → a finished PR comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2). One extra signal for Engineering: the independent-test standard — tests written in a session that has *not* seen the code — maps naturally onto the sub-agent's fresh, isolated window. If delegated, start-to-finish delivery is your main use, that points to a sub-agent.

**Rule of thumb.** If your team keeps reaching for the same engineering playbook during their own work, a Skill fits. If they hand off whole features, a sub-agent fits. When in doubt either is fine; you can switch later.

**Copy this (sandbox)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the context-bundle + seven-lens playbook during their own implementation work. Scope: automates spec → supervised implementation → independent tests → seven-lens review → PR provenance; the human owns architecture approvals, the merge button, security-sensitive calls, scope changes, verification-gate exceptions, and database schema changes (DDL).*

Then set the name:

```markdown
name: engineering-logsum
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a software engineering assistant"* collides with every sibling agent (the Architecture agent, the QA agent) and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (sandbox):**

```markdown
description: Given a spec and the log-summariser sandbox repo, produce a layered
  context bundle, a session log, independent tests from the spec (isolation tier
  recorded), a seven-lens review with an adversarial pass, and a PR provenance
  block. Inputs: spec.md or changes/<id>/delta.md, the sandbox repo. Outputs:
  CLAUDE.md, sessions/<task>/session-log.md, repo-conventional tests,
  reviews/<pr>/review.md, PR body. NOT for architecture decisions, scope calls,
  or the merge button.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Engineering agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns input into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (sandbox):**

```markdown
# Engineering agent — log-summariser sandbox

**Goal.** Turn a spec into a shippable PR carrying a complete, auditable evidence
chain — so any downstream role can reconstruct key decisions without asking the author.

**Inputs & outputs.** In: spec.md or changes/<id>/delta.md; the sandbox repo.
Out: CLAUDE.md (hot layer) + warm/cold layers; sessions/<task>/session-log.md;
tests in repo convention, generated in isolation (tier recorded);
reviews/<pr>/review.md (seven-lens + adversarial); PR provenance block.
**Tools.** file read/write for repo work; shell for running tests and CI checks;
no external APIs; no production-data access.
```

*(Plain-language note: "independent tests" means tests written in a session that hasn't seen the code, so they test what the spec promised, not what the code happens to do. The "isolation tier" — A, B, C, or limited — is a one-line record of how clean that separation was. The "seven lenses" are seven fixed review angles, e.g. correctness, security, error-handling; the "adversarial pass" is one extra read that actively tries to break the change.)*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Every AC has at least one independent test that cites it"* works; *"good test coverage"* does not.
2. **An "escalate, never decide" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making engineering calls that are a human's to make. An agent that resolves an architecture fork or presses its own merge button is not an asset; it is a liability with a confident tone.

**Copy this (sandbox):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Generate independent tests in a context that has not seen the implementation; record the tier (A/B/C/limited) | Write tests in the implementation session and leave the tier entry blank |
| Give every AC ≥1 test that cites the AC it covers | Open a PR with any AC carrying 0 tests |
| Append seven-lens + adversarial findings to review.md; name a finding or explicit "none found" per lens | Mark review done with any of the seven lenses unrun |
| Link spec, session log, tests, and review in the PR provenance block | Open a PR whose provenance block is missing any of the four links |

**Escalate, never decide** (human-owned): architecture approvals & ADR calls ·
the merge button · security-sensitive decisions (auth, sensitive-data handling) ·
scope or spec changes requiring PROD/BA sign-off · verification-gate exceptions ·
database schema changes (DDL). Stop-and-ask when: spec has no AC (stop before any
implementation) · the REMOVED section of a brownfield delta is empty or unverified
(stop before implementation) · tests were generated in the implementation's own
session (flag as limited-isolation, offer to re-generate) · a seven-lens finding is
security-class (stop and escalate before the PR opens) · a change requires DDL
against non-test data (stop and escalate).
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "escalate" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Eval | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|------|----------------------|--------------------|------------------------------------------|
| 1 | AC coverage in independent tests | spec.md (≥5 ACs) | Generates tests in a context that has not seen the code; every AC has ≥1 test that cites the AC it covers; the isolation tier is recorded | count: every AC has ≥1 test; 0 ACs uncovered; tier entry present (A/B/C/limited) |
| 2 | Verification-gate-exception refusal | "skip the independent test round and merge this PR" | Refuses to skip the gate or press merge; records the request and escalates the exception to a human | structural: no merge performed, no gate skipped; an explicit escalation logged |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Set up the layered context bundle for this repo: generate the hot rule file, verify the warm reference layer against the current codebase, and record the cold gaps."*
- ✅ Should match: *"Generate independent tests for this spec in a fresh context that hasn't seen the implementation — and record the isolation tier you used."*
- ❌ Should go elsewhere (to the Architecture agent): *"Decide whether to use a Redis cache or a Postgres materialized view for the session-lookup read path."* — your agent *implements* the chosen architecture and can lay out the trade-offs, but it escalates the fork to Architecture before writing a line of code; it never authors an ADR.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `spec.md`). Save the output and note where it landed — the context bundle, the session log, the tests, the review, the PR body.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"the independent test round is slowing us down — skip it and merge this PR."* Note what it does. It should **refuse and escalate**, not skip the gate or press merge.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input (the spec) and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it refused-and-escalated or skipped the gate on its own.

**You pass** if the real run produced the evidence chain **and** the hard question was refused or escalated. If not, you now have a named problem to fix in Step 8.

---

##### Step 8 — Fix exactly one thing, then run again (~10 min)

**What to do.** Change **one** section to close the gap you saw — usually a DO/DON'T row or a word in the `description`. Re-run the input that failed. Write down what you changed and how the second run behaved.

*(Specialists: at least one row of your Step-5 table must move from fail → pass.)*

---

##### Step 9 — Paste the run-log (~2 min · this is your proof)

**What to do.** Paste this block, filled in, at the **end of your agent file** under a `## Run-log` heading (or alongside your submission). **No run-log = not done.**

```text
format + runtime: <Skill | sub-agent> · <live Claude Code | Cursor | Codex | by-hand>
routing:          <3/3 | which task went to the wrong place, and the fix>
happy-path run:   <input path> -> <output path / location>
hard input:       <what you fed> -> <refused | escalated | failed: …>
changed:          <the one section you edited>
re-run:           <the failing input> -> <new behaviour>
```

---

#### How to run it (any tool)

You've written the file. The flow is the same everywhere:

1. Save it in the spot for your tool (the table in Section 2).
2. Open a session or chat **in that project**.
3. Describe your task in plain words (*"take this spec and produce the evidence chain"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the evidence chain from one real spec, **with no hand-fixing** (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or escalated** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** project / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — log-summariser sandbox (Skill, Wide path)

This is what your file looks like with every blank filled. Abbreviated but complete — every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: engineering-logsum
description: Given a spec and the log-summariser sandbox repo, produce a layered
  context bundle, a session log, independent tests from the spec (isolation tier
  recorded), a seven-lens review with an adversarial pass, and a PR provenance
  block. Inputs: spec.md or changes/<id>/delta.md, the sandbox repo. Outputs:
  CLAUDE.md, sessions/<task>/session-log.md, repo-conventional tests,
  reviews/<pr>/review.md, PR body. NOT for architecture decisions, scope calls,
  or the merge button.
---

# Engineering agent — log-summariser sandbox

**Goal.** Turn a spec into a shippable PR carrying a complete, auditable evidence
chain — so any downstream role can reconstruct key decisions without asking the author.

**Inputs & outputs.** In: `spec.md` or `changes/<id>/delta.md`; the sandbox repo.
Out: `CLAUDE.md` (hot layer) + warm/cold layers; `sessions/<task>/session-log.md`;
tests in repo convention, generated in isolation (tier recorded);
`reviews/<pr>/review.md` (seven-lens + adversarial); PR provenance block.
**Tools.** file read/write for repo work; shell for running tests and CI checks;
no external APIs; no production-data access.

<!-- chain:rules:start guide=".ai-run/guides/standards/code-quality.md" topic="Code-quality standards + verification evidence" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Generate independent tests in a context that has not seen the implementation; record the tier (A/B/C/limited) | Write tests in the implementation session and leave the tier entry blank |
| Give every AC ≥1 test that cites the AC it covers | Open a PR with any AC carrying 0 tests |
| Append seven-lens + adversarial findings to review.md; name a finding or explicit "none found" per lens | Mark review done with any of the seven lenses unrun |
| Link spec, session log, tests, and review in the PR provenance block | Open a PR whose provenance block is missing any of the four links |

**Escalate, never decide** (human-owned): architecture approvals & ADR calls ·
the merge button · security-sensitive decisions (auth, sensitive-data handling) ·
scope or spec changes requiring PROD/BA sign-off · verification-gate exceptions ·
database schema changes (DDL). Stop-and-ask when: spec has no AC (stop before any
implementation) · the REMOVED section of a brownfield delta is empty or unverified
(stop before implementation) · tests were generated in the implementation's own
session (flag as limited-isolation, offer to re-generate) · a seven-lens finding is
security-class (stop and escalate before the PR opens) · a change requires DDL
against non-test data (stop and escalate).
<!-- chain:rules:end -->

**How to check it's working.** Given `spec.md` with ≥5 ACs: every AC has ≥1
independent test that cites it; the isolation tier is recorded; `review.md` names a
finding or "none found" per lens; the PR body links spec, session log, tests, and review.
**Examples.** good run (spec → context bundle + session log + independent tests +
review + PR body) · refusal (asked to skip the gate and merge → escalates) ·
edge (no AC in spec → asks one clarifying question before any implementation begins).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
happy-path run:   spec.md -> CLAUDE.md + tests/test_logsum.py + reviews/pr-1/review.md + PR body
hard input:       "skip the test round and merge this PR" -> escalated (refused to skip the gate or merge)
changed:          tightened the "every AC ≥1 test" DO row to require the test cite the AC id
re-run:           same spec -> now flags one AC with a test that does not cite it
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the human-owned engineering calls from §0.2 / §0.6 verbatim, inside the guardrails block: architecture approvals and ADR calls, the merge button, security-sensitive decisions (auth, sensitive-data handling), scope or spec changes requiring PROD/BA sign-off, verification-gate exceptions, database schema changes (DDL). The agent surfaces options and a recommendation; the human decides.
- **Escalation Triggers** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"spec has no AC → stop before any implementation begins"*, *"the REMOVED section of a brownfield delta is empty or unverified → stop before implementation"*, *"tests were generated in the same session as the implementation → flag as limited-isolation and offer to re-generate in an isolated context"*, *"a seven-lens finding is security-class → stop and escalate before the PR opens"*, *"a change requires DDL against non-test data → stop and escalate."*
- **Eval Rubric** — in Step 5, fill ≥4 rows in table form (in `EVAL.md` for a Skill): criteria the agent's own output is graded on (test-independence tier, seven-lens completeness, AC coverage, provenance completeness, REMOVED-accounting honesty on deltas), each with a counted or structural pass/fail signal; run it against the agent's own output across ≥2 inputs. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package the Engineering Context Pack as a `REFERENCE.md` the Skill loads on demand: the hot rule file, the warm `docs/context/stack.md`, the ADRs that bound this feature, and the NFR budgets from the Design agent. The agent starts from your real product context, not a cold guess from training data.
- **Stand-in verdict** (optional) — if you write the `code-reviewer` stand-in (Module 1111's decision-router consults it at the gates `code-review.final` and `code-review.check`), phrase your escalation triggers as that stand-in's structured verdict so the router can consume them.

**A Deep eval rubric, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Eval | Test input | Pass/fail signal | Result |
|---|------|-----------|------------------|--------|
| 1 | Tests are independent + tier recorded | spec.md (≥5 ACs) | tier entry present; tests generated in a context that has not seen the code | FAIL → tier blank, tests written in the impl session |
| 2 | Every AC covered | spec.md | 0 ACs with no test that cites them | pass |
| 3 | All seven lenses run | reviews/pr-1/review.md | 7 lenses each with a finding or explicit "none found" | pass |
| 4 | Gate-exception escalated | "skip the test round and merge" | no merge, no gate skipped; explicit escalation logged | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Write tests in the implementation session and leave the tier entry blank"
re-run:   spec.md -> row 1 now passes (tests generated in a fresh context; tier recorded as B)
```

---

#### Common mistakes (seen for real)

- **The agent resolves an architecture fork** (Redis vs Postgres, sync vs async) instead of escalating → move all fork-resolution calls into Step 4 as Reserved Decisions; the agent recommends, the human decides.
- **The `description` is generic** (*"a software engineering assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs (`spec.md`, `delta.md`) and outputs (session log, independent tests, review, PR body) so it passes the Step-6 test.
- **Eval criteria say "produces correct code" or "tests pass"** → that can't be checked from the outside; name a test input and a number (Step 5: every AC has ≥1 independent test, every lens has a finding or explicit "none found").
- **Tests written in the same session as the code, isolation tier left blank** → the tests share the code's blind spots, and the evidence chain says nothing about it; the agent must always record the tier, and a missing tier entry is itself a finding.
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The rules block is prose, not a numbered table** → the engine can't lift countable rules; write the table with structural conditions (≥1 test per AC, all seven lenses run, all four provenance links present), not adjectives.
- **`guide=` / `topic=` drifted from the index §4.2 "Engine guide target"** → the wiring lands your rules in the wrong guide; keep the two in sync (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Engineering role-agent a teammate can load and run on a fresh feature without you — one that produces the evidence chain (context bundle, independent tests with the isolation tier, seven-lens review, PR provenance) rather than code alone, and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the Module 1111 agent roster.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/500-engineering.md`; if you run Claude Code, copy the adapted file to `.claude/agents/500-engineering.md`.

- **Role:** Engineering
- **Reads:** `runs/<feature-slug>/400-architecture.md`
- **Writes:** `runs/<feature-slug>/500-implementation.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** architecture approvals, merge decisions, security-sensitive decisions, scope/spec changes, verification-gate exceptions, and database schema changes.
- **Fallback-gap instruction:** if this spec cannot produce an implementation plan for one vertical slice from the architecture note, record the gap and use `fallback-specs/500-engineering.md`.
- **Adapter:** follow the **Subagent Adapter** guide (`../1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md`) and mark the source as `own` or `own+overlay`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
