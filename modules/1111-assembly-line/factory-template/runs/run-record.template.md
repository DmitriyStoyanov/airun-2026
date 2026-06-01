# AI Factory Run Record — [Your name]

**Date:** YYYY-MM-DD
**Role (Deep):** [Your role]
**Running case:** [One-line scope]
**Feature run through the line:** [The feature with the richest carry-forward chain]

---

## The line (what is wired)

| # | Station | Module | Agent present? | Output file |
|---|---------|--------|----------------|-------------|
| 1 | Consulting / SME | 100 | ✅ / ✖ missing | `runs/<feature-slug>/100-opportunity-brief.md` |
| 2 | Product / BA | 200 | | `runs/<feature-slug>/200-spec.md` |
| 3 | Design | 300 | | `runs/<feature-slug>/300-design.md` |
| 4 | Architecture | 400 | | `runs/<feature-slug>/400-architecture.md` |
| 5 | Engineering | 500 | | `runs/<feature-slug>/500-implementation.md` |
| 6 | Quality | 600 | | `runs/<feature-slug>/600-test-plan.md` |
| 7 | Data | 700 | | `runs/<feature-slug>/700-data-design.md` |
| 8 | Infrastructure | 800 | | `runs/<feature-slug>/800-infra.md` |
| 9 | Security | 900 | | `runs/<feature-slug>/900-security-review.md` |
| 10 | Delivery / PM | 1000 | | `runs/<feature-slug>/1000-release-plan.md` |

**Orchestrator:** `CLAUDE.md` — [one line on how it routes a feature through the stations]
**Transcript:** `runs/<feature-slug>/transcript.md`
**Where the line stopped or stalled:** [station(s), and why]

---

## Seam findings (top 3–5)

| # | Handoff (upstream → downstream) | Upstream produced | Downstream needed | Mark (under-supply / over-supply / missing / routing) | Owner to harden |
|---|---------------------------------|-------------------|-------------------|-------------------------------------------------------|-----------------|
| 1 | | | | | |

**One seam I will propose the team hardens first:** [Name it]

---

## Human gates

| # | Where the line should have paused | Did it? | The decision a person makes |
|---|-----------------------------------|---------|------------------------------|
| 1 | | | |

---

## What I'm handing the bootcamp

[One paragraph: the runnable line and the named seam to harden first.]

---

## Revision history

| Version | Date | Change |
|---------|------|--------|
| 1.0 | YYYY-MM-DD | Initial commit |
