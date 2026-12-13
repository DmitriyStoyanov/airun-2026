---
opportunity: Meridian Retail Group (MRG), click & collect pickup-failure recovery pilot
date: 2026-12-13
kata: K 10.W.2 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian or EPAM facts. Dmitry to confirm or change.
built_on: 1000-wide/00-rfp.md, 100-final/opportunity-brief.md, modules/001-reference-cases.md §Case A
---

# MRG click & collect recovery pilot: qualification memo

**Context caveat.** The RFP in `00-rfp.md` was written by us in K 10.W.1, not issued by MRG. Eva Müller, David Park and procurement have not seen the 20 stores, the 90 days, the 70% target or the weights. This memo qualifies the RFP as written. If MRG's real RFP differs, redo the scores.

## Fit (1-5) with rationale

| Dimension | Score | Rationale |
|---|---|---|
| Capability fit | 4 | The stack (commercetools, Apollo GraphQL, EKS, Kafka, Auth0, Snowflake/dbt) is what the three SIs already build on; a rules-first pilot needs no exotic skill. Not a 5: the store-side confirm-or-hold task needs POS/OMS work we have not scoped (F = 2 in the brief, UC2). |
| Delivery fit | 3 | Strangler-only and no downtime are normal for us, but Phase 1 GA lands in month 8, the stock-sync latency is unknown, and the MRG product team is junior, so knowledge transfer (10 points) takes real capacity. |
| Commercial fit | 2 | The ceiling is $1.0M [A: from my 100 brief, not an MRG number] and the buyer prefers a fixed price, while the three biggest unknowns (sync frequency, stock-driven share of cancellations, store task channel) decide cost. Payback in the base case is about 3.9 months, but pessimistic is about 27 months (brief §3, all assumptions). |
| Strategic fit | 4 | We are already one of the three SIs on MRG (Case A, Organizational). A visible win on a real, measured pain ($8.2B retailer, 7% cancel rate) supports the wider program. Not a 5: pilot scope is small next to the $42M program. |

**Total 13 / 20.** Scores are my estimates from the case and the brief. No pursuit data or EPAM rate card was used.

## Win themes (3)

1. **We are inside the platform already.** Proof: Case A names us as one of the three SI partners; we know the strangler constraint and the SAP-as-ground-truth read-only rule. [A: EPAM's actual role on MRG's workstreams is not in the case.]
2. **Rules first, AI only where it beats the baseline.** Proof: `100-final/opportunity-brief.md` (recommendation: test the failed pickup with a rules-first fix, UC6 and UC4 are likely commodity, UC3 is the only AI-shaped item). This is exactly criterion 1 (30 points) of the RFP.
3. **Governed AI delivery and handover.** Proof: our own training artefacts, not client references: threat model and evidence pack (`900-wide/`, `900-final/`), readiness brief and runbook (`800-wide/`). These map to criteria 4 and 5 (25 points together). [A: no named external reference customer is available to me; the RFP asks for two, see risk R3.]

## Deal-breaker (at least 1)

**A fixed price tied to the 70% outcome target, before the baseline is measured.** The 7% rate is a case fact, but the share of cancellations that are really stock-driven is unknown (the brief's own stop rule is under 60%), and nobody has confirmed that stores can receive a confirm-or-hold task. If the contract makes price or payment depend on reaching about 4.9%, we are guaranteeing an outcome on data we have not seen. **No-bid unless:** (a) the 90-day target is a measured goal reviewed at day 90, not a payment condition; and (b) discovery on the 12-month Snowflake baseline is paid time-and-materials, and the fixed price is set after it. The RFP already allows T&M for discovery [A], so this is likely resolvable.

## Top 3 risks

| # | Risk | L (1-5) | I (1-5) | L x I | Mitigation |
|---|---|---|---|---|---|
| R1 | No usable store channel for the confirm-or-hold task, or sync latency too high for a rules check to help | 4 | 4 | 16 | Week-1 spike with David Park's team: one store, one task path, real SAP sync latency. Redesign to customer messaging only (UC6) if the store path fails. |
| R2 | Fixed price on an under-defined scope; cost overrun eats the margin | 3 | 4 | 12 | Split price: discovery on T&M, pilot fixed after the baseline; named contingency line (criterion 2 asks for it anyway). |
| R3 | We cannot meet criterion 4 or the reference requirement: GDPR basis for messaging unconfirmed, AI-tool allow-list unknown, no named references. A bid with no answer to criterion 4 is disqualified. | 3 | 4 | 12 | Ask Asha Sundaram's office for the legal basis and the allow-list in the Day 0-7 question window; pick two real references before drafting; if none exist, say so in the bid. |

## Recommendation

**Bid with conditions.** The pilot matches what we can do (rules-first, strangler-safe, governed AI) and the strategic value is real, but commercial fit is the weak point. Bid only if before Day 7 we (1) get a written answer on whether the price is tied to the 70% target, and propose discovery on T&M with the fixed price set after the baseline, (2) confirm in the clarification window the legal basis for customer messaging and the AI-tool allow-list, and (3) confirm two comparable retail references can be named. If (1) comes back as a fixed price tied to the outcome, the answer is **no-bid**.

*Decision owner:* the bid decision belongs to the EPAM account lead and the Go/No-Go (GNG) reviewer, not to this memo. [A: names not in the case.]

## Not done / open

- Optional step 7 (competitive context, two likely competitors) skipped: it needs web research and I did not run any. The two other SIs on MRG are the obvious names, but the case does not name them.
- No fresh-session review of this memo (the kata does not require one at this step).
- All four scores, the likelihoods and impacts are my estimates; re-score them yourself.
- EPAM references, rate card and capacity are unknown to me; win theme 3 proof is training artefacts only.
