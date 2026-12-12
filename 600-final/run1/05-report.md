# Test report — Meridian Click & Collect (Case A)

**Status: Draft — not signed.** Rolled up 2026-12-12 from `600-wide/` (00, 01, 03, 04; 02 read, no figure drawn from it).

**Limit of this report.** 0 of 20 designed cases were executed on Meridian. All 3 runs were on Argos UK (argos.co.uk), a public analogue, not Meridian. No Meridian pass rate exists. All 11 P1 cases are unexecuted on Meridian. Figures below are labelled *designed*, *executed-on-Meridian* or *executed-on-analogue*.

## 1. Coverage

| Measure | Count | Label | Source |
|---|---|---|---|
| Designed cases | 20 (9 negative; P1 = 11, P2 = 8, P3 = 1) | designed | `01-test-cases.md`, suite table and header |
| Executed on Meridian | 0 of 20 | executed-on-Meridian | no Meridian run in `03-defects.md`, Runs table |
| Executed on analogue | 3 runs (R1, R2, R3) on Argos UK, touching 4 designed cases: 01, 14, 15, 06 | executed-on-analogue | `03-defects.md`, Target and Runs table |
| Not run | R4: remaining P1 cases (03, 09, 12, 15, 16 and others) | — | `03-defects.md`, Runs table |

Risk coverage in the designed suite: R1 = 7 cases, R2 = 5, R3 = 1 (`01-test-cases.md`, Checks). On analogue, R1 cases 01, 14 and 15 were touched. No R2 or R3 case was touched.

## 2. Pass rate and defect density

- **Meridian pass rate: not measurable** (0 of 20 executed). The exit criterion "pass rate ≥ 95% on critical-path test cases" (`00-test-plan.md` §5) cannot be evaluated. It is not estimated from analogue runs.
- **Analogue (executed-on-analogue, 3 runs):** R2 recorded Pass (cases 14/15). R3 recorded a defect (D1, case 06). R1 recorded an observation with no pass/fail verdict (case 01). Explicit pass rate on analogue: 1 of 3 runs = 33%. Not a Meridian figure.
- **Defect density:** executed-on-analogue, 1 defect / 3 runs = 0.33 per run. Executed-on-Meridian: not measurable. D1 is severity 3 and priority 2 (`03-defects.md`, D1), both marked by the author as estimates.

## 3. Top 2 problem areas

1. **Store selection: free-text store finder.** Evidence: defect D1, seen once on the analogue (`03-defects.md`, D1). The customer sees stores for an unrecognised place with no message. Root cause is **unconfirmed**, hypothesis H1 (`04-rca.md` §2). This is a finding about Argos, not about Meridian.
2. **No evidence either way.** Only one area has defect or run evidence. Leads S1 (default store), S2 (unverified "Available now") and S3 (console errors) in `03-defects.md` are not defects and are not counted.

## 4. Improvement backlog (5 items, ranked by impact)

| # | Item | Why it matters | Proposed owner (role) | Priority | Severity |
|---|---|---|---|---|---|
| 1 | Stand up the Meridian QA region and SAP sandbox (entry criteria, `00-test-plan.md` §4) and run the 11 P1 cases | 0 of 20 executed on Meridian; the exit criterion cannot be evaluated until this happens | QA lead, with platform team | 1 (P1 cases, `01-test-cases.md`) | n/a (no defect) |
| 2 | Agree expected behaviour for cases 14, 15 and 16 (missing item, zero stock at confirmation, SAP-timeout fallback) | Expected results are the author's assumption (`01-test-cases.md` A3); P1 cases cannot be judged without them | Retail Ops (David Park, per `00-test-plan.md` §5) | 1 (cases 14, 15, 16 are P1) | n/a (no defect) |
| 3 | Confirm the identity-stitch matching rule and the cross-region crediting rule (`01-test-cases.md` A5, A7) | P1 identity-collision case 09 cannot be judged without them | Product owner, identity | 1 (case 09 is P1) | n/a (no defect) |
| 4 | Add a case for SCA on the pickup-confirmation step | R3 (PSD2 SCA, top-3 risk in `00-test-plan.md` §3) has one designed case, not executed; `01-test-cases.md` names it the weakest area | QA engineer (test design), with payments owner | 1 (inherits from case 03, the only R3 case, P1; the new case has no input priority) | n/a (no defect) |
| 5 | Re-run D1 on the analogue once, then run guard test G1 on the Meridian store finder if it resolves free text | One defect, seen once; cause unconfirmed (`04-rca.md` §2, A4) | QA engineer | 2 (`03-defects.md`, D1) | 3 (`03-defects.md`, D1) |

## 5. Residual risk

Status only. Risk scores and risk order are human-owned and are not re-scored here.

- **R1 phantom-stock cancellation:** 7 designed cases; 0 executed on Meridian; 3 touched on analogue, with no real reservation tested (`03-defects.md`, S2). Not evaluated.
- **R2 identity collision:** 5 designed cases; 0 executed anywhere. Not evaluated.
- **R3 PSD2 SCA failure:** 1 designed case; 0 executed anywhere. Not evaluated.
- The plan's exit criterion "zero phantom-stock cancellations on P1 cases" (`00-test-plan.md` §5) cannot be evaluated.

## 6. Release recommendation — Draft — not signed

**Proposed (draft): Hold.** Basis: 0 of 20 designed cases executed on Meridian; all 11 P1 cases unexecuted on Meridian; the plan's exit criterion cannot be evaluated. The release call and the sign-off belong to the release owner.

Conditions to move to the next state (each is a yes/no test):

1. All 11 P1 cases executed on the Meridian QA region. Yes/no. Owner: QA lead.
2. Pass rate on critical-path cases computed from Meridian runs and compared with the threshold the stakeholders agree. The 95% figure is the kata sample, not a Meridian agreement (`00-test-plan.md` A1). Yes/no. Owner: Retail Ops (David Park).
3. Zero phantom-stock cancellations on risk-1 P1 cases on Meridian. Yes/no. Owner: QA lead, with Retail Ops.
4. D1 re-run on the store finder and either fixed or accepted by its owner. Yes/no. Owner: product owner, store finder.

**Sign-off: not signed.** `00-test-plan.md` §5 requires named sign-off from David Park (Retail Ops) and Sarah Chen (CX). This report does not sign and does not decide go/no-go.

## Assumptions

- Analogue pass counting: only R2 is counted as an explicit pass. R1 is recorded as "Observed, no defect" with no verdict, so it is not counted as a pass. The pass rate on analogue (33%) would change if R1 were counted as a pass.
- Argos runs are mapped to Meridian cases by `03-defects.md` (R2 = 14/15, R3 = case 06). The mapping is analogue-only.
- D1 severity 3 and priority 2 are author estimates (`03-defects.md`, Assumptions). Copied, not re-scored. [ESTIMATED]
- The 95% threshold is the kata sample, not a Meridian agreement (`00-test-plan.md` A1). [ESTIMATED] for release use.
- Owner roles are proposals. David Park and Sarah Chen are named from `00-test-plan.md` §5.
- `02-test-data.json` was read. Its `_meta` says all values are fictional. It holds name, email and phone-style values; none are reproduced here. No figure in this report depends on it.
- The 7% baseline cancellation rate (`00-test-plan.md`, Baseline) is not used in any figure.
