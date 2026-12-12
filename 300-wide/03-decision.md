# K 3.W.3 → K 3.W.4 — Decision: graded confidence label on the product page

Case A — Meridian Retail Group, AI availability assistant (click-&-collect).
Consumes: `02-workshop.md` (9 ideas, one decision). Scores: `03-synthesis.xlsx`.
Source: `modules/300-design/300-wide-katas.md`, K 3.W.4. Status: draft, write mode. Scores are my estimates, not workshop votes (see Assumptions).

## Decision

**Replace the firm "Available now" label with a graded confidence label ("Likely in stock" / "Low chance" / "Check first") plus a "last checked N min ago" stamp next to the store name (idea I1 = A1 + A2). The UI never shows unit counts and never promises a hold.**

Ship it with four conditions from the fresh-session challenge (section 3). Without them the decision is not made.

**Owner: Sarah Chen, Head of Customer Experience.**

## 1. Ranked shortlist (impact × (6 − effort), higher is better)

| Rank | Idea | Impact | Effort | Priority | Type |
|---|---|---|---|---|---|
| 1 | I1 Graded label + "last checked" stamp | 4 | 2 | 16 | Quick win |
| 2 | I3 Next two nearest stores with confidence | 4 | 3 | 12 | Quick win (next) |
| 3 | I4 Ship-to-home on low confidence | 3 | 3 | 9 | Fill-in |
| 3 | I7 Missing-item message + alternative store | 3 | 3 | 9 | Fill-in |
| 5 | I5 "Check this for me" store confirmation | 4 | 4 | 8 | Big bet |
| 5 | I6 Hold only after store confirms | 4 | 4 | 8 | Big bet |
| 5 | I2 Colour band, no text | 2 | 2 | 8 | Fill-in |
| 8 | I8 Cancellation notice + coupon | 2 | 3 | 6 | Fill-in |

Score and decision agree: no override.

## 2. Why I1 over the runner-up

**Runner-up by score: I3 (nearest stores with confidence).** I1 wins because it fixes the cause the journey map found (a firm label with no doubt in it, step 2, H1) with the least new machinery, and I3 needs I1's confidence value to exist before it can rank stores. I3 is not a rival: it is the next release, and it answers H3 (no recovery path).

**The real alternative to this decision is I6 (hold only after a store confirms).** It removes false promises completely, but it pulls a store process and a SAP write path into the first release, and David Park's side of it is unverified. I6 stays a later big bet, to revisit if the calibration gate below fails.

## 3. Fresh-session challenge (kept as evidence)

Run in a fresh Haiku subagent given only the decision and Case A context, not my scoring. Question: "What would make this fail?". Its verdict: **revise**. The five failure modes and what I did with each:

| # | Failure mode | Result |
|---|---|---|
| 1 | Bands are not calibrated to pickup outcomes, so the change is cosmetic | **Accepted → condition C1** |
| 2 | "Last checked" shows sync time, not the SKU-store signal time, so it reads as confirmed | **Accepted → condition C2** |
| 3 | "Check first" shoppers still order and get cancelled at the counter | **Accepted → condition C3** (scope stays one release: handled by I3 next, not built here) |
| 4 | Hedged labels cut conversion or flood store phone lines | **Accepted → condition C4** |
| 5 | Wording is a misleading claim; bands differ across page, search, basket | **Partly accepted:** one shared band source goes into C2; the legal read stays open (AI Act class is an open item from K 3.W.1) |

The challenger also suggested "use a deterministic rule if the model does not beat it". Kept as the fallback in C1.

**Conditions on the decision**

- **C1 Calibration gate.** Before any UI work, back-test the bands on past click-&-collect orders: each band needs an observed pickup-success rate, and "Likely in stock" must clearly beat today's rate. Compare against a plain rule (SAP quantity, days since last stock movement). If the model does not beat the rule, ship the rule.
- **C2 Honest stamp.** "Last checked" shows the age of the stock signal for that SKU at that store, not the last sync time. One server-side band shared by product page, search and basket.
- **C3 Low band is not a dead end.** "Check first" gets a visible next step. First release: wording only ("ask the store before you travel"). The nearest-stores option (I3) follows as release 2.
- **C4 Guardrails and a stop rule.** A/B with click-&-collect conversion, store-contact rate and cancellations by band as guardrails. The stop thresholds are for Sarah Chen to set before launch.

## 4. Next step

K 3.W.5 (AI acceptance criteria) can start from the decision line above and conditions C1–C4. C1's thresholds go into the AI acceptance criteria.

## Assumptions and open points (confirm or edit)

- **A1. Scores are mine.** Impact and effort were scored by the tutor in write mode, not by workshop dot-votes or an engineering estimate. Re-score, at least I1, I3, I5, I6, before you defend this in a room.
- **A2. The workshop was not run** (open since K 3.W.3), so the decision line in `02-workshop.md` §8 is still blank. This file is the proposed decision, not the owner's recorded sentence.
- **A3. Sarah Chen as owner** comes from the kata skeleton and Case A (`modules/001-reference-cases.md`). The decision is not confirmed with her.
- **A4. The ~7% figure is non-Meridian** (journey map evidence tag). The challenger's "93% baseline" is derived from it; Meridian's real pickup-success rate is unknown.
- **A5. Effort 2 for I1** assumes the confidence value and a signal timestamp can be produced from the existing SAP sync. The engineering lead is unnamed and has not confirmed this.
- **A6. Challenge was a single Haiku pass.** One reviewer, one run; a human devil's advocate would likely find more (for example on Italian wording, per Marco Rossi's scope).
- **A7. Legal / AI Act class** is still open from K 3.W.1; C2's consistency point does not resolve it.
