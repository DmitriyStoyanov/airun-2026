---
feature: AI availability assistant
date: 2026-05-26
---

# Competitor scan and differentiator — AI availability assistant

Three adjacent products solve the same job for a click-&-collect shopper: *tell me whether
this item is really collectable at a store near me before I drive over.* The scan names where
all three are weak, the one dimension Meridian's assistant will own, and the single AI feature
worth lifting into it.

## Comparison

| Product | Approach (how they solve it) | Strength | Weakness | Differentiator dimension |
|---|---|---|---|---|
| Retailer A (US big-box pickup) | Shows a per-store on-hand count and an "available for pickup today" flag, sourced from the store inventory system, plus an in-store aisle location. | Store-level count is visible before reserving, not just a national "in stock". | Shows a flat number with no freshness or confidence — a count taken hours ago reads the same as a live one, so phantom stock persists. | Freshness / honesty of the count |
| Retailer B (UK reserve-&-collect) | Real-time "check stock" per store with reserve-and-collect; the shopper holds the item before travelling. | Reservation reduces the "sold from under you" failure once a store is chosen. | No staleness signal and no fallback when the figure is wrong — a confident "in stock" that fails still sends the shopper over for nothing. | Confidence when the figure is uncertain |
| Retailer C (home-furnishings stock bands) | Displays coarse availability bands (low / medium / high) per store instead of a raw count, refreshed roughly once a day. | Bands set expectations better than a flat number — the shopper reads "uncertain" rather than a false precise count. | Bands are coarse and the once-a-day refresh is too slow for fast-moving SKUs, so "high" can still be wrong by pickup. | Recency of the underlying signal |
| **Us (Meridian)** | An AI availability assistant estimates a collectable-probability per store from the 15–30 min SAP sync plus store-level signals, shows the figure's freshness, and points to the nearest confirmed store when the chosen one is unconfirmed. | Calibrated confidence + freshness + an honest "unconfirmed" state, instead of a flat count or a once-daily band. | Confidence is only as good as the model's calibration — unproven until the golden-set eval (Deep series). | — |

> *Sources.* Competitor approaches are synthesised from public product pages and help
> documentation (2026) and are directional. Mark any uncited claim "unverified" and validate
> against the live products before committing scope.

## The differentiator (one line)

**Show the shopper a calibrated collectable-confidence and the figure's freshness (minutes since
the last SAP sync) — the staleness dimension every competitor leaves hidden.** Retailer A shows a
count with no freshness, Retailer B shows confidence-free real-time stock, and Retailer C refreshes
once a day; none tells the shopper *how sure* the figure is *right now*. That honest-confidence
dimension is Meridian's to own.

## AI feature lifted into the spec

Retailer C's availability **bands** are the strongest AI-adjacent idea in the scan: they trade false
precision for an honest range. Fold that idea forward, but sharpen it past a coarse once-daily band
into a **calibrated collectable-probability** with an explicit refusal state ("unconfirmed") driven
by the 15–30 min sync — the AI availability assistant itself. This is the AI feature K 2.W.5 writes
an AI Eval Card for (confidence threshold ≥0.8, refusal on missing inputs, latency ceiling, raw-figure
fallback) and the Deep series evaluates with a golden set.
