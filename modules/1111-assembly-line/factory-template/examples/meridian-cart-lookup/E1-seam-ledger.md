# Seam Ledger -- Meridian Cart Lookup

| # | Handoff | File | Mark | What happened | Gate status | Assumption used? | Owner to harden |
|---|---------|------|------|---------------|-------------|------------------|-----------------|
| 1 | 100 Consulting / SME -> 200 Product / BA | `100-opportunity-brief.md` | under-supply | Feature intake never stated the fulfillment model; cart items the store does not stock have no owner for picking or handover. Product scoped Release 1 to in-store stock only as a labelled assumption and raised a human gate | training-open | yes: Release-1 in-store-stock scope assumption | Product / BA with store operations |
| 2 | 200 Product / BA -> 300 Design | `200-spec.md` | under-supply | Spec named fallback behavior but did not define copy, accessibility, or visible reason-code policy | recorded-open | yes: training assumption used for copy shape only | Product / BA |
| 3 | 300 Design -> 400 Architecture | `300-design.md` | under-supply | Design asked for source systems, API owner, data classification, and audit-event requirements instead of carrying them forward | training-open | yes: training assumption used for source-system names | Architecture with Product |
| 4 | 900 Security -> 600 QA | `900-security-review.md` | under-supply | Security identified safe audit shape, but QA still needs approved associate-facing reason-code behavior | training-open | no | Security with Product and compliance |

**First seam to harden:** Product / BA -> Design (seam 2), because unclear fallback behavior would
leak into architecture, tests, and release messaging. Seam 1 surfaces a different lever — the
fulfillment model is a human decision (gate 3 in `E2-human-gates.md`), not a handoff contract to
rewrite — so the line records it and continues on the labelled in-store-stock scope.
