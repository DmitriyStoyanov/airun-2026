---
type: module-summary
module: 900-security
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800]
time_minutes: 55
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 900 — Security · Wide Summary

## In a nutshell

Two teams ship the same feature. One decided early which data crosses which boundary, which service can call which API, and who owns the leftover risk; the other discovered all three during an incident. This Wide track teaches the first habit: **security gets decided at design time or discovered in an incident — on every solution your team ships, with or without a model in it.** It sits late in the program, after Engineering, QA, Data, and Infrastructure. It's for every role, because on most features the security work happens before any specialist is in the room. You learn to model a system, score its risks, and evidence one mitigation — not to replace a security specialist, but to know when to call one.

## Role Context

- **Who it's for.** Everyone — on most features the security work happens before any specialist is in the room (engineers, PMs, architects, QA, data, infra).
- **What the role does.** The security owner models the system and inventories its assets, enumerates threats (classical and AI-specific), scores them, designs preventive/detective/responsive controls, verifies they work, and governs access scope and kill-switches.
- **Where it sits.** Late in the SDLC, downstream of Architecture, Engineering, and Infrastructure. It receives the architect's trust boundaries and the team's solution, and hands back a threat model, a scored risk register, and an evidence pack the delivery and governance functions act on.
- **What they don't own.** The architect draws the trust boundaries and the data-flow diagram; you read them and bring the access-scope and blast-radius lens — you don't draw the boundaries yourself.
- **The L2 → L3 shift.** The L2 owner writes the threat model and evidence pack by hand with AI drafting the first pass; the L3 owner restructures it as a system — the model regenerates from the architecture on every change, checks run as a CI gate, guardrails are declared as code, and a scoped agent triages findings, while the human specifies the agent, defines what "pass" means, and accepts the residual risk.

## Why this matters for you

Security decisions are made in every sprint, by every role, on every solution — which data crosses which boundary, which service can call which API, whether a control closes a gap or only describes it. If you can model a system, score its risks, and evidence one mitigation, you make those decisions deliberately instead of discovering them in an incident. You won't replace a security specialist, but you will know when a risk is big enough to escalate to one.

![Same security decision made two ways: at design time it costs a line in the risk register, with a named owner and the AI surface checked against the OWASP LLM Top 10; discovered in an incident it costs a breach and an audit finding, with no owner named in advance and the exposure found only after the data left.](diagrams/wide-summary-design-time-vs-incident.svg)

## Topic recap

The track runs in seven short blocks — here's each in brief.

- **Security Planning (Block 1).** Every secure solution ships with three artefacts: a threat model (the map of how it can be attacked), a scored risk register (threats ranked so you know which to fix first), and an evidence pack (proof the top risk has a control, a named owner, and a passing test). Three first principles frame every decision — the CIA triad (confidentiality, integrity, availability — name which one a control protects), least privilege (give a component only the access its job needs), and defense in depth (layer controls so each catches what the last missed). These are delivery-team documents the security team reviews, not security-team documents.
- **Threats & Risk (Block 2).** Threats split into two buckets: classical ones every system has had for decades (injection, leaked secrets, denial of service), caught by scanners and design review, and AI-specific ones a model adds, which a classical scanner won't see. For the AI bucket you run the OWASP LLM Top 10 checklist rather than inventing threats from a blank page, mapping each to a CIA property and the asset it targets. Then score every threat on Likelihood × Impact (1–5 each, a 1–25 product) so a flat "all-Medium" register can't hide which risk to fix first.
- **Reviewing the Design (Block 3).** The architect draws the trust boundaries and data-flow diagram; you read them and bring two questions. Access scope: does each component hold only the access its job needs, and is every external input and AI-retrieved document treated as untrusted — even one from your own SharePoint? Blast radius: written as a count ("up to 1,200 client engagements exposed," not "many users") so the mitigation is sized to the exposure.
- **Secure Engineering Support (Block 4).** Every critical risk needs three control classes — preventive (stops the attack), detective (notices it), and responsive (contains the damage); one class alone isn't defense in depth. Match the control class to the threat's CIA property: a confidentiality control does nothing for an integrity threat. Whatever risk remains is the residual risk, which needs a five-field contract — statement, named owner, expiry date, re-evaluation triggers, and an approver — or it's a deferred decision with no owner.
- **Security Testing (Block 5).** A control that's described but not tested is theater, so you test the bypass case — feed it the attack input (the PII string, the injected payload) and confirm it's blocked, not the happy path. Scanners (Semgrep, Snyk, gitleaks) flag more than any sprint can fix, so triage by severity × reachability and fix the high-and-reachable first. The verification log — control name, exact test command, pasted output, date — is the artefact; "tested manually" is an audit finding.
- **Governance & Compliance (Block 6).** Anything leaving your boundary routes through an approved gateway, not a consumer endpoint with no audit trail, no deletion, and no data-processing agreement. A usage policy names allowed uses, disallowed uses, and a named escalation owner for borderline cases; a license scan flags GPL/AGPL before it ships. The EU AI Act sorts AI systems into four tiers (unacceptable, high, limited, minimal) by the highest-risk use case — a qualified human signs that determination.
- **Security Operations (Block 7).** Any component that takes irreversible actions (sends, writes, pays) needs a kill switch with three properties: a named owner reachable at 03:00, out-of-band operation, and a quarterly test. When an incident lands, work the four-step loop in order — contain, investigate, remediate, postmortem (blameless). Three monitoring thresholds catch attacks before the outage: a block or error rate above 2% in five minutes, cost above 2× the 7-day average, and a 2× latency spike.

![The Wide security chain as five steps — map the surface (assets plus AI tags), list the threats (OWASP plus classical), score the risks (Likelihood × Impact), design controls (prevent, detect, respond), and the evidence pack (bypass test plus owner) — each tagged with the question the step asks.](diagrams/wide-summary-security-chain.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| trust boundary | The line in a system's design where data crosses from untrusted to trusted; the architect draws it, you read it. |
| data-flow diagram (DFD) | The architect's map of how data moves through a system and where it crosses boundaries. |
| [OWASP LLM Top 10](modules/000-glossary.md#owasp-llm-top-10) | The ten most common ways AI applications get exploited — the checklist for AI-specific threats. |
| IAM | Identity and access management — the rules that set which systems or APIs a component may call. |
| PII | Personally identifiable information — personal data a control must keep from leaking. |
| SAST / DAST | Static and dynamic application security testing — automated scans for vulnerabilities in code and at runtime. |
| data-processing agreement (DPA) | The contract that must cover any personal data sent to a third-party service. |

## Key takeaways

1. The three artefacts — threat model, scored risk register, evidence pack — are delivery-team documents your team produces; the security team reviews them, it doesn't write them for you.
2. Run the OWASP LLM Top 10 as a checklist on any feature with a model; a finding you can't place under one of the ten is a classical threat, not an AI one.
3. Match the control to the property the threat puts at risk — a confidentiality control does nothing for an integrity threat — and never ship one control class alone.
4. "Tested manually" is an audit finding; evidence is a named test command, the bypass input, and the pasted output that proves the gap is closed.
5. Every irreversible action needs a named, out-of-band, quarterly-tested kill switch, and every accepted risk needs a named owner with an expiry date — generic ownership is the single most-cited audit failure.
