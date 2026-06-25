# Factory Improvement Suggestions -- meridian-cart-lookup

Feature: Meridian cart lookup
Run result state: `complete-pass`
Delivery frame: `01-factory-run-brief.md`

## 1. What the run taught us

- Strongest handoff: Architecture gave enough structure for Engineering, Data, Infra/Ops, and Security to proceed.
- Weakest handoff: Product / BA -> Design fallback behavior.
- Human gate that worked: Delivery recorded release/risk approval as human-owned.
- Human gate that was missed or stayed open: Security/compliance acceptance remains open.
- Evidence file that was most useful: `E1-seam-ledger.md`.
- Evidence gap that made review harder: upstream specs did not always name the exact downstream validation evidence.

## 2. Improvement backlog

| Priority | Finding | Pipeline part | Suggested change | Owner | Validation on next run |
|---:|---|---|---|---|---|
| P1 | Product / BA -> Design fallback behavior forced downstream assumptions. | subagent slot | Add a required failure-state / fallback-behavior section to the upstream output contract. | Product / BA | The next `300-design.md` and `600-test-plan.md` cite named failure states without inventing them. |
| P2 | Security acceptance stayed open. | human gate | Add an explicit compliance/risk-acceptance gate before QA signs off. | Security + Management / Delivery | The next `human-gates.md` records paused-approved or paused-blocked, not silent continuation. |
| P3 | Delivery had to infer which evidence was release-blocking. | final recommendation template | Add a release-blocking evidence subsection. | Management / Delivery | The next `final-recommendation.md` separates blockers from advisory risks. |

## 3. One change before the next run

**Recommended first improvement:** Add the failure-state / fallback-behavior section to the Product / BA output contract.

**Why this one:** It is the earliest upstream gap and removes multiple downstream assumptions.

**Patch target:**
- `subagent-slots/200-product.md`
- `fallback-specs/200-product.md`

**Next-run validation:**

The next run passes if Design and QA both use the named failure states from `200-spec.md` without adding new behavior.
