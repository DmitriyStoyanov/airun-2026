# Kata 1 — Compare two models and commit the pick

**Time:** ~15 min · **Difficulty:** Beginner · **Audience:** all learners (any role)
**Micro-skill:** Running one recurring task through two models and committing a one-page selection note.

**Tools, cost, and access:**
- Primary: EPAM DIAL (free for EPAM; compares models side by side, epa.ms/chat)
- Alternatives: GitHub Copilot, Cursor, Claude
- If you lack the primary tool: use any two models in your approved toolchain.

---

## Challenge

Teams choose AI models by habit or by whoever set up the tool first — and that choice is never written down. This kata makes the decision explicit: run the same task through two models, compare the outputs, and commit a one-page note that any teammate can read and challenge.

*Anti-pattern this kills — AP-5 (Chat as Delivery): a model comparison lives in a chat window for about 30 seconds before it is forgotten; here it becomes a committed, versioned artefact. It also counters AP-2 (Tool Cargo Cult): you score models against explicit criteria instead of defaulting to whichever tool is installed.*

---

## Input

A real, recurring task from your current project (one concrete sentence), plus the 3–4 evaluation criteria you fix BEFORE running anything. This is kata 1 — no prior-kata artefact to consume.

---

## Goal

Commit `model-selection-note.md` to your team's shared location: a one-page note that names the task, scores two models against pre-fixed criteria, and states which model you picked and why.

---

## Superpower moment

You turned a gut-feel tool choice into a written, challengeable decision your whole team can reuse.

---

## Steps

Work on a **real, recurring task from your current project** — not a hypothetical.

1. **Name the task.** Write one sentence describing a specific, recurring task where you use (or plan to use) an AI model. Be concrete: *"Generate a first-draft test plan from a user story"* is better than *"testing help."*

2. **Define your evaluation criteria.** Before running anything, write down 3–4 criteria you will use to judge the outputs. Choose from what matters for your task — for example: accuracy, format compliance, completeness, tone, context window fit, cost per run, or data classification compliance. Write the criteria down first; do not change them after seeing the outputs.

3. **Run the same prompt on two models.** Use the exact same input prompt on both models. Choose from what is available in your project environment: GitHub Copilot, Cursor, Claude, Claude Code, or another model in your approved toolchain. Capture a representative excerpt of each output (3–10 lines is enough — not the full response).

4. **Score each output.** For each criterion, assign a score of 1–3 (1 = does not meet, 2 = partially meets, 3 = fully meets). One sentence of evidence per cell.

5. **Select one model and write your rationale.** Choose the model with the stronger score on your highest-priority criterion. Write 2–3 sentences: which model you selected, why, and what the losing model's main shortcoming was for this task.

6. **Commit the artefact.** Save the completed template as `model-selection-note.md` and commit it to your team's shared repository or designated shared location. A chat log is not a committed artefact.

> ⏱ **Time check:** Steps 1–2 = 3 min. Step 3 = 5 min. Steps 4–5 = 5 min. Step 6 = 2 min. If you are still running models at minute 10, stop, capture what you have, and write your rationale from the evidence you already hold.

> 🎓 **EPAM DIAL** (epa.ms/chat) gives you a single interface to compare multiple models side by side without switching tools — the natural environment for this kata. If your engagement permits, use it as Model A and Model B's runtime; otherwise use any two models in your approved toolchain.

---

## Tips — failure modes I have actually seen

- Criteria written after seeing the outputs → fix the criteria first, then run; reverse-engineered criteria only confirm the model you already liked.
- Different prompts on each model → paste one identical prompt verbatim into the artefact and run it unchanged on both.
- One output excerpt missing or both excerpts look the same → capture a distinct 3–10 line excerpt from each model before you score.
- Scorecard cells left empty → populate every cell with a 1–3 score and one sentence of evidence.
- Rationale that does not name the loser's shortcoming → state which model won, on which criterion, and exactly what the losing model failed at.
- Saved only in a chat window → commit the file to a shared location; a chat log is not the artefact.

---

## Output Template

Copy this template exactly. Fill in every field. Do not delete any section header.

```markdown
# Model Selection Note

**Date:** YYYY-MM-DD
**Author:** [Name — Role]
**Project:** [Project name — omit client-confidential details per project policy]
**Task:** [One sentence — the specific recurring task]
**Committed location:** [Repo path or shared folder URL]

---

## Evaluation Criteria

| # | Criterion | Why it matters for this task |
|---|-----------|------------------------------|
| 1 | [e.g., Output accuracy] | [One sentence] |
| 2 | [e.g., Format compliance] | [One sentence] |
| 3 | [e.g., Context window fit] | [One sentence] |
| 4 | [Optional] | |

---

## Prompt Used

[Paste the exact prompt you ran on both models — identical input, no edits between runs]

---

## Output Comparison

### Model A: [Model name]
> [Representative excerpt — 3–10 lines. Use blockquote. Do not paste the full response.]

### Model B: [Model name]
> [Representative excerpt — 3–10 lines. Use blockquote. Do not paste the full response.]

---

## Scorecard

| Criterion | Model A score (1–3) | Model A evidence | Model B score (1–3) | Model B evidence |
|-----------|---------------------|------------------|---------------------|------------------|
| [Criterion 1] | | | | |
| [Criterion 2] | | | | |
| [Criterion 3] | | | | |
| [Criterion 4 — optional] | | | | |
| **Total** | | | | |

---

## Decision

**Selected model:** [Model name]

**Rationale:** [2–3 sentences. State which model won, on which criterion, and what the losing model's main shortcoming was.]

---

## Active Constraint

**What could change this decision within 30 days:**
[One sentence — e.g., token budget cap, client tool approval, context window requirement changes]

---

## Revision history

| Version | Date | Change |
|---------|------|--------|
| 1.0 | YYYY-MM-DD | Initial commit |
```

---

## Outcome

You can now turn a model choice into a committed, peer-readable selection note that scores two models against criteria you fixed up front — and the model you pick here is the one you build a reusable template with in Kata 2.
