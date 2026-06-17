---
type: kata-series
series_id: 10.W
module_id: 1000
title: Wide kata series — generate an RFP and assemble a defensible proposal pack
created: 2026-05-28
last_reviewed: 2026-06-17
status: review
persona: non-role-learner
reference_case: learner-project
superpower_moment: You generated an RFP, then built the whole proposal a delivery lead would defend in a bid review — anyone can read it and see what is sold, to whom, at what cost, with what risk, and what maturity the team commits to.
end_to_end_artefact_folder: artefacts/1000-wide/
tool_surface: [1, 7, 9]
mechanic_surface: [markdown, spreadsheet, diagram, critique-deck]
input_surface: [text, table, diagram]
output_surface: [markdown, spreadsheet, diagram]
katas: [10.W.1, 10.W.2, 10.W.3, 10.W.4, 10.W.5, 10.W.6, 10.W.7, 10.W.8]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Generate a Request for Proposal (RFP), then build the full proposal pack a delivery lead would defend in a bid review — a one-page executive summary, an RFP-criteria response matrix, and the solution / staffing / estimate / rollout / AI-native sections behind it, reconciled into one synchronised artefact. **You assemble it from what every prior role produced:** the Opportunity Brief (M100), the spec package (M200), the design/journey pack (M300), the architecture record (M400), the engineering evidence chain (M500), the test report (M600), the data product (M700), the platform cost & risk model (M800), and the security evidence pack (M900). The proposal pack is where all of those upstream artefacts finally meet. (Throughout these katas, an **M-number** like *M200* is shorthand for **Module 200**; the index's §0.4 maps each artefact to its module.)

*Persona:* non-role-learner. Anyone who works near delivery but has never assembled a procurement-grade proposal — consultants, designers, engineers, QAs, architects, data, infra, security, product, BA.

*Superpower moment:* You generated an RFP, then built the whole proposal a delivery lead would defend in a bid review. Anyone — not only a delivery manager — can read the result and see *what* is being sold, *to whom*, *at what cost*, *with what risk*, and *what maturity the team commits to.*

*Reference case:* learner-project. The cleanest run uses **the artefacts you carried forward from Modules 100–900 on one reference case** (or your own real opportunity) — each kata below names which upstream artefact it builds on. If you came to this module without a full carried-forward set, pick **one** of the three RFP scenarios in [Materials](1000-materials-links.md#reference-cases-and-task-menu) (manufacturing / healthcare-insurer / fintech) as the fallback and supply the missing inputs from the scenario. **Stay on one subject across all eight katas** so the proposal pack assembles cleanly — the carry-forward Proposal Pack you hand downstream (§4) is the compound output of these eight katas, and it synchronises in K 10.W.8 only if every kata stayed on one subject.

*Artefact folder:* `artefacts/1000-wide/` — every kata writes here. Each kata after the first declares a `consumes_from:` block; fallback inputs live under [`artefacts/1000-wide/_fallbacks/`](artefacts/1000-wide/_fallbacks/).

> *Hard cap ~15 min each, including reading the inputs.* If a kata runs long, the output is too ambitious — trim it (a 3-row table where a 5-row table would be ideal is allowed, and the steps marked *(Optional…)* are the first to drop) and carry the rest into the next kata or the K 10.W.8 open-items log.

> *Adversarial step uses a fresh session.* Kata K 10.W.3 runs its bid-review critique in a **fresh AI session** — never critique work in the same session that produced it.

> 📎 EPAM anchor: name the **engagement compliance shape** (K 10.W.3) and the **AI-native delivery targets** (K 10.W.7) against the EPAM GenAI policy and the Data Classification Matrix ([Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific)) before any estimate or tooling assumption gets locked in.

> **New to delivery-management vocabulary?** You don't manage delivery — you're here to learn what the role owns. This series uses a handful of commercial terms a QA, engineer, security, data, or BA learner may not have met. One line each; full definitions are linked to the [glossary](../000-glossary.md):
> - **[RFP](../000-glossary.md#rfp-request-for-proposal)** (Request for Proposal) — the buyer's document asking suppliers to bid. You generate one in K 10.W.1, then respond to it across the series.
> - **[Win theme](../000-glossary.md#win-theme)** — a specific reason your bid beats rivals *for this buyer* (a named reference, a pre-built component) — not "strong delivery".
> - **[Deal-breaker](../000-glossary.md#deal-breaker)** — the one unresolved condition that makes the honest call a *no-bid*.
> - **[FTE-months](../000-glossary.md#fte-full-time-equivalent)** (Full-Time Equivalent months) — one full-time person × the months they work; the unit staffing plans and estimates are sized in.
> - **[Ramp-up](../000-glossary.md#ramp-up)** — nobody is at 100% on day one; a staffing plan models the climb.
> - **[Contingency](../000-glossary.md#contingency-reserve)** vs **[margin](../000-glossary.md#margin)** — contingency is the risk reserve; margin is profit. Kept as separate lines.
> - **[Commercial model](../000-glossary.md#commercial-model)** — T&M (Time & Materials) / fixed-price / hybrid: who carries the delivery risk.
> - **[Blended delivery](../000-glossary.md#blended-delivery)** — the on-/near-/off-shore mix that sets the rate a staffing variant is costed against.

---

##### Kata K 10.W.1 — Generate the RFP

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** producing a procurement-grade RFP document you'll then respond to.

**Tools, cost, and access**
- Primary tool: [EPAM DIAL](https://chat.lab.epam.com/)*, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Gemini, Copilot
- If you don't have access: hand-write the seven sections against the [RFP skeleton in Materials](1000-materials-links.md#prompt-library) and transcribe later

**Challenge.** A procurement-grade RFP is the document *you'd want* if you were on the buyer side. Most learner-generated RFPs miss the evaluation criteria — and an RFP without scored criteria can't be won or lost, because the bid review improvises on the day. The discipline is forcing weights that add to 100 and making at least one criterion something other than price.

> 📎 EPAM anchor: weight the evaluation criteria to 100 — at EPAM's qualification (Opportunity Review → Go/No-Go), a bid the team cannot score against clear criteria is a red flag, because it can't show what it would take to win.

**Input.** *Built on (carry-forward):* the **Opportunity Brief from Module 100** — its value hypothesis, target customer, scope, and no-AI baseline are what ground a real RFP rather than an invented one. No prior kata in *this* series feeds it; it is the series root. *Fallback:* your own real opportunity, or one of the three RFP scenarios in [Materials](1000-materials-links.md#reference-cases-and-task-menu) (manufacturing / healthcare-insurer / fintech).

**Goal.** A `00-rfp.md` containing the seven sections of a procurement-grade RFP: buyer, decision they're making, objective, scope (in/out), constraints, evaluation criteria with weights summing to 100, timeline, submission rules.

**Superpower moment.** You hold a buyer's-eye RFP you could respond to without a single clarifying question — the document many bid teams skip.

**Steps.**
1. Open `00-rfp.md`. Add frontmatter: `buyer`, `project`, `date`.
2. Write the seven sections against the [RFP skeleton](1000-materials-links.md#prompt-library). Use the scenario's buyer/constraints/timeline as the load-bearing inputs. A starting prompt to make your own:
   ```
   Draft a procurement-grade RFP for {{BUYER}} on {{DECISION}}.
   Constraints: {{LIST}}. Use this skeleton: buyer & decision;
   objective; scope (in/out); constraints; evaluation criteria with
   weights summing to 100; timeline; submission rules. At least one
   evaluation criterion must NOT be price. Keep each section tight;
   no marketing language.
   ```
3. Force the **evaluation criteria** with weights that sum to **100**. At least one criterion must be *not* price (e.g., AI governance, references, time-to-market).
4. State **submission rules** — format, page limit, contact, channel, anything that would disqualify a response.
5. Save.
6. *(Optional, tabular mechanic.)* Add a one-row table of the **named evaluation criteria with weights**, so a bidder can compute their own pre-bid score before writing a word.

**Tips:**
- Evaluation criteria with no weights → "we'll figure it out at scoring time" loses the day in the review room. Force the weights to sum to 100.
- "Scope" that's a one-line wish ("a customer portal") → name the in-scope features and the explicit out-of-scope items so bidders can't pad.
- Submission rules missing → bidders send 200-page Word docs and you can't compare them. Cap pages and name the format.

**Outcome.** You have a `00-rfp.md` that *you* could respond to without further clarification — the substrate every subsequent kata builds on. Base it on a real opportunity you're pursuing if you have one; the scenario is the fallback.

---

##### Kata K 10.W.2 — Qualify the opportunity

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** writing a one-page qualification memo with fit score, win themes, deal-breakers, and the top three risks.

**Tools, cost, and access**
- Primary tool: [EPAM DIAL](https://chat.lab.epam.com/)*, Claude, or ChatGPT + Markdown editor; a deep-research tool (Perplexity, ChatGPT Deep Research) for the competitive-context step
- Alternatives: Gemini, Copilot
- If you don't have access: write the memo by hand against the [qualification template in Materials](1000-materials-links.md#prompt-library)

**Challenge.** Most qualification memos drift into "we can do it all" — and the deal-breaker never gets named, so the team bids on a deal it will lose money on. The discipline of this kata is forcing at least one deal-breaker or non-fit in writing, before the proposal pack burns hours on a deal that should have been declined.

> 📎 EPAM anchor: the bid / no-bid / bid-with-conditions call is the EPAM Go/No-Go (GNG) qualification gate — an approved GNG is what lets a pursuit progress, and naming at least one deal-breaker in writing is what that review expects before it consumes proposal hours.

**Input.** `00-rfp.md` from K 10.W.1. *Built on (carry-forward):* the **Module 100 Opportunity Brief** again — its ROI hypothesis and risk-gate evaluation are the honest evidence behind a fit score, so the qualification isn't graded on optimism.
```yaml
kata_id: 10.W.2
consumes_from: 10.W.1
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.1.sample.md
```
> If you skipped K 10.W.1, paste this fallback: *A €600M EU industrial-machinery manufacturer is RFPing replacement of a 14-year-old ERP-integration layer plus a customer portal plus a sales-ops AI assistant. Fixed-price preferred, 12-month timeline, GDPR scope. Evaluation: solution fit 35, price 25, team & refs 20, AI governance 10, delivery risk 10.* (Dependency-fallback rule.)

**Goal.** A `01-qualification.md` (one page) with: fit scores 1–5 on four fit dimensions (capability, delivery, commercial, strategic) each with a one-sentence rationale; three win themes; at least one deal-breaker; the top three risks with likelihood × impact; a recommendation (bid / no-bid / bid-with-conditions).

**Superpower moment.** You can say "no-bid" — in writing, with reasons — before the team burns a week on a deal it was always going to lose.

**Steps.**
1. Open `01-qualification.md`. Read the RFP top to bottom. A starting prompt to make your own:
   ```
   Read this RFP: {{PASTE 00-rfp.md}}. Score our fit (1–5) on four
   dimensions: capability, delivery, commercial, strategic. Name 3
   win themes, at least 1 deal-breaker, and the top 3 risks
   (likelihood × impact). End with a one-paragraph bid / no-bid /
   bid-with-conditions recommendation. Be terse; this is a one-page memo.
   ```
2. Score fit (1–5) on four fit dimensions — capability, delivery, commercial, strategic — each with a one-sentence rationale.
3. Name three **win themes** (the things your shop does better than competitors *for this buyer*).
4. Name at least one **deal-breaker** (the thing that would make you no-bid if not resolved).
5. Build a top-three **risk table**: risk · likelihood · impact · mitigation.
6. Write a one-paragraph **recommendation**: bid / no-bid / bid-with-conditions. Save.
7. *(Optional, research mechanic.)* Add a 2-row **competitive-context** table — name two likely competitors and the win theme each will hit. The mechanic is bid-room thinking, not self-assessment.

**Tips:**
- "We can do it all" → force naming at least one deal-breaker or non-fit. There is always one; refusing to name it doesn't make it go away.
- Win themes that are generic ("strong delivery") → name a *specific* asset (a reference customer, a named team, a pre-built component) that the buyer will recognise as differentiating.
- Risks scored without a mitigation → an unmitigated risk is a complaint. Either you have an active mitigation or it's a deal-breaker.

**Outcome.** You have a one-page qualification memo that names the bid stance honestly — and gives the proposal team permission to walk away from a deal that should never have been bid. Qualify a real deal on your desk if you have one; if the answer is "no-bid," that's a successful kata.

---

##### Kata K 10.W.3 — Draft the solution outline (with outsourcing + fresh-session review)

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** drafting a phased solution outline with key assumptions and a deliberately outsourced capability, then reviewing it in a fresh AI session and patching the weakest part.

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT + Markdown editor — and **a second clean session** for the adversarial review
- Alternatives: Gemini, Copilot
- If you don't have access: write the outline, then self-critique against the failure-mode list below — flag for a later AI pass

**Challenge.** Two failure modes converge in this kata. First, **phases without entry/exit criteria** — phase boundaries are where money and scope are at risk; without them the client gets to argue what was "in" each phase. Second, **an outsourced capability with no integration or governance plan** — a hidden risk that surfaces in the bid defence when the buyer asks *"how exactly do you hold N&N accountable?"*

> 📎 EPAM anchor: before the estimate is built on top, name the **compliance shape** the proposal commits to against the EPAM GenAI policy and the Data Classification Matrix ([Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific)) — the five shapes carry different AI-tooling and IP defaults, so the tool allow-list depends on which one you name.

**Input.** `00-rfp.md` and `01-qualification.md`. *Built on (carry-forward):* the **spec package (M200)**, the **design/journey pack (M300)**, the **architecture record (M400)**, and the **engineering evidence chain (M500)** — these already describe the solution scope, the phases, and the capabilities the build needs, so the outline is grounded in what the team actually defined rather than invented at bid time.
```yaml
kata_id: 10.W.3
consumes_from: 10.W.1, 10.W.2
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.2.sample.md
```
> Fallback: use the K 10.W.2 sample scenario above. (Dependency-fallback rule.)

**Goal.** Two files: `02-solution.md` (high-level approach + 3–4 phases with entry/exit/duration + the outsourced-capability plan + key assumptions + client-side dependencies + out-of-scope statement) and `02-review.md` (the three sharpest fresh-session critiques + the patch applied to the weakest part).

**Superpower moment.** You hold a solution outline a sceptical bid-review director couldn't pull apart — and the record of the attack that proved it.

**Steps.**
1. Open `02-solution.md`. Write the high-level approach in one paragraph. A starting prompt to make your own:
   ```
   Given this RFP {{PASTE}} and our qualification memo {{PASTE}},
   draft a solution outline: 1-paragraph approach + 3–4 phases each
   with entry/exit/duration. Add an outsourced capability for {{area X}}
   (named sub-vendor; integration + governance). List key assumptions +
   client-side dependencies. State what is out of scope.
   ```
2. Define **3–4 phases**, each with: entry criteria · exit criteria · duration. Phase boundaries are where money and scope move.
3. Add the **outsourced-capability context**: *"You have no experts in {{area X}}, so you outsource it to N&N."* State integration (how their work plugs into yours) and governance (the gate, the evidence required, the escalation path).
4. List **key assumptions** and **client-side dependencies**. Add a one-line out-of-scope statement. **Name the compliance shape** the proposal commits to (see *Compliance-shape reference* below) so the legal review and tool allow-list land on the right shelf.
5. **Open a fresh AI session.** Paste the outline and prompt the model to attack it:
   ```
   You are a sceptical bid-review director. Attack this solution
   outline {{PASTE}}. Name the 3 sharpest concerns — phase boundaries
   with hidden scope, governance the sub-vendor will exploit,
   assumptions the client will dispute. No praise.
   ```
6. Capture the three critiques in `02-review.md` and **patch the weakest part** in `02-solution.md`.
7. *(Optional, tabular mechanic.)* Render the phases as a 3–4 row table (Phase · Entry · Exit · Duration · Owner role) — the mechanic is contract clarity of the boundary, not narrative.

**Compliance-shape reference.** Five engagement shapes carry different AI-policy and IP (intellectual-property) defaults. The bid team and legal reviewer need to know which one the proposal commits to before estimate or tooling assumptions get locked in. *On the Wide path the goal is to **recognise** which shape a proposal commits to and why it changes the tooling rules — you are not expected to master the legal detail; that sits with the delivery lead and legal review.*

| Shape | What it implies for AI tooling |
| --- | --- |
| Staff-aug | Client tooling rules apply on client infra; EPAM pre-approved tools (DIAL · GitHub Copilot · M365 Copilot) only on EPAM machines |
| Hybrid (managed services on shared infra) | Mix of client + EPAM tooling; egress of client data needs an MSA addendum or a per-engagement DPA |
| Turn-key (EPAM-delivered solution) | EPAM pre-approved tools plus anything cleared by the EPAM Data Classification Matrix; PII / PHI / regulated data triggers a compliance assessment and DPO sign-off |
| RFP-led (greenfield bid) | Proposal commits to a target shape; default is EPAM pre-approved; check client appetite before bid |
| High-security | Self-hosted only (e.g. DIAL self-host); all AI use needs client-side sign-off, a signed DPA, and DPO review |

Acronyms in the table: **MSA** (Master Service Agreement), **DPA** (Data Processing Agreement), **DPO** (Data Protection Officer), **PII** (personally identifiable information), **PHI** (protected health information). Cross-check the EPAM GenAI policy and the Data Classification Matrix ([Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific)) before naming the shape in writing.

**Tips:**
- Phases without entry/exit → name the artefact or signoff that defines each boundary. "When the spec is approved" beats "when we feel ready."
- Outsourced capability with no integration/governance plan → name the sub-vendor explicitly, the gate they ship through, and the named escalation path. A floating dependency is a buried risk.
- Adversarial review run in the same session that produced the outline → it praises its own work; **use a fresh session**.
- Assumptions that are unfalsifiable ("the team will be productive") → either bound it numerically ("≥70% utilisation after sprint 2") or drop it.
- Compliance shape not named → the AI-policy and IP terms differ across the five shapes above. Name which one the proposal commits to so the legal review and the tool allow-list land on the right shelf.

**Outcome.** You have a solution outline a bid-review director couldn't pull apart — phases have boundaries, the outsourced capability has a governance plan, the compliance shape is named, and the weakest part was patched in writing before the proposal team builds the estimate on top of it.

---

##### Kata K 10.W.4 — Build team-staffing variants

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** diagnosing a staffing draft whose variants don't actually differ — and repairing each so it makes a real cost / speed / risk bet (or building the variants from scratch if you're on a real opportunity).

**Tools, cost, and access**
- Primary tool: Google Sheets or Excel (free / included)
- Alternatives: Smartsheet; a Markdown table if no sheet is available
- If you don't have access: build the table on paper with row totals; transcribe later

**Challenge.** The trap is variants that differ only in *headcount* — three flavours of the same plan. A real variant makes a *different bet*: lean optimises for cost, accepts a slower ramp; balanced optimises for predictable delivery, accepts middle cost; fast optimises for time-to-market, accepts higher risk and burn. You start from a provided draft that falls straight into the trap — your job is to spot it and repair each variant so the bet is real, then back-fit the numbers. *(On a real opportunity, build the three variants yourself instead of repairing the draft — the diagnosis checklist below is the same.)*

> 📎 EPAM anchor: cost the variants against EPAM's [blended global-delivery model](../000-glossary.md#blended-delivery) (the on-/near-/off-shore staffing mix) — the on-shore / near-shore / off-shore mix and the standard role-and-grade ladder are what an EPAM staffing plan is costed against, so each variant's cost / speed / risk bet maps to how the engagement would actually be resourced rather than to ad-hoc seniority labels.

**Input.** A provided staffing draft to repair — [`10.W.4.draft.md`](artefacts/1000-wide/_fallbacks/10.W.4.draft.md) — plus `02-solution.md` from K 10.W.3 (the phases you staff against). *Built on (carry-forward):* the **architecture record (M400)**, **engineering evidence chain (M500)**, **data product (M700)**, and **platform artefact (M800)** name the real capabilities the solution needs — which roles, which levels, which specialist skills — so each variant staffs against the actual shape of the work.
```yaml
kata_id: 10.W.4
consumes_from: 10.W.3
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.3.sample.md
```
> Fallback: paste the K 10.W.2 sample scenario and assume four phases of 3 months each. (Dependency-fallback rule.) The draft to repair is [`10.W.4.draft.md`](artefacts/1000-wide/_fallbacks/10.W.4.draft.md).

**Goal.** A corrected `03-staffing.xlsx` with 2–3 variant tabs (*lean / balanced / fast*). Each tab: rows = roles × levels; columns = monthly capacity (months 1..N) and total [FTE-months](../000-glossary.md#fte-full-time-equivalent). Each tab names the cost / speed / risk **bet** it makes in one sentence at the top — and the matrix below it actually reflects that bet.

**Superpower moment.** You can put three honest options on the table — cheap-and-slow, balanced, fast-and-risky — and defend the trade-off, not only the headcount.

**Steps.**
1. Open the provided draft [`10.W.4.draft.md`](artefacts/1000-wide/_fallbacks/10.W.4.draft.md) — the flawed staffing content as a Markdown stand-in for `03-staffing.xlsx` — then build the repaired version into a **new** `03-staffing.xlsx`. **Diagnose first:** read the three variants and mark which ones differ *only* in headcount — where the "bet" line and the role mix don't actually change. A starting prompt:
   ```
   Here are three staffing variants {{PASTE 10.W.4.draft.md}}. Which
   variants differ only in headcount rather than making a different
   cost/speed/risk bet? For each, name the bet it CLAIMS and whether the
   role mix / ramp / on-off-shore split actually supports it.
   ```
2. For each variant, write (or fix) the **bet in one sentence** ("lean optimises for cost; trades a slower ramp and lower client-side coverage") — costed against the [blended-delivery](../000-glossary.md#blended-delivery) mix, not only seniority labels.
3. **Repair the role × month matrix** so it matches the bet: lean shifts work off-shore and ramps slower; fast adds senior on-shore capacity earlier. Include the [ramp-up](../000-glossary.md#ramp-up) profile (nobody is at 100% in month one).
4. Add a total FTE-months row and a one-line timeline impact ("this variant pushes go-live by 4 weeks").
5. At the bottom of the workbook (or a fourth tab) write a one-paragraph **recommendation**: which variant and why.
6. *(Optional, profile mechanic.)* Add a one-row **capacity-curve sparkline** per variant (months across, FTEs by month) so the ramp profile is visible at a glance.

**Tips:**
- Variants that differ only in headcount → each must make a different cost/speed/risk bet. Name the bet in one sentence at the top, then back-fit the role mix and ramp.
- Ramp-up profile that assumes month-1 full productivity → it doesn't happen. Model a ramp curve — a common rule of thumb is ~30 / 60 / 100% across the first three months (full productivity realistically takes 3–6 months), a planning heuristic, not a sourced constant, so adjust it to your team.
- "Recommend one" with no rationale → the recommendation is the artefact that gets to the steering committee. Spend the last 60 seconds writing the paragraph.

**Outcome.** You have a corrected `03-staffing.xlsx` that names three honest bets — and a recommendation a delivery director would defend on the strength of the trade-off, not the headcount.

---

##### Kata K 10.W.5 — Estimate with impacts, risks & assumptions

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** diagnosing a flawed estimate — contingency hidden in margin, an unmitigated risk, an unbounded assumption, a mismatched commercial model — and repairing it into a defensible price (or building the estimate from scratch on a real opportunity).

**Tools, cost, and access**
- Primary tool: Google Sheets or Excel
- Alternatives: any spreadsheet with row totals
- If you don't have access: build the table on paper

**Challenge.** Four failure modes are planted in the draft you start from. **[Contingency](../000-glossary.md#contingency-reserve) hidden inside [margin](../000-glossary.md#margin)** — the risk reserve and the profit are one combined line, which lies about both; whichever gets cut at negotiation, your delivery breaks. **A risk scored with no mitigation** — an unmitigated risk is a complaint, not a plan. **An unbounded assumption** ("the team will be productive") — an assumption that can't be falsified protects nothing. **A [commercial model](../000-glossary.md#commercial-model) that fights the buyer's constraint** — T&M recommended where the RFP says fixed-price. Find all four and repair them.

> 📎 EPAM anchor: contingency held separate from margin, plus an assumption register that bounds liability, is what EPAM's Fix Bid Deal Review validates before a price is approved — it checks that risk is managed within the contingency reserve *and* that margin stays acceptable, as two distinct things. Where the estimate carries an AI-inference line, source the unit cost from the [Module 800](../800-infra-oper/) gateway logs — the canonical [AI costs](../000-glossary.md#ai-costs) reference — not a guess.

**Input.** A provided estimate draft to repair — [`10.W.5.draft.md`](artefacts/1000-wide/_fallbacks/10.W.5.draft.md) — plus `02-solution.md` for the phase structure. *(`03-staffing.xlsx` from K 10.W.4 is the lineage this estimate descends from — an estimate is a staffing plan priced out — but here you repair the draft's structure, not its FTE-months, so you don't reconcile against it; that check happens at assembly in K 10.W.8.)* *Built on (carry-forward):* the **security risk register (M900, `02-risks.xlsx`)** seeds the risk register with already-scored threats; the **QA test report (M600)** flags the quality work the estimate must fund; the **platform cost & risk model (M800)** gives the AI-inference unit cost — so the risks and the AI-costs line are sourced, not guessed.
```yaml
kata_id: 10.W.5
consumes_from: 10.W.4, 10.W.3
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.4.sample.md
```
> Fallback: use 4 phases × 3 roles (engineer, BA, DM) at standard EU rates; assume a 6-week ramp. (Dependency-fallback rule.) The draft to repair is [`10.W.5.draft.md`](artefacts/1000-wide/_fallbacks/10.W.5.draft.md).

**Goal.** A corrected `04-estimate.xlsx` with: effort per role × phase (the draft's bottom-up lines — lineage is the recommended K 10.W.4 variant, not reconciled here); separate lines for delivery impacts (ramp, dependency wait, outsourced-capability coordination); **contingency as a separate line from margin**; a risk register (likelihood × impact + active mitigation, no unmitigated rows); an assumption register (each bounded); a one-line commercial recommendation (T&M / fixed / hybrid) that respects the RFP constraint.

**Superpower moment.** You hand over a price a sceptical buyer can read line by line — the risk reserve, the profit, and the assumptions that bound your liability all named, not buried.

**Steps.**
1. Open the provided draft [`10.W.5.draft.md`](artefacts/1000-wide/_fallbacks/10.W.5.draft.md) — the flawed estimate content as a Markdown stand-in for `04-estimate.xlsx` — then build the repaired version into a **new** `04-estimate.xlsx`. **Diagnose first:** find the four planted defects. A starting prompt:
   ```
   Here is an estimate draft {{PASTE 10.W.5.draft.md}} and the RFP
   constraints {{PASTE from 00-rfp.md}}. Find: (1) where contingency is
   folded into margin; (2) any risk with no active mitigation; (3) any
   assumption that isn't bounded numerically or by a named condition;
   (4) whether the recommended commercial model fights the RFP constraint.
   List each defect and the fix.
   ```
2. **Split contingency from margin** into two separate lines with separate percentages — *Contingency* (the risk reserve) and *Margin* (the profit). Size contingency from the risk register, not a flat number; a 15–20% buffer is a common rule of thumb, not an industry standard.
3. **Repair the risk register**: top 3–5 risks · likelihood (1–5) · impact (1–5) · active mitigation. Every row gets a mitigation, or the risk becomes a deal-breaker and gets escalated.
4. **Bound every assumption**: rewrite each so it's falsifiable numerically or by a named condition ("≥70% utilisation after sprint 2", not "the team will be productive").
5. Confirm **delivery impacts** are separate lines: ramp percentage, dependency wait, outsourced-capability coordination cost (if applicable).
6. **Fix the commercial recommendation** (T&M / fixed / hybrid) so it respects the RFP constraint and the risk profile — and add one-sentence rationale naming who carries the risk in that model.
7. *(Optional, decision-framing mechanic.)* Add a **commercial-model decision matrix** as a 3-row table (T&M / fixed / hybrid · risk-fit · cash-flow-fit · buyer-fit) and circle the recommended row.

**Tips:**
- Contingency conflated with margin → keep them as separate lines with separate percentages. Negotiation cuts one; you need to know which.
- An estimate with no assumption register → an unprotected price. List 3–5 assumptions, each bounded numerically or by a named condition.
- Risks scored without active mitigations → an unmitigated risk is a complaint. Either name the mitigation or treat the risk as a deal-breaker.
- T&M recommended for a fixed-price-required client → read the RFP constraints first; the commercial model is sometimes pre-decided by the buyer.

**Outcome.** You have a corrected `04-estimate.xlsx` that names risks honestly, bounds liability with assumptions, and recommends a commercial model the bid-review director would defend.

---

##### Kata K 10.W.6 — Plan implementation & rollout

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** producing milestones + governance cadence + change-management plan + stakeholder map + comms plan derived from it — the delivery section of the proposal.

**Tools, cost, and access**
- Primary tool: [EPAM DIAL](https://chat.lab.epam.com/)*, Claude, or ChatGPT + Markdown editor; Whimsical (free tier) or Mermaid for the milestone diagram
- Alternatives: Miro, Lucidchart, draw.io
- If you don't have access: write the plan in Markdown; sketch the diagram on paper

**Challenge.** Two related traps meet here. First, treating **change management as "training"** — training is the *small* part; the missing 80% is **resistance handling**, **adoption tracking**, and the **named Champion network**. Second, writing a **comms plan with no stakeholder map underneath** — every audience gets the same cadence because nobody analysed interest, influence, and what would actually move them. A rollout plan that ships either failure is the section a sceptical client will gut on the day of bid defence.

> 📎 EPAM anchor: design the Champion network and name the executive sponsor against the EPAM AI Champion Playbook ([Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific)) — the L3 rollout names *who runs adoption*, not only who attends the ceremonies.

**Input.** `02-solution.md` (phases) and `03-staffing.xlsx` (team). *Built on (carry-forward):* the **QA test report (M600)** and **security evidence pack (M900)** name the quality and risk gates the governance cadence has to enforce; the **platform artefact and runbooks (M800)** describe how the thing actually goes live — so milestones and governance match the real delivery shape, not a generic calendar.
```yaml
kata_id: 10.W.6
consumes_from: 10.W.3, 10.W.4
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.3.sample.md
```
> Fallback: assume a 12-month engagement with four 3-month phases and a 14-person blended team. (Dependency-fallback rule.)

**Goal.** A `05-plan.md` containing: milestones with dates · governance cadence (steering committee, sprint, retro) · change-management plan (resistance handling + adoption tracking + named Champion network — not training alone) · a **stakeholder map** (3–4 rows: interest · influence · key concerns · engagement signal we'll monitor) · a comms plan for **two contrasting audiences** (cadence derived from the map, not from politeness) · a **milestone timeline** rendered from the table (`05-timeline.md`). *For this module, 3–4 stakeholders and two audiences are enough to show the method holds — a real engagement maps 5–7+ stakeholders and every audience; scale it up on your live engagement.*

**Superpower moment.** You hold a rollout plan a buyer reads as a credible way the work will actually run — the rhythm, the resistance, the Champion network — not a calendar of dates.

**Steps.**
1. Open `05-plan.md`. Build the **milestone table**: milestone · date · entry criterion · exit criterion · owner. A starting prompt to make your own:
   ```
   Given the solution {{PASTE 02-solution.md}} and staffing
   {{PASTE 03-staffing}}, draft the implementation & rollout plan.
   Include: milestones (date + entry/exit + owner); governance cadence
   (steering + sprint + retro with attendees + decision rights); CHANGE
   MANAGEMENT (resistance handling + adoption tracking + Champion network
   — not training alone); stakeholder map (3–4 rows: stakeholder ·
   interest · influence H/M/L · key concerns · engagement signal to
   monitor); comms plan for 2 contrasting audiences (what + channel +
   cadence + owner) WITH cadence derived from the stakeholder map.
   ```
2. Define the **governance cadence**: steering committee (monthly), sprint (biweekly), retro (biweekly). Name attendees and decision rights for each, and name the **[executive sponsor](../000-glossary.md#executive-sponsor)** — the executive or client sponsor with written authority to unblock policy, budget, or escalation that's beyond the manager's reach.
3. Build the **change-management plan**:
   - **Resistance handling** — name 2–3 likely resistance scenarios (skeptical engineer, anxious BA, busy stakeholder) and the response pattern for each.
   - **Adoption tracking** — name 2–3 behaviours that signal real adoption (artefact created in version control, prompt re-used by a teammate, retro insight committed) and how each is measured.
   - **Champion network** — who, what role, what protected time percentage.
4. Build the **stakeholder map** (3–4 rows): stakeholder · interest (what they want from this engagement) · influence (H/M/L) · key concerns · engagement signal you'll monitor (a behaviour or metric that tells you the relationship is healthy or drifting). Include at least one client *and* one internal stakeholder. Then **derive the comms plan** from it for **two contrasting audiences** in different map quadrants (e.g. a high-influence client exec vs your own delivery team) — what they get, channel, cadence, owner — and make the two cadences *differ* (the map drives the cadence, not politeness). *(3–4 rows and two audiences is the Wide scope; a real engagement maps 5–7+.)*
5. Render the **milestone table** (step 1) as a **Mermaid timeline** and save it as `05-timeline.md` — a quick view of the dependency chain a stakeholder reads at a glance. (No diagram tool? Sketch it on paper — the artefact is the timeline, not the tool.)

**Tips:**
- Change management that's "training" → it's also resistance handling, adoption tracking, and a Champion network with protected time. If your section is one paragraph, it's too thin.
- Comms plan with no stakeholder map underneath, or one channel for everyone → every audience gets the same cadence because nobody analysed interest and influence. Build the map first; let it drive a differentiated cadence.
- Stakeholder map that lists names but no engagement signal → you can't tell when a relationship is drifting. Name a behaviour or metric per row that tells you the relationship is healthy.
- Governance cadence with no decision rights → meetings without decision rights are status theatre. Name who decides what.
- Executive sponsor not named → the first policy question stalls the team because no one has written unblock authority. Name the sponsor with that authority on day one.

**Outcome.** You have a `05-plan.md` that names how delivery will actually run — the rhythm, the resistance, the Champion network, the stakeholder map, and a comms plan that follows the map — and a buyer can recognise it as a credible plan rather than a calendar.

---

##### Kata K 10.W.7 — Write the AI-native delivery section

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** writing the proposal's AI-native delivery section — target maturity per SDLC phase + how adoption is measured + tooling baseline + risks.

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT + Markdown editor
- Alternatives: Gemini, Copilot
- If you don't have access: write the section against the [AI-native section template in Materials](1000-materials-links.md#prompt-library)

**Challenge.** The dominant failure mode is "we'll use AI" — a phrase that sets no measurable expectation and gives the bid-review director nothing to score. The discipline is producing a section a sceptical reviewer could **grade against in six months**: per phase, a target level, a metric with a denominator, the tools, the risk. The reviewer will ask *"how will you measure this?"* — your section has to already answer.

> 📎 EPAM anchor: set the per-phase maturity targets against the EPAM AI-SDLC Maturity Framework rubric, and confirm each tooling baseline against the EPAM GenAI allow-list ([Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific)) before the section commits to a number.

**Input.** `01-qualification.md` (the win themes), `02-solution.md` (the phases), and the five maturity dimensions from Wide Theory §1.1 (*How the team is graded*). *Built on (carry-forward):* the **engineering evidence chain (M500)**, the **QA eval pack and test report (M600)**, and the **platform telemetry / gateway logs (M800)** are the artefact-level evidence behind any maturity target — they let you set per-phase targets the team can actually hit and metrics with real denominators, not aspirations.
```yaml
kata_id: 10.W.7
consumes_from: 10.W.2, 10.W.3
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.3.sample.md
```
> Fallback: use the standard SDLC phases (intake, plan, build, validate, handoff, learn) and target L2 by month 6. (Dependency-fallback rule.)

**Goal.** A `06-ai-native.md` containing a per-phase table (intake / plan / build / validate / handoff / learn) with: **target L1–L3 maturity** by a named month · **adoption metric** with a defined denominator · **tooling baseline** with allow-list status · **named risk** the proposal acknowledges. Plus a paragraph naming what is *not* automated (human-owned decisions).

**Superpower moment.** You hold an AI-native section a buyer could grade you against in six months — every phase has a target, a measurable metric, a named tool, and a named risk.

**Steps.**
1. Open `06-ai-native.md`. Build the **per-phase table** (6 rows × 5 columns): SDLC phase · target maturity (L1–L3) by month N · adoption metric (with denominator) · tooling baseline · key risk. A starting prompt to make your own:
   ```
   Given this opportunity {{PASTE 01-qualification.md}} and these phases
   {{PASTE 02-solution.md}}, draft the AI-native delivery section. Build
   a per-phase table for intake / plan / build / validate / handoff /
   learn. For each: target L1–L3 maturity by month N; adoption metric
   with a DEFINED DENOMINATOR; tooling baseline (named tools with
   allow-list status); 1 named risk. End with a paragraph on what is
   NOT automated.
   ```
2. For each phase, ensure the **metric has a denominator** ("75% of stories have an AI-assisted draft AC by sprint 6" — not "AI use is high").
3. For each phase, name the **tooling baseline** (DIAL / GitHub Copilot / Office 365 Copilot / Claude / others) with allow-list status confirmed.
4. Write a closing paragraph: **what is NOT automated** — name the human-owned decisions (specs/AC approval, client commitments, performance conversations, contract changes).
5. Save.
6. *(Optional, telemetry mechanic.)* Add a one-sentence **measurement plan** per row: which Module 800 gateway log, which Jira label, which version-control directory is the source of truth for the metric.

**Tips:**
- "We'll use AI" → force per-phase target, metric, tooling, and risk. The section without these is decoration.
- Metric with no denominator → "AI use is high" is unscorable. Define the denominator (stories, PRs, sprints, sessions).
- Tooling baseline without allow-list status → the buyer will ask. Confirm pre-bid.
- No paragraph on human-owned decisions → a section that implies "everything is automated" terrifies clients in regulated industries. Name what stays human.

**Outcome.** You have a `06-ai-native.md` a sceptical reviewer could grade against in six months — and a delivery team can read it as a roadmap, not a marketing claim. Set maturity targets your real team could hit; stretch targets are fine, fantasy targets get the team into a commitment it will fail.

---

##### Kata K 10.W.8 — Assemble the proposal pack

**Time:** ~15 min | **Difficulty:** Advanced
**Audience:** all learners
**Micro-skill:** synchronising every prior artefact into one coherent, internally consistent proposal pack — and writing the 1-page executive summary.

**Tools, cost, and access**
- Primary tool: [EPAM DIAL](https://chat.lab.epam.com/)*, Claude, or ChatGPT + Markdown editor; links to the Sheets artefacts
- Alternatives: any combine-and-edit workflow
- If you don't have access: assemble on paper / a printout; transcribe later

**Challenge.** The point of this kata is **synchronisation**, not stapling. An assembled pack that still contradicts itself (estimate doesn't match chosen staffing variant; plan doesn't match phases; AI-native section names a tool the estimate didn't budget for) tells the reviewer that *no one read it end to end* — and that's the impression that loses bids. The discipline is reading the whole pack as a buyer would and fixing every drift before the executive summary gets written.

> 📎 EPAM anchor: a reconciled pack is what EPAM's proposal review expects before submission — a peer review / formal inspection of the pack exists to catch the estimate-vs-staffing and plan-vs-phases contradictions this kata reconciles.

**Input.** Everything: `00-rfp.md` · `01-qualification.md` · `02-solution.md` + `02-review.md` · `03-staffing.xlsx` · `04-estimate.xlsx` · `05-plan.md` · `06-ai-native.md`. *Built on (carry-forward):* the **Module 100–900 artefacts** themselves — they are the *evidence* column of the RFP response matrix: when a criterion asks "show us your quality approach," you cite the M600 test report; "your security posture," the M900 evidence pack; "your delivery track record," the M500 evidence chain.
```yaml
kata_id: 10.W.8
consumes_from: 10.W.1, 10.W.2, 10.W.3, 10.W.4, 10.W.5, 10.W.6, 10.W.7
dependency_fallback: artefacts/1000-wide/_fallbacks/10.W.7.sample.md
```
> Fallback: if any prior kata was skipped, paste a one-line placeholder ("staffing not produced — assumed balanced variant") and proceed; the reconciliation step still catches the missing piece. (Dependency-fallback rule.)

**Goal.** `07-proposal-pack.md` containing: a one-page executive summary; the RFP response matrix (criterion · weight · how we meet it · evidence); the solution, staffing, estimate, plan, and AI-native section pulled in (with links to the source files for the Sheets); an open-items log naming what is unresolved. **Reconciled** — every contradiction between the prior artefacts is patched, not stapled over.

**Superpower moment.** You hand over one document that reads as a single coherent voice — exec summary, criteria match, and supporting artefacts that no longer contradict each other.

**Steps.**
1. Open `07-proposal-pack.md`. Pull in the **prior artefacts** as sections (link the Sheets; inline the Markdown summaries). A starting prompt to make your own:
   ```
   Read all of these proposal artefacts: {{PASTE 00–06}}. (1) Build an
   RFP response matrix per the evaluation criteria. (2) Find every
   contradiction between them (estimate vs. staffing, plan vs. phases,
   AI-native tools vs. budget) and list them. (3) Write a 1-page
   executive summary: what we propose · why we win (3 themes) ·
   commercial model · top risk + mitigation · team lead + one reference.
   ```
2. Build the **RFP response matrix** — one row per evaluation criterion from the RFP: criterion · weight · how we meet it · evidence (named artefact or section).
3. **Reconcile contradictions.** Read end to end. Does the estimate match the chosen staffing variant? Does the plan match the phases? Does the AI-native section reference tools the estimate budgeted for? Patch every mismatch.
4. Write the **one-page executive summary** at the top: what we're proposing · why we win (3 themes) · the commercial model · the top risk and its mitigation · the team lead and one named reference.
5. Build the **open-items log** at the bottom — anything unresolved going into the bid defence.
6. *(Optional, compose-for-a-busy-reader mechanic.)* Build the **executive summary as a separate Markdown file** (`07-exec-summary.md`) that could be sent standalone — most senior reviewers read only this.

**Tips:**
- An assembled pack that still contradicts itself → the point of this kata is the *synchronisation*, not the stapling. Read end to end and patch every drift.
- RFP response matrix missing → bidders that don't map to the evaluation criteria explicitly *lose to the bidders who do*, even when the underlying solution is better.
- Executive summary that opens with "We are pleased to submit" → the reviewer skips the page. Open with the *win theme*, not the politeness.
- Open-items log missing → every bid has open items. Naming them shows discipline and gives the bid-review director a steering input.

**Outcome.** You have a `07-proposal-pack.md` that reads as one coherent voice — an executive summary at the top, an RFP-criteria match in the middle, the supporting artefacts behind it, and an honest open-items log at the bottom. **This is the carry-forward to [Module 1111](../1111-assembly-line/) subagent 10.**