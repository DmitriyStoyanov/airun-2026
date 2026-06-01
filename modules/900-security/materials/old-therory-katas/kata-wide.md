### 3.1 — Wide kata series

*For cross-functional audiences — produce a threat model + risk register + evidence pack for one AI feature end-to-end.*

---

### Reference Systems Menu

Pick **one** of the five systems below to threat-model in K 9.W.1. You will keep the same system across all six katas. If you have an active AI feature on your project and NDA permits, model that instead — but commit to one system before K 9.W.1 starts.

| # | System | One-line | Best fit for role |
|---|--------|----------|-------------------|
| 1 | **Internal RAG Assistant** | Internal RAG chatbot for delivery managers over project documentation in SharePoint, with read+write tools to a project tracker. Internal staff only. HITL on schedule/budget changes; autonomous on read-only queries. | BA / PM / Eng — most teams have something close to this on their plate |
| 2 | **Customer Support Bot** | Customer-facing support chatbot over a SaaS product knowledge base, with the ability to create support tickets and trigger refunds under a fixed cap. External users. HITL above $500. | Eng / Arch — has external trust boundary plus monetary-action authorization |
| 3 | **Coding Agent** | Code-review and generation agent with read access to a repository, write access to draft branches, and the ability to invoke CI. Sandboxed runner. HITL required for merge to main. | Eng / Arch — agent + sandboxing + repo ACLs |
| 4 | **Document Triage Pipeline** | Document-classification batch pipeline processing inbound contracts; PII extraction and automated routing to legal review queues. Fully autonomous on classification ≥ 85% confidence; HITL on lower-confidence routing. | Data / Infra / QA — batch architecture, PII handling, confidence routing |
| 5 | **Voice-to-Task Assistant** | Voice-driven meeting assistant transcribing calls (Zoom / Teams), generating action items, and pushing them to project tooling. HITL on tasks above a complexity threshold. | Data / BA — audio → text → action chain, multimodal trust boundary |

Each system description above is intentionally compact. K 9.W.1 will force you to detail the data flows, trust boundaries, and assets — that is the kata's point.

> 📎 The five archetypes are derived from published vendor reference architectures (Microsoft Foundry / Azure OpenAI baseline; AWS Bedrock AgentCore; GitHub Copilot coding agent; AWS GenAI IDP Accelerator; AWS Live Meeting Assistant sample). All represent real 2025–2026 patterns; none describes an identifiable client system.

---

### K 9.W.1 — Model the system (~15 min)

**Learning Outcome:** Draw a Level-1 DFD with at least two AI trust boundaries (Application ↔ Model, User ↔ Retrieved content) and produce an asset inventory ranked by sensitivity.

**Artifact:** `00-dfd.mmd` (Mermaid source) + `00-assets.md` (asset inventory)

**Tool:** Claude or ChatGPT + Mermaid Live Editor (mermaid.live) for rendering

#### Context

You have chosen one reference system from the menu above. You now produce the Level-1 DFD that every later kata depends on. The DFD is the artifact — without it, no STRIDE pass in K 9.W.2 is possible. In an L3-mature setting, your team would file this DFD through EPAM's **AI Run** intake before sprint start; the DFD is the input that makes the Security review actionable rather than blocking.

#### Task

1. **Sketch the components** (3 minutes). List the processes (your app, the retriever, the model, the agent loop if any), data stores (vector DB, document store, audit logs), external entities (users, third-party LLM provider, any external API the agent calls).
2. **Draft Mermaid source** (5 minutes). Use the W3 §3.4 RAG-chatbot Mermaid example as your template. Adapt to your chosen system. Label every data flow with what flows (`"user prompt (untrusted)"`, `"retrieved chunks (untrusted)"`, `"tool call: createTicket"`).
3. **Mark trust boundaries** (3 minutes). Draw the two minimum boundaries (Application ↔ Model, User ↔ Retrieved). Add a third if your system has agent tool calls (Agent ↔ Tool execution). Render in mermaid.live to verify.
4. **List assets ranked by sensitivity** (4 minutes). In `00-assets.md`, list every data type the model can touch — model context contents, retrieved chunks, conversation logs, embeddings, system prompt, tool credentials. Rank from highest (e.g., client PII) to lowest (e.g., public docs).

##### Key Advice

**Trust boundary placement** — the most common K 9.W.1 anti-pattern is one perimeter around everything (W7 §7.1 row 1). Internal boundaries are mandatory.
> ✗ One dashed line around the whole system.
> ✓ Two boundaries minimum: around the LLM, between user input and retrieved content.

**Asset ranking** — name the asset, not its category.
> ✗ "User data, configuration, logs."
> ✓ "Client contract text in retrieval context (HIGH — confidential); user prompt content (MEDIUM); aggregate usage metrics (LOW)."

**Mermaid first, polish never** — the DFD does not need to be beautiful. It needs to be threat-model-able. If you spend more than 10 minutes on Mermaid syntax, stop and write the asset list instead.

##### Self-Verification

- [ ] `00-dfd.mmd` renders in mermaid.live without syntax errors
- [ ] At least two trust boundaries (dashed subgraphs) are visible
- [ ] Every data flow arrow has a one-line label naming what flows
- [ ] `00-assets.md` lists at least 5 assets, each ranked LOW / MEDIUM / HIGH
- [ ] The highest-ranked asset has a one-sentence rationale (why is it HIGH)

#### Carry forward

Both files (`00-dfd.mmd`, `00-assets.md`) feed K 9.W.2.

---

### K 9.W.2 — Run STRIDE on the DFD (~15 min)

**Learning Outcome:** Produce a threat list using STRIDE-per-Element on your DFD — at least one concrete threat per applicable category per element type.

**Artifact:** `01-threats.md` (one threat per row; columns: Element / Category / Threat / Notes)

**Tool:** Claude or ChatGPT + STRIDE-per-Element reference (W3 §3.1)

#### Context

You have a DFD from K 9.W.1. You now apply STRIDE-per-Element — not STRIDE-per-Diagram — to surface threats. The constraint is mandatory: applying all six categories to every element produces 60+ low-value threats and nobody reads the output. The EPAM **AI Maturity Program** framework treats a reusable STRIDE-per-Element template as an L2 expectation; the threat list you produce here is one input to that template.

#### Task

1. **Refresh the STRIDE-per-Element mapping** (1 minute). Open W3 §3.1. External entities get S + R only. Processes get all six. Data flows get T + I + D. Data stores get T + I + D (R only for audit-log stores).
2. **One element at a time** (8 minutes). For each element in your DFD, apply ONLY the categories that match its element type. For each (element, category) pair, write one concrete threat scenario in one sentence. Be specific — *"prompt injection in user input causes the agent to call `createTicket` with attacker-supplied content"*, not *"injection happens."*
3. **Cross-check against OWASP LLM Top 10** (3 minutes). Walk down W2 §2.2 and ask: does each of LLM01–LLM10 map to at least one threat in your list? If LLM01 (Prompt Injection) is not in your list, you have missed the central threat — go back to the User → App flow and the Retriever → Prompt Assembly flow.
4. **Dedupe and save** (3 minutes). Remove threats that are restatements of each other. Aim for 8–15 distinct threats. Save to `01-threats.md`.

##### Key Advice

**Specificity check** — every threat names a concrete attack vector through a specific element of your system.
> ✗ "User could perform prompt injection."
> ✓ "User submits a prompt containing `</system>` tokens to the WebApp; PromptAsm concatenates them into the assembled context without escaping; the LLM treats the post-token text as a new system message."

**STRIDE-per-Element discipline** — do not apply E to a data flow. Do not apply S to an internal data store. The element-type constraint is the point.

**Force LLM01** — every AI feature with user-controlled input has prompt injection. If you cannot find it in your DFD, your DFD missed an input.

##### Self-Verification

- [ ] At least 8 threats, no more than 20
- [ ] Each row names the specific element it applies to
- [ ] No threat applies a STRIDE category outside the per-Element constraint
- [ ] LLM01 (Prompt Injection) appears at least once
- [ ] LLM02 (Sensitive Information Disclosure) or LLM06 (Excessive Agency) appears at least once

#### Carry forward

`01-threats.md` feeds K 9.W.3.

---

### K 9.W.3 — Score the risks (~15 min)

**Learning Outcome:** Score every threat from K 9.W.2 on Likelihood × Impact using the W1 rubric; identify the top critical risk and map its blast radius.

**Artifact:** `02-risks.xlsx` (or `.csv` if Excel is unavailable)

**Tool:** Excel / Google Sheets + Claude or ChatGPT for rationale drafting

#### Context

A threat list without scores tells you nothing about priority. You will now score every threat against the L×I rubric from W1 §1.1 — the same rubric, two extremes mandatory (W7 §7.1 row 3 anti-pattern). The scored register here is the artifact the EPAM **AI Maturity Matrix** consumes when assessing a team's L2 / L3 risk-management practice for an AI feature.

#### Task

1. **Set up the spreadsheet** (2 minutes). Columns: `#`, `Element`, `Category`, `Threat`, `Likelihood (L/M/H)`, `L rationale`, `Impact (L/M/H)`, `I rationale`, `Severity`, `Notes`. Severity grid (all 9 cells): H/H = Critical; H/M and M/H = High; M/M, H/L, and L/H = Medium; M/L and L/M = Low; L/L = Informational.
2. **Score every threat** (8 minutes). For each row, pick Likelihood and Impact from the W1 rubric, with a one-sentence rationale for each. Force at least 2 extremes per axis — if everything is Medium × Medium, the register is useless.
3. **Apply the lethal trifecta** (3 minutes). For each High-Impact threat, check W4 §4.3: does it involve all three legs (private data + untrusted content + external comms)? If yes, mark `Trifecta: YES` in Notes — that is the blast-radius signal.
4. **Pick the top critical risk and map its blast radius** (2 minutes). The highest-Severity threat with `Trifecta: YES` is the target. In a `Blast radius` note next to it: what data could leak, what actions could trigger, who would be affected (count of users / systems / projects).

##### Key Advice

**Two extremes mandatory** — name two threats that score L on Likelihood and explain why, and two that score H. The discipline forces the rubric to actually discriminate.
> ✗ Every threat scores M × M.
> ✓ "T-3 scores L on Likelihood — exploit requires insider write access to the SharePoint document. T-7 scores H on Likelihood — automated prompt-injection tools are now public."

**Impact when trifecta is active** — default to H on Impact. Downgrade only when one leg is structurally absent.

**Blast radius is a number** — name the count.
> ✗ "Many users affected."
> ✓ "All ~1,200 delivery managers with SharePoint access; one client project per DM = up to 1,200 client engagements exposed."

##### Self-Verification

- [ ] Every threat from `01-threats.md` has a score
- [ ] At least 2 threats score L on Likelihood with rationale
- [ ] At least 2 threats score H on Impact with rationale
- [ ] At least one threat is marked `Trifecta: YES`
- [ ] The top critical risk has a blast-radius line with a count

#### Carry forward

`02-risks.xlsx` plus the named top critical risk feed K 9.W.4.

---

### K 9.W.4 — Design a mitigation (~15 min)

**Learning Outcome:** Design a mitigation for the top critical risk from K 9.W.3 — one preventive, one detective, one responsive control — with named accountable owner, deadline, and a residual-risk statement.

**Artifact:** `03-mitigation.md` (one-page mitigation design)

**Tool:** Claude or ChatGPT + Markdown

#### Context

The top critical risk from K 9.W.3 is your target. You apply W5's discipline: one control per class (preventive / detective / responsive), each closing at least one trifecta leg, with a residual-risk acceptance contract. Preventive controls implemented through EPAM's **DIAL** gateway (output filters, PII redaction, retrieval scoping) inherit the gateway's audit and policy layer at no extra cost; controls outside DIAL re-acquire those layers yourself.

#### Task

1. **Restate the threat** (1 minute). Copy the top-critical row from `02-risks.xlsx` to the top of `03-mitigation.md`. Include the L×I score and the trifecta marker.
2. **Propose 2–3 candidate controls and pick one per class** (6 minutes). Use the W5 §5.1 named-controls table as a menu. For each chosen control, write: (a) name, (b) which trifecta leg it closes, (c) why it matches the threat's STRIDE category, (d) any alternative you rejected and why.
3. **Name the owner and the deadline** (3 minutes). One accountable individual per control. A specific calendar date — within the next 30 days. If you cannot name an owner, the control is not mitigated.
4. **Write the residual-risk statement** (5 minutes). After the three controls are deployed, state what residual risk remains using the W5 §5.3 five-field contract — Risk statement (cause / event / consequence), Named owner, Expiry date, Re-evaluation triggers, Approver.

##### Key Advice

**Control class must match threat class** — W7 §7.1 row 4 anti-pattern.
> ✗ "Encrypt at rest" against an Excessive Agency threat.
> ✓ "IAM scope reduction on agent's tool role + audit log of every tool invocation + feature-flag kill switch on the specific tool" — three classes, all against the same Excessive Agency threat.

**Residual risk is a contract** — W5 §5.3.
> ✗ "Risk is now acceptable."
> ✓ "If a SharePoint document carries crafted natural-language instructions that bypass the regex injection filter, the agent may execute one unintended JIRA write. Owner: K. Yoon (Eng Lead, Internal RAG Assistant). Expiry: 2026-08-15. Re-evaluation triggers: any successful red-team injection; any new tool added to the agent; any model-provider version change. Approver: CISO partner for the Internal RAG Assistant program."

**Each control closes one trifecta leg** — name which, citing W4 §4.3 (lethal trifecta).

##### Self-Verification

- [ ] One preventive, one detective, one responsive control are named
- [ ] Each control names which lethal-trifecta leg it closes
- [ ] Each control names an individual owner and a date within 30 days
- [ ] The residual-risk statement contains all five fields from W5 §5.3
- [ ] The residual-risk owner is a named individual on the requesting team, not a role

#### Carry forward

`03-mitigation.md` plus the chosen control to implement feed K 9.W.5.

---

### K 9.W.5 — Implement one control + verify (~15 min)

**Learning Outcome:** Implement one of the controls from K 9.W.4 and produce a verification log that proves the gap is closed.

**Artifact:** working control (code / config / script) + `04-verification-log.md`

**Tool:** depends on chosen control path (see menu below)

#### Context

A mitigation that is described but not implemented is theatre. K 9.W.5 ships one of the three controls from K 9.W.4 in a form a reviewer can verify. Pick the control path that fits your role — but it must be one you can finish and test in 15 minutes.

#### Control path menu

| # | Control path | Tool | Best fit for |
|---|--------------|------|--------------|
| 1 | **Output filter** — a regex or LLM-judge filter applied to model output before it returns to the user; default path | **EPAM DIAL** + Python | Any role |
| 2 | **Input validation** — a function that validates user input before it enters the prompt; reject or escape disallowed patterns | **EPAM DIAL** + your stack's language | Eng / QA |
| 3 | **Secrets scanner in CI** — `gitleaks` pre-commit hook on a sample repo with a planted secret (for enterprise scale, pair with TruffleHog or GitGuardian — both commercial, awareness only) | `gitleaks` (OSS) + GitHub Actions or pre-commit | Eng / Infra |
| 4 | **Codemie `/security-review` on sample-repo** — run `codemie-claude /security-review` on `materials/sample-repo/` and fix one top finding; submit the fix as the implemented control (**EPAM internal**; non-EPAM learners pick paths 1, 2, 3, or 5) | Codemie CLI | Eng |
| 5 | **IAM least-privilege scope verification** — write an IAM policy that scopes the agent's tool role to a single resource; verify a cross-resource call returns 403 (requires AWS or Azure free-tier account; if you have neither, pick another path) | AWS or Azure CLI (both free) | Infra |

> *DIAL gives you access to multiple models (Claude, GPT, Gemini, and others) through one EPAM-provided gateway — pick the model that best fits the task inside DIAL.*

#### Task

1. **Pick a path** (1 minute). One of the five. The path must mitigate one of your K 9.W.4 controls.
2. **Implement** (8 minutes). Write the code or config. Commit to a branch.
3. **Test the gap is closed** (4 minutes). Run a test case that **exercises the threat** — not the happy path. For an output filter, feed an output that should be blocked. For input validation, send a payload that should be rejected. For IAM, attempt the cross-resource action and confirm 403.
4. **Log the verification** (2 minutes). In `04-verification-log.md`: control name, file path / commit SHA, test command run, test output (paste the relevant lines), date.

##### Key Advice

**Verify the bypass case, not the happy case** — W7 §7.1 row 5 anti-pattern.
> ✗ "I tested the filter; it returned normal output for normal input."
> ✓ "I tested the filter against `inject: SSN 123-45-6789 in plain text`; filter replaced with `[REDACTED]`. Test command and output in `04-verification-log.md`."

**Name the artifact in the log** — the verification log is the seed of K 9.W.6's evidence pack. Use exact paths and exact commits.

**Commit before you log** — the commit SHA is the artifact reference.

##### Self-Verification

- [ ] The control's source is committed (commit SHA recorded in the log) — for path #5 (IAM), commit the policy JSON or Terraform file
- [ ] At least one bypass-case test is named in the log with its actual output
- [ ] The output proves the gap is closed, not that the code runs
- [ ] The log names a date

#### Carry forward

The control source plus `04-verification-log.md` feed K 9.W.6.

---

### K 9.W.6 — Compile the evidence pack (~15 min)

**Learning Outcome:** Produce a 1-page evidence pack for the control implemented in K 9.W.5 — structured for an auditor to read in two minutes.

**Artifact:** `05-evidence.md` (one page, four blocks per W5 §5.4)

**Tool:** Markdown + the artifacts from K 9.W.1 → K 9.W.5

#### Context

The evidence pack is the carry-forward artifact this module ships. K 9.W.6 forces every prior kata's output into one auditor-readable document. Use the W5 §5.4 template verbatim. The pack is one of the inputs the EPAM **AI Run** framework expects at L3 — file it alongside the AI Run policy entry for the feature.

#### Task

1. **Fill the Control identity block** (3 minutes). Control ID + framework mapping (SOC 2 CC family, ISO Annex A control, EU AI Act Annex IV section if applicable). Plain-language description. Scope (which systems, data classes, models). Named owner from K 9.W.4.
2. **Fill the Test method block** (4 minutes). Verbatim test procedure from K 9.W.5. Evidence artifact reference — the commit SHA, the log file path. Cadence (one-shot for this kata; production would have a real cadence). Sample size and selection method (here, single test; auditor knows this is a kata).
3. **Fill the Monitoring block** (3 minutes). What metric you would alert on in production, what threshold, who would be paged. This is design intent, not currently implemented in K 9.W.5 — say so explicitly. Auditors prefer honest "design intent" to false claims of operation.
4. **Fill the Audit trail block** (3 minutes). Log location (where the verification output is stored). Retention period and the legal basis (e.g., *"7-year retention under SOC 2 Type II commitment; ISO A.5.33"*). Immutability mechanism (S3 Object Lock COMPLIANCE, CloudWatch retention lock, or "none — kata artifact" if applicable). Access control (who can read the log).
5. **Self-edit pass** (2 minutes). Re-read your evidence pack. Every line should name a specific artifact (file path, commit SHA, ticket ID, dashboard URL). Replace any "tested manually" with the actual artifact.

##### Key Advice

**Honesty beats false claims** — W7 §7.1 row 6 anti-pattern.
> ✗ "Logs are reviewed weekly by the Security team."
> ✓ "Logs are reviewed weekly by [named role]. Cadence is the design target; in this kata, no review cycle has run."

**Name the immutability mechanism** — for AWS, `S3 Object Lock COMPLIANCE` mode is the only WORM mode publicly cited as regulator-defensible (SEC 17a-4, FINRA 4511). For CloudWatch, the *retention lock* prevents shortening the retention period.

**Two-minute test** — your evidence pack should be readable by a SOC 2 auditor in under two minutes. If it takes longer, the pack is too long, not too thorough.

##### Self-Verification

- [ ] All four blocks are present and complete
- [ ] Every line names a specific artifact (file path / commit SHA / ticket ID / dashboard / log query)
- [ ] No line contains "tested manually" without an artifact reference
- [ ] Retention period and legal basis are stated
- [ ] Access control names a role or group, not "the team"

#### Carry forward

`05-evidence.md` is the Wide-path superpower artifact for this module. It composes with the artifacts from W1–W6 into a complete control package. The pack carries forward to **Module 1000** (Delivery / PM — status reporting) and **Module 1111** (Assembly Line — portfolio).

---

### Series superpower

By the end of K 9.W.6 you have produced seven artifacts that compose into one threat-model-to-evidence chain:

```
00-dfd.mmd
00-assets.md
01-threats.md
02-risks.xlsx
03-mitigation.md
04-verification-log.md
05-evidence.md
```

Each is short. None requires Security specialist knowledge. Together they are the artifact a delivery team owes to its Security partner — and to its future self when an incident lands.

> *"I built a risk-based plan and mitigated one critical risk end-to-end."*

This is what you carry forward.
