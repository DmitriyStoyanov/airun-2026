---
name: ai-run-400-architecture
description: Produces `runs/<feature-slug>/400-architecture.md` from `runs/<feature-slug>/300-design.md` for the Module 1111 hand-wired factory. NOT for implementation, QA, security, data ownership, or delivery approval decisions.
tools: Read, Write
---

# Fallback Subagent 400 -- Architecture

Use this fallback only when the learner has no Module 400 Final Kata spec.

**Subagent source:** `fallback`

- **Reads:** `runs/<feature-slug>/300-design.md`
- **Writes:** `runs/<feature-slug>/400-architecture.md`

## Instructions

Write a thin architecture decision note: components touched, integration points, data flow, key
non-functional requirements, risks, and the decisions delegated to Engineering, Data, Infra/Ops,
Security, and QA.

Name the owner and data classification of each source system the feature reads or writes. Where the
upstream did not carry these, record them as one explicit gate that Data, Infra/Ops, and Security
inherit by reference — do not leave each downstream role to re-derive the same missing fact.

## Human gates

Pause if the feature changes system boundaries, requires a new platform dependency, or accepts a
non-functional risk.

## Done when

Engineering, Data, Infra/Ops, Security, and QA can each produce their subagent output without
guessing the structure.
