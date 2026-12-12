# K 3.W.5 — AI-aware acceptance criteria: graded confidence label

Case A — Meridian Retail Group, AI availability assistant (click-&-collect).
Consumes: `03-decision.md` (decision I1 + conditions C1–C4). Source: `modules/300-design/300-wide-katas.md`, K 3.W.5.
Status: draft, write mode. **All numbers marked `[P]` are placeholders**, not Meridian data (see Assumptions).

## 1. User story

As a click-&-collect shopper, I want the product page to tell me how likely the item is to be waiting at my chosen store, and when that was last checked, so that I can decide whether to travel, pick another store, or ask the store first.

Scope is the decided change only: graded label + "last checked" stamp (I1). Nearest-stores (I3) and hold-after-confirm (I6) are out of this story.

## 2. Base AC (supplied by the kata, unchanged)

- AC1. WHEN a product has store stock data, THEN the product page shows an availability indicator per nearby store.
- AC2. WHEN no store within range has the item, THEN show "Not collectable nearby" + a delivery option.
- AC3. WHEN stock data is missing for a store, THEN omit that store (don't guess).
- AC4. WHEN the user taps a store, THEN show last-confirmed time + distance.

Note: AC3 (omit the store) and AI-AC2 below (show "Check first") cover different cases. AC3 applies when there is **no data at all** for the store; AI-AC2 applies when there is data but it is stale or the model cannot score it. See Assumption A4.

## 3. AI-specific AC

| # | Dimension | Clause (observable, with threshold) |
|---|---|---|
| AI-AC1 | Confidence | WHEN the server-side confidence score `c` for SKU × store is `c ≥ 0.85` `[P]`, THEN show **"Likely in stock"**; WHEN `0.50 ≤ c < 0.85` `[P]`, THEN show **"Low chance"**; WHEN `c < 0.50` `[P]`, THEN show **"Check first"**. The label is never "In stock" or "Available now". Band edges are set by the C1 back-test and frozen before UI work. |
| AI-AC2 | Refusal / fallback | WHEN the stock signal for that SKU at that store is older than 30 min `[P]`, OR no score can be produced, THEN show **"Check first"** with the text "Ask the store before you travel" and the store phone number, and show no green or positive state. For the "Check first" band the same next-step text appears (C3). |
| AI-AC3 | Latency | The label and stamp resolve within 1.5 s at p95 `[P]`. Until then show a skeleton placeholder, not a stale label. At a 4 s timeout `[P]` show the AI-AC2 fallback state. |
| AI-AC4 | Disclosure | Every label carries the line "Estimate, not a guarantee". The stamp reads "last checked N min ago", where N is the age of the stock signal for **that SKU at that store**, not the last sync time (C2). Tapping the label shows the signal age in minutes and the sentence "We can't hold this item for you." |
| AI-AC5 | Feedback | WHEN the shopper reaches the pickup-confirmation screen, THEN show "Was the item there?" (yes / no). A "no" is logged with store ID, SKU, shown band, shown `c`, signal age and timestamp. Report rate and per-band pickup-success rate are visible in the dashboard within 24 h `[P]`. |
| AI-AC6 | Negative AC | The UI MUST NOT: show "In stock", "Available now" or any green positive state in the "Low chance" or "Check first" bands; state a unit count; promise or imply a guaranteed hold; show different bands for the same SKU × store on product page, search and basket (one server-side band, C2). Violation of any of these is a release blocker. |

## 4. Test hints (so QA can falsify each clause)

| Clause | Falsifying test |
|---|---|
| AI-AC1 | Feed `c` = 0.84 / 0.85 / 0.49 / 0.50 `[P]`; assert exact label per band and no forbidden string anywhere on the page. |
| AI-AC2 | Set signal age to 29 / 31 min `[P]` and a missing score; assert fallback text, phone number, no positive state. |
| AI-AC3 | Throttle the scoring call to 1.4 s / 1.6 s / 4.1 s `[P]`; assert label, skeleton, fallback respectively. p95 from load test, not a single run. |
| AI-AC4 | Assert the disclosure line on every band; set sync time ≠ signal time and assert the stamp uses signal time. |
| AI-AC5 | Complete a pickup; assert prompt appears and a "no" writes all six fields. |
| AI-AC6 | String and DOM scan on all three pages (product, search, basket) for forbidden labels and digits next to stock; compare band for the same SKU × store across pages. |

## 5. Traceability to the decision

| Decision item | Where it lands |
|---|---|
| I1 graded label + stamp | AI-AC1, AI-AC4 |
| C1 calibration gate | AI-AC1 (band edges come from the back-test; if the model does not beat the rule, the same bands run on the rule) |
| C2 honest stamp, one band source | AI-AC4, AI-AC6 |
| C3 low band is not a dead end | AI-AC2 |
| C4 guardrails and stop rule | AI-AC5 supplies the per-band data; conversion, store-contact rate and cancellation guardrails and the stop thresholds stay with Sarah Chen and are not AC |

## Assumptions and open points (confirm or edit)

- **A1. Every `[P]` number is a placeholder.** The 0.85 / 0.50 band edges, 30 min staleness, 1.5 s / 4 s latency, 24 h report window are my starting values. The band edges must come from the C1 back-test on past orders; staleness from what the SAP sync can actually deliver (Case A says 15–30 min stale, `00-jtbd-feasibility.md`).
- **A2. Label strings are English drafts.** Final wording, translation and the legal read (AI Act class, open since K 3.W.1) are not done. Italian and other markets need their own review.
- **A3. "Signal age for that SKU at that store"** (AI-AC4) assumes engineering can expose it. This is the same unconfirmed assumption as A5 in `03-decision.md`; the engineering lead is unnamed.
- **A4. AC3 vs AI-AC2 overlap.** I read "no data at all" as omit and "data but stale or unscorable" as "Check first". If product wants stores with no data shown too, AC3 changes, not the AI-AC.
- **A5. Scope.** Phone number in AI-AC2 assumes store phone data exists per store; not verified.
- **A6. Not run through Three-Amigos** (Product/BA, Engineering, QA) and not pressure-tested by a fresh AI session. Both are still open; the kata's optional step.
- **A7. Source of unit-count ban** (AI-AC6) comes from the decision ("never shows unit counts") and the JTBD condition, not from a stakeholder statement.
