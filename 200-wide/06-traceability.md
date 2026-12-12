---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.7
consumes_from: 06-prd.md, 01-vision.md, 04-stories-acs.md
date: 2026-12-12
status: DRAFT (write mode). Metric limits are placeholders.
---

# Traceability matrix — story → outcome metric

## Metrics (from `01-vision.md` v1 and `04-stories-acs.md` §3)

| ID | Metric | Type |
|---|---|---|
| M1 | "Item not found" cancellations at pickup, 7% → ≤4%, pilot vs holdout | Outcome (primary) |
| M2 | Share of page views showing "not sure" (limit TBD) | Guardrail |
| M3 | Reservations per page view (no drop beyond agreed %) | Guardrail |
| M4 | Precision of "likely" ≥ 90% on the golden set | Quality gate |
| M5 | Share of cancels tagged "item not found" by associates | Data quality |

## Matrix

**moves** = the story pushes the metric. **guards** = the story keeps the metric from getting worse or measures it. **enables** = the metric cannot be read or reached without it. **risk** = the story may hurt the metric, so it is watched.

| Story | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| S1 state + reason before reserve | moves | risk (fires too often) | risk (may deter reserving) | guards (gate applies here) | |
| S2 nearest likely store | moves | | guards (switch, not abandon) | | |
| S3 "not confirmed" fallback | guards (no false "likely") | | | guards (unassessed never "likely") | |
| S4 risk note at reserve | moves | | risk (may deter reserving) | | |
| S5 pilot / holdout | enables (attribution) | | | | |
| S6 guardrail report | | guards (measures) | guards (measures) | | |
| S8 associates tag "item not found" | enables (numerator) | | | | moves |
| S9 sync owner, timestamp, freshness SLA | enables (data behind S1–S4) | | | enables | |

## Flags

- **Story with no metric:** none among the eight rows.
  - **S7** (early cancellation notice) has no metric in this set. It is parked, so it correctly has no row. If promoted, it needs its own metric (order-and-wait cancellations).
  - **S10** (golden set) is a QA prerequisite and sits under M4. It has no row because it is a task, not a shopper story.
- **Metric with no story:** none. M3 is covered only by guarding stories (S2, S6) and by risks (S1, S4). No story *raises* it, which is fine for a guardrail.
- **Weakest links:** M1 depends on S5, S8 and S9, none of which has a named owner. The primary metric is the one most exposed to unowned dependencies.
- **Multiple stories, one metric:** S1, S2, S4 all move M1, and they share the same data accuracy (S9). Confirming S9 raises confidence in all three.

<!--
ASSUMPTIONS (confirm or edit):
- Eight rows (S1–S6, S8, S9) to stay inside the kata's 5–8; S10 is folded under M4, S7 is flagged.
- The moves/guards/enables/risk labels are my judgement, not measured.
- M2–M5 limits are placeholders; M5 is my split of the vision's data-quality guardrail into its own column.
- Sources: modules/200-pm-ba/200-wide-katas.md K 2.W.7; modules/000-glossary.md (traceability matrix); 200-wide/01, 04, 05.
-->
