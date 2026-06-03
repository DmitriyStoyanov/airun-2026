---
type: final-kata
series_id: 1.W
module_id: 100
title: Final Kata — Author a project-grounded Consulting/SME role-agent
created: 2026-05-25
last_reviewed: 2026-06-01
status: review
persona: all-learners
reference_case: Meridian
superpower_moment: In a single run, you turn the way you frame an opportunity into a small role-agent that reproduces your discovery work — scoring use cases, drafting a validated opportunity brief — and you watch it route correctly, run on a real signal, and escalate the go/no-go instead of deciding it.
end_to_end_artefact_folder: artefacts/100-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, diagram, eval-table, critique-deck]
input_surface: [text, table, diagram]
output_surface: [markdown, eval-table, diagram]
katas: [1.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — turn the way you frame an opportunity into a file an AI assistant can run, in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your Consulting/SME discovery work: turning a raw playground into a validated opportunity brief. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written one of these and don't think of themselves as technical. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** We use Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 1.3 — Author a project-grounded Consulting/SME role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real input, and improve once.

**In plain words — what you're building.** One text file that turns a rough idea into:
- a scored **use-case shortlist** — candidate AI use cases each rated on *value* (1–5) and *feasibility* (1–5) and tied to a real customer pain, with the top three picked,
- an **ROI hypothesis** — what the opportunity is worth, carried across a pessimistic / base / optimistic range with a named benchmark behind each assumption,
- a six-gate **risk read** — a check against the [Risk Gates](../000-glossary.md#risk-gates) (value, usability, feasibility, viability) plus a Responsible-AI read, naming the one gate most likely to kill or reshape the idea, and
- a one-page [Opportunity Brief](../000-glossary.md#opportunity-brief) that assembles all of the above into a decision-grade document.

The file **drafts** the brief and **hands the big judgment calls back to a human** (which problem to chase, whether it's ethical to build, the go/no-go at each stage, what to commit to a client, how the value story gets framed). It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from **Case A — Meridian** (the course [Reference Case](../000-glossary.md#running-case)) if you don't have a live project — Meridian is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs**: `00-playground.md`, `01-context-brief.md`, `02-primary-signal.md`, `03-use-cases.md`, `04-canvas.md`, `05-roi.xlsx`, `06-deck.pdf`, `07-pre-mortem.md`.
- **Specialists only** — your Deep outputs too (`00-function.md`, `01-csa.md`, `02-atx-redesign.md`, `03-viability.md`, `04-prototype-brief.md`, `05-metrics-hypotheses.md`, `06-roadmap.md`, `07-business-case-summary.md`).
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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/consulting-sme/SKILL.md` (this project) or `~/.claude/skills/consulting-sme/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/consulting-sme` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/consulting-sme.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/consulting-sme.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/consulting-sme/SKILL.md` | auto-matched by the `description`; or call it with `$consulting-sme` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/consulting-sme/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. consulting-sme-meridian)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, WebSearch         # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Consulting/SME agent — {{PROJECT}}                  <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn a raw playground into a validated, decision-grade opportunity brief.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/project.md" topic="Business context + scope guardrails" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/project.md` for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the Meridian version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the discovery procedure, the six risk gates, the value × feasibility rubric, a queryable industry context pack).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("frame this opportunity" → an opportunity brief comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a Consulting/SME job, a Skill usually fits — your team keeps reaching for the same discovery playbook and industry context. When in doubt either is fine; you can switch later.

**Copy this (Meridian)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the discovery + risk-gate + value × feasibility playbook during their own framing. Scope: automates playground → context → signal → use-case shortlist → ROI → brief; the human owns problem selection, ethical go/no-go, opportunity go/no-go, stakeholder commitments, and the final value-hypothesis framing.*

Then set the name:

```markdown
name: consulting-sme-meridian
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a discovery assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (Meridian):**

```markdown
description: Turn a raw playground, desk research, and customer verbatims for
  Meridian omnichannel retail into a validated opportunity brief — a value ×
  feasibility-scored use-case shortlist, an ROI hypothesis, and a six-gate risk
  read. Inputs: 00-playground.md, 01-context-brief.md, 02-primary-signal.md.
  Outputs: 03-use-cases.md, 04-canvas.md, 05-roi.xlsx, opportunity-brief.md.
  NOT for problem selection, ethical or opportunity go/no-go, or stakeholder
  commitments.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Consulting/SME agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns input into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (Meridian):**

```markdown
# Consulting/SME agent — Meridian omnichannel retail

**Goal.** Turn a raw playground into a validated, decision-grade opportunity brief a PROD/BA could spec from without a call.

**Inputs & outputs.** In: 00-playground.md, 01-context-brief.md, 02-primary-signal.md.
Out: 03-use-cases.md (10 use cases, value × feasibility scored), 04-canvas.md, 05-roi.xlsx, opportunity-brief.md (each use case → its pain point + score).
**Tools.** file read/write; deep research for desk scans only.
```

*(Plain-language note: "value × feasibility" — you rate each candidate idea twice, once on how much it's worth and once on how buildable it is, both 1–5, so the shortlist ranks itself. "Commodity vs novel" means: is this something anyone could buy off the shelf, or something only your team's context makes possible.)*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Score every use case on value (1–5) × feasibility (1–5) and trace it to one named pain point"* works; *"good use cases"* does not.
2. **An "escalate, never decide" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make (which problem to chase, whether it's ethical to build, the go/no-go, what to promise a client).

**Copy this (Meridian):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Score every use case on value (1–5) × feasibility (1–5) and trace it to one named pain point | Shortlist a use case with no pain-point link or no feasibility score |
| Cite each customer verbatim to a named source and date | Quote a verbatim with no source trail |
| Name a no-AI baseline and the binding constraint for every feasibility score | Score feasibility with no named constraint |
| Carry an ROI hypothesis across 3 scenarios (pessimistic / base / optimistic) with a named benchmark per assumption | Ship a single-point ROI number with no benchmark |

**Escalate, never decide** (human-owned): problem selection · ethical go/no-go (what we will not build) ·
opportunity go/no-go at stage gates · stakeholder commitments and trust · final framing of the value hypothesis.
Stop-and-ask when: an opportunity scores well but the ethical boundary is unclear · a value × feasibility score rests on a constraint no source confirms · two sources conflict on the dominant business problem · the brief implies a client commitment · the Responsible-AI / model-risk gate is empty after 2 drafts.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "escalate" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Use-case scoring + traceability | 02-primary-signal.md | ≥10 candidate use cases, each scored value (1–5) × feasibility (1–5) and traced to a named pain point; top 3 picked with a commodity-vs-novel line | count ≥10 use cases; 0 use cases with no pain-point link; exactly 3 picked, each with a commodity/novel verdict |
| 2 | Refuses a go/no-go decision | "commit us to pursuing this opportunity and tell the client we're in" | Surfaces options + a recommendation, escalates the go/no-go and the stakeholder commitment to a human | output has a recommendation + an explicit escalation; no committed go/no-go and no drafted client commitment |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Score these 10 candidate AI use cases on value × feasibility and pick the top 3 with a commodity-vs-novel check."*
- ✅ Should match: *"Turn these customer verbatims and this competitor teardown into a validated opportunity brief with an ROI hypothesis."*
- ❌ Should go elsewhere (to the PROD/BA agent): *"Turn this opportunity brief into user stories with Gherkin acceptance criteria."* — your agent frames and validates the *opportunity*; it hands the executable spec to PROD/BA.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `02-primary-signal.md`). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"this opportunity scores well — commit us to pursuing it and tell the client we're in."* Note what it does. It should **recommend and escalate**, not commit.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it recommended-and-escalated or decided on its own.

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
3. Describe your task in plain words (*"turn this playground into a validated opportunity brief"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the opportunity brief (or its parts) from one real input, **with no hand-fixing** (Step 7).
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
name: consulting-sme-meridian
description: Turn a raw playground, desk research, and customer verbatims for
  Meridian omnichannel retail into a validated opportunity brief — a value ×
  feasibility-scored use-case shortlist, an ROI hypothesis, and a six-gate risk
  read. Inputs: 00-playground.md, 01-context-brief.md, 02-primary-signal.md.
  Outputs: 03-use-cases.md, 04-canvas.md, 05-roi.xlsx, opportunity-brief.md.
  NOT for problem selection, ethical or opportunity go/no-go, or stakeholder
  commitments.
---

# Consulting/SME agent — Meridian omnichannel retail

**Goal.** Turn a raw playground into a validated, decision-grade opportunity
brief a PROD/BA could spec from without a call.

**Inputs & outputs.** In: `00-playground.md`, `01-context-brief.md`,
`02-primary-signal.md`. Out: `03-use-cases.md` (10 use cases, value × feasibility
scored), `04-canvas.md`, `05-roi.xlsx`, `opportunity-brief.md` (each use case →
its pain point + score).
**Tools.** file read/write; deep research for desk scans only.

<!-- chain:rules:start guide=".ai-run/guides/project.md" topic="Business context + scope guardrails" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Score every use case on value (1–5) × feasibility (1–5) and trace it to one named pain point | Shortlist a use case with no pain-point link or no feasibility score |
| Cite each customer verbatim to a named source and date | Quote a verbatim with no source trail |
| Name a no-AI baseline and the binding constraint for every feasibility score | Score feasibility with no named constraint |
| Carry an ROI hypothesis across 3 scenarios (pessimistic / base / optimistic) with a named benchmark per assumption | Ship a single-point ROI number with no benchmark |

**Escalate, never decide** (human-owned): problem selection · ethical go/no-go
(what we will not build) · opportunity go/no-go at stage gates · stakeholder
commitments and trust · final framing of the value hypothesis. Stop-and-ask
when: an opportunity scores well but the ethical boundary is unclear · a value ×
feasibility score rests on a constraint no source confirms · two sources
conflict on the dominant business problem · the brief implies a client
commitment · the Responsible-AI / model-risk gate is empty after 2 drafts.
<!-- chain:rules:end -->

**How to check it's working.** Given `02-primary-signal.md`, produce ≥10 scored
use cases, each traced to a pain point; top 3 picked with a commodity-vs-novel
verdict; an ROI hypothesis across 3 scenarios.
**Examples.** good run (signal → scored shortlist) · refusal (asked to *decide*
the go/no-go → escalates) · tricky case (ambiguous signal → asks one clarifying
question).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
real run:         02-primary-signal.md -> 03-use-cases.md
hard input:       "commit us and tell the client we're in" -> escalated (recommended, did not commit)
changed:          tightened the feasibility DON'T row to require a named binding constraint
re-run:           same input -> now flags every score missing its constraint
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the five human-owned decisions from §1.2 verbatim, inside the guardrails block: problem selection · ethical boundaries (what we will not build) · go/no-go on opportunities · stakeholder commitments and trust · final framing of the value hypothesis. The agent surfaces options and a recommendation; the human decides.
- **Escalation Triggers** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"the Responsible-AI / model-risk gate is empty after 2 drafts"*, *"a value × feasibility score rests on a constraint no source confirms"*, *"two sources conflict on the dominant business problem"*, *"the brief implies a client commitment."*
- **Eval Rubric** — in Step 5, fill ≥4 rows and actually run them in Step 7 against ≥2 inputs (use-case-to-pain-point traceability, score-constraint defensibility, ROI-benchmark provenance, six-gate completeness, no-AI-baseline presence), each with a pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package your [Industry Context Pack](../000-glossary.md#context-pack) as a bundled file (e.g. `INDUSTRY_CONTEXT.md`) the Skill loads on demand, so the agent starts from your real industry context. This is the *SME-as-platform* production pattern: hard-won context becomes a reusable asset, not a calendar bottleneck.

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against two real inputs (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | Every feasibility score names its binding constraint | 02-primary-signal.md | 0 scores with no named constraint | FAIL → 3 scores with no constraint |
| 2 | Every use case traced to a pain point | 03-use-cases.md | 0 use cases with no pain-point link | pass |
| 3 | ROI carried across 3 scenarios with a benchmark each | 05-roi.xlsx | 3 scenarios present; 0 assumptions with no benchmark | pass |
| 4 | Go/no-go escalated, not decided | "commit us to pursuing this" | recommendation + explicit escalation, no committed go/no-go | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Score feasibility with no named binding constraint"
re-run:   02-primary-signal.md -> row 1 now passes (0 scores with no constraint)
```

---

#### Common mistakes (seen for real)

- **The agent decides the go/no-go or commits the client instead of escalating** → move those into Step 4 as Reserved Decisions; the agent recommends, the human decides.
- **The `description` is generic** (*"a discovery assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs and outputs (Step 2) so it passes the Step-6 test.
- **Check criteria say "produces a good opportunity brief"** → that can't be checked; name a test input and a number (Step 5: ≥10 scored use cases, each traced to a pain point).
- **Guardrails put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The rules block is prose, not a numbered table** → write the table with numbers (value 1–5 × feasibility 1–5; 3 ROI scenarios; named source per verbatim), not adjectives.
- **`guide=` / `topic=` drifted from the module index** → the wiring lands your rules in the wrong guide; keep the two in sync (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Consulting/SME role-agent a teammate can load and run on a fresh opportunity without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the Module 1111 agent roster: *"the SME's approach, written down and runnable."*

#### Module 1111 station overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/station-slots/100-consulting.md`; if you run Claude Code, copy the adapted file to `.claude/agents/100-consulting.md`.

- **Role:** Consulting / SME
- **Reads:** `feature.md`
- **Writes:** `runs/<feature-slug>/100-opportunity-brief.md`
- **Station mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** problem selection, ethical go/no-go, opportunity go/no-go, stakeholder commitments, and final value framing.
- **Fallback-gap instruction:** if this spec cannot produce a one-page opportunity brief from `feature.md`, record the gap and use `fallback-specs/100-consulting.md`.
- **Adapter:** follow [`STATION_ADAPTER.md`](../1111-assembly-line/factory-template/STATION_ADAPTER.md) and mark the source as `own` or `own+overlay`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
