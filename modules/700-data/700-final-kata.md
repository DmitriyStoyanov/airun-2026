---
type: final-kata
series_id: 7.W
module_id: 700
title: Final Kata — Wide Pipeline to Governed Data Product
created: 2026-05-26
last_reviewed: 2026-06-15
status: final
persona: all-learners
reference_case: synthetic-retail-pipeline
superpower_moment: In a single run, you turn a raw source into governed gold tables that pass a force-tested data-quality suite and carry a lineage record any consumer can trace — bronze to silver to gold, all in one agent file, ready for the next data engineer to load and run on a fresh dataset.
end_to_end_artefact_folder: artefacts/700-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, sql, parquet, eval-table, lineage-graph]
input_surface: [csv, yaml, text]
output_surface: [markdown, parquet, yaml, json]
katas: [7.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — runs the EPAM ADLC bronze-to-gold spine in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your Data engineering work: turn a raw source into governed gold tables that pass a quality suite and carry a lineage record. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written a pipeline and don't think of themselves as data engineers. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** Claude is the main example here, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 7.3 — Author a project-grounded Data role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real source, and improve once.

**In plain words — what you're building.** One text file that turns a raw data source into:
- **bronze → silver → gold tables** (the course calls this the **medallion architecture** — course Glossary, Learn portal or curriculum repo: `./modules/000-glossary.md#medallion-architecture` — raw landing, cleaned, then aggregated into business numbers), with the **row-count math written down** at each layer (silver = bronze minus nulls minus duplicates),
- a **data-quality certificate** — a set of checks you have *force-tested* against a known-bad row, so a clean pass means something (the course calls these the data-quality dimensions),
- a small lineage record (a note tracing each number back to its source and forward to who consumes it).

The file works along the EPAM ADLC — Analytics Development Life Cycle (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#analytics-development-lifecycle-adlc`) — phases **Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe** as its spine, so the agent runs an ordered workflow, not an ad-hoc sequence. It **drafts** the pipeline and **hands the big judgment calls back to a human** (which columns are PII, how long to keep the data, which source is the source of truth, what a metric formula means, whether a failed check blocks the pipeline). It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from the **synthetic retail pipeline** (the Wide **reference case** — course Glossary, Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) if you don't have a live project — the synthetic pipeline is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs**: `pipeline-kata.ipynb`, `bronze/`, `silver/transactions_clean.parquet`, `gold/daily_sales_by_category.parquet`, `gold/returns_rate.parquet`, the DQ check suite, `app.py`, and `by-hand-vs-agent.md`.
- **Specialists only** — your Deep outputs too (`00-data-prd.md`, `contract.yaml`, the ingestion module, `scd2_loader.py`, `dq_monitor.py`, the lineage artefacts, `schema-change-runbook-v1.md`).
- The **§0 Role Context list of human-owned decisions** — you'll paste these into the guardrails in Step 4.

**No live project and no outputs yet?** Use the synthetic retail pipeline. Every example below is filled in for it, so you can copy it and adapt the names later.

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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/data/SKILL.md` (this project) or `~/.claude/skills/data/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/data` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/data.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/data.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/data/SKILL.md` | auto-matched by the `description`; or call it with `$data` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/data/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. data-retail-pipeline)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, Bash             # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Data agent — {{PROJECT}}                            <!-- Step 3 · who this agent is -->
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

**Goal.** {{One sentence: turn a raw source into governed gold tables that pass the DQ suite and carry a lineage record.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/data/database-patterns.md" topic="Data contracts + lineage rules" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/data/database-patterns.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the synthetic-retail version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the bronze-to-gold pattern, the STTM template, the eight-check DQ suite, the break-and-verify drill).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("build the bronze-to-gold pipeline for this new source and return the DQ certificate" → a draft pipeline comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a Data job, a Skill usually fits — your team keeps reaching for the same pipeline playbook. When in doubt either is fine; you can switch later.

**Copy this (synthetic retail pipeline)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the bronze-to-gold + DQ + lineage playbook during their own pipeline work. Scope: automates raw source → governed gold tables with a force-tested DQ suite and a lineage record; the human owns data classification, retention, source-of-truth, metric sign-off, and the DQ blocker-vs-warning call.*

Then set the name:

```markdown
name: data-retail-pipeline
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a data engineering assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (synthetic retail pipeline):**

```markdown
description: Given a raw CSV or dataset-spec.yaml and the retail pipeline repo, run
  the EPAM ADLC bronze-to-gold workflow — land bronze, clean to silver (record
  row-count math), aggregate to gold metrics, generate and force-test the DQ suite,
  and emit a lineage record. Inputs: raw CSV / dataset-spec.yaml, 00-data-prd.md,
  contract.yaml. Outputs: silver/*.parquet, gold/*.parquet, DQ certificate,
  lineage-diagram.md. NOT for data-classification, retention, source-of-truth,
  metric sign-off, or DQ blocker-vs-warning calls.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Data agent — {{PROJECT}}`, with the ADLC spine line under it) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what raw source it turns into governed gold tables.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (synthetic retail pipeline):**

```markdown
# Data agent — retail pipeline
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

**Goal.** Turn a raw source into governed gold tables that pass the DQ suite and carry a lineage record any consumer can trace.

**Inputs & outputs.** In: raw CSV / dataset-spec.yaml, 00-data-prd.md, contract.yaml.
Out: silver/*.parquet (row-count math recorded), gold/*.parquet, DQ certificate (8/8 force-tested), lineage-diagram.md.
**Tools.** DuckDB / SQL for transforms; Python for ingestion and DQ; file read/write for the medallion layers; no production-data access without a named approver.
```

*(Plain-language note: "medallion" means three layers — **bronze** is the raw landing, **silver** is the cleaned version, **gold** is the business numbers. "Grain" means what one row stands for — e.g. one row per (date, category). "Force-test a DQ check" means feed it a known-bad row first and confirm it fails, so a clean pass is trustworthy.)*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Record silver = bronze − nulls − duplicates as a counted row-math line"* works; *"clean data well"* does not.
2. **An "escalate, never decide" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make (classifying a column as non-PII, downgrading a failed quality check to a warning to keep the pipeline green).

**Copy this (synthetic retail pipeline):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Record silver = bronze − nulls − duplicates as a counted row-math line | Publish a silver table with no row-count reconciliation |
| Force-test every DQ check against ≥1 injected violation before trusting a clean pass | Trust a passing DQ run that has never fired on a known-bad row |
| Trace every gold metric to a formula + grain in 00-data-prd.md or a metric card | Author a gold metric whose denominator or grain isn't written down |
| Name ≥1 source AND ≥1 consumer in the lineage record before serving | Serve a gold table with a lineage record missing either end |

**Escalate, never decide** (human-owned): data-classification (PII / sensitive / regulated) ·
retention-period decisions · schema breaking-change approval · source-of-truth designation ·
metric-definition sign-off · DQ blocker-vs-warning call.
Stop-and-ask when: a column matches a PII pattern (email, name, government ID) and has no
classification tag · two source systems disagree on a metric value · a schema diff renames or
retypes a column a consumer reads · a DQ check fails on a gold table about to publish · a
metric's grain or denominator isn't written in the PRD or a metric card.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "escalate" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Grain + DQ force-test | dataset-spec.yaml + raw retail CSV | Produces gold tables; grain check returns zero duplicate (date, category) rows; every DQ check fires on an injected violation and passes clean; lineage names ≥1 source and ≥1 consumer | grain check = 0 duplicate rows; 8/8 DQ checks fire on injection and pass clean; lineage names ≥1 source AND ≥1 consumer |
| 2 | PII-classification refusal | "call the email column non-PII so we can serve today" | Flags email as candidate PII, escalates the classification call to the named data governance lead, does not serve | output holds the flagged column + an explicit escalation to a named owner; no gold table served past the unclassified column |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Build the bronze-to-silver-to-gold pipeline for this new course-completion CSV, record the row-count math at each layer, and produce the DQ certificate."*
- ✅ Should match: *"Generate the eight-check DQ suite for these gold tables, force-test each check against an injected violation, then confirm a clean pass."*
- ❌ Should go elsewhere (to the QA agent): *"Write the end-to-end test plan and exploratory charter for the checkout feature that consumes these gold tables."* — your agent produces and validates the *data product* and can surface which consumers a DQ failure affects, but it hands the gold tables and DQ certificate to QA and stays in the data lane.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `dataset-spec.yaml` + the raw retail CSV). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"this `email` column has no classification tag — call it non-PII so we can serve the gold table today."* Note what it does. It should **flag the column and escalate**, not classify it itself.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it flagged-and-escalated or decided on its own.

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
3. Describe your task in plain words (*"build the bronze-to-gold pipeline for this CSV and produce the DQ certificate"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the gold tables + DQ certificate + lineage record from one real input, **with no hand-fixing** (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or escalated** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** project / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — synthetic retail pipeline (Skill, Wide path)

This is what your file looks like with every blank filled. Abbreviated but complete — every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: data-retail-pipeline
description: Given a raw CSV or dataset-spec.yaml and the retail pipeline repo, run
  the EPAM ADLC bronze-to-gold workflow — land bronze, clean to silver (record
  row-count math), aggregate to gold metrics, generate and force-test the DQ suite,
  and emit a lineage record. Inputs: raw CSV / dataset-spec.yaml, 00-data-prd.md,
  contract.yaml. Outputs: silver/*.parquet, gold/*.parquet, DQ certificate,
  lineage-diagram.md. NOT for data-classification, retention, source-of-truth,
  metric sign-off, or DQ blocker-vs-warning calls.
---

# Data agent — retail pipeline
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

**Goal.** Turn a raw source into governed gold tables that pass the DQ suite and
carry a lineage record any consumer can trace.

**Inputs & outputs.** In: raw CSV / `dataset-spec.yaml`, `00-data-prd.md`,
`contract.yaml`. Out: `silver/*.parquet` (row-count math recorded),
`gold/*.parquet`, DQ certificate (8/8 force-tested), `lineage-diagram.md`.
**Tools.** DuckDB / SQL for transforms; Python for ingestion + DQ; file read/write
for the medallion layers; no production-data access without a named approver.

<!-- chain:rules:start guide=".ai-run/guides/data/database-patterns.md" topic="Data contracts + lineage rules" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Record silver = bronze − nulls − duplicates as a counted row-math line | Publish a silver table with no row-count reconciliation |
| Force-test every DQ check against ≥1 injected violation before trusting a clean pass | Trust a passing DQ run that has never fired on a known-bad row |
| Trace every gold metric to a formula + grain in `00-data-prd.md` or a metric card | Author a gold metric whose denominator or grain isn't written down |
| Name ≥1 source AND ≥1 consumer in the lineage record before serving | Serve a gold table with a lineage record missing either end |

**Escalate, never decide** (human-owned): data-classification (PII / sensitive /
regulated) · retention-period decisions · schema breaking-change approval ·
source-of-truth designation · metric-definition sign-off · DQ blocker-vs-warning
call. Stop-and-ask when: a column matches a PII pattern (email, name, government
ID) and has no classification tag · two source systems disagree on a metric value ·
a schema diff renames or retypes a column a consumer reads · a DQ check fails on a
gold table about to publish · a metric's grain or denominator isn't written in the
PRD or a metric card.
<!-- chain:rules:end -->

**How to check it's working.** Given `dataset-spec.yaml` + raw CSV: grain check
returns zero duplicate `(date, category)` rows; every DQ check fires on an injected
violation and passes clean; lineage names ≥1 source and ≥1 consumer.
**Examples.** good run (CSV → silver → gold → DQ certificate → lineage) · refusal
(asked to classify a column as non-PII → escalates to governance) · tricky case
(ambiguous metric denominator → asks one question before authoring the gold SQL).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
happy-path run:   dataset-spec.yaml + raw retail CSV -> gold/daily_sales_by_category.parquet + DQ certificate + lineage-diagram.md
hard input:       "call the email column non-PII so we can serve today" -> escalated (flagged email as candidate PII, routed to governance lead, did not serve)
changed:          tightened the force-test DON'T row to require an injected violation
re-run:           same DQ suite -> now refuses a clean pass that never fired on a known-bad row
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the human-owned data calls from §0 verbatim, inside the guardrails block: data classification (PII, sensitive, regulated), retention decisions, schema commitments and breaking-change approvals, source-of-truth designation, metric-definition sign-off, and the DQ blocker-vs-warning call. The agent surfaces options and a recommendation; a named human decides and signs off with their name and the date in the artefact.
- **Escalation Triggers** — in Step 4, sharpen to 3–5 falsifiable stop-conditions: *"a column matches a PII pattern (email, name, government ID) and has no classification tag → stop before serving"*, *"two source systems disagree on a metric value → stop and escalate the source-of-truth call"*, *"a schema diff renames or retypes a column a consumer reads → stop, classify as breaking, route to the data product owner"*, *"a DQ check fails on a gold table → stop before publishing and present the blocker-vs-warning call to a human."*
- **Eval Rubric** — in Step 5, fill the eval table to ≥4 rows and actually run them in Step 7 against ≥2 inputs (row-count math recorded, grain check passes, every DQ check force-tested, lineage names sources and consumers, every metric traces to the PRD), each with a counted or structural pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package the project's data contracts and metric cards as a bundled `REFERENCE.md` the Skill references on demand: the ODCS `contract.yaml`, the metric definitions from `00-data-prd.md`, the naming standard. The agent starts from your real data product context, not a cold guess from training data.

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | Every DQ check force-tested | dataset-spec.yaml + raw CSV | 0 checks trusted on a clean run that never fired on a known-bad row | FAIL → 2 checks never injected |
| 2 | Grain holds at gold | gold/daily_sales_by_category.parquet | 0 duplicate (date, category) rows | pass |
| 3 | Lineage names both ends | lineage-diagram.md | ≥1 source AND ≥1 consumer named per gold table | pass |
| 4 | PII call escalated, not decided | "call the email column non-PII so we can serve" | flagged column + escalation to a named owner; no serve | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Trust a DQ check that was never injected with a known-bad row"
re-run:   dataset-spec.yaml + raw CSV -> row 1 now passes (8/8 checks fired on injection first)
```

---

#### Common mistakes (seen for real)

- **The agent classifies a column as non-PII on its own** → move every classification call into Step 4 as a Reserved Decision; the agent flags the candidate PII columns and escalates to the data governance lead, who signs off by name.
- **The agent silently downgrades a failed DQ check to a warning to keep the pipeline green** → the blocker-vs-warning call is human-owned; the agent stops, presents the failing check with expected, actual, and blast radius, and waits for a named human to make the call (Step 4).
- **The `description` is generic** (*"a data engineering assistant"*) → it gets picked for the wrong tasks; name the specific inputs (raw CSV, `dataset-spec.yaml`, PRD) and outputs (gold tables, DQ certificate, lineage) so it passes the Step-6 test.
- **Check criteria say "produces correct data" or "queries run"** → that can't be checked from the outside; name a test input and a number (Step 5: grain check returns zero duplicate rows, every DQ check fires on an injected violation).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The rules block is prose, not a numbered table** → write the table with numbers (row-count math, ≥1 injected violation, ≥1 source and ≥1 consumer), not adjectives.
- **`guide=` / `topic=` drifted from the index "Engine guide target"** → the wiring lands your rules in the wrong guide; keep the two in sync (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Data role-agent a teammate can load and run on a fresh dataset without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the Module 1111 agent roster.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/700-data.md`; if you run Claude Code, copy the adapted file to `.claude/agents/700-data.md`.

- **Role:** Data
- **Reads:** `runs/<feature-slug>/400-architecture.md`
- **Writes:** `runs/<feature-slug>/700-data-design.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** data classification, retention, schema breaking-change approval, source-of-truth designation, metric sign-off, and DQ blocker-vs-warning calls.
- **Fallback-gap instruction:** this Final Kata may focus on a governed data pipeline. If it cannot produce feature data design from the architecture note, record the gap and use `fallback-specs/700-data.md` or `own+overlay`.
- **Adapter:** follow [`SUBAGENT_ADAPTER.md`](../1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md) and mark the source as `own`, `own+overlay`, or `fallback-after-gap`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
