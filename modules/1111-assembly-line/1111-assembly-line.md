# Final Assembly Line

> *From the EPAM AI Run program team:*
>
> *This is the integration capstone of the AI Run 2026 bootcamp. You arrive with a role-agent spec from each role module you completed. You wire them into one factory, run a single feature from your running case through the whole line end to end, and write a short run record for the team bootcamp. The honest run that exposes where the line breaks is worth more than a clean demo that proves nothing.*

> **Total time:** ~120 minutes (10 min Theory + 100 min Practical + 10 min Assessment)
>
> **Audience:** Everyone who completed the role modules. No role split. This is the capstone.

**How to use this section.** Read the short Theory, then complete the Build-and-Launch practical. You arrive with the **role-agent specs you produced as each role module's Final Kata** — a [Skill](../000-glossary.md#skill) or [sub-agent](../000-glossary.md#subagent) per role, grounded to your [running case](../000-glossary.md#running-case). You wire them into a factory yourself — no plugin, no framework, no libraries — drop in one feature, and run the line end to end. A ready starter repo ships with this module at [`factory-template/`](factory-template/). An optional ⭐ challenge at the close runs the same specs through the bundled [sdlc-factory](../000-glossary.md#sdlc-factory) engine, so you can compare a line you hold together by hand against one an engine holds together by structure: [run it on sdlc-factory](star-challenge-run-on-sdlc-factory.md).

You will not have all ten role-agent specs — you completed your Deep role plus whichever Wide modules you finished. Bring every one you have; a missing station leaves a gap in the line, and that gap is the first row of your seam findings, not a blocker.

---

## Learning outcomes

**Theory (~10 min)**

- **O1.** Explain why ten working role-agents are not yet a delivery system, and why an AI-native line is defined by its handoffs, not its stations.
- **O2.** Define a seam and the five marks (clean / under-supply / over-supply / missing / routing), and explain why an honest run that stalls is worth more than a clean demo.
- **O3.** Define a human gate and identify, for your role, one decision the line must pause for rather than decide on its own.

**Practical (~100 min)**

- **S1.** Wire your role-agent specs into a factory — a station per role and a handoff map — with no engine or framework (Steps 1–2).
- **S2.** Run one running-case feature through the line end to end, saving the transcript and the artefact chain (Step 3).
- **S3.** Read the seams, mark each handoff, distil the top 3–5 findings, and write the run-record README with the bootcamp-handoff statement (Steps 4–5).

---

## Theory — The line and the seams

⏱ ~10 minutes

> EPAM frames an [AI Factory](../000-glossary.md#ai-factory) as the delivery line, not the toolbox: the value shows up when one feature flows through every role end to end, not when a single role's agent runs well on its own.

### 1 — The line is the product

You finished the role modules with a set of role-agents — one per role, each built as that module's Final Kata: a runnable Skill or sub-agent, grounded to your running case. Each one works on its own. The consulting agent writes a sharp opportunity brief. The architecture agent picks a clean structure. The QA agent designs a real test plan.

None of them is a delivery system.

A delivery system is what you get when one feature travels through all of them in order — consulting hands a brief to product, product hands a spec to design, design hands a flow to architecture, on down to delivery. That chain is the line. The line is what a team ships with, and the line is what this capstone produces: you wire your role-agents into one factory, drop in a single feature, and run the whole SDLC end to end.

This is the shift the rest of the course has been building toward. Ten faster specialists do not move team velocity — a running line does.

### 2 — Seams and the honest run

When a line breaks, it rarely breaks inside a station. The consulting agent does not suddenly forget how to write a brief. It breaks at the **seam** — the handoff where one station's output becomes the next station's input.

A seam is a file moving between two stations. The spec the product agent wrote lands on the design agent's desk with no acceptance criteria. The architecture agent invents an NFR budget nobody set, because the spec never carried one. The QA agent tests behaviour the design never described. Every one of those is a seam break, and every one is invisible if you read the stations one at a time. You see it only by following the artefact from station to station and asking: *did the next station get what it needed, or did it improvise?*

This is why the run you do not stage is the one worth doing. A clean demo — where you quietly hand each station the context the previous one should have carried — proves nothing and hides every seam. A run that stalls because the design agent cannot start without the acceptance criteria the spec never carried tells you exactly which handoff your team hardens first. The honest run is the deliverable. A stall is a finding, not a failure.

You mark each seam as you read it — **clean**, **under-supply** (the upstream file missed something the downstream needed), **over-supply** (it dumped more than the downstream could use), **missing** (no station owns the handoff), or **routing** (the work went to the wrong station).

### 3 — Human gates

An AI-native line is not an autonomous one. Some decisions stay with a person, and the line should stop and wait for them.

A **human gate** is a point where the line pauses and you decide — cut this from scope, accept this risk, clarify this ambiguous requirement before the spec hardens around a guess. Each role module named the decisions its role does not hand to the agent; the line inherits all of them. When you run your factory, watch for the moments the line rolled past a decision that should have been yours. A gate that should have fired and did not is as much a finding as a broken seam.

AI does not decide everything. The line carries the work and surfaces the decision; you make the call, and you notice when the line forgot to ask.

**📌 Recap.**

- **The line is the product** — ten role-agents become a delivery system only when one feature runs through all of them end to end.
- **Seams break first** — the value of a run is the handoffs it exposes, not the artefacts it produces; the honest run beats the clean demo.
- **Human gates stay yours** — name where the line should have paused for a decision and didn't.

---

## Practical — Build and launch your factory

⏱ 100 minutes

> The capstone build, mandatory for everyone. You wire the role-agent specs you produced into one AI-native factory, drop in a single feature, and run the whole SDLC line end to end — no engine, no framework, no libraries. The run that exposes where the line breaks is the deliverable.

### Goal

Wire your role-agent specs into a factory — a station per role, a handoff map between them — drop in one feature from your running case, run the line end to end, and commit a short run record for the team bootcamp.

### Prerequisites

The Theory read. Every role-agent file you produced (your Deep one plus the Wide ones from completed modules) accessible. A sandbox repo where you can commit. Your running case in hand, and one small-to-medium feature picked. You will not have all ten role-agents — that is expected; Step 1 handles it.

### Tools

| # | Capability | EPAM option | Note |
|---|------------|-------------|------|
| 1 | Sandbox repo | Org-visible repo from Module 010 | Factory state commits here |
| 2 | Agent runtime | **Claude Code**, **Cursor**, **Codex CLI**, or any agent that loads your role-agents | Where the line runs; no plugin or marketplace needed |
| 3 | Chat assistant | **EPAM DIAL** (chat.lab.epam.com) | Helps draft the orchestrator and the run record |
| 4 | Version control | Git on org hosting (e.g. **EPAM GitBud**) | Factory state commits here |

> ⚠️ Keep client-confidential material out of every spec, prompt, and run artefact. Use a representative case if the real one carries restricted data.

### What to produce

A version-controlled **factory directory** in your sandbox repo, with five parts:

1. **The wired line** — your role-agents placed as stations, plus the orchestrator (`CLAUDE.md`) that drives one feature through them.
2. **The launch transcript** — the saved log of one feature run end to end: what each station did, what it produced, and where the line stalled or improvised.
3. **The artefact chain** — the files the run produced in `runs/<feature-slug>/`, in station order. The line's actual output, not a description of it.
4. **Seam findings** — the top 3–5 breaks the run surfaced, each naming the two stations and the file.
5. **Run-record README** — one document indexing the line, the transcript, the artefact chain, the findings, and the human gates, with a one-paragraph bootcamp-handoff statement.

### Steps

#### Step 1 — Wire the line (~20 min)

Copy the starter repo at [`factory-template/`](factory-template/) into your sandbox repo. It ships ready to wire:

- [`CLAUDE.md`](factory-template/CLAUDE.md) — the orchestrator: the station order, the handoff map, and the run protocol.
- [`.claude/agents/`](factory-template/.claude/agents/) — one slot per station (`100-consulting.md` … `1000-delivery.md`), each a placeholder.
- [`feature.md`](factory-template/feature.md) — the task you fill in next.
- `runs/` — where the artefact chain, transcript, and run record land.

For each role module you completed, **replace the matching station placeholder** under `.claude/agents/` with your role-agent spec, grounded to this running case. Leave or delete the stations you did not build — the line marks them missing at run time and stops there. Edit the handoff table in `CLAUDE.md` to match the stations you actually have.

#### Step 2 — Add the task (~10 min)

Pick the running-case feature with the richest carry-forward chain — the one that touches the most stations — and fill in [`feature.md`](factory-template/feature.md):

```markdown
# Feature for the factory run

[Two or three sentences: what it is and who it's for.]

## Acceptance criteria
- [bullet]
- [bullet]
```

One feature, small-to-medium. The point is to watch it travel the whole line, not to ship a large feature.

#### Step 3 — Run the line end to end (~30 min)

Open the repo in your agent runtime and say *"Run `feature.md` through the factory."* The line runs station to station; each station writes its output file and the next reads it. Save the running log to `runs/<feature-slug>/transcript.md`.

Do not steer the line past its own seams. When a station asks for context it should have received, or stalls at a missing station, **record what it needed and which upstream station should have carried it — then continue.** Do not hand-feed the missing context to keep the run green. The stall is the finding.

> If your runtime cannot auto-dispatch between agents, run the line by hand: invoke each station's agent in turn, paste in the previous station's output file, save its output, move to the next. The handoffs are the same — you are reading them directly.

#### Step 4 — Read the seams (~25 min)

Walk the transcript and the artefact chain station by station. For each handoff, mark how it went and name the file:

| Mark | Means |
|------|-------|
| clean | the downstream station got exactly what it needed |
| under-supply | the upstream file missed something the downstream needed |
| over-supply | it dumped more than the downstream could use |
| missing | no station owned the handoff |
| routing | the work went to the wrong station |

Distil the top 3–5 into your **seam findings**. Each one is concrete (names the two stations and the file), honest (a stall is more valuable than a hand-fed pass), and actionable in the bootcamp. Then note the **human gates** — every point where the line rolled past a decision a person should have made.

#### Step 5 — Write the run record and hand it off (~15 min)

Fill in the run record — ready template at [`factory-template/runs/run-record.template.md`](factory-template/runs/run-record.template.md). It captures the line you wired, where it stalled, the artefact chain, the top 3–5 seam findings, the human gates, and a one-paragraph bootcamp-handoff statement. Write the handoff statement, then commit the whole repo to the org-visible repo root.

### Failure modes that hit this build

- **The run is staged as a demo and every handoff reports "clean."** The findings become a marketing document. Re-read the transcript asking *"where did a station improvise something the upstream file should have carried?"* and the weak handoffs surface fast.
- **You hand-feed missing context to keep the line green.** That hides the under-supply finding the bootcamp needed. Let the line stall; record the gap; continue.
- **A missing station gets a hastily written stub.** That wastes time and erases the finding. Mark the station missing and move on — the team owns building it.
- **Findings are generic** (*"better cross-role communication"*). Force each one to name the two stations and the file the break occurred on.

### Review criteria

All items must be ✅.

| # | Criterion | ✅ / ❌ |
|---|-----------|--------|
| 1 | An orchestrator (`CLAUDE.md`) exists and names the station order and the output path each station writes | |
| 2 | Every role-agent you have is placed as a station and loads without errors | |
| 3 | The line was run on one running-case feature, with the transcript saved | |
| 4 | The artefact chain in `runs/<feature-slug>/` shows each present station's output, in order | |
| 5 | Every missing station is recorded as a finding, not stubbed | |
| 6 | The seam findings mark each handoff clean / under-supply / over-supply / missing / routing | |
| 7 | At least one live seam finding is documented with the two stations and the file | |
| 8 | At least one human gate is identified — where the line should have paused, and the decision | |
| 9 | The factory and run record are committed as a discoverable, org-visible directory at the repo root | |
| 10 | A revision history with version 1.0 is present | |

**Pass threshold:** 10 / 10. Items 3, 7, 8, and 9 are non-negotiable.

### Carry-Forward

- **Artefact:** the wired factory — your role-agents, the orchestrator, the feature, the transcript, the artefact chain, the seam findings, and the run-record README with the bootcamp-handoff statement.
- **Consumer:** the **team bootcamp** that follows the self-study. Its first session clones the factory, runs a different feature through the line, and decides which seam to harden first.
- **Format:** a version-controlled directory at the root of the sandbox repo.

---

## Assessment

⏱ ~10 minutes

### Knowledge check (3 retrieval questions)

1. *(O1)* Why does a set of ten working role-agents not constitute a delivery system? Name the thing that exists only once a feature runs through all of them.
2. *(O2)* Name the five seam marks. Pick one handoff in your line and describe what an under-supply break at it would look like, citing the file the upstream station should have carried.
3. *(O3)* Give one human gate in your line — where it should fire, and the decision a person makes there rather than the agent.

### Self-reflection (2 prompts)

1. Which handoff in your line broke first, and were you surprised by where it broke? What would the upstream station have to carry to close it?
2. What is the one seam your bootcamp team hardens first, and why this one over the others?

---

## Materials & links

**Legend:** 📌 **Required** — referenced directly in the module · 🔎 **Go deeper** — optional.

### Internal EPAM resources

| # | Resource | Path | Used in | Type |
|---|----------|------|---------|------|
| 1 | I-1 EPAM AI Factory framework (four pillars; the six Environment primitives) | Module 020 §7 | Theory | 📌 Required |
| 2 | I-2 EPAM AI Maturity Program Framework | [leap.epam.com/sp/ai-maturity-program/framework](https://leap.epam.com/sp/ai-maturity-program/framework) | Practical | 📌 Required |
| 3 | I-3 EPAM DIAL (multi-model chat) — drafting the orchestrator and the run record | [chat.lab.epam.com](https://chat.lab.epam.com/) | Practical Steps 1, 5 | 📌 Required |
| 4 | I-4 Starter repo + run-record template | [`factory-template/`](factory-template/) | Practical Steps 1–5 | 📌 Required |
| 5 | I-5 Bootcamp handoff format | Cohort workspace | Practical Step 5 | 📌 Required |
| 6 | I-6 sdlc-factory (the optional ⭐ engine) — [README](sdlc-factory/README.md) · [INSTALL.md](sdlc-factory/INSTALL.md) | This repo | ⭐ challenge | 🔎 Go deeper |
| 7 | I-7 Wired-factory examples from prior cohorts | Cohort workspace (when available) | Practical | 🔎 Go deeper |

### External resources

**E-1 — [Claude Code: sub-agents](https://code.claude.com/docs/en/sub-agents)** — How role-agents load and run as stations.
- 📌 Required — Practical Step 1 · ⏱ ~15 minutes

**E-2 — [Anthropic: Agent Skills (overview + best practices)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)** — Background for specs packaged as Skills.
- 🔎 Go deeper — Practical Step 1

**E-3 — [superpowers (Jesse Vincent, "obra")](https://github.com/obra/superpowers)** — Prerequisite for the optional ⭐ engine only.
- 🔎 Go deeper — ⭐ challenge

**E-4 — [sdlc-factory marketplace (CodeMie AI Native Delivery)](https://gitbud.epam.com/epm-cdme/codemie-public-skills.git)** — The optional ⭐ engine.
- 🔎 Go deeper — ⭐ challenge

**E-5 — [Matthew Skelton & Manuel Pais, *Team Topologies*](https://teamtopologies.com/book)** — Reference for cross-role flow.
- 🔎 Go deeper — Theory

---

> **Going further (optional ⭐).** Once the line runs by hand, [run it on sdlc-factory](star-challenge-run-on-sdlc-factory.md) puts the same specs through a production engine and has you compare what the engine enforces against what you had to watch for by hand. ~30 minutes, counted outside the capstone budget.
