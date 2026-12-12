# K 3.W.8 — Narrative: graded confidence label (one page)

Case A — Meridian Retail Group. Owner of the decision: Sarah Chen, Head of Customer Experience (per `03-decision.md`; not confirmed with her).
Status: draft, write mode. Costs and the target are **placeholders `[P]`** until engineering, design and content have sized them.

## The problem

Meridian's product page says "Available now" for click-&-collect when the SAP stock sync is 15–30 minutes stale. About 7% of click-&-collect orders are cancelled at the pickup counter because the item is not there (Case A brief, `modules/001-reference-cases.md`). The shopper makes a wasted trip, gets a refund and not the item, and learns last. Public reviews of other retailers describe the same pattern (`01-journey-map.md`, Q1–Q3).

## The change

Replace the firm label with a graded one: "Likely in stock", "Low chance", "Check first", plus "last checked N min ago" for that SKU at that store. The page never shows unit counts and never promises a hold. "Check first" tells the shopper to ask the store before travelling. Rules are in `04-ai-ac.md`; the prototype is `05-mockup.html`.

## Benefit

- **Shopper:** a trip is made on a stated chance, with a next step when the chance is low.
- **Stores:** fewer pickup-counter cancellations and fewer shoppers who arrive angry.
- **Meridian:** fewer refunds-without-sale, and a label that stays true when stock data is late. This also prepares the next release (nearest stores with confidence, I3).

## Cost `[P]`

| Cost | Estimate | What it covers | Who sizes it |
|---|---|---|---|
| Engineering | ~30 person-days `[P]` | Confidence value per SKU × store, signal-age field, one server-side band for page, search and basket, feedback logging, back-test (C1) | Engineering lead (unnamed) |
| Design | ~8 person-days `[P]` | Label states, "Check first" next step, disclosure and tap-through, moderated test with 5 users | Embedded designer |
| Content | ~4 person-days `[P]` | Label wording, "Estimate, not a guarantee" line, Italian and other-market review, legal read (AI Act class still open) | Content / Legal / Marco Rossi for Italy |
| Not costed | | Store process for confirming stock (that is I6, a later release) and the A/B tooling | |

## The one number

**Cancellation at pickup for click-&-collect orders: from about 7% to 4.5% or less within 90 days of the first-market launch `[P]`.**

- **Measured as:** orders cancelled at the pickup counter because the item was missing ÷ all click-&-collect orders collected or cancelled, for the same stores, in an A/B against the old label.
- **Baseline:** 7% from the Case A brief. Meridian's own period and definition are not checked; measure the baseline for the pilot stores before launch.
- **Why 4.5%:** the label does not fix stock accuracy, so I do not expect the kata's example "<3%" from the label alone. The drop comes from shoppers skipping low-band items or phoning first. That target is a guess for the room to correct.

**Guardrails (C4):** click-&-collect conversion does not drop by more than a threshold, store-contact calls do not overwhelm the stores, and cancellations by band are reported. Thresholds are for Sarah Chen to set before launch. Stop rule: if "Likely in stock" does not beat today's pickup-success rate in the back-test (C1), ship the plain rule or stop.

## The ask

1. Name an engineering lead and size the three `[P]` costs.
2. Run the 5-user validation plan (`07-validation-plan.md`) before build.
3. Sarah Chen sets the guardrail thresholds and confirms or changes the 4.5% target.

## Open points

- All `[P]` numbers, the 4.5% target and the 90-day window are my placeholders.
- The engineering lead, moderator, and recruiting route are not named.
- The workshop was not run, so the decision has not been confirmed in a room.
- Legal read on wording (AI Act class) is open since K 3.W.1.
