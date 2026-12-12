---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.4
consumes_from: 00-feature.md, 02-personas-journey.md
date: 2026-12-12
status: DRAFT (write mode). Two competitors walked, not three. The third was not guessed (see "Coverage").
---

# Competitor map — AI availability assistant

**Job to be done:** "Tell me before I travel whether the item will really be there for me to collect."

## How it was researched

Walked on 2026-12-12 with Playwright (automated browser, not a human on a phone), product page and store selector only. Checkout, order placement and the pickup itself were **not** walked, so nothing below says whether a pickup succeeded.

- **Decathlon UK:** walked in K 1.W.3 (`02-primary-signal.md` §2), product "Quad Roller Skates 100 - Lilac", store selector searched "London".
- **Argos UK:** walked today, product "LEGO Classic Medium Creative Brick Box 10696" (argos.co.uk/product/3042711), "Check stock" with postcode SW1A 1AA. The page defaulted to Pimlico Argos (Inside Sainsbury's).

## Comparison table

| Product | Approach | Strength | Weakness | Differentiator dimension |
|---|---|---|---|---|
| **Decathlon UK** | Product page, "Pick up" → "Check Availability" → store list ranked by distance, each with a unit count and opening hours (e.g. "2 in stock", "1 in stock"). | Per-store numbers visible before choosing; a shopper can compare stores. | The count is bare. At 1–2 units there is no sign how reliable it is, no last-updated time, no statement that the item is held, nothing on what happens if it is gone. Ranked by distance, not by likelihood. | Confidence / data freshness (absent) |
| **Argos UK** | Product page "Check stock" by postcode or town, defaults to a store, shows "Collection: Available now" and "Order now, collect right away at: <store>", with a "Change store" link. | Very clear collection promise and a same-day cue. The simplest path from page to reservation. | A binary "Available now". No unit count, no last-updated time, no "not sure" state, no suggestion of a better store. The firm promise is exactly the kind of claim that fails when stock is phantom. | Honest uncertainty / next-best store (absent) |
| **Meridian (us)** | Three states per chosen store: *likely on the shelf*, *not sure*, *unlikely* (`01-vision.md` v1), plus the nearest store where it is likely on the shelf. | Shows doubt before reserve, so the shopper chooses with the facts. | Depends on signals we may not have (store-level data, sync freshness) and on a calibrated "not sure". Unproven: no competitor evidence that shoppers value it. | Confidence shown to the shopper before reserve |

## Where competitors are weak or identical

Both competitors ship a **firm label** (a count or "Available now") and neither shows how fresh or reliable it is. They differ in format (count vs binary) but are identical in behaviour: certainty without confidence. Nothing I saw on either page offers a recovery path before reserving (another store, a hold-off).

## Differentiator (verb + dimension)

> **Tell the shopper how sure we are that the item is on the shelf at their store, with a visible confidence state and a next-best store, before they reserve.**

Measurable dimension: share of product-page views for click-&-collect items that carry a confidence state (3 states) plus the pilot-vs-holdout drop in "item not found" cancellations from `01-vision.md` v1. This is a hypothesis: no evidence yet that shoppers prefer it.

## AI feature lifted

**Named AI feature: "Confidence-aware availability state with a next-best store" (my own capability, nothing worth lifting was found).**

- Not lifted from a competitor. Neither walked competitor shows a confidence-style feature on the product page.
- Argos has AI elements elsewhere on the page: an "Ask Trevor" assistant button in the header and a "Summarise this product" button (spark icon, clicking it did not show readable output in my run). They sit on product content, not on stock. They are conversational and summary features, not an availability signal. **Not lifted.** Worth checking by hand whether Ask Trevor answers "is it in stock at X".
- Why my own: the kata allows naming your own AI capability when no competitor's feature is worth lifting. It carries forward to K 2.W.5 (stories) and the Deep path.
- Inputs it would need (to confirm with Meridian): SAP inventory sync with a timestamp, store-level signals (recent sales, associate "not found" tags, hold/pick events).
- Risk to carry: a wrong "likely on the shelf" is worse than no label. The "not sure" rule must be calibrated (critique 3 in `01-vision.md`).

## Coverage and limits

- **Two competitors, not three.** Currys, John Lewis, B&Q, Screwfix, IKEA, Boots and Halfords returned 403/503 to the automated browser on 2026-12-12. I did not fill the third row from memory.
- **Both are UK, mostly non-home-goods** (sports; general merchandise). Meridian's scope is EU home goods, electronics and fashion.
- **Product pages only.** Whether either competitor's pickup fails more or less often is unknown.
- **Single product, single postcode each.** Another product or an out-of-stock item could show a different state. I did not test an item with low or zero stock on Argos, so a "not sure"-like state may exist there that I did not see.
- **The `02-personas-journey.md` need 3 (early cancellation notice)** was not checked: it concerns post-order messaging, which I did not walk.

## What this changes for K 2.W.5 (stories)

- The AI capability is a three-state display plus next-best store. Story candidates: show state before reserve; show nearest likely store when *not sure*; error path when signals are missing (default state?).

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- Only two competitors. If you want three, add one by hand (any retailer with store-level click-&-collect) and I will add the row.
- Competitor strengths and weaknesses are from page text and structure on one product each. The "no last-updated time" claim comes from reading visible text on the pages, not from the full DOM.
- Argos "Ask Trevor" and "Summarise this product": button labels and the spark icon were seen; their output was not read, so I do not claim what they do.
- Differentiator wording and "confidence state" dimension are my proposal. The success metric is the placeholder from 00-feature.md (4% target unconfirmed).
- No Meridian-specific data was used.
- Sources: modules/200-pm-ba/200-wide-katas.md, K 2.W.4 (Challenge, Goal, Steps, Tips); modules/001-reference-cases.md, Case A; 02-primary-signal.md §2; 200-wide/00-feature.md; 01-vision.md; 02-personas-journey.md.
-->
