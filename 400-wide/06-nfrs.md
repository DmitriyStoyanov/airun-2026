---
kata: K 4.W.7
title: NFR budgets, Meridian Phase 1 (7 budgets, 5 families)
running_case: Case A, Meridian Retail Group
consumes: 00-discovery-context.md, 02-containers.mmd (K 4.W.3), 03-* (K 4.W.4), 04-adr-001..003.md (K 4.W.5), 05-patterns.md (K 4.W.6)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending. No AI session was run for this kata: the tutor wrote the budgets itself. Every number is a placeholder to confirm (see section 4).
---

# K 4.W.7: NFR budgets

> Facts come from Case A (`modules/001-reference-cases.md`) and the earlier files. Targets are **course-style placeholders**, not Meridian measurements
> (`modules/400-arch/400-wide-theory.md`, Block 4: "illustrative course targets… each project must set its own values").
> **Container names follow ADR-001** (sync Availability API over SAP, no Redis cache, no SAP-to-cache feed). `02-containers.mmd` still shows `Inventory Read Cache` and has no `Availability API`; the budgets below use the post-ADR picture.

## 1. Budget table

| # | NFR | Family | Container(s) | Target | Test approach (and what fails) | Meridian justification |
|---|-----|--------|--------------|--------|--------------------------------|------------------------|
| 1 | Cart-to-checkout p95 latency, EU, with PSD2 SCA | Latency | Apollo Gateway → Cart Service → Checkout Service → Stripe | p95 < 1500 ms, availability check done **before** the SCA step | Synthetic checkout from each EU region nightly; PR merge blocked if the nightly p95 is over budget two nights running | "PSD2 SCA for EU payments" (Constraints): the SCA round trip is the largest single stage |
| 2 | Availability read latency and degraded rate | Latency | Availability API → SAP ECC (circuit breaker) | p95 < 700 ms per read (600 ms SAP cap + 100 ms overhead); "check in store" answers < 3% of reads per day | Load test on PR merge against an SAP stub with injected 200-600 ms delay; deploy paused if p95 or degraded rate is breached | "~7% of click & collect orders are cancelled at pickup due to phantom stock" and ADR-001: every availability read now lands on SAP |
| 3 | Black Friday peak load | Reliability | Apollo Gateway, Cart Service, Checkout Service, Availability API | 8000 RPS sustained, 12000 RPS burst for 10 min, error rate < 1% | Load test on merge to the release branch, plus a pre-peak rehearsal in the EU | "Black Friday 2024 had a 40-minute outage in the EU" (mobile app, peak) |
| 4 | Platform availability | Reliability | Apollo Gateway, Checkout Service, Cart Service; Auth0 and SAP are dependencies | 99.95% per region per month (about 22 min of downtime), excluding planned maintenance; SAP unavailability must show as a degraded answer, not an outage | SLO dashboard, page at 99.92%; monthly fault test that takes SAP down and checks Cart and Checkout stay up | "There is no acceptable downtime window — stores must keep selling throughout" |
| 5 | Cost per completed checkout | Cost | Phase 1 hot-path containers (Gateway, Cart, Checkout, Availability API, Kafka, Order DB) | < $0.04 per completed checkout, excluding payment-processor fees; alert at $0.035 | Daily cost-allocation report from AWS CUR by container; alert to the squad lead, release gate if over budget for 7 days | "$42M over 18 months, with quarterly stage gates": unit cost must be visible at each gate |
| 6 | Phantom-stock cancellation rate | Quality | Availability API, Cart Service, Checkout Service (the answer a customer sees) | < 2% of click & collect orders cancelled at pickup for stock reasons, measured monthly per region (baseline ~7%) | Monthly report joining pickup-cancellation reason codes with the availability answer shown at order time; if > 2% for two months, ADR-001 tripwire review | "~7% of click & collect orders are cancelled at pickup due to phantom stock" |
| 7 | EU SCA completion and cardholder-data boundary | Security & compliance | Checkout Service, Stripe integration, Identity Service, logging pipeline | 100% of in-scope EU card payments complete SCA or record a permitted exemption; 0 CHD or PII fields outside the documented PCI-DSS boundary | CI control-conformance test on every PR; nightly egress and data-flow scan; release blocked on any violation | "PSD2 SCA for EU payments"; "PCI-DSS Level 1"; GDPR/CCPA (Constraints) |

All five families covered: latency (1, 2), reliability (3, 4), cost (5), quality (6), security & compliance (7).

## 2. Owner and review trigger per row

Owners are roles proposed by the tutor from Case A; **[assumption: none of these was agreed with the people named]**.

| # | Owner (proposal) | Review trigger |
|---|---|---|
| 1 | Checkout squad lead; Tomás Reyes (Lead Architect) arbitrates the budget split | Any new step on the checkout path, a new payment method, a new region |
| 2 | Availability API squad lead; David Park (Retail Ops) accepts the "check in store" wording | Measured SAP p95 differs from the 200-600 ms range; SAP read capacity changes |
| 3 | Platform / SRE lead | Real Black Friday 2024 traffic numbers available; new region goes live |
| 4 | Platform / SRE lead | Auth0 or SAP SLA change; a Sev-1 incident |
| 5 | Delivery manager with FinOps owner **[no FinOps role in Case A]** | Quarterly stage gate; any change of instance mix or Kafka sizing |
| 6 | Lena Park (MRG Product Lead) owns the metric; Architecture owns the fallback shape | Rate > 2% for two months, or ADR-001 tripwire fires |
| 7 | Asha Sundaram (Head of Privacy & Legal) for the invariant; Checkout squad lead for the check | New payment method or region, PCI scope change, new log field |

## 3. Anti-pattern per row (what would silently break it)

| # | Anti-pattern |
|---|---|
| 1 | Doing the stock check inside the SCA step, so SAP latency and the SCA round trip stack |
| 2 | Retrying SAP three times inside the 600 ms cap, or no circuit breaker, so one slow ECC drags every read to the timeout |
| 3 | Load-testing against a warm cache or a mocked SAP that answers in 5 ms; the first real peak is the test |
| 4 | Counting SAP downtime as "platform downtime" in the SLO, or hiding it by returning a stale "in stock" instead of the degraded answer |
| 5 | Allocating costs to a shared "platform" tag, so no container owns the number |
| 6 | Treating "check in store" as a success: the degraded answer keeps the platform up but does not reduce phantom stock; row 2's degraded-rate cap exists for this reason |
| 7 | Logging the loyalty QR token or customer name in request logs (see `03-integrations.md`), which puts PII outside the boundary through the logging pipeline |

## 4. Assumptions to confirm

1. **Rows 3 and 5 use the kata's sample numbers** (8000/12000 RPS, $0.04): Case A gives no traffic or cost figures. Replace them with Meridian's Black Friday 2024 data and the AWS bill.
2. **Row 2: 600 ms SAP cap and 3% degraded-rate cap** are my choices on top of the K 4.W.4 estimate (SAP 200-600 ms, a kata range, not a measurement). 3% is a placeholder.
3. **Row 6: the 2% target** is the kata's sample; the 7% baseline is from Case A. Whether pickup-cancellation reason codes exist per order is unknown.
4. **Row 4: SAP and Auth0 availability** are dependencies we do not control; I assumed a degraded answer is acceptable for SAP. Case A does not say whether Retail Ops (David Park) accepts "check in store" in that case.
5. **Row 7 is a binary gate on my reading of PSD2 and PCI-DSS**, not legal advice; Asha Sundaram's team confirms scope and exemptions.
6. **Dropped from the kata's sample:** Identity auth latency (p95 < 250 ms). Reason: the kata asks for 7 rows and I preferred a row on the Availability API (the ADR-001 hot path). Add it back if you want Identity covered; Auth0 is also in row 4.
7. **Dropped:** the sample's "cache hydration" budget, because ADR-001 removed the cache.
8. **Owners are role proposals** (section 2); none confirmed.

## 5. Inputs to later work

- `06-nfrs.yaml` is the machine-checkable form for a CI fitness function (Deep Theory §4.7.4).
- K 4.W.8 pre-mortem should attack rows 2, 3 and 4 first: they all sit on SAP read capacity, the biggest unknown in ADR-001.

## Edit log (fill in)

- _To fill by the learner:_ which numbers you replaced, which row you added or cut, which owner you changed.
