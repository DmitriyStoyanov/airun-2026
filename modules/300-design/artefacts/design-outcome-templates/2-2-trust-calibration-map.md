# Trust Calibration Map Template

> **Serves V6 skill:** [2-2 User-AI Interaction Research](../../ai-skills-for-levelup/sub-skills/2-2-user-ai-interaction-research.md).
>
> **Purpose:** overlay the user's mental model and trust onto an AI interaction journey, so the designer can see — per touchpoint — where trust is calibrated, where over-reliance is a risk, and where trust breaks. Each finding produces a concrete design directive.
>
> **Format:** a single research-backed map covering study setup, mental-model findings, the per-touchpoint calibration table, and a trust-breakage-and-recovery section.
>
> **How to use:** create one map per AI feature or flow. Ground it in real study evidence. The output is not a description of trust — it is a list of design directives, one per touchpoint where belief and reality diverge.

<img src="../diagrams/trust-calibration-map.svg" alt="The trust calibration map: a journey overlay marking where user trust is well calibrated, where over-reliance is a risk, and where trust breaks and must be rebuilt." width="100%">

---

## 1. Study Setup *(REQUIRED)*

| Field | Value |
|---|---|
| **Map title** | AI Financial-Insights Panel — Trust Calibration Map |
| **Map ID** | TCM-03 |
| **Owner** | A. Designer |
| **Feature studied** | AI-generated spending insights inside a personal-banking app |
| **Research question** | Where do users over-trust or under-trust the AI insights, and where does trust break? |
| **Method** | Moderated think-aloud sessions + post-task trust interview |
| **Participants** | 12 (existing app users, mixed financial confidence) |
| **Evidence location** | Dovetail project "Insights Trust 2026" — sessions S-01 … S-12 |
| **Last updated** | 2026-06-21 |
| **Version** | 1.0 |

---

## 2. Mental-Model Findings *(REQUIRED)*

Capture what users believe the AI can and cannot do — before mapping touchpoints. The gap between belief and reality is where the design work lives.

| What users believe the AI **can** do | Evidence | Is the belief accurate? |
|---|---|---|
| "It reads all my transactions and knows my full picture" | S-02, S-06, S-09 | Partly — it sees this account only, not external accounts |
| "If it shows a number, the number is checked" | S-01, S-04, S-11 | No — figures are estimates with a confidence range |
| "It can predict whether I'll overspend next month" | S-05, S-08 | Partly — it projects from history, with wide uncertainty |

| What users believe the AI **can't** do | Evidence | Is the belief accurate? |
|---|---|---|
| "It can't see my other bank's accounts" | S-03, S-10 | Accurate |
| "It won't move my money on its own" | S-07 | Accurate |
| "It doesn't really understand why I spent — just the amounts" | S-12 | Accurate |

**Why this matters:** where users believe more than the AI can deliver (rows marked "No" or "Partly"), the design must lower confidence and add disclosure. Where users correctly understand a limit, the design must preserve that understanding, not accidentally undermine it.

---

## 3. Trust Calibration Map *(REQUIRED — the core artifact)*

For each touchpoint in the AI interaction, record the user's belief, the trust zone, the evidence, and the design directive it implies.

**Trust zones:**
- **Calibrated trust** — the user's confidence matches what the AI can actually do. The target state.
- **Over-reliance risk** — the user trusts more than warranted; a risk of acting on a wrong or uncertain output.
- **Trust-breakage moment** — the user catches the AI being wrong / unclear / overconfident; trust drops sharply.

| Touchpoint | User belief | Trust zone | Evidence | Design directive |
|---|---|---|---|---|
| **Insight headline ("You overspent on dining")** | "This is a verified fact" | Over-reliance risk | S-01, S-04 | Frame it as an observation with its basis ("Based on this account, dining was 30% above your usual"), not a verdict |
| **Projected month-end balance** | "It knows what I'll have left" | Over-reliance risk | S-05, S-08 | Show the figure as a range, not a point; attach a low/medium/high confidence state |
| **"Why this insight?" (no explanation present)** | "I can't tell where this came from" | Trust-breakage moment | S-02, S-09 | Add a source/provenance line: which transactions and what time window drove the insight |
| **Category label that was wrong** | "It mislabeled my rent as shopping — what else is wrong?" | Trust-breakage moment | S-06, S-11 | Make labels correctable inline; treat a correction as a recovery moment (see § 4) |
| **Disclosure that the account is single-source** | "Good, it's only this account" | Calibrated trust | S-03, S-10 | Preserve — keep the single-account scope visible; do not imply a full financial picture |

**How to read a row:** the design directive is the deliverable. A touchpoint in the over-reliance or breakage zone must produce a directive; a calibrated touchpoint produces a "preserve" directive so a later redesign doesn't regress it.

---

## 4. Trust Breakage & Recovery *(REQUIRED)*

For each breakage moment, design the recovery. A broken-trust moment that is handled well can rebuild more trust than one that never broke.

| Breakage moment | What the user does | Recovery design | Recovery goal |
|---|---|---|---|
| **Wrong category label** | Doubts all other insights; stops reading | Inline correction + "Thanks — we'll use this" acknowledgement; recompute the affected insight | Convert the error into evidence that the system listens and adapts |
| **Overconfident figure later proved wrong** | Feels misled; disengages | Show the confidence state up front so the figure was never presented as certain; on a miss, explain the range it fell within | Prevent the breakage by never overstating confidence in the first place |
| **No explanation available** | Assumes the AI is guessing | Always-available "Why this?" with the underlying transactions and window | Replace suspicion with a checkable basis |

**Principle:** the cheapest recovery is prevention — calibrate confidence before the user is surprised. Where surprise is unavoidable (a genuine error), the recovery must acknowledge it honestly and give the user control to fix it.

---

## 5. Worked Example — AI Financial-Insights Panel *(illustrative)*

The tables above describe a real-shaped study: 12 think-aloud sessions on an AI spending-insights panel in a banking app.

- The mental-model findings (§ 2) showed users believed the AI saw their full financial picture and that displayed figures were verified — both inaccurate.
- The map (§ 3) located two over-reliance touchpoints (headline verdicts, point-estimate projections) and two breakage moments (missing explanation, wrong category label).
- Each produced a directive: reframe verdicts as observations, show projections as confidence-rated ranges, add provenance, and make labels correctable.
- The recovery section (§ 4) turned the correctable-label flow into a trust-rebuilding moment rather than a dead end.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Fill § 1 Study Setup — anchor to a real method, participants, and evidence location.
2. Capture § 2 Mental-Model Findings — what users believe vs what the AI actually does.
3. Build § 3 the Map — one row per touchpoint, with the trust zone, evidence, and directive.
4. Design § 4 Breakage & Recovery for every breakage moment in the map.
5. Summarize § 5 Worked Example so a reader sees belief turn into directives.

**Quality bar:**
- Every map row cites real evidence (session/participant IDs), not assumption.
- Every over-reliance or breakage row has a concrete design directive, not a description.
- Calibrated-trust rows carry a "preserve" directive so they survive future redesigns.
- Confidence is never inflated in any proposed copy — directives lower confidence where belief outruns reality.

**Common mistakes to avoid:**
- Mapping trust from intuition instead of study evidence.
- Stopping at "users over-trust here" without a directive that changes the design.
- Ignoring calibrated touchpoints — they regress silently if not recorded.
- Designing breakage handling that hides the error instead of acknowledging it.
- Treating the map as a one-off report rather than a living input to the design.
