# 1000 Release Plan — Trial Plan Upgrade

## Recommendation

**Pilot with fixes** in team sandbox. The upgrade flow works end-to-end with synthetic data and a
stubbed billing provider. Two human gates must close before production, and two seams need
hardening before the generic error and ambiguous metric ship to real users.

## Release scope

- One upgrade feature: trial-to-paid flow for workspace admins.
- Synthetic billing data only. Billing provider SDK is stubbed.
- Feature flag required — flag off disables the upgrade entry point.
- No plan downgrades, seat adjustments, or invoice billing.

## Readiness evidence

| Evidence | Status |
|----------|--------|
| 10 subagent outputs | Complete |
| Seam findings (≥3) | Complete — 4 seams documented |
| Human gates (≥2) | Complete — 2 gates identified |
| Test plan with 8 tests | Complete |
| Observability signals defined | Complete |
| Rollback plan | Complete |

## Human gates

1. **PCI scope determination** — Architecture assumed PCI-adjacent and chose the iframe pattern.
   Security recommends a formal PCI scope determination before production. Billing metadata (masked
   card, billing address) flows through our services and needs a sensitivity classification.
   _Owner: Security + Compliance. Status: training-open._

2. **Billing failure taxonomy** — Product did not define billing failure types or corresponding user
   messages. Engineering implemented a catch-all. Security cannot review error message safety. QA
   cannot test specific failure handling. Define what error types exist and what the user sees for
   each before the generic "Something went wrong" ships to production.
   _Owner: Product + Engineering. Status: training-open._

## First seam to harden

**Product → Design: billing failure states.** Product (200) did not define what happens when
billing fails. Design (300) invented a generic "Something went wrong" screen. Engineering (500)
implemented a catch-all error response mapping all failures to that message. Security (900) cannot
verify error messages are safe because no approved message set exists. QA (600) cannot test
specific failure types because neither the types nor the messages are defined. This single upstream
gap propagated through every downstream subagent and is the highest-impact fix: define the failure
taxonomy in the spec and every downstream subagent can differentiate its handling.

## Second seam to harden

**Product → Architecture → Data: conversion metric denominator.** Product's AC 4 targets 70%
completion among "eligible trial admins who start the upgrade flow." Architecture (400) placed
funnel-start at screen open. Data (700) defined the denominator as `flow_started` events using
Architecture's placement. QA (600) can verify the calculation but not the intent. If Product meant
a narrower trigger (e.g., admins who reach billing entry), the reported conversion rate will differ
from what Product expects and the 70% target may not mean what anyone thinks it means. Product
needs to confirm the denominator.
