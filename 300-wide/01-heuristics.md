# K 3.W.2 — Heuristic review (Nielsen's 10) of click-&-collect today

Case A — Meridian Retail Group. Feature: AI availability assistant on the product page.
Consumes: `01-journey-map.md` (steps 2-3, the cause of the step-5 drop-off).
Source: `modules/300-design/300-wide-katas.md`, K 3.W.2, steps 5-6; theory `300-wide-theory.md`, Block 3 (rule: name the heuristic and quote the screen element).
Status: draft, write mode. Reviewed screen: **Argos UK**, not Meridian (see Assumptions).

## How it was run

- Screens: product page, "Adding to trolley" dialog, trolley page. Captured as accessibility-tree text with Playwright on 2026-12-12 (no screenshots, so layout, colour and visual weight were not judged).
- Reviewer: a **fresh Haiku session** that saw only the quoted screen elements and the ten heuristics, not my map or my conclusions. This is the kata's "fresh AI session" step.
- Then I audited every finding against the captured text. The reviewer gave 8 findings; **5 kept, 3 discarded**.

## Kept findings

| # | Heuristic | Quoted screen element | Finding | Present / absent | Confidence | Severity (1-4) |
|---|---|---|---|---|---|---|
| H1 | 1. Visibility of system status | "Collection — Available now" (product page, collection toggle) | A firm label, with no time it was checked and no unit count. The shopper cannot tell how fresh it is before travelling. This is the cause of the step-5 drop-off in the map. | Absent (timestamp, count) | High for "absent on these screens"; medium that no hidden tooltip exists | 4 |
| H2 | 5. Error prevention | "Order now, collect right away at: Pimlico Argos (Inside Sainsbury's)" with "Change store"; trolley "Store collection: Pimlico Argos (Inside Sainsbury's)" | The site picked the store from the postcode. The text promises "collect right away" for a store the shopper did not choose, and nothing prompts a re-check before "Pay now and collect". | Present (default store, firm promise); absent (re-check or caution) | Medium | 3 |
| H3 | 9. Help users recognise, diagnose and recover from errors | "Pay now and collect" (trolley) | On the screens before payment there is nothing about what happens if the item is not on the shelf on arrival (hold time, alternative store, refund path). | Absent | Medium: the recovery path may sit in the help pages or the confirmation email, which I did not open | 3 |
| H4 | 8. Aesthetic and minimalist design | "Spend and save on selected Gifts & Hosting Essentials - Using Code XMAS - SAVE £10 ON £100 / SAVE £30 on £250 …" (trolley promo banner) | A four-tier promo sits next to a £20 single-item collection order. It adds reading load at the moment of commitment. | Present | High | 2 |
| H5 | 4. Consistency and standards | "Change store" (product page) vs "Choose another store" (trolley) | The same action has two labels on two screens. | Present | High | 1 |

## Discarded findings (reviewer output I did not keep)

| Reviewer finding | Why discarded |
|---|---|
| "Pimlico Argos (Inside Sainsbury's)" shows no address, distance or hours (heuristic 2) | Absence claim about a screen I did not open: the store list behind "Change store" was not walked this time. Unverified. |
| "Same day collection available" gives no collection instructions (heuristic 10) | Contradicted by the page: that header link points to a help page (`help.argos.co.uk/help/delivery-&-collection-guide`), so help exists. Whether it answers the hold-period question is unknown. |
| "SW1A1AA" shown without the space the shopper typed (heuristic 4) | The premise is not verified in this session: the postcode was already stored, and I did not type it today. Also cosmetic and unrelated to the feature. |

Reviewer's advice: fix **H1** first. I agree for this feature, because it is the label the assistant would change (see the map, step 2).

## Reading the findings against the map

- H1, H2, H3 line up with steps 2, 3 and 5 of `01-journey-map.md`: a firm label, a pre-chosen store, and no recovery before payment. That is the evidence chain for the drop-off at the counter.
- H4 and H5 are real but have nothing to do with the availability assistant. Keep them out of the workshop (K 3.W.3) unless the team wants a hygiene list.
- Heuristic review is a filter, not user evidence (theory, Block 3). None of these findings shows that shoppers are hurt. The proof is Q3 and the brief's ~7%.

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- A1. Argos UK is a comparable service, not Meridian. Meridian's own product page was not available. The findings describe a pattern, not a Meridian defect.
- A2. Text-only review. No screenshots, so spacing, colour, contrast, mobile layout and the "Summarise this product" / "Ask Trevor" widgets were not judged (the buttons exist, their output was not read).
- A3. H1 and H3 are about things *absent*. I read the visible text of the snapshots, not the full DOM or the network calls, so a hidden tooltip or timestamp could exist.
- A4. Only an in-stock item was walked. A low-stock or "unavailable" state may show something different, which would change H1.
- A5. Severity 1-4 is the reviewer's scale (4 = likely to end in a wasted trip). I did not re-score it.
- A6. A retailer's trolley is a different surface from Meridian's reservation flow (the brief says "reserve for store pickup"). Argos asks the shopper to pay now.
- One observation of mine, not from the review and not counted: "collect right away" is the strongest promise on the page, and it is the one the SAP 15-30 min lag would break. Check with K 3.W.1 condition 2.
-->
