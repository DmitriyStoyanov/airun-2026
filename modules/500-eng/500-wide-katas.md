---
type: kata-series
series_id: 5.W
module_id: 500
title: Wide kata series - set up an AI coding workspace and ship a feature with tests
created: 2026-05-27
last_reviewed: 2026-06-24
status: review
persona: non-role-learner
reference_case: learner-project
superpower_moment: You shipped a small program end-to-end without writing code by hand - first as a supervised loop, then as an agent replay - and you hold a comparison that names where the agent saved time and where it went wrong.
end_to_end_artefact_folder: artefacts/500-wide/
tool_surface: [1, 5, 12]
mechanic_surface: [config-file, markdown, code-snippet, eval-table, runbook]
input_surface: [text, code, table]
output_surface: [markdown, code, yaml]
katas: [5.W.1, 5.W.2, 5.W.3, 5.W.4, 5.W.5, 5.W.6, 5.W.7, 5.W.8, 5.W.9]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Ship a tiny log-summariser command-line interface through the AI-assisted engineering loop: context setup, spec, implementation, independent tests, CI, refactor review, async agent task, code Q&A, and by-agent replay comparison.

*Persona:* non-role-learner. Someone who has shipped software and used an AI tool, but has not yet watched an AI coding agent work through a repo with evidence.

*Superpower moment:* You shipped a small program end-to-end without writing code by hand - first as a supervised loop, then as an agent replay - and you hold `by-hand-vs-agent.md`, a concrete comparison that says where the agent saved time, where it missed context, and which evidence a reviewer should ask for.

*Reference case:* learner-project. The default is a private sandbox repo, `logsum-sandbox` — a tiny command-line interface (CLI) that reads synthetic `events.csv` logs (`timestamp`, `level`, `service`, `message`) and writes a counted summary. You can tie it back to whatever subject you carried through the upstream modules — your own project, Meridian (Case A), or Kepler (Case B): name the `service` column after that system's services (Meridian's `checkout-service` / `cart-api`, Kepler's Claims API, or your own) so the tool reads as part of the platform you specced, designed, and architected. The CLI is identical either way; the connection is an optional overlay. Use a real backlog item instead only if it fits a 15-minute kata and holds no production or customer data. Stay on one repo across all nine katas.

*Artefact folder (curriculum repo):* `./modules/500-eng/artefacts/500-wide/` — you can find output examples there. Each kata after the first declares `consumes_from:` and has a fallback under `_fallbacks/`.

> *How to read every kata in this block.* Each title starts with a verb — read it as a command. The output mechanic varies across the nine (a rule/config file, Markdown notes, Python code, a CI workflow, a comparison table) so you practise a range of formats, not only prose. One kata (K 5.W.4) requires a **fresh AI session** to write the tests — do not test code in the same session that produced it. Each kata is hard-capped at ~15 minutes.
>
> *Default tool.* Use CodeMie Claude on EPAM engagements, or Claude Code / Cursor / GitHub Copilot / Codex with equivalent repo-read and file-write capability. The raw terminal commands are shown so you can read what the agent is doing; you may ask the agent to run them and show output before you approve.
>
> *Safety boundary.* Use synthetic logs only. Do not paste production logs, names, emails, tokens, or customer records into the sandbox or an AI session.

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 5.W.1 — Set up the workspace

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** authoring a one-screen rule file the AI client loads before it edits the repo.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude or Claude Code in a private Git repo; VS Code or Cursor as editor.
- Alternatives: GitHub Copilot Chat or any AI chat plus manual file edits.
- If you don't have access: draft the rule file in Markdown and paste it into each chat session before asking for code.

**Challenge.** An AI coding session without repo rules starts from guesses. The first engineering move is to write the small context file the agent sees every time, then prove it loaded that file.

**Input.** A private sandbox repo, `logsum-sandbox`, with no real data. Preflight: Git works, Python 3.11+ works, your AI coding client opens in the repo root.

**Goal.** `CLAUDE.md` or `AGENTS.md` at repo root, 30 lines or fewer, with four sections: project context, conventions, utilities to prefer, and escalation gates.

**Superpower moment.** A fresh session starts with the repo's rules instead of asking you to repeat them.

**Steps.**
1. Create or open the private sandbox repo.
2. Ask the AI to write the rule file from this brief:
   ```
   Write CLAUDE.md at repo root. Keep it under 30 lines.
   Sections:
   - Project context: tiny CLI that summarises synthetic events.csv logs.
   - Conventions: code in src/, tests in tests/, data in data/.
   - Utilities to prefer: Python 3.11 standard library, ruff, pytest.
   - Escalation gates: stop before dependencies; synthetic data only;
     never overwrite spec.md after sign-off without asking.
   Report the final line count.
   ```
3. Read every line. Remove invented framework details.
4. Close and reopen the session. Ask: `Summarise the rule file you loaded, by section, and cite the filename.`
5. Save the answer in `context-load-check.md`.

**Tips:**
- Rule file in the wrong folder -> the agent does not load it; place it at repo root.
- Rule file grows into a stack guide -> keep stack detail in later docs, not in always-loaded context.
- AI invents FastAPI, pandas, or cloud services -> remove anything outside the sandbox brief.

**Outcome.** You can create and verify the context file an AI coding agent reads before it edits code.

**Links.**
- [AGENTS.md specification](https://agents.md/)
- [Anthropic - Equipping agents with Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

---

##### Kata K 5.W.2 — Write the feature spec

```yaml
kata_id: 5.W.2
consumes_from: 5.W.1
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** writing a small feature spec before asking AI to implement code.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor.
- Alternatives: any AI chat plus Markdown editor.
- If you don't have access: write the spec by hand from the prompt below.

**Challenge.** If the first durable file is code, the team has no contract to check. A spec gives the implementation and the tests one shared reference.

**Input.** Rule file from K 5.W.1. If you skipped it, paste the fallback rule-file summary into the session before starting.

**Goal.** `spec.md` with sections: Goal, Inputs, Outputs, Normalisation rules, Grouping rule, Aggregation, Edge cases, CLI, Out of scope.

**Superpower moment.** You can show what the program should do before any code exists.

**Steps.**
1. Open a planning session. Tell the AI no code may be written yet.
2. Paste:
   ```
   Help me draft spec.md for a tiny CLI.
   Input: events.csv with timestamp, level, service, message.
   Output: summary.csv with one row per event group.
   Ask and answer these spec questions:
   1. Exact group key.
   2. Normalisation rules.
   3. Count only, or first_seen / last_seen too.
   4. Missing level behaviour.
   5. Malformed timestamp behaviour.
   6. Empty input behaviour.
   7. CLI flags and exit codes.
   8. Explicit out-of-scope items.
   Then write spec.md with the section list above.
   ```
3. Read the spec as a stranger. Replace vague rules with exact rules.
4. Add one `## Signed off` line with your name or initials and date.
5. Save.

**Tips:**
- "Group similar events" -> define the exact key.
- Edge cases absent -> tests will inherit the gap.
- Spec follows generated code -> restart; the spec must precede implementation.

**Outcome.** You can write a small implementation contract that later code and tests can check.

**Links.**
- [GitHub Spec Kit](https://github.com/github/spec-kit)

---

##### Kata K 5.W.3 — Implement against the spec

```yaml
kata_id: 5.W.3
consumes_from: 5.W.2
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** driving AI implementation from a signed-off spec while reviewing the diff before file writes land.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor.
- Alternatives: AI chat that can generate a patch you apply by hand.
- If you don't have access: implement the tiny CLI manually and keep the same diff-review checklist.

**Challenge.** AI can generate working-looking code that quietly contradicts the spec. The bounded move is to ask for a diff, read the diff against `spec.md`, then run one sample.

**Input.** `spec.md` from K 5.W.2. If you skipped it, use the fallback `spec.md`.

**Goal.** `src/logsum.py` plus `data/sample_events.csv` and `data/summary.csv`, with a sample run matching the spec.

**Superpower moment.** You can move from spec to running code without accepting an unread diff.

**Steps.**
1. Ask the AI:
   ```
   Implement src/logsum.py against spec.md.
   Python standard library only. Add __main__ so it runs as:
   python -m src.logsum data/sample_events.csv data/summary.csv
   Also create data/sample_events.csv with one duplicate group and
   one edge case. Show me the diff before applying files.
   ```
2. Read the diff against `spec.md`. Look for missing-level handling, timestamp handling, and dependency additions.
3. Approve only after the diff matches the spec.
4. Run the sample command or ask the AI to run it and show output.
5. Add `## Implementation notes` to `spec.md` with one surprise or decision.

**Tips:**
- AI adds pandas despite the rule file -> reject the diff.
- Missing-level rows disappear -> restore the `unknown` behaviour from the spec.
- Sample data has no duplicate rows -> the summary path was not exercised.

**Outcome.** You can guide an AI implementation and verify the first run against the signed-off spec.

**Links.**
- [Python csv module](https://docs.python.org/3/library/csv.html)

---

##### Kata K 5.W.4 — Write tests in a fresh session

```yaml
kata_id: 5.W.4
consumes_from: 5.W.3
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** generating tests from the spec in a session that has not seen the implementation.

**Tools, cost, and access:**
- Primary tool: a fresh AI session plus pytest.
- Alternatives: any second AI chat; a different model family is better.
- If you don't have access: write the tests by hand from `spec.md` and record that isolation was manual.

**Challenge.** Tests written by the same session that produced the implementation share its blind spots. A fresh session tests the contract, not the author's assumptions.

**Input.** `spec.md` and working `src/logsum.py` from K 5.W.3. If you skipped K 5.W.3, use the fallback implementation-state note.

**Goal.** `tests/test_logsum.py` with at least eight tests, generated without reading `src/logsum.py`, plus a local test run result.

**Superpower moment.** Your test author has not seen the implementation, so test failures can reveal a real spec violation.

**Steps.**
1. Open a fresh session. Do not continue the implementation session.
2. Paste only `spec.md` and this instruction:
   ```
   Write pytest tests from this spec only.
   Do not read src/logsum.py.
   Cover every rule and edge case: grouping, normalisation,
   missing level, malformed timestamp, empty input, bad input exit,
   and CLI invocation. Create tests/test_logsum.py and fixtures.
   ```
3. Run `pytest -v`.
4. For each failure, decide: implementation bug, test bug, or spec ambiguity.
5. Record the isolation method and the decision for one failure in `test-notes.md`.

**Tips:**
- Test file names implementation helpers not present in the spec -> the session peeked at code.
- All tests pass but miss the hardest edge case -> add the missing test before moving on.
- AI weakens a failing test -> fix the correct side, not the assertion.

**Outcome.** You can produce independent tests that check the spec rather than copying the implementation's assumptions.

**Links.**
- [pytest documentation](https://docs.pytest.org/)

---

##### Kata K 5.W.5 — Open a PR and survive CI

```yaml
kata_id: 5.W.5
consumes_from: 5.W.4
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** wiring one server-side CI workflow and recovering one red run to green.

**Tools, cost, and access:**
- Primary tool: GitHub Actions free tier, GitHub CLI or web UI, CodeMie Claude / Claude Code.
- Alternatives: GitLab CI or Bitbucket Pipelines.
- If you don't have CI access — or a live CI queue would blow the 15-minute box — write the workflow file and run the red-then-green recovery against a local `ruff check .` plus `pytest -v`, captured in `docs/ci.md`.

**Challenge.** Local checks depend on the engineer's machine. CI is the shared gate every tool has to pass.

**Input.** Tests from K 5.W.4. If you skipped it, use the fallback test-state note.

**Goal.** `.github/workflows/ci.yml` that runs `ruff check .` and `pytest -v`, plus one PR whose CI goes red once and then green after the correct fix.

**Superpower moment.** You watched a server-side gate catch or enforce the same evidence, independent of the AI client.

**Steps.**
1. Ask the AI to create a branch and write `.github/workflows/ci.yml`:
   ```
   Add a GitHub Actions workflow for Python 3.11.
   Trigger on push and pull_request.
   Run ruff check . and pytest -v.
   Keep the workflow under 40 lines. No secrets and no Docker.
   ```
2. Open a PR.
3. Let CI run. If it is green immediately, inspect whether tests actually ran.
4. If red, paste the failing log back to the AI and ask it to diagnose whether the bug is in code, test, or workflow.
5. Push the correct fix. Save the CI result link or summary in `ci-notes.md`.

**Tips:**
- Workflow in the wrong folder -> CI does not run; path must be `.github/workflows/<name>.yml`.
- Red CI fixed by deleting a test -> reject that fix unless the test is wrong and the rationale is written.
- PR body has no evidence -> add what ran and what changed.

**Outcome.** You can make an AI-assisted change pass a server-side gate and read the gate when it fails.

**Links.**
- [GitHub Actions quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart)

---

##### Kata K 5.W.6 — Refactor with diff review

```yaml
kata_id: 5.W.6
consumes_from: 5.W.5
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** reviewing an AI refactor diff for silent removals before accepting it.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor.
- Alternatives: any AI chat plus manual diff review.
- If you don't have access: refactor one function by hand and keep the same removal log.

**Challenge.** AI refactors often remove code that looks redundant but carries an edge case. The practice is to read removed lines before admiring cleaner code.

**Input.** Green PR / local state from K 5.W.5. If you skipped it, use the fallback CI-state note.

**Goal.** A refactored `src/logsum.py`, tests still green, and `refactor-notes.md` with one removed line and a keep / restore / document decision.

**Superpower moment.** You can catch a silent behavioural change before it merges.

**Steps.**
1. Ask:
   ```
   Refactor the messiest function in src/logsum.py for clarity.
   Do not change observable behaviour.
   Show the diff before applying it.
   ```
2. Read every removed line. Focus on guards, default values, and exception paths.
3. Write `refactor-notes.md`:
   ```
   ## Removed by AI in the refactor
   - <line or behaviour>. AI reason: <reason>.
     My decision: keep removed / restore / document.
   ```
4. Apply the approved refactor.
5. Run `pytest -v`. If tests fail, restore behaviour rather than weakening tests.

**Tips:**
- "No behaviour change" accepted without tests -> run the tests.
- Removed guard treated as cleanup -> compare against spec edge cases.
- Notes skipped -> the next reviewer cannot see what you checked.

**Outcome.** You can review an AI refactor by inspecting what disappeared, not only what looks cleaner.

**Links.**
- [Git diff documentation](https://git-scm.com/docs/git-diff)

---

##### Kata K 5.W.7 — Hand a small task to an agent

```yaml
kata_id: 5.W.7
consumes_from: 5.W.6
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** handing one bounded change to an agent and requiring a provenance note before review.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor in agent or plan-execute mode.
- Alternatives: a manual plan followed by AI-generated patch chunks.
- If you don't have agent mode: run the same task supervised and label the evidence as supervised fallback.

**Challenge.** Async agent work saves time only when the task is bounded and the evidence is visible. A PR without provenance is a review problem.

**Input.** Refactored green state from K 5.W.6. If you skipped it, use the fallback refactor note.

**Goal.** A `min-count-flag` branch or PR adding `--min-count N`, plus a PR provenance note.

**Superpower moment.** You can delegate a small engineering change and still know what context the agent used and what it did not verify.

**Steps.**
1. Switch to plan mode. Ask:
   ```
   Plan this task. Do not execute until I approve:
   Add --min-count N to src/logsum.py. When set, output only
   groups whose count is >= N. Default behaviour stays unchanged.
   Update spec.md and tests/test_logsum.py.
   ```
2. Review the plan. Remove any step outside the task boundary.
3. Approve execution.
4. Before pushing, ask for a provenance note with model, context loaded, files changed, plan deviations, and untested items.
5. Review the diff against the note. If the note omits a changed file, ask the agent to correct the note.

**Tips:**
- Task too broad -> agent opens a messy PR; shrink to one flag or one behaviour.
- Provenance note written after review -> ask for it before you inspect.
- Default behaviour changes -> add a regression test.

**Outcome.** You can hand a bounded task to an agent and make the review evidence visible.

**Links.**
- [Anthropic - Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

---

##### Kata K 5.W.8 — Ask the code questions with citations

```yaml
kata_id: 5.W.8
consumes_from: 5.W.7
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.7.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** asking plain-language questions about code and verifying file-line citations by hand.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor chat over the repo.
- Alternatives: any AI chat with pasted file excerpts.
- If you don't have repo-reading AI: ask the questions manually with `rg` and record the citations yourself.

**Challenge.** AI answers about code sound grounded even when the citation is one helper above the real rule. The bounded move is ask, cite, verify.

**Input.** Repo state after K 5.W.7. If you skipped it, use the fallback agent-task note.

**Goal.** `questions.md` with three Q&A entries, each naming files read, answer, file-line citations, and a verification verdict.

**Superpower moment.** You can use AI to interrogate code and still catch citation drift.

**Steps.**
1. Ask three questions:
   ```
   Answer these about the repo. For each:
   1. Name files read.
   2. Answer in plain language.
   3. Cite file:line for every factual claim.
   4. Name anything you could not verify.
   Questions:
   - Where is the grouping rule?
   - How is missing level handled?
   - How do I run tests and CI locally?
   Save the answers to questions.md.
   ```
2. Open every cited file-line.
3. Mark each citation correct, off-by-N lines, wrong rule, or unverifiable.
4. Append a `## Verification` section to `questions.md`.
5. Fix one wrong or imprecise answer if you find it.

**Tips:**
- Citation points near the claim, not at the claim -> mark off-by-N.
- Answer cites generated docs but not source -> ask for source-code citation.
- Verification skipped because answer sounds plausible -> open the file.

**Outcome.** You can get grounded code answers from AI and verify whether the grounding is real.

**Links.**
- [ripgrep project](https://github.com/BurntSushi/ripgrep)

---

##### Kata K 5.W.9 — Redo it by agent and compare

```yaml
kata_id: 5.W.9
consumes_from: 5.W.8
dependency_fallback: artefacts/500-wide/_fallbacks/5.W.8.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** replaying the supervised workflow as an agent task and comparing results with specific deltas.

**Tools, cost, and access:**
- Primary tool: CodeMie Claude / Claude Code / Cursor in plan-execute mode.
- Alternatives: any AI coding agent that can produce a branch or patch.
- If you don't have agent mode: run a second supervised pass and record it as a limited replay.

**Challenge.** The lesson is not that the agent can produce code. The lesson is the difference between supervised work and async work on the same task.

**Input.** `questions.md`, provenance note, refactor notes, tests, CI workflow, and spec from K 5.W.1-8. If you skipped K 5.W.8, use the fallback Q&A note.

**Goal.** `by-hand-vs-agent.md` with six sections: what both produced, where the agent saved time, where it went wrong or shorter, what the agent did better, what you learned about supervised versus async, and what you would do differently.

**Superpower moment.** You can quote concrete evidence about when to supervise an AI coding agent and when to delegate.

**Steps.**
1. Ask the agent to plan a replay of K 5.W.2-6 in one pass on a new branch:
   ```
   Plan a replay of the logsum feature from spec to CI.
   Use the same intended behaviour as spec.md.
   Produce code, tests, CI, one refactor, and a provenance note.
   Do not execute until I approve the plan.
   ```
2. Review the plan. Approve only if it names spec, implementation, tests, CI, and provenance.
3. Let the agent execute or produce the patch.
4. Compare the replay output against your supervised chain.
5. Fill `by-hand-vs-agent.md`:
   ```
   # K 5.W.9 - By-hand vs by-agent comparison

   ## What both produced
   ## Where the agent saved time
   ## Where the agent went wrong or shorter
   ## What the agent did better
   ## What I learned about supervised vs async
   ## What I would do differently next time
   ```

**Tips:**
- Comparison skipped -> the kata output is missing.
- Agent replay judged only by green tests -> compare evidence, provenance, and edge cases too.
- "Agent did fine" with no examples -> write at least three specific deltas.

**Outcome.** You have the comparison artefact that lets non-engineers reason about supervised versus async agent work.

**Links.**
- [Anthropic - Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

---

**Final repo state after K 5.W.9**

```
logsum-sandbox/
├── CLAUDE.md
├── context-load-check.md
├── spec.md   # includes the ## Implementation notes section from K 5.W.3
├── test-notes.md
├── ci-notes.md
├── refactor-notes.md
├── questions.md
├── by-hand-vs-agent.md
├── src/logsum.py
├── tests/test_logsum.py
├── data/sample_events.csv
└── .github/workflows/ci.yml
```

The carry-forward artefact is `by-hand-vs-agent.md`, backed by the repo evidence chain above.
