# K 3.W.2 — Journey map: click-&-collect today

Case A — Meridian Retail Group. Feature: AI availability assistant on the product page.
Consumes: `00-jtbd-feasibility.md` (JTBD, condition "stale data, no guarantee").
Source: `modules/300-design/300-wide-katas.md`, K 3.W.2; theory `300-wide-theory.md`, Block 2.
Status: draft, write mode. Mixed evidence, tagged per row (see "Evidence" below). Not a Meridian journey.

## Evidence

Meridian's own site was not available to walk, so the map follows the kata's supplied journey
(Search → "In stock" → reserve → drive → counter → item missing → cancellation + refund) and
anchors each step in the best evidence I have.

| Tag | Meaning |
|---|---|
| **[W]** | **Walked** by me on 2026-12-12 with Playwright on Argos UK (product 3042711, postcode SW1A 1AA): product page and trolley only. Checkout, payment and pickup were **not** walked. |
| **[V]** | Public customer **verbatim**, copied from `200-wide/02-personas-journey.md` (Q1–Q3). All non-Meridian. |
| **[B]** | The Meridian **brief** (Case A, ~7% of click-&-collect orders cancelled at pickup, SAP sync 15–30 min stale). |
| **[A]** | **Assumption**: my reading, no source. |

Emotion scores are **[A]**: 1 = very unhappy, 5 = very happy. Each one is tied to a trigger.

## Journey map — the click-&-collect shopper (actor), today

Actor: click-&-collect shopper who needs an item today (JTBD, `00-jtbd-feasibility.md` §1).

| # | Phase | Action | Touchpoint | Emotion (score) | Frustrations (≤3) | Evidence | Drop-off? |
|---|---|---|---|---|---|---|---|
| 1 | Find | Searches the item, opens the product page | Product page | 🙂 Hopeful (4): "same day collection" is promised in the header strip | 1. The promise is generic, not about this item or store | [W] "Same day collection available" | |
| 2 | Check | Reads the availability label for a nearby store | Product page, collection toggle | 🙂→😐 Confident, but without a reason (3): the label is a firm "Available now" | 1. Binary label, no unit count. 2. No "last updated" time. 3. A default store was picked for the shopper | [W] "Collection / Available now"; "Order now, collect right away at: Pimlico Argos (Inside Sainsbury's)" | |
| 3 | Reserve | Adds to trolley, opens the trolley, presses pay-and-collect | Trolley | 😐 Committed (3): the page offers only the next step, no caveat | 1. No reminder that the label can be stale. 2. No way to see another store's likelihood. 3. The promo banner pulls attention from the store line | [W] "Store collection: Pimlico Argos…", "Collection Free", "Pay now and collect" | |
| 4 | Travel | Goes to the store, same day | Physical trip | 😐 Invested (3): time and money are already spent | 1. No recovery path before leaving. 2. No way to check again on the way | [A] (the brief implies the trip, nothing walked) | |
| 5 | **Collect** | **Arrives, the associate checks the shelf, the item is missing** | **Pickup counter** | **😠 Frustrated (1)**: trip wasted, the associate can only say "we will contact you" | 1. The shelf contradicts the label. 2. The store has no fix for today's need. 3. The shopper learns it last | [V] Q3 (Kathmandu): "…find out it was not available when turning up to collect. The lady said will contact me once it arrives."; [B] ~7% cancelled at pickup | **← drop-off** |
| 6 | Resolve | Gets a cancellation and a refund, or waits for a callback | Email / refund | 😔 Annoyed (2): the refund does not give the item they needed today | 1. A refund solves the money, not the job. 2. Sometimes silent: Q2. 3. No alternative store offered | [V] Q1 "…7 shown in stock, order cancelled after a few days."; Q2 "…I was never told that the item was out of stock and the money was being refunded." | |

**Redesign target (drop-off): step 5, the pickup counter** (emotion 1). It is not the busiest step. Step 2 is the busiest (every
shopper sees the label), and it is the *cause*: the shopper acts on a firm label with no way to doubt it. The trip (step 4) is
the cost, and the counter is where the cost becomes visible.

## Opportunities — How-Might-We (pain-points row)

| Step | HMW |
|---|---|
| 2 Check | HMW let the shopper see **how sure** we are that the item is on the shelf, before they reserve? |
| 3 Reserve | HMW keep the reservation honest when the data is 15–30 min stale (condition 2 from K 3.W.1: a confidence state and a fallback, never a guarantee)? |
| 4 Travel | HMW warn the shopper before they arrive, or re-check, if the shelf picture changes after they reserve? |
| 5 Collect | HMW make a missing item a **recoverable** moment, with the next-best store or another way to get it today? |
| 6 Resolve | HMW tell the shopper early and plainly, instead of after chasing? |

## Mermaid view (optional)

```mermaid
flowchart LR
  A["1 Find<br/>🙂 4"] --> B["2 Check<br/>'Available now'<br/>😐 3"]
  B --> C["3 Reserve<br/>'Pay now and collect'<br/>😐 3"]
  C --> D["4 Travel<br/>😐 3"]
  D --> E["5 Collect<br/>item missing<br/>😠 1  DROP-OFF"]
  E --> F["6 Resolve<br/>refund only<br/>😔 2"]
  style E fill:#fdd,stroke:#c00,stroke-width:2px
```

## Audit against the theory checklist (Block 2)

- Every emotion ties to a specific trigger: yes, in column "Emotion (score)".
- The redesign target is the worst-emotion step: yes, step 5 (score 1).
- Each HMW leaves room for solutions: yes, none names a widget.
- AI drafted rows, a human must check the emotion layer against lived experience: **not done**, see open points.

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- A1. This is Argos UK, not Meridian. The Meridian journey is the kata's supplied one; I did not invent Meridian screens.
- A2. Only steps 1-3 were walked [W]. I did not enter a checkout, pay, or visit a store. Step 4 is [A]. Step 5 rests on one public quote (Q3, Kathmandu AU, 2023) and the brief's ~7%.
- A3. Whether the trolley page shows anything about stock on a low-stock item is unknown: the item I walked was available, so I never saw an "unavailable" or "low stock" state.
- A4. All emotion scores are my estimates. Only step 5's direction (very unhappy) is supported by a quote.
- A5. The default store ("Pimlico Argos") was chosen by the site from my postcode. I did not walk "Change store" this time (it was walked in K 2.W.4).
- A6. Step 6 merges two outcomes (cancellation notice vs silence). Q1/Q2 are different retailers.
- Ask yourself: does the "emotion" row match what a real Meridian shopper feels? That needs 3-5 shopper conversations or support tickets, which I do not have.
-->
