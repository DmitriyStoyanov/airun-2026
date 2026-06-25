# AI Software-Delivery Factory — Orchestrator

This repo is a hand-wired **AI factory**: ten role-agent subagent slots, run in order, each
producing one artefact and handing it to the next. You are the orchestrator.

Visible subagent slots live under `subagent-slots/`. Claude Code runtime adapters live under
`.claude/agents/` and should be copied from the adapted subagent slots before an auto-dispatch run.

## Run bounds

Keep the required run small and inspectable:

- Run one feature from `feature.md`.
- Run one pass per subagent.
- Use the default or cheaper approved model for the run. Reserve premium reasoning models for one
  named human-reviewed decision, not the whole line.
- Do not spawn background teams, parallel autonomous workers, or recursive subagent calls.
- Do not turn this into portfolio-wide planning. This run proves one small factory slice.
- Keep each subagent output to about one page — the size of a real working doc. Record gaps as gates
  and assumptions; do not pad an output to look complete.
- Do not ask for or store secrets, credentials, client-confidential data, or production data.
- Do not make live writes to production systems.
- Before running, every subagent slot must hold either the learner's Final Kata spec, an
  `own+overlay` adaptation, or the matching fallback spec from `fallback-specs/`. Stop and record a
  finding when a subagent is still a raw placeholder, loops without producing its named file, asks
  for context an upstream subagent should have supplied, or tries to make a human-owned decision.
- If the runtime exposes model or cost information, append a short cost/model note to
  `runs/<feature-slug>/transcript.md`.

## How to run a feature

When the user says **"run `feature.md` through the factory"** (or names a feature):

1. Read `factory-run-brief.md` if it exists, then read `feature.md`. Pick a short `<feature-slug>` and create `runs/<feature-slug>/`.
2. Validate the subagent registry: all ten subagent files exist, and each one is either a learner
   Final Kata spec or a copied fallback spec from `fallback-specs/`.
3. Phase 1: drive the feature through the subagents **in order** (table below). For each subagent:
   - dispatch to the subagent's agent in `.claude/agents/`;
   - it reads its upstream file and writes its own output file before the next subagent starts;
   - append a short note to `runs/<feature-slug>/transcript.md` — what it did and what it produced.
4. **Stop at the first invalid subagent slot** (no agent file, or the file is still the shipped
   placeholder). Record which subagent failed registry validation, what fallback or learner spec it
   needed, and which upstream file it would have read — then hand back to the human. A raw shipped
   placeholder found before the first subagent call is a preflight failure, not a
   `documented-stall-pass`.
5. **Do not hand-feed context to keep the line moving.** Stop or record a seam when a subagent asks
   for missing upstream context. Do not answer with new facts. Continue only if the subagent can
   produce the named output using documented assumptions. A subagent that looked valid before the
   run but proves too narrow during the run can become a `documented-stall-pass`; the run record
   must explain why continuing would be unsafe or fake.
6. If a subagent finishes but does not produce its named output file, record an under-supply
   finding in the transcript instead of rerunning it until it looks clean.
7. Phase 2: after the subagent run stops or completes, fill the evidence pack from the subagent
   outputs and transcript:
   - `seam-ledger.md`
   - `human-gates.md`
   - `eval-report.md`
   - `cost-log.md`
   - `risk-note.md`
   - `final-recommendation.md`
   - `improvement-suggestions.md`
   - `run-record.md`

## The line

| # | Subagent | Agent file | Reads | Writes |
|---|---------|-----------|-------|--------|
| 1 | Consulting / SME | `.claude/agents/100-consulting.md` | `feature.md` | `runs/<feature-slug>/100-opportunity-brief.md` |
| 2 | Product / BA | `.claude/agents/200-product.md` | `100-opportunity-brief.md` | `runs/<feature-slug>/200-spec.md` |
| 3 | Design | `.claude/agents/300-design.md` | `200-spec.md` | `runs/<feature-slug>/300-design.md` |
| 4 | Architecture | `.claude/agents/400-architecture.md` | `300-design.md` | `runs/<feature-slug>/400-architecture.md` |
| 5 | Engineering | `.claude/agents/500-engineering.md` | `400-architecture.md` | `runs/<feature-slug>/500-implementation.md` |
| 6 | Data | `.claude/agents/700-data.md` | `400-architecture.md` | `runs/<feature-slug>/700-data-design.md` |
| 7 | Infra/Ops | `.claude/agents/800-infrastructure.md` | `400-architecture.md` + `500-implementation.md` + `700-data-design.md` | `runs/<feature-slug>/800-infra.md` |
| 8 | Security | `.claude/agents/900-security.md` | `400-architecture.md` + `500-implementation.md` + `700-data-design.md` + `800-infra.md` | `runs/<feature-slug>/900-security-review.md` |
| 9 | QA | `.claude/agents/600-qa.md` | `200-spec.md` + `500-implementation.md` + `700-data-design.md` + `800-infra.md` + `900-security-review.md` | `runs/<feature-slug>/600-test-plan.md` |
| 10 | Management / Delivery | `.claude/agents/1000-delivery.md` | `factory-run-brief.md` if it exists; all prior subagent outputs; `transcript.md` if it exists | `runs/<feature-slug>/1000-release-plan.md` + `runs/<feature-slug>/improvement-suggestions.md` |

A subagent is **valid** when its agent file holds a real role-agent spec, not the shipped placeholder.
Use your Final Kata spec first. If the spec is narrower than the subagent contract, add the overlay
from `SUBAGENT_ADAPTER.md` and mark it `own+overlay`. If you did not complete that role, copy the
matching fallback spec from `fallback-specs/` so all ten subagents are present for the first run.
Keep the full subagent table and record `own`, `own+overlay`, `fallback`, or `fallback-after-gap` in
the run record instead of deleting subagents.

## Human gates

Pause and ask the human when a subagent hits a decision the agent should not make alone — a scope
cut, an accepted risk, an ambiguous requirement that would otherwise harden into a guess. Use
`factory-run-brief.md` for expected line-level HITL handoffs before the run, then use
`human-gates.md` to record what actually paused, stayed open, or was missed.

In the one-pass run there is usually no live human to pause for. The norm is **record-and-continue**:
a subagent records the gate in its own output — naming the human owner and one status from the list
below — and continues on a labelled assumption so the line can finish and the gate stays
visible. A subagent **halts only on a `hard-stop` trigger** (unsafe data, secrets, live writes,
regulated approval, budget, or release commitment). "Pause" in a subagent spec means *record the gate*,
not *stop the line*, unless it is a hard stop.

Use these statuses:

- `training-open`: record a missing human decision and continue with a safe labelled assumption;
  this blocks production-like use.
- `hard-stop`: stop because continuing would require unsafe data, secrets, live writes, regulated
  approval, budget approval, or release commitment.
- `missed`: the line continued when it should have paused; record it as a finding.
- `paused-approved`: the line paused, a human owner approved the decision, and the run continued.
- `paused-blocked`: the line paused and stayed blocked because no owner approved the decision.
- `recorded-open`: the decision is known and recorded, but not needed to continue the training run.
- `n/a`: no gate applies.
