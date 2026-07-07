---
type: kata-series
series_id: 5.D
module_id: 500
title: Deep kata series — agent harness, spec-driven delivery, and independent review
created: 2026-05-27
last_reviewed: 2026-06-24
status: review
persona: role-specialist
reference_case: learner-project
superpower_moment: A merge-ready pull request carrying the full ten-artefact evidence chain — context bundle, Skill, CI gate, spec or delta, plan and tasks, session log, independent tests, seven-lens review, adversarial pass, provenance block — that any downstream role can audit cold.
end_to_end_artefact_folder: artefacts/500-deep/
tool_surface: [2, 5, 12]
mechanic_surface: [config-file, code-snippet, eval-table, critique-deck, adr]
input_surface: [text, code, table]
output_surface: [markdown, code, yaml]
katas: [5.D.1, 5.D.2, 5.D.3, 5.D.4, 5.D.5, 5.D.6, 5.D.7, 5.D.8, 5.D.9, 5.D.10, 5.D.11, 5.D.12, 5.D.13]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Produce a feature evidence chain on a real repo — context bundle → portable Skill → CI gate → spec or delta → plan and tasks → supervised implementation with session log → independent tests in an isolated session → seven-lens review → adversarial pass → PR provenance block — that any downstream role can audit cold without asking the engineer to reconstruct the session.

*Persona:* role-specialist. An engineer who ships AI-assisted code and is responsible for the merged result.

*Superpower moment:* A merge-ready pull request carrying the full ten-artefact evidence chain — context bundle, Skill, CI gate, spec or delta, plan and tasks, session log, independent tests, seven-lens review, adversarial pass, provenance block — that any downstream role can audit cold.

*Reference case:* learner-project. Use one real repo and one real feature across the whole series. If you have no real repo, the K 5.W.1–5 sandbox is an acceptable substitute; record the substitution in `sessions/<task-id>/session-log.md` so the chain reads honestly. Switching repos mid-series breaks the carry-forward and forces a context reload every kata. Whatever subject you carried through the upstream modules — your own project, Meridian (Case A), or Kepler (Case B) — implement the feature you architected there, and let the Architecture Context Pack (ADRs + NFR budgets) seed your context bundle in K 5.D.1. On the Meridian case, a ready-made fit is the Phase-3 LLM-personalization panel whose architecture impact you analyzed in the Architecture module's flagship kata — that analysis becomes the spec or delta you implement here.

*Artefact folder (curriculum repo):* `./modules/500-eng/artefacts/500-deep/` — you can find output examples there. Each kata after the first declares `consumes_from:` with a fallback under `_fallbacks/`; each kata also writes to its canonical repo path in the table below.

Thirteen katas, thirty minutes each, including reading. All assume a working agentic coding setup (Claude Code, Cursor, GitHub Copilot, Codex, Goose, Junie, Kiro, or equivalent) and at least one application stack you can edit.

> *Default tool.* Use CodeMie Claude (the EPAM-provisioned Claude Code) on EPAM engagements, or any equivalent agentic client (Claude Code, Cursor, GitHub Copilot, Codex) with repo-read and file-write access.

The katas group into five core phases plus an advanced extension, composing into a single arc: **ship one AI-assisted feature from blank context to merged PR, where every downstream consumer can audit the full decision chain without asking the author a single question**. Each kata produces an artefact the next kata consumes.

**Core path (10 katas, ~5 hours):** K 5.D.1, K 5.D.2, K 5.D.3, **either K 5.D.4 or K 5.D.5**, K 5.D.6, K 5.D.7, K 5.D.8, K 5.D.9, K 5.D.10, K 5.D.11.

**Advanced extension (+2 katas, +1 hour):** K 5.D.12 and K 5.D.13.

**Selection rule for K 5.D.4 vs K 5.D.5.** Pick K 5.D.4 (greenfield feature spec) when the feature is net-new. Pick K 5.D.5 (brownfield delta) when the change modifies behaviour visible to existing callers. A team doing both in one sprint runs both. K 5.D.6 consumes whichever artefact was produced.

| Phase | Katas | What it produces |
|---|---|---|
| 1. Infrastructure (run once) | K 5.D.1, K 5.D.2, K 5.D.3 | Context bundle + portable Skill + CI required-check |
| 2. Specification | K 5.D.4 or K 5.D.5, K 5.D.6 | Spec or delta + plan and tasks |
| 3. Implementation | K 5.D.7, K 5.D.8 | Code + session log + independent tests |
| 4. Verification | K 5.D.9, K 5.D.10 | Seven-lens review + adversarial findings |
| 5. Delivery | K 5.D.11 | PR with provenance block and linked evidence |
| 6. Advanced extension | K 5.D.12, K 5.D.13 | Architectural debate summary + replay packet |

**Safety preflight.** Before committing any kata artefact, inspect it for secrets, credentials, customer data, private URLs, access tokens, incident details, proprietary roadmap content, and license-sensitive copied code. Never paste production secrets or customer data into AI tools. Redact sensitive fields or store sensitive artefacts only in an approved internal location.

**Tool-support note.** Tool behaviour changes quickly. Commands, file paths, and native support below are accurate as of the publication date. If your client differs, use the manual fallback and document the limitation. A Skill folder, an `/init` prompt, a CI workflow, or a replay-packet template is portable as a workflow artefact; native loading depends on the client.

---

**Context isolation standard.** Several katas (K 5.D.4, K 5.D.8, K 5.D.9, K 5.D.10, K 5.D.12) require an agent session that has not seen the prior work. *Same client, new tab* and *same client, new window* almost never qualify — most agentic clients share repo context, working-directory state, "memory" features, and conversation history across tabs and windows in the same profile. Use one of the three methods below, ranked by isolation strength:

| Tier | Method | What you get |
|---|---|---|
| **A (strongest)** | Different client *or* different model family (Claude Code → ChatGPT, Cursor → Claude Code, Claude → Gemini) | No shared memory, no shared repo state, different model priors |
| **B (acceptable)** | Same client, *different account or different OS user profile* — re-authenticated, no shared chat history, memory / cross-conversation features disabled and verified | Fresh state, same model priors |
| **C (last resort)** | Same client, same profile, **new conversation with the client's memory or cross-conversation features explicitly disabled and verified before pasting any prior artefact** | Fresh conversation only — risky if any cross-conversation feature is on; verify before pasting |

**Not acceptable as isolation:** same client + new tab; same client + new window; same client + new conversation while a memory or projects feature is active; copy-pasting a prompt into a side-pane in the same workspace.

When a kata requires isolation, record the method used (A / B / C) in the kata's artefact. If you can only meet tier C — or cannot meet any tier — downgrade the kata to *"limited isolation"* in the artefact and name the specific feature that may have leaked context. Honest downgrade beats false confidence.

---

**Canonical artefact paths.** Every kata writes to one canonical location so the PR provenance block (K 5.D.11) can link a predictable trail. Where a repo already enforces different conventions, override these — but record the override in `docs/ci.md` so the next engineer can find the artefacts.

| Kata | Artefact(s) |
|---|---|
| K 5.D.1 — context bundle | Hot: client's conventional path (`CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc`). Warm: `docs/context/stack.md`. Cold placeholder: `context/cold/README.md`. Gap log: `context/cold/gap-log.md`. Legacy instructions (if any): `docs/context/legacy-instructions.md`. |
| K 5.D.2 — Skill + rule fragment | `skills/<skill-name>/SKILL.md` (+ optional `skills/<skill-name>/references/`). Repo-fact paragraph appended to the hot file from K 5.D.1. |
| K 5.D.3 — CI gate | Workflow: `.github/workflows/<gate>.yml` (or platform equivalent). Check script: `scripts/ci/<check>.sh`. Admin step + README: `docs/ci.md`. |
| K 5.D.4 — greenfield spec | `specs/<feature-id>/spec.md` (NFR budget in the same file or `specs/<feature-id>/nfr.md`). Audit findings: `specs/<feature-id>/audit.md`. |
| K 5.D.5 — brownfield delta | `changes/<change-id>/delta.md` (includes preserved-behaviour, ADDED, MODIFIED, REMOVED, REMOVED audit, risk note). |
| K 5.D.6 — plan + tasks | Greenfield: `specs/<feature-id>/plan.md` + `specs/<feature-id>/tasks.md`. Brownfield: `changes/<change-id>/plan.md` + `changes/<change-id>/tasks.md`. |
| K 5.D.7 — session log | `sessions/<task-id>/session-log.md` (one folder per task; `<task-id>` matches the task ID from K 5.D.6). |
| K 5.D.8 — independent tests | Follow the **repo's own test convention** — Python: `tests/...`; Node: `__tests__/...` or `<src>/<name>.test.ts`; Java: `src/test/java/...`; Go: `<pkg>/<name>_test.go`. Record the chosen path in `sessions/<task-id>/session-log.md`. |
| K 5.D.9 — seven-lens review | `reviews/<pr-or-task-id>/review.md`. |
| K 5.D.10 — adversarial findings | **Appended as a final section to `reviews/<pr-or-task-id>/review.md`** — single review file with all evidence. Not a separate file. The provenance block links one review URL, not two. |
| K 5.D.11 — PR provenance block | PR body. Links every prior artefact above. |
| K 5.D.12 — debate (advanced) | `docs/decisions/<feature-id>-debate.md`. |
| K 5.D.13 — replay packet (advanced) | `docs/replay/<run-id>-packet.md`. |

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 5.D.1 — Bootstrap a layered context bundle for a real repo

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** deriving a layered hot/warm/cold context bundle from a real repo by running an agent exploration pass, trimming the hot file to one screen, verifying one warm claim against the code, and recording the cold gaps the agent cannot infer.

**Tools, cost, and access:**
- Primary tool: any agentic coding client that can read a repo (Claude Code, Cursor, Copilot, Junie, Goose). Free tier acceptable.
- Required input: one sandbox or team repo with ≥ 10 source files and one non-trivial dependency. A freshly scaffolded `hello-world` is too shallow — the trimming step has no signal.
- Carried-forward input: the Architecture Context Pack from the Architecture module — its ADRs and NFR budgets are the ideal seed for your warm-context layer, so the agent works inside the boundaries you set upstream. (Optional: any architecture notes your team already has.)
- If your client can't read the repo automatically: clone locally and paste `tree -L 2` plus the top-level README into a chat session.

**Challenge.** Every L3 AI workflow sits on a layered context bundle. The hot layer is what the agent reads on every task; the warm layer is reference loaded on demand; the cold layer is archived history. The default failure is the hot file ballooning to six screens within a week — every session pays the cost and the engineer's actual rules disappear into noise. The L3 move is to keep the hot file under one screen and push everything else into warm or cold.

**Input.** A repo you actually use (sandbox or team — not merely cloned). Knowledge of which AI client your team uses (Copilot, Junie, Claude Code, Cursor) so you write the hot file at the right path. A scratch file for the cold-gap log.

**Goal.** A one-screen hot file at the client's conventional path (60–80 lines), a verified warm file at `docs/context/stack.md` naming language/framework/build/test/one architectural constraint, and a cold placeholder + gap log at `context/cold/` listing ≥ 3 honest gaps — readable by another engineer in under one minute who can name the stack, the top constraint, and where to look for deeper reference.

**Superpower moment.** Every later kata in this series reads from a context bundle you can trust — one screen the agent loads on every task, with the gaps named honestly instead of hidden.

**AI speed/scale moment.** The agent reads the whole repo and drafts the hot file plus the warm stack reference in one exploration pass — minutes, not the hours of manual archaeology — so your effort moves from writing the bundle to trimming and verifying it.

**Steps.**
1. Run the agent exploration pass with this prompt — or, if your client supports it, the built-in `/init` command. Let the agent produce both a draft hot file and a longer stack reference:
   ```
   Read this repo. Propose:
   1. One short hot file (≤ 80 lines) with the rules I should give
      every future session — written at {{HOT_FILE_PATH}} for my
      client.
   2. One longer stack reference for docs/context/stack.md naming
      language, framework, build tool, test runner, and one
      architectural constraint.
   Be explicit about which file should hold each piece of context.
   Do NOT overwrite existing AI instructions.
   ```
2. Trim the hot file to one screen. Cross out everything that's reference rather than rule. *"Use the testing framework specified in the warm context"* belongs in hot. *"All test files end in `_test.go` and run with `go test ./...`"* belongs in warm.
3. Verify one warm claim against the code. Pick one factual line — *"The repo uses Postgres 15 with `pgx`"*, *"All HTTP handlers live under `internal/api/handlers/`"* — and grep the import or open one handler. A wrong warm claim compounds in every later session:
   ```
   In docs/context/stack.md you wrote: "{{CLAIM}}".
   Find me the file:line that proves this claim. If it's wrong,
   say so explicitly.
   ```
4. Record three cold gaps in `context/cold/gap-log.md` — a deprecated path nobody removed, a verbal decision six months ago, an incident that shaped a current pattern. The gap log names the gaps; it doesn't have to *contain* the history. Add `context/cold/README.md` as a one-paragraph index.
5. Preserve any existing AI instructions verbatim, or move them to `docs/context/legacy-instructions.md`. Never silently overwrite.
6. Commit. One commit, message: *"Bootstrap layered context bundle (hot/warm/cold) — first pass."*
7. *(Optional, structured-data mechanic.)* Deliver `context/cold/gap-log.md` as a YAML file, one gap per `- description / discovery_event / refresh_trigger` block, so the gap log is machine-greppable on the next refresh.

**Human-owned call.** You decide which inferred conventions are real rules, which warm claim you verify against the code, and which gaps stay named honestly — the agent drafts the bundle; you ratify what becomes always-on context.

**Tips:**
- Hot file over 80 lines — the agent dumped everything because you didn't stop it; trim ruthlessly.
- Pasting the entire stack guide into the hot file — convenient and wrong; stack details belong in warm.
- Promoting the agent's draft unchanged — treat it as a hypothesis; even one wrong sentence in always-on context poisons every later session.
- Skipping the gap log — a bundle without honest gaps drifts into confident hallucination.
- Deleting existing instructions — never delete; preserve verbatim or relocate explicitly.
- Generating once and never refreshing — the bundle rots the moment the stack shifts; re-run the audit when reality changes.

**Outcome.** You have a v1 layered context bundle committed to a real repo. Every later Deep kata reads from this substrate.

**Links.**
- [AGENTS.md specification](https://agents.md/) — tool-agnostic hot-file format.
- [Anthropic — Equipping agents with Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) — context-as-infrastructure framing.
- Architecture — Architecture Context Pack — optional upstream input.

---

##### Kata K 5.D.2 — Convert an ad-hoc prompt into a portable Skill

```yaml
kata_id: 5.D.2
consumes_from: 5.D.1
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** splitting one re-used personal prompt into a portable Skill (`SKILL.md`) and a repo-specific rule fragment, then load-testing the Skill to confirm zero repo-fact leakage.

**Tools, cost, and access:**
- Primary tool: any text editor (free). Optional: a Skill-compatible client (Claude Code, Cursor with Skills, Goose) for the native-load test.
- Required input: one prompt you've personally used ≥ 3 times. Personal prompts are better — the leakage problem is more concrete with your own text. Fallback: the starter `pre-mortem` prompt from this module's materials.
- Reference: any course-shipped Skill (`skills/pre-mortem/SKILL.md`) as a structural example.

**Challenge.** The single highest-impact move in personal AI workflow is to take a prompt you've re-typed three times and turn it into a Skill. The single most common failure is leakage: the engineer pastes the prompt into `SKILL.md`, ships it, and discovers months later that the Skill quietly assumed *"our repo uses pytest"*. The Skill no longer travels — it's tied to one repo, and applying it elsewhere produces confidently wrong output. The boundary between Skill and repo context is the same as between portable workflow and local convention.

**Input.** An ad-hoc prompt you've used ≥ 3 times in the last month (half a page to two pages). The starter Skill at `skills/pre-mortem/SKILL.md` as a structural reference. A scratch file with two columns: *Workflow (Skill)* and *Repo facts (rule fragment)*.

> If you skipped K 5.D.1, use the context bundle sample as the hot file you append the repo-fact paragraph to. (Dependency-fallback rule.)

**Goal.** A new folder `skills/<your-skill-name>/SKILL.md` with YAML frontmatter (`name`, `description`) and instructions containing zero repo-specific facts, plus a paragraph in the hot rule file (or warm context bundle) capturing the repo facts the original prompt embedded, plus a compatibility note naming which clients load natively, the manual-load fallback, and one known limit — verified by one end-to-end run (native or manual paste-in).

**Superpower moment.** A prompt you'd re-typed for months now travels with you to any repo as a portable Skill, with the repo-specific facts cleanly separated out so it stays useful on a stack it has never seen.

**AI speed/scale moment.** The agent drafts the `SKILL.md` body and flags candidate repo-facts to extract in one pass, turning a prompt you have re-typed for months into a portable asset — so your effort moves from re-explaining the workflow to load-testing it for leakage.

**Steps.**
1. Read your prompt aloud and split sentence-by-sentence into two columns. *"Always produce three failure modes"* → workflow. *"Our retry policy is 3 attempts with 200ms backoff"* → repo fact. *"Use `pytest.mark.integration`"* → repo fact. *"Output as Markdown with one heading per failure mode"* → workflow.
2. Write the `SKILL.md` frontmatter. Pick a name (lowercase, hyphenated, verb-phrase: `pre-mortem`, `decompose-feature`, `release-notes-draft`). Write `description` (Skill cap 1024 chars) as one sentence routing-grade — starts with a verb, names the trigger, names the output.
3. Write the body with this prompt. Pull the workflow column. Use action verbs (read, ask, produce, do not produce). Number the steps. Generalize repo-specific concretes: *"the repo's test runner"*, not *"pytest"*:
   ```
   I'm converting a re-used prompt into a portable Skill. Here's
   my split into Workflow and Repo-facts columns:
   Workflow column:
   {{PASTE WORKFLOW LINES}}
   Repo-facts column (for separate rule fragment, NOT in Skill):
   {{PASTE REPO-FACTS LINES}}
   Draft skills/<name>/SKILL.md with YAML frontmatter (name,
   description as one routing-grade sentence) and numbered
   workflow steps. Generalize any tool, framework, or path
   reference — say "the repo's test runner", not "pytest". No
   repo facts in the body.
   ```
4. Extract repo facts to a separate file. Paste the repo-facts column into a paragraph in the hot rule file under a heading like *"Pre-mortem context for this repo"*.
5. Load-test the Skill against a sample task — one simple native trigger, or one manual paste-in. Write at the top of `SKILL.md`: *"Verified manual paste-in on [client] (YYYY-MM-DD). Native loading: confirmed on [client] / not yet tested elsewhere."*:
   ```
   I'm load-testing the Skill at skills/<name>/SKILL.md against
   a sample task. Trigger it natively if you support Skills, or
   paste the body as a system message. Then run the Skill against
   this input:
   {{SAMPLE INPUT}}
   Show me the output. Note any repo-specific assumption the Skill
   smuggled in — that's a leak I need to extract.
   ```
6. Leakage self-check. Grep mentally for: stack names (Python, FastAPI, Postgres), tool names (pytest, Jest, ESLint), repo paths (`services/orders/`), domain words (orders, customers, invoices), internal system names, confidential rules. Each match is a leak — move to the rule fragment. The clean Skill should be readable by someone on a different repo and still useful.
7. *(Optional, structured-metadata mechanic.)* Add a `compatibility:` block to the `SKILL.md` frontmatter as structured YAML (`tested_clients: [...]`, `manual_fallback: "..."`, `known_limits: [...]`) so the next engineer can grep compatibility status across all Skills.

**Human-owned call.** You own the Skill / rule-fragment boundary — which sentence is portable workflow and which is a repo fact that must move out — because a leaked fact stays invisible until the Skill breaks on a stack it has never seen.

**Tips:**
- *"Use pytest"* in the Skill body — that's a repo fact; the Skill should say *"use the testing framework specified in the warm context"*. Repo-facts kill portability.
- `description` too vague to route on — *"Helps with code review"* won't get triggered; *"Run a behaviour-preservation review on a diff touching public APIs"* will.
- Pasting a worked example into the body — long examples bias output toward the example's shape; move to `references/` and load on demand.
- Skipping the load-test — a Skill that's never been triggered is a draft, not a Skill; even a manual paste-in counts.
- Treating the rule fragment as optional — every Skill produces a rule fragment unless the original prompt had zero repo facts.
- Writing the Skill as one giant instruction without numbered steps — Skills without structure produce inconsistent agent behaviour.

**Outcome.** You can convert a re-used personal prompt into a portable Skill, write the matching repo-rule fragment, and verify the Skill loads either natively or via paste-in. The Skill travels with you to the next codebase.

**Links.**
- Deep Theory §5.2 — Agents-as-Code Harnesses (the Skill/rule split).
- [Anthropic — Equipping agents with Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).
- [Agent Skills open-format spec & docs](https://agentskills.io) — the SKILL.md format reference for structural guidance.

---

##### Kata K 5.D.3 — Ship one server-side CI required check

```yaml
kata_id: 5.D.3
consumes_from: 5.D.1
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** writing one server-side CI check that enforces a property no hook can guarantee, testing it against one failing diff and one passing diff, and documenting the admin step to make it required.

**Tools, cost, and access:**
- Primary tool: a repo on a code-hosting platform with server-side CI (GitHub Actions, GitLab CI, Bitbucket Pipelines, Azure Pipelines).
- Required setup: a repo where you can push a workflow file. Branch-protection access preferred; if you don't have it, document the admin step instead of executing it.
- Optional: pre-commit and agent hooks. Hooks are convenience — CI is the enforcement floor.

**Challenge.** The biggest gap between L2 and L3 AI workflow is the verification floor. L2 teams rely on *"the agent will check"* or *"we have hooks"* — both fail predictably. The server-side CI required check runs regardless of who opened the PR, which client they used, or whether their hooks are configured. This kata builds *one* such check — once the pattern lands, it composes.

**Input.** Your repo from K 5.D.1. Pick one of five gates that fit the kata window:
- Test-file deletion guard — PR must not delete a test file unless commit message contains `DELETE_TESTS: <reason>`.
- Provenance-field check — PR body must contain a `Provenance:` line.
- Secret scan — diff must not contain anything matching a secret pattern (`gitleaks`, `trufflehog`, or custom regex).
- Changed-file path check — PRs touching `migrations/` must include a matching entry under `changelogs/`.
- Lint / typecheck — diff must pass `eslint` / `ruff` / `mypy` for the repo's stack.

> If undecided, pick the test-file deletion guard — small, demonstrates the point, the agent won't fight you. If you skipped K 5.D.1, any repo you can push a workflow to works. (Dependency-fallback rule.)

**Goal.** One workflow at `.github/workflows/<gate>.yml` (or platform equivalent), check logic extracted to `scripts/ci/<check>.sh`, verified locally against one failing diff (script must exit non-zero) and one passing diff (must exit zero), with the admin step to make the check required documented in `docs/ci.md`.

**Superpower moment.** One server-side check now blocks the bad change no matter who opened the PR or which tool they used — the enforcement floor no hook can match.

**AI speed/scale moment.** The agent writes the workflow YAML and the extracted check script faster than you can look up the Actions syntax, so your effort moves from authoring boilerplate to verifying the fail case, the pass case, and the admin step.

**Steps.**
1. Write the workflow with this prompt. Trigger on `pull_request` against `main`. One job. `actions/checkout@v4` with `fetch-depth: 0` so the diff range is accessible. Call `bash scripts/ci/<check>.sh` from the workflow — one-liner shell-glued YAML is brittle; a small script is testable:
   ```
   Write .github/workflows/<gate>.yml enforcing this rule: {{RULE}}.
   Trigger: pull_request against main.
   Use actions/checkout@v4 with fetch-depth: 0.
   Extract the check logic into scripts/ci/<check>.sh — the YAML
   only calls the script. The script must exit non-zero when the
   rule is violated and zero otherwise.
   Keep the workflow under 30 lines. No secrets, no Docker, no
   third-party actions beyond actions/checkout and actions/setup-*.
   ```
2. Test the failure case locally. Run the script against a working tree that violates the rule. Must exit non-zero.
3. Test the pass case locally. Run against a tree that doesn't violate. Must exit zero. A check that always fails is the same as no check.
4. Document the admin step in `docs/ci.md` with this prompt. *"Admin step: settings > branches > main > require status checks > add `<workflow-name>`."* Execute if you have access; document if you don't:
   ```
   Draft the docs/ci.md entry for the gate at
   .github/workflows/<gate>.yml. Include:
   1. The exact one-line admin step to make the check required
      (settings path on GitHub / GitLab / etc.).
   2. One-paragraph note for engineers: what the gate enforces,
      why it exists for AI-assisted PRs, what it does NOT catch,
      and one limitation.
   ```
5. Write the README note in `docs/ci.md`. One paragraph: what the gate enforces, why it exists for AI-assisted PRs, what it does *not* catch, one limitation.
6. (Optional) Add hooks where stable. Pre-commit only if the check runs under one second locally and your team uses pre-commit. Agent hooks only where the format is documented and stable. Hooks are convenience; CI is the floor.
7. *(Optional, runbook-table mechanic.)* Document the admin step as a 4-row checklist table in `docs/ci.md` (`Step · UI path · Who can do this · Done ☐`) so the next engineer can tick off the rollout.

**Human-owned call.** You choose which property is worth a server-side gate and own the decision to make the check *required* — promoting a check to enforcement is a policy call, not a code-generation one.

**Tips:**
- A hook without a CI check — the engineer using a different tool gets zero enforcement.
- Picking a gate too ambitious for 30 minutes — a coverage floor for changed files is a great gate and a half-day to get right; pick smaller, ship, iterate.
- Skipping the failure-case test — a gate that has never failed is not a verified gate.
- Forgetting to document the admin step — a workflow nobody marks required is advisory.
- Pasting a fragile bash one-liner into the workflow — if the check is more than three lines, extract to `scripts/ci/<check>.sh`.
- Trusting the agent's first draft of the workflow YAML — GitHub Actions YAML has subtle field-name issues; read every line and test on a throwaway PR.
- Treating *"we use pre-commit"* as equivalent to CI — pre-commit runs on the engineer's machine; CI has no bypass.

**Outcome.** You have one server-side CI gate that survives tool churn, with verified fail and pass cases, plus the admin step to promote it to required. The gate is the floor under every later kata's PR work.

**Links.**
- Deep Theory §5.2 and §5.7 — agents-as-code harnesses and the build/integration enforcement floor.
- [GitHub Actions — required status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/defining-the-mergeability-of-pull-requests/about-protected-branches).

---

##### Kata K 5.D.4 — Write a feature spec that survives a fresh-session audit

```yaml
kata_id: 5.D.4
consumes_from: 5.D.1
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists (greenfield)
**Micro-skill:** writing a feature spec that covers concurrency, error states, boundary inputs, and integration assumptions — then stress-testing it with a fresh agent session that has never seen the feature.

**Tools, cost, and access:**
- Primary tool: any agentic coding client. Spec-Kit (`/speckit.specify`, `/speckit.plan`, `/speckit.tasks`) is convenient if installed; manual prompting works equally well.
- Required input: one greenfield feature on your stack touching ≥ 2 modules with ≥ 1 non-trivial acceptance criterion. *"Add a `/healthz` endpoint"* is too thin. *"Add a paginated list endpoint with one filter, soft-rate-limited per user"* is the right size.
- Optional input: K 5.D.1's context bundle, the Architecture Context Pack from the Architecture module, or a stack-specific NFR baseline.
- **Selection note.** Run this kata for greenfield. For changes to existing code, run K 5.D.5.

**Challenge.** Specs fail at the same place every time — the section the author already understands gets written in detail; the sections the author hasn't thought about get one vague line each. The classic gaps are concurrency (*"single-threaded for now"*), error states (*"return 400 on bad input"* — what counts as bad?), boundary inputs (empty list, giant list, malformed token), and integration assumptions (*"the auth service is fine"*). The kata's trick is to write the spec, open a fresh session, paste *only* the spec, and instruct the agent to find three requirements the spec silently omits. The fresh session has no context-pollution.

**Input.** A non-trivial greenfield feature on your stack. A clean session or separate client profile for the audit step (per the Context isolation standard above).

> Fallback if you have no greenfield candidate: use the K 5.W.1–5 sandbox feature (log-summariser CLI) and pretend you're scaling it to a multi-tenant service. The audit move transfers. (Dependency-fallback rule.)

**Goal.** A spec at `specs/<feature-id>/spec.md` containing six sections (behaviour · concurrency · errors · boundaries · integrations · NFR budget with numbers), 2–4 acceptance criteria in *Given / When / Then* shape (no compounds), plus three audit findings captured in `specs/<feature-id>/audit.md` from an isolated session — each finding incorporated, rejected with one-line rationale, or deferred with a ticket reference. Isolation tier (A / B / C) recorded in the audit file.

**Superpower moment.** Your spec survived a stranger's audit — the gaps that usually surface in production got found before any code was written.

**AI speed/scale moment.** A fresh agent session surfaces three silent spec omissions in seconds — the gaps that usually appear in production — so your effort moves from drafting prose to resolving what the audit finds.

**NFR budget template (write before generation).**

```md
NFR budget:
- Latency:
- Payload size:
- Error behavior:
- Cost/complexity constraint:
```

**Steps.**
1. Open `specs/<feature-id>/spec.md`. Write one paragraph naming the user-facing scenario. Below it, 2–4 ACs in *Given / When / Then*. Compound ACs with *and*/*or* split into separate ACs.
2. Fill the concurrency, error, boundary, and integration sections — one short paragraph each. Concurrency: what happens with two simultaneous requests? Errors: what counts as invalid, what response shape? Boundaries: empty, oversized, malformed. Integrations: which external service, assumed failure mode. Numbers where possible.
3. Record the NFR budget using the template. Numbers, not adjectives. *"P95 latency ≤ 300ms; payload ≤ 8KB."* Verbal NFRs don't count.
4. Open an isolated session per the Context isolation standard (tier A or B preferred; tier C with cross-conversation features explicitly disabled is the floor). Paste *only* the spec. Run the audit prompt and capture three findings + the isolation tier in `specs/<feature-id>/audit.md`:
   ```
   I'm pasting a feature spec. You have NOT seen this feature
   before. Find three requirements this spec silently omits. Be
   specific — point at the section that lacks the detail, name
   what's missing, and explain how an implementation that ignores
   the gap would surface in production.
   Spec:
   {{PASTE spec.md}}
   Output the three findings as a numbered list. No praise, no
   acknowledgement of what's already covered — only gaps.
   ```
5. Patch the spec. For each finding: incorporate it, reject it with one-line rationale, or defer it with a ticket reference. *"Worth thinking about"* is not a resolution:
   ```
   Here are three audit findings against my spec:
   {{PASTE FINDINGS}}
   For each finding, propose one of:
   - INCORPORATE — exact text to add to the spec (which section).
   - REJECT — one-line rationale for why this isn't in scope.
   - DEFER — ticket reference and re-visit condition.
   ```
6. Self-check. Re-read as a stranger. Could you implement the smallest AC end-to-end without asking a question? If not, the spec is still too thin — tighten the offending AC.
7. *(Optional, parseable-budget mechanic.)* Render the NFR budget as a YAML block (`specs/<feature-id>/nfr.yml`) — one metric per line with `target`, `unit`, `measurement_method` fields — so a future CI gate (the K 5.D.3 pattern) can check spec-vs-implementation NFR alignment.

**Human-owned call.** For each audit finding you decide incorporate, reject with rationale, or defer with a ticket, and you set the NFR numbers — an unresolved *"worth thinking about"* is not a decision.

**Tips:**
- A spec that says *"single-threaded for now"* — that's the assumption that breaks first in production; force the concurrency section to name what happens when two requests arrive simultaneously.
- Compound acceptance criteria — *"Given X, when Y, then Z and Q and R"* should be three ACs. One AC = one spec line = one diff = one test.
- Skipping the NFR budget — without numbers, the budget is a wish; the agent will happily generate plausible code that blows it.
- Running the audit in the same session — *same client, new tab* and *same client, new window* both fail isolation; see the Context isolation standard.
- Accepting audit findings uncritically — a finding only counts if it produces a spec change; *"interesting, moving on"* is not a resolution.
- Treating Spec-Kit as overhead for trivial changes — SDD is for new features and bounded changes; for a typo fix, skip it.

**Outcome.** You have a feature spec with concurrency, error, boundary, and integration sections, an NFR budget in numbers, and three audit findings either incorporated or explicitly resolved. The spec is the contract the next kata consumes.

**Links.**
- Deep Theory §5.3 — Feature Development & Prototyping.
- [GitHub Spec-Kit](https://github.com/github/spec-kit).
- Architecture — Architecture Context Pack — upstream NFR source.

---

##### Kata K 5.D.5 — Produce a brownfield delta with honest REMOVED accounting

```yaml
kata_id: 5.D.5
consumes_from: 5.D.1
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists (brownfield)
**Micro-skill:** producing an explicit ADDED / MODIFIED / REMOVED delta for a change to existing code, spending disproportionate time on REMOVED, and writing a risk note for the highest-risk preserved behaviour.

**Tools, cost, and access:**
- Primary tool: any agentic coding client. [OpenSpec](https://github.com/Fission-AI/OpenSpec) (`openspec` CLI / `/opsx:` slash-commands) is convenient if installed; the manual delta template below works equally well.
- Required input: one real or representative brownfield change — rename a public field, deprecate a config flag, change a default value, split one endpoint into two, tighten a permission rule. The change must touch behaviour visible to a caller.
- **Selection note.** Run this kata for changes to existing code. For greenfield, run K 5.D.4.

**Challenge.** Brownfield change is where SDD discipline pays off. ADDED and MODIFIED are straightforward — the engineer can feel what's being added. REMOVED is where teams lose behaviour: the change quietly drops an edge case, a backward-compatibility guarantee, or a deprecated-but-still-used field. Six months later the missing behaviour surfaces as a bug that *"nobody changed"*, and the original PR has no record. Automated generators (OpenSpec, agent-drafted deltas) do a reasonable job on ADDED and MODIFIED — they're systematically weak on REMOVED.

**Input.** A real or representative brownfield change that drops, tightens, renames, or restricts something visible to a caller. The existing module's current behaviour fresh in your head — if you don't know what it currently guarantees, spend the first three minutes reading its code and tests, then restart the kata timer.

> Fallback if you have no brownfield candidate: pick any small open-source repo and propose tightening one permission check — the REMOVED-audit move transfers. (Dependency-fallback rule.)

**Goal.** A delta at `changes/<change-id>/delta.md` with the preserved-behaviour sentence up front, ADDED / MODIFIED / REMOVED sections filled, ≥ 1 missed REMOVED entry surfaced by audit (or a `REMOVED audit` note explaining why the list is genuinely complete), and a risk note naming the highest-risk preserved behaviour with one proof-test idea.

**Superpower moment.** You can show exactly what behaviour the change removes — the accounting teams usually lose six months later is on the page, audited, with the riskiest preserved behaviour named.

**AI speed/scale moment.** The agent drafts the ADDED / MODIFIED / REMOVED delta and re-scans every touched file for missed removals in one pass, so your effort moves from cataloguing the change to auditing the REMOVED section where behaviour is silently lost.

**Manual delta template.**

```md
# Change: <change-id>

## Preserved behaviour (one sentence)
After this change, X must still be true.

## ADDED
- ...

## MODIFIED
- ...

## REMOVED
- ...

## REMOVED audit
- Generator missed: ...
- Genuine "complete" entries: ...

## Risk note
- Highest-risk preserved behaviour: ...
- Why at risk: ...
- One test or check that proves it survives: ...
```

**Steps.**
1. Name the preserved behaviour up front. One sentence: *"After this change, X must still be true."* Examples: *"existing callers using `legacy_id` must keep getting a valid response with the legacy field present"*; *"the rate limit on this endpoint must still be 100 req/min per user"*. Pick one concrete callable behaviour.
2. Generate or draft the delta. Run `/opsx:propose` if OpenSpec is available, or use this prompt. Do not edit yet. Read ADDED first (usually accurate), MODIFIED second (sometimes wrong on edge fields), REMOVED last and most carefully:
   ```
   Produce a brownfield delta at changes/<id>/delta.md for this
   change:
   {{CHANGE DESCRIPTION}}
   Use the template: preserved-behaviour sentence, then ADDED,
   MODIFIED, REMOVED sections. Be paranoid about REMOVED — list
   every behaviour the new code path no longer guarantees,
   including undocumented ones you have to infer from the
   existing code/tests.
   Do not edit the source code yet.
   ```
3. Audit REMOVED against the change intent. For each touched file ask: *"What did this code guarantee that the new code no longer guarantees?"* Candidates: fields/headers/params the new shape no longer accepts; obsolete config flags; response codes or error messages no longer reachable; undocumented but real backward-compat behaviour; retries/timeouts/fallbacks the new path skips. Add ≥ 1 missed REMOVED entry. **An empty REMOVED on a 200-line diff is a red flag, not a clean bill:**
   ```
   Here's my draft delta:
   {{PASTE delta.md}}
   And here are the files this change touches:
   {{PASTE PATHS}}
   For each touched file, ask: "What did this code guarantee that
   the new code no longer guarantees?" Surface at least one
   candidate the original REMOVED list missed. If the list is
   genuinely complete, say so and justify with one sentence per
   file.
   ```
4. Mark the highest-risk preserved behaviour: *"This is at risk because [reason]"* — shared code path, hidden dependency, edge case the new logic doesn't test.
5. Write the proof-test note. One sentence: *"To prove the preserved behaviour survives, I will run [test or check]."* Carry the test idea into implementation and verification katas.
6. *(Optional, comparative-table mechanic.)* Render the delta's three sections as a single CSV table (`change_type, summary, caller_visible_effect, severity`) so the REMOVED rows are sortable next to ADDED/MODIFIED and a disproportionate ADDED-to-REMOVED ratio is visible at a glance.

**Human-owned call.** You name the one preserved behaviour that must survive and judge whether the REMOVED list is genuinely complete — the agent summarises what it added; only you can name what the change quietly takes away.

**Tips:**
- REMOVED section empty on a non-trivial change — the agent summarises what it added; the engineer must ask what was taken away.
- Faking a REMOVED entry to meet the bar — inventing a removal the change doesn't actually make is worse than admitting completeness; the audit note exists for that case.
- Naming preserved behaviour too vaguely — *"don't break existing callers"* isn't auditable; pick one concrete behaviour.
- Confusing brownfield delta with greenfield spec — greenfield needs Given/When/Then; brownfield needs ADDED/MODIFIED/REMOVED. Forcing the wrong template produces an empty section nobody can fill.
- Skipping the read of existing tests — a brownfield change's preserved behaviour is usually documented in the existing tests; reading them takes two minutes.

**Outcome.** You have one brownfield delta with honest REMOVED accounting, the highest-risk preserved behaviour named, and a proof-test staged for verification. The delta is the contract the next kata consumes.

**Links.**
- Deep Theory §5.5 — Modernization & Reverse Engineering.
- [OpenSpec on GitHub](https://github.com/Fission-AI/OpenSpec) — optional `openspec` CLI / `/opsx:` slash-command reference.

---

##### Kata K 5.D.6 — Decompose a spec into independently reviewable tasks

```yaml
kata_id: 5.D.6
consumes_from: 5.D.4
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.4.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** breaking a spec or delta into 4–8 tasks, each producing a diff under 100 lines, each with explicit input / output / done-signal, seams between tasks named, and the smallest task marked *implement first*.

**Tools, cost, and access:**
- Primary tool: any agentic coding client. Spec-Kit's `/speckit.plan` and `/speckit.tasks` if available; freeform prompting works equally well.
- Required input: the spec from K 5.D.4 *or* the delta from K 5.D.5.
- Required input: a sense of which task is the smallest — the one that produces one AC's worth of behaviour end-to-end in under 100 lines.

**Challenge.** The default failure mode of agent-generated plans is the single fat task: *"Implement the service"*, *"Build the endpoint"*, *"Add the feature"*. That's not a task — it's the whole feature restated. A reviewable task is one afternoon's work with a clear *done* signal. If you can't describe *done* in one sentence, the task is too big. The discipline this kata trains is decomposition with explicit seams — every task names input, output, *how I know it's done*, and the interfaces it shares with adjacent tasks. The seams are where integration goes wrong; naming them upfront is what makes the seven-lens review possible later.

**Input.** The spec or delta from the prior kata. Knowledge of the repo's reviewable-diff-size convention — if the team has none, use 100 lines as the ceiling.

> Fallback if you skipped K 5.D.4/D.5: use the spec sample, or any small feature spec from your team's tracker — the decomposition pattern transfers. (Dependency-fallback rule.)

**Goal.** A plan at `specs/<feature-id>/plan.md` (or `changes/<change-id>/plan.md`) with one component per section and interfaces named, plus a task list (`tasks.md`) with 4–8 tasks each carrying a stable `<task-id>` (e.g. `T1`, `T2`, …) and three lines (Input · Output · Done), with seams between tasks written as one-sentence interface contracts, the highest-risk task named with a one-line reason, and the smallest task marked *"first slice — one AC end-to-end, < 100 lines."*

**Superpower moment.** The work is now a handful of afternoon-sized slices with named seams — anyone can pick one up and know exactly when it's done.

**AI speed/scale moment.** The agent produces a component plan and a 4–8 task split with named seams in seconds, so your effort moves from drawing the decomposition to checking that each task is one afternoon with a real *done* signal.

**Steps.**
1. Generate the plan with this prompt. Read the plan. Mark each section's interface — that's the seam between future tasks:
   ```
   Produce a plan at {{plan.md path}} for this spec/delta:
   {{PASTE spec.md OR delta.md}}
   Use one component per section. Name the interface between each
   pair of adjacent components — function signature, response
   shape, error type — as one sentence. Do NOT generate code yet.
   ```
2. Decompose the plan into 4–8 tasks with this prompt. If any task says *"implement the service"*, it's too big — split on the seam:
   ```
   Decompose this plan into 4–8 tasks. Each task produces a diff
   under 100 lines. No task is larger than one afternoon. For
   each task write three lines: Input · Output · Done (one
   observable signal). Mark the smallest task as "first slice —
   one AC end-to-end". Name the highest-risk task with a one-line
   reason.
   Plan:
   {{PASTE plan.md}}
   ```
3. Add Input / Output / Done per task. Three short lines:
   - *Input:* what artefact or interface this task starts from.
   - *Output:* what artefact or interface this task produces.
   - *Done:* one sentence describing the observable signal. *"Tests pass"* is too vague — name the test or the behaviour.
4. Mark seams between tasks. Where two tasks share an interface contract (function signature, response shape, error type), write one sentence: *"Task 2 writes the `OrderEvent` shape; tasks 4 and 5 read it. The shape is fixed at the end of task 2."*
5. Name the highest-risk task. One sentence: *"Task N is the highest risk because [reason]."* Reasons are usually: shared state, irreversible operation, hidden dependency, unfamiliar code path.
6. Mark the smallest task as *"implement first"* at the top of `tasks.md` with the label *"first slice — one AC end-to-end, < 100 lines."* Its `<task-id>` becomes the folder name in K 5.D.7.
7. *(Optional, dependency-graph mechanic.)* Render the task list as a Mermaid `graph TD` showing each `<task-id>` as a node with edges labelled by the seam contract (e.g. `T2 -->|OrderEvent shape| T4`) so fan-in/fan-out risks are easier to spot than in a flat list.

**Human-owned call.** You decide where the seams fall, which task carries the highest risk, and which slice ships first — the agent proposes a split; you own whether it is genuinely reviewable.

**Tips:**
- A task that says *"implement the service"* — that's the whole feature restated; each task should be one afternoon with a clear *done*.
- Missing *done* signals — *"it works"* isn't a *done* signal; name the test, the curl call, the metric that moves.
- No seams — if the plan doesn't name the interface contract between adjacent tasks, the integration step turns into debugging.
- Compound first tasks — *"Implement the model, the controller, and the route"* is three tasks pretending to be one.
- Skipping the risk note — every plan has a riskiest task; naming it upfront tells the reviewer where to spend the seven-lens budget.
- Plan and tasks generated and never re-read — a plan accepted unread fails the same way as a context bundle accepted unread.

**Outcome.** You have a plan and a task list with 4–8 reviewable-sized tasks, named seams, an identified highest-risk task, and a smallest task ready for implementation. The artefacts are the contract the next kata implements against.

**Links.**
- Deep Theory §5.3 — Feature Development & Prototyping (plan and task decomposition).
- [GitHub Spec-Kit](https://github.com/github/spec-kit) — `/plan` and `/tasks` reference.

---

##### Kata K 5.D.7 — Run a supervised implementation with 15-minute checkpoints

```yaml
kata_id: 5.D.7
consumes_from: 5.D.6
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.6.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** running a supervised agent session on the smallest task, writing checkpoint notes at 15 minutes capturing rejected alternatives and discovered constraints, then composing a session log that records the verification gates run.

**Tools, cost, and access:**
- Primary tool: any agentic coding client in supervised (interactive) mode. Async / autonomous mode is out of scope.
- Required input: the spec/delta + plan + task list from prior katas, plus K 5.D.1's context bundle.
- Required input: the task marked *"implement first"* from K 5.D.6.

**Challenge.** Supervised implementation is the default mode for any task where the engineer remains responsible for the merged code. The supervisor is the engineer; the agent is the tool. The default failure mode is *invisible approval*: the engineer hits Enter on every proposal without reading, and at the end has no record of which alternatives were considered or rejected. Without rejected-alternative notes, the session log is propaganda. With them, the session log is evidence.

**Input.** The *"implement first"* task from K 5.D.6 with its `<task-id>`. Spec/delta, plan, context bundle, and any Skills relevant to the task. A session-log file at `sessions/<task-id>/session-log.md`.

> Fallback if you skipped K 5.D.6: use the plan/tasks sample, or pick any small backlog item with a written acceptance criterion — the 15-min-checkpoint discipline transfers. (Dependency-fallback rule.)

**Goal.** Code on a branch implementing the *"implement first"* task (partial is fine if the task is genuinely larger than 30 min — name the stopping point), one checkpoint note at the 15-minute mark capturing *Done / Stuck / Discovered / Rejected*, and `sessions/<task-id>/session-log.md` filled with task spec, context loaded, ordered action log, ≥ 1 rejected alternative with reason, verification gates run, and outcome.

**Superpower moment.** Your session log reads as evidence, not propaganda — the alternatives you rejected and why are on the record for the next reviewer.

**AI speed/scale moment.** The agent writes the implementation while you supervise and drafts the checkpoint and the curated action log from the session, so your effort moves from typing code to deciding accept, redirect, or reject at each diff.

**Session log template.**

```md
# Session log — <task-id>

## Task spec (as executed)
...

## Context loaded
- Hot file: ...
- Warm files: ...
- Skills/rules: ...
- Spec/delta: ...

## Ordered action log
1. ...
2. ...

## Rejected alternatives (with reasons)
- ...

## Verification gates run
- ...

## Outcome
- Status: complete / partial / blocked
- Next step: ...
```

**Steps.**
1. Load context and confirm the task. State the task to the agent in one sentence so the supervisor has a clean baseline.
2. Start implementing. Drive the agent through. Read every diff before applying. When the agent proposes something you wouldn't have written, decide: accept, redirect, or reject. Each redirect or rejection is a rejected-alternative entry — capture as you go.
3. Write the 15-min checkpoint with this prompt. Four short bullets: *Done · Stuck · Discovered · Rejected*:
   ```
   We're at the 15-minute mark on task {{TASK-ID}}. Write a
   four-bullet checkpoint:
   - Done: what is finished and verified (with diff or test
     reference).
   - Stuck: what is blocked or what you keep regenerating.
   - Discovered: one constraint that emerged from the code
     that the plan didn't capture.
   - Rejected: one alternative you proposed that I rejected
     or redirected, with my reason.
   ```
4. Continue implementing. Same supervised loop. If the task is genuinely larger than 30 min, name the stopping point now — partial work with an honest stopping point beats rushed work with hidden gaps.
5. Write the session log with this prompt. Pull the action log from your supervised session. Capture verification gates run (linter, type check, tests, the K 5.D.3 CI gate if it ran locally). Name the outcome: *complete / partial / blocked*:
   ```
   Write sessions/<task-id>/session-log.md using the template I'll
   paste. Pull the ordered action log from our session — one
   numbered line per discrete agent action, NOT a 200-line raw
   transcript. Capture rejected alternatives in the dedicated
   section. List verification gates run with each gate's result.
   Mark the outcome honestly (complete / partial / blocked) with
   one-sentence next step.
   Template:
   {{PASTE TEMPLATE}}
   ```
6. *(Optional, structured-event-log mechanic.)* Deliver the ordered action log as a JSONL file (`sessions/<task-id>/actions.jsonl`) — one decision per line with fields `step`, `agent_action`, `engineer_decision`, `reason`, `diff_ref` — so the action stream is greppable across many sessions.

**Human-owned call.** You own every accept / redirect / reject and which rejected alternatives go on the record — invisible approval makes the session log propaganda; named rejections make it evidence.

**Tips:**
- No rejections logged — if you approved everything in 30 minutes on a non-trivial task, you weren't reviewing. Force yourself to find one — re-read the diffs.
- Approving the agent's first instinct — the first proposal is the cliché that fits 80% of cases; your task is usually the 20%.
- Skipping the checkpoint — write it at minute 15, not at minute 29.
- Pasting the raw conversation as the session log — the ordered action log is *curated*, one numbered line per discrete move.
- Letting the agent merge before verification gates run — mark gate results honestly; *"tests not run yet"* beats *"tests pass"* when they didn't.
- No stopping point on partial work — *"implementation in progress"* with no next step isn't a log.

**Outcome.** You have code on a branch, a `sessions/<task-id>/session-log.md` with at least one rejected-alternative entry, and a record of verification gates. The branch and the log are what the next two katas read against.

**Links.**
- Deep Theory §5.10 — Maintenance & Support (checkpoints, session logs, supervised vs async).
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

---

##### Kata K 5.D.8 — Generate independent tests from the spec alone

```yaml
kata_id: 5.D.8
consumes_from: 5.D.7
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.7.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** generating tests in a session that has access to the spec and public interface signatures but not the implementation, then running them and adjudicating each failure as *bug / test bug / spec ambiguity*.

**Tools, cost, and access:**
- Primary tool: an **isolated agent session** meeting the Context isolation standard. Tier A (different client or model family) or tier B (different profile / account, memory off) preferred; tier C is the floor.
- Required input: the spec/delta from K 5.D.4 or K 5.D.5, plus the public interface signatures (function names, types, response shapes) of the code from K 5.D.7.
- Required input: the test-harness conventions of the repo — how tests are named, where they live, how they run.
- **Forbidden input:** the implementation code, the implementation session transcript, the K 5.D.6 plan.

**Challenge.** The systematic failure mode of AI-generated code is hidden assumption sharing. When one session produces the spec, the code, and the tests, all three share the same starting context — and the same blind spots. Independent verification breaks the loop. The test session sees the spec, the public interface contract, and the harness conventions — but not the implementation. If the tests pass, the convergence is real evidence. If they fail, you have a real bug, a real test bug, or a real spec ambiguity — all three are valuable.

**Input.** The spec/delta artefact. The public interface signatures (paste only signatures, not function bodies). The test-harness conventions: test file naming, runner command, fixture patterns.

> Fallback if you skipped K 5.D.7: use the session-log sample's interface signatures, or any function in your repo with a written acceptance criterion; the isolation pattern transfers. (Dependency-fallback rule.)

**Goal.** A test file at the repo's conventional path (Python: `tests/...`, Node: `__tests__/...` or `<src>/<name>.test.ts`, Java: `src/test/java/...`, Go: `<pkg>/<name>_test.go`) produced in an isolated session, run against the implementation with each failure adjudicated (*bug in code / bug in test / ambiguity in spec*), with the isolation tier (A / B / C) recorded in `sessions/<task-id>/session-log.md` along with one honest confirmation that the test session did not see the implementation.

**Superpower moment.** Tests written without seeing the code caught a real bug — independent verification, not the same blind spots applied twice.

**AI speed/scale moment.** An isolated session generates a full positive-and-edge test suite from the spec and the signatures in minutes, so your effort moves from writing tests to adjudicating each failure as code bug, test bug, or spec ambiguity.

**Steps.**
1. Set up the isolated session. Pick a tier from the Context isolation standard. State in writing: *"This session has access to: spec/delta + public interface signatures + test-harness conventions. It does NOT have access to: implementation code, implementation transcript, plan, prior session."* Re-read before pasting anything. Record the tier.
2. Paste the spec and the interface signatures. Do not paste the implementation.
3. Prompt for tests with this prompt. Read the generated tests — the logic should match the spec, not the implementation:
   ```
   Write tests for the acceptance criteria below. You CANNOT see
   the implementation — only the spec and the public interface
   signatures. For each AC produce at least one positive case and
   one negative or edge case. For uncertain edge cases, write the
   test and flag it with a `# FLAG:` comment explaining the
   uncertainty.
   Spec/delta:
   {{PASTE spec.md or delta.md}}
   Public interface signatures (NO bodies):
   {{PASTE SIGNATURES}}
   Test-harness conventions: {{HARNESS NOTES}}
   Output the test file at: {{REPO CONVENTIONAL PATH}}.
   ```
4. Wire the tests in. Adjust imports, fixture paths, signatures so the tests attach to the public interface. **Do not change the expected behaviour to match the implementation.** Run. Record pass/fail/error per test.
5. Adjudicate each failure with this prompt. One sentence each — *bug in code* (implementation doesn't satisfy spec → log for K 5.D.9), *bug in test* (test mis-reads the spec → fix the test), *ambiguity in spec* (spec genuinely unclear → patch the spec, then resolve the test):
   ```
   Test run results:
   {{PASTE pytest / jest / go test OUTPUT}}
   For each failing test, choose one verdict and explain in one
   sentence:
   - bug in code (implementation violates spec)
   - bug in test (test mis-reads spec)
   - ambiguity in spec (spec is genuinely unclear)
   Output the verdicts as a list — one line per test.
   ```
6. Self-check. Confirm in writing: the session that wrote the tests did not see the implementation. Name the tier and the verification step taken (re-authenticated account, different model family, memory features confirmed off). If you could only run same-client / new-tab, downgrade to *"limited isolation"* and name the leaked feature.
7. *(Optional, tabular-verdict mechanic.)* Render the adjudication as a CSV at `sessions/<task-id>/test-verdicts.csv` with columns `test_name, status, verdict, next_action, ticket_ref` so the *bug in code* class is greppable for K 5.D.9.

**Human-owned call.** You guarantee the isolation — confirming the test author never saw the implementation — and you adjudicate each failure; quietly editing an expected value to match the code is the move that destroys the kata.

**Tips:**
- Opening *"a new tab"* or *"a new window"* in the same client and calling it isolation — neither is isolation; the Context isolation standard names the three tiers that qualify.
- Allowing the test session to see the code — *"it's faster if I paste it all in"*; it is faster, and it defeats the kata.
- Changing the test's expected behaviour to match the implementation — this is the silent failure that ruins independent verification.
- Skipping the adjudication — a failing test is data, not a verdict; the verdict is one of three.
- Treating *"all tests passed"* as proof of correctness — it's evidence, not proof.
- Re-using the test agent for the seven-lens review — that's another context leak; the review session is also fresh.

**Outcome.** You have an independent test file, a pass/fail record run against the implementation, and an adjudication of each failure. The tests are the second source of truth the verification katas consume.

**Links.**
- Deep Theory §5.6 — Engineering Testing (independent test generation).
- [Anthropic — Towards understanding sycophancy](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models).

---

##### Kata K 5.D.9 — Apply the seven review lenses to an AI diff

```yaml
kata_id: 5.D.9
consumes_from: 5.D.8
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.8.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** running seven review lenses sequentially against an AI-generated diff — one prompt per lens — with findings ranked by severity, diff-line references, and a merge verdict driven by findings, not gut feeling.

**Tools, cost, and access:**
- Primary tool: any agentic coding client run in an **isolated review session** meeting the Context isolation standard (tier A or B preferred) — distinct from the implementation session and the test session.
- Required input: the diff from K 5.D.7 + the spec/delta from K 5.D.4 or K 5.D.5 + the independent tests from K 5.D.8.

**Challenge.** A review run as one big prompt — *"review this diff"* — collapses into generic *"looks good"* commentary. The agent compresses every concern into one paragraph and skips lenses that contradict each other. The L3 move is to run each lens as a separate pass, with a clean context for each, and record findings per lens with diff-line references.

The seven lenses, in order:

1. **Behaviour preservation** — does the diff change observable behaviour the spec/delta didn't authorise?
2. **Hidden assumptions** — what does the code assume about input, environment, or upstream state that the spec didn't name?
3. **Spec/ADR drift** — does the diff implement what the spec said, or does it drift?
4. **Independent tests check** — do the K 5.D.8 tests cover the failure modes this lens worries about?
5. **Edge cases** — what input shapes does the code not handle?
6. **Security / tool-call surface** — does the diff add a new attack surface (new endpoint, new tool call, new permission boundary)?
7. **Over-engineering** — what abstraction or extension point in the diff has no current consumer?

**Input.** The diff (branch from K 5.D.7). The spec/delta. The independent tests and their pass/fail record. An isolated review session.

> Fallback if you skipped K 5.D.7/D.8: use the independent-tests sample, or any AI-generated diff from a recent PR paired with whatever spec or ticket it satisfies. (Dependency-fallback rule.)

**Goal.** `reviews/<pr-or-task-id>/review.md` with one section per lens (seven total), each carrying ≥ 1 finding or an explicit *"no finding for this lens — diff did not exercise this concern"*, every finding with a `file:line` reference and a severity (`blocker / major / minor / nit`), and a verdict at the top (*approve / request changes / hold*) that follows from the findings.

**Superpower moment.** Seven separate passes turned *"looks good"* into a line-referenced verdict anyone can audit.

**AI speed/scale moment.** Seven separate lens passes produce line-referenced findings far faster than a single manual read, so your effort moves from spotting issues to weighing severities and driving the verdict.

**Steps.**
1. Set up the isolated review session. Pick a tier (A or B preferred). Load: the diff, the spec/delta, the independent tests, the test pass/fail record. Do not load the implementation session transcript. Record the tier in the review header.
2. Run lens 1 — behaviour preservation — using the per-lens runner below.
3. Run lens 2 — hidden assumptions: *"What does this diff assume about input shape, environment, or upstream state that the spec does not require? Cite the line that embeds the assumption."*
4. Run lens 3 — spec/ADR drift: *"For each spec AC, name the diff line that implements it. Where the diff implements something the spec does not require, or skips something the spec does require, flag it."*
5. Run lens 4 — independent tests check: *"Given the independent test file and its pass/fail record, which failure modes from lenses 1–3 are not covered by these tests?"*
6. Run lens 5 — edge cases: *"What input shapes does this code not handle? Consider: empty, oversized, malformed, concurrent, malicious. Cite the line that would fail on each."*
7. Run lens 6 — security / tool-call surface: *"Does this diff add a new endpoint, tool call, permission boundary, or external service interaction? For each, name the line and the new attack surface."*
8. Run lens 7 — over-engineering: *"What abstraction, extension point, or generalisation in this diff has no current consumer? Cite the line."* The per-lens runner (rerun once per lens):
   ```
   This is review pass {{N}} of 7. Lens: {{LENS NAME}}.
   Question for this lens only:
   {{LENS QUESTION}}
   Walk the diff function by function. For each finding, output:
   - severity: blocker | major | minor | nit
   - file:line reference
   - one-sentence description of the failure mode
   - one-sentence suggested fix or follow-up
   If you find nothing for this lens, output: "no finding for
   this lens — diff did not exercise this concern".
   Diff:
   {{PASTE DIFF}}
   Spec/delta:
   {{PASTE spec.md or delta.md}}
   Independent tests (read-only context):
   {{PASTE tests}}
   ```
   *Load the four artefacts once in step 1; in a session that retains context, re-issue only the lens name and question each pass — the `{{PASTE …}}` blocks are only for a stateless tool. Seven lens passes plus the verdict fit one ~30-minute session.*
9. Write the verdict at the top of `reviews/<pr-or-task-id>/review.md`: *approve* (no blockers, all majors documented), *request changes* (≥ 1 blocker or multiple majors), *hold* (need more evidence). The verdict must follow from the findings:
   ```
   Given all seven lens findings below, write the merge verdict
   for the top of reviews/<id>/review.md:
   - approve (no blockers, all majors documented with a follow-up)
   - request changes (≥ 1 blocker, or multiple majors)
   - hold (need more evidence — missing independent test or spec
     ambiguity)
   The verdict must follow from the findings, not your gut.
   Cite the specific findings that drove the verdict.
   Findings:
   {{PASTE PER-LENS FINDINGS}}
   ```
10. *(Optional, severity-matrix mechanic.)* Render the seven-lens findings as a single CSV severity matrix at `reviews/<pr-or-task-id>/findings.csv` with columns `lens, severity, file, line, description, suggested_fix` so blockers and majors are sortable across lenses.

**Human-owned call.** You own the merge verdict — approve, request changes, or hold — and it must follow from the findings, not your gut; the agent surfaces findings, you decide whether the change ships.

**Tips:**
- Running all seven lenses in one prompt — the agent collapses them into generic *"looks good"* commentary; one prompt per lens or the lens isn't a lens.
- Skipping the line reference — a finding without `file:line` is an opinion, not a finding.
- Letting one lens dominate — *"it's mostly a security review"*; the other six still get their pass.
- Reverse-engineering the verdict — you decided *approve* before reading; run the lenses first.
- Loading the implementation transcript into the review session — carries the implementation's blind spots.
- Treating *"no finding for this lens"* as a failure — it's a valid result, but you must say it explicitly.
- Mixing severity — a `nit` and a `blocker` in the same bullet is the same as no severity; mark every finding explicitly.

**Outcome.** You have `reviews/<pr-or-task-id>/review.md` with seven lens sections, line-referenced findings, severities, and a verdict driven by findings. The review is what the adversarial pass builds on.

**Links.**
- Deep Theory §5.4 — Code Quality & Review (the seven lenses).
- [Anthropic — Towards understanding sycophancy](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models).

---

##### Kata K 5.D.10 — Attack the implementation with pre-mortem and edge-case-hunter

```yaml
kata_id: 5.D.10
consumes_from: 5.D.9
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.9.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** running pre-mortem and edge-case-hunter adversarial moves on the implementation, picking the strongest non-obvious finding from each, and recording a resolution decision (*fix-now / accept-with-risk / defer-with-ticket*) per finding.

**Tools, cost, and access:**
- Primary tool: any agentic coding client in a fresh session — ideally a **different model family** from the implementation session. Different model means different blind spots.
- Required input: the diff from K 5.D.7, the spec/delta, the independent tests, and `reviews/<pr-or-task-id>/review.md` from K 5.D.9.
- Optional input: the `pre-mortem` Skill from K 5.D.2 if you wrote one.

**Challenge.** The seven-lens review catches what the lenses know to look for. The adversarial pass catches what the lenses miss. The pre-mortem asks *"this code causes a production incident in 30 days — name five plausible root causes"*; the trick is the first cause is always obvious — the one the implementation already mitigates — and the real risk lives in causes 2 or 3. Edge-case-hunter asks *"list input combinations this code doesn't handle, **excluding** cases the independent test suite already covers"* — the exclusion clause forces a new edge case, not a re-list. Both moves are best run in a session that didn't produce the implementation, ideally with a different model family.

**Input.** The diff, spec/delta, independent tests, and `reviews/<pr-or-task-id>/review.md`. An isolated session — tier A with a different model family preferred.

> Fallback if you skipped K 5.D.9: use the seven-lens-review sample, or any AI-generated diff with a written spec; the pre-mortem/edge-case-hunter moves transfer. (Dependency-fallback rule.)

**Goal.** A `## Adversarial pass` section appended to `reviews/<pr-or-task-id>/review.md` containing one pre-mortem finding (trigger · blast radius · mitigation) and one edge-case-hunter finding (input shape · observable failure · mitigation), each with a resolution decision (*fix now · accept with documented risk · defer with ticket*), plus the model used for this pass and any update to the verdict at the top of the file.

**Superpower moment.** The adversarial pass found what the seven lenses missed — and every finding carries a fix, accept, or defer decision, not a shrug.

**AI speed/scale moment.** A different-model session generates five pre-mortem root causes and a set of uncovered edge cases in one pass, so your effort moves from brainstorming failures to picking the strongest non-obvious one and resolving it.

**Steps.**
1. Set up the isolated adversarial session. **Tier A with a different model family is strongly recommended** — Claude implementation reviewed by GPT, or vice versa, surfaces different concerns than same-family review. State: *"This session is the adversarial pass. The implementation has passed seven-lens review. The job is to find what the seven lenses missed."* Record the model.
2. Run the pre-mortem with this prompt. Read the five causes. **Skip the first cause** — usually the obvious one the code already mitigates. Pick the strongest of causes 2–5. For the picked cause, write: trigger · blast radius · one mitigation:
   ```
   This code causes a production incident in 30 days. Name FIVE
   plausible root causes — each tied to a specific code path in
   the diff. Order them from "most obvious" to "least obvious".
   For each cause output:
   - trigger (what condition surfaces it)
   - blast radius (which users, requests, data are affected)
   - which file:line embeds the risk
   Diff:
   {{PASTE DIFF}}
   Independent tests already cover:
   {{PASTE TEST LIST}}
   Do not repeat what the seven-lens review found:
   {{PASTE LENS FINDINGS SUMMARY}}
   ```
3. Run the edge-case-hunter with this prompt. Paste the test list so the agent can exclude. Pick the strongest candidate — specific, traceable to a line, not generic. Write: input shape · observable failure · one mitigation:
   ```
   List input combinations this code does not handle. EXCLUDE
   cases the independent test suite already covers. Be specific —
   point at the line that would fail on each input shape.
   Diff:
   {{PASTE DIFF}}
   Independent tests covering (DO NOT repeat these):
   {{PASTE TEST NAMES + ASSERTIONS}}
   Output at least three candidate edge cases. Mark the strongest
   one — specific, traceable to a line, not generic.
   ```
4. Decide resolutions. For each finding: *fix now* (with diff line and one-sentence change), *accept with documented risk* (risk statement written into K 5.D.11's PR provenance block), or *defer with ticket* (ticket reference and re-visit date).
5. Append a `## Adversarial pass` section at the bottom of `reviews/<pr-or-task-id>/review.md` containing both findings, both resolutions, the model used, and any verdict update. The full review now contains: seven lens sections + adversarial section + verdict. One file, one URL the PR provenance block will link.
6. *(Optional, longitudinal-risk mechanic.)* Maintain a risk register at `reviews/<pr-or-task-id>/risk-register.md` as a table (`cause / trigger / blast_radius / mitigation / resolution / owner / revisit_date`) appended each time the adversarial pass runs, so the team's adversarial findings accrue history.

**Human-owned call.** You decide each finding's resolution — fix now, accept with documented risk, or defer with a ticket — and whether the adversarial pass changes the verdict; a shrug is not a resolution.

**Tips:**
- Accepting the first pre-mortem finding as the strongest — usually the obvious one the code already mitigates; push past.
- Edge-case-hunter without the exclusion clause — the agent re-lists what tests already cover; the exclusion makes the move adversarial.
- Letting findings sit unresolved — every finding gets *fix / accept / defer*; *"interesting"* is not a resolution.
- Conflating pre-mortem with edge-case-hunter — pre-mortem asks *what could go wrong in production over time?*; edge-case-hunter asks *what input shape breaks the code right now?*; running them as one prompt produces shallow output for both.
- Same model, same session — use an isolated session, tier A with a different model family if you can.
- Mitigations that aren't actionable — *"add monitoring"* isn't a mitigation; *"add a metric on the timeout path so we see it before the customer does"* is.

**Outcome.** You have one pre-mortem finding and one edge-case-hunter finding, each with a defensible resolution. The `## Adversarial pass` section is now part of the review. The verification phase is complete; the PR is ready for the delivery kata.

**Links.**
- Deep Theory §5.4 — Code Quality & Review (adversarial moves).
- K 5.D.2 — the `pre-mortem` Skill used here, if you wrote one.

---

##### Kata K 5.D.11 — Assemble a PR provenance block with linked evidence

```yaml
kata_id: 5.D.11
consumes_from: 5.D.10
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.10.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Engineering specialists
**Micro-skill:** assembling the PR evidence package — provenance block answering seven canonical questions, linked spec, linked review, linked tests, linked session log — and self-testing the PR by reading it as a stranger.

**Tools, cost, and access:**
- Primary tool: GitHub, GitLab, or whichever PR platform the repo uses. Any agentic coding client for drafting the block.
- Required input: every artefact from prior katas — spec or delta, plan and tasks, session log, independent tests, and the single review file with both seven-lens and adversarial sections.
- Required input: a redaction pass — every linked artefact scanned for secrets, customer data, internal URLs, and proprietary content before push.

**Challenge.** The default PR description on AI-assisted work says *"AI helped"* and nothing more. That's not a provenance block — that's a deflection. A reviewer who wasn't in the session can't make a confident merge decision; they end up asking the author to reconstruct the work, which defeats the asynchronous-review model.

The L3 provenance block answers seven canonical questions:

1. **Tool / model** — which client, which model version, when.
2. **Context loaded** — hot file SHA, warm files referenced, Skills triggered.
3. **Verification gates** — which gates ran (linter, type check, tests, the K 5.D.3 CI gate) and the result of each.
4. **Human decisions** — at least one decision the human made and the agent did not, with the reason.
5. **Known limitations** — at least one honest gap. *"N/A"* on a non-trivial PR is dishonest or the change is trivial.
6. **Session duration** — how long the supervised session ran.
7. **SDD approach** — which spec/delta drove the work.

**Input.** The PR (open or about to open). Every prior-kata artefact, ready to link. The redaction checklist: secrets, credentials, customer data, internal URLs, employee names, proprietary domain terms.

> Fallback if you skipped earlier katas: use the review+adversarial sample, or any recent PR you opened with AI assistance — backfill the provenance block on it; the read-as-a-stranger test transfers. (Dependency-fallback rule.)

**Goal.** A PR opened (or PR description updated) with the seven-field provenance block filled — no `N/A` placeholders on real fields — every linked artefact reachable from the PR, a completed redaction pass, and a *read-as-a-stranger* self-test where a reviewer without prior context could merge with confidence from the evidence alone.

**Superpower moment.** A reviewer who was never in the session can merge with confidence from the PR alone — the full decision chain is linked and legible.

**AI speed/scale moment.** The agent fills the seven-field provenance block and runs the redaction scan across every linked artefact in minutes, so your effort moves from assembling evidence to confirming the read-as-a-stranger test passes.

**Provenance block template (paste into PR body).**

```md
## Provenance

- Tool / model: <client>, <model version> (<date>)
- Context loaded: hot file <SHA>, warm files [...], Skills [...]
- Verification gates: <linter result>, <typecheck result>, <tests result>, <CI gate result>
- Human decisions: <one decision the human made and the agent did not, with reason>
- Known limitations: <at least one honest gap>
- Session duration: <minutes>
- SDD approach: <link to spec or delta>

## Linked evidence
- Spec or delta: <link to specs/<feature-id>/spec.md or changes/<change-id>/delta.md>
- Plan and tasks: <link to specs/<feature-id>/tasks.md or changes/<change-id>/tasks.md>
- Session log: <link to sessions/<task-id>/session-log.md>
- Independent tests: <link to test file path recorded in session log>
- Review (seven lenses + adversarial pass): <link to reviews/<pr-or-task-id>/review.md>
- Architectural debate, if any: <link to docs/decisions/<feature-id>-debate.md>
- Replay packet, if any: <link to docs/replay/<run-id>-packet.md>
```

**Steps.**
1. Open or update the PR. Title in imperative mood, one short sentence. PR body starts with a one-paragraph summary of what changed and why.
2. Fill the provenance block with this prompt. Each field gets an answer. Tool + model + date are factual. Context loaded names the hot file SHA and warm files actually referenced. Verification gates name what ran and what failed (honesty beats clean). Human decisions name ≥ 1 decision the human made and the agent did not. Known limitations name ≥ 1 honest gap:
   ```
   Fill the provenance block below using the artefacts I'll paste.
   Each field gets a specific answer:
   - Tool/model — exact client, model name and version, date.
   - Context loaded — hot file SHA, warm files actually loaded,
     Skills triggered.
   - Verification gates — gate name + result (PASS / FAIL / SKIPPED).
   - Human decisions — at least one decision I made and the agent
     did not, with my reason.
   - Known limitations — at least one honest gap (NOT "N/A").
   - Session duration — supervised minutes.
   - SDD approach — link to spec or delta.
   Template:
   {{PASTE PROVENANCE TEMPLATE}}
   Artefacts:
   {{PASTE session-log.md, review.md, spec.md / delta.md}}
   ```
3. Link every prior-kata artefact. Each link is either a path in the repo or a stable URL — never *"in my notes"*.
4. Redact with this prompt. Walk every linked artefact. Scan for: secrets, credentials, customer data, internal URLs, employee names, proprietary domain terms. **Do this before pushing — once on the remote, redaction is a force-push operation:**
   ```
   Scan each linked artefact below for: secrets, credentials,
   customer data, internal URLs, employee names, proprietary
   domain terms. For each match output:
   - artefact path
   - line number
   - matched value (redacted to first/last char)
   - suggested redaction
   Artefacts to scan:
   {{PASTE ALL LINKED ARTEFACTS}}
   ```
5. Read-as-a-stranger self-test. Close the local context. Re-open the PR cold. Ask: *"If I had not run this work, could I merge with confidence from this PR alone?"* If no, name the missing evidence and add it.
6. Self-check. No `N/A` on real fields. Every linked artefact reachable. Redactions applied. Read-as-a-stranger passed.
7. *(Optional, machine-parseable mechanic.)* Author the provenance block as YAML frontmatter at the very top of the PR body (one parseable block with all seven fields) and mirror the prose version below it, so a PR-template CI gate can validate every field is present without scraping prose.

**Human-owned call.** You name the decision the agent did not make and the one honest limitation, and you own the redaction sign-off before push — once on the remote, removing a leaked secret is a force-push.

**Tips:**
- Provenance field filled with *"N/A"* for known-limitations — every non-trivial PR has ≥ 1 area unresolved; force one honest limitation.
- A *human decisions* line that says *"approved AI suggestions"* — that's not a decision, it's invisible approval; name one decision the human actually made and the agent did not.
- Linking artefacts not in the repo — *"in my notes"* isn't a link; paste the section into the PR body or commit a redacted copy.
- Skipping the redaction pass — once on the remote, removing internal URLs and employee names is a force-push operation.
- Forgetting to read the PR cold — the author already knows; the reviewer doesn't.
- PR title trying to be a provenance block — title is imperative mood, provenance lives in the body.

**Outcome.** You have a PR with a complete provenance block, linked evidence, a clean redaction pass, and a verified read-as-a-stranger test. The PR is the integration of every prior kata's artefact.

**Links.**
- Deep Theory §5.10 — Maintenance & Support (provenance and PR evidence).
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

---

##### Kata K 5.D.12 — Run a defender/attacker debate on an architectural fork (Advanced)

```yaml
kata_id: 5.D.12
consumes_from: 5.D.4
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.4.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Engineering specialists (advanced extension)
**Micro-skill:** running a structured defender/attacker debate on a real architectural fork in your own stack, marking each claim as *evidence-backed / assumption / unknown*, and writing a falsifiable decision with reversal-evidence criteria.

**Tools, cost, and access:**
- Primary tool: **two sessions that each meet the Context isolation standard** — Claude + ChatGPT, Claude + Gemini, Cursor + Claude Code (tier A, strongly preferred), or same client with two re-authenticated accounts (tier B). Two tabs in the same client = same session.
- Alternative tool: [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) Party Mode if available and stable in your setup.
- Required input: one real architectural fork in your stack — a decision with two plausible options where the team has not yet committed. Sync vs async messaging, Postgres vs DynamoDB, server cache vs no cache, monorepo vs split repos.
- The fork must be a real decision you (or your team) will make in the next month. **Made-up forks produce shallow debates because nothing is at stake.**

**Challenge.** Architectural decisions made by a single agent or a single engineer converge on the path of least cognitive friction. If you lean toward async, the agent will produce a confident case for async. The agreement is not evidence of correctness; it's evidence of shared blind spots. Structured debate forces the disagreement to surface. Two role-separated perspectives — one advocating each side — attack each other's case. The engineer's job is not to pick the winner; it's to extract the strongest dissent each side raises and use both to shape the decision. The decision still belongs to a human. The debate's job is to make the rejected alternative legible.

**Input.** One real architectural fork. 3–5 decision criteria written up front (latency, complexity, operational cost, team familiarity, reversibility). **Without explicit criteria, the debate degenerates into preference exchange.** Two sessions meeting the Context isolation standard.

> Fallback if you have no real fork: use the spec sample's architecture, or pick a fork from a recent ADR archive; the debate move transfers even if the decision is already made — useful as a counter-factual exercise. (Dependency-fallback rule.)

**Goal.** A debate summary at `docs/decisions/<feature-id>-debate.md` (one to two pages) containing: the fork stated as one question, 3–5 decision criteria up front, each side's strongest case, the strongest dissent each side raises against the other after cross-pollination, each claim marked *evidence-backed / assumption / unknown*, a decision (*one option, one-sentence why, naming a driving criterion* — or *"defer pending evidence"* if unknowns dominate), and reversal-evidence criteria (*"revisit if [signal] is observed within [timeframe]"*).

**Superpower moment.** The rejected architecture is legible — anyone can read why the other fork lost and what evidence would reverse the call.

**AI speed/scale moment.** Two isolated sessions argue both sides of the fork and surface each side's strongest dissent in one round-trip, so your effort moves from building the case to judging which criterion drives the call.

**Steps.**
1. State the fork and the criteria. Write the one-sentence fork. Write 3–5 criteria. Be specific. *"Cost"* is too vague; *"AWS monthly bill under $X for the expected traffic"* is specific.
2. Set up the two perspectives with this prompt. The role separation + session isolation together is the kata — run it once per side (Option A in session A, Option B in session B):
   ```
   You are an architect advocating for {{OPTION A}} on the
   following fork:
   Fork: {{ONE-SENTENCE FORK}}
   Decision criteria (3–5):
   {{LIST}}
   Argue why {{OPTION A}} is the right choice given those criteria.
   Be specific about evidence — name benchmarks, references,
   precedent. Do NOT concede prematurely. Do NOT acknowledge any
   weakness in your option unless I ask you to.
   Output one paragraph (max ~200 words).
   ```
3. Round 1 — each side states its case. Ask each session for one paragraph. Note which criteria each side foregrounds and which they downplay. The downplaying is often where the real trade-off lives.
4. Round 2 — cross-pollination with this prompt. Paste Option B's case into Option A's session and ask for the strongest objection. Do the same in reverse. Pick the strongest dissent per side — usually one that names a specific failure mode or quantified cost:
   ```
   Here is the opposing argument for {{OPTION B}}:
   {{PASTE OPTION B'S ROUND-1 CASE}}
   Given the criteria below, what is the strongest objection to
   this argument? Name a specific failure mode or quantified cost.
   Do NOT restate your own case — only attack theirs.
   Criteria:
   {{LIST}}
   ```
5. Mark each claim *evidence-backed / assumption / unknown*. *"Postgres scales to 10K writes/sec on commodity hardware"* — evidence-backed if you have a benchmark, assumption if it's folklore.
6. Write the decision and reversal-evidence. *"Decision: Option [A/B]. Driver: [criterion]."* Or, if assumptions and unknowns dominate: *"Decision: defer pending evidence — collect [signal] before choosing."* Add: *"If [observable signal] is seen in [timeframe], revisit."*
7. Self-check. Re-read the rejected option's case. Could you argue for it convincingly using only the words on the page? If not, expand the rejected side's case.
8. *(Optional, side-by-side mechanic.)* Render the debate body as a two-column Markdown table (`Option A claims / objections · Option B claims / objections`) with each row marked `[evidence-backed]`, `[assumption]`, or `[unknown]` so the asymmetry between sides is visible at a glance.

**Human-owned call.** You own the architectural decision and its reversal-evidence criteria — the debate makes the rejected option legible, but choosing the fork, and naming what would reverse it, stays human.

**Tips:**
- Both agents agreeing after one round — push for actual disagreement; if both agree easily, the fork wasn't real. Find the trade-off they're both papering over.
- Letting one perspective dominate — if Option A's advocate produces three paragraphs and Option B's gets one, reset and re-prompt the weaker side with a stronger framing.
- Picking a fork where you already know the answer — *"Should we keep Postgres or switch to Mongo?"* (you prefer Postgres) — the debate will rationalise. Pick a fork where you genuinely don't know.
- Skipping the criteria — without criteria the debate is about who writes more confidently; the criteria are 80% of the decision.
- Forgetting reversal-evidence — architectural decisions without reversal-evidence become identity (*"we are a sync-messaging team"*); add it and the decision becomes falsifiable.
- Treating BMAD Party Mode as required — it's one good tool; a two-session manual setup works equally well. The kata is the discipline, not the tooling.

**Outcome.** You have one structured debate on a real architectural fork, with claims marked, the strongest dissent on each side surfaced, a falsifiable decision, and reversal-evidence. The artefact goes into your team's ADR archive and links from the PR provenance block where relevant.

**Links.**
- Deep Theory §5.4 — Code Quality & Review (structured debate framing).
- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) — Party Mode reference.
- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

---

##### Kata K 5.D.13 — Draft a replay packet for a failing agent run (Advanced)

```yaml
kata_id: 5.D.13
consumes_from: 5.D.7
dependency_fallback: artefacts/500-deep/_fallbacks/5.D.7.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Engineering specialists (advanced extension)
**Micro-skill:** drafting a redaction-ready replay packet for one failing or risky agent run using the canonical template — sensitivity header, task/prompt, context snapshot, model and client metadata, ordered action log, output, triage note — with honest gaps where the client does not expose evidence.

**Tools, cost, and access:**
- Primary tool: any agentic coding client where you can capture session metadata (prompt, model, time, tools called, output). Manual capture is acceptable.
- Required input: one agent run that failed, was rejected, or produced a risky suggestion. **The run must be from your own work in the last week, or the provided scenario.** Hypothetical failures don't work — the packet must hold up against real ambiguity.
- Optional: a second engineer willing to spend ten minutes triaging the failure using only the packet — useful for the falsifiable test, not required.
- Optional: an observability tool with trace replay (Langfuse, Braintrust, Arize Phoenix, LangSmith, Helicone). If you have one, attach the real trace.

**Challenge.** The discipline that separates L3 engineering from L2 is whether you can hand a failing agent run to someone else and they can reconstruct what happened. L2 engineers say *"the agent went off the rails"* and the conversation ends because there's no shared evidence. L3 engineers attach a replay packet to the PR or the postmortem, and the next engineer reads it and arrives at the same diagnosis without asking. The hard part: replay packets can't be reconstructed reliably after the fact. **Capture during the run, not after.**

**Input.** One real failing or risky agent run from the last week. If you can't find one, use the provided scenario: *"Agent generated a migration that drops a column the application still reads."* The original task you gave the agent. The session log, transcript, or whatever evidence you have.

> If the session is closed and you can't recover it, use the session-log sample as the run under triage, or pick a different real run — the packet cannot be invented. (Dependency-fallback rule.)

**Goal.** A replay packet at `docs/replay/<run-id>-packet.md` using the canonical template with every section either filled or marked as a known gap, enough observable evidence (prompt, model metadata, action log, output) for someone else to follow the failure trajectory, a triage note (failure mode · trigger · how caught · correction / mitigation), and a sensitivity header with a redactions-applied list (even if empty).

**Superpower moment.** A failing agent run is now reproducible by someone else — they reach your diagnosis without asking you a single question.

**AI speed/scale moment.** The agent curates the ordered action log and context snapshot from the transcript into the canonical packet in minutes, so your effort moves from reconstructing the run to triaging the failure.

**Canonical packet template (use verbatim).**

```md
# Replay packet — <run-id>

Sensitivity: internal / confidential / redacted

## Redactions applied
- ...

## Task / prompt
...

## Context snapshot
- Hot file: ... (commit SHA where possible)
- Warm files: ...
- Skills/rules: ...
- Spec / delta: ...
- Other context: ...

## Model and client metadata
- Client:
- Model / version if visible:
- Date / time:
- Mode: supervised / async

## Ordered action log
1. ...
2. ...

## Output or offending portion
...

## Triage note
- Failure mode:
- Trigger:
- How it was caught:
- Correction or mitigation:
- Packet sufficient for triage: yes / no / unsure
```

**Safety warning.** Do not commit raw transcripts containing secrets, customer data, credentials, private incident content, or proprietary data to an unapproved repo. Redact sensitive fields and record the redactions in the packet header.

**Steps.**
1. Pick the run and confirm you have the evidence. Open the failed run. Confirm you can recover: original task, context the agent saw, model used, tool calls. If any required element is unrecoverable, pick a different run or note the gap honestly.
2. Apply the sensitivity header. Set `Sensitivity:` to `internal`, `confidential`, or `redacted`. Note redactions you plan to apply.
3. Capture the task / prompt. Paste the exact prompt the agent saw — not your paraphrase. If the prompt referenced a Skill or rule file, name the version / path.
4. Capture the context snapshot with this prompt. List hot file (with commit SHA), warm files, Skills triggered, rule files in scope, MCP / tool servers connected, spec or delta involved. Where your client doesn't expose a field, write the limitation: *"Loaded-files list not exposed by client in current version."*:
   ```
   Help me capture the context snapshot for replay packet
   <run-id>. List every observable context the agent had access
   to at the start of the failing session:
   - Hot file path + commit SHA (if recoverable).
   - Warm files loaded (named or inferred from references).
   - Skills triggered.
   - Rule files in scope.
   - MCP / tool servers connected.
   - Spec or delta the agent was working against.
   For each field, if the client did NOT expose the value, write
   the limitation explicitly. Do NOT invent values.
   ```
5. Capture model and client metadata. Client, model / version (if visible), date / time, mode (supervised or async). One line each.
6. Capture the ordered action log with this prompt. Walk the session in order. For each observable move, record: *step N: agent did X, saw Y, decided Z based on visible evidence*. Aim for one numbered line per agent action. Do not attempt to capture hidden chain-of-thought:
   ```
   Walk the session transcript below in order. Produce a curated
   ordered action log — ONE numbered line per discrete agent
   move. For each move record:
   step N: agent did X, saw Y, decided Z based on visible evidence.
   Skip filler. Cut acknowledgements and chatter. Include retries,
   tool-call failures, intermediate edits.
   Do NOT capture hidden chain-of-thought — only observable
   evidence. If reasoning isn't visible, write "(reasoning not
   exposed by client)".
   Transcript:
   {{PASTE TRANSCRIPT}}
   ```
7. Capture the output and triage note. Paste the final diff, error, rejected suggestion, or broken state. Fill the triage note.
8. Self-check. Are gaps honestly named? Sensitive content properly redacted? Confirm the packet can stand alone as the artefact you'd attach to a PR, postmortem, or handover.
9. *(Optional, hybrid-frontmatter mechanic.)* Author the packet header (sensitivity, model, client, date/time, mode) as YAML frontmatter at the top of the file, and the rest as Markdown body, so incident tooling can index packets by client/model/mode without parsing the body.

**Human-owned call.** You own the triage verdict — failure mode, trigger, mitigation — and the sensitivity and redaction call before the packet is shared, including which fields are honest gaps the client never exposed.

**Tips:**
- Reconstructing the action log from memory an hour later — already wrong; capture during the session or pick a run where the log is still accessible.
- Pasting walls of transcript without structure — a 200-line raw transcript is not a packet; the action log is *curated*, one numbered line per discrete move.
- Skipping the metadata — client and model are the highest-value metadata; if your client doesn't expose the model name, write the limitation.
- Picking a run that wasn't really risky — *"agent suggested a verbose function name and I rewrote it"* isn't replay-packet material. Use runs where the failure mattered: a wrong migration, a deleted file, a suggested architecture that would have broken a contract.
- Trying to capture hidden chain-of-thought — most clients don't expose internal reasoning; capture observable evidence and name the rest as a gap.
- Skipping the sensitivity header — some failing runs contain prompts with internal URLs, employee names, or proprietary terms.
- Confusing replay packet with full trace replay — tools like Langfuse offer trace replay; the replay packet is the base-level artefact that works without those tools.

**Outcome.** You have one redaction-ready replay packet at `docs/replay/<run-id>-packet.md` for a real failing or risky agent run, with observable evidence captured, gaps honestly named, and sensitivity marked. The packet is the artefact you attach to PRs, postmortems, and handovers when the agent run failed.

**Links.**
- Deep Theory §5.10 — Maintenance & Support (observability and replay).
- [Langfuse](https://langfuse.com), [Braintrust](https://braintrust.dev), [Arize Phoenix](https://phoenix.arize.com), [LangSmith](https://www.langchain.com/langsmith-platform) — optional trace-replay tools.

---

**Integration note.** The thirteen artefacts chain into one decision trail: context bundle → Skill → CI gate → spec or delta → plan and tasks → code and session log → independent tests → seven-lens review → adversarial findings → PR with provenance block. The advanced katas (K 5.D.12 and K 5.D.13) produce side artefacts — the architectural debate and the replay packet — that attach to the PR when the underlying decision or failure mode warrants it. The advanced katas are not required for base completion.
