---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.6
consumes_from: 04-stories-acs.md
date: 2026-12-12
status: DRAFT (write mode). Reach, Effort, Impact and Confidence are placeholders, not Meridian data.
---

# Backlog scoring notes (`05-backlog.csv`)

RICE = Reach x Impact x Confidence / Effort. Confidence limited to 10 / 50 / 80 / 100%. Reach for shopper stories = share of product-page views affected (index, 100 = all click-&-collect views with a chosen store); internal stories get 2. Effort in person-months.

## RICE order vs decision order

RICE: S4 (40), S1 (33.3), S2 (20), S3 (12), S5 (3.2), S10, S6, S8, S7, S9 (0.75).
Decision order (human, column K): S9, S8, S5, S10, S1, S3, S2, S4, S6; S7 parked.

Why they differ: the framework scores standalone value, and the stories are not standalone. S1-S4 all read the inventory data owned by S9, which RICE ranks last. S5 and S8 are the only way to prove the 7% to 4% claim, yet they have no shopper reach. The framework informs, the order is decided here.

## Critique (fresh Haiku subagent, table only, no project files)

Accepted:
- S4 tops the list only because Effort 0.5 prices the button, not the chain S1 -> S9/S10. With the chain (about 9 units, illustrative) it falls to about 2.2. Its Impact assumes S1 is already accurate. S4 now ships with S1 in the decision order.
- S9 is the root of S1-S4 and sits last. Decision order puts it first.
- Internal enablers (S5, S8, S10) are under-priced by RICE; decision order lifts them above the shopper stories as launch prerequisites.
- Confidence is shared: S1, S2, S4 rest on the same data accuracy. Confirming S9 would raise all three at once.
- S7 is parked, so it carries a score for reference but no place in the order.

Not accepted: dropping S7 from the file; kept visible so the parked decision is explicit.

## Open (confirm or edit)
- All Reach/Effort values are guesses; get real page-view, store-share and team-estimate data.
- Owners for S8, S9, S10 are unnamed.
- Whether "decision order" matches the team's release plan is your call.

Sources: modules/200-pm-ba/200-wide-katas.md, K 2.W.6; modules/000-glossary.md (RICE, WSJF); 04-stories-acs.md.
