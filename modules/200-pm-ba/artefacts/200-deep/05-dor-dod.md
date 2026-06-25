---
feature: billing-assistant
date: 2026-05-26
---

# Definition of Ready / Definition of Done — AI stories — billing assistant

## Definition of Ready (an AI story is ready to build)
- The user task the AI completes is named and is specific enough to write test prompts against.
- Gate and monitor metrics with numeric thresholds exist (`01-ai-metrics.md`).
- A bucketed golden set covers happy / edge / adversarial / multilingual / sensitive.
- Fallback behaviour is specified for: model unavailable, low confidence, out-of-scope request.
- Sensitive-data handling is named (PII redaction, no card numbers stored).

## Definition of Done (an AI story is done)
- Eval pass-rate meets the **gate** metrics (factuality ≥ 90%, refusal ≥ 95%, hallucination ≤ 2%). **[release gate]**
- Production observability deployed: per-call logging of prompt, citation, score, latency, cost. **[release gate]**
- Fallback path tested (KB down → "I can't check that right now, connecting you to an agent").
- Runbook linked (rollback, on-call, escalation).
- Decision Memory entry written for the model/prompt choice.

## Release gates (subset of DoD that blocks release)
1. Gate-metric eval pass-rate met.
2. Production observability live.

## Validation against one sample story
Story: "answer a proration question with a citation." Passes DoR (task named, metrics + golden set
exist, fallback specced). Would **fail DoD** today: multilingual factuality is below the gate (see
`04-eval-run.md`) — not done until language-matched retrieval lands.
