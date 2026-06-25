# Runs

Each factory run writes here under `runs/<feature-slug>/`:

- `100-opportunity-brief.md`, `200-spec.md`, `300-design.md`, `400-architecture.md`,
  `500-implementation.md`, `700-data-design.md`, `800-infra.md`, `900-security-review.md`,
  `600-test-plan.md`, `1000-release-plan.md` — the subagent output chain, in subagent order
- `transcript.md` — the running log of the line
- `seam-ledger.md` — at least 3 seam findings
- `human-gates.md` — at least 2 human gates
- `eval-report.md` — pass evidence
- `cost-log.md` — model/cost/run-boundary note
- `risk-note.md` — top risks and residual risk
- `final-recommendation.md` — adopt / pilot / defer recommendation
- `improvement-suggestions.md` — your filled-in copy of [`improvement-suggestions.template.md`](improvement-suggestions.template.md): the next-run factory improvements to validate
- `run-record.md` — your filled-in copy of [`run-record.template.md`](run-record.template.md)
- `sdlc-factory-adaptation-note.md` — the Destination 2 marketplace-factory comparison

`<feature-slug>` is a short name for the feature you ran (for example, `checkout-discount`).
