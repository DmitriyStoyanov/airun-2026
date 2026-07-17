# AI Research Synthesis Traceability Template

> **Serves V6 skill:** [2-1 AI Research Synthesis](../../ai-skills-for-levelup/sub-skills/2-1-ai-research-synthesis.md).
>
> **Purpose:** produce a research synthesis whose every theme traces back to real evidence. AI may help cluster raw data, but each surviving theme must point to real quotes, participants, or source IDs — and anything the AI proposed without real backing is logged and cut.
>
> **Format:** a single synthesis document covering source/owner metadata, the AI-assisted clustering step, the human verification step, a theme-to-evidence table, and a removed-pattern log.
>
> **How to use:** create one document per research synthesis (per study or per question set). Run AI clustering to draft candidate themes, then verify each one against the raw data before it earns a place in the table. Treat any theme without traceable evidence as unproven until it is cut or re-grounded.

<img src="../diagrams/research-synthesis-traceability.svg" alt="The research synthesis traceability artifact: how each theme traces back to named participants and timestamped quotes, so themes with no real evidence get dropped." width="100%">

---

## 1. Source & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Synthesis title** | Onboarding Flow — Interview Synthesis |
| **Synthesis ID** | SYN-07 |
| **Owner** | A. Designer |
| **Research question** | Why do new users abandon onboarding before first value? |
| **Data set** | 24 user interviews (45–60 min each), May 2026 |
| **Raw data location** | Dovetail project "Onboarding 2026" — transcripts INT-01 … INT-24 |
| **Participants** | 24 (new users, 0–14 days since sign-up) |
| **AI tool used** | DIAL (clustering draft) · Dovetail (tagging + quote retrieval) |
| **Last updated** | 2026-06-20 |
| **Version** | 1.2 |

---

## 2. AI-Assisted Clustering Step *(REQUIRED)*

Describe how AI drafted candidate themes from the raw data. AI clusters; it does not conclude.

| Field | Value |
|---|---|
| **Input** | 24 anonymized transcripts, exported from Dovetail |
| **Tool** | DIAL |
| **Prompt intent** | "Group recurring pain points across these interviews; return candidate clusters with the segments they came from." |
| **Output** | 11 candidate clusters proposed by the model |
| **Designer review of output** | Each cluster read against its cited segments; clusters with weak or invented backing flagged for the removal log |

**Why a clustering step, not a conclusion step:** AI reliably surfaces surface-level recurrence across text. It does not reliably judge which recurrence is meaningful, nor confirm that a quoted segment actually says what the cluster claims. The verification step (§ 3) handles both.

---

## 3. Human Verification Step *(REQUIRED)*

For every candidate cluster, confirm it against the real data before it becomes a theme.

| Check | What the designer does |
|---|---|
| **Quote check** | Opens each cited segment in Dovetail; confirms the quote exists and is not paraphrased into a different meaning |
| **Spread check** | Counts how many distinct participants support the theme — not how many times one person repeated it |
| **Context check** | Confirms the quote means what the cluster claims once the surrounding conversation is read |
| **Merge / split** | Combines clusters that are the same theme; splits clusters that bundle two distinct ideas |
| **Confidence rating** | Assigns High / Medium / Low based on source count and evidence clarity |

A candidate cluster becomes a theme **only after it passes the quote check and the spread check.** Anything that fails goes to § 5.

---

## 4. Theme → Evidence Table *(REQUIRED — the core artifact)*

Every theme traces to real evidence. No row may exist without supporting quote/ID references.

| Theme | Supporting real quotes / IDs | # sources | Confidence |
|---|---|:---:|:---:|
| **Users abandon at the connect-account step** | INT-02 ("I closed it when it asked for my bank login"), INT-05, INT-09, INT-14, INT-21 | 5 | High |
| **First screen never explains the payoff** | INT-01 ("I didn't know what I'd get out of it"), INT-07, INT-11, INT-16, INT-19, INT-23 | 6 | High |
| **Progress is invisible — users can't tell how far in they are** | INT-04, INT-08 ("Is this almost done?"), INT-18 | 3 | Medium |
| **Tutorial copy feels like it's for an expert, not a beginner** | INT-12 ("half these words I had to guess"), INT-22 | 2 | Low |

**Reading the table:** confidence is a function of source count plus evidence clarity. A 2-source theme stays here as Low confidence — visible, but flagged as not yet decision-grade. It is a candidate for a follow-up study, not a launch decision.

---

## 5. Hallucinated / Unsupported Pattern Removal Log *(REQUIRED)*

Record what AI proposed that had no real backing, and why it was cut. This log is what makes the synthesis trustworthy — it shows the AI output was challenged, not accepted.

| AI-proposed pattern | Why it had no real backing | Action |
|---|---|---|
| "Users want a gamified onboarding with points and badges" | No participant mentioned gamification, points, or badges; the model appears to have generalized from common onboarding patterns, not from this data | Removed |
| "Older users struggle more than younger users" | Age was not collected and not discussed; the claim traces to no segment | Removed |
| "Users distrust the brand" | One cited quote (INT-13) was about a different product the participant used previously, not this one — the model misattributed it | Removed |
| "Mobile users abandon more than desktop users" | Plausible but unverifiable: the device was not consistently captured across interviews | Held — flagged for a dedicated quantitative check, not asserted as a theme |

**Why log removals at all:** a synthesis that only shows surviving themes hides the judgment that produced it. The removal log is the audit trail — it proves unsupported AI output was caught and cut, and it protects the next designer from re-introducing the same false pattern.

---

## 6. Worked Example — 24 Onboarding Interviews *(illustrative)*

The tables above are populated from a real-shaped example: 24 interviews on why new users abandon onboarding before first value.

- DIAL proposed 11 candidate clusters from the 24 transcripts.
- Verification (§ 3) confirmed 4 as evidence-backed themes (§ 4), merged 3 duplicates into existing themes, and split 1 cluster into two.
- 4 proposed patterns had no traceable backing and were logged and removed (§ 5); 1 was held for a separate quantitative check.
- Result: a synthesis where every reported theme points to named interview IDs, and every cut is explained.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Fill § 1 Source & Owner — anchor the synthesis to a real data set and location.
2. Run § 2 AI-Assisted Clustering — get candidate clusters; do not treat them as findings.
3. Run § 3 Human Verification — quote check + spread check on every cluster.
4. Build § 4 Theme → Evidence Table — only verified themes, each with IDs and a confidence rating.
5. Fill § 5 Removal Log — record every AI-proposed pattern that failed verification, with the reason.
6. Write the § 6 Worked Example summary so a reader sees how raw data became themes.

**Quality bar:**
- Every theme in § 4 cites at least one real quote/ID; no row exists without traceable evidence.
- The confidence rating reflects distinct source count, not repetition by one participant.
- The removal log (§ 5) is non-empty — if AI proposed nothing that was cut, say why explicitly (rare).
- Tool names are real and EPAM-approved (DIAL · Dovetail); the AI step is described as clustering, not concluding.

**Common mistakes to avoid:**
- Presenting AI clusters as findings without the verification step.
- Counting one talkative participant's repetition as multiple sources.
- Dropping low-confidence themes silently instead of flagging them.
- Leaving the removal log empty — it is the proof the synthesis was audited.
- Letting a quote stand without confirming it means what the theme claims.
