---
opportunity: Meridian Retail Group (MRG), click & collect pickup-failure recovery pilot
date: 2026-12-13
kata: K 10.W.8 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian or EPAM facts. Dmitry to confirm or change.
built_on: 1000-wide/00-rfp.md, 01-qualification.md, 02-solution.md, 02-review.md, 03-staffing.xlsx, 04-estimate.xlsx, 05-plan.md, 05-timeline.md, 06-ai-native.md
---

# Proposal pack: click & collect pickup-failure recovery pilot

**Read this first.** The RFP is our own K 10.W.1 draft, not an MRG document. Every price is built on placeholder rates (no EPAM rate card). No named reference customer, no named team lead and no real EPAM policy check exist. Section 5 lists what is open. Nothing here is ready to send.

---

## 1. Executive summary (one page)

**We fix the failed pickup with rules first, and we add AI only where the pilot data shows it beats them.** MRG loses about 7% of click & collect orders at the counter because of phantom stock (case input). We propose a 27-week pilot that measures the real cause first, then builds a stock-confidence rule, customer messages with refund timing, and a store confirm-or-hold task. It runs in 20 pilot stores for 90 days against matched control stores [A: store count].

**Why us (3 themes)**
1. **We are already inside the platform.** EPAM is one of the three SIs on MRG (Case A). We know the strangler rule, the read-only SAP feed and the commercetools / Apollo / Kafka / EKS stack. [A: EPAM's real role on MRG's workstreams is not in the case.]
2. **Rules first.** The default answer is no AI. This is criterion 1 (30 points) and follows the opportunity brief (`100-final/opportunity-brief.md`).
3. **Governed AI delivery and a real handover.** AI use in our own delivery is bounded per phase, with named human sign-offs (`06-ai-native.md`). Handover ends only when MRG's product team ships one rule change unaided (`02-solution.md` §2, P3).

**Commercial model: hybrid.** Discovery (P0, 4 weeks) is time-and-materials with a cap of about $105k. The price for build, pilot and handover (P1-P3) is fixed only after MRG's Head of Retail Ops signs the baseline. The 70% target is a measured goal reviewed at day 90, never a payment condition. Indicative total about **$714k** against the $1.0M ceiling, on **placeholder rates** (`04-estimate.xlsx`).

**Top risk and mitigation.** No usable store channel for the confirm-or-hold task, or SAP sync too slow for a rules check (score 16, `01-qualification.md` R1). Mitigation: a 5-working-day spike in P0 on one store, a frozen event/API schema before build, and a fallback to customer messaging only. If the baseline shows under 60% of cancellations are stock-driven, we stop and re-scope with MRG.

**Team.** Lead: EPAM tech lead [unnamed: no name available]. Balanced team, peak about 10 FTE, 45.5 FTE-months allocated (`03-staffing.xlsx`). Sub-vendor N&N builds only the store-side adapter behind a contract we own [A: placeholder name]. **Reference: none named.** The RFP asks for two (criterion 3); see open item O1.

---

## 2. RFP response matrix

Criteria, weights and requirements are from `00-rfp.md` §5. "Evidence" is a named section or file. Training artefacts (M500-M900) are sandbox or Case A work, **not client references**.

| # | Criterion | Weight | How we meet it | Evidence |
|---|---|---|---|---|
| 1 | Solution fit | 30 | Rules-first design: baseline, stock-confidence rule, customer messages, store task. AI only through a change request if pilot data beats the rules. Phases P0-P3 with entry and exit artefacts. | `02-solution.md` §1, §2, §7; `100-final/opportunity-brief.md` |
| 2 | Price | 20 | Hybrid: P0 T&M with cap; P1-P3 fixed after the signed baseline. Cost split into labour, ramp-up, dependency wait, N&N coordination, contingency (6.9% of cost, below the 15-20% rule of thumb, flagged) and a separate 15% margin. Indicative price about $714k. | `04-estimate.xlsx` sheets 2, 4, 6; §3.2 below |
| 3 | Team and references | 15 | Role-based Balanced team, senior delivery manager and tech lead on-shore for the whole engagement. **Gap:** no named leads, no references. | `03-staffing.xlsx` (Balanced, Recommendation tab); O1, O2 |
| 4 | AI governance and data protection | 15 | Synthetic or masked data only; tool allow-list; turn-key compliance shape with PII assessment and DPO sign-off on the P1 entry path; human-owned decisions list; evaluation by pilot vs control. A bid with no answer here is disqualified. | `02-solution.md` §3 (Data), §4; `06-ai-native.md` §1, §2, §4; type of evidence: `900-wide/04-evidence.md` (sandbox, not MRG) |
| 5 | Delivery risk and cutover safety | 10 | Strangler only, no downtime. Tested rollback is a P1 exit criterion and a go-live gate. Phase 2 dependency stated: pilot uses the Phase 1 SAP read feed only; Phase 2 data is a priced change request. | `02-solution.md` §2, §5.6; `05-plan.md` §1 (M4, M5); type of evidence: `800-wide/04-incident-runbook.md`, `800-wide/06-readiness-brief.md` (cart-api, Case A) |
| 6 | Knowledge transfer to MRG | 10 | Pairing from P1 start, MRG engineer owns one rule from week 6, two pairing sessions per MRG engineer, P3 exit needs one unaided rule change. Champion network by role. | `05-plan.md` §3.1, §3.3; `02-solution.md` §2 (P3) |

---

## 3. Pulled-in sections

### 3.1 Solution (from `02-solution.md`)

- **Approach.** Measure the baseline on 12 months of Snowflake data, prove the store channel, then build rules, messages and the store task. Pilot 90 days against control stores. Hand over with pairing throughout.
- **Phases (27 weeks from kickoff [A]).**

| Phase | Duration | Exit (short) |
|---|---|---|
| P0 Discovery and baseline (T&M) | 4 weeks | Baseline signed by Head of Retail Ops; stock-driven share stated (stop rule under 60%); store-channel spike (cap 5 working days); event/API schema v1 frozen; P1-P3 price agreed |
| P1 Build, rules-first | 6 weeks | Rules, messages and store task in staging; test report passed; rollback tested; Privacy & Legal sign-off; N&N work accepted by the EPAM tech lead's written note |
| P2 Pilot | 13 weeks (90 days) | Day-90 review pack; go/no-go signed by MRG VP Digital; a miss on 70% is a finding |
| P3 Handover | 4 weeks | Runbook and rule config with MRG product team; one unaided rule change; acceptance by the Lead Architect |

- **N&N (sub-vendor, placeholder).** Store-side adapter only, behind a schema EPAM owns. Acceptance only by written note from the EPAM tech lead; silence for 3 working days is rejection; 15% payment retained to the P2 day-90 exit. Fallback: customer messaging only.
- **Compliance shape.** Turn-key via an RFP-led bid [A]; not checked against the real EPAM GenAI policy.
- **Out of scope.** Writing to SAP, the six regional CRMs, loyalty, ML personalisation, payment and PSD2 SCA, anything beyond the 20 pilot stores.

### 3.2 Staffing and estimate (from `03-staffing.xlsx`, `04-estimate.xlsx`)

Source files (not inlined): [`03-staffing.xlsx`](03-staffing.xlsx), [`04-estimate.xlsx`](04-estimate.xlsx).

| Variant | FTE-months | Peak FTE | Timeline |
|---|---|---|---|
| Lean | 39.5 | 7.75 | +4 weeks |
| **Balanced (chosen)** | **45.5** | **10.25** | **on plan (27 weeks)** |
| Fast | 50.5 | 16.75 | -2 weeks |

Estimate on Balanced, **placeholder rates** (no rate card). I recomputed the totals in Python from `build-estimate.py` because the workbook has no cached values; the learner opened the workbook in Excel on 2026-12-13 but did not confirm these totals.

| Line | FTE-months | Cost $ |
|---|---|---|
| 1+2 Productive effort + ramp-up (the 45.5 of Balanced) | 45.5 | 553,000 |
| 3 Dependency wait absorbed by EPAM (5 days, 4 senior seats) | 0.92 | 16,628 |
| 4 N&N coordination (15% of N&N effort) | 0.60 | 10,800 |
| 5 AI inference | 0 | 0 (rules-first, by design) |
| 6 Subtotal | 47.02 | 580,428 |
| 7 Contingency (5-risk register, expected value) | 3.30 | 40,108 |
| 8 Cost + contingency | | 620,536 |
| 9 Margin, separate line, 15% | | 93,080 |
| **10 Indicative price** | | **about 713,600** |

Split: P0 T&M cap about $105k (P0 labour x 1.15); P1-P3 fixed about $608k, set at P0 exit. Headroom to the $1.0M ceiling about $286k, **but the ceiling is "year one build and run" and this price has no run cost** (O5).

### 3.3 Plan (from `05-plan.md`, `05-timeline.md`)

Eight milestones, weeks from kickoff: M1 kickoff (W0); M2 baseline signed and stop rule checked (W4); M3 P1-P3 price fixed (W4); M4 build done in staging (W10); M5 go-live checklist signed, pilot starts (end W10); M6 midpoint check (W17, not a payment gate); M7 day-90 review and go/no-go (end W23); M8 handover accepted (W27). Governance: monthly steering chaired by Eva Müller (sponsor; written authority not confirmed), two-week sprints and retros, N&N gate per delivery. Full table and picture: [`05-plan.md`](05-plan.md), [`05-timeline.md`](05-timeline.md).

### 3.4 AI-native delivery (from `06-ai-native.md`)

Six delivery phases (intake, plan, build, validate, handoff, learn), each with an L1-L2 target by month, a metric with a denominator and a named human sign-off. No L3 target: the theory says most projects should aim for L2. No baseline exists, so each target is a commitment to measure from kickoff. Tools come from the course Materials allow-list only. Delivery-team tooling is treated as EPAM-internal overhead and is not in the price [A]. Full section: [`06-ai-native.md`](06-ai-native.md).

---

## 4. Reconciliation log (drifts found and patched)

I read 00-06 end to end against each other. Patches were made in the source files so the pack and the sources agree.

| # | Drift | Where | Patch |
|---|---|---|---|
| D1 | Day-90 review at "kickoff + 90 days" cannot hold once P0 and P1 come first (about kickoff + 23 weeks) | `00-rfp.md` §6 vs `02-solution.md` §2, `05-plan.md` §1 | RFP §6 now has two rows: pilot start at kickoff + 10 weeks, day-90 review at pilot start + 90 days. Removed the "date conflict" notes in `02-solution.md` and `05-plan.md` |
| D2 | Review concern 1 (schema not in P0 exit, spike uncapped, Phase 2 stretching P1 silently) was unapplied, yet `04-estimate.xlsx` (R1, A2, A7) and `05-plan.md` assumed it | `02-review.md` vs `02-solution.md` §2, §5.6 | Added frozen schema v1 and 5-working-day spike cap to the P0 exit; Phase 2 data is now a priced change request. Same cap added to the M2 exit in `05-plan.md` |
| D3 | Review concern 3 (MRG commitments unpriced) was unapplied, yet estimate R4, R5, A4, A5 assumed it | `02-review.md` vs `02-solution.md` §5 | Added: names due by P0 exit, late naming and Legal slips move P1 day-for-day (first 5 working days of the Legal delay absorbed by EPAM, as priced in the estimate); devices unconfirmed at P0 exit are excluded from the 14-of-20 count |
| D4 | Fixed price covered "P1-P2" in the solution and plan, "P1-P3" in the estimate and commercial sheet | `02-solution.md` §2, `05-plan.md` M3 vs `04-estimate.xlsx` sheet 6 | Changed to P1-P3 in the solution and plan |
| D5 | `06-ai-native.md` names tools (DIAL, CodeMie, GitHub Copilot, M365 Copilot) with no cost line in `04-estimate.xlsx` | `06-ai-native.md` vs `04-estimate.xlsx` | Treated as EPAM-internal overhead, not billed to MRG (stated in the pack and in `06-ai-native.md` open item 1). **My assumption, not confirmed with EPAM finance** (O6) |
| D6 | Risk numbering differs: R3 in the qualification memo is references and criterion 4; R3 in the estimate is N&N delivery | `01-qualification.md` vs `04-estimate.xlsx` sheet 4 | Not renumbered. `04-estimate.xlsx` sheet 4 already says the memo's R3 is a bid-eligibility risk and is not priced. Noted here so a reader does not mix them |
| D7 | 45.5 FTE-months in staffing vs 47.02 in the estimate | `03-staffing.xlsx` vs `04-estimate.xlsx` | Not a conflict: lines 3-4 (wait, N&N coordination) add 1.52 on top. Shown explicitly in §3.2 |

**Checked and consistent:** phase lengths 4 + 6 + 13 + 4 = 27 weeks in 02, 03 (Balanced), 05; stop rule under 60% in 01, 02, 04, 05; hybrid commercial model and "70% is not a payment condition" in 01, 02, 04, 05, 06; N&N acceptance rule in 02, 04, 05; the 15% retention to the P2 day-90 exit in 02, 05.

---

## 5. Open items log (going into the bid defence)

| # | Open item | Why it matters | Owner (role) |
|---|---|---|---|
| O1 | **No named reference.** Criterion 3 asks for two comparable retail or click & collect references with contactable owners. Win theme 3 rests on training artefacts only. | Weak criterion 3 (15 points); qualification R3 | EPAM account lead |
| O2 | **No named team lead or delivery manager.** All roles are role titles. | Criterion 3; the exec summary needs one name | EPAM delivery director |
| O3 | **Rates are placeholders; margin 15% is mine.** No EPAM rate card or Fix Bid Deal Review policy used. Price about $714k is a structure demo, not a quote. | Criterion 2; whole commercial section | EPAM finance / deal review |
| O4 | **Contingency 6.9% of cost**, below the 15-20% rule of thumb. Decide whether to reserve more (a P80 view). Probabilities and exposures are my estimates. | Price credibility | Delivery manager |
| O5 | **Ceiling vs scope.** $1.0M is "year one build and run" [A, from my 100 brief]. The price has no run cost. | Could break the ceiling | MRG procurement (via clarification question) |
| O6 | **AI tooling cost** for delivery is assumed internal overhead, not billed. | D5 | EPAM finance |
| O7 | **Price hold vs re-quote.** RFP §7 says bids hold price for 90 days; our P1-P3 price is re-quoted at P0 exit (about kickoff + 4 weeks, day 77 from issue, inside the hold window from day 21 to day 111). Say in the bid whether the indicative total is a cap. | Contract wording | EPAM delivery manager + legal |
| O8 | **MRG tool allow-list** (DIAL, CodeMie?) and **legal basis for customer messaging** unanswered. | Criterion 4 (disqualifier if unanswered) | MRG Privacy & Legal (Asha Sundaram) |
| O9 | **EPAM GenAI policy and Data Classification Matrix** not checked; compliance shape "turn-key" is unverified. | Criterion 4 | Delivery lead + EPAM legal |
| O10 | **Store channel unknown** (can stores receive a confirm-or-hold task? F = 2 in the brief). Resolved only by the P0 spike. | Top risk R1 (16) | MRG Retail Ops + EPAM tech lead |
| O11 | **20 stores, 90 days, 70% target, weights and the panel** are my assumptions; David Park and Eva Müller have not seen them. | Whole RFP basis | Learner / MRG |
| O12 | **Sponsor written authority** (Eva Müller) not confirmed. | Governance, `05-plan.md` §2 | MRG |
| O13 | **N&N is a placeholder** sub-vendor; its area and rates are not real. Review concern 2's gate rules (3 working days, 15% retention) are suggested numbers, not policy. | Criteria 1, 5 | EPAM tech lead |
| O14 | **Phase lengths, FTE, levels, shore mix and ramp** are all [A]. | Plan and estimate | Delivery manager |
| O15 | **Dates are relative** (weeks from kickoff); no MRG calendar or peak-season check. | Plan | MRG Retail Ops |
| O16 | **Not run:** competitive-context step (01), Mermaid render of `05-timeline.md`, a fresh-session review of 04-07. The three patches D1-D3 were not re-reviewed. | Quality | Learner |
| O17 | **Workbook totals** (47.02 FTE-months, about $714k) come from my Python replica of `build-estimate.py`; `04-estimate.xlsx` has no cached values and no spreadsheet app was available here. | Price accuracy | Learner (open in Excel, compare) |
| O18 | **Carry-forward packs M200-M900** were used only as types of evidence (matrix column), not as inputs for numbers. `900-wide/04-evidence.md` is a stdlib sandbox, not the real cart-api. | Criteria 4, 5 | Learner |
