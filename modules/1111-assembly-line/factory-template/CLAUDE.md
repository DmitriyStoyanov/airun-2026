# AI Software-Delivery Factory — Orchestrator

This repo is a hand-wired **AI factory**: role-agent stations, run in order, each producing one
artefact and handing it to the next. You are the orchestrator.

## How to run a feature

When the user says **"run `feature.md` through the factory"** (or names a feature):

1. Read `feature.md`. Pick a short `<feature-slug>` and create `runs/<feature-slug>/`.
2. Drive the feature through the stations **in order** (table below). For each present station:
   - dispatch to the station's agent in `.claude/agents/`;
   - it reads its upstream file and writes its own output file before the next station starts;
   - append a short note to `runs/<feature-slug>/transcript.md` — what it did and what it produced.
3. **Stop at the first missing station** (no agent file, or the file is still the shipped
   placeholder). Record which station, what it needed, and which upstream file it would have
   read — then hand back to the human.
4. **Do not hand-feed context to keep the line moving.** If a station asks for something an
   upstream file should have carried, record the gap and continue. The stall is the finding,
   not a failure.

## The line

| # | Station | Agent file | Reads | Writes |
|---|---------|-----------|-------|--------|
| 1 | Consulting / SME | `.claude/agents/100-consulting.md` | `feature.md` | `runs/<feature-slug>/100-opportunity-brief.md` |
| 2 | Product / BA | `.claude/agents/200-product.md` | `100-opportunity-brief.md` | `runs/<feature-slug>/200-spec.md` |
| 3 | Design | `.claude/agents/300-design.md` | `200-spec.md` | `runs/<feature-slug>/300-design.md` |
| 4 | Architecture | `.claude/agents/400-architecture.md` | `300-design.md` | `runs/<feature-slug>/400-architecture.md` |
| 5 | Engineering | `.claude/agents/500-engineering.md` | `400-architecture.md` | `runs/<feature-slug>/500-implementation.md` |
| 6 | Quality | `.claude/agents/600-quality.md` | `200-spec.md` + `500-implementation.md` | `runs/<feature-slug>/600-test-plan.md` |
| 7 | Data | `.claude/agents/700-data.md` | `400-architecture.md` | `runs/<feature-slug>/700-data-design.md` |
| 8 | Infrastructure | `.claude/agents/800-infrastructure.md` | `400-architecture.md` + `500-implementation.md` | `runs/<feature-slug>/800-infra.md` |
| 9 | Security | `.claude/agents/900-security.md` | `500-implementation.md` | `runs/<feature-slug>/900-security-review.md` |
| 10 | Delivery / PM | `.claude/agents/1000-delivery.md` | all prior artefacts | `runs/<feature-slug>/1000-release-plan.md` |

A station is **present** when its agent file holds a real role-agent spec, not the shipped
placeholder. Edit this table to match the stations you actually wired — drop the rows you do
not have, and the line ends at your last present station.

## Human gates

Pause and ask the human when a station hits a decision the agent should not make alone — a
scope cut, an accepted risk, an ambiguous requirement that would otherwise harden into a guess.
Note each gate in the run record.
