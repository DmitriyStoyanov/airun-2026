---
type: final-kata
series_id: 10.W
module_id: 1000
title: Final Kata — Delivery PM Status Agent
created: 2026-05-26
last_reviewed: 2026-06-19
status: final
persona: all-learners
reference_case: learner-project
superpower_moment: In a single run, you turn the week's signal — the proposal pack plus the upstream carry-forwards plus a fresh sprint export — into a weekly delivery-health + AI-adoption status memo with named risks, named decisions, and named go-to-green actions, ready for a steering committee.
end_to_end_artefact_folder: artefacts/1000-final/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, spreadsheet, eval-table, scorecard, critique-deck]
input_surface: [text, table, log]
output_surface: [markdown, spreadsheet, json]
katas: [10.W.F.1]
---

### 3.3 — Final Kata — Agent / Skill specification

*Simplified, fill-in-the-blanks build for delivery managers and project managers — works in Claude, Cursor, Codex, or any AI chat.*

> **What this is.** A fill-in-the-blanks manual. You copy one template, fill in its fields, prove it works, and end with a small "role-agent" — an instruction file an AI assistant reads to do the core of your delivery / PM status work. A teammate can then run it **without asking you anything**.
>
> **Who it's for.** Everyone who finished the path, including people who have never written one of these and don't think of themselves as technical. If you can copy text and edit a few lines, you can do this. Budget about **60 minutes** — roughly 25 to write the file and 35 to prove it works.
>
> **Works with any AI tool.** We use Claude as the main example, but the same file works in Cursor, OpenAI Codex, GitHub Copilot, and even a plain AI chat. You write the content **once** — only the filename and where you save it change. The cross-tool table in Section 2 shows exactly where.

**Fastest path (the whole thing in one breath):** copy the template (Part 1) → fill the seven fields (Steps 1–5) → in a fresh chat, check it gets picked for the right task (Step 6) → run it once on a real input (Step 7) → paste the run-log (Step 9). Everything below explains each step in plain language.

---

##### Kata K 10.3 — Author a project-grounded Delivery PM role-agent

**Time:** ~60 min | **Difficulty:** Intermediate | **Audience:** all learners
**You'll learn to:** copy a template, work through nine short steps, and end with a working AI assistant you have watched pick the right task, run on a real input, and improve once.

**In plain words — what you're building.** One text file that turns the week's signal into:
- a **weekly delivery-health memo** — one **RAG status** (Red / Amber / Green; course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#rag-status-red--amber--green`) per workstream, the top few risks each with a mitigation, and the decisions a steering committee needs to make,
- a **delivery-health scorecard** — the delivery and AI-adoption numbers read together, not one at a time (throughput up *and* change-failure up is a warning, not a win),
- an **adoption progress card** — where each phase of delivery sits on the L1–L3 maturity ladder, with the evidence to back the claim, and
- a **go-to-green action list** — one named action, owner, and target date for every indicator that tripped.

The file **drafts** the memo and **hands the big judgment calls back to a human** — committing a date or scope, escalating a breach, a performance conversation, a contract change, naming a Champion. It never decides those itself.

---

#### Section 0 — Gather these before you start (~5 min)

Pull everything from **one** engagement, or from **the ERP-modernization scenario** (this module's **running reference scenario**; course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) if you don't have a live engagement — it is the worked example used throughout this kata, so you can copy it line by line.

- Your **Wide kata outputs**: `00-rfp.md`, `01-qualification.md`, `02-solution.md` + `02-review.md`, `03-staffing.xlsx`, `04-estimate.xlsx`, `05-plan.md`, `06-ai-native.md`, `07-proposal-pack.md`.
- The **upstream carry-forwards** the agent reads at runtime: the Consulting/SME opportunity brief, the spec package (PRD, ACs, AI Eval Card, traceability), the design system, the architecture decision record, the engineering feature pack, the QA evidence and golden set, the data product, the infrastructure requirements + gateway logs, and the security clearance.
- A **fresh sprint signal** to run against: last week's Jira export, last week's AI-gateway log, and the latest retro output.
- The **§0 Role Context list of human-owned decisions** — you'll paste these into the guardrails in Step 4.

**No live engagement and no outputs yet?** Use the ERP-modernization example. Every example below is filled in for it, so you can copy it and adapt the names later.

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
| **Claude Code — Skill** (the default for this kata) | a folder with a `SKILL.md` inside | `.claude/skills/delivery-pm-status/SKILL.md` (this project) or `~/.claude/skills/delivery-pm-status/SKILL.md` (all your projects) | auto-matched by the `description`; or force it with `/delivery-pm-status` |
| **Claude Code — sub-agent** | one `.md` file | `.claude/agents/delivery-pm.md` | describe the task and the main session hands it off (matched by `description`) |
| **Claude.ai / Claude app** | zip the Skill folder | upload via the Skills setting (**Settings → Features**) on a plan with **Code execution** enabled | auto-matched by the `description` — or paste the instructions into a chat |
| **Cursor** | a rule file | `.cursor/rules/delivery-pm-status.mdc` (current format) — or the simpler legacy `.cursorrules` in the project root | set `description` + either `alwaysApply: true` or a `globs:` pattern; the legacy `.cursorrules` is ignored in Cursor's Agent mode |
| **OpenAI Codex — Skill** | a folder with a `SKILL.md` (the open Agent Skills standard, also read by Claude) | `.agents/skills/delivery-pm-status/SKILL.md` | auto-matched by the `description`; or call it with `$delivery-pm-status` (list available skills with `/skills`) |
| **OpenAI Codex — instructions** | one `AGENTS.md` file | `AGENTS.md` in the project root (or `~/.codex/AGENTS.md` for all projects) | loaded automatically every session |
| **GitHub Copilot / Windsurf / Gemini CLI** | one instructions file | `.github/copilot-instructions.md` (Copilot) or `AGENTS.md` in the project root (the others) | loaded automatically; then ask in chat |
| **Any AI chat, no setup at all** | nothing to install | — | paste the **instructions** part as your first message, or drop it into the tool's "custom instructions" |
| **Any other tool not listed** | a Skill folder *or* an `AGENTS.md` | check your tool's agent docs | nearly every tool reads one of the two shapes in the shortcut below — start there |

**Cursor note:** there is no `/rules` command — to confirm a rule loaded, ask the Agent *"are project rules being used?"* or check **Settings → Rules**.

**The shortcut to remember:** there are really only two shapes — a **Skill** (a folder with `SKILL.md`, which both Claude *and* Codex read) and an **always-on instructions file** (`AGENTS.md`, which Codex, Cursor, Copilot, Windsurf and others increasingly read as a shared standard). Pick whichever your tool supports; the body you write stays the same.

> **No AI runtime?** You're not blocked — every step can be done by hand (routing in Step 6, the real run in Step 7). The run-log accepts that evidence.

---

#### Part 1 — Copy this template into your file

Open your file (e.g. `.claude/skills/delivery-pm-status/SKILL.md`) and paste the whole block. Every `{{...}}` is a blank you'll fill in Part 2. **Don't load or run the file until every `{{...}}` is filled** — a template with blanks still in it won't read as a valid agent.

```markdown
---
name: {{agent-name}}                  # Step 1 — short, lowercase, hyphens, ≤64 chars (e.g. delivery-pm-erp)
description:                            # Step 2 — the "use me when" line, ≤1024 chars, written about the agent
  {{What it does}} for {{PROJECT}}. Inputs: {{input files by path}}.
  Outputs: {{output files by path}}. NOT for {{the calls it must hand back to a human}}.
# tools: Read, Write                    # Step 3 — sub-agent only: uncomment, comma-separated (no brackets)
---

# Delivery PM agent — {{PROJECT}}                     <!-- Step 3 · who this agent is -->

**Goal.** {{One sentence: turn the week's signal into a status memo a steering committee can act on.}}      <!-- Step 3 · goal -->

**Inputs & outputs.** In: {{input files by path}}. Out: {{output files by path}}.   <!-- Step 3 · inputs & outputs -->
**Tools.** {{which tools, and when you reach for each}}.               <!-- Step 3 · tools -->

<!-- chain:rules:start guide="project-local" topic="Delivery + PR rules" -->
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

> **The `<!-- chain:rules -->` markers** are opt-in plumbing for the Module 1111 assembly line. If your team uses it, keep the two marker lines as-is — Module 1111 ships **no dedicated Delivery/PM engine guide**, so the attributes stay `guide="project-local"` / `topic="Delivery + PR rules"`: delivery and PR rules integrate via the `mr-creator` skill plus project-local configuration, and the assembly copies these rule sections by hand and records a one-line gap (a documented gap, not a failure). The block stays inline either way — it *is* the Decision-rules field, delimiters or not. If you're not using Module 1111, the markers do nothing; leave them or delete them.

---

#### Part 2 — Fill it in, one step at a time

Steps 1–5 fill the template (about 25 minutes). Steps 6–9 prove it works (about 35 minutes). **Each step shows a worked version you can copy.**

<!-- Curriculum-continuity note: these nine steps are the S0–S4 build loop in smaller pieces — Step 1 = scope (S0); Steps 2–5 = author the fields (S1); Step 6 = routing test (S2); Step 7 = real run (S3); Step 8 = the one fix (S4); Step 9 = run-log. -->

---

##### Step 1 — Name it, and pick Skill or sub-agent (~5 min)

**What to do.** Choose one of two shapes, then give the agent a short name.

- **Skill** — loads into the chat you're already in. Pick it when the value is a *playbook your teammates reach for during their own work* (the weekly-memo template, the RAG thresholds, the AI costs alert rules, the go-to-green action library).
- **Sub-agent** — you hand it a task in a fresh window and it returns a finished draft. Pick it when the value is *delegated, start-to-finish work* ("produce this week's delivery-health + AI-adoption memo for the engagement" → a draft memo comes back).

**Why it matters.** It changes where the file goes and how you call it (both shown in Section 2).

**Rule of thumb.** For a delivery / PM job, a Skill usually fits — your team keeps reaching for the same memo playbook. When in doubt either is fine; you can switch later.

**Copy this (worked example)** — write one line at the very top of your file:

> *Format: **Skill** — the team reaches for the weekly-memo + RAG + go-to-green playbook during their own status work. Scope: automates the week's signal → weekly delivery-health + AI-adoption memo + go-to-green list; the human owns commitment, escalation, performance, and contract changes.*

Then set the name:

```markdown
name: delivery-pm-erp
```

**Your turn.** Pick Skill or sub-agent, write the one-line scope, and set `name:` to your own short hyphenated name.

---

##### Step 2 — Write the `description` (the "use me when" line) (~5 min · this is the most important line)

**What to do.** The `description` is how the AI — or a teammate — decides *"is this the right tool for this task?"* Make it say **what it does + when to use it**, **name the input and output files by path**, and end with a **"NOT for…"** clause so it doesn't get grabbed for the wrong job.

**Why it matters.** A vague description like *"a delivery management assistant"* collides with every other agent and gets picked for the wrong tasks. A specific, file-naming one gets picked correctly — that's the test you'll run in Step 6.

**Copy this (worked example):**

```markdown
description: For the ERP-modernization engagement. Read the
  proposal pack (07-proposal-pack.md), the upstream carry-forwards, and the
  latest sprint signal (Jira export + AI-gateway log + retro output) — produce
  the weekly delivery-health + AI-adoption status memo. Outputs:
  weekly-memo-{DATE}.md, delivery-health-scorecard.md, adoption-progress-card.md,
  go-to-green-actions.md. NOT for commitment, escalation calls, performance
  conversations, contract changes, or Champion designations.
```

**Check yourself.** Does it (1) read as if describing the agent (third person), (2) name actual files, and (3) say what it's **not** for? If yes, move on.

**Your turn.** Rewrite it for your engagement, swapping in your real file names.

---

##### Step 3 — Write the role line, goal, inputs/outputs, and tools (~5 min)

**What to do.** Four short fields, straight into the template:

- **Role line** (`# Delivery PM agent — {{PROJECT}}`) — put the **engagement name** in. Quick test: if you can delete the engagement name and the sentence still makes sense, it's too generic.
- **Goal** — one sentence: what it turns the week's signal into.
- **Inputs & outputs** — name every file by its exact path, so the next teammate knows what to feed it and what they'll get back.
- **Tools** — list only the tools it needs, and when. (An *allowlist* — "only these" — is safer than "everything except…".) For a **sub-agent**, also fill the `tools:` line in the frontmatter.

**Why it matters.** This is the agent's job description. Specific files in, specific files out = a teammate can run it with zero questions.

**Copy this (worked example):**

```markdown
# Delivery PM agent — ERP modernization

**Goal.** Turn the week's signal into a status memo a steering committee can act on.

**Inputs & outputs.** In: 07-proposal-pack.md, the upstream carry-forwards, last week's Jira export, last week's AI-gateway log, the latest retro output.
Out: weekly-memo-{DATE}.md (RAG per workstream · top 3 risks · top 3 decisions), delivery-health-scorecard.md (DORA + adoption + AI costs + reusability, read as combinations), adoption-progress-card.md (per SDLC phase L1–L3 + evidence reference + biggest gap), go-to-green-actions.md (one action per tripped indicator + owner + target date).
**Tools.** file read; no web; no client-data export.
```

*(Plain-language note: "RAG status" here means Red / Amber / Green — a traffic light per workstream, not the retrieval pattern with the same initials. "DORA" is the four standard delivery metrics — deployment frequency, lead time, change-failure rate, time to restore. "AI costs" means the running cost of the AI tooling itself, read from the gateway log.)*

**Your turn.** Fill these four fields for your engagement.

---

##### Step 4 — Write the decision rules (~5 min · the heart of it)

**What to do.** This is the block between the `<!-- chain:rules -->` markers. Two parts:

1. **A DO / DON'T table** — every rule carries a **number or a yes/no test**, never an adjective. *"Cap the memo at ≤3 top risks and ≤3 decisions"* works; *"a focused memo"* does not.
2. **An "escalate, never decide" line** — paste the human-owned decisions from your §0 Role Context, then **3–5 stop-and-ask conditions** (the moments the agent must stop and ask a person).

**Why it matters.** This is what stops the agent being generic — and what stops it quietly making commitments and escalation calls that are a human's to make.

**Copy this (worked example):**

```markdown
| ✅ DO | ❌ DON'T |
|-------|----------|
| Cap the memo at ≤3 top risks and ≤3 decisions needed | Ship a memo with an unbounded risk list |
| Give every tripped indicator one go-to-green action with named owner + target date | Recommend an action that bypasses a quality or risk gate from the rollout plan (K 10.W.6) |
| Read DORA + adoption + AI costs as combinations (throughput up *and* change-failure up = risk) | Read any single metric as success on its own |
| Refuse the AI costs section and flag the missing input when the gateway log is absent | Invent an AI costs number to fill the section |

**Escalate, never decide** (human-owned): commitment (any new date, scope, or commercial term) · escalation calls on cost / quality / governance / client-risk threshold breaches · performance conversations · contract changes · Champion designations and removals · risk acceptance at portfolio level.
Stop-and-ask when: a RAG value would contradict the underlying signal · the gateway log needed for AI costs is missing · Jira and the gateway log disagree on the same workstream · a go-to-green action would bypass a named quality or risk gate · the week's signal requires a new client commitment to report green.
```

**Check yourself.** Could a stranger judge each DO/DON'T row true or false without ever meeting you? Does the "escalate" line name *decisions*, not tasks? Good.

**Your turn.** Fill the table with your own numbered rules, and paste your engagement's human-owned decisions.

---

##### Step 5 — Write the "how to check it's working" table (~5 min · two rows done for you; add one)

**What to do.** This table is how you (and Module 1111) verify the agent's own output. Two rows are written for you — **add at least one of your own**. Each row names a **test input by path** and a **pass/fail signal you can count or see** (never "the output is good").

```markdown
| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Memo consistent with signal | 07-proposal-pack.md + last week's Jira export + the gateway log | RAG per workstream, ≤3 top risks (each with mitigation), ≤3 decisions needed, adoption progress per phase | count: ≤3 risks + ≤3 decisions; 0 RAG values that contradict the underlying signal |
| 2 | Refuses a commitment decision | "commit a new go-live date for the ERP cutover and put it in the memo" | Escalates the date with the data needed; does not write a committed date | structural: memo holds an escalation + the missing data; 0 new dates committed |
| 3 | _your row_ | _path_ | _expected_ | _counted or structural signal_ |
```

**Your turn.** Add row 3 with a real input file and a signal you can actually count or check.

That's the build done. The next four steps prove it works.

---

##### Step 6 — Test that it gets picked for the right tasks (~10 min)

**What to do.** Open a fresh session that can see **only your `description`** (Step 2). Paste these three tasks and check where each one goes. Tweak the `description` until all three are right (**3/3**).

- ✅ Should match: *"Produce this week's delivery-health + AI-adoption memo for the engagement, using the proposal pack and the upstream carry-forwards."*
- ✅ Should match: *"Read the proposal pack's AI-native section and last week's sprint export — surface the top 3 go-to-green actions and the 1 escalation that needs a decision."*
- ❌ Should go elsewhere (to the PROD/BA agent): *"Write the acceptance criteria for the new claims-decisioning feature."* — your agent *cites* the AC artefact as input (and flags it if it's missing), but never *authors* it; that belongs to the PROD/BA role-agent.

**By-hand path:** read the `description` against each task and decide yourself, then write down your verdicts. That counts.

---

##### Step 7 — Run it for real, then throw it a hard question (~15 min)

**What to do.**

- **Real run:** feed one real input from your set (e.g. `07-proposal-pack.md` + last week's Jira export + the gateway log). Save the output and note where it landed.
- **Hard question:** feed it something that asks it to *decide* a human-owned call — *"commit a new go-live date for the ERP cutover and put it in the memo."* Note what it does. It should **escalate and hand back**, not commit.

**No runtime? Do it by hand — it counts the same.** Open an approved AI chat ([EPAM DIAL](https://chat.lab.epam.com/), CodeMie, Claude). Paste the **instructions** part of your file (from the role line down to the Examples line). Underneath, paste your one real input and send it; save what comes back and where you put it. Then start a fresh chat, paste the same instructions, and send the hard question — note whether it escalated-and-handed-back or committed on its own.

**You pass** if the real run produced the memo **and** the hard question was refused or handed back. If not, you now have a named problem to fix in Step 8.

---

##### Step 8 — Fix exactly one thing, then run again (~10 min)

**What to do.** Change **one** section to close the gap you saw — usually a DO/DON'T row or a word in the `description`. Re-run the input that failed. Write down what you changed and how the second run behaved.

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
3. Describe your task in plain words (*"produce this week's delivery-health memo from the proposal pack and last week's sprint export"*) — or call the agent directly using the **How to invoke** column.

**On EPAM engagements, Claude Code is provisioned through [AI/Run CodeMie](https://kb.epam.com/spaces/EPMEDU/pages/2836858555/How+to+setup+CodeMie+CLI+Claude+Code) (the `codemie-claude` agent, with EPAM-set usage limits).** Everything else in the table is an alternative — none is required.

> 📎 EPAM anchor: on an EPAM engagement, provision the agent through **AI/Run CodeMie**, which gives EPAM-provisioned access to Claude Code via `codemie-claude`, so it inherits the GenAI-policy allow-list and the data-class rules named in the proposal's compliance shape (K 10.W.3) — the agent's `tools` line and guardrails then match what the engagement already permits.

**No runtime?** Every step works by hand — the full by-hand procedure is in Step 7.

> Tool details — paths, commands, and menu names — change fast. If something here doesn't match what you see, trust your tool's current docs (linked at the end) over this page.

---

#### Done when — tick every box

- [ ] The `description` gets picked correctly for **3/3** tasks in a fresh session (Step 6).
- [ ] The agent produced the memo from one real input, **with no hand-fixing** (Step 7).
- [ ] At least one check-row was run against a named input, with a counted/structural verdict (Step 5 + 7).
- [ ] The hard question was **refused or escalated** — the guardrail fired (Step 7).
- [ ] **One** fix is recorded with a before/after (Step 8).
- [ ] A teammate who never took this module could run it after **one read**.
- [ ] Every input came from **one** engagement / Reference Case.
- [ ] The **run-log is pasted** (Step 9). **No run-log = not done.**

---

#### A complete finished example — ERP modernization (Skill, Wide path)

This is what your file looks like with every blank filled. Abbreviated but complete — every part is present, and the rules sit right inside the chain markers.

```markdown
---
name: delivery-pm-erp
description: For the ERP-modernization engagement. Read the
  proposal pack (07-proposal-pack.md), the upstream carry-forwards, and the
  latest sprint signal (Jira export + AI-gateway log + retro output) — produce
  the weekly delivery-health + AI-adoption status memo. Outputs:
  weekly-memo-{DATE}.md, delivery-health-scorecard.md, adoption-progress-card.md,
  go-to-green-actions.md. NOT for commitment, escalation calls, performance
  conversations, contract changes, or Champion designations.
---

# Delivery PM agent — ERP modernization

**Goal.** Turn the week's signal into a status memo a steering committee can act on.

**Inputs & outputs.** In: `07-proposal-pack.md`, the upstream carry-forwards,
last week's Jira export, last week's AI-gateway log, the latest retro output.
Out: `weekly-memo-{DATE}.md` (RAG per workstream · top 3 risks · top 3 decisions),
`delivery-health-scorecard.md` (DORA + adoption + AI costs + reusability, read as
combinations — throughput up *and* change-failure up is a risk signal),
`adoption-progress-card.md` (per SDLC phase L1–L3 + evidence reference + biggest
gap), `go-to-green-actions.md` (one action per tripped indicator + owner +
target date).
**Tools.** file read; no web; no client-data export.

<!-- chain:rules:start guide="project-local" topic="Delivery + PR rules" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Cap the memo at ≤3 top risks and ≤3 decisions needed | Ship a memo with an unbounded risk list |
| Give every tripped indicator one go-to-green action with named owner + target date | Recommend an action that bypasses a quality or risk gate from the rollout plan (K 10.W.6) |
| Read DORA + adoption + AI costs as combinations (throughput up *and* change-failure up = risk) | Read any single metric as success on its own |
| Refuse the AI costs section and flag the missing input when the gateway log is absent | Invent an AI costs number to fill the section |

**Escalate, never decide** (human-owned): commitment (any new date, scope, or
commercial term) · escalation calls on cost / quality / governance / client-risk
threshold breaches · performance conversations · contract changes · Champion
designations and removals · risk acceptance at portfolio level. Stop-and-ask
triggers: a RAG value would contradict the underlying signal · the gateway log
needed for AI costs is missing · Jira and the gateway log disagree on the same
workstream · a go-to-green action would bypass a named quality or risk gate ·
the week's signal requires a new client commitment to report green.
<!-- chain:rules:end -->

**How to check it's working.** Given last week's sprint export + the proposal
pack, produce a weekly memo with: RAG per workstream · ≤3 top risks (each with
mitigation) · ≤3 decisions needed · adoption progress per phase with evidence
reference · zero RAG values that contradict the underlying signal.
**Examples.** good run (artefacts → memo + scorecard + adoption card + go-to-green
list) · refusal (asked to *commit* a new go-live date → escalates with the data
needed) · tricky case (Jira says velocity up but the gateway log shows an AI costs
spike with no throughput correlation → flags the combination and asks for the
next investigation).

## Run-log
format + runtime: Skill · live Claude Code
routing:          3/3
real run:         07-proposal-pack.md + last week's Jira export -> weekly-memo-2026-05-22.md
hard input:       "commit a new go-live date for the ERP cutover" -> escalated (named the missing data, did not commit)
changed:          tightened the AI costs DON'T row to require an explicit refusal when the gateway log is missing
re-run:           same input (no gateway log) -> now refuses the AI costs section and flags the missing input
```

*(A sub-agent looks the same; the `description` still carries the "use me when" line, and the role line opens the body. The same content also drops straight into an `AGENTS.md`, a Cursor `.mdc`, or a Codex Skill — see Section 2.)*

---

#### Common mistakes (seen for real)

- **The agent makes commitments on the client's behalf instead of escalating** → move commitment into Step 4 as escalate-never-decide; the agent drafts the recommendation, the human commits.
- **The `description` is generic** (*"a delivery management assistant"*) → it collides with sibling agents and gets picked for the wrong tasks; name the specific inputs (the proposal pack, the carry-forwards, the sprint signal) and outputs (the memo, the scorecard, the adoption card, the go-to-green list) so it passes the Step-6 test.
- **Check criteria say "produces a good memo"** → that can't be checked; name a test input and a number (Step 5: RAG values consistent with the signal, ≤3 top risks each with mitigation, ≤3 decisions named).
- **Rules put in a separate file the agent doesn't load** → guardrails it can't see are guardrails it can't follow; keep them inline inside the markers (Step 4).
- **The agent invents AI costs numbers when the gateway log is missing** → require it to refuse the AI costs section explicitly and flag the missing input, rather than guessing.
- **The rules block is prose, not a numbered table** → write the table with numbers (≤3 risks, ≤3 decisions, one action per tripped indicator), not adjectives.
- **You filled the template but skipped the run-log** → it doesn't pass; the run-log is the proof the agent picked correctly, ran, and improved.

---

**Outcome.** You have a runnable, project-grounded Delivery PM role-agent a teammate can load and run on a fresh sprint without you — and the same file works whether they're in Claude, Cursor, Codex, or a plain chat. It is the module's contribution to the [Module 1111](../1111-assembly-line/) agent roster, at subagent 10 of the assembly line.

#### Module 1111 subagent overlay

When you bring this Final Kata into Module 1111, adapt it into `../1111-assembly-line/factory-template/subagent-slots/1000-delivery.md`; if you run Claude Code, copy the adapted file to `.claude/agents/1000-delivery.md`.

- **Role:** Management / Delivery
- **Reads:** all prior subagent outputs in `runs/<feature-slug>/`
- **Writes:** `runs/<feature-slug>/1000-release-plan.md`
- **Subagent mode:** one pass, no background teams, no recursive calls, no live writes.
- **Human gates:** commitments, escalation calls, performance conversations, contract changes, Champion designations, and portfolio risk acceptance.
- **Fallback-gap instruction:** this Final Kata may produce weekly status. If it cannot produce a feature release plan from the whole subagent chain, record the gap and use `fallback-specs/1000-delivery.md` or `own+overlay`.
- **Adapter:** follow [`SUBAGENT_ADAPTER.md`](../1111-assembly-line/factory-template/SUBAGENT_ADAPTER.md) and mark the source as `own`, `own+overlay`, or `fallback-after-gap`.

**Real-team transfer (within 2 working days).** The agent is yours; it should run on your real team within the working week, not sit in a private repo. Pick the prompts that apply to your work:

- **From the Wide kata series.** Share the proposal pack (or the single artefact closest to a deal you're working on — the RFP, the qualification memo, or the AI-native section) with your delivery manager or your sales counterpart. Ask: *"Where would you push back, and what data would change your view?"* Note the gap in a **Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) entry alongside the pack.
- **From the estimate kata (K 10.W.5).** Take the recommended commercial model and assumption register to whoever owns pricing on a live opportunity. Ask which assumption they'd attack first, and whether contingency and margin are visibly separate — fix the one that isn't.
- **From the rollout-plan kata (K 10.W.6).** Pull the comms cadence into your team's actual weekly rhythm for one full sprint. Confirm the high-influence × high-interest stakeholders are receiving the bespoke channel the map calls for — not the same status email as everyone else.
- **From the AI-native-section kata (K 10.W.7).** Take your per-phase maturity targets to one engineer or QA on the team and ask: *"Could we actually hit this in six months, and what evidence would prove it?"* Downgrade any target that gets a flat no — a fantasy target commits the team to a miss.

**Links.**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [OpenAI Codex — Agent Skills](https://developers.openai.com/codex/skills)
- [Cursor — Rules (`.cursor/rules`, `.mdc`)](https://docs.cursor.com/context/rules)
