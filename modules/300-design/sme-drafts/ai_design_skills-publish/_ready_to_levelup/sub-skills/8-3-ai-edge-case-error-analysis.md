# AI Red-Teaming & Edge Case Analysis

**Parent skill:** [AI Experience Evaluation](../skills/8-ai-experience-evaluation.md)
**Entry level:** Awareness

## Description

Systematically testing AI features with **rare, adversarial, and unusual inputs** — and watching how users encounter and recover from AI errors. Combines two coordinated practices: **edge case generation** (out-of-distribution inputs, adversarial prompts, underrepresented data types, stress conditions) and **error impact testing** (what users do when AI fails, how they recover). Same goal: expose failure modes before they reach users in production.

**Consolidation history (2026-05-13):** This sub-skill consolidates two former sub-skills that share the same goal — probing AI behavior at the edges and measuring user impact: former 8-2 Algorithmic Edge Case Analysis + 8-5 AI Error Impact Testing. Per K.H. note 2026-05-13: "все про крайні і рідкі кейси = ціль та ж". Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what an **algorithmic edge case** is: input condition that produces unexpected, incorrect, or harmful AI output not present in normal use
- ability to distinguish UI edge case (layout breaks with long text) from algorithmic edge case (AI response factually wrong, biased, or unsafe for specific input)
- ability to name categories of edge cases: out-of-distribution inputs, adversarial inputs, ambiguous inputs, multilingual inputs, data gaps
- knowledge of what an **error impact** is: how users encounter an AI failure in real use — do they detect it, what do they do, what happens to their workflow
- knowledge of why edge case analysis is a designer responsibility (alongside ML team) — designers see what users see, can judge whether output is harmful

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Take one AI feature; generate 10 edge case inputs (5 boundary + 5 stress). Document output for each; rate: correct / unexpected / wrong / harmful | On-the-job activity | Very Low |
| Find 3 documented edge cases from press / user reports for one public AI product. For each: input type, AI failure mode, UI mitigation that could reduce impact | On-the-job activity | Very Low |

### Questions for self-check

- Adversarial input vs accidental edge case? — Adversarial: intentionally crafted to cause failure (prompt injection, jailbreak). Accidental: unusual but genuine user input system handles poorly because training data didn't cover it. Both matter: adversarial = security gap; accidental = coverage gap.
- Why is designer better positioned than data scientist for some edge case discovery? — Designers understand user intent, language variation, real-world inputs users bring. Generate edge cases from user research, personas, task analysis — sources a data scientist on benchmark datasets wouldn't think to probe.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to conduct **structured edge case analysis** for one AI feature: define categories, generate inputs per category, document outputs, classify findings by severity
- ability to write an **edge case log**: structured table (input, output, expected, failure mode type, severity, recommended mitigation)
- ability to identify which findings are UI design problems vs model quality problems (escalate to ML)
- knowledge of how to generate edge cases from user research data: personas, journey maps, research findings as input variety sources
- ability to design an **error impact study**: how users encounter specific AI errors in realistic context, what they do, how recovery flows perform

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Conduct structured edge case session for AI text generation: 6 input categories (very short, very long, ambiguous, non-standard dialect, sensitive topic, contradiction). Log outputs in structured table with severity ratings | On-the-job activity | Medium |
| Take edge case findings; produce design recommendation per finding. 3 categories: (1) UI change needed, (2) escalate to ML, (3) monitor in production | On-the-job activity | Low |
| Design error impact study for one AI feature: how to expose users to seeded errors realistically, observation rubric, recovery measurement | On-the-job activity | Medium |

### Questions for self-check

- How do you classify edge case severity? — 4-level scale anchored to user impact: Critical (harmful / offensive / safety risk), High (incorrect in way user likely to act on), Medium (incorrect but obviously so), Low (surprising but not harmful, user would notice). Severity determines urgency of mitigation.
- UI fix vs ML escalation? — UI fix: model output reasonable but interface doesn't communicate limitations. ML escalation: model produces harmful / biased / wrong output regardless of UI presentation. Designer identifies which is which.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design and lead a **comprehensive edge case analysis program**: input taxonomy, test case generation methodology, severity classification framework, remediation tracking
- ability to generate edge cases from multiple sources: user research, support logs, competitor failures, academic red-teaming, structured brainstorming with adversarial personas
- ability to write **edge case specifications** the ML team can use for targeted test sets
- ability to **prioritize remediation** based on user exposure probability × harm severity; communicate priority rationale to leadership
- ability to design and run **red-teaming sessions** with cross-functional team — designer + ML + QA + customer success + legal

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design edge case analysis program for AI product entering beta: input taxonomy (6-8 categories), test case generation sources, severity rubric, log template, escalation path, acceptance criteria for launch | On-the-job activity | High |
| Edge case report for AI feature expanding to new user population (new language / industry / demographic): 5 edge cases specific to new population that original testing missed | On-the-job activity | Medium |
| Run red-teaming session with cross-functional team (designer + PM + ML + QA + customer success + legal). Produce severity-ranked findings + leadership brief on top 3 risks | On-the-job activity | High |

### Questions for self-check

- How do you generate edge cases for inputs the design team hasn't seen in research? — Supplement research with: support ticket analysis, academic red-teaming papers, competitor post-mortems, structured brainstorming using adversarial personas (hostile, confused, accessibility needs, multilingual). Each source adds variety.
- What's the process for an edge case finding indicating safety risk? — Immediate escalation to PM + ML lead. Document input, output, harm scenario. Don't wait for sprint planning. Propose interim UI mitigation. Track until resolved or formally accepted as residual risk.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define **edge case analysis standard** for product organization: mandatory categories per modality, minimum test cases per category, severity threshold for launch blocking, re-testing cadence after model updates
- ability to integrate edge case analysis into design and engineering process: gate in design review, step in launch checklist, recurring activity in lifecycle
- ability to publish edge case findings as **organizational learning** — preventing same failure modes across new features built by different teams
- ability to facilitate **red-teaming workshops** at scale

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write edge case analysis standard for AI product organization with 3 modalities (text, image, predictive). Per modality: mandatory input categories, test case minimum, severity framework, launch-blocking threshold, escalation path | On-the-job activity | Very High |
| Facilitate red-teaming workshop for new AI feature with 6 cross-functional participants using structured adversarial input protocol. Synthesize findings; brief leadership before launch approval | On-the-job activity | High |

### Questions for self-check

- What makes edge case analysis comprehensive enough to clear a high-risk AI feature for launch? — Cover all major input categories for domain, inputs from underrepresented user groups, adversarial techniques (red-teaming, prompt injection), inputs from support / incident data. No Critical findings. All High findings have documented mitigations. Methodology documented for repetition after model updates.
- How do you build institutional memory for AI edge cases? — Shared edge case library by modality + input type, accessible to all teams. Teams search before launching new analysis. Contribute new findings after each. Quarterly review for patterns; promote systemic findings to organizational standards.
