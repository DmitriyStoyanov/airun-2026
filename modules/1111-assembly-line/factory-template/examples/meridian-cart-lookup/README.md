# Example Run — Meridian Cart Lookup

This is a compact worked reference run of the factory shape. It is not a new reference case and it
does not replace your own running case.

The example runs all ten subagents:

- `100 Consulting / SME`
- `200 Product / BA`
- `300 Design`
- `400 Architecture`
- `500 Engineering`
- `700 Data`
- `800 Infra/Ops`
- `900 Security`
- `600 QA`
- `1000 Management / Delivery`

It exposes four useful seams: the feature intake leaves the fulfillment model undefined, Product
under-supplies Design, Design under-supplies Architecture, and Security leaves QA needing explicit
compliance-approved reason-code behavior.

The files are numbered for reading order: `00`–`04` are the inputs and frame, `100`–`1000` are the
ten subagent outputs, and `E1`–`E8` are the evidence pack. Use them as a model for shape and evidence
— the infra and release plan are shown at fuller production depth, the rest stay deliberately compact:

- [`00-feature.md`](00-feature.md) — the feature that entered the line.
- [`01-factory-run-brief.md`](01-factory-run-brief.md) — the Delivery frame plus expected HITL handoffs.
- [`02-subagent-registry.yaml`](02-subagent-registry.yaml) — example subagent inventory.
- [`03-handoff-map.yaml`](03-handoff-map.yaml) — example handoff graph.
- [`subagent-specs/`](subagent-specs/) — the subagent specs used for this worked example.
- [`04-transcript.md`](04-transcript.md) — what each subagent did.
- [`100-opportunity-brief.md`](100-opportunity-brief.md) — subagent 100 output.
- [`200-spec.md`](200-spec.md) — subagent 200 output.
- [`300-design.md`](300-design.md) — subagent 300 output.
- [`400-architecture.md`](400-architecture.md) — subagent 400 output.
- [`500-implementation.md`](500-implementation.md) — subagent 500 output.
- [`700-data-design.md`](700-data-design.md) — subagent 700 output.
- [`800-infra.md`](800-infra.md) — subagent 800 output.
- [`900-security-review.md`](900-security-review.md) — subagent 900 output.
- [`600-test-plan.md`](600-test-plan.md) — subagent 600 output.
- [`1000-release-plan.md`](1000-release-plan.md) — subagent 1000 output.
- [`E1-seam-ledger.md`](E1-seam-ledger.md) — four seam findings.
- [`E2-human-gates.md`](E2-human-gates.md) — three gates.
- [`E3-eval-report.md`](E3-eval-report.md) — evidence checks.
- [`E4-cost-log.md`](E4-cost-log.md) — run boundary and model/cost note.
- [`E5-risk-note.md`](E5-risk-note.md) — top risks.
- [`E6-final-recommendation.md`](E6-final-recommendation.md) — pilot recommendation.
- [`E7-improvement-suggestions.md`](E7-improvement-suggestions.md) — next-run factory improvements to validate.
- [`E8-run-record.md`](E8-run-record.md) — the run record and seam findings.

The useful point is the seam, not the domain. Your run should name its own weak handoffs.

The prefixes are a reading aid for this flattened folder only. A real run writes these under
`runs/<feature-slug>/` with their plain names (`feature.md`, `seam-ledger.md`, …) as the main template
describes; `02-subagent-registry.yaml` and `03-handoff-map.yaml` keep those plain names in their
bodies because they model the run, not this reading folder.
