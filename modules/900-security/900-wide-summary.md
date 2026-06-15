---
type: module-summary
module: 900-security
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800]
time_minutes: 55
last_reviewed: 2026-06-15
---

## What this Wide track is about

Two teams ship the same feature in the same sprint. One decided at PR review which data crosses which boundary and who can call the billing API; the other modeled it at design time, scored the risks, and shipped one mitigation with a test that proves it works. The first team discovers its critical risk in an incident; the second has an evidence pack an auditor reads in two minutes. This Wide track gives every role — not just security specialists — the vocabulary and practice chain to make security decisions deliberately on any solution your team builds, with or without a model in it. The durable anchor: security gets decided at design time or discovered in an incident. It's for everyone — no security background assumed — because on most features the security work happens before any specialist is in the room.

## What you'll learn

- Score a threat on Likelihood × Impact (1–5 each, 1–25 severity) and name which CIA property a design decision puts at risk.
- Tell an AI-specific threat from a classical one and run the OWASP LLM Top 10 checklist against a feature, mapping each finding to a CIA property and an asset.
- Quantify blast radius as a count, not an adjective, and bring the access-scope lens to the architect's design.
- Design a preventive / detective / responsive control triple and write a five-field residual-risk acceptance contract.
- Name one test tool per threat category and produce a bypass-case verification log an auditor can read.
- Classify a feature against the EU AI Act tiers and name the approved-gateway control for data-leakage risk.
- State the three requirements for a production-ready kill switch and walk the four-step incident loop.
- Produce a **complete threat-model-to-evidence chain** for one solution: an asset-and-surface map, an OWASP threat list, a scored risk register, a three-class mitigation design, and a one-page evidence pack.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| CIA triad | The three things any security risk threatens — Confidentiality (data stays private), Integrity (data stays accurate), Availability (the system keeps running). |
| Least privilege | Give a component exactly the access its job needs and nothing more, so a compromise can't spread far. |
| Defense in depth | Never rely on one control; layer them so each assumes the previous has already failed. |
| [Threat model](../000-glossary.md#threat-model) | A map of the system with the ways it can be attacked, drawn early in design. |
| [Risk register](../000-glossary.md#ai-risk-register) | The threats ranked by likelihood and impact so you know which to fix first. |
| Evidence pack | Proof that the top risk has a control, a named owner, and a test that confirms it works. |
| Classical vs AI-specific threat | Classical threats every system has had for decades; AI-specific ones a model adds — natural-language input, retrieved-content-as-instructions, and irreversible agent actions. |
| [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) | The ten most common ways AI applications get exploited, drawn from documented incidents — the checklist for the AI threat bucket. |
| Blast radius | How far damage spreads if a threat succeeds — written as a count of users, records, or systems, not an adjective. |
| Control classes | Preventive (stops the attack), detective (notices it), responsive (contains the damage) — no single class is enough. |
| [Residual risk](../000-glossary.md#residual-risk) | What's still possible after all controls work as designed; requires a five-field acceptance contract with a named owner and expiry. |
| [Kill switch](../000-glossary.md#kill-switch) | A mechanism that stops an irreversible-action component without going through the component itself. |

## Core claims

1. Any secure solution ships with three delivery-team artefacts — a threat model, a scored risk register, and an evidence pack — and the delivery team produces them, not the security team.
2. Threats split into classical and AI-specific; the OWASP LLM Top 10 is the checklist for the AI ones, and each maps to a CIA property and an asset that together tell you which control closes it.
3. Blast radius is a count, not an adjective — size the exposure before you size the mitigation, because a $50K control is proportionate to 1,200 exposed engagements, not to a 5-person internal tool.
4. A control that protects one CIA property does not protect the others; match the control class to the threat class, and deploy preventive, detective, and responsive together.
5. "Tested manually" is an audit finding, not evidence — only a named test command, the malicious input, and the confirmed-blocked output prove a control works.
6. Every irreversible action needs a named, out-of-band, quarterly-tested kill switch — an untested kill switch is a hypothesis, not a control.
