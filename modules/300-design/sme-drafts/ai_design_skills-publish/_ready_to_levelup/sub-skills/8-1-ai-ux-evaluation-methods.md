# AI UX Evaluation Methods

**Parent skill:** [AI Experience Evaluation](../skills/8-ai-experience-evaluation.md)
**Entry level:** Awareness

## Description

Evaluating AI UX quality through three coordinated methods: **usability testing** (hands-on, with real users), **heuristic evaluation** (expert review against AI-specific heuristics — Nielsen + Amershi), and **AI-assisted synthesis** (using AI tools to process qualitative research data at scale while preserving human judgment for interpretation). All three methods produce structured findings used as pre-launch quality gates and ongoing research. Same job (evaluate AI UX), same artifact (scorecards, severity rubrics, synthesis reports), same use case (pre-launch gate + continuous evaluation).

**Consolidation history (2026-05-13):** This sub-skill consolidates two former sub-skills that share the evaluation work: former 8-1 AI Interaction Usability Testing + 8-3 AI UX Heuristic Evaluation. Designer often runs both on the same engagement: heuristic first (no users needed), then usability testing (with users). Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of how AI usability testing differs from conventional UI testing: non-deterministic outputs, variable response quality, trust as a factor in task success
- ability to identify which standard usability metrics still apply to AI (task completion, error rate, time on task) and which need AI-specific supplements (calibration, over-reliance, recovery from AI error)
- ability to recognize common user behaviors in AI testing: accepting AI output uncritically, refusing to engage with AI, over-correcting when output is slightly off
- knowledge of Nielsen's 10 heuristics and ability to apply each to a conventional UI
- ability to identify where classic heuristics apply directly to AI interfaces and where AI-specific extensions are needed
- knowledge of Amershi et al.'s **Guidelines for Human-AI Interaction (2019)** — 18-guideline set covering Initially / During / When wrong / Over time phases of AI interaction
- knowledge of what a heuristic evaluation produces: severity-rated list of usability violations with heuristic references and recommended fixes
- knowledge of what AI-assisted research synthesis tools do: auto-transcription of session recordings, automatic theme detection, pattern clustering across qualitative data sets
- ability to identify which steps in a research workflow AI can accelerate (transcription, theme clustering, research question generation) and which require human judgment (interpreting emotional nuance, connecting findings to business context, forming actionable recommendations)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| List 5 ways an AI usability test session would differ from conventional usability test for same task. For each: what moderator must account for | On-the-job activity | Very Low |
| Apply Nielsen's 10 heuristics to one screen of an AI feature you use. For each: pass/fail + what specific element violates | On-the-job activity | Very Low |
| Read Amershi et al. (2019) "Guidelines for Human-AI Interaction". Select 5 guidelines + apply to an AI product. For each: does product satisfy, what change would bring compliance | On-the-job activity | Very Low |
| Review a set of 5 usability session notes (real or sample). List which analysis steps you would delegate to an AI tool and which you would keep fully human — justify each decision | On-the-job activity | Very Low |

### Questions for self-check

- Why is reproducibility a challenge in AI usability testing? — AI outputs vary between sessions for the same input. Reproducibility improved by: fixed test environment (model version, temperature), pre-recorded AI responses for all participants, OR moderators noting variant per participant.
- Why do classic usability heuristics need extension for AI interfaces? — Classic heuristics designed for deterministic software. AI is non-deterministic: outputs vary, confidence fluctuates, failure modes probabilistic. AI-specific heuristics evaluate how interface communicates uncertainty, calibrates trust, supports error recovery.
- What is AI over-reliance and why must AI usability testing measure it? — Users accept AI outputs without verification even when wrong. Conventional testing assumes correct outputs; AI testing must measure whether users detect/recover from AI errors. User who completes task by accepting wrong AI answer hasn't truly succeeded.
- Why can AI tools cluster themes from research data but not interpret them? — AI clustering identifies surface-level co-occurrence patterns across text. Interpretation requires connecting patterns to user context, emotional state, business constraints, and researcher judgment about what matters. A cluster of "confusion" mentions means different things depending on what the user was trying to do, how high the stakes were, and whether the confusion recurred across sessions. That context is not in the text — it lives in the researcher's understanding of the session.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to write a **usability test plan** for one AI feature: task scenarios, moderator guide, output variation handling, AI-specific observation categories
- ability to **seed a known AI error** into a session and observe whether participants detect it, and how they respond
- ability to write **AI-specific post-task questions**: "how confident are you in this answer?" "what would you do to verify this?"
- ability to produce a **usability test report** that separates UI issues from AI output quality issues
- ability to conduct a **solo heuristic evaluation** using combined heuristic set: Nielsen's 10 + 5 AI-specific (Amershi)
- ability to complete a **heuristic evaluation scorecard**: per criterion document violation, screen/state, severity (1-4), recommended fix
- ability to present heuristic evaluation findings to a product team in review format: violations grouped by severity, annotated screenshots
- knowledge of the limitations of heuristic evaluation vs usability testing — what each method can and cannot reveal
- ability to use an AI transcription tool to process usability session recordings and produce a structured transcript ready for thematic analysis
- ability to prompt an AI synthesis tool to extract candidate themes from a transcript set — then validate each theme against raw participant quotes to catch over-abstraction or misclassification
- ability to write synthesis notes that distinguish AI-generated candidate patterns from researcher-confirmed insights

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write full test plan for usability test of an AI search feature: 3 task scenarios, moderator guide with AI-specific think-aloud prompts, output variability protocol, 5 trust-calibration post-task questions | On-the-job activity | Medium |
| Run pilot usability test with colleague as participant on one AI feature; seed one deliberate AI error; document whether participant detected error, response, and UI support for recovery | On-the-job activity | Low |
| Conduct heuristic evaluation of one AI feature using 15-criterion scorecard (Nielsen's 10 + 5 AI-specific). Findings report: violation, heuristic, severity (1-4), annotated screenshot, recommended fix per violation | On-the-job activity | Medium |
| Take 3 usability session transcripts from a recent study. Use an AI synthesis tool to generate candidate themes. For each theme: verify against raw quotes, flag over-abstractions, and rewrite any theme where the AI lost participant nuance | On-the-job activity | Medium |

### Questions for self-check

- How do you write a task scenario for AI usability testing that allows output variability? — Write scenarios that define user goal, not expected AI output: "Find key takeaways from this report" NOT "Read the AI summary and evaluate it." Pair with moderator observation rubric.
- What severity rating system is appropriate for AI heuristic evaluation? — Four-point scale: (1) Cosmetic, (2) Minor (friction, user recovers), (3) Major (task failure or trust erosion), (4) Critical (harm, data loss, complete task failure). Calibrate by worst plausible outcome.
- How do you validate an AI-generated theme cluster against raw research data? — Read 3–5 raw quotes assigned by the AI to that theme. Ask: do all quotes express the same user problem, or did the AI group different problems because they share surface vocabulary? If quotes diverge, split the theme. If the cluster holds, check for missed high-signal quotes — AI tools optimize for frequency, not importance, and low-frequency edge-case signals often carry the most actionable insight.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a **comprehensive AI usability study**: multiple task scenarios, intentional error seeding across confidence levels, trust calibration measurement, within-session comparison of AI vs non-AI paths
- ability to analyze usability test data to **separate root causes**: UI design issues, AI output quality issues, user mental model gaps — recommend fixes appropriate to each
- ability to brief engineers / ML team on findings that implicate AI output quality rather than UI
- ability to adapt protocol for **remote unmoderated testing** of AI features
- ability to design a **custom heuristic set** for a specific AI product domain — combining Nielsen, Amershi, domain-specific criteria — with severity definitions calibrated to product's risk level
- ability to run a **multi-evaluator heuristic study**: 2-3 evaluators, aggregate findings, resolve disagreements, produce consolidated severity-rated report
- ability to track heuristic evaluation findings sprint-over-sprint as design quality metric
- ability to design a research synthesis workflow that embeds human review gates: define which synthesis steps run through AI, which require mandatory human review, and what conditions trigger full manual re-analysis
- ability to identify in a completed AI synthesis where nuance was lost: emotional signals flattened to neutral, contradictory data points averaged away, or edge-case participants whose behavior does not fit the majority pattern

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design within-session comparison study for AI writing assistant: same task twice (with / without AI), counterbalanced; randomization, observation rubric, data collection, 3 hypotheses | On-the-job activity | High |
| Findings report for AI feature separating 3 categories: UI design problems, AI output quality, user mental model gaps. Recommendation + owner per finding | On-the-job activity | Medium |
| Design custom AI heuristic set for medical AI decision support: 12-15 criteria covering confidence, human override, source citation, explainability, error recovery, regulatory compliance | On-the-job activity | High |
| Run 3-evaluator heuristic study on same AI feature; aggregate findings; consolidated report with disagreement notes | On-the-job activity | Medium |
| Map the synthesis workflow for a past or current research project: mark every step as AI-assisted, human-reviewed, or fully manual. Identify the two highest-risk handoff points — define what a reviewer must check at each | On-the-job activity | High |

### Questions for self-check

- How do you measure trust calibration in a usability test session? — Present AI outputs varying in actual accuracy without revealing which is which. After each, ask user to rate confidence + whether they'd act on it. Compare confidence ratings to actual accuracy. Well-calibrated users rate correct higher, incorrect lower; over-reliant users rate all high.
- Why run heuristic evaluations with multiple evaluators? — Single evaluator finds 35-40% of violations. Three evaluators find ~75%. For AI features especially important — each evaluator brings different assumptions.
- What research signals are most likely to be lost in AI synthesis and why? — Low-frequency but high-severity signals: a single participant who identified a safety risk, contradictory behavior that breaks the dominant pattern, emotional language that reads as neutral in text but was distressed in session. AI synthesis tools optimize for frequency — they surface what is common, not what is important. Human review must specifically hunt for outliers and contradictions, not confirm the majority theme.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define **AI usability testing standard** for product organization: minimum test coverage required before shipping, measurement instruments, quality threshold for passing
- ability to design **mixed-methods evaluation program** combining moderated testing, unmoderated remote testing, production behavioral data
- ability to define and maintain **AI heuristic evaluation standard**: canonical heuristic set, evaluation process, frequency, threshold for blocking release
- ability to synthesize findings across multiple AI features into **organizational insights** about systemic AI design quality gaps
- ability to coach researchers and designers on AI-specific methods; review their plans for adequacy
- ability to define an organizational standard for AI-assisted research synthesis: permitted tools, mandatory human review checkpoints before a finding is published, quality thresholds, and documentation requirements
- ability to coach researchers and designers on when AI synthesis accelerates research without risk and when it introduces interpretation bias — with examples calibrated to the organization's product risk level

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write AI usability testing standard for product organization: minimum sessions per feature, measurement instruments, threshold for passing, exception process, cadence for re-testing after model updates | On-the-job activity | Very High |
| Write heuristic evaluation standard: canonical heuristic set, evaluation process, scoring system, severity threshold for launch blocking, annual review process for heuristic set | On-the-job activity | Very High |
| Cross-feature synthesis of findings from 4 AI features: identify 3 systemic patterns in how users interact with AI across product (e.g. over-reliance in high-pressure tasks, AI vs human authorship confusion, avoidance of correction mechanisms). Product-level recommendations | On-the-job activity | High |
| Write an AI-assisted research synthesis standard for a product team: permitted tools, step-by-step workflow, human review checklist per synthesis step, quality threshold for publishing a finding, and escalation criteria for full manual re-analysis | On-the-job activity | Very High |

### Questions for self-check

- How do you set quality threshold for AI feature to pass usability testing before launch? — Pass/fail criteria based on risk tier: high-stakes features require task completion rate above minimum benchmark, error detection rate above minimum (e.g. 60% of seeded errors detected), no critical safety failures. Lower-stakes features less stringent. Threshold defined before testing begins, not adjusted after.
- When does heuristic set become obsolete? — Quarterly review: if evaluators regularly note violations no existing heuristic captures, or new AI capabilities (multimodal, agentic, real-time voice) enter product without corresponding criteria, update set.
- How do you set a quality threshold for an AI-synthesized research finding before it is published? — Define minimum evidence requirements: each published finding must be traceable to a minimum number of raw participant quotes (not AI theme labels), at least one human reviewer must have read those quotes, and findings that inform high-stakes design decisions (safety, compliance, major UX pivots) must pass full manual verification regardless of AI confidence. Threshold calibrated to consequence — the higher the decision stakes, the stricter the evidence bar.
