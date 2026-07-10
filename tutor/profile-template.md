---
type: learner-profile
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
---

# Learner Profile

> Written by `/setup` and updated as you go. Auto-loaded at the start of every tutor session.
> Keep it short and honest — it steers how the tutor explains, coaches, and tracks your progress.

## Identity

- **Name:** [optional]
- **Role:** [one of: Consulting/SME · PM/BA · Design · Architecture · Engineering ·
  Quality · Data · Infrastructure & Ops · Security · Delivery/PM]
- **Level:** [beginner · intermediate · advanced]
- **Running case:** [Case A (Meridian Retail) · Case B (Kepler Insurance) ·
  Case C (Nordstar Materials, Data deep role only) · own project]

## Progress

Coarse status: `not-started → in-progress → done`. `last_touched` is the date you opened the
module. The Notes column captures anything worth remembering for resume — sections covered,
assessment feedback, sticking points.

You drive your own path: modules can be taken in **any order**, and assessments/katas are
recommended, not required. A module reaches `done` either by finishing its deliverable **or** by
**self-attestation** — telling the tutor you already know it (the Notes column records which).

`Stage` is the **durable** record of how far a role module's two-stage arc has been completed —
`—` (no stage finished), `wide-done` (Wide theory + Wide kata series done), or `deep-done` (Deep
katas + Final Kata done). Unlike Session state, it survives switching to another module and back:
it's what gates the Deep-track offer (so the offer still fires when you return to your role module
later). Foundation modules (010/020/030) and the Assembly Line (1111) are single-stage — they leave
`Stage` at `—` and rely on Status alone.

| Module | Track | Status | Stage | Last touched | Notes |
|--------|-------|--------|-------|--------------|-------|
| 010 — Onboarding | foundation | not-started | — | | |
| 020 — Fundamentals | foundation | not-started | — | | |
| 030 — AI Factories & EPAM | foundation | not-started | — | | |
| 100 — Consulting / SME | role | not-started | — | | |
| 200 — PM / BA | role | not-started | — | | |
| 300 — Design | role | not-started | — | | |
| 400 — Architecture | role | not-started | — | | |
| 500 — Engineering | role | not-started | — | | |
| 600 — Quality | role | not-started | — | | |
| 700 — Data | role | not-started | — | | |
| 800 — Infrastructure & Ops | role | not-started | — | | |
| 900 — Security | role | not-started | — | | |
| 1000 — Management / Delivery | role | not-started | — | | |
| 1111 — Assembly Line | assembly | not-started | — | | |

## Session state

A **single cursor** for the *one* module you're currently inside, so `/tutor` can resume mid-flow.
The tutor updates it silently and **resets it whenever you switch modules** — so nothing durable
lives here. Durable per-module progress (how far each module's stages are done) is the Progress
table's `Stage` column, not this. Role modules run in two stages — a **Wide stage** everyone does,
then a **Deep stage** only your role's module reaches, once its `Stage` reads `wide-done`.

- **Current module:** [e.g. 200, or empty if none]
- **Stage:** [wide · deep] — which stage of the current module you're actively in (defaults to
  `wide`; only the module matching your role ever reaches `deep`)
- **Last branch:** [assessment · clarify · none]
- **Clarify position:** [last section covered, e.g. §1.2 of Wide; empty if branch not used]
- **Assessment position:** [last question index, e.g. Q2 of 5; empty if branch not used or done]
- **Pending:** [kata-choice · empty] — set to `kata-choice` when a branch (assessment or
  walkthrough) finishes and the kata-vs-deepen offer is on the table. On resume this re-presents
  that offer instead of re-opening the finished branch. Cleared once the learner picks a path.

Whether the current stage's summary was already shown isn't stored — it's inferred from `Last
branch`/positions (if a branch is underway, the summary was shown; otherwise present it). A
harmless re-show on an early return is fine.

## Notes / log

- [Free-form running log: blockers, decisions, artefacts produced, things to revisit. Kata coach
  may write a one-line own-project context here the first time it's needed.]
