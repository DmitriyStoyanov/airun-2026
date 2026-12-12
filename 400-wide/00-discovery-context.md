---
kata: K 4.W.1
title: Meridian — discovery context (four layers + five implicit assumptions)
running_case: Case A — Meridian Retail Group
source: modules/001-reference-cases.md#case-a (the only brief available; no longer 40-page version)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft — review pending
---

# Meridian — discovery context

> Every item below comes from Case A in `modules/001-reference-cases.md`, or is marked **[inference]**.
> Nothing here was checked against a real Meridian system; Case A is a training case.

## 1. Business
- $42M, 18 months, quarterly stage gates; board-approved. Phase 1 GA month 8, Phase 2 starts month 8, Phase 3 starts month 14.
- $8.2B revenue; digital 31%, growing 18% YoY. 1,400 stores, 22 countries, 12,000 staff.
- Strangler cutover only, no acceptable downtime: "stores must keep selling throughout".
- Sponsor Eva Müller (VP Digital): personalization, release cadence; fears board visibility and regional GM resistance.
- Measurable pains: ~7% of click & collect orders cancelled at pickup (phantom stock); Black Friday 2024 EU mobile outage, 40 min; 3–4 loyalty accounts per customer.
- Success measure: the brief gives no number. **[gap]** Only the pains above can be turned into targets.

## 2. Product
- Surfaces: Next.js web, React Native mobile, in-store POS (1,400 stores).
- Target: one identity, one cart, one loyalty, live cross-channel inventory.
- Signature moment: a store associate finds an online customer's loyalty/cart at the POS without retyping the email.
- Regional variation: local payment methods and UX (Italy, Japan, Nordics); Regional GMs worry about churn and a "Westernized" UX.
- Release cadence differs: Italy weekly, US bi-weekly, Japan monthly.

## 3. Engineering
- Target: commercetools, Apollo GraphQL gateway, microservices on AWS EKS, Kafka, Auth0, Segment (CDP), Snowflake + dbt.
- Must coexist with: SAP ECC as inventory ground truth (read-only sync to platform), 6 regional CRMs that stay (Salesforce, Hubspot, Dynamics), per-region legacy (Shopify Plus, .NET monoliths, Magento 2, on-prem Oracle).
- Pattern mandated by the CTO: strangler-fig, no rip-and-replace. Lead architect Tomás Reyes also worries about vendor lock-in and "the new monolith".
- Team: ~80 people, three SIs plus MRG, six squads, one third mid/junior. MRG product team (Lena Park) is junior and must be able to operate the result.

## 4. Regulatory
| Regulation | Architectural implication |
|---|---|
| GDPR (EU) | Identity, cart, order history are personal data; cross-border flows need a place and a consent model |
| CCPA (California) | Same data classes; deletion/opt-out reachable across all regional stores of the same customer |
| PCI-DSS Level 1 | Card data stays inside a defined trust boundary; keep it out of the cart/identity services |
| PSD2 SCA | Strong customer authentication on EU checkout; extra round-trip latency on that path |
| Local payment methods | Postepay/Satispay (IT), PayPay (JP), Klarna (Nordics): per-region payment adapters |

Owner on the client side: Asha Sundaram (Privacy & Legal).

## 5. Five implicit assumptions (the brief never states these)

1. **SAP ECC can feed a live cross-channel inventory view.**
   Hint: "live inventory view across channels" with "SAP … ground truth (read-only sync)".
   Breaks if: ECC syncs in batches, so online stock stays stale and the ~7% pickup cancellations do not fall. **[inference: batch behaviour of ECC is general SAP knowledge, not in the brief]**

2. **One identity can be merged across regions without a legal or data problem.**
   Hint: "3–4 fragmented loyalty accounts across regions" and "one customer identity".
   Breaks if: GDPR/CCPA consent was given per region, so a merged profile needs fresh consent and a lawful basis. Phase 1 identity slips or ships with partial merge.

3. **The 6 regional CRMs can stay untouched while identity moves to Auth0.**
   Hint: CRMs "will not be migrated in this program" and Auth0 for identity.
   Breaks if: CRMs hold their own customer key; two sources of truth for the customer appear, and the cross-channel campaign goal (Segment) gets conflicting data.

4. **22 stacks on three release cadences can cut over by strangler without a shared contract first.**
   Hint: "Regions release at different cadences (Italy weekly, Japan monthly…)" and strangler-fig mandated.
   Breaks if: the platform API changes faster than the slowest region can adopt it, so the old and new stacks both need support longer than month 18.

5. **The stores' POS and network will tolerate a new lookup call on every sale.**
   Hint: "store staff manually retype emails into the POS" and "stores must keep selling".
   Breaks if: POS or store connectivity is unreliable or locked; lookup latency or an outage blocks a sale. This is the "no acceptable downtime" constraint with no degraded mode defined. **[inference: POS integration options are not in the brief]**

## 6. What I changed after the first pass (edit log)
- _To fill by the learner:_ which items you moved between layers, which you deleted as duplicates.

## 7. Open questions for Dmitry
- Success measure number for the program (only pains are given).
- Is the AWS-vs-other cloud choice fixed? (Brief says EKS; nothing about regions/data residency.)
- Assumptions 1, 3, 5 are my inference. Keep, replace, or verify with your own reading of the brief.
