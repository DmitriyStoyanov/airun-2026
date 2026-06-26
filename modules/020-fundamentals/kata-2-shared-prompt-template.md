# Kata 2 — Build a reusable prompt or skill template

**Time:** ~25 min (15 solo + 10 pair) · **Difficulty:** Beginner · **Audience:** all learners (any role)
**Micro-skill:** Turning a prompt or skill you already use into a parameterised template a teammate can run with no explanation.

**Tools, cost, and access:**
- Primary: EPAM DIAL (save the template) + your team repository (commit it), included in your EPAM engagement
- Alternatives: any approved chat or agent in your toolchain
- If you lack the primary tool: save the template to any shared location your team already uses for version control, and link it from wherever your team stores prompts

---

## Challenge

A prompt or skill that lives in one person's head, personal notes, or local Claude/Cursor folder is invisible to the team. This kata converts an AI artefact you already use — a prompt, a Claude/Cursor skill, or an agent config — into a reusable template with a purpose statement, variable placeholders, and an output format instruction. You then validate it by having a teammate run it with no explanation from you.

You can choose what to share:

- A **prompt** — a parameterised natural-language instruction you run inside a chat or agent
- A **skill** — a named, packaged capability (e.g., Claude Skill, Cursor command) that bundles prompt, tools, and context for a recurring task

Same kata, same template, same criteria — the format you pick depends on how your team consumes the artefact.

*This kata is the direct counter to AP-1 (Artefact Hoarding) and AP-5 (Chat as Delivery): the deliverable is the committed template file, not the chat response it generates, and it is hoarded until a teammate can run it without your help.*

---

## Input

An AI artefact you already use — a prompt, a Claude/Cursor skill, or an agent config — and the model you selected in Kata 1. Fallback if you skipped Kata 1: pick any model in your approved toolchain.

---

## Goal

Produce `prompt-or-skill-template-[task-name].md` — a parameterised template with purpose, placeholders, and output-format instruction — saved in DIAL, committed to the team repository, and run cold by one teammate who fills in the Peer Review section.

---

## Superpower moment

A teammate ran your prompt cold and got a usable result — your personal trick is now a team asset.

---

## Steps

**Part A — Solo (15 min)**

Work on a **real, recurring task from your current project** — not a hypothetical. Use the model you selected in Kata 1.

1. **Name the recurring task.** Write one sentence. The task must recur at least weekly or per sprint — something you or a teammate does repeatedly. Examples: *"Draft acceptance criteria from a user story,"* *"Summarise a pull request for a non-technical stakeholder,"* *"Generate a test case list from a feature description."*

2. **Write the prompt template.** Use the Output Template below. Your template must contain:
   - A **purpose statement** (one sentence: what this prompt does and for whom)
   - **Variable placeholders** in `{{double_curly_braces}}` for every input that changes between runs (e.g., `{{user_story}}`, `{{target_audience}}`, `{{language}}`)
   - An **output format instruction** (tell the model exactly what format to return: bullet list, markdown table, numbered steps, max word count, etc.)
   - The **prompt body** itself — written so that any teammate can run it without asking you anything

3. **Test it yourself first.** Run the template with real values substituted for all placeholders. Confirm the output is usable. If it is not — revise once, then move on. Do not iterate more than once within the 15-minute window.

4. **Save to DIAL and commit.** Save the completed template file as `prompt-or-skill-template-[task-name].md` in DIAL and commit the same file to your team's shared repository. Both locations are required — DIAL for runtime sharing, the repository for version control.

> ⏱ **Time check:** Steps 1–2 = 7 min. Step 3 = 5 min. Step 4 = 3 min. If you are still writing the prompt body at minute 10, stop, add placeholders to what you have, and move to testing.

**Part B — Pair (10 min)**

1. **Send the template to one teammate — no explanation.** Share the DIAL link or the committed file path. Do not explain what the prompt does, how to fill in the placeholders, or what output to expect. The template must be self-explanatory.

2. **Teammate runs the template.** The reviewer substitutes their own real values for all placeholders and runs the prompt in the same model. They do not ask the author for help — if they need to ask, that is feedback data.

3. **Reviewer gives structured feedback.** The reviewer fills in the Peer Review section of the artefact (see Output Template below) and returns it within the 10-minute window. Async is fine — a comment on the committed file or a DIAL annotation is sufficient.

4. **Author commits the reviewed version.** After receiving feedback, the author updates the template if needed and commits version 1.1 with the reviewer's name and date in the revision history.

> ⏱ **Time check:** Step 1 = 1 min. Step 2 = 5 min. Step 3 = 3 min. Step 4 = 1 min.

> 🎓 EPAM Learn: *Prompt Engineering Advanced* — for teams that want deeper prompt-template practice before or after this kata. Covers prompt frameworks, parameterization, patterns/templates, and prompt diagnostics.
> https://learn.epam.com/catalog/detailsPage?id=45af67ef-0174-4ea5-b54a-a29707cf6cfa

---

## Tips — failure modes I have actually seen

- Template saved only in a chat window or local folder -> commit the file to the repository and save it in DIAL; a chat log is not the artefact.
- No variable placeholders, so only you can run it -> add `{{double_curly_braces}}` for every input that changes between runs (at least two).
- Purpose buried or missing -> state it in one sentence at the top: what the prompt does, for whom, and at which SDLC stage.
- Output format left to the model's guess -> name the exact format, structure, and constraints in the output instruction.
- Author reviews their own template -> a named teammate who is not the author must run it independently and complete the Peer Review section.
- Teammate had to ask you how to run it -> the template is still hoarded; fix the prompt body until it runs with zero explanation.
- No revision history -> record version 1.0 (initial commit) and version 1.1 (post-review update) with names and dates.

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

## Outcome

You can turn a prompt or skill you already rely on into a parameterised template a teammate runs cold and a peer review proves works — and this committed template is a Reusability L2 signal you score in Kata 3.
