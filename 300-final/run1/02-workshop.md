# Workshop plan: click-&-collect availability (Case A, Meridian)

Feature: AI availability assistant on the product page.
Inputs: `300-wide/00-jtbd-feasibility.md` (JTBD, conditions 1–4), `300-wide/01-journey-map.md` (steps 1–6, frustrations, HMW seeds).
PM/BA `06-prd.md`: not present. No PRD constraints were used.
Skeleton source: `modules/300-design/300-wide-katas.md`, K 3.W.3 (pre-built skeleton and fallback frustrations).

## 1. The one decision

> Do we show click-&-collect availability as a **confidence-stated estimate with a named fallback store**, or keep the binary **"Available now"** label, before the shopper reserves?

- Closes: how the label is worded and what the shopper sees before they reserve.
- Does not close: the AI Act class, pricing, loyalty, or whether to ship at all (Legal and go/no-go are separate, see section 7).
- Tag: decision wording is my draft [A], adapted from the K 3.W.3 example.

## 2. Decision owner

**Sarah Chen, Head of CX.** Owner, with one job: read one sentence aloud at the end, in the form
`Decision: [option chosen]. Because: [one reason].`

Where it comes from: the K 3.W.3 pre-built skeleton names her as decision-owner, and she is in the
Case A stakeholder table (`modules/001-reference-cases.md`, Case A, Stakeholders: wants one customer
identity, worries about in-store experience regression during rollout). I did not choose her. She still
has to accept the role.

## 3. Goals and tasks

| Type | Item | Who |
|---|---|---|
| Decide | Choose one option for the decision in section 1 | Owner |
| Decide | Agree the three frustrations are the ones the room will work on | Owner, with Retail Ops |
| Explore | Generate HMW questions from the frustrations (section 4) | All |
| Explore | Write 3 ideas per theme, unscored | All |
| Not in this session | Scoring, ranking, voting. Convergence by impact × effort happens in K 3.W.4 | — |

## 4. Frustrations and How-Might-We (10+, three themes)

Frustrations, from `01-journey-map.md` step 5 (pickup counter, emotion 1):

1. The shelf contradicts the label.
2. The store has no fix for today's need.
3. The shopper learns it last.

Emotion labels and scores are the journey map's [A] estimates (1 = very unhappy, 5 = very happy).
Each HMW names a journey step and an emotion, and no HMW names a feature.

### Theme A: The label promises more than the shelf (frustration 1)

| # | HMW | Step · emotion |
|---|---|---|
| A1 | HMW let the shopper see how sure we are that the item is on the shelf, before they reserve? | 2 Check · confident without a reason (3) |
| A2 | HMW keep the reservation honest when the shelf picture is 15–30 min old, so a committed shopper knows the label can be stale before they pay? | 3 Reserve · committed (3) |
| A3 | HMW make the age of the shelf picture visible at the moment of choice, so a confident shopper can judge how much to trust it? | 2 Check · confident without a reason (3) |
| A4 | HMW stop a firm answer from reading as a guarantee when the data is old? | 2 Check · confident without a reason (3) |

Ideas (unscored):
- A-i. Three state labels (for example: likely available / uncertain / not expected) with a "stock checked at" time.
- A-ii. Wording that says "estimate" in every state, with no unit count.
- A-iii. Show the age of the record next to the collection toggle.

### Theme B: No fix when the shopper is already there (frustration 2)

| # | HMW | Step · emotion |
|---|---|---|
| B1 | HMW give a shopper at the counter a way to get the item today, even when this store cannot give it? | 5 Collect · frustrated (1) |
| B2 | HMW make a missing item a recoverable moment, with the next-best store named before they leave the counter? | 5 Collect · frustrated (1) |
| B3 | HMW let a shopper on the way re-check the shelf picture, so the trip can change before it is wasted? | 4 Travel · invested (3) |
| B4 | HMW turn "we will contact you" at the counter into a next step the shopper can act on today? | 5 Collect · frustrated (1) |

Ideas (unscored):
- B-i. Name the next-best store with its own state, shown in the uncertain and not-expected states.
- B-ii. A re-check before leaving home, and a second check on the way.
- B-iii. Store staff can request a shelf check before the shopper arrives (ops question, see section 7).

### Theme C: The shopper learns it last (frustration 3)

| # | HMW | Step · emotion |
|---|---|---|
| C1 | HMW tell the shopper that the item has changed before they drive, not at the counter? | 4 Travel · invested (3) |
| C2 | HMW shorten the time between a stock change and the shopper hearing about it, so they do not have to chase? | 6 Resolve · annoyed (2) |
| C3 | HMW make the outcome after a miss plain and complete without the shopper asking for it? | 6 Resolve · annoyed (2) |
| C4 | HMW show a shopper at the moment of reserving what happens if the item is missing? | 3 Reserve · committed (3) |

Ideas (unscored):
- C-i. Notify the shopper if the state changes after they reserve.
- C-ii. Tell them about a changed state before they set off, with a next step.
- C-iii. Show the miss path (refund, next store, callback time) at the reserve step.

Totals: 12 HMW, 3 themes, 9 ideas. Ideas are unscored; judging belongs in K 3.W.4.

## 5. Timebox and participants

| Slot | Length | Content |
|---|---|---|
| Frame | 5 min | Read the decision in section 1 and the three frustrations |
| Diverge | 15 min | HMW review, then 3 ideas per theme |
| Converge | 10 min | Owner chooses one option and reads the sentence aloud. No votes |

Timeboxes are from the K 3.W.3 skeleton (5 / 15 / 10).

| Participant | Role | Source |
|---|---|---|
| Sarah Chen | Decision owner, Head of CX | Skeleton + stakeholder table |
| David Park | Head of Retail Ops | Skeleton + stakeholder table |
| Marco Rossi | Regional GM, Italy | Skeleton |
| Engineering lead | Name `TBD` [P] | Skeleton says "an engineering lead", no name given |

Out of scope (from the skeleton): pricing, loyalty.

## 6. Closing line template

`Decision: [option]. Because: [one reason from the room].`
The owner reads it aloud. If the owner cannot write this sentence, the decision is not closed; stop and re-check section 1.

## 7. Assumptions

- A1. Owner = Sarah Chen, taken from the K 3.W.3 skeleton and the Case A stakeholder table. I did not choose or invent her. She has not confirmed.
- A2. The decision wording in section 1 is my draft, adapted from the K 3.W.3 example. It is not agreed.
- A3. Journey steps and emotion scores come from `01-journey-map.md`. They are AI-drafted [A], not checked with shoppers. The step 5 drop-off is the redesign target.
- A4. The journey is the kata's supplied one, not a walked Meridian site. The Argos walk in the journey map is not used as Meridian evidence here.
- A5. Timeboxes (5 / 15 / 10) and the participant list come from the K 3.W.3 skeleton. The engineering lead is unnamed [P].
- A6. Ideas are unscored, so no ranking or vote is implied.
- A7. Out of scope for this room, my addition [A]: the AI Act class (open, Legal), stock sync latency change, and the go/no-go call on the feature. These are human decisions and not closed here.
- A8. Stop-and-ask: the feasibility gate in `00-jtbd-feasibility.md` still has two Conditional verdicts, with the AI Act class unconfirmed. The room can discuss the decision, but the decision should not be treated as launch-ready until that is resolved.

## What I could not check

- Meridian's own product page, trolley, or pickup flow. The journey is the kata's supplied one.
- Whether Sarah Chen accepts the owner role, and whether David Park and Marco Rossi can attend.
- The engineering lead's name.
- The AI Act class, with Legal.
- Whether SAP sync and store signals can support the "likely / uncertain / not expected" states. That is a feasibility question, not checked here.
- Whether the PM/BA PRD would change the decision or the frustrations. No `06-prd.md` exists.
- Real shopper emotion. The scores are estimates.
