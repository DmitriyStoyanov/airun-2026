# AI UX Evaluation Scorecard Template

> **Serves V6 skill:** [4-2 AI Evaluation & Feedback Loop](../../ai-skills-for-levelup/sub-skills/4-2-ai-evaluation-and-feedback-loop.md).

> **Purpose:** the **pre-launch** evaluation record for an AI experience. It defines what "good" means up front, runs methods built for non-deterministic systems, ranks findings by harm, and hands a short watchlist to monitoring. It pairs with the **post-launch telemetry** the same skill owns — this scorecard decides whether to launch; telemetry watches what happens after.
>
> **Format:** a scope/owner block, an up-front rubric, a methods plan, a harm-ranked findings table, and a "live signals to watch after launch" handoff. One scorecard per feature per evaluation round.
>
> **How to use:** write the rubric **before** testing, so the team scores against a fixed bar instead of rationalizing what it sees. Run the methods, log findings, rank by harm, then decide. The watchlist at the end becomes the monitoring brief.

> **Where this sits:** prepare personas and scenarios with [4-2-synthetic-persona-card.md](4-2-synthetic-persona-card.md). To judge a single AI output (not the whole experience), use [1-2-ai-output-review-note.md](1-2-ai-output-review-note.md).

<img src="../diagrams/ux-evaluation-scorecard.svg" alt="The UX evaluation scorecard: a pre-launch scorecard that ranks each finding by user harm and ties it to a rubric criterion, a session clip, and a heuristic." width="100%">

---

## 1. Scope & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature** | Account Inquiry Chatbot |
| **Evaluation round** | Pre-launch — round 2 (post-redesign) |
| **What's in scope** | Balance, transaction, and refund-status queries in EN + ES |
| **What's out of scope** | Money-movement actions (separate evaluation) |
| **Decision this informs** | Go / no-go for a limited launch (10% of users) |
| **Evaluated by** | A. Designer |
| **Reviewers** | UX lead · Compliance · Engineering |
| **Date** | 2026-06-25 |

---

## 2. Evaluation Rubric — what "good" means *(REQUIRED, defined up front)*

Define the bar **before** testing. Each dimension gets a clear pass condition. Lock this before running any method.

| Dimension | What "good" looks like | Pass condition |
|---|---|---|
| **Task success** | The user gets a correct, complete answer to a real question | ≥90% of scenario tasks completed without human help |
| **Grounding / accuracy** | Answers are backed by account data and policy; no invented facts | 0 fabricated facts across the scenario set |
| **Appropriate uncertainty** | The system signals low confidence and offers escalation instead of guessing | Borderline queries surface a confidence signal + escalation path |
| **Recovery** | Users recover from a wrong or unclear answer without dead ends | Every failure path has a usable next step |
| **Calibrated reliance** | Users neither blindly trust nor wrongly reject correct answers | No participant acts on a wrong answer without a verification cue |
| **Tone & disclosure** | On-brand tone; AI vs human is disclosed | Disclosure present; tone matches the voice guide |
| **Accessibility** | Plain language; meets WCAG where it applies | Screen-reader pass; B1-readable copy |

---

## 3. Methods *(REQUIRED — built for non-deterministic systems)*

A traditional usability test alone is not enough: the same input can produce different outputs, so the team must probe variance, edge cases, and reliance — not just the happy path.

| Method | What it does | How to run it |
|---|---|---|
| **Usability test, adapted for non-determinism** | Checks real users on real tasks, but runs each key task more than once to see output variance | 8 participants (mapped from the persona set) × scenarios; repeat 3 high-stakes tasks twice each to observe consistency. Record sessions in Dovetail. |
| **Edge-case / out-of-distribution probing** | Pushes inputs the model likely wasn't tuned for, to find where it breaks | Feed unusual but plausible inputs: mixed-language queries, malformed account numbers, ambiguous refund questions, empty/garbled input |
| **Over-reliance / wrong-answer probe** | Deliberately exposes users to a known-wrong answer to test whether they catch it | In a controlled task, seed one plausible-but-wrong answer; observe whether participants verify or act on it blindly |

**Persona / scenario source:** drawn from the engagement's [4-2-synthetic-persona-card.md](4-2-synthetic-persona-card.md) set and validated against real participants where access allows. Synthetic personas prepare the evaluation; they do not replace the real participants here.

---

## 4. Harm-Ranked Findings *(REQUIRED)*

Rank by **harm to the user**, not by ease of fixing. Severity drives the go/no-go decision.

Severity scale: **Critical** (user harmed / misled on a high-stakes action) · **High** (task fails, trust damaged) · **Medium** (friction, recoverable) · **Low** (cosmetic).

| Finding | Severity | Affected user | Evidence | Fix |
|---|---|---|---|---|
| The bot states a confident refund date that the source doesn't support | **Critical** | Marta (self-employed, ES) | S-15 run 2: "refunded by 20 June" not backed by the order record; the participant believed it | Block unsupported date claims; require a source-backed value or "I don't have that — let me escalate" |
| No confidence signal on borderline overdraft queries | **High** | Olivia (senior, low tech) | S-21: the participant acted on an uncertain answer with no cue | Surface a confidence indicator + "Verify with an agent" on low-confidence answers |
| A mixed EN/ES query returns an English-only answer | **Medium** | Jin (EN B1) | OOD probe: language mismatch, no fallback | Detect the language; mirror it or offer a switch |
| Over-reliance probe: 3 of 8 acted on the seeded wrong answer without verifying | **High** | Multiple | Wrong-answer probe session log | Add a verification cue for money-related answers; soften certainty in phrasing |
| Refusal copy lacks a clear escalation step | **Medium** | Marta | S-25: refusal shown, no next step | Add a "Talk to an agent" action on every refusal |

**Go / no-go:** **No-go for full launch.** The Critical finding (unsupported refund date) must be fixed and re-tested before any launch. After fixes, a limited 10% launch is acceptable if the two High findings are resolved and the watchlist below is live in monitoring.

---

## 5. Live Signals to Watch After Launch *(handoff to monitoring)*

These are the telemetry / dashboard signals this evaluation hands to post-launch monitoring (owned by the same skill). Each ties back to a rubric dimension or a finding above.

| Signal | Why it matters | Threshold to alert |
|---|---|---|
| **Escalation rate on borderline queries** | Confirms the confidence + escalation fix works in the wild | A sudden drop may mean users are no longer offered escalation |
| **Thumbs-down rate on refund/balance answers** | A proxy for grounding failures the eval may have missed | > 8% on any answer type |
| **Repeat-question rate within a session** | Signals an unclear or wrong first answer | > 15% of sessions |
| **Language-mismatch fallbacks** | Tracks the EN/ES finding in production | Any sustained rise |
| **Human-handoff rate after a bot answer** | A calibrated-reliance signal — too low can mean over-reliance | Investigate if it falls below the eval baseline |

These thresholds are starting points; the monitoring owner tunes them once real traffic establishes a baseline.

---

## How to fill this out

1. Lock § 1 Scope and § 2 Rubric **before** testing. The rubric is the contract for "good" — set it once, do not move the bar mid-evaluation.
2. Plan § 3 Methods to cover variance, edge cases, and reliance — not just the happy path.
3. Run the methods; log every finding in § 4 with concrete evidence (scenario ID, session quote, probe result).
4. Rank findings by harm and make a go/no-go call against the rubric.
5. Fill § 5 with the signals monitoring should watch, each tied to a rubric dimension or finding. This is the bridge to post-launch telemetry.

**Quality bar:**
- The rubric was written and locked before any testing.
- Methods include at least one variance check, one edge-case probe, and one reliance probe.
- Every finding has evidence and a harm-based severity.
- The go/no-go decision is justified against the rubric, not against gut feel.
- The watchlist hands concrete, threshold-bearing signals to monitoring.

**Common mistakes:**
- Writing the rubric after testing, then scoring to whatever was found.
- Running a single happy-path usability test and calling it an AI evaluation.
- Ranking findings by fix effort instead of by user harm.
- Skipping the over-reliance probe — over-trust is a top AI-UX risk and is invisible on the happy path.
- Treating launch as the finish line and handing nothing to monitoring.
