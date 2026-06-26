# Kata 3 — Score your project on the AI Maturity Matrix

**Time:** ~75 min (5 sub-exercises × 15 min) · **Difficulty:** Intermediate · **Audience:** all learners (any role)
**Micro-skill:** Scoring a real project across five maturity dimensions and committing an evidence-backed gap analysis with a 30-day plan.

**Tools, cost, and access:**
- Primary: any approved AI chat for drafting (free tier works) + your team repository (commit the file there)
- Anchor: EPAM AI Maturity Program Framework — leap.epam.com (free for EPAM staff)
- If you lack the primary tool: score and write the artefact by hand in any text editor, then commit it; the AI chat only speeds drafting, it does not do the scoring.

## Challenge

A maturity score that lives in someone's head changes nothing. This kata converts your read on your project's AI maturity into a structured, evidence-backed artefact — scored across all five dimensions, with named gaps, root causes, and a 30-day improvement plan that has an owner, a timeline, and a success metric.

*This kata is the antidote to three anti-patterns: AP-4 (Anecdote as Metric) — the scoring method makes anecdotal evidence visible and rejects it; AP-3 (Individual Hero, Team Zero) — the AI Champions dimension scores L1 when one enthusiast carries all usage with no mandate; and AP-5 (Chat as Delivery) — the artefact only counts once committed.*

## Input

Your project, plus the Maturity Self-Read table from your `onboarding.md` (the Onboarding module) — you already gave each dimension a quick level there, and this kata checks those levels against the full matrix and backs each one with evidence. Fallback if you skipped the Onboarding module: score cold from the AI Maturity Matrix below.

## Goal

Commit `maturity-gap-analysis.md` to your team's shared repository — all five dimensions scored with evidence, the top two gaps with root causes, a four-field 30-day improvement plan, and a peer-review record.

## Superpower moment

You turned a hunch about how AI-native your team is into a scored, evidence-backed baseline with a dated improvement plan anyone can check.

## Steps

This is a foundation mega-kata of five sub-exercises. Work through each one in order — the scorecard, gap analysis, and improvement plan build on each other.

### Sub-Exercise 1 — Score: AI Capabilities + Reusability (15 min)

1. **Open the AI Maturity Matrix** (reproduced below) and the Maturity Self-Read table from your `onboarding.md` (the Onboarding module). You already gave each dimension a quick level there — this kata checks those levels against the full matrix and backs each one with evidence. Read the L1, L2, and L3 descriptors for **AI Capabilities** and **Reusability** carefully before scoring anything.

2. **Score AI Capabilities.** Assign your project a level: L1, L2, or L3. Then write 2–3 sentences of evidence — specific, observable facts from your project. Not what you plan to do. Not what one person does. What the team does consistently today.

3. **Score Reusability.** Same method. Use the artefact you committed in Kata 2 as one data point if applicable.

4. **Fill in columns 1 and 2** of the Scorecard in the Output Template.

> ⏱ **Time check:** Reading the matrix = 3 min. Scoring AI Capabilities = 5 min. Scoring Reusability = 5 min. Writing evidence = included in scoring time. If you cannot write evidence in 2–3 sentences, your score is L1 — observable evidence is the definition of L2+.

### Sub-Exercise 2 — Score: AI Champions + Performance Tracking + DAU (15 min)

1. **Score AI Champions.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. Name a specific person if one exists — "we have a Champion" without a name is an L1 signal.

2. **Score Performance Tracking.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. If your evidence is "people say it's faster," that is anecdotal — score L1.

3. **Score DAU.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. DAU = Daily Active Users of AI tools across the team. If you do not have a number, estimate and state that it is an estimate.

4. **Fill in columns 3, 4, and 5** of the Scorecard in the Output Template.

> ⏱ **Time check:** 5 min per dimension. If you are unsure between two levels, pick the lower one — the gap analysis in Sub-Exercise 3 is more valuable when the score is honest.

### Sub-Exercise 3 — Gap Analysis (15 min)

1. **Calculate your overall level.** Average your 5 dimension scores (use 1.0 for L1, 2.0 for L2, 3.0 for L3). Apply the thresholds: 1.0–1.9 = L1, 2.0–2.9 = L2, 3.0 = L3.

2. **Identify your top 2 gaps.** A gap is a dimension where your score is lower than your overall level, or where the L1 descriptor matches your project more than you would like. Name the two dimensions where the gap is most damaging to team delivery — not merely the two lowest scores.

3. **Write a root cause for each gap.** One sentence per gap. A root cause is not a symptom. *"We don't share prompts"* is a symptom. *"There is no designated location for shared prompts and no norm that requires it"* is a root cause.

4. **Fill in the Gap Analysis section** of the Output Template.

> ⏱ **Time check:** Averaging scores = 2 min. Identifying top 2 gaps = 5 min. Writing root causes = 8 min. If you find more than 2 gaps — list them all, then select the 2 most damaging for the improvement plan.

### Sub-Exercise 4 — 30-Day Improvement Plan (15 min)

1. **Write one improvement step per gap.** Two steps total. Each step must be concrete enough that a teammate reading it in 30 days can verify whether it happened.

2. **For each step, fill in all four fields:**
   - **Action** — what specifically will be done (not "improve sharing" — "create a `/prompts` folder in the team repo and move all personal prompt files there by [date]")
   - **Owner** — one named person (not "the team")
   - **Timeline** — a specific date within 30 days
   - **Success metric** — one measurable signal that the step is complete (not "people use it more" — "≥3 teammates have committed at least one prompt template to the shared folder")

3. **Fill in the Improvement Plan section** of the Output Template.

4. **Commit the full artefact** as `maturity-gap-analysis.md` to your team's shared repository. The artefact must include all five scored dimensions, the gap analysis, and the improvement plan before you commit.

> ⏱ **Time check:** Step 1 per gap = 5 min each. Filling in all four fields = included. Committing = 2 min. If your success metric contains the word "better" or "more" — rewrite it with a number.

### Sub-Exercise 5 — Peer Review (15 min)

1. **Share the committed artefact** with your assigned peer reviewer. Share the repository path — not a screenshot, not a copy-paste into chat.

2. **Reviewer reads the full artefact** and completes the Peer Review section of the Output Template. The reviewer must challenge at least one score — if every score looks correct on first read, the reviewer has not reviewed.

3. **Author and reviewer discuss** any challenged scores for no more than 5 minutes. The author may update scores based on the discussion — or keep them and note the disagreement in the revision history.

4. **Author commits the reviewed version** as version 1.1 with the reviewer's name, date, and any score changes noted in the revision history.

> ⏱ **Time check:** Reviewer reads = 5 min. Reviewer fills in peer review section = 5 min. Discussion + author update = 5 min. Async is acceptable — reviewer can leave comments on the committed file within 24 hours.

## Tips — failure modes I have actually seen

- **Evidence reads as a plan, not a fact** ("we're going to start tracking metrics") → score on what the team does consistently today, not on intent; if you can't write 2–3 sentences of observable fact, the score is L1.
- **"We have a Champion" with no name** → name the specific person, or score AI Champions L1; an unnamed Champion is an enthusiast, not a mandate.
- **A success metric that says "better" or "more"** → rewrite it with a number or a binary observable state a teammate can check without asking you.
- **The reviewer signs off without challenging a single score** → the reviewer must challenge at least one score; if every score looks right on first read, no review happened.
- **Root cause is actually a symptom** ("we don't share prompts") → state the structural or behavioural cause ("there is no designated location for shared prompts and no norm that requires it").
- **Saved only in a chat window** → commit the file to the shared repository; a chat log is not the artefact, and an uncommitted gap analysis is AP-5 in its purest form.

## AI Maturity Matrix (source of truth, March 2026)

| # | Dimension | L1 — At Risk | L2 — Baseline | L3 — Frontier |
|---|-----------|-------------|--------------|--------------|
| 1 | **AI Capabilities** | Assisted: results vary | Augmented: >50% deliverables with AI | Agentic: agents handle sub-tasks |
| 2 | **Reusability** | Siloed: local prompts per person | Shared: prompts, context, agents reused | Codified: rules/agents as code, auto improvement loops |
| 3 | **AI Champions** | Sporadic: enthusiasts, no mandate | Designated: ≥1 Champion per team | Embedded: all core roles, Champions network |
| 4 | **Performance Tracking** | Partial: anecdotal, no metrics | Tracked: productivity metrics defined and measured | Governed: AI cost tracking, regular reviews |
| 5 | **DAU** | Low: occasional | Majority: >70% | Prevalent: >80% |
| 6 | **Level Score** | 1.0–1.9 | 2.0–2.9 | 3.0 |
| 7 | **Assessment** | Not required | Required | Required |

## Output Template

Copy this template exactly. Fill in every field. Do not delete any section header.

```markdown
# Maturity Gap Analysis

**Date:** YYYY-MM-DD
**Author:** [Name — Role]
**Project:** [Project name — omit client-confidential details per project policy]
**Committed location:** [Repo path]

---

## Scorecard

| Dimension | Level (L1 / L2 / L3) | Score (1.0 / 2.0 / 3.0) | Evidence (2–3 sentences) |
|---|---|---|---|
| AI Capabilities | | | |
| Reusability | | | |
| AI Champions | | | |
| Performance Tracking | | | |
| DAU | | | |
| **Average** | | **[sum ÷ 5]** | |
| **Overall Level** | | | L1 = 1.0–1.9 / L2 = 2.0–2.9 / L3 = 3.0 |

---

## Gap Analysis

### Gap 1

**Dimension:** [Name]
**Current level:** [L1 / L2 / L3]
**Why this gap is most damaging:** [One sentence — impact on team delivery]
**Root cause:** [One sentence — structural or behavioural cause, not a symptom]

---

### Gap 2

**Dimension:** [Name]
**Current level:** [L1 / L2 / L3]
**Why this gap is most damaging:** [One sentence — impact on team delivery]
**Root cause:** [One sentence — structural or behavioural cause, not a symptom]

---

## 30-Day Improvement Plan

### Step 1 — addresses Gap 1

| Field | Value |
|---|---|
| **Action** | [Specific, observable action — what will be done, not what will be improved] |
| **Owner** | [Named person — not "the team"] |
| **Timeline** | [Specific date within 30 days] |
| **Success metric** | [One measurable signal — must contain a number or a binary observable state] |

---

### Step 2 — addresses Gap 2

| Field | Value |
|---|---|
| **Action** | [Specific, observable action] |
| **Owner** | [Named person] |
| **Timeline** | [Specific date within 30 days] |
| **Success metric** | [One measurable signal] |

---

## Peer Review

**Reviewer:** [Name — Role]
**Date reviewed:** YYYY-MM-DD

| Review question | Reviewer answer |
|---|---|
| Is the evidence for each dimension specific and observable — not aspirational? | [One sentence] |
| Which score do you challenge, and why? | [At least one — dimension, proposed alternative score, reason] |
| Is each root cause a structural/behavioural cause — not a symptom? | Yes / No — [one sentence] |
| Are the success metrics measurable without asking the author? | Yes / No — [one sentence] |
| Would you sign off on this plan as a teammate? | Yes / No — [one sentence] |

---

## Revision History

| Version | Date | Change | Author |
|---|---|---|---|
| 1.0 | YYYY-MM-DD | Initial commit | [Name] |
| 1.1 | YYYY-MM-DD | Post-review update | [Name] |
```

## Outcome

You now hold an evidence-backed maturity baseline for a real project — five dimensions scored, two gaps named with root causes, and a dated 30-day plan a peer has signed off — and this baseline is where your role-specific deep dives start.

> Reference: EPAM AI Maturity Program Framework — https://leap.epam.com/sp/ai-maturity-program/framework
