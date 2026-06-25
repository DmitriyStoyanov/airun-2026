# AGENTS.md -- Module 1111 guided factory mode

Use this file when running the factory in Codex or another runtime that reads repository
instructions.

## Mission

Run one feature through the Module 1111 hand-wired AI factory. The subagent contract lives in
`subagent-slots/`. Runtime-specific folders are adapters; the subagent order and handoff map are the
source of truth.

## Required files

- `feature.md`
- `factory-run-brief.md`
- `subagent-registry.yaml`
- `handoff-map.yaml`
- `factory-passport.md`
- `subagent-slots/*.md`
- `PREFLIGHT.md`
- `COST_GUARDRAILS.md`
- `MANUAL_RUN_PROMPTS.md`

## Run protocol

1. Run the checks in `PREFLIGHT.md`.
2. Read `factory-run-brief.md` if present, including the expected line-level HITL handoffs, then create `runs/<feature-slug>/`.
3. Execute subagents in this order: `100,200,300,400,500,700,800,900,600,1000`.
4. For each subagent, read only the upstream files listed in `handoff-map.yaml`.
5. Write the subagent's named output file.
6. Append a short note to `runs/<feature-slug>/transcript.md`.
7. Stop or record a seam when upstream context is missing. Do not answer with new facts.
8. Stop at a `hard-stop` human gate.
9. Fill the evidence pack after the subagent run, including `improvement-suggestions.md` for the next run.

## Runtime boundary

No additional orchestration framework is required. Do not spawn parallel agents, background teams,
recursive calls, or portfolio-wide planning. Use one pass per subagent and the default or
cheaper approved model unless `COST_GUARDRAILS.md` allows one named premium decision.
