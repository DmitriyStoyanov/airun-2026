---
type: kata-series
series_id: 9.W
module_id: 900
title: Wide kata series — threat-model one solution end-to-end
created: 2026-05-29
last_reviewed: 2026-07-12
status: review
persona: non-role-learner
reference_case: A
superpower_moment: You took one solution, mapped how it can be attacked, ranked the risks, fixed the worst one, and produced the one-page evidence pack an auditor reads before deciding whether to issue a finding.
end_to_end_artefact_folder: artefacts/900-wide/
tool_surface: [1, 5, 7]
mechanic_surface: [eval-table, markdown, spreadsheet, code-snippet]
input_surface: [text, diagram, table]
output_surface: [markdown, spreadsheet, code]
katas: [9.W.1, 9.W.2, 9.W.3, 9.W.4, 9.W.5]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Produce a complete threat-model-to-evidence chain for one solution — an asset-and-surface map, an OWASP LLM Top 10 threat list, a scored risk register, a three-class mitigation design, and a one-page evidence pack. The chain works on any solution your team builds.

*Persona:* non-role-learner. Anyone on a delivery team — engineer, PM, architect, QA, data, infra — covering the security role with AI because no dedicated specialist is in the room.

*Superpower moment:* You took one solution, mapped how it can be attacked, ranked the risks, fixed the worst one, and produced the one-page evidence pack an auditor reads before deciding whether to issue a finding.

*Reference case:* **Meridian Retail Group — Reference Cases — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer`) is the worked default.** Kepler Insurance — **Reference Cases** — Case B (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-b--cloud-to-cloud-migration-of-50-legacy-applications`), any of the generic solution archetypes in the Wide menu (**900-SECURITY:Materials**, curriculum repo: `./modules/900-security/900-materials-links.md`), or your live project (NDA permitting) are equally valid alternates. **Pick one and keep it for all five katas** — the artefacts chain.

- **Meridian Retail Group** focus: the checkout and order-processing service that handles customer accounts, payments, and live inventory across the web storefront and 12 mobile apps.
- **Kepler Insurance** focus: the claims-intake web service that receives, validates, and routes policyholder claim submissions to the processing queue.

If you use your own project, describe the solution in one paragraph before K 9.W.1. Holistic security assessment of a real solution your team owns is the most useful outcome here — the reference cases and the generic menu are fallbacks so nobody stalls on choosing a system.

*Artefact folder (curriculum repo):* `./modules/900-security/artefacts/900-wide/` — you can find output examples there.

The threat model, scored risk register, and evidence pack this chain produces are the security deliverables a delivery team owns and tracks before a solution enters production; the OWASP LLM Top 10 and risk-rating references behind the threat work are linked in the module Materials (**900-SECURITY:Materials**, curriculum repo: `./modules/900-security/900-materials-links.md`).

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 9.W.1 — Map the system's surface

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Inventorying a feature's assets by sensitivity and tagging its AI-specific attack surface

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT (free tier) + Markdown
- Alternatives: EPAM DIAL gateway
- If you don't have access: list the assets in any Markdown editor

**Challenge.** You cannot secure a feature you cannot see. Your architect produces the data-flow diagram that shows how data moves and where trust changes hands — you read it rather than draw it. What you add is the security view it does not carry: what the feature holds that an attacker would want, and where a model widens the attack surface beyond a classical system.

**Input.** Your chosen solution (Meridian Retail Group, Kepler Insurance, a generic archetype, or your own project), its one-paragraph description, and its data-flow diagram (the architect's, the menu's reference DFD, or a 2-minute sketch to orient — the sketch is not the deliverable).

**Goal.** Produce `00-assets.md` — an asset inventory of ≥5 assets each ranked LOW / MEDIUM / HIGH with a one-sentence rationale, plus an **AI-surface tag**: which of the three AI-specific properties the feature has (natural-language input, retrieved content as instructions, agent actions), or "classical only — no model in the path."

**Superpower moment.** You can hand anyone a one-page list of what your feature holds and where a model widens its attack surface.

**Steps.**
1. Read the data-flow diagram for your solution (or sketch a rough one to orient — it is not graded). Note where data crosses from untrusted to trusted.
2. In `00-assets.md`, list everything the feature holds or touches — customer records, credentials, payment data, config, logs. Rank each LOW / MEDIUM / HIGH with a one-sentence rationale.
3. Tag the AI surface: for each of the three properties (natural-language input, retrieved content becomes instructions, agent takes irreversible actions), write one line — present or not, and where. If none apply, write "classical only."
4. Name the single highest-value asset; the threat list in K 9.W.2 starts there.

**Tips:**
- Asset categories instead of names ("user data, configuration, logs") → name the actual data: "customer payment tokens (HIGH); order history (MEDIUM); aggregate click counts (LOW)."
- Skipping the AI-surface tag because "it looks like a normal service" → if a model reads input or content, or an agent acts, name which of the three properties is live; that is what K 9.W.2 checks against the OWASP LLM Top 10.
- Stopping before you name the single highest-value asset → name it explicitly; the threat list in K 9.W.2 starts there.

**Outcome.** You can inventory a feature's assets by sensitivity and name where a model widens its attack surface.

**Links.**
- Classical vs AI-specific threats — Block 2 of this module (**900-SECURITY:Wide:Theory**, curriculum repo: `./modules/900-security/900-wide-theory.md`)

---

##### Kata K 9.W.2 — Run the OWASP LLM Top 10 checklist

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Cross-checking a feature against the OWASP LLM Top 10 to produce a concrete threat list, each threat mapped to a CIA property and an asset

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT (free tier) + the OWASP LLM Top 10 from Block 2
- Alternatives: EPAM DIAL gateway
- If you don't have access: walk the OWASP LLM Top 10 by hand against each AI-surface property

**Challenge.** Your asset list shows what is at risk; the OWASP LLM Top 10 gives you a prioritised checklist, not a complete threat taxonomy. Run the ten checks against the AI surface you tagged, then keep additional AI, agentic, and classical threats from the rest of the threat-modeling pass.

**Input.** `00-assets.md` from K 9.W.1.
```yaml
kata_id: 9.W.2
consumes_from: 9.W.1
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.1.sample.md
```

**Goal.** Produce `01-threats.md` (columns: Threat / OWASP category, other named taxonomy, or "classical" / CIA property / Asset / Notes) with 8–15 distinct, concrete threats — at least one for each AI-surface property present, plus the classical threats that matter.

**Superpower moment.** You can turn a feature's surface into a named list of how it gets attacked, each threat mapped to what it puts at risk.

**Steps.**
1. For each AI-surface property you tagged in `00-assets.md`, walk the OWASP LLM Top 10 and name the categories that apply (LLM01 Prompt Injection, LLM06 Excessive Agency, LLM02 Sensitive Info Disclosure, and so on).
2. For each, write one concrete threat in one sentence — name the specific vector, not the category label. Tag it with its OWASP category, the CIA property it threatens, and the asset it targets.
3. Add the classical threats (injection, broken access control, leaked secrets) your scanners or architect would flag; tag them "classical."
4. Remove duplicates. Aim for 8–15 distinct threats. Save to `01-threats.md`.

**Tips:**
- Vague threats ("the model could be attacked") → name the vector: "a user pastes instructions into the chat that override the system prompt and make the assistant reveal another customer's order (LLM01; Confidentiality; order history)."
- A finding with no OWASP category → do not force it into the Top 10 or call it classical by default; label another named AI or agentic taxonomy, or escalate it for classification.
- Listing all ten OWASP categories whether or not they apply → keep only the categories the feature's AI surface actually exposes; a feature with no agent and no retrieval carries neither LLM06 (Excessive Agency) nor LLM08 (Vector and Embedding Weaknesses).

**Outcome.** You can turn a feature's surface into a named threat list, each mapped to its OWASP category, CIA property, and asset.

**Links.**
- The OWASP LLM Top 10 — Block 2 of this module (**900-SECURITY:Wide:Theory**, curriculum repo: `./modules/900-security/900-wide-theory.md`)

---

##### Kata K 9.W.3 — Score the risks

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** All learners
**Micro-skill:** Scoring threats on Likelihood × Impact and mapping the top risk's blast radius as a count

**Tools, cost, and access**
- Primary tool: Excel or Google Sheets (free) + Claude or ChatGPT for rationale drafting
- Alternatives: EPAM DIAL gateway for the rationale drafting; a Markdown table if you have no spreadsheet
- If you don't have access: score in a Markdown table with the same columns

**Challenge.** A threat list with no scores is a worry list. Scoring on Likelihood × Impact tells you which single risk to fix first. A scored register like this is the artefact a delivery team brings to its security intake before a solution enters production — a High-severity threat left without a named owner is what blocks the gate.

**Input.** `01-threats.md` from K 9.W.2.
```yaml
kata_id: 9.W.3
consumes_from: 9.W.2
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.2.sample.md
```

**Goal.** Produce `02-risks.xlsx` (or `.csv`) — every threat scored on Likelihood × Impact with one-sentence rationales, and a blast-radius note (as a count) on the top critical risk.

**Superpower moment.** You can tell your team which one risk to fix first, and say exactly how big the damage would be.

**Steps.**
1. Set up columns: `#`, `Threat`, `OWASP / classical`, `CIA`, `Asset`, `Likelihood (1–5)`, `L rationale`, `Impact (1–5)`, `I rationale`, `Severity (L×I)`, `Notes`. Severity bands: 1–4 = Low; 5–9 = Medium; 10–14 = High; 15–25 = Critical.
2. Score every threat from `01-threats.md`. Write one-sentence rationales for Likelihood and Impact using the same anchors: required access, exploit availability, exposed records or actions, and recovery cost. Do not force a distribution.
3. Identify the top critical threat. In a `Blast radius` note next to it: what data could leak, what actions could fire, how many users or systems are at risk — as a count.

**Tips:**
- Everything scored 3 × 3 → challenge each rationale against the shared anchors. Keep `3 × 3` where the evidence supports it, record uncertainty, and ask the security or product owner to calibrate the project method rather than manufacturing extremes.
- Blast radius in adjectives ("many users") → replace with a count: "all ~1,400 stores' POS connections; up to 12,000 employees; 22 regional data sets."
- Scoring Likelihood from "has it happened to us yet" → score on whether the exploit is automatable and needs no special access today, not on your incident history; an unexploited threat with public tooling is still Likelihood 4–5.

**Outcome.** You can rank a solution's threats and name the single risk worth fixing first, with its blast radius as a number.

**Links.**
- Risk scoring — Block 2 of this module (**900-SECURITY:Wide:Theory**, curriculum repo: `./modules/900-security/900-wide-theory.md`)

---

##### Kata K 9.W.4 — Design a mitigation

**Time:** ~15 min | **Difficulty:** Intermediate | **Audience:** All learners
**Micro-skill:** Designing a preventive / detective / responsive control triple and writing a five-field residual-risk acceptance contract

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT (free tier) + Markdown
- Alternatives: EPAM DIAL gateway
- If you don't have access: draft the control design in any Markdown editor

**Challenge.** One control is rarely enough. A preventive control tries to stop the attack, a detective control notices when prevention fails, and a responsive control contains the damage — defense in depth in three lines. The residual-risk contract names who accepts what is left.

**Input.** `02-risks.xlsx` and the named top critical risk from K 9.W.3.
```yaml
kata_id: 9.W.4
consumes_from: 9.W.3
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.3.sample.md
```

**Goal.** Produce `03-mitigation.md` — one preventive, one detective, and one responsive control for the top critical risk, each with a named owner and a date, plus a five-field residual-risk acceptance contract.

**Superpower moment.** You can turn "this is the worst risk" into "here is who fixes it, how, by when, and who signs off on what's left."

**Steps.**
1. Copy the top-critical row from `02-risks.xlsx` to the top of `03-mitigation.md` — L×I score and blast-radius note.
2. Propose one control per class. For each, name: (a) what it does, (b) which threat property it closes, (c) why it matches the threat's CIA property and OWASP category.
3. Name one accountable individual per control and a concrete deadline from the project risk policy. If no policy exists, use 30 days as the course starting point for High residual risk and ask an authorised owner to confirm or replace it. If you cannot name an individual, the control is not mitigated.
4. Write the residual-risk statement using the five-field contract from Block 4: Risk statement (cause / event / consequence), Named owner, Expiry date, Re-evaluation triggers, Approver.

**Tips:**
- Control-class mismatch ("encrypt at rest" against an excessive-agency threat, LLM06) → match the control to the threat: "scope the service's IAM role to one resource (Preventive) + audit log of every privileged call (Detective) + feature-flag kill switch on the action (Responsive)."
- Residual risk written as a summary ("risk is now acceptable") → make it a contract with all five fields, including a named individual owner (not a team) and an expiry date.
- Designing only a preventive control → one class is not defense in depth; pair it with the detective control that notices the attack prevention missed and the responsive one that contains the damage.

**Outcome.** You can design a three-class mitigation for a critical risk and write the contract under which a named human accepts the residual risk.

**Links.**
- Control classes and the residual-risk contract — Block 4 (**900-SECURITY:Wide:Theory**, curriculum repo: `./modules/900-security/900-wide-theory.md`)

---

##### Kata K 9.W.5 — Implement one control and document it

**Time:** ~15 min | **Difficulty:** Intermediate | **Audience:** All learners
**Micro-skill:** Implementing one control, verifying it against the bypass case, and producing a one-page auditor-readable evidence pack

**Tools, cost, and access**
- Primary tool: depends on the chosen control path (see the menu below) — your stack, `gitleaks` (OSS), or a cloud CLI
- Alternatives: any path on the menu; pick the one closest to your stack
- If you don't have access to a cloud console: choose the input-validation or `gitleaks`-in-CI path, both of which run locally

**Challenge.** A control that is never tested is a hypothesis. This kata closes the loop: implement one control from K 9.W.4, prove it blocks the attack (not the happy path), and write the evidence an auditor can read in two minutes. The four-block evidence pack is the deliverable a delivery team brings to its security intake, and the bypass-case verification can run via the `codemie-claude` `/security-review` path.

**Input.** `03-mitigation.md` and the chosen control from K 9.W.4.
```yaml
kata_id: 9.W.5
consumes_from: 9.W.4
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.4.sample.md
```

**Goal.** Produce a working control (code / config / script), saved with a local commit recording it (`git init` in the artefact folder if you don't already have a repo — no push or PR), plus `04-evidence.md` with all four evidence blocks and a documented bypass-case test.

**Superpower moment.** You shipped a security control and the one-page proof that it actually closes the gap — the thing a delivery team owes its security partner.

**Control path menu.** Pick the path closest to your stack.

| # | Path | Tool |
|---|------|------|
| 1 | **Input validation** — validate, escape, or parameterise user input before it reaches a query; confirm a crafted payload is rejected | your stack + Markdown |
| 2 | **Secrets scanner in CI** — `gitleaks` pre-commit hook; plant a secret, confirm it's caught | `gitleaks` (OSS) + GitHub Actions |
| 3 | **IAM least-privilege scope** — write an IAM policy scoped to one resource; verify a cross-resource call returns 403 | AWS or Azure CLI |
| 4 | **API auth / rate-limit** — add authentication or a rate limit to a public endpoint; verify an unauthenticated or over-limit request is rejected | your stack / API gateway |

**Steps.**
1. Pick one path that implements a control from K 9.W.4.
2. Implement the control and record it with a local commit (`git add` + `git commit`) so you have a commit SHA for the evidence pack — no push or PR needed. If you don't use git, note a timestamped file reference instead.
3. Test the bypass case — not the happy path. Feed an input the control should block, and confirm it blocks. Record the test command and output.
4. Write `04-evidence.md` with four blocks:
   - **Control identity** — control name, framework mapping (SOC 2 CC family or ISO Annex A control — the audit framework your client uses; ask your security champion which), plain-language description, scope, named owner from K 9.W.4.
   - **Test method** — verbatim test procedure, commit SHA (or timestamped file reference), log file path, test date.
   - **Monitoring** — what metric you would alert on in production, what threshold, who would be paged. Label this "design intent" if not yet implemented — auditors prefer honest design intent to false claims.
   - **Audit trail** — log location, retention period and legal basis, immutability mechanism (or "none — kata artefact"), access control.

**Tips:**
- Testing the happy path ("returned normal output for normal input") → exercise the threat: "fed `inject: SSN 123-45-6789`; filter replaced with `[REDACTED]`; commit SHA (or timestamped file reference) and output in `04-evidence.md`."
- Overclaiming in the evidence pack ("logs reviewed weekly by Security") → name what is not yet implemented: "weekly review is the design target; no review cycle has run yet."
- "Tested manually" with no reference, or evidence lines that name no artefact → every line must name a specific artefact (commit SHA or timestamped file reference, log path, test output), and the Control identity block must carry the residual-risk owner from K 9.W.4.

**Outcome.** You can implement a security control, verify it against the attack, and produce the auditor-readable evidence pack that proves it.

**Links.**
- [gitleaks](https://github.com/gitleaks/gitleaks)

---

### Series superpower

By the end of K 9.W.5 you hold the five-artefact threat-model-to-evidence chain previewed in the module overview (`00-assets.md` → `04-evidence.md`). Each is short; none requires Security specialist knowledge; together they are what a delivery team owes its Security partner — and its future self when an incident lands. `04-evidence.md` carries forward to the **Delivery & Project Management** module (status reporting) and the **Assembly Line** module (portfolio).
