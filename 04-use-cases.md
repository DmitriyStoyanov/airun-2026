---
case: A (Meridian Retail Group)
kata: 1.W.5
date: 2026-12-12
status: DRAFT (write mode). Scores are my first pass. Dmitry should re-score before K 1.W.6.
input: 03-research-audit.md (surviving pains), 01-context-brief.md, 02-primary-signal.md
web_check: Playwright, one DuckDuckGo HTML search, 2026-12-12. Result snippets only, vendor pages not opened.
---

## 0. Pains as they survived the audit (03-research-audit.md)

| # | Pain | Status after audit | Evidence |
|---|---|---|---|
| P1 | Stock truth gap between online and store | **Signalled** (not "Confirmed", audit #20) | Case input: about 7% of click & collect orders cancelled at pickup (#12). Q1 and Q3 are anecdotes from other retailers. The Decathlon teardown is unverified (#19). |
| P2 | A failed pickup is costly and has no recovery path | **Soft** (audit #13, #21) | Q2: "never told" (The Range, Trustpilot). Q3: the associate promises a callback. Nothing about Meridian staff. |
| P3 | Identity, consent and payment rules limit the fix | **A constraint to check, not a pain** (audit #14) | Only the PSD3/PSR date is sourced. No source ties it to stock accuracy. GDPR (H3) has no source. |

Because P3 is not a pain, it gets one use case only, and its value score is capped by that.

Case facts used for feasibility (all from `modules/001-reference-cases.md`, Case A, not external research):
- SAP ECC is the inventory ground truth, with a read-only sync to the new platform.
- Phase 1 (identity, cart, checkout) is being built now.
- Phase 2 (loyalty and cross-channel inventory) starts in month 8.
- There is no downtime window. Stores must keep selling.
- Retail Ops (David Park) worries about the cost of retraining store staff.

## 1. Generation and dedup

Eleven raw candidates were generated against P1-P3 (one classical, one generative, one agentic per pain where plausible). One dedup pass was run in the same session, so it is not an independent check.

- **Merged, near-duplicate:** "phantom-stock detector from sales and sync anomalies" went into #1.
- **Partial overlap, kept and flagged for you to resolve** (not auto-merged):
  - #1 vs #6. Both predict failure. #1 works per SKU and store, and answers "what do we show". #6 works per order, and answers "when do we intervene". I kept them apart. Merge them if you see one decision, not two.
  - #4 vs #5. #4 is orchestration and #5 is copy. Kept apart.

Survivors: ten.

## 2. Scored use cases

Value is 1-5 and is mostly evidence-based. Feasibility is 1-5 and includes the operational filter (data access, Phase timing, store workflow), not just "the model can do it".

| # | Use case | Type | Pain | V | F | V×F | Value rationale | Feasibility rationale |
|---|---|---|---|---:|---:|---:|---|---|
| 1 | Pickability score per SKU and store (probability that the shown stock is really collectable) | Classical ML | P1 | 5 | 3 | 15 | Goes straight at the ~7% cancellations (#12). Q1 and Q3 point the same way. | Needs SAP sync timestamps and store sales events. Cross-channel inventory only arrives in Phase 2. Cancellation history can serve as labels (assumption: it is recorded). |
| 2 | Confidence-aware availability message on product page and checkout ("likely here" / "we'll confirm before you travel") | Generative | P1 | 4 | 3 | 12 | Q1 shows a count presented as certain. H1 is only partly supported. | Needs a score as input (#1 or #6). Next.js front end is Phase 1 and later. The copy itself is easy. |
| 3 | Cycle-count dispatch agent (sends store staff to count the SKUs most likely to be phantom) | Agentic | P1 | 3 | **2** | 6 | Fixes the root cause. The benefit is slow and indirect. | Adds work for staff in 1,400 stores while Retail Ops worries about retraining cost. Needs a task channel into the store workflow. |
| 4 | Pre-pickup verification agent (before the customer travels, ask the store to confirm or hold the item, and tell the customer if it fails) | Agentic | P2 | 4 | **2** | 8 | Q2 "never told" and Q1 "cancelled after a few days" are both late-notice failures. | Needs a store-side confirm action in POS or a staff app. Stores must keep selling. Heavy change in a legacy POS landscape. |
| 5 | Failed-pickup notification and apology drafter | Generative | P2 | **2** | 5 | 10 | Q2's complaint is silence, not wording. A better message does not fix a failure that was never sent. | Any LLM can do it. |
| 6 | Order-level pickup-failure predictor (flags click & collect orders likely to fail, at order time and before pickup) | Classical ML | P2 | 4 | 4 | 16 | Moves the failure from the counter to before the trip. Fits both Q1 and Q2. | Historical cancelled orders are labels for a plain model on order data (assumption: reason codes exist). It does not wait for Phase 2 if it uses order-side features only. |
| 7 | Associate exception copilot (suggests recovery options at the counter) | Generative | P2 | 3 | 3 | 9 | H2 is unverified: no Meridian associate has been heard. Q3 shows only one non-Meridian associate. | Needs a surface in the POS or a device. 6 regional CRMs. |
| 8 | Alternate-store and substitute recommender | Agentic | P2 | 4 | **2** | 8 | Q3 shows "will contact me once it arrives" with no alternative offered. | **Circular:** it needs trustworthy stock at the other store, which is the problem itself. |
| 9 | Cancellation root-cause classifier (cancellation and complaint text → H1/H2/other, on Meridian's own data) | Generative | P1, P2 | 3 | 3 | 9 | Replaces public anecdotes with Meridian data. It tests the weakest evidence (H1, H2) before money goes into 1-8. | Depends on free-text or reason codes existing and being reachable in Snowflake (assumption, unchecked). |
| 10 | Consent-aware data and prompt gateway (PII redaction and purpose checks before data reaches any AI feature) | Classical rules + ML | P3 | **2** | 4 | 8 | An enabler, not a customer pain. Value is capped until H3 has a primary source. | Mature tooling exists (judgment, not checked). |

Score check: scores below 3 are 3F, 4F, 8F, 5V and 10V. Not everything is 4×4.

## 3. Top three, by V×F, after the commodity check

Ranking by V×F: #6 (16), #1 (15), #2 (12), #5 (10), #7 and #9 (9).

### Commodity check (question: multiple vendors, standardised, low switching cost?)

| # | Result | Basis |
|---|---|---|
| 1 | **Commodity. Out of the top three.** | A Playwright search for "phantom inventory detection retail AI" returned at least five vendors that market it as a product: RELEX (relexsolutions.com/resources/phantom-inventory/), Invent.ai (invent.ai/phantom-inventory), Leafio (leafio.ai), Ward (getward.ai), Infoveave (infoveave.com). **Tag: sourced as "vendors claim it", from search snippets and vendor marketing.** I did not open the pages and did not check prices or fit with Meridian's SAP set-up. |
| 6 | Not commodity so far | **Tag: unverified.** The same search did not surface a product for per-order click & collect failure prediction. One search is weak proof of absence. Re-check before the exec review. |
| 2 | Not commodity as copy and placement. The score under it is. | **Tag: unverified (judgment).** |
| 5 | Commodity (judgment, not checked) | Any chat model drafts this. |
| 10 | Commodity (judgment, not checked) | Standard PII tooling. |
| 7, 9 | Not checked | |

### Result

1. **#6 Order-level pickup-failure predictor** (16). Passes the check, provisionally.
2. **#2 Confidence-aware availability message** (12). Passes. Consume the score from #6 or from a bought #1.
3. **#9 Cancellation root-cause classifier** (9). #1 was swapped out as commodity, and #5 was skipped for the same reason. #9 ties with #7 on score. I chose #9 because it is cheap, it does not touch store workflow, and it tests the two hypotheses (H1, H2) that are least supported.

**Build-vs-buy note for K 1.W.6:** #1 is not dropped. It becomes a "buy and integrate" option that feeds #2 and #6. The canvas should say that out loud.

## 4. Assumptions and risks to confirm

- Cancellation records with reason codes, or free text, exist and can be read (drives #6 and #9 feasibility). **Ask Meridian Retail Ops or the data team.**
- Pain 2 and H2 rest on one review and one forum post from other retailers (audit #21). #4, #7 and #8 value scores inherit that weakness.
- The 03 cuts have not yet been propagated into 01 and 02 (audit §5). This file uses the audited versions of the pains, but 01 and 02 still say "Confirmed" on pain 1 and carry the stale PSD3 date.
- The #6 not-commodity result rests on one search.
- The dedup and scoring were done by the same model session that generated the ideas. A second opinion (your own re-score or a fresh session) would catch enthusiasm bias.
- Q1, Q2, Q3 and the 7% are the only evidence cited here. No new Meridian facts were invented.
