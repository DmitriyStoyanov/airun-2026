# System of Agency — Use Cases for Module 1111

This worksheet uses the seven-part System of Agency defined in [`1111-assembly-line.md`](1111-assembly-line.md).
If wording differs, the main module wins. This file shows how to apply the definition in the
operational run and the optional existing-factory evaluation.

The private `sdlc-factory` skill package itself is not committed in this curriculum repo. The
inspection surface available here is the install contract, the CodeMie public documentation, EPAM
AI/Run public material, and the course's own Final Kata chain-marker contract. Treat the `sdlc-factory`
path as a live EPAM asset to evaluate, not as a source file the curriculum owns.

## Short reminder

The seven parts are:

| # | Part | What it does in this course |
|---|------|-----------------------------|
| 1 | Station registry | Names the role agents and where each spec lives |
| 2 | Handoff graph | Defines station order and which artefact each station reads/writes |
| 3 | Context substrate | Carries stable project knowledge: guides, rules, reference files, repo context |
| 4 | Run protocol | Starts one feature, routes work, records transcript, stops at invalid station slots |
| 5 | Human gates | Names decisions the agent must not make alone |
| 6 | Verification layer | Critique, tests, evals, policy checks, or source checks before acceptance |
| 7 | Telemetry / run record | Captures cost/model notes, findings, seam marks, and handoff evidence |

This is why Module 1111 is not another "write a prompt" exercise. It tests whether the course's
ten Final Kata specs can behave as a delivery system.

## Scenario A — Operational factory run

**Participant state:** the learner completed module katas, collected generated role-agent specs,
verified them, and saved them as files.

**Goal:** run a top-level orchestrator without asking the participant to design orchestration from
scratch.

### Expected flow

1. The participant copies `factory-template/` into a sandbox repo.
2. The participant adapts Final Kata outputs through `STATION_ADAPTER.md` into `station-slots/`.
   Claude Code users copy the adapted stations into `.claude/agents/`. If a Final Kata spec is
   missing, the participant copies the matching fallback spec from `fallback-specs/`.
3. The participant fills `feature.md` with one running-case feature.
4. `CLAUDE.md` acts as the top-level orchestrator.
5. The orchestrator runs stations in order:
   `100 -> 200 -> 300 -> 400 -> 500 -> 700 -> 800 -> 900 -> 600 -> 1000`.
6. Each station writes its named artefact under `runs/<feature-slug>/`.
7. The line stops at an invalid station slot, hard-stop human gate, or missing upstream context that cannot be handled with a labelled training assumption.
8. The participant saves the transcript, station outputs, seam ledger, human gates, eval report,
   cost log, risk note, final recommendation, and run record.

### Evidence of success

| # | Evidence | File |
|---|----------|------|
| 1 | All 10 station slots present | `.claude/agents/*.md` or `station-slots/*.md` |
| 2 | Station registry valid | `station-registry.yaml` |
| 3 | Handoff map explicit | `handoff-map.yaml` / `CLAUDE.md` |
| 4 | Feature scoped | `feature.md` |
| 5 | Station outputs produced or documented stop | `runs/<feature-slug>/*.md` |
| 6 | At least 3 seam findings | `runs/<feature-slug>/seam-ledger.md` |
| 7 | At least 2 human gates | `runs/<feature-slug>/human-gates.md` |
| 8 | Eval report complete | `runs/<feature-slug>/eval-report.md` |
| 9 | Cost log complete | `runs/<feature-slug>/cost-log.md` |
| 10 | Risk note complete | `runs/<feature-slug>/risk-note.md` |
| 11 | Final recommendation complete | `runs/<feature-slug>/final-recommendation.md` |
| 12 | Lane 2 comparison complete or n/a | `runs/<feature-slug>/sdlc-factory-adaptation-note.md` or `n/a` |

### Failure signals to preserve

Do not hide these. They are the learning signal.

- A station slot is invalid or still a raw placeholder.
- A station writes no named output file.
- A downstream station asks for context the upstream artefact should have carried.
- A station tries to decide a human-owned gate.
- The run requires repeated premium-model reruns to look acceptable.

## Scenario B — Strategic factory evaluation

**Participant state:** the learner completed Scenario A and has a hand-wired run record.

**Goal:** evaluate an existing EPAM factory implementation and test how one course station could be
adapted into that environment. This supports later delivery-program work where teams apply factory
patterns to real customer repositories without treating any single implementation as the canonical
answer.

### Expected flow

1. Install or access the EPAM factory implementation through the approved CodeMie / marketplace path.
2. Run its knowledge/bootstrap step, such as `Use the knowledge-foundation skill`.
3. Select one course role spec that matches the implementation's guide or agent slots.
4. Copy only the delimited `chain:rules` block from that Final Kata output into the matching guide.
5. Run the same feature used in Scenario A, or a smaller equivalent if the implementation requires
   a narrower input.
6. Compare the output against the hand-wired run.
7. Write an adaptation note: System of Agency mapping, one station adaptation, comparison with the
   hand-wired run, risks, and an adopt / pilot / defer recommendation.

### Factory passport

Use this before recommending the implementation for a customer repository.

| Field | Question |
|-------|----------|
| Specialization | Which SDLC stage, role, or repository type does it serve best? |
| Owner | Who owns the asset and who approves changes? |
| Runtime | Where does it run: CodeMie, Claude Code, Codex, CI, client stack? |
| Context model | How does it load repo, Jira, Confluence, guides, and run history? |
| Agent model | Does it use skills, subagents, marketplace assistants, workflows, or CI jobs? |
| Inputs | What artefacts must exist before a run starts? |
| Outputs | What durable artefacts are produced and where are they saved? |
| Human gates | Which decisions pause for approval? |
| Verification | Which tests, evals, policy checks, or review gates run before acceptance? |
| Cost controls | How are model choice, token use, retries, and parallelism bounded? |
| Adaptation surface | Where can a course Final Kata spec be inserted without changing engine code? |
| Customer-readiness | What must change before use on a real client repository? |

### Comparison matrix

| Question | Hand-wired factory | EPAM factory implementation |
|----------|--------------------|-----------------------------|
| Where is station order defined? | `CLAUDE.md` | |
| Where do role rules live? | `.claude/agents/*.md` | |
| How is context loaded? | Saved files and station specs | |
| How is an invalid station slot handled? | Stop and record a registry finding | |
| How are human gates represented? | Run record and station instructions | |
| How are outputs verified? | Station self-check + learner seam review | |
| How are cost/model choices bounded? | Low-cost run protocol | |
| Which course spec transferred cleanly? | | |
| Which spec needed rewriting? | | |
| What would be unsafe on a customer repo? | | |

## Decision rule

Scenario A proves the learner can assemble an operational line from course artefacts.

Scenario B proves whether the learner can evaluate a real factory environment without treating it as
magic or as the canonical implementation for every team. The pass condition is a defensible
adaptation note that names:

- one role spec adapted into the implementation;
- one role spec or guide change that would be needed before broader use;
- one handoff or gate the implementation made stronger than the hand-wired run;
- one constraint that must be solved before using it on a customer repository.
