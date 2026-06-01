# Kata 1 — Model Selection Note

| # | Field | Value |
|---|-------|-------|
| 1 | **Kata** | 1 of 3 |
| 2 | **Name** | Model Selection Note |
| 3 | **Time** | 15 minutes |
| 4 | **Learning Outcome** | WK1 — Evaluate two or more AI models on the same task and select the best fit based on explicit criteria |
| 5 | **Audience** | Cross-functional (any role) |
| 6 | **Format** | Solo, async |
| 7 | **Output artifact** | `model-selection-note.md` — committed to shared team location |

---

## Context

Teams choose AI models by habit or by whoever set up the tool first — and that choice is never written down. This Kata makes the decision explicit: run the same task through two models, compare the outputs, and commit a one-page note that any teammate can read and challenge.

> 🎓 **EPAM DIAL** (epa.ms/chat) gives you a single interface to compare multiple models side-by-side without switching tools — the natural environment for this Kata. If your engagement permits, use it as Model A and Model B's runtime; otherwise use any two models in your approved toolchain.

---

## Task

Work on a **real, recurring task from your current project** — not a hypothetical.

1. **Name the task.** Write one sentence describing a specific, recurring task where you use (or plan to use) an AI model. Be concrete: *"Generate a first-draft test plan from a user story"* is better than *"testing help."*

2. **Define your evaluation criteria.** Before running anything, write down 3–4 criteria you will use to judge the outputs. Choose from what matters for your task — for example: accuracy, format compliance, completeness, tone, context window fit, cost per run, or data classification compliance. Write the criteria down first; do not change them after seeing the outputs.

3. **Run the same prompt on two models.** Use the exact same input prompt on both models. Choose from what is available in your project environment: GitHub Copilot, Cursor, Claude, Claude Code, or another model in your approved toolchain. Capture a representative excerpt of each output (3–10 lines is enough — not the full response).

4. **Score each output.** For each criterion, assign a score of 1–3 (1 = does not meet, 2 = partially meets, 3 = fully meets). One sentence of evidence per cell.

5. **Select one model and write your rationale.** Choose the model with the stronger score on your highest-priority criterion. Write 2–3 sentences: which model you selected, why, and what the losing model's main shortcoming was for this task.

6. **Commit the artifact.** Save the completed template as `model-selection-note.md` and commit it to your team's shared repository or designated shared location. A chat log is not a committed artifact.

> ⏱ **Time check:** Steps 1–2 = 3 min. Step 3 = 5 min. Steps 4–5 = 5 min. Step 6 = 2 min. If you are still running models at minute 10, stop, capture what you have, and write your rationale from the evidence you already hold.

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

## Review Criteria

The facilitator or peer reviewer uses this checklist. All items must be ✅ before the artifact is considered complete.

| # | # | Criterion | ✅ / ❌ |
|---|---|-----------|--------|
| 1 | 1 | Task is specific and real — not a hypothetical or generic description | |
| 2 | 2 | Evaluation criteria are written before outputs are shown (criteria do not appear to be reverse-engineered from the result) | |
| 3 | 3 | The same prompt was used on both models — prompt is pasted verbatim in the artifact | |
| 4 | 4 | Output excerpts from both models are present and distinct | |
| 5 | 5 | Scorecard is fully populated with evidence (no empty cells) | |
| 6 | 6 | A single model is selected with a 2–3 sentence rationale | |
| 7 | 7 | The losing model's shortcoming is explicitly named | |
| 8 | 8 | An active constraint is stated | |
| 9 | 9 | Artifact is committed to a shared location — not a personal note or chat window | |

**Pass threshold:** 9 of 9. Items 3, 6, and 9 are non-negotiable — without the same prompt, a stated rationale, and a committed artifact, the Kata has not been completed.

---

## Anti-Pattern Connection

**Primary — AP-5: Chat as Delivery.** The output of a model comparison lives in a chat window for approximately 30 seconds before it is forgotten. This Kata forces the comparison into a committed, versioned artifact that a teammate can read, challenge, and build on.

**Secondary — AP-2: Tool Cargo Cult.** Scoring models against explicit criteria — rather than defaulting to whichever tool is installed — is the direct antidote to deploying tools without intentional practice or evidence.

---

## Bridge

The model you selected here is the tool you will use to build your reusable prompt template in Kata 2 — the two artifacts are connected by design.
