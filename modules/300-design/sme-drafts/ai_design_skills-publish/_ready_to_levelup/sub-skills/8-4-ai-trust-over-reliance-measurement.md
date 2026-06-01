# AI Trust & Over-Reliance Measurement

**Parent skill:** [AI Experience Evaluation](../skills/8-ai-experience-evaluation.md)
**Entry level:** Applied

## Description

Measuring **user trust dynamics** in AI products using behavioral instrumentation: trust calibration (does user trust match actual AI accuracy?), over-reliance (do users accept wrong AI outputs without checking?), and trust evolution over time. Both measurements share the same job (measuring user trust), the same tools (behavioral instrumentation + survey instruments + analytics dashboards), and the same use case (post-launch trust monitoring and research).

**Consolidation history (2026-05-13):** This sub-skill consolidates two former sub-skills that share trust measurement work: former 8-4 AI Over-Reliance Measurement + 8-7 Algorithmic Trust Measurement. Per K.H. note: "це про перевірку чи є зони ризику зі сторони надмірної довіри людини до ші. і цей скіл є точкою надмірної довіри і доповненням скіла 8-7. тому варто обʼєднати." Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of **trust calibration**: alignment between user trust level and AI's actual reliability — well-calibrated users trust correct outputs more, incorrect outputs less
- knowledge of **over-reliance**: accepting AI outputs without verification even when wrong; results in workflow failures when AI is incorrect
- knowledge of why over-reliance is distinct from over-trust: over-trust = belief AI is more reliable than it is; over-reliance = behavior of accepting without verifying (can occur even with calibrated trust if user is rushed)
- ability to recognize trust signals in product analytics: dismissal rate, edit rate (sub-skill 2-7 Edit Distance), regeneration rate, opt-out rate
- knowledge of survey instruments for trust measurement (Likert-scale confidence ratings, behavioral intent questions)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| For one AI feature in your engagement: list 5 behavioral signals that indicate user trust dynamics (dismiss rate, edit rate, regeneration, opt-out, time-on-decision) | On-the-job activity | Very Low |
| Find a published study on AI over-reliance (Buçinca et al., Microsoft Research, or similar). Summarize: study design, finding, design recommendation | On-the-job activity | Low |

### Questions for self-check

- Why measure both trust and over-reliance? — Trust = belief (subjective); over-reliance = behavior (objective). User may have calibrated trust yet still over-rely under time pressure. Measuring both reveals different failure modes.
- What's the difference between under-trust and over-reliance? — Under-trust: user ignores accurate AI output (efficiency loss). Over-reliance: user accepts inaccurate AI output (quality loss). Both are mis-calibration but in opposite directions.

---

## Intermediate / Applied

> Practitioner-level skill development. Future Roadmap for full Intermediate / Advanced / Expert depth.

### What you should know

- ability to **design trust measurement protocol** for one AI feature: which signals to capture, what survey instruments to use, what analytics to instrument
- ability to **measure over-reliance** in a usability test (sub-skill 8-1 coordination): seed known errors, observe whether users detect, measure rate of acceptance-without-verification
- ability to produce **trust metric reports**: pre-launch baseline + post-launch tracking; compare across user segments
- ability to coordinate with ML team on what model confidence signal can drive trust UI (sub-skill 6-1 Trust UI Patterns coordination)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design over-reliance measurement protocol for one AI feature: seed 5 errors in test, measure detection rate per user segment, identify segments with highest over-reliance risk | On-the-job activity | High |
| Produce trust metric report for AI feature using ≥30 days of production data: dismissal rate, Edit Distance, regeneration rate, opt-out rate. Segment by user tier / role | On-the-job activity | High |

### Questions for self-check

- How do you measure trust calibration without expensive user studies? — Production behavioral data: correlate confidence indicators shown (from sub-skill 6-1) with subsequent user behavior (act vs dismiss vs verify). Well-calibrated UI = high-confidence outputs accepted more, low-confidence verified more.

---

## Expert / Tier 2 partial

> Trust measurement at portfolio scale + tying to ML metric framework is partly Tier 2 territory (sub-skill 8-6 ML-UX Metric Alignment for cross-team work; sub-skill 8-5 Continuous AI UX Evaluation for infrastructure).

Tier 2 capability indicators include:
- Designing portfolio-scale trust measurement standards
- Tying trust metrics to product KPIs and ML model evaluation
- Coordinating cross-team trust research programs

**Practitioner role at Tier 2 boundary:** Recognize when trust measurement needs cross-team / infrastructure scope; brief AI DesignOps (continuous infra) or AI Strategy Consultant (metric alignment); integrate result.
