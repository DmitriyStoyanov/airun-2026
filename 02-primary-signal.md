---
case: A (Meridian Retail Group)
kata: 1.W.3
date: 2026-12-12
status: DRAFT (write mode). Q1 and Q2 still need to be checked on the original pages.
input: 00-playground.md, 01-context-brief.md
source_type: public-text fallback (customer reviews / forum posts). No interviews.
---

## 1. Verbatims (exactly three)

| # | Quote (exact) | Source | Date | Verified |
|---|---|---|---|---|
| Q1 | "Ordered a click and collect, 7 shown in stock, order cancelled after a few days." | Facebook group "THE RANGE Help: Refunds, Service, Delivery Services & Orders", post by a customer. https://www.facebook.com/groups/1340385487999566/posts/1412254394146008/ | date not shown | **Search-result snippet only.** The page needs a login, so I did not read it in context. |
| Q2 | "Having chased a click and collect order today 4/12/26 that I ordered on 28/11/26, summed up short is that I was never told that the item was out of stock and the money was being refunded." | Trustpilot review of The Range (UK), page 2. https://www.trustpilot.com/review/www.therange.co.uk?page=2 | 2026-12-04 (as written in the review) | **Search-result snippet only.** Trustpilot returned 403 in the browser. Reviewer name and star rating are not captured. |
| Q3 | "I purchased an item online at Kathmandu outdoor store to find out it was not available when turning up to collect. The lady said will contact me once it arrives." | CHOICE Community (Australia), thread "Online purchase no goods when arrive", opening post. https://choice.community/t/online-purchase-no-goods-when-arrive/29594 | 2023-05-26 | **Read on the page** (post text copied from the thread). |

Before this goes to the exec review: open Q1 and Q2 in a normal browser, confirm the wording and add the reviewer and rating. Until then they count as unverified.

### Themes (one exact quote per theme, no paraphrase)

| Theme | Quote | Candidate pain it points to |
|---|---|---|
| False certainty | Q1: "7 shown in stock, order cancelled after a few days" | Online stock count is shown as reliable when it is not (H1) |
| Silent failure, no recovery | Q2: "I was never told that the item was out of stock and the money was being refunded" | The customer finds out late and chases the retailer. No alternative is offered. |
| Store moment | Q3: "to find out it was not available when turning up to collect. The lady said will contact me once it arrives." | The failure lands at the store counter, and the associate has no real fix to offer (H2) |

## 2. Competitor teardown (one competitor, 5-minute walk)

**Competitor:** Decathlon UK (decathlon.co.uk), the same retailer as S2 in the brief.
**Walked:** 2026-12-12 with Playwright (automated browser, not a human at a phone). Product: "Quad Roller Skates 100 - Lilac". Flow: product page → "Pick up at Decathlon" → "Check Availability" → searched "London".
**Not walked:** checkout, order placement, and the pickup itself. The "Unsolved" row therefore covers the product page and store selector only.
(IKEA DE was tried first and blocked the browser with a Cloudflare 403.)

| Verdict | Finding |
|---|---|
| Solved | The selector lists stores by distance with the number of units per store, plus opening hours. The top four results read: High Street Kensington "2 in stock", London Surrey Quays "2 in stock", Wandsworth "2 in stock", Brent Cross "1 in stock". |
| Partially solved | The stock is a bare count. At 1–2 units it gives no sign of how reliable that number is. The list is ranked by distance, not by how likely the item is to still be there. The page promises "1-hour pickup at selected stores" in the footer, but the pickup option itself carries no ready-time for the chosen store. |
| Unsolved | On the product page and selector I found no last-updated time, no statement that the item is held for me, and no explanation of what happens if it is gone on arrival. A text search of the page for "updated", "reserve", "confirm", "alternative" and "other store" returned nothing relevant. |

Read for Meridian: even a retailer that pushes click & collect shows a number and nothing about confidence. A "2 in stock" is exactly the kind of low count that Q1 ("7 shown in stock, order cancelled") warns about, but this is an inference. I did not test whether Decathlon's pickups fail.

## 3. Pain points re-rated (from 01-context-brief.md)

| # | Pain point | Rating | Evidence that moved it |
|---|---|---|---|
| 1 | Stock truth gap between online and store | **Confirmed** | Q1 (a stock count is shown, the order is cancelled days later), Q3 (item "not available when turning up to collect") and the Decathlon teardown (bare counts of 1–2 units, no confidence signal). |
| 2 | Click & collect is where competitors invest, so a failed pickup costs more | **Sharpened** | Q2 and Q3 show the cost is a silent cancellation and an associate with no fix, not only a refund. The teardown adds that even an investing competitor shows no recovery path on the product page. Still a soft rating: no quote speaks about competitive pressure, and I did not test a Decathlon pickup. |
| 3 | Cross-border identity, consent and payment rules limit the fix | **No signal** | None of the three quotes touches identity, consent or payment. This pain was not tested, so I did not force one of the three kata labels onto it. Your call whether to leave it unrated or to drop it. |

Hypotheses from the brief:
- **H1** (binary "in stock" gives false certainty): partly supported by Q1. Still not proven, because Q1 is a count and not a binary label.
- **H2** (store associates absorb the fallout): partly supported by Q3 (associate says "will contact me"). One quote from a non-Meridian retailer.

## Limitations

- **Not EU.** Q1 and Q2 are UK, Q3 is Australia. The brief's scope is the EU.
- **Category mismatch.** The Range is home goods (inside Meridian's categories). Kathmandu is outdoor apparel (outside them).
- **Public reviews, not interviews.** Public text is weaker than a frustrated support call or a store-associate interview. H2 in particular needs an associate's own words.
- **Two of three quotes are unverified** (snippets only), see the table in part 1.
- **Pain 2 and 3 are thinly supported.** "Mostly confirmed" would be a soft result, so the signal here is the gaps.
- Sites that blocked reading: Trustpilot, MoneySavingExpert, Reddit (login wall), a Canadian Tire forum, Digital Spy. Their threads were not used.
