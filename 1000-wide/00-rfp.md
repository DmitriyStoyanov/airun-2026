---
buyer: Meridian Retail Group (MRG)
project: Click & collect pickup-failure recovery on the unified commerce platform
date: 2026-12-13
kata: K 10.W.1 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian facts. Dmitry to confirm or change.
built_on: 100-final/opportunity-brief.md (pain P2, recommendation: test the failed pickup with a rules-first fix before any AI build), modules/001-reference-cases.md §Case A
---

# RFP: Click & collect pickup-failure recovery

## 1. Buyer and decision

**Buyer.** Meridian Retail Group: multi-category retailer, 1,400 stores in 22 countries, 12,000 employees, $8.2B revenue, 31% digital. Sponsor: Eva Müller, VP Digital. Technical owner: Tomás Reyes, Lead Architect. Operations owner: David Park, Head of Retail Ops.

**Decision.** MRG will select one delivery partner to design, build and hand over a recovery flow for click & collect orders that fail at pickup. Today about 7% of click & collect orders are cancelled at the counter because of phantom stock (case input).

## 2. Objective

Cut counter cancellations in pilot stores to at most 70% of the measured baseline (about 7% down to about 4.9%) within 90 days of pilot start, against matched control stores. When a pickup does fail, the customer gets a recovery path (alternative store, hold, or an early message) and the associate has a script instead of improvising. The baseline is re-measured on 12 months of Snowflake data before the pilot starts. [A: the 70% target and 90 days come from my 100 canvas, not from MRG.]

## 3. Scope

**In scope**
- A pickup-risk signal or rules-based stock-confidence check for click & collect orders, built rules-first. AI is allowed only where the bidder shows it beats the rules baseline.
- Customer messages for out-of-stock and delayed orders (email and app push), with refund timing stated.
- A store-side confirm-or-hold task and an associate script for a failed pickup.
- Read-only use of the SAP stock feed through the platform. Integration with the Apollo GraphQL gateway, Kafka and commercetools.
- Pilot in 20 stores [A], measurement against control stores, and handover to the MRG product team.

**Out of scope**
- Replacing or writing to SAP ECC (stays the inventory ground truth, read-only sync).
- The six regional CRMs, the loyalty program, ML personalization (Phase 3), marketing automation.
- Payment flow changes. No card data in scope (PCI-DSS Level 1 and PSD2 SCA stay with the checkout team).
- Any rollout beyond the pilot. That is a separate decision after the day-90 review.

## 4. Constraints

- **Strangler only.** The CTO mandates the strangler-fig pattern. No rip-and-replace. Stores keep selling throughout; no downtime window.
- **Timeline fit.** Phase 1 (identity, cart, checkout) is GA in month 8. Phase 2 (loyalty, cross-channel inventory) starts in month 8. A bidder must say which of its deliverables depend on Phase 2 data and which do not.
- **Regulatory.** GDPR (EU), CCPA (California), PSD2 SCA. Customer data used in a model needs a stated legal basis (Asha Sundaram, Privacy & Legal, signs off).
- **AI and data handling.** No production customer data in AI tools that are not on the MRG allow-list. Training and test data must be synthetic or masked unless Privacy & Legal approves otherwise.
- **Stack.** commercetools, Apollo GraphQL gateway, microservices on AWS EKS, Kafka, Auth0, Snowflake with dbt. Deviations need an ADR.
- **People.** MRG's product team is junior and learning the platform. Knowledge transfer is a deliverable, not a courtesy (Lena Park).
- **Commercial.** Fixed price for the pilot phase preferred, time-and-materials accepted for discovery [A]. Budget ceiling: **up to $1.0M for the pilot phase, year one build and run** [A: taken from the cost assumption in `100-final/opportunity-brief.md` §3, not an MRG figure; MRG to confirm before issue]. The $42M program budget is not this RFP's budget.

## 5. Evaluation criteria

Weights sum to 100. Two criteria are not price and not solution fit.

| # | Criterion | Weight | What a bidder must show |
|---|---|---|---|
| 1 | Solution fit | 30 | A rules-first design for the pickup-failure problem, with a clear line on where AI is used and why |
| 2 | Price | 20 | Total cost of the pilot phase, split into fixed items and contingency |
| 3 | Team and references | 15 | Named leads, two comparable retail or click & collect references with contactable owners |
| 4 | AI governance and data protection | 15 | Data handling plan, tool allow-list, evaluation method, human-owned decisions |
| 5 | Delivery risk and cutover safety | 10 | Plan that keeps stores selling; rollback; dependency on Phase 2 stated |
| 6 | Knowledge transfer to MRG | 10 | Handover plan, documentation, pairing with the MRG product team |
| | **Total** | **100** | |

Scoring: each criterion scored 0-5 by a panel of Digital, Architecture, Retail Ops and Privacy & Legal, then multiplied by the weight. Scores and rationale are kept for the debrief. A bid with no answer to criterion 4 is disqualified. [A: panel composition is mine.]

## 6. Timeline

All dates relative to RFP issue (day 0) [A]:

| When | Event |
|---|---|
| Day 0 | RFP issued |
| Day 7 | Deadline for written clarification questions |
| Day 10 | MRG publishes answers to all bidders at once |
| Day 21 | Proposals due |
| Day 28 | Shortlist presentations (max 3 bidders) |
| Day 35 | Award |
| Day 49 | Kickoff |
| Kickoff + 10 weeks [A] | Pilot start (after 4 weeks discovery and 6 weeks build) |
| Pilot start + 90 days (about kickoff + 23 weeks) [A] | Pilot day-90 review and go/no-go on wider rollout |

## 7. Submission rules

- Maximum **25 pages**, **PDF**, one file. Appendices (CVs, reference letters) do not count, maximum 10 pages.
- One named contact on each side. MRG contact: **MRG Procurement Lead for Digital** [A: role only, the case names no procurement person; fill the name at issue]. Bidder contact: one named person.
- Send to the MRG contact by email by the Day 21 deadline. A proposal that arrives late, in another format, or over the page limit is **disqualified**.
- Questions only in writing and only by Day 7. Answers go to all bidders.
- Bids must hold their price for 90 days.
- Contacting other MRG staff about this RFP during the process is grounds for disqualification.

## Open items (I could not fill from the case)

Learner could not confirm any of the items below (2026-12-13), so the draft stands on these assumptions as written.

1. Budget ceiling: $1.0M is an assumption from the 100 brief, not an MRG number.
2. Procurement contact: role only, no name. MRG's real award process is unknown.
3. 20 pilot stores, the 90-day window and the 70% target are mine; David Park has not seen them.
4. Whether stores have any channel to receive a confirm-or-hold task. Open since 100 (feasibility F = 2).
5. Whether the MRG allow-list covers DIAL or CodeMie. Check before the response katas.
6. Weights and the panel are my proposal. Change them to match how MRG really scores.
