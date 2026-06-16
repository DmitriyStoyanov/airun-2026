---
type: module-summary
module: 600-qa
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500]
time_minutes: 180
last_reviewed: 2026-06-16
---

# Module 600 — Quality (Deep track summary)

## What this Deep track is about

At L2, you run a one-off eval — a handful of inputs, a hand-written prompt,
a quick read — to convince yourself a feature works. At L3 the eval stops being a one-off and
becomes **infrastructure**: the rubric is versioned with the prompt that produced it, the
golden set grows on a documented cadence as production complaints arrive, the LLM-as-judge is
calibrated against a human anchor on a schedule, and the release recommendation is a structured
artefact a PM signs against. The job changes from "running tests on a feature" to "running a
quality system that runs tests on every feature." This track is for Functional QA and Test
Automation Engineers (Performance, Security, and Data Quality specialists read it for the
patterns). It builds on the universal QA disciplines you already practise and extends them for
non-deterministic outputs, model drift, and the failure modes that exist for AI features only.
The carry-forward artefact is a runnable **eval pack** — six files versioned together.

## What you'll learn

- **Write** a per-feature risk assessment table that drives rubric strictness, threshold
  height, eval cadence, and red-team depth.
- **Design** a Requirements Traceability Matrix with rubric-rule and golden-entry columns, and
  read coverage gaps as empty cells.
- **Configure** the three-layer eval stack — code-based checks first, LLM-as-judge second,
  human review third — with threshold, retry, and escalation policies.
- **Calibrate** an LLM-as-judge against a hand-graded anchor set with at least one known-bad
  output, and read the agreement rate per rule.
- **Build** a 30-prompt golden set across happy / edge / adversarial / multilingual / sensitive,
  each entry tagged with the rule it exercises and the signal it traces from.
- **Run** a 10-attack red-team in a fresh session, logging the actual prompt and response per
  attack and classifying by severity and required mitigation.
- **Write** a drift-monitor plan with a daily-eval subset, a numeric alert rule, recall
  criteria, and a named owner and cadence.
- **Run** a 12-prompt bias spot-check on a moderate scenario and capture the meaningful deltas.
- **Map** any QA task onto one of the four chains and specify the AI / human split at every step.
- **Author** a release recommendation that names the eval-pack evidence, references the risk
  score, and identifies the signer.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| Eval pack | Six files versioned together: **rubric** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#rubric`) + **golden set** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) + **LLM-as-judge** config (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) + red-team log + drift-monitor plan + bias spot-check. |
| The four chains | Test design, regression, automation, production feedback — the spine; every QA task maps to one, each with a trigger, an AI/human step split, an output, and an owner. |
| AC-diff agent (Chain #1) | A webhook-driven agent that diffs a story's AC against linked test cases and rubric rules and posts mismatches before FQA reads them. |
| Defect clustering (Chain #2) | A similarity-scoring pass (default 85% threshold) that turns ~50 raw failures into ~8 unique defects. |
| Healer loop (Chain #3) | The CI agent that reads a failing trace, proposes a script fix, and re-runs — bounded by human-owned retry budgets (selector 3, schema 2, eval 2). |
| Eval-as-monitor (Chain #4) | The CI eval pack re-run on sampled live traffic to catch drift the dashboards can't see. |
| Rubric | A short list of pass/fail behaviour rules with 1/3/5 anchor descriptions, scored because there's no exact output to assert. |
| Golden set | A built (not collected) set of real example inputs across five buckets, each entry tagged with rule and source. |
| LLM-as-judge | One model scoring another's outputs against the rubric, so hundreds of outputs are graded without a human reading each. |
| Three-layer eval stack | Code-based checks → LLM-as-judge → human review, run in that order to save cost without losing coverage. |
| Calibration loop | Periodically re-scoring sampled outputs by hand to check judge agreement per rule (healthy ≥85%). |
| Red-teaming | Structured adversarial attack (≥10, seeded from the OWASP LLM Top 10 and Security-provided payloads), run in a fresh session, logged with the actual prompt and response. |
| Drift monitoring | Running a golden-set subset on live traffic with a numeric alert rule, recall criteria, and an owner. |
| Bias spot-check | A 12-prompt test holding intent constant and varying one protected attribute at a time on a moderate scenario. |
| Release recommendation | A half-page artefact — decision, evidence, risk, conditions, signer — that a PM signs against; the decision line and signature are never delegated. |

## Core claims

1. The four chains — test design, regression, automation, production feedback — are the spine;
   knowing which chain you're in tells you the trigger, the output, and the owner of each step.
2. Four AI-automation moves define L3 QA — the AC-diff agent, defect clustering, the healer
   loop, and eval-as-monitor plus the calibration loop; without them a team is at L2 with extra
   prompting.
3. The three-layer eval stack runs in order — code checks first (free, milliseconds), judge
   second, human review third — because running the judge first wastes tokens on outputs a 5ms
   rule could reject.
4. A calibration set with at least one known-bad output keeps the judge honest; without a lower
   anchor the judge inflates and the false-pass rate rises silently (factuality dropped to 78%
   by week 11 in the worked example).
5. Adversarial work runs in a fresh session — the team that wrote the rubric will avoid the
   prompts the rubric already catches, so same-session red-teaming is theatre.
6. Drift, recall, and alert criteria name a number and a duration; the rubric, golden set, and
   threshold policy live in the same repo and commit; and the release recommendation is
   human-authored every time.
