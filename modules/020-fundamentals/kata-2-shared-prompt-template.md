# Kata 2 — Shared Prompt or Skill Template

| # | Field | Value |
|---|-------|-------|
| 1 | **Kata** | 2 of 3 |
| 2 | **Name** | Shared Prompt or Skill Template |
| 3 | **Time** | 15 min solo + 10 min pair = 25 minutes total |
| 4 | **Learning Outcome** | WK2 — Create a reusable prompt or skill template for a recurring task and validate it with at least one teammate |
| 5 | **Audience** | Cross-functional (any role) |
| 6 | **Format** | Solo → Pair (async-friendly: pair step can be done via comment thread) |
| 7 | **Output artifact** | `prompt-or-skill-template-[task-name].md` — saved in DIAL and committed to team repository |

---

## Context

A prompt or skill that lives in one person's head, personal notes, or local Claude/Cursor folder is invisible to the team. This Kata converts an AI artifact you already use — a prompt, or a Claude/Cursor skill, or an agent config — into a reusable template with a purpose statement, variable placeholders, and an output format instruction. You then validate it by having a teammate run it without any explanation from you.

You can choose what to share:

- A **prompt** — a parameterised natural-language instruction you run inside a chat or agent
- A **skill** — a named, packaged capability (e.g., Claude Skill, Cursor command) that bundles prompt, tools, and context for a recurring task

Same Kata, same template, same review criteria — the format you pick depends on how your team consumes the artifact.

> 🎓 EPAM Learn: *Prompt Engineering Advanced* — for teams that want deeper prompt-template practice before or after this Kata. Covers prompt frameworks, parameterization, patterns/templates, and prompt diagnostics.
> https://learn.epam.com/catalog/detailsPage?id=45af67ef-0174-4ea5-b54a-a29707cf6cfa

---

## Task

### Part A — Solo (15 min)

Work on a **real, recurring task from your current project** — not a hypothetical. Use the model you selected in Kata 1.

1. **Name the recurring task.** Write one sentence. The task must recur at least weekly or per sprint — something you or a teammate does repeatedly. Examples: *"Draft acceptance criteria from a user story,"* *"Summarise a pull request for a non-technical stakeholder,"* *"Generate a test case list from a feature description."*

2. **Write the prompt template.** Use the Output Template below. Your template must contain:
   - A **purpose statement** (one sentence: what this prompt does and for whom)
   - **Variable placeholders** in `{{double_curly_braces}}` for every input that changes between runs (e.g., `{{user_story}}`, `{{target_audience}}`, `{{language}}`)
   - An **output format instruction** (tell the model exactly what format to return: bullet list, markdown table, numbered steps, max word count, etc.)
   - The **prompt body** itself — written so that any teammate can run it without asking you anything

3. **Test it yourself first.** Run the template with real values substituted for all placeholders. Confirm the output is usable. If it is not — revise once, then move on. Do not iterate more than once within the 15-minute window.

4. **Save to DIAL and commit.** Save the completed template file as `prompt-template-[task-name].md` in DIAL and commit the same file to your team's shared repository. Both locations are required — DIAL for runtime sharing, the repository for version control.

> ⏱ **Time check:** Steps 1–2 = 7 min. Step 3 = 5 min. Step 4 = 3 min. If you are still writing the prompt body at minute 10, stop, add placeholders to what you have, and move to testing.

---

### Part B — Pair (10 min)

1. **Send the template to one teammate — no explanation.** Share the DIAL link or the committed file path. Do not explain what the prompt does, how to fill in the placeholders, or what output to expect. The template must be self-explanatory.

2. **Teammate runs the template.** The reviewer substitutes their own real values for all placeholders and runs the prompt in the same model. They do not ask the author for help — if they need to ask, that is feedback data.

3. **Reviewer gives structured feedback.** The reviewer fills in the Peer Review section of the artifact (see Output Template below) and returns it within the 10-minute window. Async is fine — a comment on the committed file or a DIAL annotation is sufficient.

4. **Author commits the reviewed version.** After receiving feedback, the author updates the template if needed and commits version 1.1 with the reviewer's name and date in the revision history.

> ⏱ **Time check:** Step 5 = 1 min. Step 6 = 5 min. Step 7 = 3 min. Step 8 = 1 min.

---

## Output Template

Copy this template exactly. Fill in every field. Do not delete any section header.

```markdown
# Prompt Template: [Task Name]

**Date:** YYYY-MM-DD
**Author:** [Name — Role]
**Project:** [Project name — omit client-confidential details per project policy]
**Model:** [Model used — e.g., Claude via DIAL, GitHub Copilot Chat]
**DIAL location:** [DIAL shared link or folder path]
**Committed location:** [Repo path]

---

## Purpose

[One sentence: what this prompt does, for whom, and at which SDLC stage it is used.]

---

## Variable Placeholders

| Placeholder | Description | Example value |
|---|---|---|
| `{{placeholder_1}}` | [What this variable contains] | [Realistic example] |
| `{{placeholder_2}}` | [What this variable contains] | [Realistic example] |
| `{{placeholder_3}}` | [What this variable contains] | [Realistic example] |

---

## Output Format Instruction

[Tell the model exactly what format to return. Be specific: e.g., "Return a markdown table with columns X, Y, Z. Maximum 10 rows. No preamble."]

---

## Prompt Body

[Full prompt text. Use {{placeholder}} syntax for all variable inputs. The prompt must be runnable by a teammate with zero explanation from you.]

---

## Test Run (Author)

**Input values used:**
- `{{placeholder_1}}` = [value you used]
- `{{placeholder_2}}` = [value you used]

**Output quality:** [One sentence — was the output usable as-is, or did you revise?]

---

## Peer Review

**Reviewer:** [Name — Role]
**Date reviewed:** YYYY-MM-DD
**Model used by reviewer:** [Model name]

**Reviewer input values used:**
- `{{placeholder_1}}` = [value reviewer used]
- `{{placeholder_2}}` = [value reviewer used]

| Review question | Reviewer answer |
|---|---|
| Could you run the template without asking the author anything? | Yes / No — [one sentence] |
| Was the output format what you expected? | Yes / No — [one sentence] |
| Would you use this template on your own work? | Yes / No — [one sentence] |
| One concrete improvement suggestion | [One sentence] |

---

## Revision History

| Version | Date | Change | Author |
|---|---|---|---|
| 1.0 | YYYY-MM-DD | Initial commit | [Name] |
| 1.1 | YYYY-MM-DD | Post-review update | [Name] |
```

---

## Review Criteria

The facilitator or peer reviewer uses this checklist. All items must be ✅ before the artifact is considered complete.

| # | # | Criterion | ✅ / ❌ |
|---|---|-----------|--------|
| 1 | 1 | Task is specific, real, and recurs at least weekly or per sprint | |
| 2 | 2 | Purpose statement is present and written in one sentence | |
| 3 | 3 | At least two variable placeholders are present in `{{double_curly_braces}}` syntax | |
| 4 | 4 | Output format instruction is explicit — format, structure, and constraints are named | |
| 5 | 5 | Prompt body is complete and self-explanatory with no external context needed | |
| 6 | 6 | Author's test run is documented with real input values | |
| 7 | 7 | Peer review section is completed by a named reviewer — not the author | |
| 8 | 8 | Reviewer ran the template independently without asking the author for help | |
| 9 | 9 | Template is saved in DIAL (shared link present) | |
| 10 | 10 | Template is committed to team repository (path present) | |
| 11 | 11 | Revision history shows at least version 1.0 and 1.1 | |

**Pass threshold:** 11 of 11. Items 7, 8, 9, and 10 are non-negotiable — a template that has not been run by another person and is not saved in both DIAL and the repository has not completed this Kata.

---

## Anti-Pattern Connection

**Primary — AP-1: Artifact Hoarding (Prompts, Skills, Agents, Specs).** An AI artifact — prompt, skill, or agent — that exists only in one person's memory, personal notes, or local tool config disappears when that person is unavailable. Saving to DIAL and committing to the repository converts a personal habit into a team asset. The peer review step is the proof: if a teammate cannot run the template without your help, it is still hoarded — regardless of where it is saved.

**Secondary — AP-5: Chat as Delivery.** The prompt template is not the chat output — it is the reusable input structure that produces consistent outputs across the team. The artifact is the template file, not the response it generates.

---

## Bridge

The prompt template you committed here is a Reusability L2 signal on the AI Maturity Matrix. In Kata 3, you will score your entire project across all 5 maturity dimensions — including Reusability — and this artifact will serve as evidence for your self-assessment.
