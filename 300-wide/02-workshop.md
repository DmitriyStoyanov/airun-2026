# K 3.W.3 — Workshop plan: availability label on the product page

Case A — Meridian Retail Group. Feature: AI availability assistant on the product page (click-&-collect).
Consumes: `01-journey-map.md` (drop-off at step 5, cause at step 2), `01-heuristics.md` (H1, H2, H3), `00-jtbd-feasibility.md` (conditions 1–2).
Source: `modules/300-design/300-wide-katas.md`, K 3.W.3; theory `300-wide-theory.md` (anti-pattern "Workshop with missing decision", Block 2 HMW rule).
Status: draft, write mode. Participants, owner and the room are taken from Case A and the kata skeleton, not confirmed with real people (see Assumptions).

## 1. The one decision

> **Do we show the shopper an estimated availability with a confidence cue on the product page, or do we keep today's firm "Available now" label until a store confirms the item?**

Why this decision and not another: the journey map puts the cause at step 2 (a firm label with no doubt in it) and the pain at step 5 (the counter). H1 in the heuristic review points at the same label. The decision is binary enough to close in one room, and it is the call that K 3.W.5 (AI acceptance criteria) cannot start without.

Closed means: the owner writes one sentence, reads it aloud, the facilitator records it (theory anti-pattern fix). If the sentence is missing at minute 30, the session is extended or rescheduled, not left as "we aligned".

## 2. Decision owner

**Sarah Chen, Head of Customer Experience** (Case A stakeholder; owns the shopper-facing surface). She decides. Others advise.

## 3. Goals and tasks: decide vs explore

| Type | Item | Who weighs in |
|---|---|---|
| **Decide** | Show an estimate with a confidence cue, or keep the firm label until a store confirms | Sarah Chen decides |
| **Decide** | The one fallback the shopper gets when confidence is low (named, one line) | Sarah Chen, after Retail Ops input |
| **Explore** | How the confidence is worded and shown | CX, engineering lead |
| **Explore** | What a store can realistically confirm and when | David Park |
| **Explore** | Whether the cue reads the same in Italian and in other markets | Marco Rossi |
| **Explore** | Other fallbacks (kept as ideas, not decided here) | all |

Carried-in constraints (not up for debate in this room): no customer identity or order history in the AI path; the UI never promises units or a hold, because SAP data is 15–30 min stale (K 3.W.1 conditions 1–2).

## 4. Timeboxes (30 min)

| Block | Time | What happens |
|---|---|---|
| Frame | 5 min | Read the decision aloud. Show journey map step 5 with the Q3 quote and the ~7% figure. State the two carried-in constraints. |
| Diverge | 15 min | Silent HMW writing 5 min, cluster into 3 themes 3 min, 3 ideas per theme 7 min. No judging. |
| Converge | 10 min | Each participant dot-votes ideas on impact and effort. The owner states the decision in one sentence. Facilitator records it and the owner of the next step. |

Scoring itself happens in K 3.W.4. This workshop closes the *decision*; the matrix picks the *change* inside it.

## 5. Participants

| Person | Role | Why in the room |
|---|---|---|
| Sarah Chen | Head of CX, decision owner | Owns the product page and the shopper promise |
| David Park | Head of Retail Ops | Knows what stores can confirm and what a store task costs. Trusts test plans more than promises (Case A), so bring the Q3 quote and the ~7%, not opinions |
| Marco Rossi | Regional GM, Italy | Local wording and market behaviour; speaks for stores in a second language |
| Engineering lead (name TBD) | Feasibility | Can say what the SAP sync allows a confidence signal to be |
| Facilitator (the learner) | Runs the clock, records the decision | Does not vote |

Not invited: Legal (the AI Act class question is an open item, tracked outside this room), store associates (out of scope since K 3.W.1).

**Out of scope:** pricing, loyalty, promo banner and label consistency (H4, H5 from the heuristic review: real, unrelated to availability).

## 6. How-Might-We questions (10, clustered into 3 themes)

Each question names a shopper moment, not a feature. Source step in brackets.

**Theme A: Honesty before the reserve (steps 2–3)**

1. HMW let the shopper see how sure we are that the item is on the shelf, before they reserve? [2, H1]
2. HMW show how fresh the stock reading is without the shopper doing arithmetic? [2, H1]
3. HMW stop a store the shopper did not pick from sounding like a promise? [2, H2]
4. HMW keep the reservation honest when the data is 15–30 min old? [3, condition 2]

**Theme B: A way out before the drive (steps 4–5)**

5. HMW give the shopper a next-best option at the moment confidence is low, not after the counter? [3–5, H3]
6. HMW warn the shopper before they arrive if the shelf picture changes after they reserve? [4]
7. HMW make a missing item a recoverable moment at the counter, not a dead end? [5]

**Theme C: Trust after the decision (steps 5–6)**

8. HMW tell the shopper plainly and early that an order is cancelled, instead of after they chase? [6, Q2]
9. HMW make a refund feel like part of solving today's need and not only the money? [6]
10. HMW make a confirmed item feel reliable when the shopper has been burned before? [6, Q1]

Quality check (theory Block 2): no question names a widget; each can be answered several ways. Q3 (the 7%) and Q1/Q2 verbatims are non-Meridian, per the journey map's evidence tags.

## 7. Three ideas per theme (diverge only, no judging)

| Theme | Idea | One line |
|---|---|---|
| A. Honesty before the reserve | A1 | A graded label ("Likely in stock", "Low chance", "Check first") replaces the binary "Available now" |
| | A2 | A "last checked 12 min ago" stamp next to the store name |
| | A3 | The page shows the stock reading's age as a colour or icon band, no text |
| B. A way out before the drive | B1 | Show the next two nearest stores with their confidence beside the chosen one |
| | B2 | Offer ship-to-home when the local read is low |
| | B3 | A "check this for me" request that a store confirms before the shopper leaves |
| C. Trust after the decision | C1 | A message the moment a store marks the item missing, with a one-tap alternative store |
| | C2 | Hold only after a store confirms the unit, with the confirmed time shown |
| | C3 | A cancellation notice that names the reason and offers a coupon or a rebook |

Ideas are written to be judged later. Impact × effort scoring is K 3.W.4. Two ideas may conflict (A1 vs C2); that is fine at this stage.

## 8. Decision line for the facilitator to fill in

```text
Decision (owner's own words, one sentence):  ______________________________
Owner of the next step:                     ______________________________
Date to review:                             ______________________________
```

<!--
ASSUMPTIONS AND OPEN POINTS (confirm or edit):
- A1. Decision owner and participants are the Case A stakeholders (Sarah Chen, David Park, Marco Rossi) from the kata skeleton and `modules/001-reference-cases.md`. I did not check that the real room would be these people; the engineering lead is unnamed.
- A2. The decision wording is mine, framed from journey step 2 and H1. It is close to the kata's example because the evidence points the same way; you may prefer a different call (for example, "which fallback do we ship first?").
- A3. The workshop was prepared only, not run. No participants, no votes, no recorded decision; section 8 is blank on purpose. The kata's Fallback allows running it solo with AI, which I did not do.
- A4. HMWs and ideas were drafted by me. Per the theory they need a human check that each question names a real shopper moment. Q1/Q2/Q3 evidence is non-Meridian (journey map tags).
- A5. The 30-minute total (5+15+10) comes from the kata skeleton, not a Meridian calendar.
- A6. Idea B3 and C1 assume stores can act on a request or a missing-item flag in minutes. David Park's side of this is unverified (same open point as 100/200 katas).
- A7. Legal is left out of the room on purpose; the AI Act class is still open from K 3.W.1.
-->
