# Factory Run Brief — Trial Plan Upgrade

## Feature

Trial Plan Upgrade

## Decision this run should support

Can the team pilot this factory line on a bounded feature, and which seam should be hardened before the next run?

## Review owner

Management / Delivery with Product, Security, QA, and Engineering input.

## Useful evidence

- The first handoff that forces a downstream subagent to invent behavior.
- Human gates that must pause before production.
- Whether Delivery can recommend adopt / pilot / defer from saved artefacts only.

## Constraints

- Training-safe synthetic context only.
- One pass per subagent.
- No live writes or production data.

## Human-owned decisions

- Scope changes.
- Risk acceptance.
- Release approval.

## Line-level HITL handoffs

| Trigger | Human owner | Evidence packet | Decision options | Return path |
|---|---|---|---|---|
| Billing failure taxonomy is missing or ambiguous. | Product + Engineering | `200-spec.md`, `300-design.md`, `600-test-plan.md` | clarify taxonomy / narrow scope / defer | Record in `human-gates.md`; Product updates `200-spec.md` before downstream subagents rely on messages. |
| PCI/compliance scope is unresolved. | Security + Compliance | `400-architecture.md`, `700-data-design.md`, `900-security-review.md` | approve scope / block / request clarification | Record in `human-gates.md`; Security and QA read the decision before release recommendation. |
| Pilot release decision is due. | Management / Delivery sponsor | full evidence pack | approve pilot / pilot with fixes / defer | Record in `final-recommendation.md` and `run-record.md`. |
