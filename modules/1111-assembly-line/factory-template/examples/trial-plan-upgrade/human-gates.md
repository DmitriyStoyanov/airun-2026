# Human Gates -- Trial Plan Upgrade

## Status taxonomy

| Status | Use when |
|--------|----------|
| `training-open` | The line records a missing human decision and continues with a safe labelled assumption; blocks production-like use. |
| `hard-stop` | Continuing would require unsafe data, secrets, live writes, regulated approval, budget approval, or release commitment. |
| `missed` | The line continued when it should have paused; record as a finding. |
| `paused-approved` | The line paused, a human owner approved the decision, and the run continued. |
| `paused-blocked` | The line paused and stayed blocked because no owner approved the decision. |
| `recorded-open` | The decision is known and recorded, but not needed to continue the training run. |
| `n/a` | No human gate applies at this subagent or handoff. |

## Gates

| # | Subagent or handoff | Gate status | Human decision | Owner |
|---|--------------------|-------------|----------------|-------|
| 1 | Architecture / Security | training-open | determine PCI scope for billing metadata before production billing integration; iframe isolation pattern is likely correct but must be formally documented | Security + compliance owner |
| 2 | Product / BA -> Engineering | training-open | define billing failure taxonomy and approved user-facing error messages before the catch-all error handler ships to production | Product owner + Engineering |

**Gate that matters most before pilot:** billing failure taxonomy, because it affects UX copy,
Security review scope, QA test coverage, and release messaging.
