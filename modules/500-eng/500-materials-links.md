## 2 — Materials and Links

### Required Materials

**Templates the module uses (copy-paste skeletons, all defined inline in the katas):**

- **Layered context bundle** — hot rule file (`CLAUDE.md` / `AGENTS.md`, ≤ 80 lines), warm `docs/context/stack.md`, cold `context/cold/gap-log.md`. (K 5.W.1, K 5.D.1.)
- **Feature spec** — Goal · Inputs · Outputs · Normalisation · Grouping · Aggregation · Edge cases · CLI · Out of scope, plus an NFR budget in numbers. (K 5.W.2, K 5.D.4.)
- **Brownfield delta** — preserved-behaviour sentence · ADDED · MODIFIED · REMOVED · REMOVED audit · risk note. (K 5.D.5.)
- **Plan + tasks** — one component per section with named seams; 4–8 tasks, each Input · Output · Done. (K 5.D.6.)
- **Session log** — task spec · context loaded · ordered action log · rejected alternatives · verification gates · outcome. (K 5.D.7.)
- **Seven-lens review + adversarial pass** — one section per lens with `file:line` findings and severities, adversarial section appended, verdict on top. (K 5.D.9, K 5.D.10.)
- **PR provenance block** — tool/model · context loaded · verification gates · human decisions · known limitations · session duration · SDD approach, plus linked evidence. (K 5.D.11.)
- **Replay packet** — sensitivity header · task/prompt · context snapshot · model metadata · ordered action log · output · triage note. (K 5.D.13.)
- **Role-agent definition** — Claude Skill or Claude Code sub-agent carrying the seven required fields with guardrails inline. (K 5.3.)

**Tools for AI-native engineering work** — pick one per row. EPAM teams confirm allow-list status against the internal data-class matrix before pasting non-public material; external learners pick whichever vendor in each row they can access. EPAM tools marked `*`.

| Capability | Tools | Use in this module |
|---|---|---|
| Coding agents | CodeMie Claude*, Claude Code, GitHub Copilot, Cursor, Codex, Gemini | Wide series, K 5.D.1–13 |
| Rule files / context bundles | `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc` | K 5.W.1, K 5.D.1 |
| Spec-driven development | GitHub Spec-Kit (`/speckit.specify`, `/speckit.plan`, `/speckit.tasks`), OpenSpec (`openspec` CLI / `/opsx:` commands) | K 5.D.4, K 5.D.5, K 5.D.6 |
| Skill authoring | Claude Skills, Cursor Skills, Goose | K 5.D.2, K 5.3 |
| CI / required checks | GitHub Actions, GitLab CI, Bitbucket Pipelines, Azure Pipelines | K 5.W.3, K 5.D.3 |
| Test + lint | `pytest`, `ruff` (or the repo's own runner) | K 5.W.3, K 5.D.8 |
| MCP servers | EPAM Digital Platform MCP*, public servers (filesystem, GitHub, Postgres) | K 5.D.1, K 5.D.13 |
| Observability / trace replay | Langfuse, Braintrust, Arize Phoenix, LangSmith, Helicone | K 5.D.13 |
| Structured-debate harness | two isolated sessions (different client/model), BMAD-METHOD Party Mode | K 5.D.12 |
| Role-agent build (Final Kata) | Claude Skills, Claude Code sub-agents | K 5.3 |

### Internal Knowledge (EPAM-specific)

- **CodeMie Claude** (`codemie-claude`) — the EPAM-provisioned build of Claude Code; request access via [support.epam.com](https://support.epam.com). Reads the same rule files and slash commands as the public `claude` CLI.
- EPAM AI-tool allow-list (data-class matrix) — *"what can I paste where"* before any non-public material enters a tool.
- The Engineering Development Registry taxonomy — the ten Deep Theory sub-sections map to it (5.1–5.10).
- The Architecture Context Pack from the Architecture module — optional upstream input for the context bundle (K 5.D.1) and the spec NFR budget (K 5.D.4).

### External References (Optional) — self-study shelf

Pick depth, not breadth. Read at least one per cluster relevant to your work.

**Context, rule files, and Skills**
- [AGENTS.md specification](https://agents.md/) — tool-agnostic rule-file format.
- [Anthropic — Equipping agents with Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- [Claude Code — memory and CLAUDE.md](https://code.claude.com/docs/en/memory).
- [Claude Code — best practices](https://code.claude.com/docs/en/best-practices) — official guide: explore-plan-implement-commit workflow, CLAUDE.md authoring, parallel sessions, headless use, and common failure patterns.
- [EvoMap — Agent superpowers: behavior constraints that work](https://evomap.ai/blog/agent-superpowers-behavior-constraints-work) — comparative view of constraint mechanisms (CLAUDE.md, `.mdc` rules, AGENTS.md) across Claude Code, Cursor, and Codex; covers constraint drift and session-amnesia failure modes.
- [Aider et al. — On the impact of AGENTS.md files on AI coding agent efficiency](https://ar5iv.labs.arxiv.org/html/2601.20404) — empirical study across 124 PRs showing a 28% reduction in wall-clock time and 16% fewer output tokens when AGENTS.md files are present; quantitative grounding for the rule-file investment.

**Spec-driven development**
- [GitHub Spec-Kit](https://github.com/github/spec-kit).
- [OpenSpec](https://github.com/Fission-AI/OpenSpec) — `openspec` CLI with `/opsx:` brownfield delta commands.
- [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) — open-source multi-agent agile framework with 12+ agent personas (analyst, architect, developer, QA) and 34+ structured workflows covering the full delivery lifecycle; includes Party Mode for single-session multi-agent simulation.
- [The 19-Agent Trap](https://paddo.dev/blog/the-19-agent-trap/) — counter-argument: large agent networks often mirror waterfall phase-gating and dilute output quality due to context overhead; useful calibration before adopting complex orchestration.
- [SDD: From Code to Contract in the Age of AI Coding Assistants](https://arxiv.org/html/2602.00180v1) — academic paper introducing three SDD rigor levels (spec-first, spec-anchored, spec-as-source), with evidence of up to 50% error reduction when AI generates code from human-refined specifications.
- [InfoQ — Spec Driven Development: When Architecture Becomes Executable](https://www.infoq.com/articles/spec-driven-development/) — frames SDD as drift detection: architecture as a self-policing control system that continuously enforces declared intent; practical governance model for AI-native teams.

**Review, verification, and independence**
- [Anthropic — Towards understanding sycophancy](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models) — why independent verification matters.
- [Anthropic — Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — supervised vs async framing.
- [Connectory — Why AI-generated code needs different review standards](https://www.connectory.ai/blog/ai-generated-code-review-standards/) — names AI-specific failure modes (delayed detonation 30–90 days out, self-validating tests, silent dependency drift) and provides differential quality gates designed for AI-generated code rather than adapted from traditional SAST.
- [Secure Code Warrior — Prompt injection and the security risks of agentic coding tools](https://www.securecodewarrior.com/article/prompt-injection-and-the-security-risks-of-agentic-coding-tools) — demonstrates real prompt-injection attacks against Claude 3.7 via repository files and MCP servers (~1-in-8 succeed); concrete evidence for Lens 6 (security/tool-call surface) and the trusted-vs-untrusted-data boundary.

**CI and observability**
- [GitHub Actions — required status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/defining-the-mergeability-of-pull-requests/about-protected-branches).
- [Langfuse](https://langfuse.com), [Braintrust](https://braintrust.dev), [Arize Phoenix](https://phoenix.arize.com), [LangSmith](https://www.langchain.com/langsmith-platform) — trace replay.
- [Augment Code — Agent observability for AI coding](https://www.augmentcode.com/guides/agent-observability-for-ai-coding) — explains why conventional APM fails for non-deterministic agent output and introduces a four-pillar framework (traces, evaluations, cost tracking, attribution); useful alongside the tracing platform links above.

**Agent / Skill build**
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents).

### Reference Cases and task menu

Practice runs against real project material. **First choice is always your own current project / repo.** This module is `learner-project`-based: the Wide series builds a self-contained **log-summariser CLI sandbox** (synthetic logs only, AI-generated on your laptop); the Deep series runs on **one real repo from your own work** — or on the sandbox the Wide series produced if you have nothing else. If you would rather work a fixed external brief, Case A (Meridian Retail Group) or Case B (Kepler Insurance) from the course **Reference Cases** (curriculum repo: `modules/001-reference-cases.md`) both work — pick one and stay on it across every kata. (Case C is the Data module only.)

When a kata says *"use a real, recurring task,"* pick from this menu — tasks the Engineering role would actually own:

- **Bootstrap the context bundle** for a repo: generate the hot rule file, verify one warm claim against the code, record three honest cold gaps. (K 5.D.1.)
- **Convert a re-used prompt into a portable Skill** plus its repo-rule fragment, load-tested for zero repo-fact leakage. (K 5.D.2.)
- **Ship one server-side CI required check** (test-file deletion guard, provenance-field check, secret scan, migration-changelog check, or lint/typecheck), verified against a failing and a passing diff. (K 5.D.3.)
- **Spec a feature and drive the implementation from it** (greenfield) or **produce a brownfield delta** with honest ADDED / MODIFIED / REMOVED accounting and a risk note on the highest-risk preserved behaviour, then stress-test the spec or delta with a fresh-session audit. (K 5.W.2, K 5.D.4, K 5.D.5.)
- **Generate independent tests from the spec alone** in an isolated session, then run a seven-lens review and an adversarial pre-mortem on the diff. (K 5.D.8, K 5.D.9, K 5.D.10.)
- **Assemble a PR provenance block** that links the spec, session log, tests, and review so a stranger can merge with confidence. (K 5.D.11.)
