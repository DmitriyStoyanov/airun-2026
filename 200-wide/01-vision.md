---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.2
consumes_from: 00-feature.md
date: 2026-12-12
---

# Vision — AI availability assistant

## Draft (v0)

**Vision.** When a click-&-collect shopper at Meridian picks a store on the product page, the page tells them honestly whether the item is really on the shelf there, and says "not sure" when the SAP inventory sync and store signals disagree, instead of showing a firm "in stock". Shoppers stop making wasted trips and stop losing trust in the "reserve" button.

**Problem (one sentence).** Online stock differs from shelf reality, so about 7% of click-&-collect orders are cancelled at pickup ("phantom stock").

**Target user.** Click-&-collect shoppers who reserve online to avoid a wasted trip.

**Outcome metric (v0).** Share of click-&-collect orders cancelled at pickup because of phantom stock: 7% → ≤4%, per calendar month across all 1,400 stores, six months after launch.

## Three critiques (fresh session, Haiku subagent with no project context)

1. **The root cause sits outside the scope.** Phantom stock comes from SAP/shelf drift. The feature only changes what the page shows. Nothing commits anyone to fixing the stock records, and the reserve button (out of scope) can still take an item the page calls "not sure".
2. **The metric cannot attribute change to the feature.** No baseline period, no holdout, and one average over 1,400 stores in 22 countries can hide a feature that works in some stores and fails in others. The numerator depends on associates tagging "item not found". The denominator moves if reserve volume changes. Six months lets unrelated changes in staffing, assortment or sync move the number.
3. **"Not sure" is undefined and uncalibrated, and trust is never measured.** No rule for when signals "disagree", how often "not sure" may fire, or what happens next (switch store, go anyway, abandon). The wasted-trip and trust claims have no metric.

## Revised vision (v1)

**Vision.** On the product page, a click-&-collect shopper sees one of three honest states for their chosen store: *likely on the shelf*, *not sure*, or *unlikely*. The state is based on the SAP sync plus store signals. When the state is *not sure* or *unlikely*, the page offers the nearest store where the item is likely on the shelf. The feature reduces trips that end in "not found", and it does not claim to fix the stock records themselves.

**Problem.** About 7% of click-&-collect orders are cancelled at pickup because the item is not on the shelf, and the shopper only finds out after the trip.

**Target user.** Click-&-collect shoppers who reserve online to avoid a wasted trip.

**Outcome metric (v1).**
- **Primary:** share of click-&-collect orders cancelled at pickup with the reason "item not found" falls from the 7% baseline to ≤4%. This is measured in the **pilot stores against matched holdout stores** over the same period, with the baseline taken from the 3 months before launch. *The 4% is a placeholder (ASSUMPTION), so confirm it with the business owner.*
- **Guardrails** (each must stay inside its limit; thresholds are to be set with the owner): share of product-page views that show *not sure* (upper limit, to be set); click-&-collect reservations per page view (must not drop more than an agreed %); share of "item not found" reasons recorded by associates vs. other cancel reasons (data-quality check).
- **Result is reported per country cluster**, not as one average.

**Kept out of scope on purpose.** Fixing SAP/shelf records and store-associate tools (separate features), the reservation flow, home delivery. The vision depends on the stock-record owner for the long-term effect. That dependency is named and not hidden.

<!--
ASSUMPTIONS (confirm or edit):
- 4% target is still a placeholder (same as K 2.W.1); the brief gives only the 7% baseline.
- Three display states and "offer the nearest likely store" are my addition in response to critique 3; the brief says only "estimates whether an item is really collectable". It adds scope, so remove it if you want the vision narrower.
- Pilot + holdout design, 3-month baseline and guardrail names are proposals; no numbers for guardrails were given.
- "Item not found" as a cancel reason is assumed to exist in Meridian's order data; unverified.
- Critique session: general-purpose subagent on Haiku with only the v0 text and no files. It was not the session that drafted v0.
- Source: modules/200-pm-ba/200-wide-katas.md, K 2.W.2; modules/001-reference-cases.md, Case A.
-->
