# Edit Distance Tracker Template — Tool ROI & Rework Measurement

> **Serves V6 skill:** [1-3 AI Reliance & Tool Value](../../ai-skills-for-levelup/sub-skills/1-3-ai-reliance-and-tool-value.md).
>
> **Purpose:** a project-scope tracker for measuring the rework gap — the distance between AI-generated output and the final human-validated artifact. This is the core evidence for tool ROI: how much of the AI's work the team keeps versus rewrites.
>
> **Why measure Edit Distance:** AI outputs that humans heavily edit are a quality and value signal. High Edit Distance means the AI produces low-quality first drafts and the tool delivers little net value; low Edit Distance means the AI produces usable output and the tool pays for itself. Tracked over time, this surfaces prompt regressions, model drift, and feature areas where AI over-promises.
>
> **How to use:** create one tracker per AI feature or per prompt; record Edit Distance per generation; review trends in sprint retros to judge whether a tool earns its place in the workflow.

<img src="../diagrams/tool-value-quadrant.svg" alt="The tool-value quadrant: a grid that sorts each AI tool into keep, draft-only, or drop based on its measured rework cost and time saved." width="100%">

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature / context** | Smart Reply Suggestions |
| **Linked prompt** | PR-PRODUCT-005 v1.3 (prompt file) |
| **Linked SPEC.md** | spec-md-smart-reply.md |
| **Owner** | A. Designer |
| **Last updated** | 2026-05-12 |
| **Sprint** | Sprint 9 |

---

## 2. What Edit Distance measures *(REQUIRED reading for anyone using this tracker)*

**Edit Distance** for AI output is the **percentage of the AI's generated content that the human changed** before using or shipping it. It is the most direct proxy for whether an AI tool saves effort or just relocates it into rework.

| Metric | What it means | Calculation |
|---|---|---|
| **Character-level Edit Distance** | Levenshtein distance between AI output and the final human-edited version, normalized by output length | `levenshtein(ai_text, final_text) / max(len(ai_text), len(final_text))` |
| **Word-level Edit Distance** | The same, but counts word-level edits (more meaningful for natural language) | Use Levenshtein on word lists |
| **Acceptance rate** | Of N suggestions shown, how many were accepted without edit | `suggestions_used_as_is / total_suggestions_shown` |
| **Regeneration rate** | Of N suggestions, how often the user requested a fresh batch | `regeneration_requests / total_compose_starts` |

**Bands for interpretation (rough — adjust per feature):**

| Edit Distance band | Interpretation | Action |
|---|---|---|
| **0% (used as-is)** | The AI got it right | Celebrate; this is the win condition and the strongest ROI evidence |
| **1–15%** | Minor tweaks (typos, name swaps, polish) | Healthy — the AI produces good drafts; the tool earns its keep |
| **16–40%** | Substantive editing (rewording, restructuring) | Acceptable but signals the prompt could improve; net value is partial |
| **41–70%** | Heavy editing (changing intent, adding/removing content) | Warning — the AI produces weak drafts; the prompt needs tuning or the tool may not pay off here |
| **>70%** | Nearly rewritten | The AI output is low-value; the tool costs more than it saves — investigate the prompt OR the model fit OR a missing refusal trigger |

---

## 3. Sprint Tracker *(REQUIRED — fill per sprint)*

### Sprint 9 (2026-05-06 to 2026-05-19)

| Date | Sample size (N) | Mean Edit Distance | Acceptance rate (used as-is) | Regeneration rate | Notable patterns |
|---|---|---|---|---|---|
| 2026-05-06 | 184 | 28% | 18% | 8% | Baseline |
| 2026-05-07 | 201 | 27% | 19% | 9% | — |
| 2026-05-08 | 213 | 31% | 16% | 11% | Spike — investigated; turned out to be one bad-quality cohort of tickets |
| 2026-05-09 | 198 | 26% | 21% | 7% | Recovered |
| 2026-05-12 | 220 | 25% | 23% | 6% | Best day of sprint — possibly a post-prompt-tuning effect |

**Sprint summary:**
- Mean Edit Distance across the sprint: **27%** (acceptable band)
- Acceptance rate: **19%** (room for improvement)
- Regeneration rate: **8%** (healthy)
- Trend vs Sprint 8: Edit Distance ↓ 4pp; acceptance ↑ 3pp — improvement after the PR-PRODUCT-005 v1.3 deployment

---

## 4. Per-Suggestion Detail Log *(Optional — for deep-dive sprints)*

When debugging a quality regression, log individual suggestions.

| Timestamp | Suggestion ID | Confidence band | Used as-is? | Edit Distance % | Edit type | Notes |
|---|---|---|---|---|---|---|
| 2026-05-08 10:14 | S-1842 | High (0.91) | No | 8% | Typo + name change | Healthy |
| 2026-05-08 10:22 | S-1851 | High (0.88) | Yes | 0% | — | Win |
| 2026-05-08 11:03 | S-1869 | Low (0.62) | No | 72% | Rewrote majority — tone wrong | Investigate — tone of voice issue |
| 2026-05-08 11:18 | S-1881 | High (0.85) | No | 22% | Removed promised callback time | The AI invented a callback commitment — false-promise risk |
| 2026-05-08 12:01 | S-1903 | High (0.84) | No | 65% | Customer was elderly — agent wanted simpler language | The prompt may not adapt register enough |

**Investigation outcomes from the log (Sprint 9):**
- 2 instances of "AI invented commitment" (S-1881, S-1922): added a refusal trigger for promise-language; redeployed PR-PRODUCT-005 v1.4 mid-sprint
- 1 register-adaptation issue (S-1903): logged as an enhancement for v1.5

---

## 5. Trend Over Time *(REQUIRED — quarterly view)*

Track sprint means to see the trend lines.

| Sprint | Mean Edit Distance | Acceptance rate | Regeneration rate | Notes |
|---|---|---|---|---|
| Sprint 5 (Mar) | 38% | 11% | 14% | MVP launch; prompt v1.0 |
| Sprint 6 (Mar) | 35% | 13% | 13% | — |
| Sprint 7 (Apr) | 31% | 16% | 11% | Prompt v1.1 (enterprise refusal) |
| Sprint 8 (Apr) | 30% | 17% | 10% | Prompt v1.2 (tone tightening) |
| Sprint 9 (May) | 27% | 19% | 8% | Prompt v1.3 (grounding constraint) |

**Trend interpretation:**
- Edit Distance declines steadily (38% → 27%): healthy; the rework cost per generation is dropping
- Acceptance rate climbs (11% → 19%): users increasingly accept AI output as-is
- Regeneration rate declines (14% → 8%): first-attempt quality is improving
- **Next quality goal:** Edit Distance <22% by the end of Q3 2026

---

## 6. Investigation Triggers *(REQUIRED)*

When to investigate, and when to ignore:

| Signal | Investigate? | Why |
|---|---|---|
| Mean Edit Distance increases >5pp in one sprint | **Yes** | Likely a prompt regression OR model drift OR a new ticket-content distribution |
| Mean Edit Distance increases <5pp | No | Normal variance |
| Acceptance rate drops >5pp in one sprint | **Yes** | Same reasoning as above |
| Regeneration rate spikes (>15%) | **Yes** | Users are visibly dissatisfied — a quality issue |
| Single bad day with N>100 | Maybe | Could be a content cohort issue (e.g. fraud-related tickets cluster); check before assuming a prompt fault |
| Steady gradual decline in quality over 2+ sprints | **Yes** | Model drift OR shifted user content; a major investigation is needed |

---

## 7. Investigation Playbook *(Optional but recommended)*

When an investigation is triggered:

1. **Sample 20 high-Edit-Distance suggestions** from the spike period.
2. **Categorize the edit types** — typo (low effort) vs reword (medium) vs rewrite (high).
3. **Look for patterns:**
   - Tone mismatch?
   - Factual errors / invented commitments?
   - Domain-specific failures (e.g. legal language, financial calculations)?
   - Language / register issues (formality, simplicity)?
4. **Hypothesize the cause:** prompt regression, model version change, new content type, training-data drift.
5. **Run an A/B if uncertain:** keep prompt v(current) on 50% of traffic; deploy v(candidate) on 50%; measure Edit Distance for 1 week.
6. **Update the prompt OR refusal triggers OR model parameters** based on the findings.
7. **Log the investigation in `_changelog.md`** of the prompt library.

---

## 8. Limitations *(REQUIRED)*

Edit Distance is **a signal, not a verdict**.

- **High Edit Distance ≠ bad AI.** Sometimes users edit because their style is unique, not because the AI is wrong. Look at the edit *type*, not just the *amount*.
- **Low Edit Distance ≠ good AI.** Users may accept suggestions under time pressure or over-trust, not for quality. Cross-reference with feedback-widget signals.
- **Sample size matters.** Sprint means need N≥100 to be stable. Daily numbers with N<50 are noisy.
- **Selection bias:** users who dismiss suggestions generate no Edit Distance signal. Track regeneration / dismissal separately.
- **Context bias:** different ticket types (billing vs technical vs complaint) carry different baseline Edit Distance. Segment when comparing.

For an org-wide view, this per-feature tracker feeds upward into systemic quality-metrics infrastructure — automated pipelines, cross-feature dashboards, model-drift monitoring. This template is project-scope; the operations layer owns the systemic version.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Set up the tracker at the start of a sprint where the AI feature is in production.
2. Decide on instrumentation: server-side logging OR manual designer-side weekly sampling.
3. Fill the Sprint Tracker daily or per-sprint.
4. Review at the sprint retro: trends, investigation triggers.
5. Build the quarterly trend view at sprint boundaries.
6. Use the playbook when an investigation trigger fires.

**Quality bar:**
- The tracker holds at least one full sprint of data.
- Means + acceptance rate + regeneration rate are all tracked (not just one metric).
- A trend over ≥3 sprints is visible.
- ≥1 investigation is logged (with an outcome) if a trigger fired.
- The Limitations section sits in the file (Edit Distance is not a verdict).

**Common mistakes to avoid:**
- Tracking Edit Distance without categorizing edit types (loses interpretability).
- Reacting to one bad day instead of trends (noise, not signal).
- Treating Edit Distance as the sole quality measure (cross-reference with feedback widgets, refusal rates, regeneration).
- Setting unrealistic targets (0% is impossible; aim for a steady decline over time).
- Logging without an investigation playbook (numbers without action = a vanity metric).
