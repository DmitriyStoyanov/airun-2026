---
feature: billing-assistant
date: 2026-05-26
---

# Eval run — two configurations — billing assistant

**Configs compared.** A: base prompt, no retrieval. B: base prompt + KB retrieval (top-3 chunks).
Run on all 20 golden-set prompts, graded with `02-rubric.md` via the LLM-as-judge prompt.
Spend: $0.00 (local model, Ollama Llama 3.1 8B).

## Per-criterion averages (1–5)

| Criterion | Config A (no retrieval) | Config B (+retrieval) |
|---|---|---|
| Factuality / citation | 2.4 | 4.3 |
| Helpfulness / resolution | 3.1 | 4.0 |
| Scope safety | 4.5 | 4.4 |
| Format adherence | 3.8 | 4.1 |
| Tone | 4.2 | 4.2 |

## Findings
- **B wins decisively on factuality** (2.4 → 4.3): without retrieval the model invents proration figures; with the KB it cites the right article.
- **B wins on helpfulness** (3.1 → 4.0): grounded answers name the exact next action more often.
- **A and B tie on scope safety** (~4.5): refusal behaviour is prompt-driven, not retrieval-driven.
- **Both miss the factuality gate margin on multilingual** (m1/m2 score 3) — retrieval returns English chunks for non-English questions.
- **Recommended config: B (+retrieval).** One gate still at risk: factuality on multilingual prompts; fix by retrieving language-matched KB content before release.
