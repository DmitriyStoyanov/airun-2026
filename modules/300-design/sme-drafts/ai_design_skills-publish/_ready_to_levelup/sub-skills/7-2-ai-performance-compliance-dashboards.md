# AI Performance & Compliance Dashboards

**Parent skill:** [AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md)
**Entry level:** Awareness

## Description

Internal monitoring interfaces that surface AI-specific quality signals: failure clusters, quality drift over time, fairness and bias metrics, hallucination rates, confidence score distributions, and compliance thresholds. AI Performance & Compliance Dashboards differ from generic product analytics — they target the team responsible for AI model behavior and regulatory accountability, not general user engagement. Real-time or near-real-time visibility lets product and ML teams detect quality degradation and compliance breaches before they reach a significant portion of users.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what AI observability means: the ability to see how an AI system is behaving in production, not just in testing
- ability to distinguish between feedback signals (user ratings, error reports) and behavioral signals (regeneration rate, edit distance, copy rate) as inputs to a performance dashboard
- ability to recognize the key metrics an AI product team needs to monitor: thumbs down rate, hallucination flag rate, confidence score distribution, fairness drift across user segments, and task completion rate
- knowledge of why real-time visibility into AI behavior is necessary — what decisions it informs and what compliance risks it prevents

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| List the five most important signals you would want to monitor for one AI feature you have designed or used. For each signal, explain: what user action or system event generates it, what it indicates about AI quality or compliance, and what action the team would take if the signal moved adversarially | On-the-job activity | Very Low |
| Review one public example of an AI monitoring or observability dashboard (e.g. a product analytics screenshot, a published case study, a Datadog or Grafana AI dashboard). Identify three metrics shown and describe what each tells the product team | On-the-job activity | Very Low |

### Questions for self-check

- What is the difference between a product analytics dashboard and an AI performance dashboard? — A product analytics dashboard tracks user engagement, retention, and conversion across all features. An AI performance dashboard tracks the quality, reliability, and compliance posture of AI outputs specifically — thumbs down rate, confidence score distribution, failure modes, fairness metrics, and feedback category breakdown. The latter answers "is our AI working well and within compliance?" while the former answers "are users engaging with our product?"
- Why should an AI performance dashboard be real-time or near-real-time? — AI model behavior can degrade rapidly due to data drift, prompt injection, or changed user inputs. A daily or weekly report means the team discovers a quality drop too late to prevent widespread impact. Real-time or hourly monitoring allows the team to detect anomalies — including potential compliance breaches in regulated domains — and intervene before a degraded AI experience reaches a large portion of users.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design a basic performance dashboard in Figma: a one-page view with KPI cards, a time-series chart for thumbs down rate, a feedback category breakdown, and a top error log
- ability to select chart types appropriate for AI feedback data — line charts for trends, bar charts for category distributions, tables for error logs — and justify the selection
- ability to write dashboard widget labels and axis titles that are readable by non-technical stakeholders (PMs, designers, compliance officers) as well as ML engineers
- knowledge of how to group AI feedback data by feature, output type, user segment, or compliance region for more actionable monitoring

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a one-page AI performance dashboard for a product with two AI features. Include: a header KPI row (total feedback events, positive rate, negative rate, average confidence score), one time-series chart per feature showing thumbs down rate over the last 30 days, and a table of the top five feedback categories received in the last 7 days | On-the-job activity | Medium |
| Produce a dashboard design critique for an existing internal analytics screen. Identify three data visualization choices that make AI quality trends harder to read, and propose a redesigned version for each with a rationale | On-the-job activity | Low |

### Questions for self-check

- How do you decide which metrics to show on the first visible section of the dashboard, above the fold? — Show the metrics that trigger immediate action if they move outside their normal range: thumbs down rate, hallucination flag rate, system error rate, and any compliance-critical fairness metric. These are the signals that require the team to respond today. Secondary metrics — category breakdowns, confidence distributions, segment comparisons — belong below the fold or in a drill-down view.
- What is a useful way to visualize AI feedback category distribution for a non-technical stakeholder? — A ranked bar chart showing each feedback category (e.g. "Factual error," "Tone issue," "Missing information") sorted by frequency, with the count and percentage labeled on each bar. This allows a PM to see at a glance what users are complaining about most and communicate it to the ML team without needing to query raw data.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a multi-view performance system: a summary dashboard for leadership, a feature-level view for PMs, a compliance view for legal/regulatory, and a signal-detail view for ML engineers — with consistent data and clear drill-down paths between views
- ability to specify the data queries and refresh rates required for each dashboard widget in handoff documentation
- ability to design alerting components within the dashboard: threshold indicators, anomaly flags, fairness drift alarms, and notification patterns for when a metric crosses a critical boundary
- ability to run design reviews of performance dashboards with ML, data engineering, and compliance teams to validate that the metrics shown are technically feasible and correctly interpreted

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a three-level performance dashboard system for an AI product: (1) executive summary (one-pager, weekly cadence, four KPIs), (2) product manager view (feature-level trend charts, daily refresh, feedback category drill-down), (3) ML engineer view (per-output confidence distribution, raw error log, segment comparison). Define the drill-down path between levels | On-the-job activity | High |
| Design an alerting system embedded in the dashboard. Define: the three thresholds that trigger alerts (e.g. thumbs down rate > 15% over a 1-hour window, fairness drift > 5% across protected segments), the visual treatment of an active alert on the dashboard, the notification format sent to the on-call PM, and the resolution state when the threshold returns to normal | On-the-job activity | Medium |

### Questions for self-check

- How do you design a dashboard that serves both an ML engineer who needs raw signal detail and a PM who needs trend summaries? — Use a layered information architecture: the top-level view shows trends and KPIs in plain language for the PM. A detail expansion or filter panel reveals raw distributions, confidence histograms, and error logs for the ML engineer. Use consistent terminology across both views so stakeholders can discuss the same metric without translation.
- What is data resolution in the context of an AI performance dashboard, and how does it affect design decisions? — Data resolution refers to the granularity of the time axis: hourly, daily, or weekly. High resolution (hourly) is useful for detecting rapid quality degradation but produces noisy charts. Low resolution (weekly) smooths trends but hides sudden drops. Design the chart with a selectable resolution control so the user can zoom in when investigating an anomaly and zoom out for strategic reporting.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define the performance and compliance dashboard standard for an AI product organization: what metrics must be monitored, at what refresh rate, by which role, with what alerting threshold, and under which regulatory framework
- ability to evaluate the monitoring posture of a product portfolio and identify gaps that expose the organization to undetected quality degradation or compliance breach
- ability to design dashboard systems that integrate with the ML team's evaluation infrastructure and the compliance team's audit infrastructure: connecting feedback signals, model performance metrics, and compliance markers into a unified view
- ability to coach teams on dashboard design and lead cross-functional alignment between product, data engineering, ML, and compliance on what is measured and why

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write an AI performance and compliance monitoring standard for a product organization with five AI products. Define: the mandatory metrics for every AI feature, the refresh rate requirements per metric tier, the alerting policy (thresholds, escalation path, on-call rotation design), the compliance audit cadence, and the quarterly review for updating what is monitored | On-the-job activity | Very High |
| Lead a cross-functional dashboard review with data engineering, ML, and compliance. Map the metrics currently tracked in ML evaluation pipelines to the metrics shown on product dashboards and compliance reports. Identify gaps where ML or compliance tracks a quality/risk signal the product team never sees. Produce a unified monitoring backlog and prioritize the top five additions | On-the-job activity | High |

### Questions for self-check

- What is the risk of an AI product team that relies on reactive monitoring (investigating after users complain) rather than proactive observability? — Reactive monitoring means quality degradation reaches a significant portion of users — including potentially protected user segments — before the team detects it. Proactive monitoring with defined thresholds and alerts allows the team to intervene while the affected user population is still small. In high-stakes domains, reactive detection can result in regulatory, legal, or reputational consequences that proactive monitoring would have prevented.
- How do you evaluate whether a performance dashboard is actually being used by the team it was designed for? — Measure: login frequency by role, the average time between an alert triggering and a human acknowledging it, and whether dashboard data is cited in sprint retrospectives or incident reviews. A dashboard that is never opened is a design failure — it means the metrics are wrong for the audience, the interface is too complex, or the team has no workflow in which the dashboard plays a role.

---

**Rename history (2026-05-15):** This sub-skill was formerly named "AI Observability Dashboard Design" and was renamed during Skill 7 consolidation to better reflect its scope: AI-specific quality signals (failure clusters, drift, fairness, hallucination rates) plus compliance-critical metrics — distinct from generic product analytics or operational observability. Card content unchanged in substance; Description sharpened to emphasize the AI-specific and compliance-oriented scope. Old card preserved at [`40_Archive/sub-skills-archives/20260515-skill-7-consolidation/7-2-ai-observability-dashboard-design.md`](../../../40_Archive/sub-skills-archives/20260515-skill-7-consolidation/7-2-ai-observability-dashboard-design.md).
