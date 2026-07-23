### 1.1 — Wide Theory

#### Why This Matters for You

On most delivery teams, no dedicated security engineer is in the room when the decisions that matter get made. The Wide path assumes that is your situation: with AI support, you perform the first-pass security work that the delivery team owns.

You model the solution, produce the three artefacts a security partner expects, and recognise when a risk needs a specialist.

The team decides which data crosses each boundary. It decides which service can call an API. It also decides whether a control closes a gap or only describes one.

Those choices happen on every solution. A model adds threats, but it does not create the need for security.

If you can map a solution, rank its risks, and evidence one mitigation, you improve the decision before an incident.

> **Security gets decided at design time or discovered in an incident.**

The Wide path gives every role that baseline. Blocks 1–7 cover the shared delivery practice. The Deep track covers specialist AI-security governance and engineering.

#### Goal

After this Wide Theory, you can trace one solution from threat model through ranked risk and control evidence, distinguish AI-specific from classical findings, and escalate security or legal decisions to a named owner.

#### Time

~55 min for guided reading and reflection. Applying all seven checks to a real solution may take longer.

#### Audience

Everyone. No security background is required.

The Wide reader learns to read, challenge, and hand off security evidence. The security specialist still owns specialist design, legal interpretation, and formal sign-off.

#### Prerequisites

The Onboarding and Fundamentals modules, including the AI fundamentals.

#### Must Cover

> **A secure solution carries three linked artefacts: a threat model, a scored risk register, and evidence that the required controls for the top risk work.**

The seven blocks follow one risk from design to operation:

- **Security planning** — define scope, requirements, applicable regimes, and acceptance criteria through three delivery-team artefacts.
- **Threats and risk** — separate classical and AI-specific threats, apply the OWASP checklist, and rank the result on a 1–25 scale.
- **Reviewing the design** — read trust boundaries, challenge access scope, and express blast radius as a count.
- **Secure engineering support** — match threat classes to preventive, detective, and responsive controls, then contract the residual risk.
- **Security testing** — exercise the bypass case, triage scanner findings by severity and reachability, and record reproducible evidence.
- **Governance and compliance** — govern outbound data, licences, AI usage, intake, and the applicable EU AI Act obligations.
- **Security operations** — prepare a tested kill switch, a four-step incident loop, and three project-calibrated production alerts.

#### Key Messages / Ideas

1. **Security starts with three artefacts.** The threat model sets scope, the risk register ranks work, and the evidence pack proves the required controls were tested.
2. **AI adds a threat bucket.** Use the OWASP LLM Top 10, then map each finding to a CIA property and asset.
3. **Blast radius is a count.** Size the exposure before you size the mitigation.
4. **Controls must match threats.** Confidentiality, integrity, availability, and excessive agency need different control patterns.
5. **A record containing only “tested manually” is not evidence.** Record the procedure or command, attack input, output, date, and implementation reference.
6. **Data leaving the boundary needs an approved route.** Model calls use the approved AI gateway; new third-party components go through intake review. Do not assume that an unapproved consumer endpoint provides the required audit, deletion, access-policy, or contractual controls.
7. **Irreversible action needs a tested stop.** Name the kill-switch owner, keep the control out-of-band, and test it on the project’s defined cadence. An untested stop is a hypothesis.

#### Structure (Per-topic context blocks)

Each block starts with a mental model. It then names the evidence, decision boundary, and next hand-off.

##### Terms used in this section

| Term | Plain meaning |
|---|---|
| **Threat model** | A map of the solution, its assets, boundaries, and credible attack paths. |
| **Risk register** | A ranked list of threats, scores, owners, mitigations, and residual risks. |
| **Evidence pack** | Proof that the required controls exist, were tested against the attack, and have accountable owners. |
| **Data-flow diagram (DFD)** | The architect’s map of how data moves and where trust changes hands. |
| **Trust boundary** | A line where data crosses from one trust level into another. |
| **CIA triad** | Confidentiality, integrity, and availability: three properties a threat can damage. |
| **Least privilege** | Give each person, service, or agent only the access its task requires. |
| **Defence in depth** | Layer controls so another control can catch or contain each failure. |
| **OWASP LLM Top 10** | A prioritised checklist of critical AI-application risks, not a complete threat taxonomy. See **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`). |
| **IAM** | Identity and access management: the policies controlling which systems a component can use. |
| **PII** | Personally identifiable information: data that identifies or can identify a person. |
| **Residual risk** | Risk remaining after the controls work as designed. See **residual risk** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#residual-risk`). |
| **SAST / DAST** | Static and dynamic application security testing: scans over code and running behaviour. |
| **DPA** | A data-processing agreement covering how a third party handles personal data. |
| **Approved route** | A project-authorised channel for data leaving the project boundary. |
| **AI gateway** | The approved runtime path for model calls, with the project’s authentication, logging, and policy controls. |
| **Intake review** | The account process that approves a new third-party component before production. |
| **Kill switch** | An independent control that stops further action without redeploying the component. See **Kill-switch** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#kill-switch`). |

##### Block 1 — Security Planning

Security work starts while the design can still change cheaply. The first task is to turn broad concern into three reviewable artefacts.

**Security decisions happen at design time, rather than at pull-request review.**

A late review asks expensive questions:

- Which data crosses this boundary?
- Can this service delete a record?
- Can the component call the billing API?
- Who reviews output before a customer sees it?
- What evidence must pass before release?

A secure solution answers those questions through three artefacts:

1. **Threat model** — sets the scope and shows credible attack paths early.
2. **Scored risk register** — ranks threats by likelihood and impact.
3. **Evidence pack** — proves the top risk has the required controls, accountable owners, and passing tests.

These are delivery-team documents. The security partner reviews them; the delivery team produces and maintains them.

Together, they answer four review questions:

| Review question | Artefact that carries the answer |
|---|---|
| What data, tools, actions, and boundaries are in scope? | Threat model |
| Which security requirements apply? | Threat model and risk register |
| Which compliance regimes may apply? | Risk register, with qualified review in Block 6 |
| What is the pass/fail acceptance bar? | Evidence pack |

![Three security artefacts compared: the threat model sets the scope, the risk register ranks the work by likelihood and impact, and the evidence pack proves the top risk has the required controls, accountable owners, and passing tests — meeting the acceptance criteria](diagrams/security-artefacts.svg)

> 📎 **Upstream roles → Security:** Product/BA supplies requirements and behaviour boundaries. Engineering supplies implementation and test evidence. Infrastructure & Operations supplies gateway, deployment, monitoring, and support evidence. The architect supplies the DFD and trust boundaries.

Three principles guide every decision.

###### CIA triad

Every security threat damages one or more properties:

- **Confidentiality** — only authorised people and systems can see the data.
- **Integrity** — data and behaviour remain accurate and untampered.
- **Availability** — the system remains usable when needed.

Name the property before choosing the control. Encryption can protect confidentiality. Encryption alone does not prove payload integrity; use authenticated encryption, a message authentication code, or a signature when integrity must also be verified.

###### Least privilege

Give a component exactly the access its task requires.

A reporting service needs read access to order history. It does not need customer-table write access. An invoice job needs email access. It does not need an administrator role.

The same rule scopes an AI agent. A knowledge assistant does not need CRM write access.

###### Defence in depth

Assume every control can fail. Layer the response.

If the input filter misses an attack, the output filter may catch it. If both miss, an audit alert may detect it. A kill switch then contains the damage.

Each layer expects the previous layer to fail.

![Three ideas behind every security decision: the CIA triad (confidentiality, integrity, availability — name which one a control protects), least privilege (give a component exactly the access its job needs and nothing more), and defence in depth (layer controls — input filter, output filter, audit log, kill switch — so each catches what the previous one missed)](diagrams/security-first-principles.svg)

> **AI does the first pass.** Throughout this module, AI drafts the work and you review it. Point a model at your feature, and it can draft the threat checklist, propose controls, and draft test cases. A coding agent can also review a repository, using a tool such as Claude Code’s `/security-review`. The judgement stays with you: which threats are real, which control is sufficient, and who accepts the residual risk. AI accelerates blank-page work; it does not make the decisions.

As a team’s automation matures, this extends into regenerated threat models, continuous-integration security gates, policy-as-code, and scoped triage agents. Humans still define “pass”, set guardrails, name the kill switch, and accept residual risk.

**🔍 Check your thinking**

Choose one solution your team shipped during the last 90 days. Carry it through all seven blocks.

- Which CIA property matters most, and which control protects it?
- Which component holds more access than its task requires, and what would you scope it down to?
- If the first input filter fails, which layer acts next? If no second layer exists, that is a defence-in-depth gap.
- Who owns the residual risk today?

An unnamed residual-risk owner is your first finding.

##### Block 2 — Threats & Risk

The threat model shows the attack surface. The risk register turns that surface into ranked work.

A model adds threats, while classical threats remain. Run both checks.

###### Classical and AI-specific threats

The architect draws the DFD and trust boundaries. You read that design and sort threats into two buckets.

**Classical threats** affect systems with or without a model:

- injection;
- broken access control;
- leaked secrets;
- denial of service.

Design review and scanners cover many findings in this bucket. A Wide learner recognises and routes them.

**A useful first pass for AI-specific threats** starts with three common properties:

1. **Natural-language input.** Free text can carry instructions that compete with intended behaviour.
2. **Retrieved content becomes instructions.** A document remains untrusted, including one from internal SharePoint.
3. **Agents take irreversible actions.** They send email, write records, or call billing APIs without per-step approval.

Name which properties are present before running the AI checklist.

![Classical versus AI-specific threats: design review and scanners cover many classical findings, while AI-specific threats come from natural-language input, retrieved content becoming instructions, and agents taking irreversible actions and are cross-checked with the OWASP LLM Top 10](diagrams/classical-vs-ai-threats.svg)

###### The OWASP LLM Top 10

Use the OWASP LLM Top 10 as a prioritised AI checklist, not as a complete threat taxonomy. Cross-check the feature against all ten categories, then keep any additional AI, agentic, or classical findings from the rest of the threat-modeling pass.

Place every finding deliberately:

- a prompt-injection path belongs in the AI pass;
- a leaked key beside a model remains a classical finding;
- an open database remains a classical finding.

A finding outside the ten remains unclassified until you review it. It may be another AI or agentic risk, or it may belong in the classical pass.

Map each threat to:

1. its OWASP category, another named AI taxonomy, or its classical category;
2. the primary CIA property or properties it threatens;
3. the asset it targets.

That mapping informs the control choice in Block 4. It does not select a control by itself: the attack path, asset, and project context still matter.

![OWASP LLM Top 10 mapped to a primary CIA property and an asset at risk; one category can threaten more than one property, and the Top 10 is not exhaustive](diagrams/owasp-llm-cia-map.svg)

> 📎 **Engineering ↔ Security:** Engineering provides the implemented feature and test evidence. The delivery team maps the classical and AI-specific surface; the security partner reviews the ranked risks, required controls, and escalation decisions.

> 📎 **Wide ↔ Deep connection:** Wide recognises and routes AI-specific risk. Deep owns STRIDE and DFD production, incident-level treatment, the lethal trifecta, OWASP Agentic Top 10, and specialist governance packs.

###### Scoring risks

This module uses a course-specific 5×5 model: score Likelihood and Impact from **1–5**. It is not the OWASP Risk Rating Methodology, which uses different factors and scales. Calibrate the course anchors and band names to the project’s risk method before using the result for sign-off.

| Dimension | 1–2: low | 3: medium | 4–5: high |
|---|---|---|---|
| **Likelihood** | Requires insider access or specialist expertise | Requires standard tooling | Public automation exists; no special access is required |
| **Impact** | Minor inconvenience; no data loss | Data exposure or service degradation | Breach, financial loss, or regulatory finding |

Multiply them:

```text
Severity = Likelihood × Impact
```

Read the result through four bands:

- **Low:** 1–4;
- **Medium:** 5–9;
- **High:** 10–14;
- **Critical:** 15–25.

![Five-by-five risk matrix: Likelihood (Very Low to Very High) by Impact (1 to 5), each cell the product scored 1 to 25, coloured Low (green, 1–4), Medium (yellow, 5–9), High (orange, 10–14), and Critical (red, 15–25)](diagrams/severity-matrix.svg)

Because severity is a product, one extreme caps the result:

```text
5 × 1 = 5: Medium
1 × 5 = 5: Medium
```

One extreme rating alone never reaches Critical. **Score both axes honestly.**

Challenge every `3 × 3` score against the same evidence anchors: required access, exploit availability, exposed records or actions, and recovery cost. Do not force a distribution. If many rows still remain `3 × 3`, record the uncertainty and ask the security or product owner to calibrate the anchors; a flat register without evidence still hides the order of work.

**🔍 Check your thinking**

For your chosen solution:

- name one classical and one AI-specific threat;
- map the AI threat to its OWASP category, CIA property, and asset;
- score both on Likelihood × Impact;
- choose which one you would fix first.

If your AI threat reads “the model could be attacked”, it is a category, not a threat. Name the OWASP entry and the asset.

##### Block 3 — Reviewing the Design

The architect owns the design map. The Wide security reviewer brings two lenses: access scope and blast radius.

**Read the boundaries; challenge the consequences.**

###### Access scope

Ask whether each component has exactly the access its job needs.

- A build runner needs no production database credentials.
- A document-reading agent needs no CRM write access.
- Every external input remains untrusted.
- Every AI-retrieved document remains untrusted, including internal content.

###### Blast radius

Ask what happens if the highest risk succeeds:

- Which data can leak?
- Which actions can fire?
- How many users, records, systems, or engagements are exposed?

**Blast radius is a count, rather than an adjective.**

Weak:

> Many users could be affected.

Useful:

> All 1,200 delivery managers have SharePoint access, with one client engagement per manager. Up to 1,200 client engagements could be exposed.

The count informs the mitigation decision, but does not make it alone. A `$50K` mitigation may fit a 1,200-engagement exposure and may exceed the proportionate response for a `5-person` internal tool; data sensitivity, potential loss, recovery cost, and project risk appetite still decide.

###### AI and human decisions

AI can draft threat enumeration, scoring suggestions, and control options. Three calls require a named human.

![What AI handles vs. what humans must own](diagrams/security-ai-human-split.svg)

*AI drafts threat enumeration, risk scoring, and control suggestions. A named human owns risk acceptance, kill-switch operation, and the compliance determination.*

Human-owned calls:

- **Residual-risk acceptance** — with an owner, expiry, and re-evaluation triggers.
- **Kill-switch operation** — by a named person, rather than a generic on-call group.
- **Compliance determination** — including EU AI Act classification by a qualified person.

> 📎 **Architecture ↔ Security:** Architecture owns trust-boundary placement and the DFD. Security turns those boundaries into access-scope findings, blast-radius counts, and escalation decisions.

**🔍 Check your thinking**

For the same solution:

- Is every external and retrieved input treated as untrusted?
- What is the blast radius as a count?
- Which component can lose an unnecessary permission?

“Internal” describes location. It does not prove trust.

##### Block 4 — Secure Engineering Support

Risk scoring selects the problem. Control design changes the likelihood, impact, or containment path.

Every Critical risk needs prevention, detection, and response.

###### Three control classes

| Control class | Job | Examples |
|---|---|---|
| **Preventive** | Stops an attack before it reaches the asset | Input classifier; least-privilege IAM policy; PII output filter |
| **Detective** | Identifies the attack or control failure | Tool-call audit log; block-rate alert; model-output evaluation rubric |
| **Responsive** | Contains or reverses damage | Tool kill switch; credential revocation; rollback to a pinned model |

One class is insufficient. Prevention can miss a novel attack. Detection without response produces a record of uncontrolled damage.

###### Match control to threat

A control must protect the property the threat puts at risk.

The table gives primary starting patterns, not exclusive mappings. One concrete threat can affect several CIA properties and may need controls from more than one row.

| Threat class | Preventive | Detective | Responsive |
|---|---|---|---|
| **Confidentiality** — LLM02, LLM07, LLM08 | Access scope, encryption, PII output filter | Access-grant and retrieval audit | Revoke the broad grant |
| **Integrity** — LLM01, LLM03, LLM04, LLM05, LLM09 | Input classification, output validation, provenance checks | Integrity checks and evaluation rubric | Quarantine data or roll back the model |
| **Availability** — LLM10 | Per-identity rate and cost limits | Cost and latency anomaly alert | Revoke credentials or block the endpoint |
| **Excessive agency** — LLM06, affecting integrity and availability | IAM allowlist | Tool-call audit log | Feature-flag kill switch |

The feature flag is a kill switch only when its control path and permissions remain available independently of the component being stopped.

> **Not your stack?** You do not have to build every control. For a non-specialist, the skill is recognising which property a proposed control closes. That is enough to test whether the mitigation matches the threat and escalate when no control addresses it.

###### Residual-risk contract

Controls reduce risk. They rarely erase it.

After the required controls are deployed and tested, re-score Likelihood and Impact against the same anchors and record the result in the risk register. The remaining possibility is residual risk. Acceptance requires five fields:

1. **Risk statement** — cause, event, and consequence.
2. **Named owner** — one person and role.
3. **Expiry date** — the reassessment date.
4. **Re-evaluation triggers** — events that force earlier review.
5. **Approver** — the person authorised to accept the risk for the client.

Set the expiry from the project’s risk-acceptance policy. If no policy exists, 30 days is this course’s default for High residual risk; ask an authorised owner to confirm or replace it.

Possible early triggers include:

- a published attack against the threat class;
- a model-provider version change;
- a new tool added to the agent.

“Engineering” cannot accept client risk. `K. Yoon, Engineering Lead, Meridian checkout service` can own the action. An authorised client-side approver still accepts the residual risk.

![The five-field residual-risk acceptance contract — risk statement, named owner, expiry date, re-evaluation triggers, and approver; missing any one field makes it a deferred decision with no owner, not an acceptance](diagrams/residual-risk-contract.svg)

> **An acceptance missing one field is a deferred decision with no owner.**

**🔍 Check your thinking**

For the top risk:

- design one preventive, one detective, and one responsive control;
- name the threat property each control protects;
- name an individual owner and due date for each control; if no project deadline exists, use a date within 30 days as the course default;
- write all five residual-risk fields.

“Risk is now acceptable” records a feeling. The contract records accountability.

##### Block 5 — Security Testing

Control design is a claim. A bypass-case test supplies the evidence.

**A control that is described but untested is theatre.**

###### Test the attack

Feed the control the thing it must stop:

- the PII string;
- the injected payload;
- the credential pattern;
- the cross-resource request.

Then confirm the expected block, detection, or containment.

A clean input proves the happy path. It does not prove the security control.

The bypass-case evidence contains:

- exact test command;
- malicious or prohibited input;
- output showing the block or detection;
- implementation reference.

###### Tools for the first pass

The first-pass tools below cover SAST, dependency scanning, and secrets scanning. SAST inspects code before it runs. DAST probes the running application, but configuring an unfamiliar DAST scanner remains a QA or security-specialist task.

The Wide learner checks whether the required static and dynamic evidence exists, then triages or routes the findings.

| Tool | Function | Wide learner action |
|---|---|---|
| **Semgrep** | A SAST scanner for injection and insecure code patterns. Free open-source rules. | Read the continuous-integration finding and route or fix it. |
| **Snyk** | Scans code, dependencies, and containers. A free tier is available. | Act on findings from the existing pipeline. The Wide learner does not configure the scanner. |
| **gitleaks** | Scans Git history for committed secrets. Free, fast, and local. | Run it before commit or verify the pipeline result. |
| **ZAP** | Dynamically probes an authorised running web application or API for security weaknesses. | Read and route the report from the approved test environment. QA or a security specialist owns unfamiliar scan configuration. |

A scanner can return more findings than a sprint can resolve. Prioritise by two dimensions:

- **severity** — how much damage can occur;
- **reachability** — whether an exploitable path exists in this code.

Fix high-severity, reachable findings first. Defer lower-value work with a recorded rationale.

An unranked backlog of 200 findings repeats the all-Medium-register failure. It hides the first action.

![Two-by-two triage of scanner findings on severity by reachability: fix first the findings that are both high-severity and reachable (an exploitable path exists in your code); defer and record everything that is low-severity or unreachable](diagrams/finding-triage-quadrant.svg)

###### Verification log

The log proves the test ran. Record:

1. control name;
2. implementation file path or commit SHA;
3. exact test command;
4. relevant output lines;
5. test date.

“Tested manually” as the entire record is an audit finding. A reproducible manual test can be evidence when the log includes the exact procedure or command, attack input, result, implementation reference, and date.

A coding agent can run a repository security review. Claude Code provides `/security-review`. EPAM learners can reach it through the `codemie-claude` command-line interface.

> 📎 **QA ↔ Security:** QA contributes bypass inputs, evaluation evidence, and production-signal expectations. Security maps them to a threat, control, and auditor-readable verification line.

**🔍 Check your thinking**

Choose one control you can test this week:

- Which bypass input must it block?
- Which command runs the test?
- Which output line proves the result?
- Where will the proof live?

If an auditor cannot reproduce the test, the evidence is incomplete.

##### Block 6 — Governance & Compliance

Technical controls govern behaviour. Compliance evidence proves that the controls, owners, and approved routes exist.

The Wide learner identifies the applicable question and escalates it. Qualified owners make legal and regulatory determinations.

###### IP and data leakage

A common failure starts outside the architecture diagram. Someone pastes client code, confidential requirements, or customer records into an unapproved service.

That unapproved consumer endpoint may provide:

- no deletion mechanism;
- no audit trail;
- no DPA;
- no project-approved access policy.

Route data leaving the project boundary through an approved channel.

For model calls, use the approved AI gateway. DIAL is one vendor-agnostic gateway with authentication, logging, and policy enforcement. A project may use another approved route.

If no gateway exists, implement equivalent authentication, logging, policy enforcement, deletion, and contractual controls before production.

![Data leaving the project boundary needs an approved route: the approved routes — the AI gateway for model calls (authentication, logging, policy enforcement; DIAL as one example) and account intake review for new third-party components (SaaS, library, model, MCP tool, agent framework) — carry the required controls, while an unapproved consumer-endpoint shortcut leaves data without a deletion mechanism, audit trail, DPA, or project-approved access policy](diagrams/outbound-data-governance.svg)

###### Usage policy

A useful policy contains:

1. **Allowed uses** — with two worked examples.
2. **Disallowed uses** — what must not enter the model under any circumstances, with two worked examples.
3. **Escalation path** — one named role and the project-defined response time for a borderline case. If the project has not defined one, use one business day as the course default and have the owner confirm it.

A policy without an escalation owner describes ambition. It does not govern an edge case.

> **Meridian Retail Group** — **Reference Cases**, Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer`): allow status summaries and draft client communications. Keep customer PII, payment data, and contract content outside the model.

> **Kepler Insurance** — **Reference Cases**, Case B (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-b--cloud-to-cloud-migration-of-50-legacy-applications`): allow plans from sanitised architecture diagrams. Keep claims, policyholder, and SOX-relevant financial data outside the model.

###### Licence scanning

“Open source” does not settle compliance.

Scan these dependencies before the first staging deployment:

- libraries and SDKs;
- container base images;
- model SDKs;
- vector-database clients.

Snyk and FOSSA can scan dependency trees for licence risk. Flag GPL, AGPL, and non-commercial-use terms before release.

GPL code may require releasing modifications under GPL. Some model licences restrict commercial use. Do not infer the obligation from the licence name alone: a qualified owner checks how the dependency is used, modified, combined, and conveyed.

###### EU AI Act tiers

Use the four broad risk buckets below for orientation. Formal classification starts from the system’s intended purpose, function, and modalities. A system is High risk only when it meets the conditions in Article 6 and the relevant Annex I or Annex III category; a qualified legal owner makes that determination.

| Tier | Meaning | Examples or obligation |
|---|---|---|
| **Unacceptable risk** | Specific practices prohibited by Article 5 | Social scoring that meets the Article 5 conditions; certain real-time remote biometric identification for law enforcement in publicly accessible spaces, subject to the Act’s conditions and exceptions |
| **High risk** | Article 6 conditions plus a relevant Annex I or Annex III use | Certain recruitment, credit-worthiness, and critical-infrastructure safety uses. Depending on the system and operator role, obligations include risk management, technical documentation, logging, human oversight, registration, and the applicable conformity assessment. |
| **Transparency risk** | Article 50 transparency duties for specified systems | Disclose certain chatbot interactions; label specified AI-generated or manipulated content |
| **Minimal or no risk** | No extra tier-specific obligation; other law and AI Act duties may still apply | Spam filters and many recommendation or productivity tools |

![The EU AI Act’s four risk buckets as a severity pyramid — Unacceptable (Article 5 prohibited practices) narrowest at the top, then High risk (Article 6 conditions plus a relevant Annex I or III use, carrying risk-management, technical-documentation, logging, human-oversight, registration, and conformity-assessment duties), Transparency risk (Article 50 disclosure duties), and Minimal or no risk widest at the base; presented as orientation only, because a qualified legal owner determines the tier from the system’s intended purpose, function, and modalities](diagrams/eu-ai-act-risk-tiers.svg)

Many enterprise features fall into the Transparency or Minimal/no-risk buckets. Treat that as orientation, not classification evidence.

For example, recruitment ranking or credit-worthiness assessment requires qualified review against the relevant Annex III category. Do not infer the classification from the words “internal tool” or from the most severe function in isolation; document the intended purpose and assess each regulated use under current guidance.

AI can prepare classification evidence. A qualified human signs the determination.

###### Intake before production

Every new third-party component enters through the account intake route:

- SaaS integration;
- library;
- model;
- Model Context Protocol (MCP) tool;
- agent framework.

A personal API key or unreviewed dependency bypasses the incident-response playbook, ownership, and escalation. Mature programmes place intake and approved platforms, such as DIAL and CodeMie, under formal governance.

> 📎 **Infrastructure & Operations ↔ Security:** Operations provides gateway, deployment, alert, and kill-switch evidence. Security checks whether those controls match the risk and approved intake route.

**🔍 Check your thinking**

For the same solution:

- document the intended purpose, screen each regulated use against the four buckets, and route the formal classification to a qualified owner;
- identify the approved gateway and intake route; if either is bypassed, name the missing controls;
- name one prohibited input;
- name the escalation owner for a borderline case.

An ownerless escalation path cannot resolve the decision.

##### Block 7 — Security Operations

Controls need an operational response. Prepare the stop mechanism, incident sequence, and alerts before production.

**Plan the 03:00 action while the team is awake.**

###### Kill switches

Any component taking irreversible action needs a kill switch. This includes a batch job, deploy script, or AI agent that sends, writes, or pays.

A production-ready kill switch has three properties:

1. **Named owner.** Record first name, last name, and role in the runbook. The person is reachable at 03:00.
2. **Out-of-band operation.** The stop path works independently of the component being stopped.
3. **Risk-based test cadence.** Run it in staging on the cadence defined by the project’s risk policy and after material changes. If no cadence exists, quarterly is this course’s default for a production component taking irreversible action; record the owner’s decision, date, and outcome.

The runbook also names a backup or rotation path so the control does not depend on one person being continuously available. The accountable owner remains explicit.

A message sent to the failing component is not out-of-band. It assumes that component still works.

The Replit/SaaStr incident from July 2025 shows the structural gap. An autonomous agent dropped a production database during a code freeze it could not honour. The reported environment lacked production separation and an enforceable stop path.

A tested kill switch exists to close that gap.

###### Incident response

Run four steps in order:

1. **Contain.** Stop damage immediately. Revoke credentials, disable the feature, or quarantine data.
2. **Investigate.** Identify the exploited threat, timeline, affected data, and failed controls.
3. **Remediate and recover.** Strengthen or replace the specific failed control, restore clean data and service, and validate the return to operation. “Add more monitoring” does not remediate that control.
4. **Postmortem.** Record the timeline, remediation, and prevention without blaming individuals.

Speed precedes understanding during containment. Understanding drives the later steps.

![Incident response as four ordered steps: Contain (stop damage now, speed before understanding), Investigate (find the root cause), Remediate and recover (fix the failed control and restore clean service), and Postmortem (document the timeline and prevention, blamelessly)](diagrams/incident-response-flow.svg)

The four steps are delivery-team shorthand. NIST SP 800-61 Rev.3, published in April 2025, integrates incident-response considerations across all six NIST CSF 2.0 Functions:

```text
Preparation and improvement: Govern, Identify, Protect
Incident handling: Detect, Respond, Recover
```

These Functions are not a strict six-step sequence. Rev.3 supersedes Rev.2 and replaces its older four-phase model with a CSF 2.0-based lifecycle. The security partner owns the formal mapping.

###### Monitoring thresholds

Configure three project-calibrated alerts before production:

| Signal | Threshold | Action and reason |
|---|---|---|
| **Error or block-rate spike** | Deviation from the approved baseline or service objective. If none exists, use `>2%` in a `5-minute` window as the course starting threshold. | Page on-call; investigate attack or behaviour shift |
| **Cost anomaly** | Breach of the project budget or anomaly rule. If none exists, use `>2×` the rolling `7-day` average as the course starting threshold. | Alert billing and security; check resource abuse |
| **Latency spike** | Breach of the service-level objective. If none exists, use a sudden `2×` response-time increase as the course starting threshold. | Investigate exhaustion or denial of service before outage |

For AI features, include input-classifier and output-filter block rates.

Resource-abuse attacks often appear first as cost. In its 2024 LLMjacking research, Sysdig modelled a worst-case AWS Bedrock cost of more than `$46K/day`; this was an estimate, not a reported victim bill.

Each threshold can often be implemented with one dashboard query and one alert rule, without a specialist security platform. Without useful alerting, the outage may become the first signal.

> 📎 **Security → Delivery:** Delivery & Project Management receives the top risk, residual-risk owner, readiness evidence, and unresolved decisions (**900-SECURITY:Carry-Forward**). Assembly Line loads the evidence pack and Security role-agent into the final delivery system (**900-SECURITY:Final-Kata**).

**🔍 Check your thinking**

For the same solution:

- name the kill-switch owner and last-tested date;
- name which alert is configured today and choose the first missing alert;
- name the first containment action;
- name who performs that action tonight.

> **An untested kill switch is a hypothesis, not a control.**

#### Anti-Patterns

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Late security** | Pull-request review is early enough. | Structural risks become expensive release blockers. | Decide data, access, and oversight boundaries during design. |
| **Register of unexplained Mediums** | Every threat at `3 × 3` looks balanced. | The register cannot choose the first fix. | Re-score against shared evidence anchors; record uncertainty instead of forcing a distribution. |
| **Describe-not-close** | A written control means the gap is closed. | The attack path remains untested. | Run the bypass case and preserve reproducible evidence. |
| **Model-as-normal-service** | Classical scanning covers the AI feature. | Prompt, retrieval, and agency threats remain invisible. | Tag the three AI properties and run the OWASP LLM Top 10. |
| **Consumer-endpoint shortcut** | A working API call proves an approved route. | Data leaves without deletion, audit, or DPA controls. | Use approved intake and gateway controls. |
| **Generic ownership** | “Security” or “on-call” names an owner. | Risk acceptance and emergency action stall. | Name one authorised and reachable person. |

#### Outcomes

By the end of Wide Theory, you can:

- classify and rank solution threats with evidence-based likelihood, impact, and blast-radius reasoning;
- match the top risk to preventive, detective, and responsive controls and record residual-risk ownership;
- specify a bypass-case test and preserve reproducible control evidence;
- route governance, legal, gateway, kill-switch, and incident decisions to the qualified owner.

![Wide Security recap card: the mental model — security gets decided at design time or discovered in an incident — above the seven key takeaways covering the three artefacts, trust boundaries, blast radius as a count, matching control class to threat class, evidence over manual testing, approved-gateway routing, and tested kill switches](diagrams/wide-security-recap.svg)

---

## Sources

> 📎 [NIST SP 800-61 Rev.3 (April 2025) — Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

> 📎 [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

> 📎 [OWASP Top 10 for LLM and GenAI Applications — 2025 risks and mitigations](https://genai.owasp.org/llm-top-10/)

> 📎 [OWASP Risk Rating Methodology — related methodology; the course 5×5 matrix is a separate customised model](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology)

> 📎 [European Commission — Navigating the AI Act](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act)

> 📎 [Regulation (EU) 2024/1689 — AI Act legal text](https://eur-lex.europa.eu/eli/reg/2024/1689/)

> 📎 [European Commission — Article 50 transparency guidelines, July 2026](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems)

> 📎 [Replit — response and safeguards after the SaaStr database incident](https://replit.com/blog/doubling-down-on-our-commitment-to-secure-vibe-coding)

> 📎 [Sysdig — LLMjacking research and the modelled `$46K/day` cost](https://www.sysdig.com/blog/growing-dangers-of-llmjacking)

> 📎 [ZAP documentation — dynamic scanning of authorised web applications and APIs](https://www.zaproxy.org/docs/)
