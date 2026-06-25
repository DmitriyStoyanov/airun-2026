# Manual Run Prompts

Use this file when your runtime cannot auto-dispatch subagent files. For each subagent, paste the
subagent instruction, paste the input bundle, ask for the named output, and save the result under
`runs/<feature-slug>/`.

Do not answer missing upstream questions with new facts. Stop or record a seam when a subagent asks
for missing upstream context. Continue only if the subagent can produce the named output using
documented assumptions.

## Shared prompt prefix

```text
You are running one subagent in the Module 1111 hand-wired AI factory.
Use one pass. Do not call background agents. Do not ask for secrets, credentials, production data,
or live system access. Read only the supplied input bundle. Write the named output file content.
If a human-owned decision is required, mark it as a human gate instead of deciding it.
If `factory-run-brief.md` names a HITL handoff trigger, treat that trigger as a designed pause point.
If upstream context is missing, record the seam and continue only with a labelled training
assumption.
```

## Subagent 100 -- Consulting / SME

**Subagent file:** `subagent-slots/100-consulting.md` or `.claude/agents/100-consulting.md`

**Input bundle:**

- `feature.md`

**Ask:**

```text
Produce `runs/<feature-slug>/100-opportunity-brief.md`.
```

## Subagent 200 -- Product / BA

**Subagent file:** `subagent-slots/200-product.md` or `.claude/agents/200-product.md`

**Input bundle:**

- `runs/<feature-slug>/100-opportunity-brief.md`

**Ask:**

```text
Produce `runs/<feature-slug>/200-spec.md`.
```

## Subagent 300 -- Design

**Subagent file:** `subagent-slots/300-design.md` or `.claude/agents/300-design.md`

**Input bundle:**

- `runs/<feature-slug>/200-spec.md`

**Ask:**

```text
Produce `runs/<feature-slug>/300-design.md`.
```

## Subagent 400 -- Architecture

**Subagent file:** `subagent-slots/400-architecture.md` or `.claude/agents/400-architecture.md`

**Input bundle:**

- `runs/<feature-slug>/300-design.md`

**Ask:**

```text
Produce `runs/<feature-slug>/400-architecture.md`.
```

## Subagent 500 -- Engineering

**Subagent file:** `subagent-slots/500-engineering.md` or `.claude/agents/500-engineering.md`

**Input bundle:**

- `runs/<feature-slug>/400-architecture.md`

**Ask:**

```text
Produce `runs/<feature-slug>/500-implementation.md`.
```

## Subagent 700 -- Data

**Subagent file:** `subagent-slots/700-data.md` or `.claude/agents/700-data.md`

**Input bundle:**

- `runs/<feature-slug>/400-architecture.md`

**Ask:**

```text
Produce `runs/<feature-slug>/700-data-design.md`.
```

## Subagent 800 — Infra/Ops

**Subagent file:** `subagent-slots/800-infrastructure.md` or `.claude/agents/800-infrastructure.md`

**Input bundle:**

- `runs/<feature-slug>/400-architecture.md`
- `runs/<feature-slug>/500-implementation.md`
- `runs/<feature-slug>/700-data-design.md`

**Ask:**

```text
Produce `runs/<feature-slug>/800-infra.md`.
```

## Subagent 900 — Security

**Subagent file:** `subagent-slots/900-security.md` or `.claude/agents/900-security.md`

**Input bundle:**

- `runs/<feature-slug>/400-architecture.md`
- `runs/<feature-slug>/500-implementation.md`
- `runs/<feature-slug>/700-data-design.md`
- `runs/<feature-slug>/800-infra.md`

**Ask:**

```text
Produce `runs/<feature-slug>/900-security-review.md`.
```

## Subagent 600 — QA

**Subagent file:** `subagent-slots/600-qa.md` or `.claude/agents/600-qa.md`

**Input bundle:**

- `runs/<feature-slug>/200-spec.md`
- `runs/<feature-slug>/500-implementation.md`
- `runs/<feature-slug>/700-data-design.md`
- `runs/<feature-slug>/800-infra.md`
- `runs/<feature-slug>/900-security-review.md`

**Ask:**

```text
Produce `runs/<feature-slug>/600-test-plan.md`.
```

## Subagent 1000 -- Management / Delivery

**Subagent file:** `subagent-slots/1000-delivery.md` or `.claude/agents/1000-delivery.md`

**Input bundle:**

- `factory-run-brief.md` if it exists
- `runs/<feature-slug>/100-opportunity-brief.md`
- `runs/<feature-slug>/200-spec.md`
- `runs/<feature-slug>/300-design.md`
- `runs/<feature-slug>/400-architecture.md`
- `runs/<feature-slug>/500-implementation.md`
- `runs/<feature-slug>/700-data-design.md`
- `runs/<feature-slug>/800-infra.md`
- `runs/<feature-slug>/900-security-review.md`
- `runs/<feature-slug>/600-test-plan.md`
- `runs/<feature-slug>/transcript.md` if it exists

**Ask:**

```text
Produce `runs/<feature-slug>/1000-release-plan.md` and `runs/<feature-slug>/improvement-suggestions.md`.
```
