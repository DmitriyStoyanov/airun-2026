# Edit Distance Tracker Template — AI UX Debt Measurement

> **Purpose:** project-scope tracker for measuring AI UX Debt — the gap between AI-generated output and the final human-validated artifact. Anchors AI Practitioner Optional Tier 2 basic sub-skill 2-7 (AI UX Debt Measurement, basic scope).
>
> **Why measure Edit Distance:** AI outputs that humans heavily edit are a quality signal. High Edit Distance = the AI is producing low-quality first drafts; low Edit Distance = the AI is producing usable output. Tracked over time, this surfaces prompt regressions, model drift, and feature areas where AI is over-promising.
>
> **How to use:** create one tracker per AI feature or per prompt; record Edit Distance per generation; review trends in sprint retros. Project-scope basic; org-wide infrastructure is Tier 2 DesignOps.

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

**Edit Distance** for AI output = the **percentage of the AI's generated content that the human changed** before using or shipping it.

| Metric | What it means | Calculation |
|---|---|---|
| **Character-level Edit Distance** | Levenshtein distance between AI output and final human-edited version, normalized by output length | `levenshtein(ai_text, final_text) / max(len(ai_text), len(final_text))` |
| **Word-level Edit Distance** | Same, but counts word-level edits (more meaningful for natural language) | Use Levenshtein on word lists |
| **Acceptance rate** | Of N suggestions shown, how many were accepted without edit | `suggestions_used_as_is / total_suggestions_shown` |
| **Regeneration rate** | Of N suggestions, how often the user requested a fresh batch | `regeneration_requests / total_compose_starts` |

**Bands for interpretation (rough — adjust per feature):**

| Edit Distance band | Interpretation | Action |
|---|---|---|
| **0% (used as-is)** | AI got it right | Celebrate; this is the win condition |
| **1–15%** | Minor tweaks (typos, name swaps, polish) | Healthy — AI is producing good drafts |
| **16–40%** | Substantive editing (rewording, restructuring) | Acceptable but signals prompt could improve |
| **41–70%** | Heavy editing (changing intent, adding/removing content) | Warning — AI is producing weak drafts; prompt tuning needed |
| **>70%** | Nearly rewritten | AI output is low-value; investigate prompt OR model fit OR refusal trigger missing |

---

## 3. Sprint Tracker *(REQUIRED — fill per sprint)*

### Sprint 9 (2026-05-06 to 2026-05-19)

| Date | Sample size (N) | Mean Edit Distance | Acceptance rate (used as-is) | Regeneration rate | Notable patterns |
|---|---|---|---|---|---|
| 2026-05-06 | 184 | 28% | 18% | 8% | Baseline |
| 2026-05-07 | 201 | 27% | 19% | 9% | — |
| 2026-05-08 | 213 | 31% | 16% | 11% | Spike — investigated; turned out to be one bad-quality cohort of tickets |
| 2026-05-09 | 198 | 26% | 21% | 7% | Recovered |
| 2026-05-12 | 220 | 25% | 23% | 6% | Best day of sprint — possibly post-prompt-tuning effect |

**Sprint summary:**
- Mean Edit Distance across sprint: **27%** (acceptable band)
- Acceptance rate: **19%** (room for improvement)
- Regeneration rate: **8%** (healthy)
- Trend vs Sprint 8: Edit Distance ↓ 4pp; acceptance ↑ 3pp — improvement after PR-PRODUCT-005 v1.3 deployment

---

## 4. Per-Suggestion Detail Log *(Optional — for deep-dive sprints)*

When debugging a quality regression, log individual suggestions.

| Timestamp | Suggestion ID | Confidence band | Used as-is? | Edit Distance % | Edit type | Notes |
|---|---|---|---|---|---|---|
| 2026-05-08 10:14 | S-1842 | High (0.91) | No | 8% | Typo + name change | Healthy |
| 2026-05-08 10:22 | S-1851 | High (0.88) | Yes | 0% | — | Win |
| 2026-05-08 11:03 | S-1869 | Low (0.62) | No | 72% | Rewrote majority — tone wrong | Investigate — tone of voice issue |
| 2026-05-08 11:18 | S-1881 | High (0.85) | No | 22% | Removed promised callback time | AI invented a callback commitment — false promise risk |
| 2026-05-08 12:01 | S-1903 | High (0.84) | No | 65% | Customer was elderly — agent wanted simpler language | Prompt may not be adapting register enough |

**Investigation outcomes from log (Sprint 9):**
- 2 instances of "AI invented commitment" (S-1881, S-1922): added refusal trigger for promise-language; redeployed PR-PRODUCT-005 v1.4 mid-sprint
- 1 register-adaptation issue (S-1903): logged as enhancement for v1.5

---

## 5. Trend Over Time *(REQUIRED — quarterly view)*

Track sprint means to see trend lines.

| Sprint | Mean Edit Distance | Acceptance rate | Regeneration rate | Notes |
|---|---|---|---|---|
| Sprint 5 (Mar) | 38% | 11% | 14% | MVP launch; prompt v1.0 |
| Sprint 6 (Mar) | 35% | 13% | 13% | — |
| Sprint 7 (Apr) | 31% | 16% | 11% | Prompt v1.1 (enterprise refusal) |
| Sprint 8 (Apr) | 30% | 17% | 10% | Prompt v1.2 (tone tightening) |
| Sprint 9 (May) | 27% | 19% | 8% | Prompt v1.3 (grounding constraint) |

**Trend interpretation:**
- Edit Distance declining steadily (38% → 27%): healthy
- Acceptance rate climbing (11% → 19%): users are increasingly accepting AI output as-is
- Regeneration rate declining (14% → 8%): first-attempt quality is improving
- **Next quality goal:** Edit Distance <22% by end of Q3 2026

---

## 6. Investigation Triggers *(REQUIRED)*

When to investigate vs when to ignore:

| Signal | Investigate? | Why |
|---|---|---|
| Mean Edit Distance increases >5pp in one sprint | **Yes** | Likely prompt regression OR model drift OR new ticket-content distribution |
| Mean Edit Distance increases <5pp | No | Normal variance |
| Acceptance rate drops >5pp in one sprint | **Yes** | Same reasoning as above |
| Regeneration rate spikes (>15%) | **Yes** | Users are visibly dissatisfied — quality issue |
| Single bad day with N>100 | Maybe | Could be a content cohort issue (e.g. fraud-related tickets cluster); check before assuming prompt fault |
| Steady gradual decline in quality over 2+ sprints | **Yes** | Model drift OR shifted user content; major investigation needed |

---

## 7. Investigation Playbook *(Optional but recommended)*

When investigation is triggered:

1. **Sample 20 high-Edit-Distance suggestions** from the spike period
2. **Categorize the edit types** — typo (low effort) vs reword (medium) vs rewrite (high)
3. **Look for patterns:**
   - Tone mismatch?
   - Factual errors / invented commitments?
   - Domain-specific failures (e.g. legal language, financial calculations)?
   - Language / register issues (formality, simplicity)?
4. **Hypothesize cause:** prompt regression, model version change, new content type, training-data drift
5. **Run an A/B if uncertain:** keep prompt v(current) on 50% of traffic; deploy v(candidate) on 50%; measure Edit Distance for 1 week
6. **Update prompt OR refusal triggers OR model parameters** based on findings
7. **Log the investigation in `_changelog.md`** of the prompt library

---

## 8. Limitations *(REQUIRED)*

Edit Distance is **a signal, not a verdict**.

- **High Edit Distance ≠ bad AI.** Sometimes users edit because their style is unique, not because AI is wrong. Look at edit *type*, not just *amount*.
- **Low Edit Distance ≠ good AI.** Users may accept suggestions due to time pressure or over-trust, not quality. Cross-reference with feedback widget signals.
- **Sample size matters.** Sprint means need N≥100 to be stable. Daily numbers with N<50 are noisy.
- **Selection bias:** users who dismiss suggestions don't generate Edit Distance signal. Track regeneration / dismissal separately.
- **Context bias:** different ticket types (billing vs technical vs complaint) have different baseline Edit Distance. Segment when comparing.

**Tier 2 DesignOps depth** moves beyond per-feature tracking into **org-wide quality metrics infrastructure** — automated pipelines, cross-feature dashboards, model-drift monitoring. This template is project-scope; DesignOps owns the systemic version.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Set up the tracker at the start of a sprint where the AI feature is in production
2. Decide on instrumentation: server-side logging OR manual designer-side weekly sampling
3. Fill the Sprint Tracker daily or per-sprint
4. Review at sprint retro: trends, investigation triggers
5. Build the quarterly trend view at sprint boundaries
6. Use the playbook when an investigation trigger fires

**Quality bar for Practitioner-level Edit Distance tracker** (anchor: [`ai-artifact-quality-rubric.md`](../04_Playbooks/requirements-to-ai-artifacts.md)):
- Tracker has at least one full sprint of data
- Means + acceptance rate + regeneration rate all tracked (not just one metric)
- Trend over ≥3 sprints visible
- ≥1 investigation logged (with outcome) if a trigger fired
- Limitations section is in the file (Edit Distance is not a verdict)

**Common mistakes to avoid:**
- Tracking Edit Distance without categorizing edit types (loses interpretability)
- Reacting to one bad day instead of trends (noise, not signal)
- Treating Edit Distance as the sole quality measure (cross-reference with feedback widgets, refusal rates, regeneration)
- Setting unrealistic targets (0% is impossible; aim for steady decline over time)
- Logging without investigation playbook (numbers without action = vanity metric)
