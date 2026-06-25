# Fallback input for Module 1000 Deep - sample operating model

Use this when a kata asks for `01-operating-model.md`.

## Operating model
The team runs AI work through the same delivery cadence as code: proposal, review, merge, and measured use.

| Phase | AI-native practice | Human owner | Gate |
|---|---|---|---|
| Discovery | Save prompts, briefs, and source checks | PM / BA | Opportunity brief reviewed |
| Design | Prototype plus trust-state SPEC slice | Design lead | AI-aware AC signed off |
| Engineering | Spec-driven agent work with provenance | Engineering lead | PR evidence block present |
| QA | Eval pack and red-team sample | QA lead | Eval threshold met |
| Security | Threat model and guardrail context | Security partner | Residual risk owner signs |

## Escalation rule
Any irreversible scope, architecture, privacy, or customer-commitment decision escalates to the named human owner.
