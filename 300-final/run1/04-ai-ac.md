# AI acceptance criteria: click-&-collect availability assistant (Case A, Meridian)

Feature: AI availability assistant on the product page.
Inputs: `300-wide/00-jtbd-feasibility.md` (conditions 1–4, must-not line), `300-wide/01-journey-map.md` (step 5 target), `02-workshop.md` (decision in section 1).
Status: draft. Thresholds marked `[P]` are placeholders for the decision owner to set. Clauses are not testable until those are filled.

Tags: `[B]` = Meridian brief (K 3.W.1 input). `[P]` = placeholder, no input gives it. `[A]` = my assumption.

## Clauses

### AC-1 Confidence

- **Rule:** every answer for a store shows exactly one state label from the set: `Likely available`, `Uncertain`, `Not expected`.
- **Observable condition:** for each test record, the rendered answer contains exactly one of the three labels. Band edges are a function of record age and stock signal, and each band edge is `[P]`.
- **Pass:** 100% of `[P: N]` test records produce one label. 0 answers show a unit count.
- **Source:** feasibility condition 2 (confidence state, never a guarantee). Stock data 15–30 min stale `[B]`.

### AC-2 Refusal / fallback

- **Rule:** if the stock record is older than `[P: max age in minutes]`, or the store has no stock signal, the answer is `Uncertain` (or `Not expected`) and never `Likely available`. The answer names a fallback store with its own state, or says that no fallback is available. It never offers a hold.
- **Observable condition:** the stale and no-signal test cases show the fallback block (or the "no fallback" line) and no positive label.
- **Pass:** 100% of `[P: N]` stale or no-signal cases carry the fallback block or the "no fallback" line. 0 show `Likely available`.
- **Source:** feasibility condition 2 (a fallback). The journey map step 5 HMW (next-best store). The 15–30 min window `[B]` is an input, but the age threshold is `[P]`, because setting a guardrail threshold is the owner's call.

### AC-3 Latency

- **Rule:** after a shopper opens the collection toggle, the state answer is visible within `[P: 2 s]` at p95, measured at the client, over `[P: N]` requests under `[P: load profile]`.
- **Observable condition:** the timer starts at the toggle click and ends when the label text is in the DOM.
- **Pass:** p95 ≤ `[P: 2 s]` over `[P: N]` requests.
- **Rule note:** speed is never bought by hiding the record age. AC-4 still applies in the fast path.
- **Source:** no input gives a latency target. Every number here is `[P]`.

### AC-4 Disclosure

- **Rule:** every state answer shows (a) that it is an automated estimate, in the label text or next to it, and (b) the time the stock record was last synced, as `Stock checked at [HH:MM]`.
- **Observable condition:** both (a) and (b) are present as text in the rendered answer for every state.
- **Pass:** 100% of `[P: N]` answers contain both. 0 answers show a state without a timestamp.
- **Source:** feasibility condition 2. The stock sync is 15–30 min stale `[B]`, so the timestamp is what lets the shopper judge the claim.

### AC-5 Feedback

- **Rule:** every state answer carries a feedback control with two choices, `It was there` and `It wasn't there`. Each choice creates one record with: store id, item id, state shown, record age, timestamp. The record holds no customer identity and no order history.
- **Observable condition:** the control is present on every answer. A test submission creates one record with exactly those fields.
- **Pass:** 100% of `[P: N]` answers carry the control. 1 record per submission, 0 customer fields.
- **Outcome target:** share of pickups where the shelf matched the state shown. Baseline: ~7% of click-&-collect orders cancelled at pickup `[B]`. The target is `[P]`.
- **Source:** feasibility condition 1 (no identity in AI inputs). The 7% figure `[B]`. Whether reports feed back into stock is `[A]`.

### AC-6 Negative (must NOT)

The assistant must NOT:

1. Show `In stock`, `Available now`, `Reserved`, or any unit count in an `Uncertain` or `Not expected` state.
2. Promise a hold or a reservation of stock in any state.
3. Send customer identity or order history to the AI, including in test fixtures.
4. Show a personalised line such as "your store" before the GDPR/CCPA row is re-run (feasibility condition 4).
5. Return any state for a store whose record is missing.

- **Observable condition:** a set of `[P: N]` adversarial cases, with at least `[P: N]` low-band cases, is run against the answers. A check on the outbound AI payload finds no customer fields.
- **Pass:** 0 failures across all adversarial cases.
- **Source:** feasibility "Must NOT" line (no "In stock" in low bands, no unit count, no promised hold) and conditions 1 and 4 from `00-jtbd-feasibility.md`.

## Assumptions

- A1. The three state labels in AC-1 are my draft. The owner chooses the wording.
- A2. Every threshold, latency value, sample size and load profile is `[P]`. None comes from the inputs. The only numbers taken from inputs are the 15–30 min sync window and the ~7% cancellation rate, both from the brief `[B]`.
- A3. The fallback in AC-2 is "next-best store". The inputs do not say which stores are candidates. This comes from the journey map step 5 HMW.
- A4. AC-4's disclosure wording may need Legal review. The AI Act class is open, and it may change the required wording (feasibility condition 3).
- A5. AC-5 assumes reports can be stored per store and per item. Whether they can feed the stock signal is `[A]`.
- A6. Condition 3 (AI Act class, open) is carried as a stop-and-ask: do not launch on these clauses until Legal confirms the class.

## What I could not check

- The AI Act class (open item in `00-jtbd-feasibility.md`). Legal, Asha Sundaram, has not confirmed it.
- Whether SAP sync and store signals can produce the three states in AC-1, or whether record age is available per store.
- Any latency, load or sample-size number. All are placeholders.
- The Meridian product page, trolley and pickup flow. The journey is the kata's supplied one.
- Whether personalisation is planned, which would trigger the GDPR/CCPA re-run in AC-6.
- Whether the owner (Sarah Chen, per `02-workshop.md`) has agreed the labels and thresholds.
- No `06-prd.md` exists, so no PRD requirement was checked against these clauses.
