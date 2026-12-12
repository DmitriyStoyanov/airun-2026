# Opportunity brief: Meridian click & collect (Case A)

**Status:** DRAFT for human review. Date 2026-12-12. Inputs: 00-playground.md, 01-context-brief.md, 02-primary-signal.md. Tags: `sourced` (checked against a page or case input), `unverified` (snippet, untraced, or no source opened), `cut` (removed from the brief).

**Recommendation (not a decision):** test one pain, the failed pickup (P2), with a low-cost rules-first fix before any AI build. Fix the stock signal (P1) only after the stock-sync facts are confirmed. Leave P3 out of scope until a primary GDPR/PSD2 source is read. Go/no-go is escalated (see end).

## 1. Pains

| # | Pain | Tag and evidence | Rating |
|---|---|---|---|
| P1 | Online stock does not match store stock | Symptom: ~7% of C&C orders cancelled at pickup, from the case input (`sourced`, case fact). Cause: bare counts give false certainty. Q1 is a snippet (`unverified`). Decathlon shows bare counts of 1-2 units with no confidence signal (`sourced` observation, `signalled` inference). | Symptom sourced; cause signalled |
| P2 | A failed pickup has no recovery path, and cost lands on the customer and the associate | Q2 is a snippet (`unverified`). Q3 is read but is Kathmandu, Australia, 2023, outside the EU and the categories (`signalled`). Decathlon product and store pages show no hold or alternative (`sourced` observation). | Signalled |
| P3 | Cross-border identity, consent and payment rules limit the fix | GDPR and PSD2 SCA are named in the case input (`sourced`). PSD3/PSR timing (~Q2 2028) is from one summary page (`unverified`). No quote tests this pain. | Constraint sourced; impact unverified |

Hypotheses: H1 (binary stock labels cause false certainty) `signalled`. H2 (associates absorb refund and apology work) `signalled`, from one non-Meridian quote. H3 (GDPR limits identity data in AI prompts) `unverified`, no primary source opened.

Cut: "data-driven retailers grow 2.5x" (vendor claim, untraced). "+20% conversion, -15% overstock" (secondary, untraced). Decathlon pickups fail (not tested).

## 2. Use-case shortlist (value V x feasibility F, 1-5 each)

| # | Use case | Pain | V | F | V x F | Binding constraint (F) | No-AI baseline |
|---|---|---|---|---|---|---|---|
| UC1 | Stock-confidence band on the C&C listing (count age, units, velocity) | P1 | 4 | 3 | 12 | Stock-count refresh frequency (unconfirmed) | Bare count |
| UC2 | Hold store units at order time | P1 | 5 | 2 | 10 | Store/OMS integration (unchecked) | Order accepted on the count |
| UC3 | Cancellation-risk flag at order time, then reroute or message | P1+P2 | 4 | 3 | 12 | Stock accuracy data; GDPR basis (H3) | Cancel at pickup (7%) |
| UC4 | Automatic reroute to another store or ship-from-store on stock failure | P2 | 5 | 3 | 15 | OMS routing rules, store-to-store logistics | Cancel, then customer chases (Q2) |
| UC5 | Associate next-best-action and script for a failed pickup | P2 (H2) | 3 | 4 | 12 | Associate workload and policy (no interview) | Associate handles by hand (Q3) |
| UC6 | Proactive exception messages (out of stock, refund timing) | P2 | 4 | 5 | **20** | OMS event triggers; messaging consent | Customer chases (Q2) |
| UC7 | Store-level demand forecast for allocation | P1 (indirect) | 3 | 3 | 9 | Sales-history quality (unchecked) | Manual replenishment |
| UC8 | Count-vs-sales anomaly detection | P1 | 3 | 4 | 12 | POS and count feed access | Periodic manual counts |
| UC9 | Store-manager stock-accuracy dashboard | P1 | 3 | 4 | 12 | Data access | Spreadsheets |
| UC10 | Cross-channel customer view for order status | P3 | 3 | 1 | 3 | GDPR consent; PSD2 identity (unsourced) | Separate channel records |
| UC11 | SCA step optimisation for C&C payment | P3 | 2 | 2 | 4 | PSD2 in force until PSD3 applies (~2028, unverified) | Current SCA flow |
| UC12 | Associate assistant over stock and policy (retrieval) | P2 | 2 | 4 | 8 | Policy document availability | Phone or intranet |

**Top 3** (ranked by V x F; ties broken by V, then pain links). Commodity verdicts are provisional: a 3-vendor check needs web search, and I ran 0 searches, so every verdict below is `unverified`.

1. **UC6, 20.** Commodity: likely (order-notification features are standard in OMS and CX suites). Buy or configure, do not present as novel.
2. **UC4, 15.** Commodity: likely for rules-based routing in OMS suites. AI adds little here. Start rules-first.
3. **UC3, 12.** Not commodity (depends on Meridian's own stock accuracy). Feasibility rests on an unconfirmed constraint, so it is a stop-and-ask item.

## 3. ROI hypothesis (C&C cancellation recovery, revenue basis, $)

Formula: C&C revenue x cancel rate x recovery rate x gross margin. Labels: `case fact`, `test data`, `assumption`. No input is `test data`.

| Input | Pess. | Base | Opt. | Label |
|---|---|---|---|---|
| Group revenue $8.2B; digital 31% (digital ~$2.54B) | | | | case fact (digital derived) |
| Cancel rate at pickup | 7% | 7% | 7% | case fact (applied to C&C revenue as a proxy; order count not given) |
| C&C share of digital | 10% | 20% | 30% | assumption |
| Recovery rate (cancelled orders converted to sales) | 10% | 25% | 40% | assumption |
| Gross margin on recovered sales | 25% | 35% | 40% | assumption |
| Year-one build and run cost | $1.0M | $1.0M | $1.0M | assumption |

| Output | Pess. | Base | Opt. |
|---|---|---|---|
| C&C revenue | $254M | $508M | $763M |
| Cancelled revenue | $17.8M | $35.6M | $53.4M |
| Recovered revenue | $1.8M | $8.9M | $21.4M |
| Annual gross margin | $0.44M | $3.1M | $8.6M |
| Year-one net | -$0.56M | +$2.1M | +$7.5M |
| Payback | ~27 months | ~3.9 months | ~1.4 months |

**Payback driver:** recovery rate (4x range across scenarios), ahead of C&C share (3x) and margin (1.6x). Base-case payback inside year one needs recovery of at least ~8%. Every output above is a hypothesis built on assumptions, not a client fact.

## 4. Six-gate risk read

Four gates are the standard value, usability, feasibility and viability. Responsible AI is one gate. I split compliance out of it to make six.

| Gate | Rating | Read | Tag |
|---|---|---|---|
| 1. Value | Amber | The 7% exposure is real. Recovery share is unknown. | Symptom sourced; recovery assumption |
| 2. Usability | Amber | No associate interview. The journey is unobserved beyond one non-Meridian quote. | Signalled |
| 3. Feasibility | Red until checked | Stock-sync latency and OMS integration are unknown. UC3 and UC2 depend on them. | Unverified |
| 4. Viability | Amber | Base case pays back only if recovery is at least ~8%. | Assumption |
| 5. Responsible AI | Amber | Risk flags and messages use customer data. Refunds need human oversight. The GDPR basis is unverified (H3). | Unverified |
| 6. Compliance (GDPR, PSD2/PSD3) | Amber | Named by the case, no primary source read, PSD3 timing from one summary. | Unverified |

**Escalated, not decided:** problem selection (whether to fund C&C reliability over other problems); the ethical boundary (for example, no customer-level scoring that can deny service); the go/no-go at each stage gate; and any client commitment. Nothing here is a commitment.

**Stop-and-ask before sign-off:** (a) stock-sync frequency; (b) share of cancellations that are stock-driven (the canvas stop rule is below 60%, and no sample exists); (c) GDPR basis for messaging and identity matching; (d) whether Q1 and Q2 are verified.

**Pilot target (proposed):** cut C&C pickup cancellations by 2 points from the 7% baseline within 8 weeks, in one store cluster against a control cluster. Stop if there is no movement by week 8, or if recovery stays under 8%. Named check: owner to be named by Meridian (not assigned).

## What I could not check

- Q1 and Q2 are snippets. Wording, date and reviewer are unconfirmed. Trustpilot returned 403.
- No web search was run. Commodity verdicts, the S1 market statistics, the GDPR primary text and the PSD3 timeline (one source, and a second source gives a different date) are all unverified.
- No C&C order volume, average order value, margin, pilot cost or stock-sync data was provided. ROI is built on assumptions.
- The stock-driven share of cancellations is unknown.
- No associate or customer interviews. H2 is untested.
- Decathlon evidence is UK sports retail. The pickup was not tested. Q1 and Q2 are home goods; Q3 is outside Meridian's categories.
- "Cancelled at pickup" (case) and "cancelled after a few days" (Q1) may describe different events.
- Pain 3 has no signal from primary sources.
