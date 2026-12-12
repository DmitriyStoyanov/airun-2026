---
case: Meridian Retail Group — Click & Collect
feature: Web reservation → pickup within 48h → POS QR scan → loyalty credit (Phase 1 omnichannel platform)
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; review and edit)
---

# Test plan — Click & Collect cross-channel flow

Baseline: ~7% of click-and-collect orders are cancelled at pickup today because of phantom stock (`modules/001-reference-cases.md`, Case A, *Current pain points*).

## 1. In scope
1. Web cart and reservation step (stock reserved at order time, 48h pickup window).
2. Identity stitch: web account merging with the existing in-store loyalty account.
3. SAP-sourced inventory check at pickup confirmation (read-only sync; SAP ECC stays ground truth).
4. Cross-region loyalty-points credit after pickup.
5. POS pickup confirmation (QR scan).

## 2. Out of scope
- **SAP ECC inventory ground-truth correctness.** Owned by Finance, covered by their own controls. We test what the platform does with SAP data, not whether SAP is right.
- **Legacy Shopify storefronts being strangled away in Phase 1.** Being retired; testing them buys nothing.
- **Phase 2/3 features** (ML personalization, marketing automation): not built yet.

## 3. Top 3 risks if the in-scope work fails
| # | Risk | Failure | User impact | Business impact |
|---|------|---------|-------------|-----------------|
| 1 | Phantom-stock cancellation at pickup | Stale SAP read lets a reservation succeed for an item that is not on the shelf | Customer travels to the store and leaves empty-handed | Lost sale and trust; the 7% pain point stays; David Park's worst case |
| 2 | Identity collision | Stitch merges two customers' accounts or loyalty histories | Wrong points, or someone sees another person's data | GDPR exposure; Asha Sundaram's escalation path |
| 3 | PSD2 SCA failure on EU pickup confirmation | Authentication step fails or loops at the POS or web | Customer cannot complete pickup and abandons | Drop-off in EU; Marco Rossi's Italy pilot at risk |

## 4. Entry criteria
- Phase 1 build deployed to the QA region.
- SAP sandbox seeded with realistic inventory deltas (including stale and zero-stock items).
- Identity-provider stub configured for merged-account scenarios.

## 5. Exit criteria
- Pass rate ≥ 95% on critical-path test cases.
- Zero phantom-stock cancellations on priority-1 cases (risk 1).
- Named sign-off from David Park (Retail Ops) and Sarah Chen (CX).

## Assumptions to confirm (mine, not facts from Meridian)
- A1. Scope, risks, entry/exit criteria follow the kata's own examples (`modules/600-qa/600-wide-katas.md`, K 6.W.1 steps 4–6). The 95% threshold is the kata's sample, not a Meridian agreement.
- A2. "Stock reserved at order time" is my reading of the feature card; whether reservation holds stock in SAP or only in the platform is unknown.
- A3. Entry criteria assume a QA region and SAP sandbox exist; not stated in Case A.
- A4. Risk ranking (1 > 2 > 3) is by the 7% baseline evidence, not by measured data. Your call.
- A5. Missing from this plan on purpose: PCI-DSS scope and local payment methods (Postepay, PayPay, Klarna). Add if you want a 4th risk.
