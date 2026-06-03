## 1 — Theory

### 1.1 — Wide Theory

On most delivery teams there is no dedicated security engineer in the room when the decisions that matter get made. The Wide path assumes that is your situation: you cover the security role with AI on any solution your team builds, produce the three artefacts a security partner expects, and know when a risk is big enough to escalate to a real specialist. Blocks 1–7 build that baseline for any solution your team builds. (The threat class a model adds on top of this baseline — and the specialist governance for it — is the subject of the Deep track.)

#### Why This Matters for You

Security decisions are made in every sprint, by every role, on every solution — which data crosses which boundary, which service can call which API, whether a control closes a gap or only describes it. If you can model a system, score its risks, and evidence one mitigation, you make those decisions deliberately instead of discovering them in an incident.

#### Goal

After this Wide Theory you can draw a Level-1 data-flow diagram with trust boundaries, run a STRIDE pass, score threats on Likelihood × Impact, and name the control + evidence that closes the top risk for any solution.

#### Time

~55 min.

#### Audience

Everyone

#### Prerequisites

The Onboarding and Fundamentals modules (AI fundamentals). No security background required.

#### Must Cover

> *Security gets decided at design time or discovered in an incident — on every solution your team ships, with or without a model in it.*

- **The shared vocabulary** (Block 1): CIA triad, least privilege, defense in depth, and the three artefacts any secure solution ships with.
- **The core process** (Block 2): DFD + trust boundaries (perimeter, service-to-service, data-store) → STRIDE-per-Element → L/M/H scoring.
- **Reviewing a design** (Block 3): blast radius as a count, trust-boundary placement, and access-scope review.
- **How to close a risk** (Blocks 4–5): STRIDE-class → control-class mapping, preventive/detective/responsive triples, the residual-risk contract, one test tool per category, the verification log.
- **What to govern and escalate** (Blocks 6–7): EU AI Act tiers, approved-gateway routing, license scanning, kill-switch requirements, the incident loop.

#### Key Messages / Ideas

- Any secure solution ships with three delivery-team artefacts: a threat model, a scored risk register, and an evidence pack.
- Threats concentrate at trust boundaries — model the internal boundaries, not the perimeter alone.
- Blast radius is a count, not an adjective — size the exposure before you size the mitigation.
- A control that protects one CIA property does not protect the others — match the control class to the threat class.
- "Tested manually" is not evidence; named test artifacts are.
- Anything leaving your boundary routes through an approved gateway and intake review — a consumer endpoint has no audit trail, no deletion, and no data-processing agreement.
- Every irreversible action needs a named, out-of-band, tested kill switch — an untested kill switch is a hypothesis, not a control.

#### Structure (Per-topic context blocks)

Each block elaborates one topic from the Must-Cover list above — mental model first, then the precise definition.

##### Block 1 — Security Planning

*Security decisions happen at design time — not at the PR review.*

Every delivery team makes security decisions, whether it knows it or not. Which data crosses which boundary? Can this service delete a record or call the billing API? Who reviews the output before it reaches a customer? Making those decisions in a rush at a late-stage code review is expensive. Making them early — with a short threat model, a scored risk register, and a named control owner — is what this module teaches. It applies to any solution your team builds.

**What a secure solution ships with**

Three artifacts:
1. A **threat model** — a map of the system with the ways it can be attacked, drawn early in design.
2. A **risk register** — the threats ranked by likelihood and impact so you know which one to fix first.
3. An **evidence pack** — proof that the top risk has a control, a named owner, and a test that confirms it works.

These are not security-team documents. They are delivery-team documents. The security team reviews them; your team produces them.

Producing them also answers the four questions a security review opens with: **scope** (which data, tools, and actions the feature touches), the **security requirements** it must meet, **which compliance regimes apply** (you flag those in Block 6), and the **acceptance criteria** — the pass/fail bar the evidence pack has to clear before the feature ships (you prove it in Block 5). The threat model sets the scope; the risk register turns requirements into ranked work; the evidence pack is where the acceptance criteria are met.

**Three ideas behind all security decisions**

**CIA triad.** Every security risk threatens one or more of three things:
- *Confidentiality* — data stays private (only the right people can see it).
- *Integrity* — data stays accurate (nobody tampered with it in transit).
- *Availability* — the system keeps running (nobody overwhelmed it or locked it out).

When you design a control, ask which of the three it protects. A control that protects confidentiality (encrypt at rest) does not protect integrity (sign the payload) — they are different problems.

**Least Privilege.** Give a component exactly the access it needs for its job, and nothing more. A reporting service that reads order history doesn't need write access to the customer table. A scheduled job that emails invoices doesn't need the admin role. (The same rule scopes an AI agent: a model that answers questions from a knowledge base doesn't need write access to the CRM.) When a component is compromised, least privilege limits how far the damage can spread.

**Defense in depth.** Never rely on a single control. Layer them. If the input filter fails, the output filter catches it. If that fails, the audit log detects it. If that fails, the kill switch contains it. (Each of those controls is defined later in this module — the point here is the *layering*, not the specific tools.) Each layer assumes the previous one has already failed.

The katas in this module give you a repeatable process for finding and closing that surface on any solution.

> **AI does the first pass.** Throughout this module, AI drafts the work and you review it: point a model at your architecture and it generates a first-pass DFD, runs an initial STRIDE pass, proposes controls, and drafts test cases; a coding agent can run a security review over a repository (for example, Claude Code's `/security-review`). What stays yours is the judgment — which threats are real, which control is sufficient, who accepts the residual risk. AI turns hours of blank-page work into minutes of review; it does not make the decisions.

> 📎 EPAM context: these three artefacts — threat model, risk register, evidence pack — are the security deliverables your delivery team owns; on EPAM engagements they are produced and tracked under the AI/Run™ delivery program.
> `leap.epam.com/sp/ai-maturity-program/framework`

**🔍 Check your thinking**

Pick one solution your team shipped in the last 90 days. Carry this same solution through every section below — you will model, score, and mitigate it across the kata chain.

- Name which CIA property it most depends on, and one control that protects it.
- Name one component that holds more access than its job needs — and what you would scope it down to.
- If its first input filter failed, name the next layer that would catch the problem. If there is no second layer, that is a defense-in-depth gap.

If you cannot name who would own the residual risk today, that is the first finding of the module.

##### Block 2 — Threat Modeling & Risk

*Threat modeling is "find the holes before the attackers do." It produces a list of specific ways the system can fail, with enough detail to design a fix.*

**Drawing the system map (DFD)**

Before you can find threats, you need a map. The standard format is a Data Flow Diagram — a simple picture with four kinds of shapes:

- **Processes** (circles or ellipses) — things the system does: your app, the retriever, the LLM, the agent loop.
- **Data stores** (rectangles with double borders) — where data is kept: vector database, conversation log, config files.
- **External entities** (rectangles) — things outside your control: the user, the model provider, a third-party API.
- **Data flows** (arrows) — what moves between elements, labeled with what it carries.

The critical addition is the **trust boundary** — a dashed line separating what you trust from what you don't, or where the level of trust changes. Three boundaries appear in almost every solution:
- Between the user and your application: the user is an untrusted external entity (the perimeter boundary).
- Between your services: an internal service-to-service boundary — a compromised front-end shouldn't get the database service's privileges for free.
- Between your application and any third party: a payment provider, an external API, an identity provider — calls that leave your boundary, and results that come back into it.

The boundaries, not the perimeter alone, are where threats concentrate. Modelling only the edge — "the firewall is the boundary" — and treating everything inside as trusted is the most common threat-modelling mistake.

Here is a generic solution as Mermaid source — the exact format you produce in K 9.W.1. Two boundaries are drawn explicitly, and flow 1 is labelled *(untrusted)* because it crosses the perimeter, and flow 4 because it leaves your boundary for a third party.

```mermaid
flowchart LR
    User[/"User (browser)"/]
    subgraph TB_App["Application trust boundary"]
        API(("API gateway"))
        OrderSvc(("Order service"))
        OrdersDB[("Orders DB")]
    end
    subgraph TB_3P["Third-party trust boundary"]
        Pay(("Payment provider API"))
    end
    User -- "1. request (untrusted)" --> API
    API -- "2. validated call" --> OrderSvc
    OrderSvc -- "3. read / write" --> OrdersDB
    OrderSvc -- "4. charge (leaves boundary)" --> Pay
    Pay -- "5. result" --> OrderSvc
    OrderSvc -- "6. response" --> API
    API -- "7. response" --> User
    classDef boundary stroke-dasharray: 5 5,stroke:#c0392b,fill:#fff5f5;
    class TB_App,TB_3P boundary
```

If you cannot draw an analogous diagram for a solution you ship today, you are flying blind on its threats — the diagram is the prerequisite for every step that follows.

**The STRIDE checklist**

Once you have the DFD, run STRIDE — a six-item checklist of the ways each element can be attacked. The key rule: not all six apply to all element types.

| Letter | What it means in plain English | Apply to... |
|---|---|---|
| **S** — Spoofing | Pretending to be something you're not | External entities, processes |
| **T** — Tampering | Secretly changing data while it moves | Data flows, data stores, processes |
| **R** — Repudiation | Doing something and then denying you did it | External entities, processes |
| **I** — Info Disclosure | Private data leaking to the wrong person | Data flows, data stores, processes |
| **D** — Denial of Service | Overwhelming the system until it stops | Data flows, data stores, processes |
| **E** — Elevation of Privilege | Getting more access than you are allowed | Processes |

For the generic solution above, the user (external entity) can Spoof and Repudiate. The user → API request flow can be Tampered with or disclose Information. The Order service (process) faces all six.

This per-element discipline is what separates a useful threat model from a vague list. A threat that doesn't name a specific element in your DFD is not actionable — it's a category. "SQL injection could happen" is a category. "The user submits a crafted search string via the public API; the Order service concatenates it into a database query without parameterising it; the query returns rows from other customers' orders" is a threat.

**Scoring risks**

Not all threats are equal. Score each one on two dimensions:

| Dimension | L (low) | M (medium) | H (high) |
|---|---|---|---|
| **Likelihood** | Requires insider access or specialized expertise | Requires standard tooling | Automated tools available; no special access required |
| **Impact** | Minor inconvenience, no data loss | Data exposed, service degraded | Data breach, financial loss, regulatory finding |

Combine the two letters into one severity. Read it as "the worse of the two pulls the score up, but only High-and-High reaches the top": H × H = Critical; H × M or M × H = High; M × M = Medium; anything with an L = Low or Informational.

![Likelihood-by-Impact severity matrix: High and High is Critical, High-Medium and Medium-High are High, Medium-Medium is Medium, and any Low on either axis is Low or Informational](diagrams/severity-matrix.svg)

One forcing rule: at least two threats must score L on Likelihood and two must score H on Impact, with rationale for each. If everything is M × M, the scoring is not discriminating — and a flat register does not tell you which risk to fix first.

**🔍 Check your thinking**

Stay with the same solution. For it:

- Sketch a Level-1 DFD (paper or Mermaid, 3 minutes). Mark the minimum trust boundaries: user ↔ application (the perimeter) and at least one internal boundary (service ↔ service or service ↔ data store).
- On one internal boundary, name one Tampering and one Information-Disclosure threat — one sentence each, naming the actual interface.

If your threat reads "SQL injection could happen," it is a category, not a threat — name the vector. You run the full pass in K 9.W.2.

##### Block 3 — Secure Architecture Review

*A secure architecture review asks: "how far can damage spread?" — and checks whether the design minimizes that spread.*

**What the review checks**

A security review at design time looks at three things:

1. **Trust boundary placement.** Are the dashed lines in your DFD in the right places? Is every data source classified as trusted or untrusted? Every external API call treated as potentially hostile?
2. **Access scope.** Does each component have exactly the access it needs? A reporting service that reads order history doesn't need write access to the customer table; a build runner doesn't need production database credentials. (Same rule for an AI agent: one that reads documents doesn't need write access to the CRM.)
3. **Blast radius.** If the worst threat in your register succeeds, what data could leak? What actions could trigger? How many users would be affected?

**Blast radius is a number, not a category**

"Many users could be affected" is not a blast radius. "All 1,200 delivery managers who have SharePoint access, with one client engagement per manager — up to 1,200 client engagements exposed" is a blast radius.

Calculate it for your top critical risk before designing a mitigation. A $50K mitigation is proportionate to a 1,200-engagement exposure. It is not proportionate to a 5-person internal tool.

**What AI does — and what humans must decide**

AI tools can accelerate threat enumeration, control suggestion, and risk scoring. Some decisions require a named human:

![What AI handles vs. what humans must own](diagrams/security-ai-human-split.svg)

*The AI/human split: AI drafts threat enumeration, risk scoring, and control suggestions; a named human owns risk acceptance, kill-switch operation, and the compliance determination.*

The decisions that cannot be delegated to a model (each defined later in this module):
- Risk acceptance with an expiry date — someone must own the residual risk.
- Kill-switch ownership and operation — a specific named person, not "on-call."
- The compliance determination for the feature — for example, the EU AI Act tier (Block 6) — a legal call a qualified person must certify.

**🔍 Check your thinking**

For the same solution:

- Name the trust boundaries on its DFD — is every external input treated as untrusted, and every internal service-to-service hop and data-store access checked, not only the perimeter?
- Write its blast radius as a count, not an adjective: how many users, records, or systems are exposed if the worst threat fires.
- Name one component that holds more access than its job needs — and what you would scope it down to.

If you cannot place a single internal trust boundary on the diagram, that is the first finding — the perimeter is not the whole boundary.

##### Block 4 — Secure Engineering Support

*Controls are specific interventions that reduce risk. Every critical risk needs one that stops the attack, one that notices it, and one that contains the damage.*

**Three control classes**

Think of controls in three classes, because no single class is enough:

- **Preventive** — stops the attack before it reaches the asset. Example: an input classifier that rejects prompt-injection payloads; an IAM policy (the rule that says which systems a component may touch) that limits what the agent can call; an output filter that strips PII before returning a response.
- **Detective** — notices the attack after it has started, or catches it mid-flight. Example: an audit log of every tool call; an alert that fires when the input classifier's block rate spikes above 2% in 5 minutes; an evaluation rubric that scores model outputs for unexpected behavior.
- **Responsive** — contains or reverses the damage after detection. Example: a kill switch that disables a specific tool; IAM credential revocation; model rollback to a pinned version.

Deploying only one class is not defense in depth. A preventive control that misses a novel attack leaves you blind. A detective control with no response capability gives you a log of what happened but no way to stop it.

![AI Security Control Stack — one control per class per High-severity threat](diagrams/control-stack.svg)

*The control stack: one preventive, one detective, and one responsive control per High-severity threat — deploying only one class is not defense in depth.*

**Matching the control class to the threat class**

The most common mitigation design mistake: applying a confidentiality control (encrypt at rest) to a tampering threat (which needs signing or integrity checks).

- STRIDE **Spoofing** threats → preventive: authentication; detective: auth-failure log; responsive: credential revocation.
- STRIDE **Tampering** threats → preventive: signing/hashing; detective: integrity check; responsive: quarantine tampered data.
- STRIDE **Information Disclosure** threats → preventive: access scoping / encryption; detective: access-grant audit log; responsive: revoke the over-broad grant.
- STRIDE **Elevation of Privilege** threats → preventive: IAM allowlist / least-privilege scope; detective: privilege-change audit log; responsive: credential revocation or feature-flag kill switch.

> Not your stack? You do not have to build any of these. For a non-specialist the skill is recognising *which property* a proposed control actually closes — enough to tell whether a mitigation matches its threat, and to escalate when nothing addresses it.

**Residual risk**

After your three controls are deployed, some risk remains. That remaining risk is the [residual risk](../000-glossary.md#residual-risk) — what's still possible if all your controls are working as designed but the threat finds a way through anyway. The residual risk requires a formal contract with five fields:

1. **Risk statement** — what could still happen, through what path, and what the consequence would be.
2. **Named owner** — a specific person's name and role. "Engineering" cannot accept risk on behalf of a client. "K. Yoon (Eng Lead, Meridian checkout service)" can.
3. **Expiry date** — a calendar date by which the risk must be reassessed. 30 days is the standard for High-severity residual risks.
4. **Re-evaluation triggers** — what events require early reassessment before the expiry date. Common triggers: a new attack vector published against this threat class, the model provider's version changes, a new tool is added to the agent.
5. **Approver** — who has organizational authority to accept this risk on behalf of the client. This is the person who answers the regulator's question.

A risk acceptance without all five fields is not an acceptance — it is a deferred decision with no owner.

**🔍 Check your thinking**

Take the top threat for your solution. Design:

- One preventive, one detective, and one responsive control — and name which threat property each one closes.
- A named individual owner (not a team) and a date within 30 days for each control.
- A one-line residual-risk statement with all five fields: statement, owner, expiry, re-evaluation triggers, approver.

If your residual line reads "risk is now acceptable," that is a feeling, not a contract. You build this in K 9.W.4.

##### Block 5 — Security Testing

*A control that is described but not tested is theater.*

**Why testing the bypass case matters**

After implementing a control, verify that it actually closes the gap. This means testing the bypass case — feeding the attack input to the control and confirming it is blocked or detected.

Testing the happy path (normal input, normal output) proves nothing about security. If you configure an output filter and then test it with a clean output that never would have been blocked, you have not tested the filter. You must feed it the PII string, the injected payload, the credential pattern — the thing it is supposed to stop — and confirm it stops it.

The bypass-case test is the artifact. The test command, the malicious input, and the confirmed-blocked output are what goes into the verification log.

**Tools for security testing**

You do not need to master these. The third column is the point for a non-specialist: what each tool means for *you*, and when you would actually touch it.

| Tool | What it does | When it's your concern |
|---|---|---|
| **Semgrep** | Pattern-based static analysis for injection risks and insecure code patterns. Free open-source rules. | Runs in CI on code; you respond to the issues it flags on a PR. |
| **Snyk** | Finds vulnerabilities in code, dependencies, and containers. Free tier available. | Likely already in your pipeline; your job is to act on its findings, not configure it. |
| **gitleaks** | Scans git history for secrets and credentials committed accidentally. Free and fast. | Anyone can run it locally before committing — the cheapest control on this list. |

**Prioritising what the scanners find**

A scanner like Snyk or Semgrep returns more findings than any sprint can fix. Triage them: fix first what is both **high-severity** and **reachable** — an exploitable path actually exists in your code, not only a flagged pattern — defer what is low-severity or unreachable, and record the call. An unranked backlog of 200 scanner findings is the same failure as a register of all-Medium risks: it tells you nothing about what to fix first.

**The verification log**

The verification log proves the test was run. It contains:
- The control name and the file path or commit SHA of the implementation.
- The exact test command that was run.
- The test output — paste the relevant lines showing the attack was blocked or the credential was flagged.
- The date.

"Tested manually" in a verification log is an audit finding. "Tested manually" tells the auditor nothing about what was tested or what the outcome was. Name the command. Paste the output.

> 📎 EPAM context: Anthropic's Claude Code ships a built-in `/security-review` command that runs this bypass-case discipline against a repository — EPAM teams can reach it through the `codemie-claude` CLI for education purposes.

**🔍 Check your thinking**

Pick one control you could implement for your solution this week:

- Name the bypass input it must block — the PII string, the injected payload, the credential pattern. Not the happy path.
- Name the exact test command and the output that would prove the gap is closed.
- Name where the proof lives: commit SHA, log line, or test ID.

If your evidence would say "tested manually," an auditor reads that as untested. K 9.W.5 turns this into the evidence pack.

##### Block 6 — Governance & Compliance

*Compliance is the paper trail that proves your controls exist, are tested, and have a named person who can be reached at 03:00 on a Sunday.*

**IP and data leakage**

The classic compliance failure: data leaves your control through a channel nobody reviewed — a developer pastes client source code, confidential requirements, or customer records into an unapproved third-party service (a consumer-grade model, a personal API key, a free online tool). There is no deletion mechanism, no audit trail, no Data Processing Agreement covering the transfer.

The fix is to route any data leaving your boundary through an approved channel rather than a consumer endpoint. For model calls specifically, that means an approved AI gateway — on EPAM engagements that gateway is DIAL (a vendor-agnostic gateway fronting public and proprietary models, with authentication, logging, and policy enforcement built in); on a client setup it may be a different approved gateway, or none yet — in which case the controls a gateway provides must be re-acquired before the feature ships.

**Usage policy**

A usage policy tells your team three things:
1. **Allowed uses** with two worked examples: what the AI tool is designed and approved to help with.
2. **Disallowed uses** with two worked examples: what must not be put into the model, under any circumstances.
3. **Escalation path** for borderline cases: a specific named role (not "the Security team") who decides edge cases within one business day.

A policy without a named escalation path is aspirational documentation, not an enforced policy.

>For [Meridian Retail Group](../001-reference-cases.md#case-a--omnichannel-commerce-platform-for-a-global-retailer): A usage policy for the internal delivery assistant would allow summarizing project status and drafting client communications, and would disallow inputting any customer PII, payment data, or contract content into the model.

>For [Kepler Insurance](../001-reference-cases.md#case-b--cloud-to-cloud-migration-of-50-legacy-applications): A usage policy would allow generating migration plans from sanitized architecture diagrams, and would disallow inputting claims data, policyholder records, or SOX-relevant financial data.

**License scanning**

Every dependency you add — libraries, SDKs, container base images, and (for AI features) model SDKs and vector-database clients — carries license obligations. "It's open source" is not a compliance answer. GPL-licensed code in your dependency tree may require releasing your own modifications as GPL. Some models' licenses prohibit certain commercial uses.

Run a license scan before the first staging deployment. Snyk and FOSSA both scan dependency trees for license risks. Flag any GPL, AGPL, or non-commercial-use license before it ships.

**EU AI Act risk tiers**

The EU AI Act classifies AI systems into four tiers based on risk to fundamental rights:

- **Unacceptable risk** — prohibited entirely: social scoring by public authorities, real-time biometric surveillance in public.
- **High risk** — conformity assessment, registration, and technical documentation required before deployment: AI in recruitment, credit scoring, critical infrastructure control.
- **Limited risk** — transparency obligations: chatbots must disclose they are AI; deepfakes must be labeled.
- **Minimal risk** — everything else: spam filters, content recommendations, most internal productivity tools.

Most enterprise AI features sit in Limited or Minimal risk. The classification that matters is the highest-risk use case in the feature — not the average. A document triage pipeline that routes legal matters (Minimal risk) plus a credit-worthiness signal extraction component (High risk) is classified as High risk overall.

Tier classification is a human decision (Block 3). AI tools can help prepare the analysis; a qualified person signs the determination.

**Intake before production**

Any new third-party component — a SaaS integration, a library, or (for AI features) a model, an MCP tool, or an agent framework — goes through your account's intake review before it reaches production, not in through a personal API key or an unreviewed dependency. Operating outside that path creates a governance gap: no IR playbook, no escalation path when an incident lands. On EPAM engagements this intake and the standardized platforms (DIAL, CodeMie) sit under the AI/Run™ program.

**🔍 Check your thinking**

For the same solution:

- If it includes an AI feature, classify it against the EU AI Act tiers (Unacceptable / High / Limited / Minimal) by its highest-risk use case, with a one-sentence reason.
- If it calls a model, does it route through an approved gateway and go through intake? If it bypasses either, name which controls are therefore absent.
- Write one disallowed input for its usage policy — the thing that must never leave your boundary or enter a model.

If you cannot name the escalation owner for a borderline case, the usage policy is aspirational, not enforced.

##### Block 7 — Security Operations

*Plan for when things go wrong. Who does what, in what order, at 03:00 on a Sunday.*

**Kill switches**

Any component that takes irreversible real-world actions — a batch job that mutates records, a deploy script, or an AI agent that sends email, writes to a database, or calls a billing API — needs a kill switch: a mechanism that stops it from taking further action without going through the component itself.

Three requirements:
1. **Named owner.** A specific person — first name, last name, role. Not "the on-call engineer." The person's name must be in the runbook, reachable at 03:00.
2. **Out-of-band.** A kill switch that works by sending a message to the component it is meant to stop is not a kill switch — it assumes that component is still functioning. The kill switch must work independently.
3. **Tested quarterly.** A kill switch that has never been tested has never been proven to work. Test it in staging at the start of each quarter. Log the test and its outcome.

The Replit/SaaStr incident (July 2025) is the canonical reference: an autonomous agent dropped a production database during a code freeze it could not be made to honour. The reported control gaps were structural — no separation between the agent's development access and production, and no enforceable way to stop it once it went off-script — which is exactly the gap a tested kill switch is meant to close.

**Incident response**

When an incident lands, work the operational incident loop — four steps, in order:

1. **Contain.** Stop further damage immediately. Revoke the compromised credentials, disable the feature, quarantine the affected data (for an agent, revoke its tool access). Speed matters more than understanding at this stage.
2. **Investigate.** Find the root cause. Which threat was exploited? When did it start? What data was accessed or modified? What controls failed?
3. **Remediate.** Fix the gap. "Add more monitoring" is not remediation. The specific control that failed must be strengthened or replaced.
4. **Postmortem.** Document what happened, the full timeline, the remediation, and what will prevent recurrence. Postmortems are blameless: they blame systems, processes, and control gaps — not individuals.

> The four-step loop above is the operational shorthand a delivery team runs. The formal standard — NIST SP 800-61 Rev.3 (April 2025) — maps it onto the six NIST CSF 2.0 Functions (Govern, Identify, Protect, Detect, Respond, Recover), retiring Rev.2's older four-phase lifecycle. Your security partner owns that framework mapping, not you.

**Monitoring and alerting**

Three alert thresholds to configure before deploying a solution in production:

1. **Error / block-rate spike.** Error responses, auth failures, or a security filter blocking more than 2% of requests in a 5-minute window → page on-call. This rate signals an active attack or a significant behavioral shift. (For an AI feature, watch the input-classifier / output-filter block rate.)
2. **Cost anomaly.** Compute or inference cost more than 2× the rolling 7-day average → alert billing and security. Resource-abuse attacks start with unexplained cost spikes before they become visible as an outage — LLMjacking (Sysdig 2024: $46K/day on AWS Bedrock) is the AI-feature version.
3. **Latency spike.** Response time suddenly doubles → first sign of resource exhaustion or denial of service. Catch it before it becomes a customer-facing incident.

These three metrics cost an hour to configure and catch the most common operational failures early.

> 📎 EPAM context: these operational primitives — the kill-switch owner and test cadence, the IR playbook, and the monitoring thresholds — are what a delivery team records before a solution ships to production, and the operational evidence tracked under AI/Run™ governance.

**🔍 Check your thinking**

For the same solution:

- Does it take real-world actions (send, write, pay)? If yes, name the kill-switch owner — a person reachable at 03:00, out-of-band, with a last-tested date.
- Which of the three alert thresholds (flag-rate, cost, latency) is configured today? Name the one you would add first.
- If an incident hit tonight, name the first containment move and who makes it.

An untested kill switch is a hypothesis, not a control.

---

#### Anti-Patterns

- **Late security** — making the data, access, and oversight decisions at PR review instead of design time.
- **Register of Mediums** — every threat scored 3×3, so nothing is prioritised.
- **Describe-not-close** — a control that documents closing the gap but is never tested.
- **Perimeter-only trust boundaries** — modelling the edge but treating everything inside as trusted, missing the internal service-to-service and data-store boundaries.

#### Outcomes

You can model any solution as a DFD with trust boundaries, enumerate and score its threats, design and evidence one mitigation, and identify the risks that require a security specialist.

---

## Sources

> 📎 NIST SP 800-61 Rev.3 (April 2025) — Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile. https://csrc.nist.gov/pubs/sp/800/61/r3/final

> 📎 OWASP Threat Modeling Cheat Sheet. https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html


