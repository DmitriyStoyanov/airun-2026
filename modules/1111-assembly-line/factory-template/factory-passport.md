# Factory Passport

Use this file to describe the factory you are about to run. Keep it factual; the run record will
capture what happened.

## Factory scope

- **Running case:** [name]
- **Feature slug:** [short-slug]
- **Feature boundary:** one small-to-medium feature, one pass per subagent.
- **Out of scope:** background agent teams, parallel autonomous workers, recursive subagent calls,
  live production writes, secrets, client-confidential data, portfolio-wide planning.

## System of Agency parts

| Part | File or location | Filled? |
|------|------------------|---------|
| Subagent registry | `subagent-registry.yaml` and `.claude/agents/*.md` | yes / no |
| Handoff graph | `handoff-map.yaml` and `CLAUDE.md` | yes / no |
| Context substrate | `factory-run-brief.md`, `feature.md`, subagent specs, safe project notes | yes / no |
| Run protocol | `CLAUDE.md` | yes / no |
| Human gates / HITL handoffs | `factory-run-brief.md`, `runs/<feature-slug>/human-gates.md` | yes / no |
| Verification layer | `runs/<feature-slug>/eval-report.md` | yes / no |
| Telemetry / run record | `runs/<feature-slug>/transcript.md`, `cost-log.md`, `run-record.md` | yes / no |

## Subagent source policy

Use your own Final Kata spec when you have it. Use the adapter guide when it needs a Module 1111
wrapper: [`SUBAGENT_ADAPTER.md`](SUBAGENT_ADAPTER.md).

| Source option | Use when |
|---------------|----------|
| `own` | Your Final Kata spec already covers the subagent contract and output file. |
| `own+overlay` | Your Final Kata spec is useful but narrower than the Module 1111 subagent contract. |
| `fallback` | You did not complete that role module, or the source is unsafe to use; leave the slot for `/setup` to fill from `fallback-specs/<subagent>.md`. |
| `fallback-after-gap` | You tried your own spec, found a scope gap, and used the matching fallback to keep the training run honest. |

Fill the snapshot below before the run starts. The run record captures what actually happened after
the run.

## Subagent source snapshot

| Subagent | Planned source (`own` / `own+overlay` / `fallback` / `fallback-after-gap`) | Visible subagent slot | Claude adapter if used | Note |
|---------|------------------------------------------------------------------------------|----------------------|------------------------|------|
| 100 Consulting / SME | | `subagent-slots/100-consulting.md` | `.claude/agents/100-consulting.md` | |
| 200 Product / BA | | `subagent-slots/200-product.md` | `.claude/agents/200-product.md` | |
| 300 Design | | `subagent-slots/300-design.md` | `.claude/agents/300-design.md` | |
| 400 Architecture | | `subagent-slots/400-architecture.md` | `.claude/agents/400-architecture.md` | |
| 500 Engineering | | `subagent-slots/500-engineering.md` | `.claude/agents/500-engineering.md` | |
| 700 Data | | `subagent-slots/700-data.md` | `.claude/agents/700-data.md` | |
| 800 Infra/Ops | | `subagent-slots/800-infrastructure.md` | `.claude/agents/800-infrastructure.md` | |
| 900 Security | | `subagent-slots/900-security.md` | `.claude/agents/900-security.md` | |
| 600 QA | | `subagent-slots/600-qa.md` | `.claude/agents/600-qa.md` | |
| 1000 Management / Delivery | | `subagent-slots/1000-delivery.md` | `.claude/agents/1000-delivery.md` | |

## Recommendation options

At the end, choose one:

- **Adopt for team use:** all required evidence exists and risks are bounded.
- **Pilot with fixes:** useful run, but one or more seams or gates need hardening before team use.
- **Defer:** evidence is too thin, unsafe, or hard to explain.
