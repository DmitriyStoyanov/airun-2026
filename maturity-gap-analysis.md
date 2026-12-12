# Maturity Gap Analysis

**Date:** 2026-12-09 (v1.1: 2026-12-12)
**Author:** Dmitry Stoyanov — Tech Lead DevOps
**Project:** 1599-BURB-SUP (scored at stream level)
**Committed location:** github.com/DmitriyStoyanov/airun-2026/blob/main/maturity-gap-analysis.md (shared team repo for now, open to edits by other team members; to be moved to the project repository later)

> v1.1 — post-review update, reviewed by Serhii Osypchuk on 2026-12-12.

---

## Scorecard

| Dimension | Level (L1 / L2 / L3) | Score (1.0 / 2.0 / 3.0) | Evidence (2–3 sentences) |
|---|---|---|---|
| AI Capabilities | L1 | 1.0 | Fewer than 50% of the stream's deliverables are produced with AI (author's estimate, not measured). Agents handle sub-tasks in pockets — the upstream-update agent works from a specification with human review — but spec-first is practised by some members only, not as a team standard. L2 requires >50% of deliverables with AI. |
| Reusability | L2 | 2.0 | Agents live in team repositories with a named owner; changes go through MRs reviewed by another engineer before merge (upstream-update agent, 2 users). The MR-review assistant (~5 users) keeps its history and corrections in CodeMie; the investigation agent is used by many people. Improvement is a manual feedback loop with regular reviews; there is no eval and no automatic improvement loop, so not L3. |
| AI Champions | L3 | 3.0 | Seven AI Champions are designated across four roles: Dev (Viktor Tachyla), DevOps (Dmitry Stoyanov, Aleksandr Stasko), QA (Vadym Savchenko, Danylo Romanov), BA (Uladzimir Pauliukovich, Illia Trukhan). They were appointed at delivery-management level within the AI Adoption Pilot, which ran for several months, and they meet daily inside teams and weekly project-wide to share what they learned. The stream's Champions take part (weekly; daily where possible); within this stream both Champions are DevOps, the other roles sit in other streams of the project and connect through the network. |
| Performance Tracking | L2 | 2.0 | Metrics come from Delivery Central, Jira and CodeMie; AI-related cost is tracked and expenditure is reviewed monthly (sources confirmed by the reviewer). ROI at delivery level is not calculated, so productivity gain is not yet shown against cost (re-scored from L3 on 2026-12-05 against 020 Block 3 §3.2, Dim 4). |
| DAU | L3 | 3.0 | 6 of the 7 team members counted were active daily over the last few days checked, which is ~86% (>80% = L3). The team is counted as 7; the eighth person, who has no AI access, is not counted for now. This is an estimate from a short window, not a long series. |
| **Average** | | **2.2** | (1.0 + 2.0 + 3.0 + 2.0 + 3.0) ÷ 5 |
| **Overall Level** | **L2** | | L1 = 1.0–1.9 / L2 = 2.0–2.9 / L3 = 3.0 |

---

## Gap Analysis

### Gap 1

**Dimension:** AI Capabilities
**Current level:** L1
**Why this gap is most damaging:** With under half of deliverables AI-assisted and spec-first used by only some members, the stream gets inconsistent results and cannot move to "agent prepares a spec, human reviews, then implement".
**Root cause:** There is no team-wide norm or entry check that requires a reviewed specification before an infrastructure task starts, so spec-first depends on individual habit.

---

### Gap 2

**Dimension:** Performance Tracking
**Current level:** L2
**Why this gap is most damaging:** Without ROI at delivery level the value of AI cannot be shown against its cost, which is exactly what is needed while L3 and AI Factory adoption are being agreed for the pilot projects.
**Root cause:** There is no agreed formula that joins AI cost (CodeMie) with delivery metrics (Delivery Central, Jira), so the data sits in three systems and ROI is never calculated.

---

## 30-Day Improvement Plan

### Step 1 — addresses Gap 1

| Field | Value |
|---|---|
| **Action** | Add a mandatory "Spec" section (goal, contract/inputs, acceptance check) to the infra task / MR template in the team repository, and run infra tasks spec-first: the agent drafts the spec, a human reviews it before implementation starts. |
| **Owner** | Dmitry Stoyanov |
| **Timeline** | 2027-01-08 |
| **Success metric** | ≥3 infra tasks completed with a human-reviewed spec linked in the MR, and the template change merged. |

---

### Step 2 — addresses Gap 2

| Field | Value |
|---|---|
| **Action** | Define an ROI formula for the stream that joins AI cost from CodeMie with delivery metrics from Delivery Central and Jira, calculate it once for one reporting period from existing data, and commit the formula, the data sources and the result to the team repository. |
| **Owner** | Dmitry Stoyanov |
| **Timeline** | 2027-01-08 |
| **Success metric** | A document with the ROI formula, named data sources and one calculated value for one period is committed to the team repository (binary: committed / not committed by the date). |

---

## Peer Review

**Reviewer:** Serhii Osypchuk — Service Delivery Manager
**Date reviewed:** 2026-12-12

| Review question | Reviewer answer |
|---|---|
| Is the evidence for each dimension specific and observable — not aspirational? | Agrees with the evidence; confirms the Performance Tracking metrics come from Delivery Central, Jira and CodeMie. |
| Which score do you challenge, and why? | AI Champions (L2): the pilot project also has Developer, BA and QA Champions in other streams, a Champions network meets daily inside teams and weekly project-wide. Accepted by the author: L2 → L3. |
| Is each root cause a structural/behavioural cause — not a symptom? | Yes — a root cause sits at the structural or behavioural level, not at the symptom level. |
| Are the success metrics measurable without asking the author? | Yes — they are visible in shared tools: Jira, Delivery Central, CodeMie. |
| Would you sign off on this plan as a teammate? | Yes — would sign off. |

---

## Revision History

| Version | Date | Change | Author |
|---|---|---|---|
| 1.0 | 2026-12-09 | Initial commit | Dmitry Stoyanov |
| 1.1 | 2026-12-12 | Post-review update (reviewer: Serhii Osypchuk): AI Champions L2 → L3 after reviewer challenge; average 2.0 → 2.2; Gap 2 changed from AI Champions to Performance Tracking; Step 2 rewritten (ROI calculation); DAU scope and Performance Tracking sources clarified | Dmitry Stoyanov |
