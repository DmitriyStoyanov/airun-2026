---
case: Meridian Retail Group — Click & Collect
kata: K 6.W.2 — Expand five seed test cases into a risk-driven suite
consumes: 600-wide/00-test-plan.md
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; review and edit)
---

# Test cases — Click & Collect

## In scope (from `00-test-plan.md` §1)
1. Web cart and reservation step (stock reserved at order time, 48h window)
2. Identity stitch (web account ↔ in-store loyalty account)
3. SAP-sourced inventory check at pickup confirmation
4. Cross-region loyalty-points credit after pickup
5. POS pickup confirmation (QR scan)

Risks: **R1** phantom-stock cancellation · **R2** identity collision · **R3** PSD2 SCA failure (`00-test-plan.md` §3).
Priority: 1 = blocks the Italy pilot ship · 4 = nice to have.

## Seeds (one sentence each)
- **A.** Italian customer reserves one item online and picks it up in a Milano store.
- **B.** Italian customer reserves online and picks up in a German store.
- **C.** Customer signs up on the web, then picks up in store for the first time.
- **D.** Customer collects part of a multi-item order and expects loyalty points.
- **E.** SAP stock is checked at the moment of pickup confirmation.

## Suite (20 cases, 9 negatives)

| # | Seed | Title and concrete input → expected behaviour | Type | Category | Pri | Item | Risk |
|---|------|------|------|----------|-----|------|------|
| 01 | A | Italian customer, Postepay, one kettle, Milano store. Reservation confirmed, stock held, QR shown in the app. | happy | smoke | 1 | 1 | R1 |
| 02 | A | Same order picked up at 47h59 of the 48h window. POS scan accepted, customer leaves with the item. | edge | edge | 2 | 1, 5 | R1 |
| 03 | A | EU card, SCA challenge failed at reservation payment. No reservation created, no stock held, customer sees a retry path. | negative | critical-path | 1 | 1 | R3 |
| 04 | B | Italian customer, Postepay, Berlin store. Pickup completes; points credited to the customer's home (Italian) loyalty account. | happy | critical-path | 1 | 4, 5 | R2 |
| 05 | B | Swedish customer, Klarna split-pay, Danish store. Reservation and pickup complete; points credited once. | edge | edge | 2 | 1, 4 | — |
| 06 | B | Customer tries to pick up in a country where Click & Collect is not live yet. Pickup refused with a clear message; reservation unchanged. | negative | regression | 3 | 5 | — |
| 07 | C | New web account, same email as an existing in-store loyalty member. First pickup merges into one customer record, existing points kept. | happy | critical-path | 1 | 2 | R2 |
| 08 | C | Web sign-up "Müller" vs in-store record "Mueller" (same phone). Stitched or flagged for review; never silently duplicated. | edge | edge | 2 | 2 | R2 |
| 09 | C | Loyalty number resolves to two merged accounts with conflicting tiers. No auto-merge; cashier sees no data of the second person; case routed to manual resolution. | negative | critical-path | 1 | 2 | R2 |
| 10 | D | Two-item order, both collected. Points for the full basket appear in the app within 30 s. | happy | critical-path | 1 | 4 | — |
| 11 | D | Two-item order, one item collected, one not. Points credited for the collected item only. | edge | edge | 2 | 4 | — |
| 12 | D | The same pickup QR scanned a second time. No second credit; POS shows "already collected". | negative | regression | 1 | 4, 5 | — |
| 13 | E | Item in stock, SAP data under 30 s old at confirmation. Pickup confirmed and stock decremented. | happy | critical-path | 1 | 3 | R1 |
| 14 | E | Three-item order, one item shows zero at pickup. Customer is told before leaving which item is missing and what happens to it; the other two are handed over. | edge | edge | 1 | 3 | R1 |
| 15 | E | Stock shows zero between reservation and pickup. Confirmation blocked, staff see the reason at the POS, customer gets an alternative or a refund path, reservation released. | negative | critical-path | 1 | 3 | R1 |
| 16 | E | SAP times out at pickup confirmation. No silent "confirmed"; defined fallback (retry, then staff escalation); no unrecorded stock movement. | negative | critical-path | 1 | 3 | R1 |
| 17 | A | Pickup with a government ID that differs from the reservation name. POS refuses handover; order stays open. | negative | regression | 2 | 5 | R2 |
| 18 | A | Pickup at 48h01. Reservation expired; stock was released; customer sees the expiry reason. | negative | regression | 2 | 1, 5 | R1 |
| 19 | A | Klarna split-pay cancelled by the customer mid-reservation. No stock held, no orphan order. | negative | regression | 2 | 1 | — |
| 20 | A | Customer's phone screen cracked, QR unreadable. Staff find the order by order number without retyping an email (current pain point). | edge | edge | 2 | 5 | — |

## Checks against the kata
- **Negatives:** 9 of 20 (03, 06, 09, 12, 15, 16, 17, 18, 19) — kata minimum is 5.
- **Coverage:** every in-scope item 1–5 is the primary target of at least 2 cases; R1 has 7, R2 has 5, R3 has 1.
- **User-visible outcome:** 18 of 20 rows end in what the customer or cashier sees or leaves with, not in a response shape (01–12, 14–15, 17–20 name an outcome; 13 and 16 are system-state checks).
- **Weakest area:** R3 (PSD2 SCA) has one case only (03); SCA on the pickup-confirmation step is not covered. Add a case if you want parity with the risk order.

## Assumptions to confirm (mine, not facts from Meridian)
- **A1.** The expansion was drafted by the tutor directly, not by a separate AI-chat run with a batched prompt as steps 3–4 describe; dedup and re-tag were done in the same pass. Review the tags yourself.
- **A2.** Seeds follow the examples in the kata (`modules/600-qa/600-wide-katas.md`, K 6.W.2 steps 2–4). The 47h59 / 48h01 boundary, the 30 s points window and the "<30 s stale" SAP freshness figure are the kata's sample numbers, not Meridian agreements.
- **A3.** Expected behaviour for 14, 15, 16 (what happens to a missing item, refund versus alternative, SAP-timeout fallback) is my reading; the brief does not say. Owner: David Park (Retail Ops) to decide.
- **A4.** Case 06 assumes at least one Meridian country where Click & Collect is not live; Case A does not list them. Case 05 assumes Klarna is available in the Danish store (the Case A brief only says Nordics).
- **A5.** Case 08 assumes the stitch matches on phone or email; the matching rule is not in the brief.
- **A6.** Priorities follow the risk order in `00-test-plan.md` (R1 > R2 > R3); that ranking is itself my assumption (A4 there).
- **A7.** Case 04 expects points to go to the home-region account; the cross-region crediting rule is not specified.

## Next
K 6.W.3 consumes this file: the input fields each case needs (`customer_id`, `order_id`, `store_id`, `payment_method`, `loyalty_number`) feed the test-data kata.
