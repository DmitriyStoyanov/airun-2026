# Trial Plan Upgrade — Worked Example

A complete factory run using the sample feature from the non-engineering guided path. All ten
subagents ran with fallback specs. The run is `complete-pass` with a recommendation of **pilot with
fixes**.

## Purpose

This example serves two roles:

1. **Output reference.** Study the subagent outputs to see what each role produces, what it reads,
   and how it hands off to the next subagent.
2. **Backtrace practice.** The run contains four deliberate seam breaks that propagate through the
   pipeline. Each one is traced backward in `backtrace-examples.md` to show how a gap at one
   subagent originated at an earlier subagent.

## What makes this different from meridian-cart-lookup

The meridian example has three under-supply seams in a mostly clean chain. This example has four
seam breaks designed for backtrace analysis:

| Backtrace | Root subagent | Surfaced at | Chain length | Fix impact |
|-----------|-------------|-------------|-------------|-------------|
| Billing failure catch-all | Product (200) | QA (600) | 5 subagents | High — one spec section unblocks four subagents |
| PCI scope gap | Product (200) | QA (600) | 5 subagents | Medium — iframe is likely right, needs documentation |
| Conversion metric denominator | Product (200) | QA (600) | 4 subagents | High — one sentence resolves the ambiguity |
| Provisioning delay UX | Product (200) | Infra (800) | 5 subagents | Medium — three subagents must coordinate |

All four root causes trace back to Product (200). This is by design — it illustrates the fan-out
amplification pattern described in `backtrace-examples.md`.

## Files

**Subagent outputs** (in run order):

| File | Subagent |
|------|---------|
| `100-opportunity-brief.md` | Consulting / SME |
| `200-spec.md` | Product / BA |
| `300-design.md` | Design |
| `400-architecture.md` | Architecture |
| `500-implementation.md` | Engineering |
| `700-data-design.md` | Data |
| `800-infra.md` | Infra/Ops |
| `900-security-review.md` | Security |
| `600-test-plan.md` | QA |
| `1000-release-plan.md` | Management / Delivery |

**Evidence pack:**

| File | Content |
|------|---------|
| `seam-ledger.md` | 4 seam findings |
| `human-gates.md` | 2 human gates |
| `eval-report.md` | 13-item evidence check |
| `cost-log.md` | 10-subagent cost record |
| `risk-note.md` | 3 top risks |
| `final-recommendation.md` | Pilot with fixes |
| `improvement-suggestions.md` | Next-run factory improvements to validate |
| `run-record.md` | Full run record |
| `transcript.md` | Per-subagent run log |

**Backtrace analysis:**

| File | Content |
|------|---------|
| `backtrace-examples.md` | 4 backtraces with chain diagrams, root causes, and a how-to-read guide |

**Pipeline metadata:**

| File | Content |
|------|---------|
| `feature.md` | Trial Plan Upgrade input feature |
| `factory-run-brief.md` | Delivery frame plus expected HITL handoffs |
| `handoff-map.yaml` | 27-edge pipeline routing |
| `subagent-registry.yaml` | 10-subagent registry |

## Reading order

1. `feature.md` — read the feature.
2. `factory-run-brief.md` — read the Delivery frame and expected HITL handoffs.
3. Subagent outputs 100 through 1000 — follow the chain.
4. `backtrace-examples.md` — trace the gaps backward.
5. Evidence pack — see how the findings compose into a recommendation and next-run improvement backlog.
