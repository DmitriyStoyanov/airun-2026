# Factory Run Brief — Meridian cart lookup

## Feature

Meridian cart lookup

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
| Scope expands beyond cart lookup. | Product + Management / Delivery | `00-feature.md`, `100-opportunity-brief.md`, `200-spec.md` | narrow scope / defer | Record in `E2-human-gates.md`; Product updates `200-spec.md` before Design proceeds. |
| Security/compliance reason-code behavior remains open. | Security + Compliance | `900-security-review.md`, `600-test-plan.md`, `E5-risk-note.md` | approve / block / request clarification | Record in `E2-human-gates.md`; QA and Management / Delivery read the decision before release recommendation. |
| Pilot release decision is due. | Management / Delivery sponsor | full evidence pack | approve pilot / pilot with fixes / defer | Record in `E6-final-recommendation.md` and `E8-run-record.md`. |
