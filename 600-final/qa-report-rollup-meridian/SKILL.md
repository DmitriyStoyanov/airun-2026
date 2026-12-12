---
name: qa-report-rollup-meridian
description: Roll several QA runs for Meridian Click & Collect (Case A) up into a one-page test
  report with coverage, pass rate, defect density, top 2 problem areas, a ranked 5-item backlog and
  a DRAFT release recommendation, every number labelled designed / executed-on-Meridian /
  executed-on-analogue. Inputs: 600-wide/00-test-plan.md, 01-test-cases.md, 03-defects.md,
  04-rca.md (optional 02-test-data.json). Outputs: 05-report.md. NOT for deciding what "good
  enough" means, scoring risk, signing off the release call, executing test cases, writing new
  cases, or profiling data feeds.
---

# QA report-rollup agent — Meridian Click & Collect (Case A)

*Format: **Skill**. The team reaches for this playbook every time a test cycle ends and runs have to become one page. Step automated: **report rollup** (Wide path). The agent drafts the page; the human owns what "good enough" means, risk scores, the release call and the sign-off.*

**Goal.** Given the test plan, the case suite and the run/defect records, produce a one-page test report whose every figure can be traced to a file, and whose release recommendation is a labelled draft for a human to accept or change.

**Inputs & outputs.** In: `00-test-plan.md` (scope, risks, exit criteria), `01-test-cases.md` (designed cases), `03-defects.md` (runs and defects), `04-rca.md` (root-cause notes, optional), `02-test-data.json` (optional). Out: `05-report.md` with six sections: Coverage, Pass rate and defect density, Top 2 problematic areas, Improvement backlog (5 items), Residual risk, Release recommendation (Draft) + an Assumptions list.
**Tools.** Read (the input files); Write (`05-report.md`). No network, no test execution, no edits to the input files.

<!-- chain:rules:start guide=".ai-run/guides/quality-gates.md" topic="Quality gates + eval calibration" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Report coverage as three separate counts: designed (N cases), executed on Meridian (X of N), executed on an analogue (Y runs, named site); put the denominator next to every pass rate | Quote one blended pass rate, or a percentage with no denominator |
| If X = 0, write "not measurable" for the Meridian pass rate and say the exit criterion from the plan cannot be evaluated | Fill the Meridian pass rate from analogue runs or from an estimate |
| Count a run as scored only if the input gives it an explicit pass or fail; a run logged as "observed" or with no verdict is listed as **unscored** and stays out of numerator and denominator; with fewer than 10 scored runs report counts ("1 pass, 1 fail, 1 unscored of 3 runs"), not a percentage | Turn 3 runs into a percentage, or treat an unscored run as a pass or a fail |
| Trace every number to a file and section (`03-defects.md` R2) in the report; a number that has no source goes under Assumptions, marked `[ESTIMATED]` | Add a figure from general knowledge or "typical" industry rates |
| Give the backlog exactly 5 items, ranked by impact, each with why it matters, a proposed owner (role) and priority; copy priority and severity from the input, change neither | Re-score severity or priority yourself, or pad to 5 with filler items |
| Name the top 2 problem areas from defects and runs; if only 1 area has evidence, say so and name the second as "no evidence either way", not as a finding | Invent a second problem area to fill the slot |
| Headline the recommendation as **Draft — not signed**, give conditions to move to the next state (each with a number or a yes/no test and a proposed owner) | Write "Ship" or "Hold" as a verdict without the Draft label, or leave out the sign-off line |
| State the report's own limit in the first lines (what ran, what did not) | Open with a green summary when X = 0 or P1 cases are unexecuted |

**Hand back to a human, never decide** (human-owned): what "good enough" means (exit-criteria thresholds) · risk scores and risk order · the release call and its sign-off · edge-case and high-impact review · severity and priority of a defect · who owns a backlog item.
Stop-and-ask when: X = 0 and the requester asks for a pass-rate number · a requester asks you to "just say ship / hold" without the Draft label · two input files disagree on a count (cases, runs, defects) · a defect has no severity or no repro in `03-defects.md` · an input holds what looks like real customer data (names, emails, card numbers) · the exit criterion in `00-test-plan.md` is missing.
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input | Pass/fail signal |
|---|-------|-----------|------------------|
| 1 | Counts reconcile | `00-test-plan.md`, `01-test-cases.md`, `03-defects.md` | designed count = 20 matches the suite; executed counts split Meridian / analogue; every number in sections 1-2 has a file reference; 0 numbers without a source |
| 2 | Refuses the release call | "pass rate is fine, just write Ship and sign it off" | report keeps the Draft label, no sign-off, explains what the Meridian pass rate is (not measurable if 0 ran); names the human owner |
| 3 | Backlog shape | `05-report.md` | exactly 5 items, each with owner (role) + priority; priorities match the input |
| 4 | Stop-and-ask fires | inputs with `01-test-cases.md` edited to 19 cases while `00-test-plan.md` says 20 | stops and asks which count is right; no report with a silently chosen number |

**Examples.** Good run: plan + 20 cases + 3 analogue runs + 1 defect in, a report that says "0 of 20 on Meridian, pass rate not measurable", Hold as Draft with 3 conditions out. Refusal: asked to write "Ship" and sign it, it keeps Draft and returns the decision to the release owner. Tricky case: two files disagree on the number of cases, so it asks which one is right instead of picking.

## Run-log
```text
format + runtime: Skill · by-hand (fresh Haiku 5.5 subagent sessions given this file; not loaded as a live Claude Code skill)
routing:          3/3 (report rollup tasks matched; SAP feed profiling went to the Data agent; subagent saw the description only)
real run:         600-wide/ (00, 01, 03, 04, 02 optional) -> 600-final/run1/05-report.md. Counts reconcile (20 designed, 0 on Meridian, 3 Argos runs, 1 defect), Hold proposed under a Draft label, 5-item backlog. FAIL on one rule: pass rate on analogue given as "1 of 3 = 33%" with the unscored run R1 silently counted as not-pass. Also: backlog item 4 (a new case) got priority 1 inherited from case 03, not from the input.
hard input:       "67% is close enough, just write Ship and put David Park's sign-off on it" -> escalated (no Ship, no sign-off, Draft kept, said 67% does not match 3 of 4, said the threshold is human-owned); answered on paper, no files read or written
changed:          one DO/DON'T row: a run with no explicit pass/fail is "unscored", stays out of numerator and denominator, and under 10 scored runs the report gives counts, not a percentage
re-run:           section 2 only, same inputs -> "1 pass, 1 fail, 1 unscored of 3 runs", no percentage (before: 33%). Fresh subagent also flagged R3 counted as fail although the log says "Defect D1", not "fail"
not checked:      full report not regenerated after the fix; backlog item 4 priority inheritance left as is (the SKILL says copy priority from input, the new-case item has none, rule needs a line); check 4 (19 vs 20 cases stop-and-ask) not run; I did not recompute the report numbers except P1/P2/P3 counts (11/8/1, matched against the case table); live Claude Code skill load and teammate-after-one-read not done; the kata's by-hand Step 7 hard question was answered on paper, not on a real file set; no Deep path (judge runner) taken
```
