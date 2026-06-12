---
type: kata-series
series_id: 10.D
module_id: 1000
title: Deep kata series — a 90-day AI-native adoption plan with maturity targets and an evidence framework
created: 2026-06-01
last_reviewed: 2026-06-11
status: review
persona: role-specialist
reference_case: learner-project
superpower_moment: In seven 30-minute katas you build the 90-day adoption plan a delivery lead uses to move a team up the L1–L3 ladder — an evidenced maturity baseline, an operating model with one named owner per AI checkpoint, asset governance with a deprecation kill-switch, enforced quality and risk gates, adoption and outcome telemetry with real denominators, a funded champion network, and target maturity per phase where every target carries a falsifiable evidence statement.
end_to_end_artefact_folder: artefacts/1000-deep/
tool_surface: [1, 7, 13]
mechanic_surface: [markdown, eval-table, diagram, runbook]
input_surface: [text, table, code]
output_surface: [markdown, spreadsheet, diagram]
katas: [10.D.1, 10.D.2, 10.D.3, 10.D.4, 10.D.5, 10.D.6, 10.D.7]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Build a 90-day AI-native adoption plan with maturity targets and an evidence framework — an evidenced L1–L3 baseline, a per-phase operating model, asset governance, enforced quality and risk gates, adoption-and-outcome telemetry, a funded champion network, and target maturity per phase — the artefact a delivery lead uses to move a team up the ladder.

*Persona:* role-specialist. A practising Delivery Manager or Project Manager who owns one or more teams' delivery commitment and is accountable for the adoption of AI-native working practices.

*Superpower moment:* By the end of the Deep series you hold the 90-day adoption plan a delivery lead runs to move a team up the L1–L3 ladder — maturity targets per phase where every target carries a falsifiable evidence statement, so a programme lead can grade the team in 90 days instead of taking your word for it. Each kata is hard-capped at ~30 minutes.

*Reference case:* learner-project — score and plan for your **own** team or engagement. No live team? Use the **ERP-modernisation engagement** (the 14-person blended team on the manufacturing scenario from the Wide series Materials), supplied in [`artefacts/1000-deep/_fallbacks/`](artefacts/1000-deep/_fallbacks/). Stay on one team across all seven katas so the plan assembles cleanly.

*Artefact folder:* `artefacts/1000-deep/` — every kata writes here. Each kata after the first declares a `consumes_from:` block; fallback inputs live under [`artefacts/1000-deep/_fallbacks/`](artefacts/1000-deep/_fallbacks/).

> *Hard cap ~30 min each, including reading the inputs.* Overflow trims (a 4-row table where 6 would be ideal) or carries to the next kata — never raise the cap.
>
> *This series operationalises the Wide proposal's AI-native delivery section.* The Wide path commits a team to target maturity per phase; this series is the specialist who runs the programme that gets there — it deepens the Conditions lever and the maturity-grading model.
>
> 📎 **EPAM anchor (series-level).** Baseline against the **AI-SDLC Maturity Framework** rubric, run the operating model and telemetry against the **Delivery Manager Playbook**, and fund the network against the **AI Champion Playbook** — all in [Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific).

> *A note on what this series is, and isn't.* This is the specialist tier of Module 1000. The Wide path is for everyone and produces the proposal pack that *commits* a team to a maturity future state. This Deep series is for the seat that *runs* the programme behind that commitment — a Delivery Manager or Project Manager accountable for a team's adoption. It does not change the module's downstream edge to the assembly line; the 90-day plan is the specialist deliverable that operationalises the Wide proposal's AI-native section.

---

##### Kata K 10.D.1 — Score the team's AI-SDLC maturity baseline with evidence

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** scoring a team L1–L3 across the six SDLC phases with a concrete evidence statement per phase.

**Tools, cost, and access**
- Primary tool: [EPAM DIAL](https://chat.lab.epam.com/) (or Claude / ChatGPT, free tier) + a Markdown editor — DIAL drafts the rubric fill; you set the score
- Alternatives: the [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) rubric page as a structure reference; a spreadsheet for the table
- If you don't have access: pull the L1–L3 bands from the framework page and score by hand — the judgement is the artefact

**Challenge.** Every downstream target is only as honest as the baseline under it. A baseline scored from memory drifts to a comfortable all-L2, the two phases that actually need work stay hidden, and the first programme-lead review exposes a maturity claim with nothing behind it. The discipline is forcing an evidence statement per score and at least one honest L1 (At Risk).

**Input.** Your team / engagement and its artefacts — the rule-file repo, prompt library, retro outputs, and gateway-log access.
> If you have no live team, use the ERP-modernisation team context: [`artefacts/1000-deep/_fallbacks/team-context.md`](artefacts/1000-deep/_fallbacks/team-context.md) (the 14-person blended team from the Wide series). (Dependency-fallback rule.)

**Goal.** A `00-baseline.md` containing a rubric table: rows = the six SDLC phases (intake / plan / build / validate / handoff / learn); columns = L1–L3 score (L0 for a phase using no AI) · the five-dimension read (AI Capabilities / Reusability / AI Champions / Performance Tracking / Daily Active Usage (DAU)) · a concrete evidence statement (the artefact, repo path, or telemetry line behind the score). It names the **two weakest phases** as the programme's first targets and includes **at least one phase scored L1 (or L0)** with evidence.

**Superpower moment.** Anyone reads your baseline and sees exactly where the team sits on the ladder and *why* — the evidenced starting line a 90-day plan can be graded against.

**Steps.**
1. List the six SDLC phases as rows; pull the five-dimension L1–L3 bands from the AI-SDLC Maturity Framework as the column rubric.
2. For each phase, draft a candidate score with AI as a first-pass reader of your evidence, then *you* set the score against the rubric.
3. For each score, write a one-line evidence statement naming the artefact / repo path / telemetry line — no statement, no score.
4. Force at least one honest L1: find the phase where the evidence is "decisions still live in chat" or "prompts in private history" and score it down.
5. Name the two weakest phases as the first targets. Save.

**Tips: failure modes I've actually seen.**
- Every phase scored L2 → the baseline was never measured; force ≥1 evidenced L1.
- A score with no evidence statement → it's an opinion; name the artefact or delete the score.
- DAU read as licence count → DAU is daily *active* use cross-checked against artefact-creation, not seats sold.
- One number scored for the team → maturity is a profile across five dimensions per phase, not a single grade.

**Outcome.** You can score a team L1–L3 across the six SDLC phases with a concrete evidence statement per score and name the two weakest phases — the evidenced starting line the rest of the plan builds on.

**Links.**
- [AI-SDLC Maturity Framework — the L1–L3 rubric](https://leap.epam.com/sp/ai-maturity-program/framework)
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)

---

##### Kata K 10.D.2 — Design the per-phase operating model

```yaml
kata_id: 10.D.2
consumes_from: 10.D.1
dependency_fallback: artefacts/1000-deep/_fallbacks/00-baseline.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** naming, per SDLC phase, the ritual + cadence + AI checkpoint + single accountable owner, and rendering it as a visual.

**Tools, cost, and access**
- Primary tool: a diagram tool — [Mermaid Live](https://mermaid.live/), [draw.io](https://app.diagrams.net/), or Miro (free tiers) — to render the phase flow; a Markdown editor for the table
- Alternatives: EPAM DIAL to draft the table and generate the Mermaid source; FigJam / Lucidchart
- If you don't have access to a diagram tool: write the Mermaid source as a fenced code block and render it later — the named owners are the artefact

**Challenge.** A maturity gain that isn't wired into how a phase actually runs decays by the next sprint. The operating model is what makes "build is L2" durable: a named ritual, a named AI checkpoint, and one accountable owner per checkpoint. The failure that hollows it out is "the team owns it" — diffuse accountability that means no one runs the checkpoint.

**Input.** `00-baseline.md` (the two weak phases are the priority).
> If you skipped K 10.D.1, use the ERP-team baseline sample (build L2, handoff L1, validate L1): [`artefacts/1000-deep/_fallbacks/00-baseline.md`](artefacts/1000-deep/_fallbacks/00-baseline.md). (Dependency-fallback rule.)

**Goal.** A `01-operating-model.md` with a per-phase table (rows = the six phases; columns = **ritual** · **cadence** · **AI checkpoint** and the gate it passes · **inputs** · **outputs** · **single accountable owner role**) plus a **rendered visual** (Mermaid / draw.io / Miro) showing the phase flow with each owner named. Every checkpoint names exactly one accountable role.

**Superpower moment.** The team can see how every phase runs, where AI participates, and who is accountable when the checkpoint fires — the operating model that keeps a maturity gain from decaying.

**Steps.**
1. For each phase, name the ritual and cadence (intake = triage, weekly; build = sprint, biweekly; learn = retro, biweekly).
2. Name the AI checkpoint per phase — the point an agent / AI step participates — and the gate it must pass.
3. Name the inputs and outputs per phase so the handoff is explicit.
4. Assign **one** accountable owner role per checkpoint (not "the team", not two names).
5. Render the table as a visual in a diagram tool; save the table as `01-operating-model.md` and embed or link the diagram.

**Tips: failure modes I've actually seen.**
- "The team owns it" → name one accountable role per checkpoint, or no one runs it.
- A checkpoint with no gate → name what it must pass (a lint, a review, a threshold), or it's a meeting.
- Two owners on one checkpoint → that's zero owners under pressure; pick one accountable, others consulted.
- Inputs / outputs left implicit → the handoff breaks at the phase boundary; name both.

**Outcome.** You can design a per-phase operating model that names the ritual, cadence, AI checkpoint, and single accountable owner — the spine the rest of the governance hangs off.

**Links.**
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)
- [Mermaid Live — render the phase flow](https://mermaid.live/)

---

##### Kata K 10.D.3 — Write the asset-governance policy

```yaml
kata_id: 10.D.3
consumes_from: 10.D.2
dependency_fallback: artefacts/1000-deep/_fallbacks/01-operating-model.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining ownership + review cadence + a deprecation kill-switch for Skills / prompts / rule files / playbooks.

**Tools, cost, and access**
- Primary tool: a Markdown editor + a Git repo (the version-control location is part of the policy) — free
- Alternatives: EPAM DIAL to draft the policy table and the worked deprecation example; your team's wiki for the human-readable copy
- If you don't have access: draft the four-class table on paper and transcribe — the deprecation rule is the artefact

**Challenge.** Reusable assets are how the Reusability dimension climbs from L2 (a shared folder) to L3 (codified, reviewed). The part every team skips is deprecation — and without a kill-switch, retired prompts and stale rule files compound into noise the next agent cites as current truth, and the dimension stalls at L2 forever.

**Input.** `01-operating-model.md` (the assets each checkpoint depends on).
> If you skipped K 10.D.2, use the ERP-team operating model: [`artefacts/1000-deep/_fallbacks/01-operating-model.md`](artefacts/1000-deep/_fallbacks/01-operating-model.md). (Dependency-fallback rule.)

**Goal.** A `02-asset-governance.md` with a row per asset class ([Skills](../000-glossary.md#skill) · prompts · rule files · playbooks) naming: a named **owner** role, a **review cadence**, a **deprecation policy** with an explicit kill-switch rule (the trigger, who decides, where the tombstone lives), and the version-control location. It includes at least one concrete deprecation example.

**Superpower moment.** The team's reusable assets stop rotting — every Skill, prompt, and rule file has an owner, a review date, and a defined way to die — the Conditions lever made operational.

**Steps.**
1. List the four asset classes as rows; for each, name the version-control location.
2. Assign a named owner role per asset class.
3. Set a review cadence per class (rule files monthly; playbooks quarterly).
4. Write the deprecation policy: the trigger (unused 60 days / superseded / failed review), who decides, where the retired asset's tombstone lives.
5. Add one worked deprecation example (a superseded prompt retired with a pointer to its replacement). Save.

**Tips: failure modes I've actually seen.**
- No deprecation policy → old assets compound into noise; force a kill-switch rule.
- Owner = "the team" → assets with no named owner go stale unreviewed; name a role.
- Assets in a shared drive, not version control → that's L2, not L3; the location must be the repo.
- A review cadence with no trigger to retire → reviewing without retiring only grows the pile.

**Outcome.** You can write an asset-governance policy with ownership, a review cadence, and a deprecation kill-switch for Skills / prompts / rule files / playbooks — the rule that moves Reusability from L2 to L3.

**Links.**
- [AI Champion Playbook](https://leap.epam.com/ai-maturity-program/ai-champion-playbook)
- [AI-SDLC Maturity Framework — Reusability dimension](https://leap.epam.com/sp/ai-maturity-program/framework)

---

##### Kata K 10.D.4 — Define quality and risk gates with enforcement

```yaml
kata_id: 10.D.4
consumes_from: 10.D.2, 10.D.1
dependency_fallback: artefacts/1000-deep/_fallbacks/01-operating-model.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining required checks + eval gates with numeric thresholds + escalation path + IP/data-leakage rules per phase, each naming its enforcement mechanism.

**Tools, cost, and access**
- Primary tool: a Markdown editor + EPAM DIAL to draft the gate table — free
- Alternatives: a spreadsheet for the gate table; the [EPAM GenAI policy](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai) and Data Classification Matrix as the source for the data-leakage block
- If you don't have access: build the gate table by hand against the GenAI policy — the enforcement mechanism per gate is the artefact

**Challenge.** A gate written as "we'll check quality" stops nothing — bad AI work ships because no system actually blocked it. The discipline that makes a gate real is naming its enforcement mechanism (CI, review, or signoff) alongside a numeric threshold. For AI work the gates also carry IP and data-leakage rules — which tool tier handles which data class. The DM/PM does not author the evals; the DM/PM gates the release on them.

**Input.** `01-operating-model.md` (the checkpoints to gate) and `00-baseline.md` (the weak phases that most need gating).
> If you skipped the earlier katas, gate the build and validate phases of the ERP-team sample: [`artefacts/1000-deep/_fallbacks/01-operating-model.md`](artefacts/1000-deep/_fallbacks/01-operating-model.md). (Dependency-fallback rule.)

**Goal.** A `03-gates.md` with a gate table (rows = per-phase gates; columns = **required check** · **numeric threshold** · **enforcement mechanism** (CI / review / signoff) · **escalation path**) plus an **IP / data-leakage rules** block (data class → permitted tool tier, against the EPAM GenAI policy and Data Classification Matrix). Every gate row names an enforcement mechanism.

**Superpower moment.** Every gate in the programme actually stops something — a number to clear and a system that enforces it — so "we gate AI work" is a mechanism, not a slogan.

**Steps.**
1. For each phase (start with the two weak phases), name the required check.
2. Attach a numeric threshold to each (eval pass-rate ≥ X%; lint = 0 errors; coverage ≥ Y%).
3. Name the enforcement mechanism per gate: CI check, human review, or signoff — no mechanism, no gate.
4. Name the escalation path when a gate fails (who decides to override or block).
5. Add the IP / data-leakage block: data class → permitted tool tier, cross-checked against the GenAI policy and Data Classification Matrix. Save.

**Tips: failure modes I've actually seen.**
- A gate as a wishlist ("ensure quality") → every gate names CI, review, or signoff as its mechanism.
- A threshold as an adjective ("high pass rate") → put a number on it.
- No escalation path → a failed gate with no named decider stalls the release; name who calls it.
- Data-leakage rules omitted → an AI gate with no data-class-to-tool-tier rule leaks; add the block.

**Outcome.** You can define quality and risk gates per phase, each naming a numeric threshold and an enforcement mechanism, with an escalation path and IP/data-leakage rules — gates that block, not gates that hope.

**Links.**
- [EPAM GenAI policy and Data Classification Matrix](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai)
- [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework)

---

##### Kata K 10.D.5 — Specify the adoption and outcome telemetry

```yaml
kata_id: 10.D.5
consumes_from: 10.D.2
dependency_fallback: artefacts/1000-deep/_fallbacks/gateway-log-sample.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining per-phase adoption and outcome metrics, each with a denominator, a collection method, a reviewer, and a cadence.

**Tools, cost, and access**
- Primary tool: a spreadsheet (Google Sheets / Excel — the adoption and outcome metric families are separate tabs) + the Module 800 gateway logs (the usage / cost export) — free
- Alternatives: an evaluation/observability tool — [LangSmith](https://www.langchain.com/langsmith), Arize Phoenix, or W&B Weave — to ground the "tool telemetry vs manual" collection-method choice; EPAM DIAL to draft the metric tables
- If you don't have access to gateway logs: use the sample export below and set denominators against it

**Challenge.** Maturity is measured, not asserted — and "adoption is high" with no denominator is the vanity metric that games itself. The discipline is specifying, per phase, an adoption metric (is the team using AI?) and an outcome metric (is it paying off?), each with a defined denominator, a collection method (tool telemetry vs manual), a reviewer, and a cadence.

**Input.** `01-operating-model.md` (the phases to instrument) and the **Module 800 gateway logs / tool-usage export** (the log input for real denominators).
> If you skipped K 10.D.2 or have no gateway access, use the sample usage / cost export: [`artefacts/1000-deep/_fallbacks/gateway-log-sample.md`](artefacts/1000-deep/_fallbacks/gateway-log-sample.md). (Dependency-fallback rule.)

**Goal.** A `04-telemetry.xlsx` with two tabs (adoption and outcome): rows = per-phase metrics; columns = **metric** · **denominator** · **collection method** (tool telemetry / manual) · **reviewer** · **cadence**. Adoption metrics define what the percentage is *of* (sessions / PRs / stories); outcome metrics name a baseline. It includes the AI-cost-per-feature line sourced from the gateway logs.

**Superpower moment.** The programme reads off real numbers, not assertions — every metric has a denominator, a source, a reviewer, and a clock — so the maturity claim is defensible.

**Steps.**
1. For each phase, name one adoption metric (sessions, AI-assisted PRs, stories with AI-drafted ACs).
2. Define the denominator for each — the thing the percentage is computed against — and the collection method (tool telemetry vs manual).
3. For each phase, name one outcome metric (cycle time, defect-escape rate, cost per feature) with a baseline.
4. Add the AI-cost-per-feature line sourced from the Module 800 gateway logs at team / feature / model granularity.
5. Name a reviewer and a cadence per metric. Keep adoption and outcome on separate tabs; save the workbook.

**Tips: failure modes I've actually seen.**
- "Adoption %" with no denominator → define it (sessions / PRs / stories) or it games itself.
- An outcome metric with no baseline → you can't show movement without a before; name the baseline.
- A metric with no reviewer or cadence → an unread metric is a number nobody acts on; assign both.
- AI cost guessed → source it from the gateway logs, not a finance estimate.

**Outcome.** You can specify an adoption- and outcome-telemetry set per phase, each metric with a denominator, a collection method, a reviewer, and a cadence — the evidence that separates real adoption from a licence count.

**Links.**
- [AI Tools Cost Tracking — Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/ai-tools-cost-tracking)
- [AI Adoption Measurement — Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook/adoption-metrics)

---

##### Kata K 10.D.6 — Build the champion network

```yaml
kata_id: 10.D.6
consumes_from: 10.D.1, 10.D.3
dependency_fallback: artefacts/1000-deep/_fallbacks/00-baseline.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** defining champion identification criteria + an enablement plan + a demo-and-collect cadence + recognition, with budgeted protected time.

**Tools, cost, and access**
- Primary tool: a Markdown editor + EPAM DIAL to draft the criteria and the network table — free
- Alternatives: your staffing sheet (the protected-time percentage is a staffing line); a spreadsheet for the network table
- If you don't have access: draft the criteria and the per-role table on paper — the budgeted time percentage is the artefact

**Challenge.** Good practice that lives in one person's head never spreads — the [AI Champion](../000-glossary.md#ai-champion) (the Enthusiast lever from Wide), missing in fact. A champion network spreads it, but only if the time is funded: a champion with no budgeted time dies on the first busy sprint, and the network becomes a decorative list of names.

**Input.** `00-baseline.md` (where the team is weak) and `02-asset-governance.md` (the assets champions collect into).
> If you skipped the earlier katas, use the ERP-team baseline: [`artefacts/1000-deep/_fallbacks/00-baseline.md`](artefacts/1000-deep/_fallbacks/00-baseline.md). (Dependency-fallback rule.)

**Goal.** A `05-champions.md` naming: **identification criteria** (high DAU + builds reusable assets + teaches), the **enablement plan**, a **demo-and-collect cadence** (champions surface assets; the programme collects them into the shared repo per the asset-governance policy), **recognition**, and a **budgeted protected-time percentage** per champion. One champion per core role.

**Superpower moment.** Good practice stops living in one person's head — a funded network with criteria, a demo-and-collect cadence, and recognition spreads it across the team.

**Steps.**
1. Write the identification criteria — what makes someone a champion (not "volunteers").
2. Name one champion per core role on the team.
3. Set the budgeted protected-time percentage per champion — the non-negotiable line.
4. Define the demo-and-collect cadence: champions demo; the programme collects assets into the shared repo.
5. Name the recognition mechanism. Save.

**Tips: failure modes I've actually seen.**
- Champions with no budgeted time → the network dies on the first busy sprint; fund a percentage.
- "Anyone enthusiastic" → set criteria (DAU + builds assets + teaches), or you select for noise.
- No demo-and-collect cadence → champions build assets nobody reuses; route them into the shared repo.
- No recognition → unrewarded extra work stops; name how champions are recognised.

**Outcome.** You can build a champion network with identification criteria, budgeted protected time, and a demo-and-collect cadence — the funded mechanism that spreads good practice past the person who found it.

**Links.**
- [AI Champion Playbook](https://leap.epam.com/ai-maturity-program/ai-champion-playbook)
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)

---

##### Kata K 10.D.7 — Assemble the 90-day adoption plan

```yaml
kata_id: 10.D.7
consumes_from: 10.D.1, 10.D.2, 10.D.3, 10.D.4, 10.D.5, 10.D.6
dependency_fallback: artefacts/1000-deep/_fallbacks/05-champions.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** Delivery Manager / Project Manager specialists
**Micro-skill:** assembling target maturity per phase by day-90 with a falsifiable evidence statement per target, a review cadence, and an exec readout.

**Tools, cost, and access**
- Primary tool: a Markdown editor + EPAM DIAL to assemble and reconcile the plan — free
- Alternatives: a spreadsheet for the per-phase target table; Google Docs for the one-page exec readout
- If you don't have access: assemble the plan by hand from your prior six artefacts — the falsifiable evidence statement per target is the skill

**Challenge.** This is the payload the whole series builds toward — the plan a delivery lead runs and a programme lead grades. An ambitious target with no evidence is a slogan: "build reaches L3" means nothing without the statement that would prove it. The discipline is a falsifiable evidence statement on every target, plus a review cadence and an exec readout the [Executive Sponsor](../000-glossary.md#executive-sponsor) acts on.

**Input.** Everything: `00-baseline.md` · `01-operating-model.md` · `02-asset-governance.md` · `03-gates.md` · `04-telemetry.xlsx` · `05-champions.md`.
> If any prior kata was skipped, paste a one-line placeholder for the missing input and proceed — the evidence-statement check still catches the gap. Fallback for the most recent input: [`artefacts/1000-deep/_fallbacks/05-champions.md`](artefacts/1000-deep/_fallbacks/05-champions.md). (Dependency-fallback rule.)

**Goal.** A `06-90day-plan.md` with: a per-phase table of **target maturity by day-90** · **the falsifiable evidence statement** required for each target · the **owner** · the gate and telemetry that prove it (from D.4/D.5); a **review cadence** (biweekly working reviews + **30/60/90 milestones**); and a one-page **exec readout** for the Executive Sponsor. Every target carries a falsifiable evidence statement.

**Superpower moment.** You hand a delivery lead one plan that moves a team up the ladder on evidence — every target falsifiable, every gain owned, gated, and measured — gradeable in 90 days, not taken on faith.

**Steps.**
1. Pull each phase's current score from `00-baseline.md`; set a day-90 target (a stretch the team can hit, not a fantasy).
2. For each target, write the falsifiable evidence statement that proves it (the artefact + the telemetry threshold from D.5 + the gate from D.4).
3. Name the owner per target (from the operating model).
4. Set the review cadence: biweekly working reviews plus 30/60/90 milestone checkpoints.
5. Write the one-page exec readout — targets, owners, the one biggest risk, the ask of the Executive Sponsor.
6. Reconcile against the prior six artefacts — does every target trace to a gate and a metric? Patch gaps. Save.

**Tips: failure modes I've actually seen.**
- A target with no evidence statement → it's a slogan; every target gets a falsifiable proof.
- Day-90 targets the team can't hit → fantasy targets fail the programme; stretch within real capacity.
- No 30/60/90 milestones → a 90-day plan with one checkpoint at day 90 can't be corrected; add the milestones.
- An exec readout that's the full plan → the sponsor reads one page; trim to targets, risk, and the ask.

**Outcome.** You can assemble a 90-day adoption plan with target maturity per phase, a falsifiable evidence statement per target, a review cadence with 30/60/90 milestones, and an exec readout — the plan a delivery lead runs to move a team up the L1–L3 ladder.

**Links.**
- [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework)
- [Delivery Manager Playbook](https://leap.epam.com/ai-maturity-program/delivery-manager-playbook)
