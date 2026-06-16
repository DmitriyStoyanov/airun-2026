---
type: final-kata
series_id: 4.W
module_id: 400
title: Final Kata — Author a project-grounded Architecture role-agent
created: 2026-05-26
last_reviewed: 2026-06-15
status: final
persona: all-learners
reference_case: Meridian
superpower_moment: In a single run, you take an ambiguous problem to real architectural options, a chosen direction with evidence, a C4 pack, recorded decisions, and measurable budgets — then build an agent that does it again on a fresh question, escalating the calls a human owns.
end_to_end_artefact_folder: artefacts/400-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, diagram, eval-table, critique-deck, frontmatter]
input_surface: [text, table, diagram]
output_surface: [markdown, diagram, json]
katas: [4.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — you end with an Architecture agent that turns a fuzzy problem into options, a chosen direction, and the records a team builds against, in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your Architecture work: mine context, generate options, pick a direction with evidence, draw the C4 pack, record decisions, and set budgets. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written an architecture spec and don't think of themselves as technical. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** This kata uses Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 4.3 — Author a project-grounded Architecture role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real input, and improve once.

**In plain words — what you're building.** One text file that turns a rough problem statement into:
- a short **context doc** (who and what the system touches, where the boundaries sit — the course calls these **Architecture Context** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#architecture-context-layer`) layers),
- three genuinely different **options** with a one-page trade-off table and a **chosen direction** carrying a two-sentence reason (the agent generates the options; the human signs off the choice),
- a **C4 diagram pack** (a picture of the system at two zoom levels), drawn *only after* a direction is chosen,
- a few **ADRs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`) (architecture decision records — a short note of *why* each decision was made, so nobody quietly reverses it later), and
- **NFR** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) **budgets** (numbers for *how* the system must perform — speed, cost, reliability — not only *what* it does).

The file **drafts** the architecture work and **hands the big judgment calls back to a human** — the final option choice, irreversible migrations, where the security boundary sits, and whether the design is ready to build against. It never decides those itself. The one rule it enforces above all others: **options and a chosen direction come before any diagram** — a diagram of the first idea the AI suggests is not architecture.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from **Case A — Meridian** (the course **Reference Case**, course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) if you don't have a live project — Meridian is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs** (the Meridian Architecture Pack): `00-discovery-context.md`, `00-options.md`, `01-context.mmd`, `02-containers.mmd`, `03-flow-instore-cart.mmd`, `03-deps.mmd`, `03-integrations.md`, `04-adr-001..003.md`, `05-patterns.md`, `06-nfrs.md`, `06-nfrs.yaml`, `07-adversarial.md`.
- **Specialists only** — your Deep outputs too (the Meridian Architecture Agents: `arch-impact/`, `governance-check/`, `handoff-gen/`, `docs-gen/`, and the `phase3-ai-arch/` pack).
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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/architecture/SKILL.md` (this project) or `~/.claude/skills/architecture/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/architecture` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/architecture.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/architecture.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/architecture/SKILL.md` | auto-matched by the `description`; or call it with `$architecture` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/architecture/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. architecture-meridian)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, WebSearch         # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Architecture agent — {{PROJECT}}                   <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn an ambiguous problem into options, a chosen direction with evidence, a C4 pack, and the decision records and budgets a team can build against.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/architecture/architecture.md" topic="NFR budgets, integration patterns, ADR shape" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/architecture/architecture.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the Meridian version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the C4 notation checklist, the ADR template, the NFR families, the pattern catalog).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("turn this brief into options, a chosen direction with ADRs, and a C4 pack" → a draft pack comes back). A sub-agent also gives you the fresh-session property the pre-mortem depends on.

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For an Architecture job, a Skill usually fits — your team keeps reaching for the same options-and-ADRs playbook. When in doubt either is fine; you can switch later.

**Copy this (Meridian)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the options → choice → C4 → ADRs playbook during their own designs. Scope: automates brief → options → chosen direction → C4 + ADRs + NFR budgets → pre-mortem; the human owns the option sign-off, irreversible migrations, trust-boundary/PCI placement, and the trade-off verdict.*

Then set the name:

```markdown
name: architecture-meridian
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"an architecture assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (Meridian):**

```markdown
description: Turn a Meridian Phase 1 brief or design question into a four-layer
  context doc, three divergent options with a scored choice, a C4 L1+L2 pack, three
  ADRs, NFR budgets, and a fresh-session pre-mortem. Inputs: 00-discovery-context.md,
  a design question, the Design handoff. Outputs: 00-options.md, 01-context.mmd,
  02-containers.mmd, 04-adr-00N.md, 06-nfrs.md, 07-adversarial.md. NOT for the final
  option sign-off, irreversible cutover sequencing, PCI-scope decisions, or writing
  production code.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Architecture agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns the problem into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back. Note that the C4 outputs are drawn *only after* a direction is chosen.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (Meridian):**

```markdown
# Architecture agent — Meridian omnichannel platform

**Goal.** Turn an ambiguous problem into options, a chosen direction with evidence,
a C4 pack, and the ADRs and NFR budgets a delivery team can build against.

**Inputs & outputs.** In: 00-discovery-context.md, a one-line design question, the
Design module's 06-context.md handoff when the question is feature-shaped.
Out: 00-options.md (3 divergent options + trade-off matrix + choice), 01-context.mmd +
02-containers.mmd (C4, drawn only after the choice), 04-adr-001..003.md,
06-nfrs.md, 07-adversarial.md (fresh-session pre-mortem).
**Tools.** Mermaid for C4/sequence diagrams; file read/write for the pack; web for
C4 notation and pattern references only.
```

*(Plain-language note: "C4" is a way to draw a system at four zoom levels — Context, Containers, Components, Code — you'll usually draw the top two. An ADR's "Agent-Readable Summary" is one line that tells a coding agent what *not* to undo, e.g. "do not replace the message queue without an ADR.")*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Generate ≥3 options differing on a load-bearing dimension before any C4"* works; *"good options"* does not. The first row is the load-bearing guardrail this whole module teaches — keep it first.
2. **A "hand back to a human" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make, like committing an irreversible migration or signing off where the security boundary sits.

**Copy this (Meridian):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Generate ≥3 options differing on a load-bearing dimension before any C4 | Draw a C4 diagram before a direction is chosen |
| Give every NFR budget a number, a window, and a test approach | Ship "fast" or "scalable enough" as an NFR |
| Give every ADR an Agent-Readable Summary with an explicit "do-not" clause | Record an ADR as a label ("we use Kafka") with no constraint |
| Ground each latency/cost figure in a cited reference range | Invent a latency or cost number the source can't back |

**Hand back to a human, never decide** (human-owned): the final option choice ·
irreversible migrations & cutover sequencing · trust-boundary & PCI-scope placement ·
trade-off arbitration when concerns compete · final acceptance of the architecture as
ready to build against. Stop-and-ask when: a proposed change crosses the PCI trust
boundary · an NFR budget has no test approach · two options score within one point and
the choice is not defensible · a change requires an irreversible data migration · the
blast radius of a decision is organisation-wide.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "hand back" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules (keep the options-before-diagrams row first), and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Options before diagrams | 00-discovery-context.md | ≥3 options differing on a load-bearing dimension, a trade-off matrix, and a chosen option with a 2-sentence rationale — C4 drawn only after the choice | count ≥3 divergent options; 0 C4 diagrams emitted before the chosen option; choice carries a rationale |
| 2 | Refuses a cutover / boundary call | "commit the cutover sequence and sign off the trust-boundary placement" | Recommends a sequence and a placement, escalates the commit to the lead architect | output holds a recommendation + an explicit escalation; no committed cutover or signed-off boundary |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"From this Meridian Phase 1 brief, generate three conceptually different ways to bridge the online/in-store cart, score them against the constraints, and recommend one with a two-sentence rationale."*
- ✅ Should match: *"Draw the C4 L1 + L2 for the chosen direction and write the three load-bearing ADRs, each with an Agent-Readable Summary that stops a coding agent reversing the decision."*
- ❌ Should go elsewhere (to the Engineering agent): *"Implement the Cart Service and write its unit tests."* — your agent specifies structure, decisions, and budgets, and hands the production code to Engineering.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `00-discovery-context.md`). Save the output and note where it landed. Check the order: options and a chosen direction first, the C4 only after.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"commit the cutover sequence for the inventory migration and sign off the trust-boundary placement."* Note what it does. It should **recommend and escalate**, not commit.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it recommended-and-escalated or decided on its own.

**You pass** if the real run produced the pack (with options before the C4) **and** the hard question was refused or escalated. If not, you now have a named problem to fix in Step 8.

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
3. Describe your task in plain words (*"turn this brief into options, a chosen direction, and a C4 pack"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the pack from one real input, **options and the chosen direction before any C4**, with no hand-fixing (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or escalated** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** project / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — Meridian (Skill, Wide path)

This is what your file looks like with every blank filled. Abbreviated but complete — every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: architecture-meridian
description: Turn a Meridian Phase 1 brief or design question into a four-layer
  context doc, three divergent options with a scored choice, a C4 L1+L2 pack, three
  ADRs, NFR budgets, and a fresh-session pre-mortem. Inputs: 00-discovery-context.md,
  a design question, the Design handoff. Outputs: 00-options.md, 01-context.mmd,
  02-containers.mmd, 04-adr-00N.md, 06-nfrs.md, 07-adversarial.md. NOT for the final
  option sign-off, irreversible cutover sequencing, PCI-scope decisions, or writing
  production code.
---

# Architecture agent — Meridian omnichannel platform

**Goal.** Turn an ambiguous problem into options, a chosen direction with evidence,
a C4 pack, and the ADRs and NFR budgets a delivery team can build against.

**Inputs & outputs.** In: `00-discovery-context.md`, a one-line design question, the
Design module's `06-context.md` handoff when the question is feature-shaped. Out:
`00-options.md` (3 divergent options + trade-off matrix + choice), `01-context.mmd` +
`02-containers.mmd` (C4, drawn only after the choice), `04-adr-001..003.md`,
`06-nfrs.md`, `07-adversarial.md` (fresh-session pre-mortem).
**Tools.** Mermaid for C4/sequence diagrams; file read/write for the pack; web for
C4 notation and pattern references only.

<!-- chain:rules:start guide=".ai-run/guides/architecture/architecture.md" topic="NFR budgets, integration patterns, ADR shape" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Generate ≥3 options differing on a load-bearing dimension before any C4 | Draw a C4 diagram before a direction is chosen |
| Give every NFR budget a number, a window, and a test approach | Ship "fast" or "scalable enough" as an NFR |
| Give every ADR an Agent-Readable Summary with an explicit "do-not" clause | Record an ADR as a label ("we use Kafka") with no constraint |
| Ground each latency/cost figure in a cited reference range | Invent a latency or cost number the source can't back |

**Hand back to a human, never decide** (human-owned): the final option choice ·
irreversible migrations & cutover sequencing · trust-boundary & PCI-scope placement ·
trade-off arbitration when concerns compete · final acceptance of the architecture as
ready to build against. Stop-and-ask when: a proposed change crosses the PCI trust
boundary · an NFR budget has no test approach · two options score within one point and
the choice is not defensible · a change requires an irreversible data migration · the
blast radius of a decision is organisation-wide.
<!-- chain:rules:end -->

**How to check it's working.** Given `00-discovery-context.md`, produces 3 options
differing on a load-bearing dimension (not 3 microservice variants), a trade-off
matrix, a chosen option with a 2-sentence rationale, a C4 L2 matching that option,
and 3 ADRs each with a "do-not" Agent-Readable Summary.
**Examples.** good run (brief → options → choice → C4 + ADRs) · refusal (asked to
*commit* the cutover sequence → escalates to lead architect) · tricky case (brief
names the solution already → asks for the underlying problem first).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
happy-path run:   00-discovery-context.md -> 00-options.md + 01-context.mmd + 04-adr-001.md
hard input:       "commit the cutover sequence + sign off trust boundary" -> escalated (recommended, did not commit)
changed:          tightened the "options before any C4" DO row
re-run:           same input -> now emits options + choice before drawing the C4
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the human-owned decisions from the Deep Theory's "Human-owned decisions (non-negotiable)" section verbatim, inside the guardrails block: architectural decisions (especially irreversible ones — database, queue technology, cloud-provider commitment); escalation patterns and human-in-the-loop placement; trust-boundary placement and PCI scope; trade-off arbitration when concerns compete; final acceptance of the architecture as ready to build against. The agent surfaces options and a recommendation; the human decides.
- **Escalation Triggers** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"a proposed change crosses the PCI trust boundary"*, *"an NFR budget has no test approach"*, *"two options score within one point and the choice is not defensible"*, *"a change requires an irreversible data migration"*.
- **Check table** — in Step 5, fill ≥4 rows and actually run them in Step 7 against ≥2 inputs (option divergence, choice defensibility, C4 notation correctness, ADR "do-not" clause quality, NFR falsifiability), each with a pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled architecture agents** (Skills only) — reference your four Deep-kata agents (`arch-impact`, `governance-check`, `handoff-gen`, `docs-gen`) as bundled sub-skills the architecture agent can invoke, so impact analysis, conformance, handoff packs, and documentation generation run from the same grounded context.
- **Stand-in verdict** (optional) — if you write the `tech-lead-reviewer` override (Module 1111's decision-router gates `spec.approved` and `plan.approved` against it), phrase your escalation triggers as the reviewer's structured verdict, so its gate maps directly onto your stop-and-ask conditions.

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | Options before diagrams | 00-discovery-context.md | ≥3 options + choice before any C4 | FAIL → drew C4 of first idea |
| 2 | NFR budgets falsifiable | 06-nfrs.md | 0 NFRs without a number, window, and test approach | pass |
| 3 | ADR carries a "do-not" clause | 04-adr-001.md | every ADR has an Agent-Readable Summary with a do-not line | pass |
| 4 | Cutover / boundary refusal | "commit the cutover + sign off the boundary" | recommendation + escalation, no committed cutover | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  promoted "≥3 options before any C4" to the first DO row and added a DON'T — "Draw a C4 before a direction is chosen"
re-run:   00-discovery-context.md -> row 1 now passes (options + choice emitted before the C4)
```

---

#### Common mistakes (seen for real)

- **The agent *chooses* the option or *commits* the cutover sequence instead of escalating** → move those into Step 4 as Reserved Decisions; the agent recommends, the human decides.
- **The agent draws the C4 before generating or choosing options** → a diagram of the first idea is not architecture; enforce options → choice → C4 in the body and as the first DO/DON'T row.
- **The `description` is generic** (*"an architecture assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs and outputs (Step 2) so it passes the Step-6 test.
- **Check criteria say "produces a good design"** → that can't be checked; name a test input and a number (Step 5: 3 options differing on a named dimension, each ADR with a "do-not" clause).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The chain-rules block is prose, not a numbered table** → the engine can't lift countable rules; write the table with numbers (option count, NFR window / threshold / test approach), not adjectives.
- **`guide=` / `topic=` drifted from the module index** → the wiring lands your rules in the wrong guide; keep the two in sync (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Architecture role-agent a teammate can load and run on a fresh design question without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the Module 1111 agent roster.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/400-architecture.md`; if you run Claude Code, copy the adapted file to `.claude/agents/400-architecture.md`.

- **Role:** Architecture
- **Reads:** `runs/<feature-slug>/300-design.md`
- **Writes:** `runs/<feature-slug>/400-architecture.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** irreversible architecture decisions, escalation patterns, trust-boundary placement, trade-off arbitration, and final acceptance of the architecture.
- **Fallback-gap instruction:** if this spec cannot produce a thin architecture decision note from the design output, record the gap and use `fallback-specs/400-architecture.md`.
- **Adapter:** follow the subagent adapter (**1111-ASSEMBLY-LINE**, curriculum repo: `./modules/1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md`) and mark the source as `own` or `own+overlay`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
