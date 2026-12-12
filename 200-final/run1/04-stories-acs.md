---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
date: 2026-12-12
status: DRAFT. Not signed off. SA-1 and SA-3 must be decided by a human before the PRD is signed.
inputs: 00-feature.md, opportunity-brief.md, 02-personas-journey.md
---

# Stories and acceptance criteria: AI availability assistant

Tags are inherited from the brief: `sourced`, `signalled`, `unverified`. Nothing the brief cut is reused. Metric IDs (O1, C1) are defined in `06-traceability.md`. Every number that no input gives is marked ASSUMPTION and listed in the comment block at the end.

## Stop-and-ask before sign-off

- **SA-1 Priority conflict (human decision).** The feature frame asks for an AI state on the product page (P1). The brief recommends a rules-first fix for the failed pickup (P2) first, and P1 only after stock-sync facts are confirmed. Both cannot be the first step. The stories below follow the feature frame. Their order is not decided here.
- **SA-2 Refresh frequency and signal rules unknown.** Stock-count refresh frequency is unconfirmed (brief, stop-and-ask a). No threshold defines "stale" or "signals disagree". ACs that depend on them are written, tagged `[needs D-1]` or `[needs D-2]`, and cannot run until the human sets the rule.
- **SA-3 Target conflict.** The feature frame gives O1 a target of 7% to 4% (`ASSUMPTION`, provisional placeholder). The brief's pilot target is a cut of 2 points from the 7% baseline (about 5%, proposed). Two sources conflict on a threshold. The human sets it.
- **SA-4 Customer data.** The GDPR basis for customer-level data is unverified (brief H3). Stories log store and SKU only. No AC contains a customer identifier.

## Built stories (inside the feature frame)

Working state wording, from `02-personas-journey.md` (Need 2 and the journey): **likely on the shelf**, **not sure**, **unlikely**. Exact copy is a Design decision, not an AC decision.

### US-01 See the stock state for my chosen store before I reserve

As a click-and-collect shopper, I want the product page to show whether the item is likely on the shelf at my chosen store before I reserve, so that I do not travel for an item that is not there.

Source: `00-feature.md` (Expected behaviour); `02-personas-journey.md` Persona 1 goal, Need 1. Outcome metric: O1. Quality metric: C1.

```gherkin
Scenario: signals agree the item is on the shelf
  Given I have chosen store S
  And the signals for item X at store S agree that it is on the shelf
  When I open the product page for item X
  Then the page shows "likely on the shelf" for store S above the reserve control
  And the reserve control is shown [needs D-3]

Scenario: [ERROR PATH] no store has been chosen
  Given I have not chosen a store
  When I open the product page for item X
  Then the page asks me to choose a store
  And the page shows no state for any store
```

NFR: the state is readable as text, not colour alone (WCAG level `ASSUMPTION`: 2.2 AA). The state adds at most 200 ms to page render (`ASSUMPTION`). Each displayed state is logged with store, SKU, state and count timestamp, with no customer identifier (SA-4). A kill switch returns the page to today's flat count.

### US-02 See "not sure" and no firm "in stock" when the signals disagree

As a click-and-collect shopper, I want the page to say "not sure" when the stock signals disagree, so that I do not reserve on a figure the store cannot confirm.

Source: `02-personas-journey.md` Need 2; `00-feature.md` (shows low confidence instead of a firm "in stock"). Outcome metric: O1. Quality metric: none.

```gherkin
Scenario: signals disagree for store S
  Given the signals for item X at store S disagree [needs D-2]
  When I open the product page for item X
  Then the page shows "not sure" for store S
  And the page does not show "in stock" or "available" as a claim for store S

Scenario: [ERROR PATH] a non-zero count exists but the signals disagree
  Given store S shows a non-zero count for item X
  And the signals for item X at store S disagree [needs D-2]
  When I open the product page for item X
  Then no count for store S is shown as a firm figure
  And the state shown for store S is "not sure"
```

NFR: the "not sure" state is readable as text, not colour alone (WCAG level `ASSUMPTION`: 2.2 AA). The state adds at most 200 ms to page render (`ASSUMPTION`). The state event is logged with store, SKU and state, with no customer identifier (SA-4).

### US-03 See "unlikely" when the signals say the item is unlikely to be on the shelf

As a click-and-collect shopper, I want the page to say "unlikely" when the stock signals point away from the item being there, so that I can choose another store before I travel.

Source: `02-personas-journey.md` Journey step 4 and Need 2. Outcome metric: O1. Quality metric: C1.

```gherkin
Scenario: signals indicate the item is unlikely at store S
  Given the signals for item X at store S indicate it is unlikely to be there [needs D-2]
  When I open the product page for item X
  Then the page shows "unlikely" for store S

Scenario: [ERROR PATH] the page must not show a positive state
  Given the signals for item X at store S indicate it is unlikely to be there [needs D-2]
  When I open the product page for item X
  Then the page does not show "likely on the shelf" for store S
```

NFR: the "unlikely" state is readable as text, not colour alone (WCAG level `ASSUMPTION`: 2.2 AA). The state adds at most 200 ms to page render (`ASSUMPTION`). The state event is logged with store, SKU and state (SA-4).

### US-04 See when the store's count was last updated

As a click-and-collect shopper, I want to see when the store's count was last updated, so that I can judge how far to trust the state.

Source: `opportunity-brief.md` UC1 (count age); `02-personas-journey.md` Persona 1 friction ("no hint of how fresh it is"). Outcome metric: O1. Quality metric: C1.

```gherkin
Scenario: count timestamp is available
  Given the last count for item X at store S was recorded at time T
  When I open the product page for item X
  Then the page shows the count time T next to the state for store S

Scenario: [ERROR PATH] count timestamp is missing
  Given no count timestamp is recorded for item X at store S
  When I open the product page for item X
  Then the page shows "not sure" for store S
  And the page does not show "likely on the shelf" for store S
```

NFR: the count time is shown in the shopper's locale (locales not in inputs, `ASSUMPTION`: to be listed by Meridian). The count time adds no more than 200 ms to page render (`ASSUMPTION`). The count time is logged with the state event (SA-4).

### US-05 See a next-best store when my chosen store is not likely to have the item

As a click-and-collect shopper, I want the page to name another store that is likely to have the item, so that I can reserve there instead of making a wasted trip.

Source: `02-personas-journey.md` Need 2 ("a next-best store"). Outcome metric: O1. Quality metric: none. Scope note: display only; no reroute (P-02). Whether this sits in this feature is DM-4 in the PRD.

```gherkin
Scenario: another store is likely to have the item
  Given the state for my chosen store S is "not sure" or "unlikely"
  And store T has the state "likely on the shelf" for item X
  When I open the product page for item X
  Then the page names store T and its state "likely on the shelf"

Scenario: [ERROR PATH] no other store is likely to have the item
  Given the state for my chosen store S is "not sure" or "unlikely"
  And no other store has the state "likely on the shelf" for item X
  When I open the product page for item X
  Then the page shows no alternative store
```

NFR: the alternative store name and state are readable as text (WCAG level `ASSUMPTION`: 2.2 AA). The lookup adds at most 200 ms to page render (`ASSUMPTION`). Each alternative shown is logged with store, SKU and state (SA-4).

### US-06 See the state for the new store when I switch stores

As a click-and-collect shopper, I want the state to change when I pick a different store, so that the page never describes the wrong store.

Source: `02-personas-journey.md` Persona 1 (chooses the store). Outcome metric: O1. Quality metric: none.

```gherkin
Scenario: I switch from store S to store T
  Given I have chosen store S and the page shows the state for store S
  When I choose store T
  Then the page shows the state for store T
  And the page shows no state for store S

Scenario: [ERROR PATH] the state for store T cannot be fetched
  Given I have chosen store S
  When I choose store T
  And the state request for store T fails
  Then the page shows "not sure" for store T
  And the page does not show the state for store S for store T
```

NFR: the store switch re-renders the state without a full page reload (`ASSUMPTION`: 200 ms). Each store change is logged with store and SKU (SA-4).

### US-07 See "not sure" when the assistant has no signal for the store (fallback)

As a click-and-collect shopper, I want the page to say "not sure" when the stock feed is unavailable, so that a feed outage never shows a firm "likely on the shelf".

Source: `opportunity-brief.md` Gate 3 (stock-sync latency unknown, Red until checked); `00-feature.md` (SAP inventory sync). Outcome metric: O1. Quality metric: C1.

```gherkin
Scenario: the stock feed is available
  Given the stock feed for store S is available
  When I open the product page for item X
  Then the page shows the state for store S as in US-01

Scenario: [ERROR PATH] the stock feed for store S is unavailable
  Given the stock feed for store S is unavailable
  When I open the product page for item X
  Then the page shows "not sure" for store S
  And the page shows no stock count for store S
  And the page does not show "likely on the shelf" for store S
  And a fallback event is logged with store and SKU
```

NFR: the fallback state is readable as text (WCAG level `ASSUMPTION`: 2.2 AA). The fallback path adds no more than 200 ms to page render (`ASSUMPTION`). The fallback event is logged with store and SKU (SA-4). This story is the AI fallback in the Eval Card.

### US-08 Keep the reserve control unchanged in every state

As a click-and-collect shopper, I want the reserve control to work the same way it did before this feature, whatever state the page shows, so that the feature changes what I know and not how I reserve.

Source: `00-feature.md` (reservation flow out of scope). Outcome metric: O1. Quality metric: none. Open question: whether "unlikely" should block reserve is DM-3 in the PRD. Current ACs do not block it.

```gherkin
Scenario: reserve control in the "unlikely" state
  Given the state for store S is "unlikely"
  When I open the product page for item X
  Then the reserve control is shown
  And choosing it sends the same reservation request as before this feature

Scenario: [ERROR PATH] the state service fails
  Given the state service for store S returns an error
  When I open the product page for item X
  Then the reserve control is shown
  And choosing it sends the same reservation request as before this feature
```

NFR: the reserve control is unchanged in markup and request (`ASSUMPTION`: verified by regression test). No new latency on the reserve action (`ASSUMPTION`: 0 ms added). The state service error is logged with store and SKU (SA-4).

## Parked stories (not built in this feature, with reason)

| ID | Story | Reason it is outside | Source |
|---|---|---|---|
| P-01 | Shopper gets a proactive message when an order cannot be fulfilled, with refund timing | Cancellation messaging sits next to the reservation flow (out of scope in `00-feature.md`). GDPR basis unverified (H3). The brief ranks it UC6 but as a separate feature. Human decides (DM-6). | `02-personas-journey.md` Need 3; brief UC6 |
| P-02 | Automatic reroute to another store or ship-from-store on stock failure | OMS routing and store-to-store logistics. Not in the feature frame. | brief UC4 |
| P-03 | Hold store units at order time | Changes the reservation flow, which is out of scope. | brief UC2; `00-feature.md` |
| P-04 | Cancellation-risk flag at order time, then reroute or message | Depends on stock accuracy (unconfirmed, SA-2, D-1, D-7) and GDPR basis (H3). Stop-and-ask item. | brief UC3 |
| P-05 | Associate script and next-best action for a failed pickup | Store-associate tools are out of scope. H2 rests on one non-Meridian quote. | brief UC5; `00-feature.md` |

## AI Eval Card (stub) for the state behaviour

| Field | Entry |
|---|---|
| Confidence | How a state is derived from signals is not in any input. TBD (technical and human choice). Until defined, the page makes no numeric confidence claim. |
| Threshold | Boundaries between "likely on the shelf", "not sure" and "unlikely" are not set. Human owns them (DM-5). |
| Refusal trigger | No state claim when: no count record exists, the count timestamp is missing, the signals disagree, or the feed is unavailable. In each case the page shows "not sure" (US-02, US-04, US-07). Count-age limit needs D-1. |
| Latency ceiling | `ASSUMPTION`: 200 ms added to product-page render. |
| Fallback | US-07: "not sure", no count, event logged. |
| Quality gate | Calibration measured as C1 on a golden set of store snapshots against pickup outcomes (D-4, D-5). Pass threshold not set. Human decides. |
| Governance | Kill switch returns the page to the flat count. Human owns thresholds and the go/no-go. Logging at store and SKU level only until SA-4 is closed. Wording reviewed by Design. |

## Dependencies (not stories)

| ID | Dependency | Needed for | Owner | Status |
|---|---|---|---|---|
| D-1 | Stock-count refresh frequency (SAP inventory sync) | Count-age rule (US-02, US-04, US-07) | Meridian data owner, not named | Unknown (brief stop-and-ask a) |
| D-2 | Signal rule: what counts as "disagree" and "unlikely" | US-02, US-03, US-05 | Human and technical lead, not named | Not defined |
| D-3 | Store-level signals feed | All states (US-01 to US-07) | Meridian, not named | Not in inputs |
| D-4 | Pickup outcome logging (cancel reason and pickup result) | O1, C1 | Meridian operations, not named | Not confirmed |
| D-5 | Golden set of store snapshots with pickup outcomes | Quality gate (C1) | QA, not named | Not built |
| D-6 | GDPR basis for any customer-level data | Lifts SA-4 | Legal, not named | Unverified (brief H3) |
| D-7 | Share of C&C cancellations that are stock-driven | O1 baseline | Meridian operations, not named | No sample (brief stop-and-ask b) |
| D-8 | Verification of Q1 and Q2 quotes | Evidence in persona file only | Research | Unverified (brief) |

Owners are not assigned in this document. The brief says the owner is to be named by Meridian.

## Out of scope

Reservation flow (reserve-and-hold, payment); home-delivery stock promises; store-associate tools (`00-feature.md`). Parked stories P-01 to P-05 are listed above with reasons.

## What I could not check

- No web search was run. Competitor behaviour (confidence displays) is not used in any AC.
- Q1 and Q2 are snippets. Their wording and reviewer are unconfirmed (brief, D-8).
- The state rules, count-age limit and signal definition are not in any input (SA-2). ACs that rely on them are untestable until set.
- The mechanism behind a state is not specified. The Eval Card stub does not assume one.
- No Meridian store locales or market list are given. Localisation NFR is a gap.
- The stock-driven share of cancellations is unknown (D-7), so O1's baseline is an upper bound.
- No customer or associate interview exists. Persona 2's post-reserve wait is not covered by any built story.

<!--
ASSUMPTIONS (confirm or edit; none is a fact):
- Target 7% to 4% for O1: the 4% is a provisional placeholder from 00-feature.md, not from the brief (SA-3).
- Pilot window of 8 weeks and the cut of 2 points: proposed in the brief, not accepted (SA-3).
- Working state labels "likely on the shelf", "not sure", "unlikely": from 02-personas-journey.md Need 2; exact copy is Design's.
- 200 ms added latency per story: no source; placeholder only.
- WCAG 2.2 AA as the accessibility level: no source; placeholder only.
- The source system for the 7% cancellation figure is not named in the inputs. OMS cancel reasons is a proposal (D-4).
- Display-only reading of US-05 (no reroute): PM agent's boundary choice; DM-4 decides.
- Logging at store and SKU level only: PM agent's conservative choice until D-6 is closed.
- Sources: 00-feature.md; opportunity-brief.md (P1, UC1 to UC6, Gates 1 to 6, stop-and-ask a to d, pilot target); 02-personas-journey.md (Persona 1 and 2, Need 1 to 3, Journey step 4).
-->
