---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
kata: 2.W.5
consumes_from: 02-personas-journey.md, 01-vision.md, 03-competitors.md
date: 2026-12-12
status: DRAFT (write mode). All numbers and label strings are placeholders to confirm with the owner. Adversary pass done in a fresh Haiku subagent (see §5).
---

# Stories and acceptance criteria — AI availability assistant

Scope as in `00-feature.md` and `01-vision.md` v1: three states per chosen store (*likely on the shelf* / *not sure* / *unlikely*), nearest-likely-store offer. **Out of scope:** reservation/payment flow, home delivery, store-associate tools, fixing stock records.

## 1. Stories (10)

**Build in this feature (S1–S6)**

| ID | Story | Persona / need |
|---|---|---|
| S1 | As a click-&-collect shopper, I want to see on the product page whether the item is likely, not sure, or unlikely to be on the shelf at my chosen store, with a one-line reason (e.g. "stock data is 6 h old"), so that I do not travel for nothing. | P1, need 1 |
| S2 | As a click-&-collect shopper, I want the nearest store where the item is likely on the shelf offered when my store is "not sure" or "unlikely", so that I can switch instead of giving up. | P1, need 2 |
| S3 | As a click-&-collect shopper, I want the page to say honestly when availability cannot be assessed, so that I am not shown a firm "in stock" nobody checked. | P1, need 1 |
| S4 | As a click-&-collect shopper, I want a visible note at the reserve button when the state is "not sure" or "unlikely", so that I reserve knowing the risk. | P1, need 2 |
| S5 | As a product owner, I want pilot and holdout stores assigned, with holdout stores seeing the current page, so that the drop in "item not found" cancellations is attributable (`01-vision.md` v1). | metric |
| S6 | As a product owner, I want views per state, fallback rate and sync age reported per country cluster, so that I can see whether "not sure" fires too often and catch a silent outage. | guardrails |

**Not built here, tracked (S7–S10)**

| ID | Item | Why it is outside |
|---|---|---|
| S7 | As an order-and-wait shopper, I want to be told early and plainly when my order cannot be fulfilled. | Touches the reservation flow (out of scope in `00-feature.md`). Persona 2, need 3. **Not in this release**; separate feature. |
| S8 | **Dependency:** associates record "item not found" as a distinct cancel reason. | Store-associate tooling is out of scope. The metric depends on it. Owner and date: to be named (ASSUMPTION: Meridian store ops). |
| S9 | **Dependency:** inventory sync and store signals have a defined owner, timestamp and freshness SLA. | Input data, not a shopper story. Owner and SLA: to be named. |
| S10 | **Launch prerequisite:** a golden set of item/store cases with known shelf outcomes, owned by QA, used for the Eval Card quality threshold. | QA task, not a user story. |

## 2. Acceptance criteria (Gherkin) — top four

Label strings are English placeholders; localisation per market is an NFR on every story below.

### S1 — state before reserve

```gherkin
Scenario: likely
  Given a shopper has chosen store X for an item
  And the assistant rates the item "likely" at store X
  When the product page loads
  Then the page shows "Likely on the shelf" for store X above the reserve button
  And a one-line reason is shown

Scenario: not sure
  Given the assistant rates the item "not sure" at store X
  When the product page loads
  Then the page shows "Not sure it is on the shelf" for store X

Scenario: unlikely
  Given the assistant rates the item "unlikely" at store X
  When the product page loads
  Then the page shows "Unlikely to be on the shelf" for store X

Scenario: boundary scores
  Given the Eval Card thresholds (section 3)
  When the score is exactly 0.85, then the state is "likely"
  And when the score is exactly 0.50, then the state is "not sure"
  And when the score is 0.4999, then the state is "unlikely"

Scenario: ERROR PATH, no store chosen
  Given the shopper has not chosen a store
  When the product page loads
  Then no state is shown
  And the page prompts the shopper to choose a store
```

NFR (S1): the state is conveyed by text, not colour alone, and is announced by screen readers; the state and reason render in the shopper's market language; the assistant adds no more than the Eval Card latency ceiling; each shown state is logged (store, item, state, score, timestamp) without personal data, so it can later be compared with the pickup outcome.

### S2 — next-best store

```gherkin
Scenario: offer a better store
  Given the state at the chosen store is "not sure" or "unlikely"
  And at least one store within 20 km of the chosen store is rated "likely" with fresh data
  When the page shows the state
  Then the page offers the nearest such store (by straight-line distance, ties broken alphabetically)
  And one action switches to it and shows that store's own state

Scenario: ERROR PATH, no store qualifies
  Given no store within 20 km is rated "likely"
  When the page shows the state
  Then no alternative is offered
  And the page shows "No nearby store is likely to have it"

Scenario: ERROR PATH, offered store cannot be assessed
  Given a candidate store has no sync inside the freshness window
  Then it is not offered
```

NFR (S2): "nearest" uses the chosen store's location, not the shopper's device location, so no location permission or precise-location logging is needed (ASSUMPTION, confirm with privacy); the offer adds no more than the Eval Card latency ceiling.

### S3 — cannot assess

```gherkin
Scenario: assistant fails
  Given the assistant times out, returns an error or returns a malformed answer
  When the product page loads
  Then the page does not show "Likely on the shelf"
  And it shows "Availability not confirmed for this store"
  And the rest of the page renders normally

Scenario: ERROR PATH, stale or missing data (refusal trigger)
  Given the store has no inventory sync in the last 24 h, or no store signals
  When the product page loads
  Then the page shows "Availability not confirmed for this store"
  And no alternative store is offered from that store's data

Scenario: precedence
  Given both "not sure" and "not confirmed" could apply
  Then "not confirmed" wins and "not sure" is not shown
```

NFR (S3): the page never blocks on the assistant (hard timeout = latency ceiling); fallback rate is logged and alerts above an agreed level (S6); a kill switch turns the whole feature off to the current page.

### S4 — note at reserve

```gherkin
Scenario: note on risky state
  Given the state at the chosen store is "not sure" or "unlikely"
  When the shopper views the reserve button
  Then the text "This item may not be on the shelf. Check another store?" appears directly above the button
  And the reserve button stays enabled

Scenario: no note on likely
  Given the state is "likely"
  Then no note is shown

Scenario: ERROR PATH, state is "not confirmed"
  Given the state is "Availability not confirmed"
  Then the note reads "We could not check this store. It may not be on the shelf."
```

NFR (S4): the note is programmatically associated with the reserve button and read out by screen readers; it does not change the reserve flow itself (out of scope).

### S5 and S6 — acceptance metrics, not Gherkin

- S5: stores are assigned to pilot or holdout once, before launch; holdout shoppers see the current page and no state; baseline = 3 months before launch (`01-vision.md` v1).
- S6: a weekly report shows, per country cluster, share of views per state, fallback rate and sync age; the thresholds for "not sure" share and fallback rate are to be set with the owner.

## 3. AI Eval Card stub — state assignment (S1)

| Field | Value (all ASSUMPTION unless stated) |
|---|---|
| Confidence | calibrated probability that the item is found at pickup; calibration checked on the golden set (S10) before launch |
| Threshold | "likely" if score >= 0.85; "not sure" if 0.50 <= score < 0.85; "unlikely" if score < 0.50 |
| Refusal trigger | no inventory sync for the store in the last 24 h, or no store signals → "not confirmed" (S3). "Store signals" = recent sales, associate "not found" tags, hold/pick events; confirm which exist (`03-competitors.md`) |
| Latency ceiling | 300 ms p95 added server-side to page load; on breach, fall back to S3 |
| Fallback | "Availability not confirmed"; never "likely"; never an alternative-store offer from unassessed stores |
| Quality threshold | of items rated "likely", >= 90% found at pickup on the golden set; also report the "unlikely" miss rate (items rated "unlikely" that were in fact on the shelf); report per country cluster; golden-set size to be set with QA |
| Governance | model/prompt version recorded with each logged state; kill switch; rollback if "likely" precision drops below the threshold in the pilot |

## 4. What this leaves open

- S7 (early cancellation notice) is parked as a separate feature unless the owner widens the scope.
- S8 and S9 need named owners and dates, or the success metric and the refusal rule cannot work.
- Coverage of other stores for S2 depends on how many stores have fresh data. Unknown.

## 5. Adversary pass (fresh session)

A Haiku subagent with only the v0 stories (no project files) named about 35 gaps. What changed in the stories:

- **Accepted:** missing "not sure" display and boundary scores; no-store and no-alternative paths; stale offered store; unfixed note text and "unlikely" at reserve; "not confirmed" at reserve; accessibility, localisation, observability and kill switch NFRs; overlapping 0.50 threshold; undefined "confidence" and "store signals"; recall-side quality metric; model version and rollback.
- **Reshaped:** S5/S6/S7/S10 from v0 were not shopper stories. Now S5 and S6 are acceptance metrics, the "reason" line moved into S1, and the dependencies and the QA task are listed in their own table (S8–S10).
- **Not accepted:** the claim that the 6 h example conflicts with the 24 h refusal rule. 6 h is inside the window, so both can hold. Also not added: separate stories for an ops runbook and a privacy review. They are covered as NFRs and need real owners.
- **Location:** the critic asked for a consent path for device location. I avoided the problem by measuring "nearest" from the chosen store. This is an assumption to confirm.

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- Thresholds 0.85 / 0.50, 24 h freshness, 300 ms p95, 90% precision, 20 km radius, and all label strings are placeholders, not from the brief.
- "Store signals" and the existence of an "item not found" cancel reason are unverified for Meridian.
- Pilot/holdout display (holdout sees the current page) is my proposal.
- Persona 2 need 3 is parked as S7; remove or promote it if you widen scope.
- The critique ran on a subagent without project context; I judged which points to accept.
- Sources: modules/200-pm-ba/200-wide-katas.md, K 2.W.5; modules/000-glossary.md (User story, Gherkin, AI Eval Card, NFR); modules/001-reference-cases.md, Case A; 200-wide/00-03.
-->
