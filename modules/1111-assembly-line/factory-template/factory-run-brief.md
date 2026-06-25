# Factory Run Brief

Use this as the Delivery frame before the line starts. It tells the factory what decision the run should support without changing the subagent execution order.

## Feature

[Name the feature and the user/business moment.]

## Decision this run should support

[What should a human be able to decide after reading the run pack?]

## Review owner

[Who reviews the evidence and owns the final decision?]

## Useful evidence

- [What evidence would make this run useful even if it stalls?]
- [Which seam or gate are you especially watching?]

## Constraints

- [Data, tool, budget, policy, or time constraints.]

## Human-owned decisions

- [Decisions the line must surface, not make.]

## Line-level HITL handoffs

| Trigger | Human owner | Evidence packet | Decision options | Return path |
|---|---|---|---|---|
| [What should pause the line?] | [Who decides?] | [Which files should they read?] | approve / block / narrow scope / request clarification / defer | [Where is the decision recorded and which subagent reads it next?] |
