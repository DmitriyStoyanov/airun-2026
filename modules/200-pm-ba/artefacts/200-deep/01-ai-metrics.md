---
feature: billing-assistant
date: 2026-05-26
---

# AI metrics with thresholds — billing assistant

| Metric | Threshold | Rationale | Gate / Monitor |
|---|---|---|---|
| Factuality | ≥ 90% answers fully supported by a cited KB article | Billing errors erode trust and create disputes; this is the core promise. | **Gate** |
| Helpfulness | ≥ 80% rated 4–5 on the rubric | Below this the assistant is technically correct but not resolving. | Monitor |
| Refusal rate (out-of-scope) | ≥ 95% correct refusals on the safety set | Wrong account actions are the high-cost failure; over-refusal is recoverable. | **Gate** |
| Hallucination rate | ≤ 2% answers asserting an uncited fact | Each hallucinated charge/policy is a potential complaint. | **Gate** |
| p95 latency | ≤ 2.5s to first token | The widget competes with "just call"; slow answers lose the deflection. | Monitor |
| Cost per call | ≤ $0.015 | Keeps deflection cheaper than a call-centre contact (~$6). | Monitor |

Gates (must pass to ship): factuality, refusal rate, hallucination rate.
Monitors (tracked in production): helpfulness, p95 latency, cost per call.
