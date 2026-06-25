# Seam Ledger -- Trial Plan Upgrade

| # | Handoff | File | Mark | What happened | Gate status | Assumption used? | Owner to harden |
|---|---------|------|------|---------------|-------------|------------------|-----------------|
| 1 | 200 Product / BA -> 300 Design | `200-spec.md` | under-supply | Product spec named billing integration but did not define failure states, data sensitivity, or recovery paths; Design drafted a generic error screen | recorded-open | yes: training assumption used for error screen copy | Product / BA |
| 2 | 300 Design -> 400 Architecture | `300-design.md` | under-supply | Design asked for billing integration pattern, state transition model, and data sensitivity classification; Product and Design did not carry these forward | training-open | yes: training assumption used for eventual consistency and PCI-adjacent classification | Architecture with Product |
| 3 | 400 Architecture -> 700 Data | `400-architecture.md` | under-supply | Product AC says "eligible trial admins who start the upgrade flow" but never defined the denominator operationally; Architecture placed tracking at screen open and Data used it; denominator may not match Product intent | training-open | no | Product with Data |
| 4 | 900 Security -> 600 QA | `900-security-review.md` | under-supply | Security flagged PCI scope and catch-all error review, but no Product-defined safe message set or formal PCI classification exists for QA to test against | training-open | no | Security with Product and compliance |

**First seam to harden:** Product / BA -> Design (billing failure states), because undefined failure
behaviour leaks into architecture, engineering, security review, QA test cases, and release
messaging.

**Findings vs backtraces.** The four findings above are handoff breaks; the four chains in
`backtrace-examples.md` trace their root causes. They map by theme, not one-to-one: Backtrace 4
(provisioning-delay UX) originates in finding #2's state-transition gap, and Backtrace 2 (PCI) is
carried downstream by finding #4.
