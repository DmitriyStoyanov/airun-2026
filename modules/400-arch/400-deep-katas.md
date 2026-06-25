---
type: kata-series
series_id: 4.D
module_id: 400
title: Deep kata series — build the architecture-automation agents and design the AI-native architecture layer
created: 2026-05-30
last_reviewed: 2026-06-24
status: review
persona: role-specialist
reference_case: A
superpower_moment: You built four architecture-automation agents and an AI-native architecture pack — so impact analysis, governance conformance, handoff, and documentation run from one grounded context, and a real AI feature is designed end to end with fallbacks.
end_to_end_artefact_folder: artefacts/400-deep/
tool_surface: [2, 7, 12]
mechanic_surface: [markdown, config-file, eval-table, diagram]
input_surface: [text, diagram, table]
output_surface: [markdown, json, diagram]
katas: [4.D.1, 4.D.2, 4.D.3, 4.D.4, 4.D.5]
---

### 3.2 — Deep kata series (role specialists only)

The five Deep Katas shift the work from *using AI to do architecture* to *building AI automation that does architecture work*. Each kata produces a **tool-agnostic agent specification** — a markdown contract (purpose, inputs, outputs, tools, prompts, constraints, observability) that an architect could implement in Claude Skills, Cursor rules, a custom Agent SDK harness, or as an MCP server. The portable spec is the artefact; the reference implementation is left as practical-part work.

You stay on the **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`) Meridian Retail Group project. Each kata consumes the Meridian Architecture Pack produced by the wide katas (`00-discovery-context.md` → `06-nfrs.md`) and produces an agent that operates on it.

The agent contract format follows Deep Theory §4.6 (Handoff & Support) — agents are components with contracts, not anthropomorphised helpers. The kata is not done until the contract has been *tested* on a concrete Meridian scenario.

*Goal:* Build four architecture-automation agent contracts (impact analysis, governance conformance, handoff generation, documentation) plus an integrated AI-native architecture pack for Meridian's Phase 3 personalization feature, across five 30-minute katas.
*Persona:* role-specialist. A Solution, Software, Technical, or Enterprise architect building the role's automation.
*Superpower moment:* You built four architecture-automation agents and an AI-native architecture pack — so impact analysis, governance conformance, handoff, and documentation run from one grounded context, and a real AI feature is designed end to end with fallbacks.
*Reference case:* Case A — Meridian Retail Group. Use a real architecture problem from your current project if you have one; otherwise stay on Meridian so the agents compose.
*Artefact folder (curriculum repo):* `./modules/400-arch/artefacts/400-deep/` — you can find output examples there.

**Series output:** `meridian-arch-agents/` with `arch-impact/`, `governance-check/`, `handoff-gen/`, `docs-gen/`, `phase3-ai-arch/`.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 4.D.1 — Build an Architecture Impact Analysis Agent (Flagship)

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Architecture specialists
**Micro-skill:** Author a tool-agnostic agent specification that, given a proposed change to a system and the system's architecture pack, runs a Mini-ATAM-style impact analysis and emits a structured trade-off report. Test the spec by running it manually against the Phase 3 scenario "Add LLM personalization to checkout."

**Tools, cost, and access:**
- Primary tool: any text editor; draft and stress-test the contract with EPAM DIAL or CodeMie.
- Inputs from upstream: `meridian-arch-pack/00-discovery-context.md` … `06-nfrs.md`.
- **Fallback if you skipped the wide series:** use these three Meridian facts directly: (1) the Meridian tech stack; (2) NFR targets — p95 checkout latency < 1500ms EU, 99.95% availability per region, < $0.04/checkout cost; (3) ADR-002 "all cross-service events transit Kafka with Outbox; no direct sync calls between Cart, Order, Inventory."

**Challenge.**

Meridian's Phase 3 plans include ML personalization at the checkout — a "products you might want to add before paying" panel powered by an LLM call. Tomás Reyes needs to know what this change costs the architecture *before* anyone writes code. Today, this conversation happens in three meetings, costs four hours, and produces a Confluence page nobody re-reads. You will design an agent that produces the same answer from the architecture pack + the change description in under five minutes. The 30 minutes of this kata produce the **agent contract**; you run the agent manually once at the end to prove the contract works.

**Input.**

The proposed change description (paste exactly into your agent spec's test case):

> **Change:** Add an LLM-powered "you might want to add" recommendation panel to the EU checkout cart-review step. Source: Anthropic Claude Haiku via Anthropic API, with a 6-week catalogue embedding stored in Pinecone. Personalization prompt assembled from cart contents + customer loyalty tier + last 30 days of order history (retrieved from Order Service). Target: 4-recommendation grid, < 800ms p95 added to checkout latency. Owners: Phase 3 personalization squad. Rollout: 5% canary in Germany first.
```yaml
kata_id: 4.D.1
consumes_from: 4.W.7
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.7.sample.md
```

**Goal.**

`arch-impact/AGENT.md` — a complete agent contract (~80–120 lines) + one filled-in `arch-impact/sample-run.md` showing the agent's output for the LLM-personalization change.

**Superpower moment.** You built an assistant that answers "what does this change cost the architecture?" in five minutes instead of three meetings.

**AI speed/scale moment.** The agent compresses the three-meeting, four-hour impact analysis — building the utility tree, walking every ADR, scoring each NFR delta — into a two-to-three-minute run, so the architect's time moves from assembling the analysis to judging the recommendation it produces.

**Steps.**

1. Open `meridian-arch-agents/arch-impact/AGENT.md`. Write the **Purpose** section: one paragraph, name what change-types the agent handles (additions, replacements, removals), name what it explicitly does NOT do (cost the change in dollars — that needs a separate finance review).
2. Write the **Inputs** contract. Three named inputs: (a) a change description ≤ 500 words in a defined schema (`title`, `change_type`, `affected_surfaces`, `rollout_plan`); (b) the path to a Meridian architecture pack (the six files from the wide katas); (c) an optional `focus_dimensions` list to scope the analysis. Specify the format precisely — JSON, markdown frontmatter, or plain prose with required headings.
3. Write the **Outputs** contract. The agent emits a trade-off report with these named sections: (1) **Utility tree** — top-level quality attributes (performance, availability, modifiability, security, cost) decomposed into refinements relevant to the change; (2) **Affected ADRs** — list of ADR IDs from the pack that the change touches, each marked `compatible` / `requires-revision` / `violates`; (3) **NFR impact matrix** — for each NFR in `06-nfrs.md`, the predicted delta and whether the budget still holds; (4) **Risk register** — top 5 risks ranked by likelihood × impact, each with one mitigation; (5) **Recommendation** — one of `accept` / `accept-with-revisions` / `reject` / `defer-to-spike`, with a 2-sentence rationale; (6) **Human-owned decisions** — list of decisions the agent flags as out-of-scope-for-LLM (the budget approval, the legal sign-off on PII, the SCA flow change).
4. Write the **Tools** the agent requires (use Deep Theory §4.6.1 — Agent Contracts format): `read_arch_pack(path)` returns the six files; `lookup_adr(id)` returns the ADR body; `query_nfr(family)` returns NFR rows for a family; optional `web_search(query)` for benchmark data. For each tool: input schema, output schema, error mode. Then write the **Instructions** — the prompt the agent runs through, broken into phases: (1) parse change description, (2) read arch pack, (3) build utility tree for *this* change, (4) walk each ADR, (5) score each NFR delta, (6) produce risks, (7) emit recommendation. Cap the instruction at ~500 words.
5. Write the **Constraints** (what the agent must not do) and **Observability** sections. Constraints: do not generate ADR revisions itself (that is a separate agent); do not approve the change; do not silently omit NFRs whose impact is unclear (force `unknown — needs benchmark`). Observability: log the utility tree, log every ADR lookup, log the NFR matrix as structured JSON for the eval pipeline.
6. Run the agent manually against the LLM-personalization change. Follow your own instructions step by step, using only the tools you specified. Write the output into `sample-run.md`. Time yourself — if the manual run takes more than 10 minutes, your instruction is too vague (good agents finish in 2–3 minutes when run by an LLM).

**Human-owned call.** You own the `accept` / `accept-with-revisions` / `reject` / `defer-to-spike` recommendation and the human-owned-decisions the agent flags out of scope — the budget approval, the legal PII sign-off, the SCA-flow change. The agent reports the trade-offs; the architect decides whether the change ships.

**Tips:**

- Agent contract that says "the agent should analyse the change." That is not a contract; that is a wish. Force phase-by-phase instructions with named tool calls.
- Output schema that says "produce a report." Force named sections with structure (markdown headings or JSON schema). Reports without schemas drift across runs.
- No human-owned-decisions output. The agent will silently take ownership of decisions that need legal/finance/CISO sign-off. The output schema must force the agent to flag what it is *not* deciding.
- No observability — the agent runs in a black box. Without logs of the utility tree and ADR lookups, you cannot calibrate the agent later.
- Instructions written as one giant prompt. Break into phases — the agent should output intermediate artefacts (parsed change, ADR list, NFR matrix) the architect can inspect before the final report.
- The contract is under-specified — a second architect couldn't implement it without re-asking you. Tighten until the sample run flags the concrete NFR impact (the LLM call adds 600–800ms p95 to checkout, within 95% of NFR #1) and at least two human-owned decisions.

**Outcome.**

`AGENT.md` + `sample-run.md`: a tool-agnostic agent contract for Architecture Impact Analysis, tested on the LLM-personalization change. An engineer with a free afternoon could implement it as a Claude Skill, an MCP server, or a Cursor rule pack. Tomás Reyes can ask the agent "does this change cost us NFR #1?" instead of scheduling three meetings.

**Links.**
- Deep Theory §4.6.1 — Agent Contracts (Agents as Components) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.6.2 — Validation during Delivery (Mini-ATAM) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)

---

##### Kata K 4.D.2 — Build a Governance Conformance Agent

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Architecture specialists
**Micro-skill:** Author an agent contract that ingests a pull request (diff + description) plus the Meridian arch pack, then emits a conformance verdict against ADRs, NFR coverage, and required-control checklists.

**Tools, cost, and access:**
- Primary tool: any text editor; draft and stress-test the contract with EPAM DIAL or CodeMie.
- Inputs: `meridian-arch-pack/04-adr-001..003.md`, `06-nfrs.md`, and a sample Meridian PR diff (you will write a 20-line fake diff as test input).
- **Fallback for PR:** if you don't want to invent a diff, use this: "PR #4192 — Add direct synchronous call from Cart Service to Inventory Service for real-time stock lookup on add-to-cart. New endpoint `GET /inventory/sku/{id}` exposed by Inventory Service. Latency budget added: < 100ms p95."

**Challenge.**

ADR-002 says "no direct synchronous calls between Cart, Order, Inventory — all events transit Kafka with Outbox." The fallback PR violates this directly. Today, that PR gets merged because nobody on the reviewing squad remembers ADR-002 — and even if they did, no AI tool generating code reads ADRs. You will design the agent that does.

**Input.**

`meridian-arch-pack/04-adr-001..003.md`, `06-nfrs.md`, and a sample Meridian PR diff (write a 20-line fake diff as test input, or use the fallback PR under **Tools**).
```yaml
kata_id: 4.D.2
consumes_from: 4.W.5
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.5.sample.md
```
> Joined mid-series? The fallback above is a ready-made ADR set with Agent-Readable Summaries to check against. (Dependency-fallback rule.)

**Goal.**

`governance-check/AGENT.md` + `governance-check/sample-run.md` showing the agent catching the ADR-002 violation in the test PR.

**Superpower moment.** You built a reviewer that catches the architecture rule everyone forgets — on every pull request, automatically.

**AI speed/scale moment.** The agent reads every ADR's Agent-Readable Summary against every PR diff on every pull request — coverage no human reviewer sustains across a six-squad monorepo — so the architect's attention moves from re-reading ADRs at review time to tuning the rules the agent matches against.

**Steps.**

1. Write the **Purpose**: the agent runs on every PR opened in the Meridian monorepo (or its design-doc equivalent) and produces a verdict `compliant` / `requires-revision` / `blocking-violation` with citations. Out of scope: deciding whether a violation is acceptable (that requires a new ADR or exception).
2. Write the **Inputs** contract. Two inputs: (a) PR payload — diff (unified-diff format), title, description, base branch; (b) governance rules path — pointer to a directory of ADRs + NFRs (your `meridian-arch-pack/`). For each ADR, the agent extracts the Agent-Readable Summary as the **rule** (this is why ARS quality matters — see K 4.W.4). For each NFR, the rule is "the touched code/component must not move the budget out of compliance" (this overlaps with K 4.D.1 — call the Impact Analysis agent for delta-cost NFRs).
3. Write the **Outputs** contract. The verdict has: (1) **Summary** — one-line verdict + rule-violation count; (2) **Violations** — per violation: ADR/NFR ID, rule text quoted, location in diff (file + line), severity (`blocking` / `warning`), suggested fix; (3) **Coverage gaps** — checks the agent could not run because of missing context (e.g., "this PR touches the EU payment path but the diff does not include a test for PSD2 SCA — cannot verify NFR #1 conformance"); (4) **Required reviewers** — based on which rules were touched (a violation of ADR-002 should add Tomás Reyes; a touched PII path should add Asha Sundaram).
4. Write **Tools** and **Instructions**. Tools: `parse_diff(payload)`; `load_rules(path)` → list of rule objects with Agent-Readable Summary as the constraint; `match_rule_to_diff(rule, diff)` → matches found; `lookup_owner(file_path)` → reviewer mapping from a `CODEOWNERS`-equivalent. Instructions: phase 1 parse diff, phase 2 load rules, phase 3 for each rule run match-to-diff, phase 4 aggregate verdict. Cap instruction at ~400 words.
5. Write **Constraints** and **Observability**. Constraints: agent never auto-approves; agent never modifies the diff; agent never invents an ADR ID. Observability: log every rule that was evaluated (yes — even the ones that didn't fire — because absence of a fire is signal); log the diff parse output; emit Prometheus-style counters for `governance_violations_total{adr_id, severity}` so trends are visible.
6. Run the agent manually against the test PR. Expected verdict: `blocking-violation` citing ADR-002. The agent's suggested fix should be "publish a `stock-requested` event to Kafka and consume from Cart Service" — *not* "rewrite Inventory Service."

**Human-owned call.** You own whether a flagged violation is acceptable — granting an exception or writing a new ADR is the architect's call, never the agent's. The agent flags and routes to the right reviewer; the human decides whether the rule bends.

**Tips:**

- Agent that auto-approves "minor" violations. There is no such thing as a minor ADR violation; either it is the rule or it is not. The agent's job is to flag, not to grant exceptions.
- Rule matching that depends on file-name conventions ("if the file is in `payment/`, run PCI rules"). Force the rules to match the *semantic* of the change (call into Identity Service, modify checkout flow) — file paths drift.
- Rules with weak ARS. If your ADR-002 ARS is "we use Kafka," the agent has no constraint to match against. This kata exposes the cost of weak ARSs from K 4.W.4 — go back and fix them.
- Output that flags a violation but does not propose a fix. Reviewers triage faster when the agent has a suggested alternative. "Use Kafka Outbox instead" beats "this is wrong."

**Outcome.**

`governance-check/`: an agent contract that catches the most common Meridian ADR violation, routes the PR to the right human reviewer, and emits structured telemetry for governance dashboards.

**Links.**
- Deep Theory §4.5 — Governance & Standards (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.6.1 — Agent Contracts (Agents as Components) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Wide Theory Block 3 — Decisions / ADRs (Agent-Readable Summary) (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)

---

##### Kata K 4.D.3 — Build a Handoff Pack Generator Agent

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Architecture specialists
**Micro-skill:** Author an agent contract that consumes a complete architecture pack and produces a per-squad onboarding bundle — rule files (`CLAUDE.md`, `AGENTS.md`, `.cursor/rules/`), a pattern catalog excerpt, and an NFR cheat-sheet — scoped to the containers the squad owns.

**Tools, cost, and access:**
- Primary tool: any text editor; draft and stress-test the contract with EPAM DIAL or CodeMie.
- Inputs: full `meridian-arch-pack/` + a recipient brief (you will write a 5-line brief for the Meridian Identity squad).

**Challenge.**

Meridian has six squads. Each one needs to onboard to the platform fast — Lena Park (Internal Product Lead) is worried about being "left with a platform we can't operate." Today, onboarding is "read the Confluence space and ask Tomás when you get stuck." You will design an agent that produces a scoped, AI-tool-readable handoff per squad.

**Input.**

Full `meridian-arch-pack/` + a recipient brief (write a 5-line brief for the Meridian Identity squad).
```yaml
kata_id: 4.D.3
consumes_from: 4.W.7
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.7.sample.md
```
> Joined mid-series? The fallback above stands in for the architecture pack the handoff is scoped from. (Dependency-fallback rule.)

**Goal.**

`handoff-gen/AGENT.md` + a generated sample `handoff-gen/identity-squad-pack/` for the Identity squad (rule file + pattern excerpt + scoped NFR cheat-sheet + 3 ADR pointers).

**Superpower moment.** You built a generator that hands each team exactly the rules they need to start work — and nothing they don't.

**AI speed/scale moment.** One agent run produces a scoped onboarding bundle per squad — filtering the pack to owned containers, ADRs, NFRs, and patterns — so six tailored packs come out in minutes instead of six hand-curated Confluence pages, and the architect's effort moves from writing handoffs to defining each squad's scope brief.

**Steps.**

1. Write the **Purpose**: the agent produces a per-squad bundle that any AI tool (Claude Code, Cursor, Copilot) can read at the start of a session to know the squad's bounded context — the containers they own, the ADRs that govern them, the NFRs they must meet, the patterns they should reuse.
2. Write the **Inputs** contract. (a) Architecture pack path; (b) Squad brief — name, owned containers (subset of L2), in-flight features, recipient seniority (junior / mixed / senior — affects how much explanation to include).
3. Write the **Outputs** contract. The bundle contains: (1) `CLAUDE.md` (or `AGENTS.md` — generate both) — 1 page, four sections: project context, conventions, utilities to prefer, escalation gates. The escalation gates section names which ADRs trigger architect review; (2) `patterns.md` — only the patterns from `05-patterns.md` whose "Where on L2" intersects the squad's owned containers; (3) `nfrs-scoped.md` — only the NFRs whose container ownership column includes the squad's containers; (4) `adrs-relevant.md` — pointers to the ADRs whose Agent-Readable Summary applies to the squad's containers, with the ARS reproduced inline; (5) `integrations.md` (if any) — integration cards for cross-squad boundaries.
4. Write **Tools** and **Instructions**. Tools: `read_pack(path)`; `read_squad_brief(path)`; `filter_by_containers(item, container_list)` → returns items intersecting the squad's containers; `format_rule_file(template, content, recipient_seniority)` → applies more vs less inline explanation based on seniority. Instructions: phase 1 parse brief, phase 2 load pack, phase 3 filter pack to squad scope, phase 4 generate each output file using templates, phase 5 cross-check (every container the squad owns has at least one NFR; every ADR with a relevant ARS is in the bundle).
5. Write **Constraints** and **Observability**. Constraints: never invent rules not in the source pack; never widen the squad's scope beyond what the brief lists; flag missing context (if a squad owns Checkout but the pack has no checkout-specific NFR, emit a `coverage-gap`). Observability: log which pack items were filtered in vs out, and why; emit `handoff_coverage_total{squad, item_type}`.
6. Run manually for this Identity squad brief: **Squad: Identity. Owned containers: Identity Service, Auth0 (managed config), session-cache layer. In-flight: Phase 1 unified-identity migration from 6 regional CRMs. Recipient seniority: mixed (2 seniors, 4 juniors).** Expected output: a `CLAUDE.md` mentioning Auth0 as the IdP, ADR-003 (Auth0 vs in-house) in escalation gates, GDPR consent NFR scoped in, no cost NFR (the squad doesn't own that container).

**Human-owned call.** You own each squad's scope — which containers it owns, which features are in flight, what seniority the recipients are — and you read the `coverage-gap` flags to decide whether a squad's NFR set is actually complete. The agent fills the bundle from the scope you define; it never widens that scope on its own.

**Tips:**

- Agent dumps the entire pack into every squad's bundle. The point is *scoping* — if the bundle is the same for every squad, it is no better than handing them the wiki link.
- Rule files generated with no `escalation gates` section. The AI tools the squad uses will then merrily edit anything; the team only discovers the architect-review requirement at PR time.
- Agent generates `CLAUDE.md` but not `AGENTS.md`. The two have different audiences (Claude Code vs other coding agents) and live in different repos — generate both, sharing content where the conventions are tool-agnostic.
- No coverage-gap output. The most useful thing this agent does is flag that the Identity squad's NFR set is incomplete (e.g., no NFR for token refresh latency under load). Without the gap output, the missing NFR stays missing.

**Outcome.**

`handoff-gen/`: an agent contract + a working sample bundle for the Identity squad. The agent could be re-run for the Cart, Checkout, Inventory, BFF, and POS squads in minutes — producing six tailored onboarding packs from one architecture pack. This is **engineering guidance during delivery** in its L3 form — the architect's build-time answers packaged as a constraint the squad's agents read on every session, instead of a Slack thread or a wiki nobody opens.

**Links.**
- Deep Theory §4.5 — Governance & Standards (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.6.1 — Agent Contracts (Agents as Components) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Materials — Governance handoff template (**400-ARCH:Materials**, curriculum repo: `./modules/400-arch/400-materials-links.md`)

---

##### Kata K 4.D.4 — Build a Documentation-from-Models Agent

**Time:** ~30 min | **Difficulty:** Intermediate–Advanced
**Audience:** Architecture specialists
**Micro-skill:** Author an agent contract that converts Mermaid C4 diagrams + ADRs + NFRs into the five AI-generatable Arc42 sections, with provenance pointers back to the source artefact for every paragraph.

**Tools, cost, and access:**
- Primary tool: any text editor; draft and stress-test the contract with EPAM DIAL or CodeMie.
- Inputs: full `meridian-arch-pack/` from the wide series.

**Challenge.**

Meridian's $42M program will produce 18 months of documentation. Half of it will be stale a week after it ships. Worse, AI tools will generate plausible-sounding architecture descriptions that subtly contradict the actual ADRs. You will design an agent that produces Arc42-format documentation only from the source pack — never inventing, always citing.

**Input.**

Full `meridian-arch-pack/` from the wide series (C4 diagrams, ADRs, NFRs, patterns).
```yaml
kata_id: 4.D.4
consumes_from: 4.W.3
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.3.sample.md
```
> Joined mid-series? The fallback above is a ready-made container set for the §5 Building Block View. (Dependency-fallback rule.)

**Goal.**

`docs-gen/AGENT.md` + a generated `docs-gen/sample-arc42-meridian-phase1.md` covering the five AI-generatable Arc42 sections.

**Superpower moment.** You built a documentation writer that can't make things up — every sentence points back to where it came from.

**AI speed/scale moment.** The agent regenerates the five Arc42 sections from the pack on demand — weekly, or the moment a model changes — with a citation on every paragraph, so eighteen months of documentation stays current without the manual rewrite, and the architect's effort moves from drafting prose to curating the sections the agent can't source.

**Steps.**

1. Write the **Purpose**: the agent emits a draft of the five AI-generatable Arc42 sections — §1 Introduction & Goals, §3 System Scope & Context, §5 Building Block View, §8 Crosscutting Concepts, §9 Architecture Decisions. Out of scope: §4 Solution Strategy (requires human strategic intent), §6 Runtime View (specific scenarios — the agent can draft one but humans pick which), §10 Quality Requirements (NFR rationale — partially auto, partially human), §11–12 Risks/Glossary (human curation).
2. Write the **Inputs** contract. Pack path + optional "section subset" parameter (allowing partial regeneration when only one part of the pack changed). Also: a Confluence/Markdown output format toggle.
3. Write the **Outputs** contract. The five sections, with these source-mapping rules: §1 cites the discovery context (`00`) for goals; §3 reproduces the L1 diagram inline + lists external systems with one-line role descriptions from the L1 labels; §5 reproduces the L2 diagram + a per-container paragraph with (name, technology, responsibility, owned NFRs); §8 lists the crosscutting concepts — patterns from `05-patterns.md` placed with their locations + the integration boundaries from `03-deps.mmd`; §9 reproduces each ADR's Decision + Agent-Readable Summary (not the full body — full ADRs live in their own files). **Critical:** every paragraph in the output ends with a footnote citing the source file + section.
4. Write **Tools** and **Instructions**. Tools: `read_pack(path)`; `extract_section(file, heading)` returns markdown chunk; `render_mermaid_as_text(mmd)` returns prose description of the diagram (the doc has both the embedded Mermaid and the prose description for screen readers and AI consumers); `cite(content, source)` appends `[source: file#anchor]`. Instructions: phase 1 load pack, phase 2 for each Arc42 section run the section-specific composer, phase 3 cross-check every claim has a citation, phase 4 fail if any claim is unsourced.
5. Write **Constraints** and **Observability**. Constraints: never write a sentence without a source; never paraphrase an ADR's Decision (reproduce verbatim) — paraphrase loses constraint specificity; never include §4, §6, §10–12 in the auto-generated section list. Observability: emit `docs_citations_total{section}` so coverage is measurable; log any *uncited* claim as a hard failure.
6. Run manually for the Meridian arch pack. Generate the five sections. Verify: every paragraph in §3 cites L1, every container paragraph in §5 cites its row in `02-containers.mmd`, every ADR summary in §9 quotes the ARS verbatim.

**Human-owned call.** You own the sections the agent is barred from drafting — §4 Solution Strategy, §6 Runtime View scenario selection, §10 Quality Requirements rationale, §11–12 Risks and Glossary — because they need strategic intent the pack does not hold. The agent drafts what it can source; you write what requires judgement.

**Tips:**

- Agent paraphrases ADR Decision statements. The Decision is a constraint — paraphrasing softens it. Reproduce verbatim, even if it reads stilted.
- Agent invents a crosscutting concept that is not in the pack ("Observability is a crosscutting concern"). Reject — if observability is not in `05-patterns.md`, do not introduce it here.
- Agent generates §4 Solution Strategy anyway. Reject — that section requires the architect's strategic intent, which is not in the pack. Forcing the agent to draft it produces plausible nonsense.
- No prose description alongside Mermaid diagrams. AI tools (and screen readers, and grep) read text, not pixels. Each diagram needs a 3–5 line prose mirror.
- Citations point to a file but not a heading. `[source: 02-containers.mmd]` is weaker than `[source: 02-containers.mmd#cart-service]`. Force the anchor.

**Outcome.**

`docs-gen/`: an agent contract that produces Arc42 §1, §3, §5, §8, §9 with full traceability. Tomás's team can regenerate the architecture document weekly from the pack, with every claim sourced — and they'll notice the day a generated doc fails to compile because someone changed `02-containers.mmd` without updating the ADRs.

**Links.**
- Deep Theory §4.6.3 — Knowledge Transfer (documentation from models) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- [Arc42 method](https://arc42.org/overview)

---

##### Kata K 4.D.5 — Design the AI System Architecture for Phase 3 Personalization

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Architecture specialists
**Micro-skill:** Produce an integrated AI-system architecture pack for the Phase 3 LLM personalization feature — component map, request flow with latency budget, fallback chain, cost+rate-limit design, observability + security — in one coherent design document that the Impact Analysis agent from K 4.D.1 can ingest.

**Tools, cost, and access:**
- Primary tool: any text editor + [mermaid.live](https://mermaid.live); draft and stress-test the design with EPAM DIAL or CodeMie.
- Inputs: the Phase 3 personalization change description from K 4.D.1; the Meridian arch pack from the wide series.

**Challenge.**

K 4.D.1 produced an *impact analysis* of adding LLM personalization. This kata produces the *design itself*. The two artefacts compose: an architect first uses the impact agent to decide whether to do the work, then writes the design pack. This kata is the design pack — five integrated views of one feature, scoped to fit in 30 minutes by treating each view as one page, not one chapter.

**Input.**

The Phase 3 personalization change description from K 4.D.1; the Meridian arch pack from the wide series.
```yaml
kata_id: 4.D.5
consumes_from: 4.D.1
dependency_fallback: artefacts/400-deep/_fallbacks/4.D.1.sample.md
```
> Joined mid-series? The fallback above is the change description plus the impact-agent verdict from K 4.D.1. (Dependency-fallback rule.)

**Goal.**

`phase3-ai-arch/` with six files: `01-component-map.mmd`, `02-request-flow.mmd`, `03-fallback.md`, `04-cost.md`, `05-security.md`, `06-observability.md`. Each file ≤ 1 printed page. Every file references the others where they intersect.

**Superpower moment.** You designed a real AI feature end to end — including what happens when the AI is slow, wrong, or down.

**AI speed/scale moment.** You use DIAL or CodeMie to draft and stress-test each of the six views — component map, request flow, fallback chain, cost model, security, observability — so the design that would take a multi-day workshop fits in 30 minutes, and your effort moves from drawing diagrams to deciding the latency budget, the fallback tiers, and the spend cap.

**Steps.**

1. **`01-component-map.mmd`** — render the 7 canonical AI components mapped to Meridian: API Gateway = Apollo Gateway; Input Guardrail = a new `PersonalizationGuardrail` container; Retrieval = Pinecone vector store with catalogue embeddings; Memory Store = Order Service (last 30 days) — note: no new memory tier, reuse the existing service; Prompt Assembly = a new `PersonalizationPromptBuilder` library inside Checkout Service; LLM = Anthropic Claude Haiku via Anthropic API; Tool Surface = none in Phase 3 (recommendation is a one-shot completion, no tool use); Output Guardrail = a `PersonalizationOutputValidator`; Eval Plane = async, sampling 5% of requests to a daily eval pipeline. Mark the SPOF (Anthropic API).
2. **`02-request-flow.mmd`** — Mermaid sequence diagram. Stages: Checkout request → Apollo Gateway → Checkout Service → (parallel: input guardrail + retrieve embeddings from Pinecone + load order history from Order Service) → Prompt assembly → Claude Haiku → Output guardrail → 4-recommendation grid back to client. Latency budget per stage. Total must fit within the 800ms p95 added latency target. The 5% eval sample is async — annotate that.
3. **`03-fallback.md`** — for each of the 8 LLM failure modes (model down, rate-limited, slow, context overflow, garbage output, refusal, auth failure, billing cap hit), name the detection signal in this design and the user experience. Two tiers: tier 1 = degrade to a non-personalized "most popular in your category" panel (deterministic, sub-50ms); tier 2 = hide the panel entirely (no recommendation). Note: no human-handoff tier — this is a recommendation panel, not a critical path; degrading silently is correct.
4. **`04-cost.md`** — assumptions: 8000 RPS is the EU checkout *peak*; the 5% Germany canary sees ≈ 400 RPS at peak (8000 × 0.05). Checkout does not run at peak all day, so model the canary's daily volume off an explicit average-load assumption — say ≈ 10% of peak, ≈ 40 RPS → 40 × 86,400 ≈ 3.5M requests/day. (State this assumption; do not silently sustain peak — 400 RPS for a full day would be ≈ 34.6M requests, an order of magnitude off.) Avg input ≈ 1200 tokens (cart + history + system prompt), avg output ≈ 200 tokens. Use Haiku pricing (illustrative): $1/MTok input, $5/MTok output → per-request cost ≈ $0.0022 (input 1200 × $1/MTok = $0.0012; output 200 × $5/MTok = $0.0010). Daily Haiku spend ≈ 3.5M × $0.0022 ≈ $7.7K before caching. Identify the cost spikes (Black Friday peak), the caching opportunity (prompt-cache the 800-token system prompt → ≈ 0.1× cost on the cached input tokens, dropping per-request cost to ≈ $0.0015 and the daily bill to ≈ $5.2K), and the routing rule (skip the LLM for low-confidence sessions). Per-tenant quota: not applicable for B2C; per-region budget cap with circuit-cut at 110% of forecast spend.
5. **`05-security.md`** — three OWASP LLM risks ranked for this feature: (1) **LLM02 Sensitive Information Disclosure** — the prompt includes the customer's last 30 days of order history → control: PII-scrub before prompt assembly, GDPR Art. 22 sign-off for automated decisioning (Asha Sundaram); (2) **LLM01 Prompt Injection (indirect)** — product names in the catalogue are user-influenced (third-party seller titles) → control: input-guardrail strips role-switch patterns, output-guardrail enforces schema (4 SKU IDs from a known set); (3) **LLM06 Excessive Agency** — none in Phase 3 (no tool surface), revisit when tools added. Document the network egress control (Checkout Service can only reach `api.anthropic.com` on the LLM path).
6. **`06-observability.md`** — what you watch in production and what pages a human. Name the four signal families and their source in this design: **metrics** (per-stage latency from `02-request-flow.mmd`, cost/request from `04-cost.md`, daily eval score from the 5% Eval Plane, output-guardrail block rate, fallback-tier hit rate); **traces** (one span per Pipe-and-Filter stage — input guard, retrieve, memory load, prompt assembly, Haiku call, output guard — so a slow request shows which stage spent the time); **logs** (every fallback activation with its trip reason, every guardrail block with the pattern matched, every PII-scrub action — these feed the replay store for post-incident analysis); **alerts** (p95 added latency > 800ms budget → page; daily spend > 110% forecast → page + activate routing-to-cheaper; eval score < 0.80 → model-review queue; fallback tier-2 rate > 5% → investigate Anthropic API health). Wire each signal to a consumer: the eval-score metric feeds the quality fitness function; the latency and block-rate metrics feed the circuit-breaker trip conditions (the content-validation trip from §4.7.9); the spend metric feeds the budget controller. No new dashboard tooling — these ride the platform's existing metrics/trace/log stack.
7. Cross-reference pass. Each file links to the others where they intersect: `03-fallback.md` references `02-request-flow.mmd` latency budget for the tier-1 SLA; `04-cost.md` references `03-fallback.md` (rate-limit fallback also reduces cost in spikes); `05-security.md` references `01-component-map.mmd` (guardrail placements); `06-observability.md` references `02-request-flow.mmd` (per-stage traces), `03-fallback.md` (tier-hit-rate alerts), and `04-cost.md` (spend alert feeding the budget controller).

**Human-owned call.** You own the design's load-bearing numbers and trade-offs — the 800ms p95 latency budget split across stages, the two-tier fallback policy (degrade vs hide), the per-region spend cap and its circuit-cut threshold, and the GDPR Art. 22 sign-off owner. The tools draft the views; the architect sets the budgets the views must hold to.

**Tips:**

- Component map collapses retrieval + prompt assembly + LLM into one "AI" node. That hides the SPOF and the optimisation levers. Force the 7 components even when some are trivially small.
- Request flow runs guardrails sequentially. Parallelise input-guardrail with retrieval + memory load — they don't depend on each other. Sequential adds 100–200ms unnecessarily.
- Fallback chain ends in "human handoff." This is a recommendation panel, not a critical path. Silent degradation is the right answer — hiding the panel is correct. Override the instinct to add a handoff.
- Cost analysis without the prompt-cache discount. Anthropic prompt-caching can reduce input-token cost on the cached 800-token system prompt by ≈ 90%. On ~3.5M requests/day, that is real money (≈ $7.7K → ≈ $5.2K/day in the worked numbers above).
- Security section that lists "prompt injection" without naming the *attack vector specific to this feature* (user-influenced catalogue titles via third-party sellers). Generic risk lists are not security analysis.
- A top risk names a control but no human owner → each risk that needs sign-off pairs a control with a named human owner; mark a risk "no owner" only when it is a pure technical control or N/A in this phase (LLM06 here).

**Outcome.**

`phase3-ai-arch/`: an integrated AI-architecture pack the Impact Analysis agent (K 4.D.1), the Governance agent (K 4.D.2), the Handoff agent (K 4.D.3), and the Docs agent (K 4.D.4) can all consume. The four agents from this series plus this design pack form a complete architecture-by-agents workflow on a real Meridian feature.

**Links.**
- Deep Theory §4.7.2 — Agent Runtime Model (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.7.5 — Orchestration Patterns (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.7.7 — Evaluation Architecture (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- Deep Theory §4.7.8 — Cost-Aware Orchestration (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)

---