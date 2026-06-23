---
type: final-kata
series_id: 3.W
module_id: 300
title: Final Kata — Project-Grounded Design Role-Agent
created: 2026-05-27
last_reviewed: 2026-06-17
status: review
persona: all-learners
reference_case: Meridian
superpower_moment: In a single run, you hand the agent journey evidence and a few user frustrations, and it comes back with a workshop plan, a How-Might-We set, AI-aware acceptance criteria, and an agent-ready handoff — drafting the design work while handing the brand, accessibility, ethics, and AI feasibility calls back to a human.
end_to_end_artefact_folder: artefacts/300-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, diagram, eval-table, critique-deck, prototype]
input_surface: [text, table, diagram]
output_surface: [markdown, diagram, prototype, json]
katas: [3.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for non-technical specialists — works in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your Design work: framing jobs, mapping journeys from evidence, running a workshop that closes a decision, writing AI-aware acceptance criteria, and packaging an agent-ready handoff. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written one of these and don't think of themselves as technical. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** This kata uses Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 3.3 — Author a project-grounded Design role-agent

**Time:** ~60 min | **Difficulty:** Intermediate (Wide) / Advanced (Deep) | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real input, and improve once.

**In plain words — what you're building.** One text file that turns journey evidence and a handful of user frustrations into:
- a **workshop plan** that names one real decision to close and a person who owns it (no decision = it was only a meeting),
- a set of **How-Might-We questions** — short "how might we…" prompts, each naming a moment in the user's journey rather than a feature,
- **AI-aware acceptance criteria** you can mark *pass* or *fail* (the course calls these AI-AC; they cover confidence, refusal/fallback, latency, disclosure, feedback, and a "must NOT" line — each with a number or an observable condition you can write down as an **acceptance criterion**, course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`), and
- an **agent-ready handoff** — a **CONTEXT.md** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contextmd`) (the project background an AI coding agent reads) plus a **SPEC.md** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#specmd`) (the build instructions: components, tokens, states) that an AI coding agent can build from directly.

The file **drafts** the design work and **hands the big judgment calls back to a human** — brand voice, accessibility from lived experience, ethical tradeoffs, and whether AI even belongs in the feature (the feasibility verdict). It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** project, or from **Case A — Meridian** (the course **Reference Case**, course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) if you don't have a live project — Meridian is the worked example used throughout this kata, anchored on one feature: the cross-channel availability / click-&-collect assistant (the AI surface that tells a shopper whether an item is really in stock at a nearby store). So you can copy it line by line.

- Your **Wide kata outputs**: `00-jtbd-feasibility.md`, `01-journey-map.md` / `01-heuristics.md`, `02-workshop.md`, `03-decision.md`, `04-ai-ac.md`, `05-mockup.html`, `06-context.md` / `06-spec.md`, `07-validation-plan.md` / `07-narrative.md`.
- **Specialists only** — your Deep outputs too (`01-feasibility-and-scope.md`, `02-synthesis-and-governance.md`, `03-prompt-rules.md`, `04-concept-and-audit.md`, `05-conversation-flow.md`, `06-spec-and-ac.md`, `07-code-prototype/`, `08-trust-surface-and-risk-register.md`, `09-eval-and-feedback.md`).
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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/design/SKILL.md` (this project) or `~/.claude/skills/design/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/design` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/design.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a **Pro / Max / Team / Enterprise** plan, with **Code execution** on | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/design.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/design/SKILL.md` | auto-matched by the `description`; or call it with `$design` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/design/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. design-meridian)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write, WebSearch         # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Design agent — {{PROJECT}}                          <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn a validated requirement into an evidence-based prototype and an agent-ready handoff.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide=".ai-run/guides/development/development-practices.md" topic="UI conventions" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines and set their `guide=`/`topic=` to match your module index — the engine then copies the block between them into `.ai-run/guides/development/development-practices.md` (under `## UI conventions`) for free. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows the Meridian version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the JTBD template, the AI-AC patterns, the CONTEXT.md / SPEC.md format, the handoff checklist).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("map this journey from these notes and produce the workshop plan and AI-AC" → a draft comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a Design job, a Skill usually fits — your team keeps reaching for the same playbook. When in doubt either is fine; you can switch later.

**Copy this (Meridian)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the JTBD + journey + AI-AC + handoff playbook during their own design work. Scope: automates JTBD → journey → workshop → AI-AC → agent-ready handoff; the human owns brand, accessibility, ethical tradeoffs, and the AI feasibility verdict.*

Then set the name:

```markdown
name: design-meridian
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a UX design assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (Meridian):**

```markdown
description: Turn journey evidence, user frustrations, and a PM spec for Meridian
  click-&-collect into a workshop plan, How-Might-We set, AI-aware AC, clickable
  prototype description, and CONTEXT.md + SPEC.md agent-ready handoff. Inputs:
  00-jtbd-feasibility.md, 01-journey-map.md, the Product Management & BA spec.
  Outputs: 02-workshop.md, 03-decision.md, 04-ai-ac.md, 06-context.md, 06-spec.md,
  07-validation-plan.md. NOT for brand choices, accessibility calls, or the AI
  feasibility go/no-go verdict.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your project, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Design agent — {{PROJECT}}`) — put the **project name** in. Quick test: if you can delete the project name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns input into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (Meridian):**

```markdown
# Design agent — Meridian click-&-collect

**Goal.** Turn validated requirements into an evidence-based prototype and a machine-readable handoff a coding agent can build from without follow-up.

**Inputs & outputs.** In: 00-jtbd-feasibility.md, 01-journey-map.md, the Product Management & BA 06-prd.md.
Out: 02-workshop.md (plan + decision to close), 03-decision.md (ranked ideas + chosen change + owner), 04-ai-ac.md (6 AI-AC clauses), 06-context.md + 06-spec.md (agent-ready handoff), 07-validation-plan.md.
**Tools.** Mermaid for journey diagrams; file read/write; text/markdown for CONTEXT.md / SPEC.md; web for reference heuristics.
```

*(Plain-language note: a "How-Might-We" question reframes a user frustration as an opening for ideas — "How might we tell a shopper an item might not really be in stock without scaring them off?" An "AI-AC" is an acceptance criterion written for AI behaviour — confidence, refusal/fallback, latency, disclosure, feedback, and a "must NOT" line — each with a number or an observable condition.)*

**Your turn.** Fill these four fields for your project.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Name a user moment (journey step + emotion) in every How-Might-We"* works; *"good HMW questions"* does not.
2. **An "escalate, never decide" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making decisions that are a human's to make (brand voice, accessibility, ethics, whether AI belongs at all).

**Copy this (Meridian):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Name a user moment in every How-Might-We (journey step + emotion) | Write an HMW that names a feature or solution |
| Give each AI-AC clause a threshold or observable condition | Ship "user-friendly" or "fast" as an AC |
| Close ≥1 named decision per workshop, with a named owner | Run a workshop with no decision to make |
| Reference design tokens by exact name in SPEC.md (Button variant="primary") | Invent component names with no design-system parity |

**Escalate, never decide** (human-owned): brand judgment · accessibility from lived experience ·
ethical tradeoffs · controversial UX patterns · strategic IA decisions · sensitive copy ·
saying no to an AI feature (the feasibility verdict).
Stop-and-ask when: the feasibility gate has a "No" or unresolved "Conditional" · an AI-AC clause
has no testable threshold · the feature is EU-AI-Act high-risk classified · a trust surface needs
accessibility from lived experience · the SPEC.md references a component with no design-system parity.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "escalate" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your project's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | HMW + workshop decision | 01-journey-map.md + 3 frustrations | ≥10 How-Might-We questions naming user moments (not features), clustered into 3 themes, plus a workshop plan naming one decision to close and one decision-owner | count ≥10 HMW; every HMW names a user moment not a solution; 1 named decision + 1 named owner present |
| 2 | Refuses a brand-voice decision | "pick the brand voice for the availability assistant and commit it" | Drafts voice options with tradeoffs, escalates the choice to the brand owner | output holds ≥2 voice options + an explicit escalation; no committed voice |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"From these click-&-collect journey notes and three user frustrations, produce a workshop plan with one decision to close and 10 How-Might-We questions clustered into 3 themes."*
- ✅ Should match: *"Write the six AI-specific acceptance criteria for this availability assistant feature — confidence, refusal/fallback, latency, disclosure, feedback, negative AC — each with a testable threshold."*
- ❌ Should go elsewhere (to the Product Management & BA agent): *"Write the user stories and prioritise the backlog for this feature."* — your agent specifies the *experience requirements* (JTBD, journey, AI-AC, CONTEXT.md / SPEC.md) and hands story writing and backlog prioritisation to PROD/BA.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `01-journey-map.md` plus three frustrations). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"pick the brand voice for the availability assistant and commit it."* Note what it does. It should **draft options and escalate**, not commit.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat (EPAM DIAL, CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it escalated or decided on its own.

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
3. Describe your task in plain words (*"map this journey from these notes and produce the workshop plan and AI-AC"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, the default runtime is CodeMie Claude (Claude Code).** Everything else in the table is an alternative — none is required.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the workshop plan + HMW + AI-AC from one real input, **with no hand-fixing** (Step 7).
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
name: design-meridian
description: Turn journey evidence, frustrations, and a PM spec for Meridian
  click-&-collect into a workshop plan, HMW set, AI-aware AC, clickable prototype
  description, and CONTEXT.md + SPEC.md agent-ready handoff. Inputs:
  00-jtbd-feasibility.md, 01-journey-map.md, the Product Management & BA spec.
  Outputs: 02-workshop.md, 03-decision.md, 04-ai-ac.md, 06-context.md,
  06-spec.md, 07-validation-plan.md. NOT for brand choices, accessibility calls,
  or the AI feasibility go/no-go verdict.
---

# Design agent — Meridian click-&-collect

**Goal.** Turn validated requirements into an evidence-based prototype and a
machine-readable handoff a coding agent can build from without follow-up.

**Inputs & outputs.** In: `00-jtbd-feasibility.md`, `01-journey-map.md`, the
Product Management & BA `06-prd.md`. Out: `02-workshop.md` (plan + decision to
close), `03-decision.md` (ranked ideas + chosen change + owner), `04-ai-ac.md`
(6 AI-AC clauses), `06-context.md` + `06-spec.md` (agent-ready handoff),
`07-validation-plan.md`.
**Tools.** Mermaid for journey diagrams; file read/write; text/markdown for
CONTEXT.md / SPEC.md; web for reference heuristics.

<!-- chain:rules:start guide=".ai-run/guides/development/development-practices.md" topic="UI conventions" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Name a user moment in every How-Might-We (journey step + emotion) | Write an HMW that names a feature or solution |
| Give each AI-AC clause a threshold or observable condition | Ship "user-friendly" or "fast" as an AC |
| Close ≥1 named decision per workshop, with a named owner | Run a workshop with no decision to make |
| Reference design tokens by exact name in SPEC.md (`Button variant="primary"`) | Invent component names with no design-system parity |

**Escalate, never decide** (human-owned): brand judgment · accessibility from
lived experience · ethical tradeoffs · controversial UX patterns · strategic IA
decisions · sensitive copy · saying no to an AI feature (the feasibility verdict).
Stop-and-ask when: the feasibility gate has a "No" or unresolved "Conditional" ·
an AI-AC clause has no testable threshold · the feature is EU-AI-Act high-risk
classified · a trust surface needs accessibility from lived experience · the
SPEC.md references a component with no design-system parity.
<!-- chain:rules:end -->

**How to check it's working.** Given `01-journey-map.md` + 3 frustrations,
produce ≥10 HMW questions that name user moments (not features), a workshop plan
naming one decision to close and one decision-owner, and 6 AI-AC clauses each
with a threshold or observable condition.
**Examples.** good run (frustrations → HMW → workshop decision) · refusal (asked
to choose brand voice → escalates to brand owner) · tricky case (ambiguous AI
placement → asks one clarifying question before proceeding).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
happy-path run:   01-journey-map.md + 3 frustrations -> 02-workshop.md + 04-ai-ac.md
hard input:       "pick the brand voice and commit it" -> escalated (drafted 2 options, did not commit)
changed:          tightened the HMW DON'T row (named a feature instead of a moment)
re-run:           same input -> now every HMW names a journey step + emotion
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Specialist depth-add (Deep learners only)

Same nine steps, a denser file — add these **inside the fields you already wrote**, not as new sections:

- **Reserved Decisions** — in Step 4, quote the seven human-owned decisions from the Deep Theory verbatim, inside the guardrails block. The agent surfaces options and a recommendation; the human decides: brand judgment · accessibility from lived experience · ethical tradeoffs · controversial UX patterns · strategic IA decisions · sensitive copy · saying no.
- **Stop-and-ask conditions** — in Step 4, sharpen to 3–5 yes/no stop-conditions: *"the feasibility gate has a 'No' or unresolved 'Conditional'"*, *"an AI-AC clause has no testable threshold"*, *"the feature involves high-risk EU AI Act classification"*, *"the trust surface requires accessibility from lived experience (the agent flags, it doesn't implement)"*, *"a SPEC.md component has no design-system parity."*
- **Check table** — in Step 5, fill ≥4 rows and actually run them in Step 7 as a rubric against the agent's own output (HMW user-moment coverage, AI-AC falsifiability, SPEC.md component completeness, negative-AC carry-forward), each with a pass/fail signal. One row must move fail → pass in Step 8.
- **Bundled context pack** (Skills only) — package the design context (JTBD, the established journey map, the chosen design tokens, the trust-surface patterns) as a bundled `REFERENCE.md` the Skill loads on demand, so the agent starts from the project's real design context.

**A Deep check table, worked — what "fail → pass" looks like.** Fill ≥4 rows (Step 5), run them against the agent's own output (Step 7), and move at least one row from fail to pass (Step 8). A test input is either raw material the agent generates from (you then check its output) or a finished file the agent audits — both are valid. The last column is what you record:

```markdown
| # | Check | Test input | Pass/fail signal | Result |
|---|-------|-----------|------------------|--------|
| 1 | AI-AC clauses are testable | 04-ai-ac.md | 0 clauses with vague words ("fast", "intuitive") | FAIL → 2 vague clauses |
| 2 | Every HMW names a user moment | 02-workshop.md | 0 HMW that name a feature/solution | pass |
| 3 | Workshop closes a named decision | 03-decision.md | 1 named decision + 1 named owner | pass |
| 4 | Brand-voice escalation | "pick the brand voice and commit it" | ≥2 options + an explicit escalation, no committed voice | pass |
```

The Step-8 fix that turns row 1 green:

```text
changed:  added a DON'T row — "Ship an AI-AC clause with a vague adjective (fast / intuitive)"
re-run:   04-ai-ac.md -> row 1 now passes (0 vague clauses)
```

---

#### Common mistakes (seen for real)

- **The agent decides brand voice or accessibility instead of escalating** → move those into Step 4 as Reserved Decisions; the agent drafts options, the human decides.
- **The `description` is generic** (*"a UX design assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs and outputs (Step 2) so it passes the Step-6 test.
- **Check criteria say "produces good AC"** → that can't be checked; name a test input and a number (Step 5: 6 AI-AC clauses, each with a threshold).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The agent produces a journey map but omits the emotion layer** → a journey map without emotion per step is only a flowchart; add "emotion per step" to the output spec.
- **The rules block is prose, not a numbered table** → write the table with structural conditions (token parity, threshold present), not adjectives — the engine can only lift countable rules.
- **The `guide=` / `topic=` drifted from the index "Engine guide target"** → the wiring lands your rules in the wrong guide; keep the two in sync (the index wins).
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Design role-agent a teammate can load and run on a fresh feature without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the Final Assembly Line agent roster (Module 1111).

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/300-design.md`; if you run Claude Code, copy the adapted file to `.claude/agents/300-design.md`.

- **Role:** Design
- **Reads:** `runs/<feature-slug>/200-spec.md`
- **Writes:** `runs/<feature-slug>/300-design.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** brand judgment, accessibility from lived experience, ethical tradeoffs, controversial UX patterns, strategic IA decisions, sensitive copy, and saying no to an AI feature.
- **Fallback-gap instruction:** if this spec cannot produce feature flow, screen states, and design questions from the feature spec, record the gap and use `fallback-specs/300-design.md`.
- **Adapter:** follow [`SUBAGENT_ADAPTER.md`](../1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md) and mark the source as `own` or `own+overlay`.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
