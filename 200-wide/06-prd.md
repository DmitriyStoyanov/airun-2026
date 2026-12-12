---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.7
consumes_from: 01-vision.md, 04-stories-acs.md, 05-backlog.csv
date: 2026-12-12
status: DRAFT (write mode). Numbers are placeholders carried over from 2.W.1–2.W.6, not Meridian data.
---

# AI availability assistant (Meridian product page)

## Description
- **Problem:** about 7% of click-&-collect orders are cancelled at pickup because the item is not on the shelf; the shopper learns it after the trip. (Baseline from the brief.)
- **Target user:** click-&-collect shoppers who reserve online to avoid a wasted trip.
- **The one behaviour:** for the chosen store, the product page shows *likely* / *not sure* / *unlikely* on the shelf, with a one-line reason, and offers the nearest likely store when the state is not good.
- **Success metric (M1):** "item not found" cancellations at pickup, 7% → **≤4%** (ASSUMPTION), pilot stores vs matched holdout, baseline = 3 months before launch, reported per country cluster.

## User stories (build now; full text and Gherkin in `04-stories-acs.md`)
- **S1** state + reason before reserve · **S2** nearest likely store · **S3** honest "not confirmed" fallback · **S4** risk note at the reserve button
- **S5** pilot/holdout assignment · **S6** guardrail report per country cluster

## Acceptance criteria
- **S1–S4:** Gherkin with error paths and NFRs (text not colour alone, localisation, kill switch) in `04-stories-acs.md` §2.
- **AI behaviour (Eval Card):** "likely" if score ≥ 0.85, "not sure" if 0.50–0.85, "unlikely" below; no sync in 24 h → "not confirmed"; latency ≤ 300 ms p95 added; fallback never says "likely" (`04-stories-acs.md` §3). All values are placeholders.

## Eval criteria
- **Gate before launch:** of items rated "likely", ≥ 90% found at pickup on the golden set (S10, QA); "unlikely" miss rate reported.
- **Monitor in pilot (limits to be set with the owner):** share of views showing "not sure"; fallback rate; reservations per page view (must not drop beyond an agreed %); share of cancels tagged "item not found".
- **Rollback:** "likely" precision below the gate in the pilot, or kill switch.

## Scope boundary
- **In:** three states, nearest-likely-store offer, fallback, note at reserve, pilot/holdout, guardrail report.
- **Out:** reservation/payment flow, home delivery, store-associate tools, fixing SAP/shelf records, S7 early cancellation notice (separate feature).
- **Launch prerequisites, not stories:** S9 sync owner + freshness SLA, S8 "item not found" reason, S10 golden set. Order: S9, S8, S5, S10, then S1/S3/S2/S4, S6 with the pilot (`05-backlog.csv`).

## Decision Memory
- **Decision:** keep the order-and-wait "early cancellation notice" (S7) out of this release. **Date:** 2026-12-12. **Owner:** TBD (ASSUMPTION: product owner of the feature).
- **Why:** S7 touches the reservation flow, which the feature frame excludes, and scores lowest-confidence in RICE (10% confidence, 5 person-months). Adding it would stretch one release across two flows and blur the M1 attribution.
- **Rejected alternative:** include S7 now. It serves persona 2 (order-and-wait), the group the pickup metric covers least, and would widen the audience. We give that up for a clean pilot on the drive-over shopper.
- **Re-open if:** the pilot shows order-and-wait cancellations are a large share of M1, or the owner widens scope to the reservation flow.

## Open questions (owner)
1. Real Reach/Effort data and the 4% target: business owner, TBD.
2. Owners and dates for S8, S9, S10: TBD (S9 blocks S1–S4).
3. Guardrail limits for "not sure" share and reservation drop: TBD with owner.
4. Does an "item not found" cancel reason exist in Meridian order data? Unverified.
5. "Nearest" measured from the chosen store, not device location: confirm with privacy.

<!--
ASSUMPTIONS (confirm or edit):
- Decision Memory subject (S7 out) is my pick of "the biggest scope call"; alternatives were "nearest-store offer in scope" (added in 01-vision.md v1) or "S9 first in decision order". Swap if you disagree.
- Decision owner is not named in any earlier artefact; left TBD on purpose.
- All thresholds are the placeholders from 04-stories-acs.md.
- Sources: modules/200-pm-ba/200-wide-katas.md K 2.W.7; 200-materials-links.md (PRD skeleton, Decision Memory fields); modules/100-consulting-sme/decision-NNN-template.md; 200-wide/00–05.
-->
