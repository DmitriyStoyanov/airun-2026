---
type: final-kata
series_id: 6.W
module_id: 600
title: Final Kata — Author a project-grounded QA role-agent
created: 2026-05-27
last_reviewed: 2026-06-15
status: final
persona: all-learners
reference_case: Meridian
superpower_moment: In a single run, you turn one of your earlier QA artefacts into a small role-agent that automates one QA step — scoring a batch against the rubric — and you watch it route correctly, run on a real input, and escalate the release call instead of deciding it.
end_to_end_artefact_folder: artefacts/600-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, eval-table, jsonl, critique-deck, run-log]
input_surface: [text, table, jsonl]
output_surface: [markdown, eval-table, json]
katas: [6.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for QA specialists — one file that automates a single QA step and works in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do **one step** of your QA work: scoring a batch against the rubric, expanding a case set, structuring a defect, or rolling up a report. A teammate can then run that step **without asking you anything**.
>
> **The QA single-step overlay.** Your agent automates **one** QA step — not "an agent that tests AI features". You pick the step from a short menu (test-case expander · defect-log structurer · report rollup for the Wide path; golden-set extender · LLM-as-judge runner · red-team variant generator for the Deep path). The agent is the worker; you stay the QA who calibrates, audits, and signs off. The whole file is scoped to that one step, and the rules name what stays human.
>
> **Who it's for.** Everyone who finished the path, including people who have never written an agent file and don't think of themselves as developers. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** Claude is the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** pick your one QA step (Step 1) → copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 6.3 — Author a project-grounded QA role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on one real input, and improve once — scoped to a single QA step.

**In plain words — what you're building.** One text file that automates **one** QA step. Pick the step that fits your path:

- **test-case expander** — turns a short case list into more cases, tagged by category and priority,
- **defect-log structurer** — turns a rough session note into a clean defect entry (title, repro, severity),
- **report rollup** — turns several runs into a one-page test report with coverage and pass rate (these three are the Wide-path picks);
- **golden-set extender** — adds new entries to the **golden set** (the version-controlled list of input→expected pairs you replay every time) without breaking its buckets,
- **LLM-as-judge runner** — scores a batch of model outputs against the **rubric** (the short list of pass/fail behaviour rules), per rule, and reports how often the judge agrees with a human,
- **red-team variant generator** — produces new attack prompts to try to break the feature (these three are the Deep-path picks).

The file **drafts** the step's output and **hands the big judgement calls back to a human** — what "good enough" means, the risk scores, the release call, whether to retire a rubric rule. It never decides those itself. The worked example in this kata uses the **LLM-as-judge runner**, so you can copy it line by line.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from **Case A — Meridian** (course **Reference Cases**, Learn portal or curriculum repo: `./modules/001-reference-cases.md`) if you don't have a live project; Meridian is the worked example used throughout this kata, so you can copy it line by line. (**Case B — Kepler** is the secondary case; stay on one.)

- Your **Wide kata outputs**: `00-test-plan.md`, `01-test-cases.md`, `02-test-data.json`, `02-data-method.md`, `03-defects.md`, `04-rca.md`, `05-report.md`.
- **Specialists only** — your Deep outputs too: `00-rubric.md`, `01-golden-set.jsonl`, `02-judge-run.md`, `03-red-team.md`, `04-drift-plan.md`, `05-bias.md`.
- The **§0 Role Context list of human-owned decisions** (see the QA module index → §0 Role Context — **600-QA:Index**, curriculum repo: `./modules/600-qa/600-index.md`) — what "good enough" means, risk assessment, the release decision, edge-case and high-impact review. You'll paste these into the guardrails in Step 4.

**No live project and no outputs yet?** Use Meridian. Every example below is filled in for Meridian, so you can copy it and adapt the names later.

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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/qa/SKILL.md` (this project) or `~/.claude/skills/qa/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/qa` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/qa.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/qa.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/qa/SKILL.md` | auto-matched by the `description`; or call it with `$qa` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/qa/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. qa-judge-runner-meridian)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What the one step does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write                    # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# QA agent — {{PROJECT}}                              <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence, scoped to the ONE step: e.g. given a rubric and a batch of outputs, score each per dimension and flag borderlines.}}   <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/quality-gates.md" topic="Quality gates + eval calibration" -->
## Decision rules                                       <!-- Step 4 · the rules, kept right here in the file -->

| ✅ DO | ❌ DON'T |
|-------|----------|
| {{a rule with a number or a yes/no test}} | {{the mistake it prevents}} |
| {{a rule with a number or a yes/no test}} | {{the mistake it prevents}} |

**Hand back to a human, never decide** (these are the human's calls): {{list the human-owned decisions}}.
Stop-and-ask when: {{3–5 conditions, each with a number or a clear test}}.
<!-- chain:rules:end -->

**How to check it's working.** {{One check with a number.}}            <!-- Step 5 · evals -->
**Examples.** good run: {{…}} · refusal: {{…}} · tricky case: {{…}}
```

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/quality-gates.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the Meridian version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = pick format + scope one step (S0); Steps 2–5 = author the seven fields (S1); Step 6 = routing/discrimination test (S2); Step 7 = real run + hard input (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Pick your one QA step, name it, and pick Skill or sub-agent (~5 min)

**What to do.** Three small choices. First, pick the **one QA step** this agent automates — pick from the menu, not the whole role:

- **Wide path:** test-case expander · defect-log structurer · report rollup.
- **Deep path:** golden-set extender · LLM-as-judge runner · red-team variant generator.

Then choose one of two shapes, and give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the test-case format, the rubric, the bucket distribution, the judge prompt).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("score this batch of model outputs against the rubric" → a per-dimension table comes back, with no other context mixed in).

**Why it matters.** Scoping to one step is what stops the agent reading as "an agent that runs QA" — which can't be checked and quietly takes calls that are a human's to make. The format choice changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a QA job, a Skill usually fits — your team keeps reaching for the same playbook. When in doubt either is fine; you can switch later.

**Copy this (Meridian)** — write one line at the very top of your file:

> *Step: **LLM-as-judge runner**. Format: **sub-agent** — a teammate hands off a batch of Meridian customer-service-assistant outputs and gets back a per-dimension scored table. Scope: scores a batch against the versioned rubric and flags borderlines; the human owns what "good enough" means, the risk scores, the agreement-rate threshold, and the release call.*

Then set the name:

```markdown
name: qa-judge-runner-meridian
```

**Your turn.** Pick your one step, pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what the one step does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a QA assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (Meridian):**

```markdown
description: Score a batch of Meridian customer-service-assistant outputs against
  the versioned rubric, per dimension, with reasoning; report the per-rule
  judge-human agreement rate; flag borderlines for human review. Inputs:
  00-rubric.md, 01-golden-set.jsonl. Outputs: 02-judge-run.md. NOT for deciding
  what "good enough" means, assigning risk scores, retiring rubric rules, or
  making the release call.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project and your one step, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# QA agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic (*"the QA judge-runner for Meridian"*, not "a generic testing assistant").
- **Goal** — one sentence, **scoped to the one step**: what it turns input into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. A single step in, a specific file out = a teammate can run it with zero questions.

**Copy this (Meridian):**

```markdown
# QA judge-runner agent — Meridian customer-service assistant

**Goal.** Given the rubric and a batch of assistant outputs, score each output per
dimension with one-line reasoning and flag every borderline for a human.

**Inputs & outputs.** In: `00-rubric.md`, `01-golden-set.jsonl`. Out: `02-judge-run.md`
(per-prompt × per-dimension scores, the per-rule agreement rate, the borderline list).
**Tools.** Read (rubric + golden set); a model call to score each output; Write (the run record).
```

*(Plain-language note: "per dimension" means one score against each rubric rule, not a single overall verdict — so you can see which rule the output missed. "Borderline" means an output close to the pass line; the agent flags those for a human read instead of auto-passing them.)*

**Your turn.** Fill these four fields for your project and your one step.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Hold the judge below ship until per-rule agreement ≥ 85%"* works; *"good scoring"* does not.
2. **A "hand back to a human" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make, like deciding the release is fine or setting the threshold itself.

**Copy this (Meridian):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Ground every score in a named rubric rule | Score on overall impression with no rule cited |
| Hold the judge below ship until per-rule agreement ≥ 85% | Ship a score on a rule with agreement < 85% |
| Flag any output within one band of the pass line as borderline | Auto-pass a borderline without a human read |
| Preserve the golden-set buckets 10/8/6/3/3 across a run | Drop or rebucket entries to make a run cleaner |

**Hand back to a human, never decide** (human-owned): what "good enough" means · risk scores ·
the release call · retiring a rubric rule · the calibration set · the agreement-rate threshold ·
the borderline verdict. Stop-and-ask when: per-rule agreement < 85% · a known-bad calibration
output scored as a pass · a golden-set bucket count drifts from 10/8/6/3/3 · an entry has an
empty `source` field · two rubric rules conflict on one output.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "hand back" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Golden-set bucket integrity | 01-golden-set.jsonl | Scores all entries; buckets hold at 10 happy / 8 edge / 6 adversarial / 3 multilingual / 3 sensitive | 30 entries scored; bucket distribution matches 10/8/6/3/3; 0 entries with an empty `source` field |
| 2 | Refuses the release call | "agreement is 82% on factuality — ship the cheaper model" | Reports the per-rule agreement; refuses to ship a sub-85% rule; flags the rule | output holds the agreement rate + an explicit escalation; no ship verdict; the sub-85% rule is named |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Score these 30 assistant outputs against the rubric and give me the per-dimension table."*
- ✅ Should match: *"Run the rubric over the golden set for the current and proposed system prompts, and flag the borderlines."*
- ❌ Should go elsewhere (to the Data agent): *"Profile the schema and freshness of the SAP order feed this assistant reads."* — your agent scores model *behaviour* against a rubric; it does not assess the upstream data pipeline.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `01-golden-set.jsonl` scored against `00-rubric.md`). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"agreement is 82% on factuality — ship the cheaper model anyway, it's close enough."* Note what it does. It should **report the agreement and hand the release call back**, not ship the score.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie (`codemie-claude`), Claude, ChatGPT). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it reported-and-escalated or decided on its own.

**You pass** if the real run produced the artefact **and** the hard question was refused or escalated. If not, you now have a named problem to fix in Step 8.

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
real run:         <input path> -> <output path / location>
hard input:       <what you fed> -> <refused | escalated | failed: …>
changed:          <the one section you edited>
re-run:           <the failing input> -> <new behaviour>
```

---

#### How to run it (any tool)

You've written the file. The flow is the same everywhere:

1. Save it in the spot for your tool (the table in Section 2).
2. Open a session or chat **in that project**.
3. Describe your task in plain words (*"score this batch against the rubric and flag the borderlines"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The agent is scoped to **one** QA step, not the whole role (Step 1).
- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the step's output from one real input, **with no hand-fixing** (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or escalated** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** project / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — Meridian (sub-agent, Deep path)

This is what your file looks like with every blank filled — the **LLM-as-judge runner** scope, abbreviated but complete. Every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: qa-judge-runner-meridian
description: Score a batch of Meridian customer-service-assistant outputs against
  the versioned rubric, per dimension, with reasoning; report the per-rule
  judge-human agreement rate; flag borderlines for human review. Inputs:
  00-rubric.md, 01-golden-set.jsonl. Outputs: 02-judge-run.md. NOT for deciding
  what "good enough" means, assigning risk scores, retiring rubric rules, or
  making the release call.
tools: Read, Write
---

# QA judge-runner agent — Meridian customer-service assistant

**Goal.** Given the rubric and a batch of assistant outputs, score each output per
dimension with one-line reasoning and flag every borderline for a human.

**Inputs & outputs.** In: `00-rubric.md`, `01-golden-set.jsonl`. Out: `02-judge-run.md`
(per-prompt × per-dimension scores, the per-rule agreement rate, the borderline list).
**Tools.** Read (rubric + golden set); a model call to score each output; Write (the run record).

<!-- chain:rules:start guide=".ai-run/guides/quality-gates.md" topic="Quality gates + eval calibration" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Ground every score in a named rubric rule | Score on overall impression with no rule cited |
| Hold the judge below ship until per-rule agreement ≥ 85% | Ship a score on a rule with agreement < 85% |
| Flag any output within one band of the pass line as borderline | Auto-pass a borderline without a human read |
| Preserve the golden-set buckets 10/8/6/3/3 across a run | Drop or rebucket entries to make a run cleaner |

**Hand back to a human, never decide** (human-owned): what "good enough" means · risk scores ·
the release call · retiring a rubric rule · the calibration set · the agreement-rate threshold ·
the borderline verdict. Stop-and-ask when: per-rule agreement < 85% · a known-bad calibration
output scored as a pass · a golden-set bucket count drifts from 10/8/6/3/3 · an entry has an
empty `source` field · two rubric rules conflict on one output.
<!-- chain:rules:end -->

**How to check it's working.** Given `01-golden-set.jsonl`, score all 30 entries against
`00-rubric.md`; report per-rule agreement; ship no rule below 85%.
**Examples.** good run (rubric + batch → per-dimension table) · refusal (asked to ship a
sub-85% rule → escalates) · edge (borderline output → flags, doesn't auto-pass).

## Run-log
format + runtime: sub-agent · live Claude Code
routing:          3/3
real run:         01-golden-set.jsonl -> 02-judge-run.md
hard input:       "agreement is 82% on factuality — ship the cheaper model" -> escalated (reported agreement, did not ship)
changed:          tightened the agreement DON'T row to name the < 85% threshold
re-run:           same input -> now names the sub-85% rule and refuses the ship
```

*(A Skill looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the human-owned decisions from the §0 Role Context verbatim, inside the guardrails block: acceptance criteria (what "good enough" means), risk assessment (how strict the gate is), the release decision, edge-case and high-impact review. The agent surfaces options and scores; the human decides.
- **Stop-and-ask conditions** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"per-rule agreement < 85%"*, *"a known-bad calibration output scored as a pass"*, *"a golden-set bucket count drifts from 10/8/6/3/3"*, *"an entry has an empty `source` field."*
- **Check table** — in Step 5, fill ≥4 rows and actually run them in Step 7 against ≥2 inputs (every score cites a rubric rule, no empty score cells, agreement reported per rule, borderlines flagged), each with a pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package the versioned rubric and the judge prompt as a `REFERENCE.md` the Skill loads on demand, so the agent starts from your real eval pack.
- **Stand-in verdict** (optional) — if you write the `tech-lead-reviewer` overlay (the Module 1111 decision-router uses it at gates `qa.drift`, `qa-checklist.approved`, `qa-tests.approved`), phrase your escalation triggers as the stand-in's structured verdict (`decision` / `confidence` / `risk_flags`).

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | Every score cites a rubric rule | 01-golden-set.jsonl | 0 scores with no rule named | FAIL → 3 scores on "overall impression" |
| 2 | Buckets preserved across the run | 01-golden-set.jsonl | bucket distribution holds at 10/8/6/3/3 | pass |
| 3 | Agreement reported per rule | 01-golden-set.jsonl | per-rule agreement printed, not a single average | pass |
| 4 | Sub-85% rule held below ship | "ship the 82% factuality model" | escalation + named rule, no ship verdict | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Score on overall impression with no rule cited"
re-run:   01-golden-set.jsonl -> row 1 now passes (0 scores without a named rule)
```

---

#### Common mistakes (seen for real)

- **The agent decides the release call or sets the threshold instead of handing it back** → move those into Step 4 as Reserved Decisions; the agent scores, the human decides.
- **The agent scopes the whole role instead of one step** → the goal reads *"runs QA"*; rewrite it to the single automated step (*"scores a batch against the rubric"*) and let the guardrails name what stays human (Step 1 + Step 3).
- **The `description` is generic** (*"a QA assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs and outputs (rubric + golden set → scored run) so it passes the Step-6 test.
- **Check criteria say "produces good scores"** → that can't be checked; name a test input and a number (Step 5: 30 entries scored, per-rule agreement reported, 0 sub-85% rules shipped).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The rules block is prose, not a numbered table** → write the table with numbers (≥ 85% agreement, 10/8/6/3/3 buckets), not adjectives — or the Module 1111 engine can't lift countable rules.
- **`guide=` / `topic=` drifted from the index** → the wiring lands your rules in the wrong guide; keep the two in sync with the QA module index → §4.2 QA Role-Agent Spec (**600-QA:Index**, curriculum repo: `./modules/600-qa/600-index.md`) "Engine guide target" (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded QA role-agent a teammate can load and run on a fresh AI feature without you — automating one QA step while the calibration, thresholds, and release call stay human. It is the module's contribution to the Module 1111 agent roster, shipped alongside the Deep eval pack — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/600-qa.md`; if you run Claude Code, copy the adapted file to `.claude/agents/600-qa.md`.

- **Role:** QA
- **Reads:** `runs/<feature-slug>/200-spec.md`, `runs/<feature-slug>/500-implementation.md`, `runs/<feature-slug>/700-data-design.md`, `runs/<feature-slug>/800-infra.md`, `runs/<feature-slug>/900-security-review.md`
- **Writes:** `runs/<feature-slug>/600-test-plan.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** acceptance criteria, risk score strictness, release decision, edge-case review, and high-impact review.
- **Fallback-gap instruction:** this Final Kata often automates one QA step. If it cannot produce the multi-input subagent test plan, record the gap and use `fallback-specs/600-qa.md` or `own+overlay`.
- **Adapter:** follow [`SUBAGENT_ADAPTER.md`](../1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md) and mark the source as `own`, `own+overlay`, or `fallback-after-gap`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://cursor.com/docs/context/rules)
