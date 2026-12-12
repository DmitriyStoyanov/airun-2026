---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.3
consumes_from: 00-feature.md, 01-vision.md
date: 2026-12-12
status: DRAFT (write mode). Personas are synthesised from three public verbatims, not interviews. Items tagged `unverified` need real research before anyone commits to them.
---

# Personas and journey — AI availability assistant

## Evidence used

Three public customer verbatims, copied from `02-primary-signal.md` (K 1.W.3) and checked on the pages in K 1.W.4 (`03-research-audit.md`, rows 15, 17, 18). All are non-Meridian retailers. None is an interview.

| ID | Verbatim (exact) | Where |
|---|---|---|
| Q1 | "Ordered a click and collect, 7 shown in stock, order cancelled after a few days." | Facebook post, 21 Aug 2026. The retailer is **not named** (the audit cut the earlier "The Range" attribution). |
| Q2 | "...I was never told that the item was out of stock and the money was being refunded." | Trustpilot, The Range (UK), 3 of 5 stars, 5 Dec 2026 |
| Q3 | "I purchased an item online at Kathmandu outdoor store to find out it was not available when turning up to collect. The lady said will contact me once it arrives." | CHOICE Community (AU), 26 May 2023 |

Everything below that is not traceable to Q1–Q3 or to the Meridian brief is tagged **`unverified`**.

## Persona 1 — the drive-over shopper

*Contrast axis: **when the failure lands**. This persona finds out at the store counter.*

- **Behaviour:** reserves online and goes to the store the same day. Reserving is meant to replace a phone call.
- **Goal:** collect the item in one trip.
- **Friction:** the page shows a stock figure, the shelf is empty on arrival, and the person at the counter has only a "we will contact you" answer. Evidence: Q3.
- **Current workaround:** none visible in the evidence, so the shopper just absorbs the wasted trip. *(`unverified`: calling the store before leaving is a plausible workaround, but no quote shows it.)*
- **Risk tolerance:** low. Travel time is the real cost, and one wasted trip is enough to stop trusting the "reserve" button.

## Persona 2 — the order-and-wait shopper

*Contrast axis: **how long the failure stays hidden**. This persona is not at the store at all. They learn days later, or only when they chase.*

- **Behaviour:** reserves or pays online and waits for a "ready" message before going anywhere.
- **Goal:** the item is waiting, with a notification, when they arrive.
- **Friction:** a stock count is shown, the order is cancelled days later (Q1), and nobody says so. The shopper discovers it by chasing and sees that the refund started without any message (Q2).
- **Current workaround:** chasing the retailer after the fact. Q2 says "having chased a click and collect order today". The channel (chat, phone, email) is not stated. *(`unverified`)*
- **Risk tolerance:** medium on the trip, low on being kept in the dark. The complaint is the silence, not only the missing item.

**How the two differ.** Both start from the same flat "in stock" label. Persona 1 pays in travel time, in person, on the day. Persona 2 pays in days of waiting and the effort of chasing. A feature that only fixes the product-page label helps Persona 1 directly and Persona 2 only partly (see need 3).

## Journey — Persona 1, reserve and collect (trigger → outcome)

Scores are **my estimates (ASSUMPTION)**: 1 = very unhappy, 5 = very happy. They are not measured and not in the sources. Step 4 is the only one directly evidenced (Q3).

```mermaid
journey
    title Drive-over shopper — reserve and collect at a nearby store
    section Decide
      Needs the item today, searches the product page: 4: Shopper
      Sees a firm "in stock" at a nearby store, no hint of how fresh it is: 3: Shopper
    section Act
      Reserves and travels to the store: 3: Shopper
      Arrives, item not on the shelf, counter says "we will contact you": 1: Shopper, Store associate
    section Aftermath
      Leaves with nothing, a refund or a callback is the only option: 2: Shopper
      Decides whether to trust "reserve" next time: 2: Shopper
```

**Emotional low point: step 4 (score 1).** The shopper has already spent the trip and the store has no fix. This is the moment `01-vision.md` v1 targets with the three states (*likely on the shelf* / *not sure* / *unlikely*) shown **before** the reserve step.

*Persona 2's journey is not drawn: the kata asks for one map. Its low point would be the days between reserving and the cancellation message, and Q1/Q2 show it ends in silence.*

## Top three unmet needs

1. **Know the stock figure is real now, before reserving.** Today the label is a flat count (Q1: "7 shown in stock"). *Evidence: Q1, Q3, and the Decathlon teardown in `02-primary-signal.md` §2 (bare counts, no confidence). Inside the feature as framed.*
2. **See an honest "not sure" and a next-best store instead of a firm "in stock".** The shopper needs to choose another store or hold off before travelling. *Evidence: Q3 (the trip is the damage). Inside the feature as framed (`01-vision.md` v1).*
3. **Be told early and plainly when an order cannot be fulfilled.** Q2 is about silence after the failure, not about the label. *Evidence: Q1, Q2.* **Scope warning:** `00-feature.md` puts the reservation flow out of scope, and cancellation messaging sits close to it. Either this need becomes a separate feature, or the vision must name the dependency. Your decision.

## What this changes for the next katas

- K 2.W.4 (competitors): look at whether anyone shows confidence or sends early cancellation notices, not only whether they show a count.
- K 2.W.5 (stories): need 3 is the candidate for an error-path story, or for an explicit "not in this release" line.

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- Personas are synthesised from three public quotes (all non-Meridian, two UK, one AU). They are hypotheses about Meridian shoppers, not findings. Real research is needed (store interviews, support tickets, reserve-to-cancel analytics) before anything is committed.
- The contrast axis (failure at the counter vs failure hidden for days) is my reading of Q3 vs Q1/Q2. Q1's retailer is unknown, and Q2 does not say what the shopper did at the end.
- Workarounds tagged `unverified` (calling the store, chasing channel) are not in the sources.
- Satisfaction scores 1–5 are my estimates, not data.
- Need 3 stretches the scope in `00-feature.md`; remove it or move it to a separate feature if you want the series narrower.
- No Meridian-specific customer data was used (none was provided).
- Sources: modules/200-pm-ba/200-wide-katas.md, K 2.W.3 (Challenge, Goal, Steps); modules/001-reference-cases.md, Case A; 02-primary-signal.md; 03-research-audit.md rows 15, 17, 18; 200-wide/00-feature.md; 200-wide/01-vision.md.
-->
