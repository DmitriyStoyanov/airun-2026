---
type: kata-series
series_id: 10.D
module_id: 1000
title: Deep kata series — project command system and 90-day customer-benefit AI adoption plan
created: 2026-06-01
last_reviewed: 2026-07-01
status: review
persona: role-specialist
reference_case: learner-project
superpower_moment: In nine 30-minute katas you build the project command system and the 90-day customer-benefit adoption plan a delivery lead uses to improve client outcomes — project context, stakeholder goals, staffing, a governed second brain and status loop, maturity baseline, operating model, Safe Harbor gates, telemetry, champion enablement, and customer-benefit evidence.
end_to_end_artefact_folder: artefacts/1000-deep/
tool_surface: [1, 7, 13]
mechanic_surface: [markdown, spreadsheet, diagram, runbook, eval-table]
input_surface: [text, table, transcript, code, diagram]
output_surface: [markdown, spreadsheet, diagram, json]
katas: [10.D.1, 10.D.2, 10.D.3, 10.D.4, 10.D.5, 10.D.6, 10.D.7, 10.D.8, 10.D.9]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Build a project command system first, then use it to assemble a 90-day customer-benefit AI adoption plan tied to client outcomes and bootcamp win evidence.

*Persona:* role-specialist. A practising Delivery Manager or Project Manager who owns one or more teams' delivery commitment and is accountable for project results, stakeholder reporting, staffing, and adoption of AI-native working practices.

*Superpower moment:* By the end of the Deep series you hold a project command system and a customer-benefit adoption plan a delivery lead can run: every AI-maturity target traces to a project goal, stakeholder need, delivery metric, Safe Harbor gate, and customer benefit. Each kata is hard-capped at ~30 minutes.

*Reference case:* learner-project — run this against your **own** project, team, or engagement. No live project? Use the **ERP-modernization engagement** (the 14-person blended team on the manufacturing scenario from the Wide series Materials), supplied in `./modules/1000-management/artefacts/1000-deep/_fallbacks/`. Stay on one project/team across all nine katas so the plan assembles cleanly.

*Artefact folder (curriculum repo):* `./modules/1000-management/artefacts/1000-deep/` — you can find output examples there.

> *Hard cap ~30 min each, including reading the inputs.* Overflow trims to the smallest useful artefact — a 4-row stakeholder map, a 2-scenario staffing sheet, or a 5-line status report — or moves to the next kata. The cap does not move.
>
> *This series operationalises the Wide proposal.* The Wide path commits to a proposal pack and an AI-native delivery section. This Deep series turns that commitment into a project command system and then into adoption work that improves delivery outcomes.
>
> 📎 **EPAM anchor (series-level).** Use DIAL or another approved AI assistant for drafting, EPAM knowledge sources and approved Model Context Protocol (MCP) servers where available, the AI-SDLC Maturity Framework for scoring, the Delivery Manager Playbook for reporting and metrics, and the AI Governance at EPAM Advisory pack for Safe Harbor authorization — all in Materials → Internal Knowledge (**1000-MANAGEMENT:Materials**, curriculum repo: `./modules/1000-management/1000-materials-links.md`).
>
> 🔌 **MCP setup — use the access you already have; don't raise a course-only request.** Three katas can use approved MCP servers: people/capability search in K 10.D.3, the second-brain retrieval loop in K 10.D.4, and the status-report draft in K 10.D.8. If you already have EPAM Radar / MCP access from your delivery work, connect it outside kata time; if you don't, run the no-MCP fallback — every kata stays runnable without it, so there's no need to request access solely for the course. The simplest second-brain backing needs **no EPAM licence**: point a filesystem or Git MCP server at your own `./modules/1000-management/artefacts/1000-deep/` folder so the assistant can read the artefacts you are already producing; EPAM Radar stays an optional upgrade for live people/knowledge search.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 10.D.1 — Capture the project context and client results

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** writing a project context brief that names client outcomes, delivery constraints, and bootcamp win evidence.

**Tools, cost, and access:**
- Primary tool: DIAL or Claude / ChatGPT + a Markdown editor — free or approved internal access
- Alternatives: your proposal pack, Jira/Confluence project space, meeting notes, and the RFP scenario fallback
- If you don't have access: use the ERP-modernization fallback context and fill the brief by hand

**Challenge.** AI adoption starts badly when the project result is vague. If the team cannot state what the client needs delivered, which constraints bind it, and what evidence proves success, maturity targets become generic. The first move is a project context brief that every later kata can point back to.

**Input.** Your project proposal, charter, delivery plan, RFP response, or kickoff notes.
> If you have no live project, use the project context section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `00-project-context.md` brief containing: client objective · expected business/result outcomes · scope boundaries · top constraints · delivery milestones · quality/risk gates already known · bootcamp win evidence · first hypothesis for how AI adoption could improve the project.

**Superpower moment.** Anyone can read one page and see what the project is trying to deliver, why it matters to the client, and what adoption must improve.

**AI speed/scale moment.** AI compresses the proposal, notes, and prior artefacts into a first context brief; you spend the saved time correcting the outcome, constraints, and evidence.

**Steps.**
1. Paste or summarize the project source material into an approved AI tool.
2. Ask for a one-page context brief with these fields: client objective · business/result outcomes · scope boundaries · top constraints · delivery milestones · known quality/risk gates · bootcamp win evidence · first AI-adoption hypothesis.
3. Replace generic outcomes with measurable client results: cycle time, go-live readiness, defect escape, cost per feature, stakeholder confidence, or another project-specific signal.
4. Add the bootcamp win evidence: what artefact or metric would prove AI-native delivery worked on this project.
5. Save `00-project-context.md`.

**Human-owned call.** You own the project success definition and the evidence that counts; AI can draft wording, but it cannot decide what the client will grade.

**Tips:**
- Outcome says "improve delivery" → name the measurable result and the baseline you need.
- Constraint list misses commercial, regulatory, staffing, or timeline limits → add the constraint before adoption planning.
- Bootcamp evidence is absent → name the artefact or metric the learner will show.
- AI-use hypothesis is generic → tie it to one project pain point.

**Outcome.** You can write the project context and result brief that anchors every later adoption decision.

**Links.**
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)

---

##### Kata K 10.D.2 — Map stakeholders and their goals

```yaml
kata_id: 10.D.2
consumes_from: 10.D.1
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** mapping stakeholders by goal, influence, concern, evidence need, and escalation trigger.

**Tools, cost, and access:**
- Primary tool: DIAL or Claude / ChatGPT + Markdown table — free or approved internal access
- Alternatives: Miro / FigJam / spreadsheet for a stakeholder matrix
- If you don't have access: draft the table manually from the project context brief and meeting notes

**Challenge.** A delivery plan fails quietly when stakeholder expectations live in meeting memory. The adoption plan must know who needs speed, who needs risk control, who can block the release, and what evidence each stakeholder trusts.

**Input.** `00-project-context.md` plus stakeholder notes, steering deck, RFP buyer list, or meeting transcript.
> If you skipped K 10.D.1, use the stakeholder section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `01-stakeholders.md` map with rows for 5–8 stakeholders and columns for role · goal · influence · concern · decision they own · evidence they trust · reporting cadence · escalation trigger.

**Superpower moment.** Your status report and adoption plan now know which stakeholder needs which evidence, instead of broadcasting the same update to everyone.

**AI speed/scale moment.** AI clusters notes into likely stakeholder goals and concerns; you spend the saved time resolving conflicts and deciding which expectations bind the project.

**Steps.**
1. List the stakeholders named in the project context and source notes.
2. Ask AI to draft a stakeholder matrix with the Goal fields.
3. Mark influence as high / medium / low and name the decision each stakeholder owns.
4. Add one reporting cadence and one escalation trigger per high-influence stakeholder.
5. Save `01-stakeholders.md`.

**Human-owned call.** You own which stakeholder expectation is binding and which conflict needs escalation; AI can infer patterns, but it cannot negotiate commitment.

**Tips:**
- Stakeholder list has names but no goals → the map will not guide delivery; add the goal.
- Influence is the same for everyone → separate decision power from interest.
- Evidence need is vague → name the signal: metric, demo, gate result, risk burndown, or status line.
- Escalation trigger missing → the first conflict will be handled too late.

**Outcome.** You can map stakeholders so delivery reporting and adoption decisions answer the right audience.

**Links.**
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)

---

##### Kata K 10.D.3 — Build staffing and capability scenarios

```yaml
kata_id: 10.D.3
consumes_from: 10.D.1, 10.D.2
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** comparing staffing scenarios by cost / speed / risk, capability gap, and AI-assisted work assumption.

**Tools, cost, and access:**
- Primary tool: Excel / Google Sheets + DIAL or Claude / ChatGPT — free or approved internal access
- Alternatives: staffing sheet from the Wide path; EPAM people-search sources or Radar MCP server if available
- If you don't have access: create a two-scenario Markdown table and mark unknown availability as a risk

**Challenge.** A staffing plan that changes only headcount does not help a manager decide. A real scenario changes the delivery bet: cost, speed, risk, capability coverage, ramp, and what AI-assisted work changes.

**Input.** `00-project-context.md`, `01-stakeholders.md`, the Wide staffing sheet if available, and known team availability.
> If you skipped earlier katas, use the staffing section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `02-staffing-scenario.xlsx` or `02-staffing-scenario.md` with 2–3 variants: roles · level / seniority · ramp · capacity · capability gap · AI-assisted work assumption · cost / speed / risk bet · recommendation.

**Superpower moment.** You can show the sponsor why one staffing option is faster, cheaper, or safer, and where AI changes the capacity plan.

**AI speed/scale moment.** AI drafts candidate staffing variants from scope and constraints; you spend the saved time testing whether the trade-off is real and whether capability gaps are covered.

**Steps.**
1. Start from the project milestones and required capabilities.
2. Draft two or three staffing scenarios: lean, balanced, and fast, or the closest meaningful options for your project.
3. For each scenario, name the capability gap and the AI-assisted work assumption.
4. If approved EPAM people-search or Radar MCP access exists, search for relevant capability signals or adjacent teams; record search terms and validation status.
5. Recommend one scenario and state the risk you accept. Save.

**Human-owned call.** You own the staffing recommendation, trade-off, and people-fit decision; AI and MCP search can surface options, but they cannot commit people or budget.

**Tips:**
- Variants differ only by headcount → each scenario needs a different cost / speed / risk bet.
- Capability gaps hidden in notes → put them in the table.
- AI-assisted work assumption has no owner → name who validates the assumption.
- Radar/MCP result treated as staffed capacity → mark it as candidate evidence until availability is confirmed.

**Outcome.** You can compare staffing scenarios that expose delivery trade-offs instead of hiding them inside a single plan.

**Links.**
- [EPAM AI Tools Catalog](https://telescope.epam.com/ai/search)

---

##### Kata K 10.D.4 — Build the project second brain and status loop

```yaml
kata_id: 10.D.4
consumes_from: 10.D.1, 10.D.2, 10.D.3
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** creating a governed project knowledge map and weekly status-report loop, with MCP-assisted search where available.

**Tools, cost, and access:**
- Primary tool: DIAL or Claude / ChatGPT + Markdown; approved MCP server access if available
- No-licence MCP path: point a filesystem or Git MCP server at your `artefacts/1000-deep/` folder so the assistant can query the artefacts you already produced (`00`–`02`) — this teaches the live second-brain loop with no EPAM licence
- Alternatives: Confluence, SharePoint, Git repo, Jira, Teams transcript export, manual people/knowledge search
- If you don't have MCP access: document the manual source path and the owner who can validate it

**Challenge.** A *second brain* is an **LLM wiki** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#llm-wiki-page`) — a governed Markdown knowledge map an assistant can read and update over **MCP** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`); the Deep Theory section *Project second brain and status loop* is the fuller treatment. The mechanic — ingest sources, query across them, link related notes, regenerate artefacts on command — is the one Module 100 Wide learners first practise in **K 1.W.10 — Compound your discovery pack into a queryable LLM Wiki**; here you apply it to live delivery knowledge instead of a discovery pack, and add governance. It becomes useful only when the project can trust it. A folder of notes becomes stale. A status report written from memory misses risk movement. The PM/DM needs a governed knowledge map and a weekly status loop that can answer: what changed, what is blocked, who needs a decision, and what customer benefit is moving.

**Input.** `00-project-context.md`, `01-stakeholders.md`, `02-staffing-scenario.*`, source locations, meeting notes, risk log, and status history.
> If you skipped earlier katas, use the command-center section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `03-command-center.md` — your project **second brain**, written as an **LLM-wiki page** (YAML frontmatter + named sections; course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#project-second-brain`) — containing: source map · owner and freshness rule per source · privacy/Safe Harbor boundary · MCP retrieval notes if used · weekly status-report skeleton · prompt for generating the first draft from approved sources.

**Superpower moment.** The project can produce a current status report and retrieve trusted context without rebuilding the story from scattered chats.

**AI speed/scale moment.** AI turns scattered notes into a source map and status-report skeleton; you spend the saved time deciding source trust, freshness, and what cannot enter an AI tool.

**Steps.**
1. List the source locations: charter, backlog, risk log, decisions, meeting notes, staffing plan, telemetry, and stakeholder map.
2. Add owner, freshness rule, and privacy/Safe Harbor boundary per source.
3. If an MCP server is connected, run one knowledge retrieval over the project sources — e.g. a filesystem or Git MCP on `artefacts/1000-deep/`: *"summarise open decisions and current risks from these artefacts"* — then record query, result, and validation status.
4. Write the weekly status-report skeleton: delivery health, milestone movement, risks/issues, decisions needed, staffing/capability notes, AI-adoption signal, customer-benefit evidence.
5. Add a short approved-source prompt for drafting the report. Save.

**Human-owned call.** You own source trust, status truth, and sharing boundaries; AI can draft the report, but the manager signs what is current, safe, and action-worthy.

**Tips:**
- Second brain has no owner or freshness rule → it will become stale; add both.
- MCP search output has no validation status → mark it candidate-only.
- Status report has activity but no decision needed → add the ask or remove the line.
- Client-sensitive data source has no boundary → do not feed it to AI until authorization is explicit.

**Outcome.** You can build a project second brain and status loop that make delivery knowledge reusable, current, and safe.

**Links.**
- [EPAM Gen AI policy and Data Classification Matrix](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai)

---

##### Kata K 10.D.5 — Score maturity against project outcomes

```yaml
kata_id: 10.D.5
consumes_from: 10.D.1, 10.D.4
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** scoring AI-SDLC maturity with evidence and linking weak phases to project outcomes.

**Tools, cost, and access:**
- Primary tool: DIAL + the AI-SDLC Maturity Framework rubric + Markdown table — approved internal access
- Alternatives: spreadsheet for the rubric; manual scoring from the framework page
- If you don't have access: use the fallback baseline and score by hand

**Challenge.** A maturity baseline is useful only when it explains which project result is at risk. An all-L2 baseline hides weak phases. A baseline disconnected from client outcomes cannot guide adoption.

**Input.** `00-project-context.md` and `03-command-center.md` (your project second brain — the LLM wiki from K 10.D.4), plus real artefacts, telemetry, and evidence from the team.
> If you skipped earlier katas, use the maturity-baseline section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `04-maturity-baseline.md` table: rows = six SDLC phases; columns = L0–L3 score · evidence statement · weak/strong signal · project outcome affected · first adoption hypothesis. It names the two weakest phases and includes at least one L0 or L1 unless evidence proves otherwise.

**Superpower moment.** The baseline shows not only where the team sits, but which project result each weak phase threatens.

**AI speed/scale moment.** AI drafts the rubric fill from project evidence; you spend the saved time challenging weak evidence and tying scores to outcomes.

**Steps.**
1. List intake, plan, build, validate, handoff, and learn as rows.
2. Score each phase L0–L3 against the AI-SDLC Maturity Framework.
3. Add one evidence statement per score: artefact, repo path, telemetry line, or observed behaviour.
4. Link each weak phase to a project result from `00-project-context.md`.
5. Name the two weakest phases and one adoption hypothesis for each. Save.

**Human-owned call.** You own the final maturity score and the outcome link; AI can summarize evidence, but it cannot sign the baseline.

**Tips:**
- Every phase scored L2 → force one evidenced low score or explain the evidence.
- Score has no evidence statement → delete or downgrade the score.
- Outcome link says "delivery" → name the concrete result.
- Adoption hypothesis does not address the weak phase → rewrite it.

**Outcome.** You can score maturity as a delivery diagnosis, not a generic AI-readiness exercise.

**Links.**
- [AI-SDLC Maturity Framework — the L1–L3 rubric](https://leap.epam.com/sp/ai-maturity-program/framework)

---

##### Kata K 10.D.6 — Design outcome-tied AI checkpoints

```yaml
kata_id: 10.D.6
consumes_from: 10.D.4, 10.D.5
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** designing the per-phase operating model with AI checkpoints, owners, rollout stage, and exit gate.

**Tools, cost, and access:**
- Primary tool: DIAL + Mermaid Live / draw.io / Miro + Markdown — free or approved internal access
- Alternatives: spreadsheet operating model; FigJam / Lucidchart
- If you don't have access to a diagram tool: save the Mermaid source as a fenced code block

**Challenge.** A maturity gain that is not wired into project rituals decays by the next sprint. The operating model makes adoption visible: where AI participates, who owns the checkpoint, what gate it passes, and which project result it improves.

**Input.** `03-command-center.md` and `04-maturity-baseline.md`.
> If you skipped earlier katas, use the operating-model section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `05-operating-model.md` with a per-phase table: ritual · cadence · AI checkpoint · inputs · outputs · single accountable owner · rollout stage · exit gate · project outcome improved, plus a rendered or source-form diagram.

**Superpower moment.** The team can see where AI participates in delivery, who owns it, and why that checkpoint exists.

**AI speed/scale moment.** AI drafts the phase grid and Mermaid source; you spend the saved time checking ownership, exit gates, and outcome fit.

**Steps.**
1. For each phase, name the existing ritual and cadence.
2. Add the AI checkpoint and the gate it must pass.
3. Name inputs, outputs, and one accountable owner.
4. Add rollout stage (pilot / expand / standardize) and exit gate.
5. Link the checkpoint to a project outcome from the baseline. Save the table and diagram.

**Human-owned call.** You own accountability assignment and readiness to move from pilot to expand or standardize.

**Tips:**
- Owner says "team" → name one accountable role.
- Checkpoint has no outcome link → it is adoption theatre; tie it to a project result.
- Exit gate is subjective → put a number, artefact, or signoff on it.
- Inputs/outputs missing → the handoff will fail at the phase boundary.

**Outcome.** You can design an AI operating model where every checkpoint has an owner, gate, rollout stage, and project reason.

**Links.**
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)

---

##### Kata K 10.D.7 — Define Safe Harbor quality and risk gates

```yaml
kata_id: 10.D.7
consumes_from: 10.D.5, 10.D.6
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining required checks, thresholds, enforcement, escalation, and AI-use authorization per phase.

**Tools, cost, and access:**
- Primary tool: Markdown editor + DIAL to draft the gate table — free or approved internal access
- Alternatives: spreadsheet gate table; AI Governance at EPAM Advisory pack; EPAM GenAI policy and Data Classification Matrix
- If you don't have access: build the gate table by hand against the Safe Harbor summary in Materials

**Challenge.** A gate written as "check quality" stops nothing. For AI work, a gate must also answer whether the tool, data class, client authorization, and Legal trigger are clear before the work proceeds.

**Input.** `04-maturity-baseline.md` and `05-operating-model.md`.
> If you skipped earlier katas, use the gates section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** A `06-gates.md` table with rows for the highest-risk phase gates and columns for required check · numeric threshold · enforcement mechanism · escalation path · AI-use authorization row · customer-risk prevented, plus a Safe Harbor block.

**Superpower moment.** The adoption plan has gates that stop unsafe or low-quality AI work before it reaches the client.

**AI speed/scale moment.** AI drafts likely gate rows and data-class mappings; you spend the saved time checking policy fit, contract authorization, and escalation.

**Steps.**
1. Pick the highest-risk phases from the baseline.
2. Name the required check and numeric threshold per gate.
3. Name enforcement mechanism: CI, review, or signoff.
4. Name escalation path and customer risk prevented.
5. Add the authorization row: approved tool, data class, permitted tier, client authorization source, Legal trigger.
6. Add Safe Harbor handling for Public/Internal, Confidential, Strictly Confidential, PII, credentials/secrets, and source code. Save.

**Human-owned call.** You own the gate threshold, override/escalation decision, and authorization signoff; AI cannot decide contract scope or Legal sufficiency.

**Tips:**
- Threshold says "high" → replace with a number.
- Gate has no enforcement mechanism → it cannot block anything.
- Authorization row omitted → the gate can pass quality while failing policy.
- Customer risk prevented is blank → the gate is not tied to delivery value.

**Outcome.** You can define delivery gates that protect quality, policy, and customer outcomes.

**Links.**
- [EPAM GenAI policy and Data Classification Matrix](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai)

---

##### Kata K 10.D.8 — Specify telemetry and the status report

```yaml
kata_id: 10.D.8
consumes_from: 10.D.1, 10.D.2, 10.D.4, 10.D.6, 10.D.7
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining adoption and outcome telemetry that feeds a weekly status report and customer-benefit narrative.

**Tools, cost, and access:**
- Primary tool: Excel / Google Sheets + DIAL + Jira/Confluence or gateway logs — free or approved internal access
- Alternatives: Power BI / Looker / Tableau; manual status table for small teams
- If you don't have telemetry access: use the fallback sample and mark each missing source as an action

**Challenge.** Adoption metrics are weak unless they change what the manager reports and does. The status report needs both families: adoption signals that show the team is using AI, and outcome signals that show whether the client benefits.

**Input.** `00-project-context.md`, `01-stakeholders.md`, `03-command-center.md` (the project second brain), `05-operating-model.md`, and `06-gates.md`.
> If you skipped earlier katas, use the telemetry-status section of `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`; if you have no gateway access, use `./modules/1000-management/artefacts/1000-deep/_fallbacks/gateway-log-sample.md`. (Dependency-fallback rule.)

**Goal.** A `07-telemetry-status.md` or workbook containing adoption metrics, outcome metrics, denominator/source/reviewer/cadence per metric, and a one-page weekly status report skeleton for the top stakeholders.

**Superpower moment.** Your status report stops being a narrative recap and becomes a decision surface tied to adoption and customer benefit.

**AI speed/scale moment.** AI proposes metric candidates and drafts the status skeleton; you spend the saved time rejecting vanity metrics and choosing stakeholder-ready evidence.

**Steps.**
1. Pick 2–3 adoption metrics and define denominator, source, reviewer, and cadence.
2. Pick 2–3 outcome metrics from the project context and define baseline, source, reviewer, and cadence.
3. Add AI cost per feature or equivalent cost denominator if gateway logs exist.
4. Map each metric to the stakeholder who needs it.
5. Draft the weekly status skeleton: health, movement, risks, decisions needed, AI adoption signal, customer benefit, next action. If you connected the second-brain MCP in K 10.D.4, draft this by querying the wiki via MCP instead of re-reading the sources by hand (fallback: draft manually from `03-command-center.md`). Save.

**Human-owned call.** You own which metric is decision-grade and what status the sponsor sees; AI can draft candidates, but the manager signs the report.

**Tips:**
- Adoption percentage has no denominator → define what the percentage is computed against.
- Outcome metric has no baseline → you cannot show movement.
- Status report has no decision needed → add the ask or remove the section.
- Metric has no stakeholder → it may be telemetry clutter.

**Outcome.** You can specify telemetry that feeds reporting and proves whether adoption changes customer outcomes.

**Links.**
- [AI Tools Cost Tracking — Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/ai-tools-cost-tracking)
- [AI Adoption Measurement — Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/adoption-metrics)

---

##### Kata K 10.D.9 — Assemble the 90-day customer-benefit adoption plan

```yaml
kata_id: 10.D.9
consumes_from: 10.D.1, 10.D.2, 10.D.3, 10.D.4, 10.D.5, 10.D.6, 10.D.7, 10.D.8
dependency_fallback: artefacts/1000-deep/_fallbacks/fallback-chain-pack.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** assembling a 90-day customer-benefit adoption plan with champion enablement, evidence, status cadence, and bootcamp win criteria.

**Tools, cost, and access:**
- Primary tool: Markdown editor + DIAL to reconcile the artefact chain — free or approved internal access
- Alternatives: spreadsheet for the target table; Google Docs for the exec readout
- If you don't have access: assemble the plan by hand from the fallback chain pack

**Challenge.** The final plan must not say "raise maturity" and stop there. It must say what the customer gets, who owns the change, how the sponsor sees progress, and what evidence proves the bootcamp win.

**Input.** Everything: `00-project-context.md` · `01-stakeholders.md` · `02-staffing-scenario.*` · `03-command-center.md` · `04-maturity-baseline.md` · `05-operating-model.md` · `06-gates.md` · `07-telemetry-status.md`.
> If any prior kata was skipped, use the complete fallback chain pack: `./modules/1000-management/artefacts/1000-deep/_fallbacks/fallback-chain-pack.md`. (Dependency-fallback rule.)

**Goal.** An `08-90day-benefits-plan.md` with: target maturity by phase · customer benefit per target · falsifiable evidence statement · owner · gate/telemetry proof · Champion or enablement support · status-report audience · 30/60/90 cadence · bootcamp win evidence · sponsor ask.

**Superpower moment.** You can hand a sponsor one plan that connects AI adoption to project outcomes, customer benefit, and evidence the bootcamp can grade.

**AI speed/scale moment.** AI assembles and cross-checks the eight prior artefacts into one plan; you spend the saved time rejecting fantasy targets and deciding the sponsor ask.

**Steps.**
1. Pull the two weakest phases and adoption hypotheses from `04-maturity-baseline.md`.
2. For each target, write the customer benefit and falsifiable evidence statement.
3. Name the owner, gate, telemetry, and status-report audience.
4. Add Champion/enablement support and protected-time needs where the target requires behaviour change.
5. Set 30/60/90 review milestones and the sponsor ask.
6. Add the bootcamp win evidence: artefact, metric, or demo that proves the learning outcome.
7. Reconcile the plan against the project context and stakeholder map. Save.

**Human-owned call.** You own the day-90 commitment, customer-benefit claim, protected-time ask, and sponsor escalation; AI can reconcile the plan, but the delivery commitment is yours.

**Tips:**
- Target says "L3" but no customer benefit → add the benefit or drop the target.
- Evidence statement cannot be disproved → make it falsifiable with an artefact or metric.
- Champion support missing → the behaviour change has no owner.
- Sponsor ask is absent → the plan cannot clear funding or policy blockers.
- Bootcamp evidence is vague → name what will be shown.

**Outcome.** You can assemble a 90-day AI adoption plan that proves what the customer receives from the adoption work.

**Links.**
- [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework)
- [AI Champion Playbook](https://leap.epam.com/ai-maturity-program/ai-champion-playbook)
