---
feature: AI availability assistant
date: 2026-05-26
---

# Vision — AI availability assistant

**Vision (one paragraph).** A click-&-collect shopper reserves an item knowing it is really
on the shelf at the store they chose — and only drives over when it is. Meridian's product page
becomes the place you trust before a trip, instead of a promise that breaks at the pickup desk,
which keeps shoppers loyal and takes failed-pickup load off store staff.

**Problem statement.** Online stock doesn't match the shelf ("phantom stock"), so ~7% of
click-&-collect orders are cancelled at pickup — the shopper drove over for nothing, and Meridian
eats the cost and the trust hit.

**Target user.** Click-&-collect shoppers who reserve online to avoid a wasted trip.

**Outcome metric.** Phantom-stock cancellations at pickup down from 7% to ≤2% within two quarters,
measured weekly.

## Captured AI critiques (fresh-session adversarial pass)
1. Cancellations could fall simply because fewer people reserve — pair the metric with reservation volume so a drop isn't really a demand drop.
2. The metric has no store cut; a lift driven only by high-traffic flagship stores hides failure at small stores with worse stock accuracy.
3. "Really on the shelf" depends on the 15–30 min SAP sync lag — show the confidence honestly, or the assistant will overstate certainty and erode trust.

## Revised metric
Primary: phantom-stock cancellations at pickup, weekly, **split by store tier** (flagship / standard / small).
Guardrail: click-&-collect reservation volume ≥ baseline. Secondary: shopper-reported "it wasn't there" complaints.
