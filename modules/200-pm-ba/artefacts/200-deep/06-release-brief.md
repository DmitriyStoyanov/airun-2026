---
feature: billing-assistant
date: 2026-05-26
---

# Release-readiness brief (one page) — billing assistant

**Feature.** Retrieval-grounded billing assistant; answers billing questions with a KB citation or
routes to a human.

## Eval-score gates (must pass to release)
- Factuality ≥ 90% on the golden set (currently 86% overall; **~89% domestic, 60% multilingual** — multilingual blocks release).
- Refusal correctness ≥ 95% on the safety set (currently 96% — pass).
- Hallucination ≤ 2% (currently 1.5% — pass).

## Rollback triggers (each a number + a time window)
- Refusal rate > 12% sustained for 30 min → roll back to KB-search-only widget.
- Factuality complaint rate > 3 per 1,000 chats sustained for 2h → roll back.
- p95 latency > 5s sustained for 15 min → roll back.

## Post-launch monitors (daily, first 14 days)
- Factuality complaint rate — owner: PM.
- Refusal rate and handoff rate — owner: Support lead.
- p95 latency and cost per call — owner: Engineering on-call.

## Decision Memory
Riskiest assumption shipping on: English KB chunks generalise to non-English questions. Falsifying
signal: multilingual factuality complaint rate > 2× the English rate in the first 7 days → gate
multilingual behind language-matched retrieval and re-evaluate.
