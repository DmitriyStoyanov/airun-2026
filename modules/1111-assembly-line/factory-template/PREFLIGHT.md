# Preflight -- before you run the factory

Use this checklist before the first subagent call. Fix failed items before you run, or record the
stop in `runs/<feature-slug>/run-record.md`.

## Feature and folders

- [ ] `feature.md` names one real feature and acceptance criteria.
- [ ] `factory-run-brief.md` frames the Delivery decision the run should support and lists line-level HITL handoffs, or the missing brief is recorded as a run constraint.
- [ ] The feature slug uses lowercase words and hyphens, for example `cart-lookup`.
- [ ] `runs/<feature-slug>/` exists or will be created by the run.
- [ ] You did not edit YAML files only to replace `<feature-slug>`; keep it as a path placeholder.

## Subagent slots

- [ ] All 10 subagent slots exist.
- [ ] No subagent file starts with `# INVALID PLACEHOLDER -- DO NOT RUN`.
- [ ] Each subagent has a role goal.
- [ ] Each subagent names exact `Reads`.
- [ ] Each subagent names exact `Writes`.
- [ ] Each subagent names human gates.
- [ ] Each subagent has a done-when check.
- [ ] Each subagent names its output path.
- [ ] Each subagent records one source option: `own`, `own+overlay`, `fallback`, or `fallback-after-gap`.

## Registry and handoffs

- [ ] `subagent-registry.yaml` subagent order is `100,200,300,400,500,700,800,900,600,1000`.
- [ ] `handoff-map.yaml` execution order is `100,200,300,400,500,700,800,900,600,1000`.
- [ ] The handoff map names every upstream file required by subagents 800, 900, 600, and 1000.
- [ ] The subagent source snapshot in `factory-passport.md` records planned `own`,
      `own+overlay`, `fallback`, or `fallback-after-gap` usage before the run starts.

## Safety and cost

- [ ] No secrets, client-confidential data, credentials, production data, or restricted customer data are in prompts or files.
- [ ] No subagent has permission to perform live production writes.
- [ ] Runtime selected: Claude Code auto-dispatch, Codex guided mode, Cursor guided/manual mode, or approved chat manual mode.
- [ ] Cost boundary selected: default or cheaper approved model, one pass per subagent, no parallel agents.
- [ ] Stop after 10 subagent calls or the first `hard-stop`.

## Result state

Pick the state you expect to prove:

- `complete-pass`: all 10 subagent outputs exist and evidence items 1-12 pass, including `improvement-suggestions.md`.
- `documented-stall-pass`: at least 6 subagent outputs exist, and the stop is documented as a
  hard stop or a subagent contract that looked valid before the run but proved too narrow to
  continue without fake context.
- `incomplete-fail`: fewer than 6 outputs, missing run record, or undocumented stop.

A raw shipped placeholder found during preflight is not a documented stall. Replace it with your
own spec, an `own+overlay` subagent, or the matching fallback before the first subagent call.
