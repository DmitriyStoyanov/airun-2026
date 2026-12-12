---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.8
consumes_from: 06-prd.md, 06-traceability.md
date: 2026-12-12
status: DRAFT (write mode). Dates, owners and numbers are placeholders, not Meridian data. Nothing has shipped; this is the pack as it would read for a pilot release.
---

# Release pack — AI availability assistant (pilot)

## 1. Release-scope confirmation

| | Line | Story |
|---|---|---|
| **In** | Product page shows *likely* / *not sure* / *unlikely* with a one-line reason for the chosen store | S1 |
| **In** | Offer of the nearest store where the item is likely on the shelf | S2 |
| **In** | Honest "not confirmed" state when stock data is older than 24 h; never shown as "likely" | S3 |
| **In** | Risk note next to the reserve button when state is not "likely" | S4 |
| **In (internal, not customer-visible)** | Pilot vs holdout store assignment | S5 |
| **In (internal, not customer-visible)** | Guardrail report per country cluster | S6 |
| **Out** | Reservation / payment flow, home delivery, store-associate tools, fixing SAP/shelf records | PRD §Scope boundary |
| **Deferred** | Early cancellation notice for order-and-wait (separate feature, no metric yet) | S7 |
| **Launch prerequisites (tasks, not stories)** | Stock sync owner + freshness SLA; "item not found" cancel reason; golden set for the ≥ 90% precision gate | S9, S8, S10 |

Release = pilot stores only, with a matched holdout. Not a full roll-out.

## 2. Open risks

| # | Risk | Owner | Mitigation |
|---|---|---|---|
| 1 | Stock data has no named sync owner or freshness SLA, so "likely" can be wrong on stale data (blocks S1–S4) | TBD (ASSUMPTION: Retail Ops lead) | Do not start the pilot until S9 is signed off; S3 fallback covers gaps older than 24 h |
| 2 | "Likely" precision on the golden set is below 90% | TBD (ASSUMPTION: QA lead) | Launch gate: no pilot start below 90%; kill switch and rollback if it drops in the pilot |
| 3 | The state label deters reservations (reservations per page view fall) | TBD (ASSUMPTION: feature product owner) | Guardrail M3 in the S6 report; agree the allowed drop with the owner before launch; kill switch |

## 3. Stakeholder notifications

### 3.1 Delivery leads

> **Subject: Availability assistant — pilot release, scope and risks**
>
> **Scope.** Pilot in [N] stores with a matched holdout. Product page shows three availability states with a reason (S1), nearest likely store (S2), "not confirmed" fallback (S3), risk note at reserve (S4). Pilot assignment (S5) and a guardrail report (S6) are internal. Reservation flow is untouched. Early cancellation notice (S7) is not in this release.
>
> **Before start we need:** a named stock-sync owner and freshness SLA (S9), the "item not found" cancel reason in order data (S8), and a golden set with ≥ 90% precision for "likely" (S10). None of the three has an owner yet.
>
> **Risks.** Stale stock data; "likely" precision below the gate; fewer reservations. Owners and mitigations in the pack, §2.
>
> **Timeline.** Pilot start: [date TBD], once the three prerequisites are done. Review of results: [TBD weeks after start].

### 3.2 Business / external stakeholders

> **Subject: Fewer wasted trips to collect an order — pilot starting**
>
> We are testing a new availability message on product pages. Before reserving, a shopper will see whether the item is likely to be on the shelf at their store, and if it is not, which nearby store is more likely to have it. Where we do not have fresh information, we say so instead of guessing.
>
> The test runs in a small group of stores, compared with similar stores without the message. We will report whether collection cancellations for "item not found" fall, and whether shoppers still reserve as often.
>
> Pilot start: [date TBD]. We will share results after the pilot.

## 4. What's New (release note)

- **See availability before you reserve.** The product page shows whether an item is likely, not sure, or unlikely to be on the shelf at your store, with a short reason. *(S1)*
- **A closer option when your store is unlikely.** We suggest the nearest store where the item is likely to be available. *(S2)*
- **Honest when we do not know.** If our stock information is not recent enough, the page says "not confirmed" instead of promising stock. *(S3)*
- **A heads-up at the reserve button.** When availability is not "likely", a short note tells you before you commit. *(S4)*

### Check against `06-traceability.md`

| Bullet | Story | Row in matrix | Result |
|---|---|---|---|
| 1 | S1 | yes (moves M1) | keep |
| 2 | S2 | yes (moves M1) | keep |
| 3 | S3 | yes (guards M1, M4) | keep |
| 4 | S4 | yes (moves M1) | keep |

**Cut from the draft (no shipped story behind them):**
- "Reserve and hold the item for you" — reserve-and-hold is not a story in this PRD; reservation flow is out of scope.
- "Cancellations at pickup down to 4%" — M1 target is a placeholder and unmeasured; no result claim before the pilot reads out.
- "Early notice if your order will be cancelled" — S7, deferred.
- "Works in every store" — release is pilot stores only.

## 5. Spec section to update after release

Update `06-prd.md` → **Description (success metric M1)** and **Acceptance criteria / Eval Card thresholds** with the pilot results and the final values that replace the placeholders (0.85 / 0.50, 24 h, 300 ms, 90%).

<!--
ASSUMPTIONS (confirm or edit):
- "Shipped" = pilot release of S1–S4 (customer-facing) plus S5/S6 (internal). Nothing is actually shipped; the pack is written as the readiness version.
- S5/S6 listed in scope but excluded from the release note: customer cannot see them.
- Risk owners are my guesses by role; the real owners for S8/S9/S10 are still TBD (PRD §Open questions 2).
- Pilot size [N], dates and review window are not known; left as brackets, not invented.
- The four cut bullets are examples of overselling I guarded against; replace with what your team actually drafted if different.
- Sources: modules/200-pm-ba/200-wide-katas.md K 2.W.8; 200-wide/06-prd.md, 06-traceability.md.
-->
