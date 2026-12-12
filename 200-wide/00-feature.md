---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
date: 2026-12-12
---

# Feature frame — AI availability assistant

- **Product:** Meridian Retail Group's product page (web + app), fed by the SAP inventory sync and store-level signals.
- **Feature:** an AI availability assistant that estimates whether an item is really collectable at a nearby store.
- **Target user:** click-&-collect shoppers who reserve online to avoid a wasted trip (not browsers, not home-delivery shoppers).
- **Expected behaviour:** before the shopper reserves, the product page says whether the item is really on the shelf at the chosen store, and shows low confidence instead of a firm "in stock" when the signals disagree.
- **Success signal:** % of click-&-collect orders cancelled at pickup because of phantom stock. Baseline ~7% (brief); target **provisional: ≤4%** (ASSUMPTION).

**Out of scope:** changing the reservation flow itself (reserve-and-hold, payment), home-delivery stock promises, and store-associate tools. They are separate features.

<!--
ASSUMPTIONS (to confirm or edit):
- 4% target is a placeholder, not from the brief; the brief gives only the 7% baseline.
- "Low confidence" display rule is my reading of "estimates"; the brief doesn't specify UI.
- Out-of-scope items are my boundary choice. Pick a different one if you want the series to cover them.
- Source: modules/200-pm-ba/200-wide-katas.md, K 2.W.1 (Meridian brief); modules/001-reference-cases.md, Case A.
-->
