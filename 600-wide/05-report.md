---
case: Meridian Retail Group — Click & Collect
kata: K 6.W.6 — Write the test report and a 5-item improvement backlog
consumes: 600-wide/00-test-plan.md, 01-test-cases.md, 02-test-data.json, 03-defects.md, 04-rca.md
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; review and edit)
status: Draft — recommendation not signed (Eva Müller or the accountable release owner)
---

# Test report — Click & Collect, next-two-countries rollout

> **Read this first.** Nothing in this series was run against Meridian. Case A gives no QA environment, so the 3 execution runs went to Argos UK (public analogue, anonymous, read-only). The suite is designed (20 cases); it is not executed. Every number below says which of the two it is. The report is built to show what the decision rests on, and today it rests on very little.

## 1. Coverage
**Designed:** 20 cases across the 5 in-scope surfaces (reservation, identity stitch, SAP check at pickup, cross-region loyalty credit, POS confirmation), 9 negatives, 5 realistic + 10 edge data records (`01-test-cases.md`, `02-test-data.json`). Out of scope by plan: SAP ECC ground-truth (Finance), legacy Shopify, Phase 2/3 (`00-test-plan.md` §2).
**Executed:** 3 runs on Argos UK, mapped to cases 01 (R1), 14/15 (R2), 06 (R3). **0 of 20 cases executed on Meridian.**
**Not tested at all:** identity stitch, loyalty credit, POS QR scan, PSD2 SCA, SAP freshness, any payment method (Postepay, Klarna, PayPay), pickup itself. The 5 other P1 cases (03, 09, 12, 15, 16) need payment, accounts or a POS and cannot run on a public site (`03-defects.md`, R4).

## 2. Pass rate and defect density
| Scope | Result |
|-------|--------|
| Meridian, designed cases executed | 0 / 20 — pass rate **not measurable** |
| Argos analogue runs | 2 pass / 1 fail of 3 (R1 observed, no defect; R2 pass; R3 = D1) |
| P1 cases among the 3 runs | 2 (R1, R2); R3 is a P3 case chosen because it was executable |

Defect density (Argos only): reservation / store choice **1 defect / 3 runs**; identity stitch, SAP check, loyalty credit, POS: **0 / 0 runs** — zero cases, so zero defects means nothing. Open: 1 defect (D1, sev 3 / pri 2, seen once, not re-run).
Exit criterion from the plan was "≥ 95% pass on critical-path cases" (`00-test-plan.md` §5). It cannot be evaluated: no critical-path case ran on Meridian.

## 3. Top 2 problematic areas
1. **Store finder resolves unknown places silently (D1).** On Argos, "Milano" returned Dundee (11.8 mi) and Blairgowrie (12.7 mi), each with "Select this store", with no message and no matched place shown. Cause is hypothesis H1, unconfirmed (`04-rca.md` §2). Meridian's finder is undocumented; case 06 is the equivalent.
2. **Unverified "available" signal (S2, R1 in public form).** Argos showed "Available now, collect right away" and I could not check it without ordering. This is the phantom-stock risk behind the 7% pickup-cancellation baseline (Case A). It is a lead, not a defect, and it is the highest-ranked risk in the plan.

## 4. Improvement backlog (ranked by impact)
| # | Item — why it matters — owner (proposed) — priority |
|---|------|
| 1 | Run P1 cases 13, 15, 16 (stale, zero and timed-out SAP read at pickup) against a QA region with a seeded SAP sandbox, and record read age at confirmation — the 7% phantom-stock baseline is the sponsor's pain point and has no Meridian evidence yet — Engineering (Tomás Reyes' team) + QA — **P1** |
| 2 | Stand up the QA region, SAP sandbox and identity stub named in the entry criteria (`00-test-plan.md` §4); confirm they exist — without them none of the 20 cases can run, and A3 there is unconfirmed — Engineering + Infra — **P1** |
| 3 | Run P1 case 09 (loyalty number resolving to two merged accounts) and 04 (cross-region credit) with the `02-test-data.json` stitch pair — a wrong merge is a GDPR exposure and leaks another person's data (Asha Sundaram's concern) — Engineering + Privacy — **P1** |
| 4 | Add PSD2 SCA cases at the pickup-confirmation step (only case 03 covers reservation; R3 has 1 case) and run 03 with a failed challenge — EU drop-off risk for Marco Rossi's pilot — QA + Engineering — **P2** |
| 5 | Return an explicit "place not recognised or not served" state from the store finder and show the matched place above results; run guard test G1 (`Berlin`, `asdfgh`, `東京` + control) after re-running `Milano` — closes D1 and protects case 06 — Engineering + CX (Sarah Chen) — **P3** (sev 3, one sighting, non-Meridian) |

## 5. Residual risk
- **Phantom stock still unmeasured.** Who is affected: customers who travel to a store (the 7% today). Why it stays: cases 13–16 not run, no SAP sandbox confirmed.
- **Wrong identity merge not tested.** Affected: customers with accounts in two regions. Stays: cases 07–09 not run; the matching rule (phone or email) is my assumption (A5, `01-test-cases.md`).
- **Expected behaviours are mine.** Cases 06, 14, 15, 16 (refusal message, missing-item handling, SAP-timeout fallback) have expected results nobody at Meridian confirmed (A3/A4 there). A pass would not prove the product decision.
- **Test data is invented** (formats, 128-char and 20-line limits are assumptions, `02-data-method.md`); case 06 has no matching record.
- **D1 is one sighting on a different site;** cause unverified, severity my estimate.

## 6. Release recommendation — **Hold** (Draft)
Hold the rollout to the next two countries. The reason is missing evidence, not found failures: 0 of 20 designed cases ran on Meridian, and no critical-path surface has a result.
Conditions to move to **Ship with conditions** (all must be met):
1. Backlog items 1–3 executed on Meridian QA with P1 pass rate ≥ 95% and zero phantom-stock cancellations on P1 cases — owner: Engineering (Tomás Reyes' team).
2. Expected results for cases 14–16 and 06 confirmed — owner: David Park (Retail Ops).
3. Sign-off from David Park and Sarah Chen per exit criteria — owners: named.
Sign-off of this recommendation: Eva Müller or the accountable release owner. **Not signed.**

## Assumptions and open items
- **A1.** Pass rate on Meridian is not computed because nothing ran; the kata's `[ESTIMATED]` fallback was not used for the numbers. If you want an estimate row, say so and I will mark it.
- **A2.** Owners are role proposals taken from the kata's examples and Case A stakeholders; nobody has agreed to them. "QA" and "Infra" owners are not named in Case A.
- **A3.** Priorities 1–5 and "Hold" are my judgement, the same R1 > R2 > R3 ranking as `00-test-plan.md` (A4 there).
- **A4.** Sanity check from the kata (could Eva and David decide from this page?): yes on the decision (Hold, because there is no evidence); no on rollout readiness. The report cannot be better than the runs behind it.
- **A5.** The tutor wrote this from the five files; no separate AI-chat run for the decision layer (step 4).
