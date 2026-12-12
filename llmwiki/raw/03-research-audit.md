---
case: A (Meridian Retail Group)
kata: 1.W.4
date: 2026-12-12
status: DRAFT (write mode). Sources opened with Playwright on 2026-12-12; adversarial pass reconciled in section 4.
input: 00-playground.md, 01-context-brief.md, 02-primary-signal.md
tags: sourced = source exists and says this | unverified = no checkable source or inference | cut = dead, misattributed, stale or contradicted
---

## 1. Trust ledger

| # | Load-bearing claim (from) | What I opened | Tag | Reason |
|---|---|---|---|---|
| 1 | 73% of consumers expect digital/physical consistency (brief, S1) | S1 page text | **sourced** | Page says it and names Salesforce. The Salesforce original was not opened, so this is "S1 says Salesforce says". |
| 2 | Data-driven retailers grow 2.5x faster (brief, S1) | S1 page text | **unverified** | The sentence is on the page with no study, author or date behind it. |
| 3 | "...with real-time centralisation of customer, transaction and supply-chain flows" (brief, S1) | S1 page text | **cut** | Not on the page. The brief added it to the 2.5x claim. Misattributed. |
| 4 | First AI adopters see +20% conversion, -15% overstock (brief, S1) | S1 page text | **unverified** | On the page, but no source named. The brief said "original study not opened"; in fact none is cited at all. |
| 5 | Decathlon UK FY2025: turnover £285.5m (+9.6%), online +28.3% to £85m, loss £16.7m to £4.2m (brief, S2) | S2 page, 26 Jun 2026 | **sourced** | All figures match. |
| 6 | Decathlon upgraded delivery and click & collect, closed six underperforming stores to fund omnichannel (brief, S2) | S2 page | **sourced** | Matches. Correction: the closures date "from late 2024", not FY2025 only. |
| 7 | Decathlon UK first 5 months 2026: omnichannel +12%, online/marketplace +25%, LFL +3.83% (brief, S2) | S2 page | **sourced** | Matches. |
| 8 | PSD3/PSR proposed 28 Jun 2023, agreed texts published 23 Apr 2026 (brief, S3) | S3 page (Freshfields, dated 4 May 2026) | **sourced** | Matches. The post date is shown after all: 4 May 2026. |
| 9 | OJ publication "expected Jun/Jul 2026, may slip to Sep" (brief, S3) | S3 page + Legance (3 Nov 2026) | **cut** | S3 says it, but it is stale. Legance: the Council adopted its first-reading position on 29 Oct 2026; Parliament's second reading, signature and OJ publication are still pending. |
| 10 | "Applies roughly Q2 2028 at the earliest" (brief, derived from 9) | arithmetic | **cut** | Built on the stale date in 9. Publication cannot be earlier than Dec 2026, so +21 months lands around Sep 2028 or later (my derivation, not a source quote). |
| 11 | New rules apply 21 months after publication (brief, S3) | S3 + Legance | **sourced** | Freshfields says "after publication". Legance says "after entry into force". Same order of magnitude, wording differs. |
| 12 | About 7% of click & collect orders are cancelled at pickup (brief, playground) | 00-playground.md | **sourced** | Case input, not external research. Label it that way everywhere. |
| 13 | Pain 2: failed pickup costs more because Decathlon invests in C&C (brief) | S2 | **unverified** | An inference. S2 credits price cuts and a focused commercial strategy first; C&C is one item on the list. No source ties C&C to failed-pickup cost. Also, "direct competitor-type retailer" is a label no source supports (UK sports retail, outside Meridian's categories), and "online growth 25-28%" mixes two periods. |
| 14 | Pain 3: identity, consent and payment rules limit how fast Meridian can fix pains 1-2 (brief) | S3 + playground | **unverified** | Triangulation fails: only a regulatory date is sourced (S3), the link to stock accuracy has no source, and GDPR (H3) has no source at all. 02 found no signal. |
| 15 | Q1: "Ordered a click and collect, 7 shown in stock, order cancelled after a few days." (02) | Facebook post | **sourced** | Wording is exact. Post dated 21 Aug 2026. |
| 16 | Q1 comes from "THE RANGE Help" group, so it is a The Range, home-goods case (02) | Facebook post | **cut** | The group is "EVRI UPDATES" (a courier group). The post never names the retailer. Retailer and category are unknown. |
| 17 | Q2: "...I was never told that the item was out of stock and the money was being refunded." (02) | Trustpilot page 2 | **sourced** | Exact. Reviewer Anne Rawson, 3 of 5 stars, posted 5 Dec 2026. The review text is truncated on the list page ("Serious lack... See more"). |
| 18 | Q3: "...to find out it was not available when turning up to collect. The lady said will contact me once it arrives." (02) | CHOICE thread | **sourced** | Exact, 26 May 2023. The same post says "first time I had this ever happen" and "a glitch in the system". |
| 19 | Decathlon selector shows bare counts "1-2 in stock", no confidence signal (02, teardown) | not re-walked | **unverified** | First-hand, no screenshot saved, stock numbers change daily. Checkable only by walking it again. The "Unsolved" verdict rests on a keyword search of one product page; a missing keyword is weak proof that a feature is missing, and checkout and pickup were not walked. |
| 20 | Pain 1 "Confirmed" (02) | Q1, Q3, teardown | **unverified** | Rating overreaches. Three anecdotes, three different retailers, two countries (Q1 country is unknown), one from 2023, plus an unverified teardown. Honest label: "signalled". |
| 21 | "Silent failure, no recovery" and "the associate has no real fix to offer" (02 themes, H2) | Q2, Q3 | **unverified** | Read into one review (Q2) and one post (Q3). Q3 actually shows the associate promising to call back, and calls it a "glitch". Neither shows that no fix exists, or anything about Meridian staff. |

## 2. Survival count

**21 claims in -> 17 survived** (10 sourced, 7 unverified and flagged), **4 cut** (#3, #9, #10, #16).

## 3. Weakest claim kept

**#14, Pain 3 ("cross-border rules limit the fix").** I keep it because the use cases still need a regulatory constraint. But no source ties payment or identity rules to stock accuracy, and GDPR has no source. Keep it as a *constraint to check*, not a pain point. **Confirm before exec review.**

## 4. Adversarial pass (fresh context)

Prompt (run in a fresh context, with only the two files, no web): *"Which of these claims would a skeptic call AI-generated filler, and why?"* Run by a separate Haiku subagent, not by me. It returned 10 items.

| Skeptic flag | My tag | Result |
|---|---|---|
| Pain 1 "Confirmed" overstated | #20 unverified | Agree. Downgrade to "signalled". |
| 2.5x and +20%/-15% have no traced original | #2, #4 unverified | Agree. |
| 73% as proof of a market norm | #1 sourced | Partly agree. The number is on the page, but one vendor-relayed stat does not make a norm. Use it as "S1 reports", not as fact. |
| Pain 3 has no Meridian evidence; 01 and 02 contradict each other | #14 unverified | Agree. Reword pain 3 in 01 (see section 5). |
| "Q2 2028" built on an expected date | #9, #10 cut | Agree. Confirmed stale by Legance. |
| SCA migration advice drawn from an unread section | not in ledger | Resolved by reading Legance: SCA is retained, two biometric factors allowed. The "migration view, not rebuild" advice is still my inference, so keep it as an assumption. |
| "No recovery / associate has no fix" | #21 new row | Agree. Added. |
| Pain 2 "Sharpened" upgrades a rating without evidence | #13 unverified | Agree. Hold at "soft". |
| Teardown "Unsolved" from keyword search | #19 | Agree. Note added to the reason. |
| "Direct competitor-type" label; 25-28% mixes periods | #13 | Agree. Note added. |

**What the skeptic missed:** the Q1 attribution error (#16), the invented "real-time centralisation" phrase (#3) and the stale timeline (#9). All three needed the source pages opened. A text-only pass cannot find them, and that is why steps 2 and 4 both exist.

## 5. Propagate the cuts (not yet applied)

- `01-context-brief.md`: remove the "real-time centralisation..." phrase (#3). Replace the PSD3/PSR timeline and "Q2 2028" (#9, #10) with: Council first-reading position 29 Oct 2026, Parliament second reading pending, application 21 months after publication / entry into force (Legance). Add the SCA change from Legance: SCA is retained, and two biometric factors become allowed. Fix the S3 date to 4 May 2026. Say that S1's 2.5x and 20%/-15% have no source named on the page.
- `02-primary-signal.md`: fix the Q1 source to "Facebook group EVRI UPDATES, post of 21 Aug 2026, retailer not named" (#16). Mark Q2 verified, with the reviewer and rating. Mark Q3 as having "first time" and "glitch" context. Change "Confirmed" on pain 1 to "Signalled" (#20).
- Strength in Q1 that 02 missed: the same poster saw "10+ in stock" at the local store after the cancellation and was cancelled a second time. This supports H1 better than the "7 in stock" line alone.
