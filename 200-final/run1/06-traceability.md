---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
date: 2026-12-12
status: DRAFT. Matches the story IDs in 04-stories-acs.md.
---

# Traceability: story x metric

## Metric register

| ID | Metric | Baseline | Target | Window | Source | Tag |
|---|---|---|---|---|---|---|
| O1 | % of C&C orders cancelled at pickup because of phantom stock (outcome) | 7% all-cause (case input, brief §1). Upper bound: stock-driven share unknown (D-7). | 4% (`ASSUMPTION`, provisional placeholder, `00-feature.md`). Brief pilot proposes about 5% (2 points). Conflict, human sets (SA-3). | 8 weeks, cluster vs control (brief pilot, proposed; `ASSUMPTION`) | OMS cancel reasons (`ASSUMPTION`; not named in inputs) | Baseline `sourced` (all-cause); definition `sourced` (`00-feature.md`); target open |
| C1 | Confidence calibration: share of "likely on the shelf" displays where the item was on the shelf at pickup (quality) | Unknown. No calibration data exists in the inputs. | Not set. Human decides (DM-5). | 8 weeks pilot (`ASSUMPTION`) | Store count snapshot at display time, joined to pickup outcome (D-4, D-5) | `assumption` (proposed by PM agent, for the Eval Card quality gate) |
| M0 | Stock-driven share of C&C cancellations (measurement dependency, not an outcome) | Unknown (brief stop-and-ask b, no sample) | None | None | Meridian operations (D-7) | `unverified` |

**Guardrail missing.** Reserve completion rate (share of shoppers who reserve after seeing the page) would guard US-08. It has no baseline, threshold or source in the inputs, so it is not accepted as a metric. See F-5.

## Matrix

Each built story has one outcome metric (O1). Quality metrics (C1) are listed separately.

| Story | Outcome (one per built story) | Quality | Status |
|---|---|---|---|
| US-01 See the stock state before I reserve | O1 | C1 | Built |
| US-02 See "not sure", no firm "in stock" | O1 | none | Built |
| US-03 See "unlikely" | O1 | C1 | Built |
| US-04 See when the count was last updated | O1 | C1 | Built |
| US-05 See a next-best store | O1 | none | Built |
| US-06 See the state when I switch stores | O1 | none | Built |
| US-07 "not sure" when the feed is unavailable (fallback) | O1 | C1 | Built |
| US-08 Reserve control unchanged in every state | O1 | none | Built |
| P-01 to P-05 | none (parked) | none | Parked, reasons in 04 |

Metric to story check: O1 is linked to US-01 to US-08 (8 stories). C1 is linked to US-01, US-03, US-04, US-07 (4 stories). Neither metric is an orphan.

Dependency to story check: each dependency links to at least one built story or metric.

| Dependency | Linked to |
|---|---|
| D-1 count refresh frequency | US-02, US-04, US-07 (count-age rule) |
| D-2 signal rule ("disagree", "unlikely") | US-02, US-03, US-05 |
| D-3 store-level signals feed | US-01 to US-07 |
| D-4 pickup outcome logging | O1, C1 |
| D-5 golden set | C1 (quality gate) |
| D-6 GDPR basis | NFR logging in all built stories (SA-4) |
| D-7 stock-driven share | O1 baseline |
| D-8 Q1 and Q2 verification | Persona evidence only, no story |

## Flags

- **F-1 Orphans.** None among built stories. Parked stories P-01 to P-05 have no metric by design. If P-01 is promoted, it needs its own metric (cancellation message timing).
- **F-2 O1 baseline is an upper bound.** 7% is all-cause pickup cancellation. The feature defines O1 as phantom-stock cancellation. The stock-driven share is unknown (D-7).
- **F-3 O1 target conflict.** 4% (feature frame, provisional) against about 5% (brief pilot). Human decides (SA-3, DM-2).
- **F-4 C1 has no baseline.** No calibration data exists. C1 cannot show improvement until D-4 and D-5 exist.
- **F-5 Guardrail missing.** Reserve completion has no metric with threshold and source. US-08 therefore has no guardrail yet.
- **F-6 Persona 2 partly served.** Persona 2 waits for a "ready" message and then chases. No built story covers the post-reserve wait. P-01 is parked (DM-6).
- **F-7 Scope conflict.** The brief's top-ranked use case (UC6, proactive exception messages) is not in this feature, and the brief recommends rules-first on P2 before any AI on P1. SA-1, human decides.
- **F-8 Untestable ACs.** Stories with `[needs D-1]` or `[needs D-2]` tags cannot be run until the rules exist (SA-2). US-02, US-03, US-04 and US-07 are affected.
- **F-9 US-05 scope.** Next-best store is written as display only. Whether it belongs in this feature is DM-4.

## What I could not check

- No web search was run. No competitor or commodity claim is used.
- No O1 baseline split (phantom-stock vs other causes) exists in the inputs (D-7).
- C1 and the reserve guardrail have no data in the inputs.
- Q1 and Q2 remain unverified (D-8).
- No owner or date is assigned to any dependency or metric.

<!--
ASSUMPTIONS used in this file (confirm or edit):
- O1 target 4%: provisional placeholder in 00-feature.md, not from the brief.
- 8-week window: brief pilot, proposed, not accepted.
- O1 source OMS cancel reasons: not named in the inputs.
- C1 as a metric: proposed by PM agent for the Eval Card quality gate.
-->
