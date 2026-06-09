# Kata 3 — Maturity Gap Analysis

| # | Field | Value |
|---|-------|-------|
| 1 | **Kata** | 3 of 3 |
| 2 | **Name** | Maturity Gap Analysis |
| 3 | **Time** | 5 sub-exercises × 15 min = 75 minutes total |
| 4 | **Learning Outcome** | WK3 — Self-assess a real project against the AI Maturity Matrix across all 5 dimensions, identify the top gaps, and propose two concrete next steps |
| 5 | **Audience** | Cross-functional (any role) |
| 6 | **Format** | Solo (sub-exercises 1–4) → Peer review (sub-exercise 5) |
| 7 | **Output artifact** | `maturity-gap-analysis.md` — committed to shared team location, peer-reviewed |

---

## Context

A maturity score that lives in someone's head changes nothing. This Kata converts your intuition about your project's AI maturity into a structured, evidence-backed artifact — scored across all 5 dimensions, with named gaps, root causes, and a 30-day improvement plan that has an owner, a timeline, and a success metric.

---

## Sub-Exercise 1 — Score: AI Capabilities + Reusability (15 min)

### Task

1. **Open the AI Maturity Matrix** (reproduced below) and the Maturity Self-Read table from your `onboarding.md` (Module 010). You already gave each dimension a quick level there — this kata checks those levels against the full matrix and backs each one with evidence. Read the L1, L2, and L3 descriptors for **AI Capabilities** and **Reusability** carefully before scoring anything.

2. **Score AI Capabilities.** Assign your project a level: L1, L2, or L3. Then write 2–3 sentences of evidence — specific, observable facts from your project. Not what you plan to do. Not what one person does. What the team does consistently today.

3. **Score Reusability.** Same method. Use the artifact you committed in Kata 2 as one data point if applicable.

4. **Fill in columns 1 and 2** of the Scorecard in the Output Template.

> ⏱ **Time check:** Reading the matrix = 3 min. Scoring AI Capabilities = 5 min. Scoring Reusability = 5 min. Writing evidence = included in scoring time. If you cannot write evidence in 2–3 sentences, your score is L1 — observable evidence is the definition of L2+.

---

## Sub-Exercise 2 — Score: AI Champions + Performance Tracking + DAU (15 min)

### Task

1. **Score AI Champions.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. Name a specific person if one exists — "we have a Champion" without a name is an L1 signal.

2. **Score Performance Tracking.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. If your evidence is "people say it's faster," that is anecdotal — score L1.

3. **Score DAU.** Assign L1, L2, or L3. Write 2–3 sentences of evidence. DAU = Daily Active Users of AI tools across the team. If you do not have a number, estimate and state that it is an estimate.

4. **Fill in columns 3, 4, and 5** of the Scorecard in the Output Template.

> ⏱ **Time check:** 5 min per dimension. If you are unsure between two levels, pick the lower one — the gap analysis in Sub-Exercise 3 is more valuable when the score is honest.

---

## Sub-Exercise 3 — Gap Analysis (15 min)

### Task

1. **Calculate your overall level.** Average your 5 dimension scores (use 1.0 for L1, 2.0 for L2, 3.0 for L3). Apply the thresholds: 1.0–1.9 = L1, 2.0–2.9 = L2, 3.0 = L3.

2. **Identify your top 2 gaps.** A gap is a dimension where your score is lower than your overall level, or where the L1 descriptor matches your project more than you would like. Name the two dimensions where the gap is most damaging to team delivery — not just the two lowest scores.

3. **Write a root cause for each gap.** One sentence per gap. A root cause is not a symptom. *"We don't share prompts"* is a symptom. *"There is no designated location for shared prompts and no norm that requires it"* is a root cause.

4. **Fill in the Gap Analysis section** of the Output Template.

> ⏱ **Time check:** Averaging scores = 2 min. Identifying top 2 gaps = 5 min. Writing root causes = 8 min. If you find more than 2 gaps — list them all, then select the 2 most damaging for the improvement plan.

---

## Sub-Exercise 4 — 30-Day Improvement Plan (15 min)

### Task

1. **Write one improvement step per gap.** Two steps total. Each step must be concrete enough that a teammate reading it in 30 days can verify whether it happened.

2. **For each step, fill in all four fields:**
   - **Action** — what specifically will be done (not "improve sharing" — "create a `/prompts` folder in the team repo and move all personal prompt files there by [date]")
   - **Owner** — one named person (not "the team")
   - **Timeline** — a specific date within 30 days
   - **Success metric** — one measurable signal that the step is complete (not "people use it more" — "≥3 teammates have committed at least one prompt template to the shared folder")

3. **Fill in the Improvement Plan section** of the Output Template.

4. **Commit the full artifact** as `maturity-gap-analysis.md` to your team's shared repository. The artifact must include all five scored dimensions, the gap analysis, and the improvement plan before you commit.

> ⏱ **Time check:** Step 1 per gap = 5 min each. Filling in all four fields = included. Committing = 2 min. If your success metric contains the word "better" or "more" — rewrite it with a number.

---

## Sub-Exercise 5 — Peer Review (15 min)

### Task

1. **Share the committed artifact** with your assigned peer reviewer. Share the repository path — not a screenshot, not a copy-paste into chat.

2. **Reviewer reads the full artifact** and completes the Peer Review section of the Output Template. The reviewer must challenge at least one score — if every score looks correct on first read, the reviewer has not reviewed.

3. **Author and reviewer discuss** any challenged scores for no more than 5 minutes. The author may update scores based on the discussion — or keep them and note the disagreement in the revision history.

4. **Author commits the reviewed version** as version 1.1 with the reviewer's name, date, and any score changes noted in the revision history.

> ⏱ **Time check:** Reviewer reads = 5 min. Reviewer fills in peer review section = 5 min. Discussion + author update = 5 min. Async is acceptable — reviewer can leave comments on the committed file within 24 hours.

---

## AI Maturity Matrix (source of truth, March 2026)

| # | Dimension | L1 — At Risk | L2 — Baseline | L3 — Frontier |
|---|-----------|-------------|--------------|--------------|
| 1 | **AI Capabilities** | Assisted: results vary | Augmented: >50% deliverables with AI | Agentic: agents handle sub-tasks |
| 2 | **Reusability** | Siloed: local prompts per person | Shared: prompts, context, agents reused | Codified: rules/agents as code, auto improvement loops |
| 3 | **AI Champions** | Sporadic: enthusiasts, no mandate | Designated: ≥1 Champion per team | Embedded: all core roles, Champions network |
| 4 | **Performance Tracking** | Partial: anecdotal, no metrics | Tracked: productivity metrics defined and measured | Governed: AI cost tracking, regular reviews |
| 5 | **DAU** | Low: occasional | Majority: >70% | Majority: >80% |
| 6 | **Level Score** | 1.0–1.9 | 2.0–2.9 | 3.0 |
| 7 | **Assessment** | Not required | Required | Required |

---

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

---

## Review Criteria

The facilitator or peer reviewer uses this checklist. All items must be ✅ before the artifact is considered complete.

| # | # | Criterion | ✅ / ❌ |
|---|---|-----------|--------|
| 1 | 1 | All 5 dimensions are scored with a level and a numeric score | |
| 2 | 2 | Evidence for each dimension is 2–3 sentences of specific, observable fact — not aspiration | |
| 3 | 3 | Overall level is correctly calculated from the average score | |
| 4 | 4 | Top 2 gaps are identified by delivery impact — not just by lowest score | |
| 5 | 5 | Each root cause is structural or behavioural — not a symptom | |
| 6 | 6 | Each improvement step has a named owner (not "the team") | |
| 7 | 7 | Each improvement step has a specific date within 30 days | |
| 8 | 8 | Each success metric contains a number or a binary observable state | |
| 9 | 9 | Peer review section is completed by a named reviewer — not the author | |
| 10 | 10 | Reviewer has challenged at least one score | |
| 11 | 11 | Artifact is committed to shared repository — not a personal note or chat window | |
| 12 | 12 | Revision history shows at least version 1.0 and 1.1 | |

**Pass threshold:** 12 of 12. Items 2, 8, 9, 10, and 11 are non-negotiable — aspirational evidence, unmeasurable metrics, and unreviewed or uncommitted artifacts do not pass.

---

## Anti-Pattern Connection

**Primary — AP-4: Anecdote as Metric.** The scoring method in this Kata is designed to make anecdotal evidence visible and reject it. If your evidence for Performance Tracking is "people say it's faster" — the matrix forces you to score L1. The success metric requirement (must contain a number) is the direct antidote.

**Secondary — AP-3: Individual Hero, Team Zero.** The AI Champions dimension exposes this pattern structurally: if one enthusiast carries all AI usage and no mandate exists, the score is L1 regardless of that person's individual output. The improvement plan must address the team, not the individual.

**Tertiary — AP-5: Chat as Delivery.** The artifact must be committed. A gap analysis discussed in a meeting or typed into a chat window and never committed is AP-5 in its purest form.

---

## Bridge

This artifact is your project's current baseline. In Section 1.x, you will return to it — the improvement plan you committed here is the starting point for role-specific deep dives across the AI Factory.

> Reference: EPAM AI Maturity Program Framework — https://leap.epam.com/sp/ai-maturity-program/framework
