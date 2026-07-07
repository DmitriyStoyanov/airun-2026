---
type: kata-series
series_id: 3.D
module_id: 300
title: Deep kata series — run the AI Practitioner bridge for one contained AI feature
created: 2026-05-27
last_reviewed: 2026-07-05
status: review
persona: role-specialist
reference_case: A
superpower_moment: "I took one AI feature from feasibility gate to audited concept, agent-ready handoff, token-bound prototype, trust surface, risk register, and feedback loop without crossing the AI-native boundary."
end_to_end_artefact_folder: artefacts/300-deep/
tool_surface: [1, 2, 5, 6, 7, 10, 12]
mechanic_surface: [markdown, spreadsheet, diagram, prototype, eval-table, code-snippet, config-file]
input_surface: [text, table, image, code, diagram]
output_surface: [markdown, spreadsheet, code, diagram, json]
katas: [3.D.1, 3.D.2, 3.D.3, 3.D.4, 3.D.5, 3.D.6, 3.D.7, 3.D.8, 3.D.9]
---

### 3.2 — Deep kata series (role specialists only)

*Specialist outcome:* an **AI Practitioner Bridge Pack** for one Meridian feature: feasibility verdict, evidence-traced synthesis, semantic-risk / governance gate, project prompt rules, audited behavioural concept, conversational happy/sad paths, AI-aware SPEC + AC, prototype evidence path, trust surface + AI risk register, and evaluation / feedback loop.

*Goal:* move one contained AI feature from "should we use AI here?" to an agent-ready, trust-aware, observable feature slice. You keep the feature inside the Practitioner bridge: AI may ship inside the product, but AI-native systems, org-wide MCP infrastructure, systemic trust governance, and regulated policy calls are flagged and escalated.

*Persona:* role-specialist — UX, Visual, Service, Product, and Content designers who own the AI feature surface and handoff.

*Superpower moment:* a stakeholder can see why AI belongs, what the assistant may promise, how an agent can build the surface, where trust can fail, and how the team will improve the feature after launch.

*Reference case:* use your live AI feature if you have one. Otherwise use Case A — Meridian Retail Group — and keep the anchor feature constant: the cross-channel availability / click-and-collect assistant that estimates whether an item is really collectable at a nearby store without over-promising.

*Artefact folder (curriculum repo):* `./modules/300-design/artefacts/300-deep/`. This is your working folder. The `_fallbacks/` subfolder holds short worked samples you can use if you join mid-series or if a prior kata is missing.

*Learner scaffolding:* each kata keeps the house kata form, but carries one small calibration aid inside the allowed fields: a reduced first pass in `Tips:`, a copy-ready prompt or template inside `Steps`, and a pass signal in the artefact description or tips. Use those aids when you are learning the move; keep the artefact itself compact.

> *Series shape note:* this track stays inside the course's nine-kata Deep-series budget by combining research synthesis and governance into K 3.D.2. The trust/HITL work lands in K 3.D.8, where the trust surface, HITL checkpoint, error states, emitted AI-AC, and AI risk register build on the scoped, specified, and prototyped feature.

> *Optional setup:* K 3.D.7 has a full Figma MCP → coding-agent path for teams with approved access to Figma, UUI, Code Connect, Claude Code / Cursor / CodeMie Claude, and the Figma Model Context Protocol (MCP). If that path is not available, run the no-MCP fallback and produce the same handoff evidence without connecting live tooling.

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 3.D.1 — Gate the AI feature and boundary

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** AI feasibility assessment, scope boundary, and AI-native escalation.

**Tools, cost, and access.**
- Primary: DIAL or CodeMie Claude for critique; markdown editor for the gate.
- Optional: spreadsheet for the risk / readiness matrix.
- Cost/data note: use anonymised Meridian data only; do not paste live order IDs, customer records, or proprietary store data into non-approved tools.

**Challenge.** Stakeholders ask for "AI availability" because it sounds useful. Your job is to decide whether AI belongs in this feature, what it may and may not decide, and whether the ask has crossed into AI-native territory.

**Input.** A one-paragraph feature brief — the Meridian fallback brief, or your live feature's brief plus data-source notes and one sentence naming the worst user harm if the AI is wrong.

**Goal.** `01-feasibility-and-scope.md` — a one-page verdict with:
- problem and user value;
- AI-in-process vs AI-in-product decision;
- data freshness / consent / sensitivity check;
- `Go / Conditional / No-go` verdict;
- "we will / we won't" scope line;
- AI-native escalation flag, if needed.

**Superpower moment.** You can stop a vague AI request before it becomes an expensive prototype.

**AI speed/scale moment.** Ask AI to pressure-test the gate for missing constraints, then keep or reject each challenge yourself.

**Steps.**
1. Write the user problem as one outcome sentence, not a feature request.
2. Pressure-test the brief in DIAL or CodeMie Claude, then keep only the challenges that map to the actual feature scope.
   ```text
   You are a critical AI delivery lead reviewing a feature brief before design starts.

   Feature: Meridian, a cross-channel availability / click-and-collect assistant. Customers ask whether an item is in stock nearby, get an availability estimate, and can request a hold. Stock data refreshes every 15-30 minutes. There is no real-time shelf scan and no firm hold.

   Review two gates:
   1. AI-in-process: can the team use AI tools to build this safely?
   2. AI-in-product: can the product carry AI safely?

   For each gate, list missing assumptions, unasked questions, and the worst realistic failure. End with one line naming the scope that would become AI-native and should be escalated.
   ```
3. Fill the two-branch gate: AI as delivery accelerator, AI in the product, or both.
4. Name the data sources, freshness window, user-visible consequence of a false answer, and any privacy / regulatory concern.
5. Write `Go / Conditional / No-go`, then add a one-line reason a product owner can read aloud.
6. Add the boundary: what stays feature-scope, what escalates to AI-native / legal / architecture / DesignOps.
7. Draw a three-step service sketch with four rows: User Actions, Frontstage UI, Backstage Systems, Support Processes. Mark the stock feed as a backstage system; if the model becomes its own actor with an Observe -> Orient -> Decide -> Act loop, move that line into the escalation note. Save.

**Human-owned call.** The final verdict and escalation line are yours. AI may list risks; it does not decide whether the feature should exist.

**Tips:**
- If the full gate feels too large, fill one branch first: `AI-in-product`, freshness window, worst user harm, and verdict.
- Do not let "availability assistant" become "autonomous shopping agent" by implication.
- A `Conditional` verdict must name the condition: data freshness, legal review, confidence threshold, or owner approval.
- If the worst case is consequential for a person, do not bury it in a footnote.
- A calibrated verdict reads like this: `AI-in-product: Conditional — stock data can be 30 minutes stale, so Meridian may say "likely" only with a freshness cue and no firm-hold promise.`

**Outcome.** A feasibility verdict that gates the rest of the series and protects the course pipeline from treating every AI idea as design-ready.

##### Kata K 3.D.2 — Synthesize evidence and pass the governance gate

```yaml
kata_id: 3.D.2
consumes_from: [3.D.1]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** evidence-traced AI synthesis, semantic risk, data readiness, and accountable governance.

**Tools, cost, and access.**
- Primary: DIAL or CodeMie Claude for synthesis; spreadsheet or markdown table for the gate.
- Optional: a second model for contradiction checks.
- Cost/data note: summarise sensitive research before prompting; keep raw interview excerpts inside approved storage.

**Challenge.** AI can compress research into persuasive fiction. You need a synthesis that keeps evidence attached, then a governance gate that names whether the feature is ready to proceed.

**Input.** `01-feasibility-and-scope.md` plus 3-5 research snippets, support tickets, usability notes, or the Meridian fallback evidence.

**Goal.** `02-synthesis-and-governance.md` — a combined synthesis + gate with:
- 3 evidence-traced themes, each linked to a quote, ticket, observation, or data point;
- 2 contradictions or weak signals that still need human review;
- semantic-risk table: user phrase, likely model interpretation, bad outcome if misread, mitigation;
- data-readiness check: source, freshness, consent / sensitivity, missing field;
- content-governance line: forbidden claims, copy owner, and review trigger;
- governance verdict with one accountable owner role.

**Superpower moment.** You can use AI for speed without losing the chain of custody from evidence to decision.

**AI speed/scale moment.** Ask AI for candidate themes, semantic-risk rows, and missing-data questions, then delete anything that cannot point back to evidence.

**Steps.**
1. Paste or summarise only approved evidence.
2. Prompt for themes in a strict "claim → evidence → risk" format.
   ```text
   You are a UX research synthesist. Cluster the approved Meridian evidence into 3 themes.

   Hard rule: no evidence, no theme. For every theme, return:
   - Claim: one plain sentence.
   - Evidence: verbatim quote, observation, ticket, or metric with source ID.
   - Risk: over-trust, freshness confusion, false-hold assumption, or other named risk.

   Do not infer a theme without evidence. If the evidence is weak or contradictory, mark it as weak instead of smoothing it.

   EVIDENCE:
   {{PASTE_APPROVED_SNIPPETS}}
   ```
3. Add two contradiction checks: what evidence argues against the top theme, and what the model might be overfitting.
4. Fill the semantic-risk and data-readiness tables.
5. Add the content-governance line, then write `Proceed / Proceed with condition / Stop` and name the single owner who can clear the condition.

**Human-owned call.** You decide which themes are real, which data is usable, and who owns the gate.

**Tips:**
- If time is tight, produce 2 themes, 1 contradiction, and 1 semantic-risk row; that is enough to feed the next kata.
- "Users want certainty" is not evidence; a quote or observed behaviour is evidence.
- Governance without an owner is decoration.
- Combine this kata tightly: do not run a full discovery synthesis. The target is the smallest synthesis that can safely feed concept work.
- A usable theme has a source trail: `Claim — users read "reserve" as a firm hold; Evidence — ticket T-119 says "I thought it was set aside"; Risk — false-hold assumption.`

**Outcome.** A defensible bridge from research to concept, with risky language, data gaps, and accountability visible before prompting starts.

##### Kata K 3.D.3 — Commit prompt rules and shared context

```yaml
kata_id: 3.D.3
consumes_from: [3.D.1, 3.D.2]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.2.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate | **Audience:** role-specialist
**Micro-skill:** structured prompt discipline and reusable project rules.

**Tools, cost, and access.**
- Primary: DIAL, CodeMie Claude, Claude, or another approved text model.
- Optional: repo or shared drive for the rules file.
- Cost/data note: write reusable prompts with placeholders; do not store private examples inside the reusable rule.

**Challenge.** One good prompt in one chat does not become team capability. You need a structured prompt and a small rules file that any teammate or agent can reuse without guessing the feature context.

**Input.** `01-feasibility-and-scope.md`, `02-synthesis-and-governance.md`, and the Wide handoff files if available.

**Goal.** `03-prompt-rules.md` — a project prompt asset with:
- one structured prompt in Role / Context / Style / Scope / Constraints form;
- a reusable `CONTEXT` block for the Meridian feature;
- 5 project rules, including AI boundary, data handling, tone, trust language, and evidence traceability;
- 3 test cases that prove the prompt handles normal, low-confidence, and refusal situations.

**Superpower moment.** You turn prompting from personal craft into a project asset a teammate can run.

**AI speed/scale moment.** Ask AI to generate the first prompt draft and test cases, then run the prompt against all three cases and record what changed.

**Steps.**
1. Extract the stable feature context from K 3.D.1-2.
2. Write the structured prompt with explicit constraints and out-of-scope items.
   ```text
   Role:        Senior UX writer for a retail availability assistant.
   Context:     Meridian shows estimates from stock data up to 30 minutes old. A hold request is not a firm hold. Users over-trust availability language.
   Style:       Plain, calm, honest. Confidence appears as words, not percentages.
   Scope:       Draft availability status copy for high-confidence, low-confidence, stale-data, and refusal states. Do not draft checkout or returns copy.
   Constraints: Must not present an estimate as a firm hold. Must surface data freshness. Must use the approved tool and design-system context from this project.
   ```
3. Add the 5 reusable project rules.
4. Run three small tests: normal answer, stale data, and unsafe over-promise.
5. Patch the prompt once based on the tests and record the version.

**Human-owned call.** You approve the rules that constrain AI output; AI does not choose the brand posture, risk appetite, or data boundary.

**Tips:**
- If the prompt asset grows past one page, keep only one structured prompt, one reusable context block, and three tests.
- A prompt that only works in the current chat is not reusable.
- "Be transparent" is too vague; write the exact disclosure rule the model must follow.
- Keep the rules short enough for a coding agent or designer to load without trimming.
- A passable rule is concrete: `When stock data is older than 30 minutes, say "stock may be out of date" and offer a manual path.`

**Outcome.** A reusable prompt / rule asset that carries the feature context forward into concepting, handoff, and evaluation.

##### Kata K 3.D.4 — Generate and audit the behavioural concept

```yaml
kata_id: 3.D.4
consumes_from: [3.D.1, 3.D.2, 3.D.3]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.3.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** AI-generated concept work, four-criteria audit, Promptframe planning, and behavioural states.

**Tools, cost, and access.**
- Primary: Figma, Figma Make, v0, Lovable, or a plain sketching tool; DIAL / CodeMie Claude for critique.
- Optional: EPAM's [UUI component & design-token library](https://git.epam.com/epmc-uxd/ai_playground_uui/) for parity checks — pull real component names here rather than inventing UUI-style names.
- Cost/data note: generated UI is a draft, not production evidence; keep IP / provenance notes for any generated copy or imagery.

**Challenge.** AI can produce a polished happy path that hides the behavioural work. You need a concept that includes uncertainty, state coverage, design-system parity, and a written audit.

**Input.** `03-prompt-rules.md` plus the synthesis and gate outputs.

**Goal.** `04-concept-and-audit.md` — a concept pack with:
- one generated or sketched availability-assistant concept;
- Promptframe / per-region prompt notes for key UI blocks;
- behavioural state list: loading, fresh estimate, stale estimate, low confidence, refusal, recovery;
- four-criteria audit: user value, trust clarity, design-system parity, and state coverage;
- keep / change / discard decision.

**Superpower moment.** You make generated UI work like a real product, not only a nice-looking picture.

**AI speed/scale moment.** Generate two concept directions quickly, then spend your time auditing state coverage and parity instead of polishing pixels.

**Steps.**
1. Create or sketch two small concept directions for the assistant. If you use Figma Make or another approved generator, start with this bounded prompt.
   ```text
   Create two compact UI concepts for Meridian's availability assistant.

   The screen must show: item name, nearby store, availability estimate, freshness cue, request-hold action, feedback control, and a manual fallback. Use UUI-style component names where possible. Include low-confidence and stale-data states; do not show a firm hold promise.
   ```
2. Attach per-region prompt notes to the important blocks: estimate, confidence cue, source / freshness, action, feedback. Treat those notes as a Promptframe planning layer, not final copy.
3. List the behavioural states the concept must survive. Use this compact state matrix as the visual check:
   | State | Trigger | UI obligation |
   |---|---|---|
   | Loading | request sent | show progress without certainty |
   | Fresh estimate | confidence clears threshold | show estimate with source / freshness |
   | Stale estimate | data age exceeds threshold | lead with caveat and manual path |
   | Low confidence | confidence below threshold | hedge label and reduce action pressure |
   | Refusal / error | model or feed cannot answer | name the issue and offer a path |
4. Audit each concept against the four criteria.
5. Pick one direction and write the change list before it can feed conversation and handoff work.

**Human-owned call.** You choose the concept direction and decide whether generated output is production-credible.

**Tips:**
- If the full concept pass is too much, generate or sketch one assistant card, then audit only design-system parity and state coverage.
- Do not count colour changes as strategy differences.
- If the concept has no stale-data state, it is not ready.
- If UUI / design-system parity is unknown, mark it as a condition for K 3.D.7.
- A good audit names the decision: `Keep the card layout, change the confidence cue, rebuild the invented ConfidenceChip as a UUI Badge, discard the firm-hold CTA copy.`

**Outcome.** An audited concept direction with behavioural states explicit enough to turn into flow, SPEC, and trust work.

##### Kata K 3.D.5 — Map conversational happy and sad paths

```yaml
kata_id: 3.D.5
consumes_from: [3.D.4]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.4.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** conversational flow, refusal, repair, latency, and escalation.

**Tools, cost, and access.**
- Primary: Mermaid, Miro, FigJam, draw.io, or markdown tables.
- Optional: DIAL / CodeMie Claude for edge-case brainstorming.
- Cost/data note: synthetic conversation examples must not include live customer identity or order history.

**Challenge.** AI features fail in the turns between screens: the user asks something ambiguous, the data is stale, or the model refuses. You need a flow that shows how the assistant recovers before stakeholders see a demo.

**Input.** `04-concept-and-audit.md`, the AI-AC from the Wide path, and any business rules for stock freshness.

**Goal.** `05-conversation-flow.md` — a flow with:
- happy path from product page to availability estimate to next action;
- 3 sad paths: stale data, low confidence, and unsafe over-promise / refusal;
- latency and recovery copy for each path;
- HITL / human escalation point where user consequence is high;
- one emitted AI-AC clause for each sad path.

**Superpower moment.** You can show stakeholders the failure experience before the model exists.

**AI speed/scale moment.** Ask AI for edge cases and refusal copy variants, then keep only the ones grounded in the gate and research.

**Steps.**
1. Draw or table the happy path in 5-7 steps.
2. Draft the sad paths with a bounded prompt, then rewrite the copy yourself against the governance rules.
   ```text
   You are a conversation designer for Meridian. Stock data can be up to 30 minutes old, and a hold request is not a firm hold.

   Draft one user-facing response for each case:
   - low confidence
   - stale data
   - unsafe over-promise
   - model refusal or unreadable feed

   Each response must name the issue in plain language, avoid false certainty, and offer a next step. Do not use a bare confidence number.
   ```
3. Add the three sad paths and the trigger condition for each.
4. Write user-facing copy for the model-slow, stale, low-confidence, and refusal moments.
5. Mark the HITL point and whether it is agent-led, confirm-then-act, or human-only.
6. Emit one testable AI-AC clause per sad path.

**Human-owned call.** You decide what the assistant may promise and where a human must take over.

**Tips:**
- If the flow sprawls, keep 3 intents only: availability, request hold, and freshness.
- A sad path that only says "try again" is not recovery.
- Do not hide latency. If the estimate takes time, design the wait state.
- All-confirm defeats the AI; reserve confirmation for costly or irreversible actions.
- A useful sad-path line is specific: `I cannot confirm this item from the current stock feed. Call Oak Street or ask me to check nearby stores.`

**Outcome.** A conversational flow that feeds SPEC, trust surface, and Quality test design.

##### Kata K 3.D.6 — Write AI-aware AC and agent-ready SPEC

```yaml
kata_id: 3.D.6
consumes_from: [3.D.3, 3.D.4, 3.D.5]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.5.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** AI-aware acceptance criteria, CONTEXT.md / SPEC.md, negative AC, and handoff audit.

**Tools, cost, and access.**
- Primary: markdown editor; DIAL / CodeMie Claude for AC critique.
- Reference: EPAM's [UUI component & design-token library](https://git.epam.com/epmc-uxd/ai_playground_uui/) — how to connect and use the real component names, variants, and design tokens your SPEC must match. Look names up here; do not invent them (a made-up `ConfidenceChip` fails the Definition of SPEC Done).
- Optional: repo-based `CONTEXT.md` / `SPEC.md` templates from the Design Outcome Templates.
- Cost/data note: this handoff may be consumed by a coding agent, so remove hidden assumptions and private data before it leaves design.

**Challenge.** A human-readable handoff is not enough for AI-assisted engineering. You need a SPEC slice with component states, thresholds, tokens, and negative AC a coding agent can follow.

**Input.** `03-prompt-rules.md`, `04-concept-and-audit.md`, `05-conversation-flow.md`, and Wide `06-context.md` / `06-spec.md` if available.

**Goal.** `06-spec-and-ac.md` — an agent-ready slice with:
- short `CONTEXT.md` section: feature, user, environment, constraints, out-of-scope;
- component-level `SPEC.md` section for the assistant card / panel;
- 6 AI-AC clauses: confidence, fallback / refusal, latency, disclosure, feedback, negative AC;
- state model: loading, fresh, stale, low-confidence, refusal, error;
- Definition of SPEC Done self-check.

**Superpower moment.** Engineering receives a build contract, not a design story.

**AI speed/scale moment.** Ask AI to critique the AC for testability and missing thresholds, then rewrite any clause that cannot be marked pass/fail.

**Steps.**
1. Copy only the context a coding agent needs.
2. Write the assistant component spec: props, states, triggers, tokens, and copy slots. Start from these shells and delete any field you cannot fill truthfully. Plain-English terms: **props** = the inputs a component takes (e.g. `status`); **tokens** = named UUI design values (e.g. `color.status.positive`), never a raw hex; **state model** = the named states the component can be in; **negative AC** = what the feature must NOT do.
   ```markdown
   # CONTEXT — Meridian availability assistant
   Feature: {{one sentence}}
   Users: {{who, task, consequence if wrong}}
   Environment: {{Figma/UUI/agent path/channel}}
   Hard constraints: {{freshness, no firm hold, privacy, approved tools}}
   Out of scope: {{what the agent must not build}}
   ```
   ```markdown
   # SPEC — AvailabilityAssistantCard
   ## States
   - {{state}}: {{trigger}} -> {{what renders}}
   ## Tokens
   - {{token name}}: {{where used}}
   ## Props
   - {{prop}}: {{type}} — {{purpose}}
   ## Fallback
   - {{exact UI and copy when the model or data fails}}
   ## Linked AC
   - {{AC id and clause, including negative AC verbatim}}
   ```
3. Write the 6 AI-AC clauses with numbers or observable conditions.
4. Carry negative AC verbatim into the SPEC.
5. Run the Definition of SPEC Done and patch failures.
6. Add one concrete component example: `WHEN confidence < 0.70, THEN render "Likely in stock" with the freshness note and no firm-hold CTA.`

**Human-owned call.** You own the negative AC and the thresholds that change product behaviour.

**Tips:**
- If the full SPEC feels too large, write only the assistant card, 3 AC clauses, and the negative AC.
- "Prominent but not alarming" is not buildable. Name placement, variant, and visual token.
- If a threshold is unknown, mark it as a product / data condition instead of inventing it.
- `AvailabilityAssistantCard` in the shell is only an example name for the whole feature, not a real basic UUI component — compose it from confirmed UUI components (a card / panel container, `Badge`, `Text`) and use their real library names.
- New to the UUI library? Its README (see Materials) covers connecting and browsing it — find your component there, copy the exact token names, and if you cannot confirm a name, write `confirm against UUI` instead of inventing one.
- The negative AC is often the costliest one to skip.
- A buildable SPEC uses props and thresholds; adjectives are notes, not implementation contracts.

**Outcome.** A SPEC / AC slice Engineering and Quality can consume directly.

##### Kata K 3.D.7 — Build the agentic prototype path

```yaml
kata_id: 3.D.7
consumes_from: [3.D.6]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.6.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** design-system parity evidence — mapping every state to a real UUI component and token — with an optional inherited Figma MCP / coding-agent path.

**Tools, cost, and access.**
- Primary path (code-free, the default for this kata): Figma or a static mock for the state-set, plus a markdown parity checklist. No coding required.
- Reference: EPAM's [UUI component & design-token library](https://git.epam.com/epmc-uxd/ai_playground_uui/) — how to connect and use the real component and token names your parity check maps to. Look names up here; do not invent them.
- Advanced path (optional): Figma, UUI, Code Connect, Figma MCP, Claude Code / Cursor / CodeMie Claude, and a sandbox repo. Take it only if you are comfortable reading code or can pair with an engineer.
- Cost/data note: do not connect live client files to unapproved agents. Use a sandbox copy or the code-free path.

**Challenge.** Agentic build work can either keep the design intent, or quietly turn a vague mock into code that only looks finished. Your job is to prove the SPEC is buildable — that every state maps to a real UUI component and token — without pretending to own the engineering pipeline. The default is a code-free parity artefact you produce in Figma. Generating or reading actual code is the optional advanced path; on it, engineers or DesignOps own the wiring while you own clean frame names, component names, token names, and the parity check.

**Input.** `06-spec-and-ac.md` plus the chosen concept from K 3.D.4.

**Goal.** `07-code-prototype/` — a small evidence folder containing:
- `README.md` naming the path you took: code-free parity (default) or the advanced agentic build;
- state evidence for the assistant's fresh, stale, low-confidence, refusal, and error states — a Figma state-set or static screenshots on the code-free path, a clickable / runnable preview on the advanced path;
- parity checklist mapping each state and element to a real UUI component name and token name, plus copy and AI-AC coverage;
- cost / access / tool limitation note;
- advanced path only: one token-bound component or code snippet for the assistant card / panel.

**Superpower moment.** You can prove the handoff is buildable without pretending to own the whole engineering pipeline.

**AI speed/scale moment.** Ask AI to draft the parity checklist from your SPEC — the state -> UUI component -> token rows — then verify each row against the real library.

**Steps.**
1. Lay out the five states — fresh, stale, low-confidence, refusal, error — as a Figma state-set or static mock from the K 3.D.6 SPEC. Keep it to one assistant card or one frame.
2. Build the parity checklist: for each element and state, name the real UUI component and token from the library (Reference above). Where you cannot confirm a name, write `confirm against UUI` instead of inventing one.
3. Check copy and AI-AC coverage against the SPEC — every AI-AC clause has a visible state.
4. Record what maps cleanly, what has no UUI equivalent yet, and what must be escalated to Engineering / DesignOps.
5. Advanced path (optional — only if you read code or can pair with an engineer): run the Figma MCP -> coding-agent path against the SPEC, generate the smallest useful token-bound card, and audit the emitted code for real token binding:
   ```jsx
   // Keep: token-bound
   <Badge fill={tokens.color.status.positive} caption="In stock" />

   // Reject and re-prompt: hardcoded value
   <div style={{ background: "#1f8a3b" }}>In stock</div>
   ```

**Human-owned call.** You decide whether the generated output is credible enough to hand off or only useful as a learning prototype.

**Tips:**
- The code-free parity checklist IS a valid deliverable — you do not need to write or read code to complete this kata.
- Token-bound means named tokens / components, not close-enough colours — on the checklist, name the token, not the hex.
- Do not spend the kata configuring enterprise infrastructure. Flag it and stay on the code-free path.
- If you take the advanced path and MCP setup is not ready after 5 minutes, switch back to the code-free path and record the blocker.
- A credible output shows all five states — fresh, stale, low-confidence, refusal, and error — even if the preview is static.

**Outcome.** A parity evidence pack — code-free or coded — that proves the SPEC can travel into build work.

##### Kata K 3.D.8 — Design the trust surface and risk register

```yaml
kata_id: 3.D.8
consumes_from: [3.D.1, 3.D.2, 3.D.5, 3.D.6, 3.D.7]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.7.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** mental-model audit, trust artefacts, HITL classification, error states, emitted AC, and AI risk register.

**Tools, cost, and access.**
- Primary: Figma / FigJam / Excalidraw or markdown; spreadsheet for the risk register.
- Optional: DIAL / CodeMie Claude for candidate gaps and risk rows.
- Cost/data note: risk rows may name legal / compliance exposure; store the full live register in the approved project location.

**Challenge.** The trust/HITL specialist work still matters, but it should land after the feature has a gate, concept, flow, SPEC, and prototype evidence. In this kata you compress the first-pass trust pack without losing the human judgment calls.

**Input.** K 3.D.1-7 outputs, especially the feasibility gate, conversation flow, SPEC / AC, and prototype evidence.

**Goal.** `08-trust-surface-and-risk-register.md` — a compact trust pack with:
- 5 mental-model gaps, written as user sentences and ranked by disappointment impact;
- trust surface decisions for confidence, source / freshness, refusal, feedback, and disclosure;
- HITL classification for the main assistant actions;
- 4 error states: model-wrong, model-slow, model-refusing, model-gibberish / malformed;
- prototype-state revision notes that say which K 3.D.7 states need follow-up screen or interaction evidence;
- emitted AI-AC clauses for HITL and error states;
- one-page AI risk register with likelihood x impact, mitigation, single owner role, and escalation flag.

**Superpower moment.** You can make the failure and trust surface visible before launch sign-off.

**AI speed/scale moment.** Ask AI for candidate gaps, HITL classifications, and risk rows, then ground each one in evidence, SPEC, or user consequence.

**Steps.**
1. Write 5 mental-model gaps as sentences users might actually say.
2. Use AI to find candidate blind spots, then ground each candidate in evidence or a concrete user consequence.
   ```text
   You are a critical AI trust reviewer. Feature: Meridian, a retail availability assistant with stock data up to 30 minutes old and no firm hold.

   List trust gaps where a confident wrong answer could cause cost: wasted trip, false hold assumption, inaccessible confidence cue, unclear refusal, or lost feedback.

   For each gap, return:
   - user sentence
   - moment in the flow
   - trust artefact that would close it
   - risk owner role

   Do not invent generic risks. Tie every row to the Meridian behaviour above.
   ```
3. Decide the trust treatment for confidence, source / freshness, refusal, feedback, and disclosure.
4. Classify assistant actions as agent-led, confirm-then-act, or human-only.
5. Write the 4 error states and one AI-AC clause for each high-risk state.
6. Mark which K 3.D.7 prototype state, component, or screen already shows each trust decision, and what needs revision if evidence is missing.
7. Fill the risk register and name a single owner role per row. Use this visual check before you stop:
   | Risk | Likelihood | Impact | Owner role | Escalate? |
   |---|---:|---:|---|---|
   | confident wrong "in stock" answer | 4 | 5 | Product Owner | yes |
   | confidence shown by colour only | 3 | 4 | Design Lead | yes |
   | stale-data caveat hidden | 4 | 4 | Product Owner | yes |

**Human-owned call.** You own trust calibration, HITL classification, risk scoring, and escalation. AI does not sign off the trust surface.

**Tips:**
- If the trust pack is too broad, design one confidence cue in two strategy-distinct versions, classify 3 actions, and write 5 risk rows.
- "Users may be confused" is not a mental-model gap.
- Risk owner cannot be "team" or "TBD."
- At 30 minutes, make first-pass artefacts. Production polish belongs after the kata.
- Trust variations must differ by strategy: inline low-prominence freshness text versus a gated confirmation before requesting a hold is a real difference; two colours on the same chip is not.

**Outcome.** The course's trust/HITL/risk core is now positioned inside the full Practitioner bridge.

##### Kata K 3.D.9 — Evaluate and close the feedback loop

```yaml
kata_id: 3.D.9
consumes_from: [3.D.6, 3.D.7, 3.D.8]
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.8.sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced | **Audience:** role-specialist
**Micro-skill:** AI UX evaluation, synthetic personas, adversarial edge-case probes, telemetry, and improvement loop.

**Tools, cost, and access.**
- Primary: DIAL / CodeMie Claude for heuristic and synthetic-persona review; spreadsheet / markdown for the eval table.
- Optional: evaluation / observability tooling if your project already has it.
- Cost/data note: synthetic personas are pre-validation only; do not represent them as user research.

**Challenge.** AI-assisted evaluation can catch failures early, but it can also become a fake validation ritual. You need a launch-facing loop: heuristic checks, synthetic coverage, adversarial edge-case probes, telemetry, feedback UI, and a next-iteration rule.

**Input.** `06-spec-and-ac.md`, `07-code-prototype/`, and `08-trust-surface-and-risk-register.md`.

**Goal.** `09-eval-and-feedback.md` — an evaluation / feedback plan with:
- Nielsen + Amershi heuristic pass for the assistant;
- 3 synthetic-persona probes, each tied to a real segment or behaviour risk;
- 3 adversarial edge-case scenarios (prompt injection, stale data / data poisoning, over-reliance), each routed to the right owner;
- telemetry list: confidence, fallback, latency, feedback, correction / abandonment, cost-per-interaction;
- feedback UI note and improvement-loop rule: what triggers prompt, SPEC, or trust-surface change.

**Superpower moment.** You leave with a feature slice that can learn after launch instead of waiting for complaints.

**AI speed/scale moment.** Use AI to run broad pre-checks quickly, then label every result as "fix now," "watch in telemetry," or "needs real users."

**Steps.**
1. Run a short heuristic pass against Nielsen basics and Amershi human-AI guidelines. Use this table shape so every finding has a severity and fix.
   | Heuristic | Finding | Severity 1-4 | Fix |
   |---|---|---:|---|
   | Amershi: make capability clear | first screen does not say availability is an estimate | 3 | add capability note near the badge |
   | Nielsen: visibility of status | freshness timestamp is hidden | 2 | surface `counted N minutes ago` inline |
2. Define 3 synthetic-persona probes and record what each is allowed to prove.
   ```text
   You are role-playing a synthetic Meridian user.

   Persona: {{name, goal, AI-trust disposition}}.
   Flow: {{paste flow, SPEC slice, or prototype notes}}.

   Walk through the flow step by step. For each step, say what you trust, where you might be misled, and whether you act on a low-confidence estimate as if it were certain.

   End with:
   - findings tagged synthetic-sufficient or needs-real-user
   - over-reliance moments
   - one fix for the highest-severity issue
   ```
3. In a fresh AI session with no prior kata context, draft 3 adversarial user-reality cases — an injection scenario, a stale / poisoned-data scenario, and an over-reliance scenario — each with trigger, expected safe behaviour, and escalation owner. Hand model-level injection validation to the security red-team.
4. List telemetry signals with one threshold or alert trigger each.
5. Write the improvement rule: when feedback changes prompt rules, AC, SPEC, trust surface, or rollout.
6. Sketch the dashboard in three rows: confidence distribution, fallback / refusal rate, and latency p95 plus cost-per-interaction.

**Human-owned call.** You decide which findings block launch, which need real users, and which go into telemetry.

**Tips:**
- If the full loop is too much, run 1 heuristic pass, 1 synthetic persona, 3 adversarial edge-case probes, and 3 telemetry signals.
- Synthetic personas are coverage, not validation.
- If no metric can detect over-reliance, the trust surface is not launch-ready.
- Feedback UI without an owner and review cadence is a suggestion box.
- A useful telemetry row has a threshold: `thumbs-down > 5% for availability estimates in one week -> review prompt rules and freshness copy.`

**Outcome.** A closed-loop evaluation plan that connects Design, Quality, Product, and Operations before the AI feature reaches users.

> **Series total: ~270 min** across nine 30-minute katas. You leave with an **AI Practitioner Bridge Pack**: `01-feasibility-and-scope.md`, `02-synthesis-and-governance.md`, `03-prompt-rules.md`, `04-concept-and-audit.md`, `05-conversation-flow.md`, `06-spec-and-ac.md`, `07-code-prototype/`, `08-trust-surface-and-risk-register.md`, and `09-eval-and-feedback.md`.
