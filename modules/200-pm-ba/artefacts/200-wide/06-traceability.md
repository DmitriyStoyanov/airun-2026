---
feature: AI availability assistant
date: 2026-05-26
---

# Traceability matrix — AI availability assistant

Each story is traced to the outcome metric(s) from `01-vision.md`. A story that moves no metric is
flagged (unjustified scope); a metric with no linked story is dead (drop it).

**Outcome metrics (from K 2.W.2):**
- **M1 — Primary:** phantom-stock cancellations at pickup ↓ (weekly, split by store tier).
- **M2 — Guardrail:** click-&-collect reservation volume ≥ baseline.
- **M3 — Secondary:** shopper-reported "it wasn't there" complaints ↓.

| Story | M1 cancellations ↓ | M2 reservation volume | M3 complaints ↓ | Flag |
|---|---|---|---|---|
| 1 — real-stock badge with freshness | ✓ | — | ✓ | — |
| 2 — confidence when uncertain (AI) | ✓ | guardrail (must not suppress) | ✓ | — |
| 3 — nearest confirmed store | ✓ | ✓ (recovers the reservation) | — | — |
| 4 — honest "we're not sure" | ✓ (indirect) | — | ✓ | — |
| 5 — reserve in ≤3 taps | — | — | — | **UNLINKED — defer** |
| 6 — no-store-confirmed messaging | ✓ (indirect) | — | ✓ | — |
| 7 — no-identity stock check | — | — | — | **Guardrail, not a metric mover — keep** |
| 8 — badge matches the shelf | ✓ | — | ✓ | — |

## Flags

- **Story 5 (reserve in ≤3 taps) — unlinked.** It moves none of the three outcome metrics; its
  value is conversion speed, which is not in this PRD's metric set. Either add a conversion metric
  (out of scope here) or **defer it** — it is not justified by the phantom-stock metrics this
  feature is measured on.
- **Story 7 (no-identity stock check) — keep despite no metric link.** It traces to a
  Responsible-AI / privacy guardrail, not a cancellation outcome. Keep it as a compliance gate, but
  record that it is a guardrail rather than a metric mover so it is not mistaken for scope that
  earns its place on M1.

## Dead-metric check

- **M1** is moved by stories 1, 2, 3, 8 (and indirectly 4, 6) — live.
- **M2** is moved by story 3 and guarded by story 2 — live.
- **M3** is moved by stories 1, 2, 4, 6, 8 — live.

No metric has zero linked stories. No dead metrics to drop.
