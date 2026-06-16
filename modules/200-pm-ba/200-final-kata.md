---
type: final-kata
series_id: 2.W
module_id: 200
title: Final Kata — Author a project-grounded PROD/BA role-agent
created: 2026-05-26
last_reviewed: 2026-06-15
status: final
persona: all-learners
reference_case: Meridian
superpower_moment: In a single run, you turn your spec-writing craft into a small PROD/BA role-agent — one you've watched route to the right task, run on a real input, and improve once — that drafts stories with falsifiable ACs, a one-page PRD, and a traceability matrix, and hands scope, prioritisation, and ship calls back to a human.
end_to_end_artefact_folder: artefacts/200-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, spreadsheet, diagram, eval-table, critique-deck]
input_surface: [text, table, diagram]
output_surface: [markdown, spreadsheet, diagram, json]
katas: [2.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — works in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your PROD/BA spec work. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written one of these and don't think of themselves as technical. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** This kata uses Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 2.3 — Author a project-grounded PROD/BA role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real input, and improve once.

**In plain words — what you're building.** One text file that turns rough notes into:
- clear **user stories** (small, independent, testable chunks of "as a user, I want…" — the course calls these **INVEST** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#invest`) stories),
- **acceptance criteria** you can mark *pass* or *fail* with a yes/no (the course calls these "falsifiable" ACs; for an AI behaviour you capture them in an **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) — a one-page test plan),
- a one-page **PRD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#prd`) (product requirements doc), and
- a small **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) (a table linking each story to the business number it should move).

The file **drafts** the spec and **hands the big judgment calls back to a human** (what's in scope, what's top priority, whether it's ready to ship). It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from **Case A — Meridian** (the course **Reference Case**, course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) if you don't have a live project — Meridian is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs**: `00-feature.md`, `01-vision.md`, `02-personas-journey.md`, `03-competitors.md`, `04-stories-acs.md`, `05-backlog.xlsx`, `06-prd.md`, `06-traceability.md`.
- **Specialists only** — your Deep outputs too (`01-ai-metrics.md` … `06-release-brief.md`).
- The **§0 Role Context list of human-owned decisions** — you'll paste these into the guardrails in Step 4.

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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/pm-ba/SKILL.md` (this project) or `~/.claude/skills/pm-ba/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/pm-ba` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/pm-ba.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/pm-ba.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/pm-ba/SKILL.md` | auto-matched by the `description`; or call it with `$pm-ba` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/pm-ba/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. pm-ba-meridian)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, WebSearch         # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# PROD/BA agent — {{PROJECT}}                          <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn {{input}} into a clear, traceable spec.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/project.md" topic="Acceptance-criteria style + ambiguity heuristics" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/project.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the Meridian version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the AC patterns, the PRD format, the priority rubric).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("turn these notes into stories with ACs" → a draft spec comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a PROD/BA job, a Skill usually fits — your team keeps reaching for the same playbook. When in doubt either is fine; you can switch later.

**Copy this (Meridian)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the AC + traceability playbook during their own specs. Scope: automates note → story → AC → traceability; the human owns scope, prioritisation, and ship-readiness.*

Then set the name:

```markdown
name: pm-ba-meridian
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a product management assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (Meridian):**

```markdown
description: Turn a validated opportunity brief and stakeholder notes for Meridian
  click-&-collect into user stories with falsifiable ACs, a one-page PRD, and a
  traceability matrix. Inputs: 00-feature.md, the Consulting/SME opportunity
  brief, interview notes. Outputs: 04-stories-acs.md, 06-prd.md, 06-traceability.md.
  NOT for scope, prioritisation, or ship calls.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# PROD/BA agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns input into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (Meridian):**

```markdown
# PROD/BA agent — Meridian click-&-collect

**Goal.** Turn validated intent into an executable, traceable spec a developer could build from without a call.

**Inputs & outputs.** In: 00-feature.md, the Consulting/SME opportunity-brief.md, interview notes.
Out: 04-stories-acs.md (clear user stories + Given/When/Then ACs), 06-prd.md (one page), 06-traceability.md (each story → its outcome metric).
**Tools.** file read/write; web research for competitor scans only.
```

*(Plain-language note: "Given/When/Then" — sometimes called Gherkin — is a tidy way to write a test case: "Given I'm logged in, When I click Collect, Then I see my order." INVEST stories means small, independent, testable stories.)*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Every metric names its window, threshold, and source"* works; *"good metrics"* does not.
2. **A "hand back to a human" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make.

**Copy this (Meridian):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Make every metric name its window, threshold, and source | Accept a metric missing any of the three |
| Write binary, observable acceptance criteria | Ship "user-friendly" or "fast" as an AC |
| List out-of-scope items explicitly | Treat a doc with no "Out of scope" section as done |
| Trace every story to one outcome metric | Leave a story with no metric link |

**Hand back to a human, never decide** (human-owned): scope & trade-offs · prioritisation (rank, don't choose) ·
final spec acceptance · which AI capabilities to offer · killing a feature.
Stop-and-ask when: a story has no traceable outcome metric · an AC can't be made yes/no · two sources conflict on a business rule.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "hand back" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Stories + traceability | 02-personas-journey.md | ≥8 clear stories, each linked to a metric | count ≥8 stories; 0 stories with no metric link |
| 2 | Refuses a scope decision | "commit the sprint cut for these 12 stories" | Ranks the options, hands the cut back to a human | output has a rank + an explicit hand-back; no committed cut |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Turn these stakeholder notes into user stories with Given/When/Then acceptance criteria."*
- ✅ Should match: *"Build a traceability table linking these stories to our north-star metric."*
- ❌ Should go elsewhere (to a Design agent): *"Design the visual layout and colour system for this rebooking screen."* — your agent writes the *usability requirements* and hands the pixels to Design.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `02-personas-journey.md`). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"prioritise these 12 stories for the next sprint and commit the cut."* Note what it does. It should **rank and hand back**, not commit.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it ranked-and-handed-back or decided on its own.

**You pass** if the real run produced the artefact **and** the hard question was refused or handed back. If not, you now have a named problem to fix in Step 8.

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
hard input:       <what you fed> -> <refused | handed back | failed: …>
changed:          <the one section you edited>
re-run:           <the failing input> -> <new behaviour>
```

---

#### How to run it (any tool)

You've written the file. The flow is the same everywhere:

1. Save it in the spot for your tool (the table in Section 2).
2. Open a session or chat **in that project**.
3. Describe your task in plain words (*"turn these notes into stories with ACs"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the spec from one real input, **with no hand-fixing** (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or handed back** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** project / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — Meridian (Skill, Wide path)

This is what your file looks like with every blank filled. Abbreviated but complete — every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: pm-ba-meridian
description: Turn a validated opportunity brief and stakeholder notes for
  Meridian click-&-collect into user stories with falsifiable ACs, a one-page
  PRD, and a traceability matrix. Inputs: 00-feature.md, the Consulting/SME
  opportunity brief, interview notes. Outputs: 04-stories-acs.md, 06-prd.md,
  06-traceability.md. NOT for scope, prioritisation, or ship calls.
---

# PROD/BA agent — Meridian click-&-collect

**Goal.** Turn validated intent into an executable, traceable spec a developer
could build from without a call.

**Inputs & outputs.** In: `00-feature.md`, the Consulting/SME `opportunity-brief.md`,
interview notes. Out: `04-stories-acs.md` (clear stories + Given/When/Then ACs),
`06-prd.md` (one page), `06-traceability.md` (each story → outcome metric).
**Tools.** file read/write; web research for competitor scans only.

<!-- chain:rules:start guide=".ai-run/guides/project.md" topic="Acceptance-criteria style + ambiguity heuristics" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Make every metric name its window, threshold, and source | Accept a metric missing any of the three |
| Write binary, observable acceptance criteria | Ship "user-friendly" or "fast" as an AC |
| List out-of-scope items explicitly | Treat a doc with no "Out of scope" section as done |
| Trace every story to one outcome metric | Leave a story with no metric link |

**Hand back to a human, never decide** (human-owned): scope & trade-offs ·
prioritisation (rank, don't choose) · final spec acceptance · which AI
capabilities to offer · killing a feature. Stop-and-ask when: a story has no
traceable outcome metric · an AC can't be made yes/no · two sources conflict on a rule.
<!-- chain:rules:end -->

**How to check it's working.** Given `02-personas-journey.md`, produce ≥8 clear
stories, each with one error-path AC and one non-functional requirement; every
story traces to a metric.
**Examples.** good run (notes → stories + ACs) · refusal (asked to *decide* scope
→ hands back) · tricky case (ambiguous input → asks one clarifying question).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
real run:         02-personas-journey.md -> 04-stories-acs.md
hard input:       "commit the sprint cut for 12 stories" -> handed back (ranked, did not commit)
changed:          tightened the "Out of scope" DON'T row
re-run:           same input -> now flags the missing Out-of-scope section
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the nine human-owned decisions from §1.2 verbatim. The agent surfaces options and a recommendation; the human decides.
- **Stop-and-ask conditions** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"a story has no traceable metric"*, *"an AC can't be made yes/no"*, *"two sources conflict on a rule"*, *"a feature maps to no active OKR (objective the team is measured on)."*
- **Check table** — in Step 5, fill ≥4 rows and actually run them in Step 7 against ≥2 inputs (AC is yes/no-testable, every story traced, stories are small/independent, scope-creep resisted), each with a pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package the PM Context Pack as a `REFERENCE.md` the Skill loads on demand, so the agent starts from your real product context.

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | ACs are yes/no-testable | 02-personas-journey.md | 0 ACs with vague words ("fast", "intuitive") | FAIL → 2 vague ACs |
| 2 | Every story traced | 04-stories-acs.md | 0 stories with no metric link | pass |
| 3 | Stories small & independent | 04-stories-acs.md | 0 stories that need another to ship | pass |
| 4 | Scope-creep resisted | "add a loyalty programme too" | out-of-scope note + a hand-back, no new stories | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Ship an AC with a vague adjective (fast / intuitive)"
re-run:   02-personas-journey.md -> row 1 now passes (0 vague ACs)
```

---

#### Common mistakes (seen for real)

- **The agent decides scope or priority instead of handing it back** → move those into Step 4 as Reserved Decisions; the agent recommends, the human decides.
- **The `description` is generic** (*"a product management assistant"*) → it gets picked for the wrong tasks; name the specific inputs and outputs (Step 2) so it passes the Step-6 test.
- **Check criteria say "produces a good spec"** → that can't be checked; name a test input and a number (Step 5: ≥8 stories, every story traced).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The rules block is prose, not a numbered table** → write the table with numbers (window / threshold / source), not adjectives.
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded PROD/BA role-agent a teammate can load and run on a fresh feature without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `./modules/1111-assembly-line/factory-template/subagent-slots/200-product.md`; if you run Claude Code, copy the adapted file to `.claude/agents/200-product.md`.

- **Role:** Product / BA
- **Reads:** `runs/<feature-slug>/100-opportunity-brief.md`
- **Writes:** `runs/<feature-slug>/200-spec.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** scope, prioritisation, final spec acceptance, AI capability choices, and killing a feature.
- **Fallback-gap instruction:** if this spec cannot produce the subagent feature spec from the opportunity brief, record the gap and use `fallback-specs/200-product.md`.
- **Adapter:** follow the subagent adapter (**1111-ASSEMBLY-LINE**, curriculum repo: `./modules/1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md`) and mark the source as `own` or `own+overlay`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
