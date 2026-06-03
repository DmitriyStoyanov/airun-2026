---
type: kata-series
series_id: 9.W
module_id: 900
title: Wide kata series — threat-model one solution end-to-end
created: 2026-05-29
last_reviewed: 2026-06-01
status: review
persona: non-role-learner
reference_case: A
superpower_moment: You took one solution, mapped how it can be attacked, ranked the risks, fixed the worst one, and produced the one-page evidence pack an auditor reads before deciding whether to issue a finding.
end_to_end_artefact_folder: artefacts/900-wide/
tool_surface: [1, 5, 7]
mechanic_surface: [diagram, markdown, spreadsheet, code-snippet]
input_surface: [text, diagram, table]
output_surface: [diagram, markdown, spreadsheet, code]
katas: [9.W.1, 9.W.2, 9.W.3, 9.W.4, 9.W.5]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Produce a complete threat-model-to-evidence chain for one solution — a Level-1 DFD, a STRIDE threat list, a scored risk register, a three-class mitigation design, and a one-page evidence pack. The chain works on any solution your team builds.

*Persona:* non-role-learner. Anyone on a delivery team — engineer, PM, architect, QA, data, infra — covering the security role with AI because no dedicated specialist is in the room.

*Superpower moment:* You took one solution, mapped how it can be attacked, ranked the risks, fixed the worst one, and produced the one-page evidence pack an auditor reads before deciding whether to issue a finding.

*Reference case:* **[Meridian Retail Group](../001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer) is the worked default.** [Kepler Insurance](../001-reference-cases.md#case-b--cloud-to-cloud-migration-of-50-legacy-applications), any of the generic solution archetypes in the Wide menu (`900-materials-links.md`), or your live project (NDA permitting) are equally valid alternates. **Pick one and keep it for all five katas** — the artifacts chain.

- **Meridian Retail Group** focus: the checkout and order-processing service that handles customer accounts, payments, and live inventory across the web storefront and 12 mobile apps.
- **Kepler Insurance** focus: the claims-intake web service that receives, validates, and routes policyholder claim submissions to the processing queue.

If you use your own project, describe the solution in one paragraph before K 9.W.1. Holistic security assessment of a real solution your team owns is the most useful outcome here — the reference cases and the generic menu are fallbacks so nobody stalls on choosing a system.

*Artefact folder:* `artefacts/900-wide/` — every kata writes here. Each kata after the first declares a `consumes_from:` block; fallback inputs live under [`artefacts/900-wide/_fallbacks/`](artefacts/900-wide/_fallbacks/).

> 📎 EPAM context: the threat model, scored risk register, and evidence pack this chain produces are the security deliverables a delivery team owns on EPAM engagements, tracked under the AI/Run™ delivery program; the STRIDE and OWASP risk-rating references behind the threat work are linked in `900-materials-links.md`.

---

##### Kata K 9.W.1 — Model the system

| Field | Detail |
|---|---|
| **Time** | ~15 min |
| **Difficulty** | Beginner |
| **Audience** | All learners |
| **Micro-skill** | Drawing a Level-1 data-flow diagram with at least two trust boundaries and an asset inventory ranked by sensitivity |

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT (free tier) + [Mermaid Live Editor](https://mermaid.live) (free)
- Alternatives: EPAM DIAL gateway; draw.io for the diagram
- If you don't have access: sketch the DFD on paper and list the assets in any Markdown editor

**Challenge.** You cannot secure a system you cannot see. The first move on any solution is to draw how data flows through it and where trust changes hands — between the user and your application, between your services, between your application and any third party. Without that map, every later step is guesswork.

**Input.** Your chosen solution (Meridian Retail Group, Kepler Insurance, a generic archetype, or your own project) and its one-paragraph description.

**Goal.** Produce `00-dfd.mmd` (a Mermaid DFD with ≥2 trust boundaries, every flow labelled) and `00-assets.md` (an asset inventory of ≥5 assets, each ranked LOW / MEDIUM / HIGH with a one-sentence rationale).

**Superpower moment.** You can hand anyone a one-screen picture of how your solution can be attacked.

**Steps.**
1. List the components: processes (app, API gateway, services, any background jobs), data stores (databases, object stores, audit logs), external entities (users, third-party APIs, identity providers).
2. Draw the DFD in Mermaid. Label every data flow with what flows — `"request (untrusted)"`, `"read/write orders"`, `"charge (leaves boundary)"`. Use the generic-solution example from Block 2 as a template.
3. Add at least two trust boundaries as dashed subgraphs: user ↔ application (the perimeter) and at least one internal boundary (service ↔ service or service ↔ data store).
4. In `00-assets.md`, list everything the solution holds or touches — customer records, credentials, payment data, config, logs. Rank each LOW / MEDIUM / HIGH with a one-sentence rationale.

**Tips: failure modes I've actually seen.**
- One dashed perimeter around the whole system → draw the *internal* boundaries (between services, around the data store); the internal boundaries are the point.
- Asset categories instead of names ("user data, configuration, logs") → name the actual data: "customer payment tokens (HIGH); order history (MEDIUM); aggregate click counts (LOW)."

**Self-check.**
- [ ] `00-dfd.mmd` renders in mermaid.live without errors
- [ ] At least two trust boundaries (dashed subgraphs) visible — perimeter plus one internal; every arrow labelled
- [ ] `00-assets.md` lists ≥5 assets, each ranked, the highest with a rationale

**Outcome.** You can model any solution as a DFD with trust boundaries and a ranked asset inventory.

**Links.**
- [Mermaid Live Editor](https://mermaid.live)

---

##### Kata K 9.W.2 — Run STRIDE on the DFD

| Field | Detail |
|---|---|
| **Time** | ~15 min |
| **Difficulty** | Beginner |
| **Audience** | All learners |
| **Micro-skill** | Running STRIDE-per-Element to produce a concrete threat list |

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT (free tier) + the STRIDE-per-Element table from Block 2
- Alternatives: EPAM DIAL gateway
- If you don't have access: walk the STRIDE table by hand against each DFD element

**Challenge.** A diagram shows the surface; STRIDE turns it into a named threat list. Done per-element — not per-diagram — it forces you to ask the same six questions of every process, flow, and store, which is how you catch the injection path everyone else misses.

**Input.** `00-dfd.mmd` and `00-assets.md` from K 9.W.1.
```yaml
kata_id: 9.W.2
consumes_from: 9.W.1
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.1.sample.md
```

**Goal.** Produce `01-threats.md` (columns: Element / Category / Threat / Notes) with 8–15 distinct, concrete threats — at least one applicable STRIDE category per element type.

**Superpower moment.** You can turn a system diagram into a named list of how it gets attacked, in plain sentences.

**Steps.**
1. Apply STRIDE-per-Element — not STRIDE-per-Diagram. External entities get S + R only. Processes get all six. Data flows and data stores get T + I + D.
2. For each (element, category) pair, write one concrete threat in one sentence. Name the specific vector, not a category label.
3. Remove duplicates. Aim for 8–15 distinct threats. Save to `01-threats.md`.

**Tips: failure modes I've actually seen.**
- Vague threats ("SQL injection could happen") → name the vector: "user submits a crafted search string via the public API; the Order service concatenates it into a query without parameterising it, so the database returns rows from other customers' orders."
- Wrong category for the element type (Elevation or Spoofing on a data flow) → the per-element constraint is the entire discipline; respect it.

**Self-check.**
- [ ] 8–15 threats; each row names the specific DFD element it applies to
- [ ] No threat applies a STRIDE category outside the per-element constraint
- [ ] At least one threat per element type

**Outcome.** You can enumerate the threats against a solution element by element.

**Links.**
- [STRIDE-per-Element — Block 2 of this module](900-wide-theory.md)

---

##### Kata K 9.W.3 — Score the risks

| Field | Detail |
|---|---|
| **Time** | ~15 min |
| **Difficulty** | Beginner |
| **Audience** | All learners |
| **Micro-skill** | Scoring threats on Likelihood × Impact and mapping the top risk's blast radius as a count |

**Tools, cost, and access**
- Primary tool: Excel or Google Sheets (free) + Claude or ChatGPT for rationale drafting
- Alternatives: a Markdown table if you have no spreadsheet
- If you don't have access: score in a Markdown table with the same columns

**Challenge.** A threat list with no scores is a worry list. Scoring on Likelihood × Impact tells you which single risk to fix first.

**Input.** `01-threats.md` from K 9.W.2.
```yaml
kata_id: 9.W.3
consumes_from: 9.W.2
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.2.sample.md
```

**Goal.** Produce `02-risks.xlsx` (or `.csv`) — every threat scored on Likelihood × Impact with one-sentence rationales, and a blast-radius note (as a count) on the top critical risk.

**Superpower moment.** You can tell your team which one risk to fix first, and say exactly how big the damage would be.

**Steps.**
1. Set up columns: `#`, `Element`, `Category`, `Threat`, `Likelihood (L/M/H)`, `L rationale`, `Impact (L/M/H)`, `I rationale`, `Severity`, `Notes`. Severity grid: H/H = Critical; H/M and M/H = High; M/M, H/L, L/H = Medium; rest = Low.
2. Score every threat from `01-threats.md`. Write one-sentence rationales for Likelihood and Impact. Force at least two extremes per axis — if everything is Medium, the register is useless.
3. Identify the top critical threat. In a `Blast radius` note next to it: what data could leak, what actions could fire, how many users or systems are at risk — as a count.

**Tips: failure modes I've actually seen.**
- All-Medium register → force two extremes per axis: "T-3 scores Low on Likelihood — exploit needs insider write access. T-7 scores High — automated injection tools are publicly available."
- Blast radius in adjectives ("many users") → replace with a count: "all ~1,400 stores' POS connections; up to 12,000 employees; 22 regional data sets."

**Self-check.**
- [ ] Every threat from `01-threats.md` has a score
- [ ] ≥2 threats score Low on Likelihood and ≥2 score High on Impact, each with a rationale
- [ ] The top critical risk has a blast-radius count

**Outcome.** You can rank a solution's threats and name the single risk worth fixing first, with its blast radius as a number.

> 📎 EPAM context: a scored register like this is the artefact a delivery team brings to its security intake before a solution enters production — a High-severity threat left without a named owner is what blocks the gate.

**Links.**
- [STRIDE and risk scoring — Block 2 of this module](900-wide-theory.md)

---

##### Kata K 9.W.4 — Design a mitigation

| Field | Detail |
|---|---|
| **Time** | ~15 min |
| **Difficulty** | Intermediate |
| **Audience** | All learners |
| **Micro-skill** | Designing a preventive / detective / responsive control triple and writing a five-field residual-risk acceptance contract |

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
2. Propose one control per class. For each, name: (a) what it does, (b) which threat property it closes, (c) why it matches the threat's STRIDE category.
3. Name one accountable individual per control and a concrete deadline within 30 days. If you cannot name an individual, the control is not mitigated.
4. Write the residual-risk statement using the five-field contract from Block 4: Risk statement (cause / event / consequence), Named owner, Expiry date, Re-evaluation triggers, Approver.

**Tips: failure modes I've actually seen.**
- Control-class mismatch ("encrypt at rest" against an Elevation-of-Privilege threat) → match the control to the threat: "scope the service's IAM role to one resource (Preventive) + audit log of every privileged call (Detective) + feature-flag kill switch on the action (Responsive)."
- Residual risk written as a summary ("risk is now acceptable") → make it a contract with all five fields, including a named individual owner and an expiry date.

**Self-check.**
- [ ] One preventive, one detective, one responsive control are named, each closing a stated threat property
- [ ] Each control names an individual owner and a date within 30 days
- [ ] The residual-risk statement contains all five fields; the owner is a named individual, not a team

**Outcome.** You can design a three-class mitigation for a critical risk and write the contract under which a named human accepts the residual risk.

**Links.**
- [Control classes and the residual-risk contract — Block 4](900-wide-theory.md)

---

##### Kata K 9.W.5 — Implement one control and document it

| Field | Detail |
|---|---|
| **Time** | ~15 min |
| **Difficulty** | Intermediate |
| **Audience** | All learners |
| **Micro-skill** | Implementing one control, verifying it against the bypass case, and producing a one-page auditor-readable evidence pack |

**Tools, cost, and access**
- Primary tool: depends on the chosen control path (see the menu below) — your stack, `gitleaks` (OSS), or a cloud CLI
- Alternatives: any path on the menu; pick the one closest to your stack
- If you don't have access to a cloud console: choose the input-validation or `gitleaks`-in-CI path, both of which run locally

**Challenge.** A control that is never tested is a hypothesis. This kata closes the loop: implement one control from K 9.W.4, prove it blocks the attack (not the happy path), and write the evidence an auditor can read in two minutes.

**Input.** `03-mitigation.md` and the chosen control from K 9.W.4.
```yaml
kata_id: 9.W.5
consumes_from: 9.W.4
dependency_fallback: artefacts/900-wide/_fallbacks/9.W.4.sample.md
```

**Goal.** Produce a working control (code / config / script) committed to a branch, plus `04-evidence.md` with all four evidence blocks and a documented bypass-case test.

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
2. Implement the control and commit it to a branch.
3. Test the bypass case — not the happy path. Feed an input the control should block, and confirm it blocks. Record the test command and output.
4. Write `04-evidence.md` with four blocks:
   - **Control identity** — control name, framework mapping (SOC 2 CC family or ISO Annex A control — the audit framework your client uses; ask your security champion which), plain-language description, scope, named owner from K 9.W.4.
   - **Test method** — verbatim test procedure, commit SHA, log file path, test date.
   - **Monitoring** — what metric you would alert on in production, what threshold, who would be paged. Label this "design intent" if not yet implemented — auditors prefer honest design intent to false claims.
   - **Audit trail** — log location, retention period and legal basis, immutability mechanism (or "none — kata artifact"), access control.

**Tips: failure modes I've actually seen.**
- Testing the happy path ("returned normal output for normal input") → exercise the threat: "fed `inject: SSN 123-45-6789`; filter replaced with `[REDACTED]`; commit SHA and output in `04-evidence.md`."
- Overclaiming in the evidence pack ("logs reviewed weekly by Security") → name what is not yet implemented: "weekly review is the design target; no review cycle has run yet."

**Self-check.**
- [ ] Control source committed; commit SHA in `04-evidence.md`
- [ ] ≥1 bypass-case test documented with its actual output
- [ ] All four evidence blocks present; every line names a specific artifact; no "tested manually" without a reference
- [ ] Residual-risk owner from K 9.W.4 named in the Control identity block

**Outcome.** You can implement a security control, verify it against the attack, and produce the auditor-readable evidence pack that proves it.

**Links.**
- [gitleaks](https://github.com/gitleaks/gitleaks)

---

### Series superpower

By the end of K 9.W.5 you hold the six-artifact threat-model-to-evidence chain previewed in the module overview (`00-dfd.mmd` → `04-evidence.md`). Each is short; none requires Security specialist knowledge; together they are what a delivery team owes its Security partner — and its future self when an incident lands. `04-evidence.md` carries forward to the **Delivery & Project Management** module (status reporting) and the **Assembly Line** module (portfolio).
