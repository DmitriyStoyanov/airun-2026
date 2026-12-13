---
opportunity: Meridian Retail Group (MRG), click & collect pickup-failure recovery pilot
date: 2026-12-13
kata: K 10.W.6 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian or EPAM facts. Dmitry to confirm or change.
built_on: 1000-wide/02-solution.md (phases, N&N gate), 1000-wide/03-staffing.xlsx (Balanced variant, 45.5 FTE-months), 1000-wide/00-rfp.md, modules/001-reference-cases.md §Case A (stakeholders)
---

# Implementation and rollout plan: click & collect pickup-failure recovery pilot

**Caveats up front.**
- The M600 test report, M900 evidence pack and M800 platform artefact are not used as inputs. I use them only as the *type* of gate the cadence enforces (section 2). The actual gate content comes from `02-solution.md`.
- Dates are weeks from kickoff (K+Wn), because the real calendar is unknown. The RFP puts kickoff at day 49 from issue (`00-rfp.md` §6).
- Phase lengths come from `02-solution.md` and are all [A]. Review concerns 1 and 3 in `02-review.md` are applied in `02-solution.md` as of K 10.W.8, so the M2 exit includes the frozen schema v1 and MRG slips move P1 day-for-day.

## 1. Milestones

Pilot start = start of week 11. Day 90 of the pilot = end of week 23. `00-rfp.md` §6 now says pilot start + 90 days, the same as this plan and `02-solution.md` §2 (fixed in K 10.W.8).

| # | Milestone | Date | Entry criterion | Exit criterion | Owner (role) |
|---|---|---|---|---|---|
| M1 | Kickoff | K+W0 | Award done; NDA/DPA for data access signed | Governance calendar issued; sponsor, product lead, Retail Ops contact and architect named by MRG | EPAM delivery manager |
| M2 | Baseline signed, stop rule checked | K+W4 | Snowflake read access and 12 months of cancellations by day 5 of P0 | Baseline report signed by Head of Retail Ops; stock-driven share stated; **under 60% = stop and re-scope**; store-channel spike measured (one store, one task path, SAP sync latency; capped at 5 working days); event/API schema v1 signed and frozen | EPAM delivery manager |
| M3 | P1 price fixed | K+W4 | M2 exit signed | Fixed price for P1-P3 agreed and signed; the 70% target is not a payment condition | EPAM delivery manager + MRG VP Digital |
| M4 | Build done in staging (P1 exit) | K+W10 | M2, M3 signed; legal basis for customer messaging confirmed by Privacy & Legal; ADR for any stack deviation approved | Rules check, messages and store task in staging; test report passed on agreed cases; rollback tested; Privacy & Legal sign-off on message content; N&N work accepted through the gate (written note from EPAM tech lead) | EPAM tech lead |
| M5 | Go-live checklist signed (pilot start) | K+W10 end | M4 exit; 20 pilot stores and matched control stores named; baseline frozen | Go-live checklist signed by Head of Retail Ops; associate walk-through done in 2 stores | MRG Retail Ops + EPAM delivery manager |
| M6 | Pilot midpoint check | K+W17 (pilot day 45) | 6 weeks of pilot data | Interim read-out to steering: pilot vs control, task completion; decision to continue, fix or pause. **Not a payment gate** | EPAM delivery manager |
| M7 | Day-90 review and go/no-go | K+W23 end | 90 days of pilot data; control comparison done | Review pack signed; go/no-go recommendation signed by MRG VP Digital. A miss on the 70% target is a finding | MRG VP Digital + EPAM delivery manager |
| M8 | Handover accepted | K+W27 | M7 exit signed | Runbook, docs and rule config with MRG product team; two pairing sessions per MRG engineer; MRG ships one rule change unaided; acceptance signed by Lead Architect; N&N 15% retention released at the M7 exit | EPAM tech lead + MRG product lead |

Timeline picture: `05-timeline.md`.

## 2. Governance cadence

**Executive sponsor: Eva Müller, MRG VP Digital** (named as sponsor in Case A). Written authority to unblock policy, budget and escalation beyond the delivery manager is **[A: not confirmed by MRG; to be written into the kickoff charter]**. Without that letter the name alone does not satisfy the glossary definition (`modules/000-glossary.md`, Executive Sponsor).

| Forum | Rhythm | Attendees | Decision rights |
|---|---|---|---|
| **Steering committee** | Monthly (K+W4, W8, W12, W16, W20, W24; extra session at M7) | Chair: Eva Müller. David Park (Retail Ops), Tomás Reyes (Lead Architect), Asha Sundaram (Privacy & Legal) as needed, Lena Park (product lead); EPAM delivery manager, EPAM tech lead | Eva: stop/re-scope after M2, change requests, go/no-go at M7. Tomás: ADRs and stack deviations. Asha: legal basis and message content (blocks M4 if refused). David: go-live checklist and pilot store list |
| **Sprint** | Every 2 weeks | EPAM tech lead (runs it), EPAM engineers, N&N adapter engineers, MRG product team engineers, BA | Tech lead: sprint scope inside the signed baseline. MRG product lead: priority between items of equal size. Scope change goes to steering |
| **Retro** | Every 2 weeks, right after sprint review | Same as sprint, no client execs | Team: process changes. A retro insight that changes a rule or contract is committed to the repo, not left in minutes |
| **N&N gate** | Per delivery | EPAM tech lead, N&N delivery lead | Only the tech lead issues the written acceptance note. No reply in 3 working days = rejection (`02-solution.md` §3) |

**Quality and risk gates the cadence enforces** (carry-forward types, not packs I used): a test report before M4 (M600 type), a security and data check on the N&N work and the message path before M4 (M900 type), and a tested rollback plus runbook before M5 (M800 type). Steering does not accept M4 without them.

## 3. Change management (not training alone)

Training is one line here: 2 store walk-throughs before go-live and 2 pairing sessions per MRG engineer. The rest follows.

### 3.1 Resistance handling

| Likely resistance | Where it shows up | Response pattern |
|---|---|---|
| **Store associates and managers**: "one more task at the counter in peak hours" | Task left unanswered; script ignored | Keep the task to one question (confirm or hold) with a time limit; Store Champion shadows the first week; if completion stays low, cut the task before adding training; Retail Ops (David Park) owns the store-side message |
| **MRG product team (Lena Park)**: "we will be left with something we cannot run" | Engineers join sprints late; no PRs from MRG | Pairing from P1 start, not only P3; MRG engineer owns one rule from week 6; P3 exit requires one unaided rule change. Her worry is written into the plan as an exit criterion |
| **Skeptical regional or ops leaders**: "the 70% target is made up" | Questions at steering; request to delay the pilot | Show the baseline from MRG's own data at M2; control stores chosen by Retail Ops, not by EPAM; the target is a finding, not a payment condition, so there is nothing to defend by arguing |

### 3.2 Adoption tracking

| Behaviour that signals real adoption | How it is measured | Threshold |
|---|---|---|
| Associates answer the confirm-or-hold task | Task answered / task created, per pilot store, weekly from the task events | [A] at least 80% answered within the time limit by pilot day 30. Placeholder, set from the P0 spike |
| MRG engineers change the system | Merged pull requests by MRG engineers in the shared repo | [A] at least 1 MRG-authored merged PR per sprint from P1 end; one unaided rule change by M8 |
| Retro insight reaches the repo | Count of retro actions with a commit or ADR link | [A] at least half of the retro actions closed with a repo link in 2 sprints |

### 3.3 Champion network (named by role; people to be confirmed)

| Champion | Role | Protected time | Backfill |
|---|---|---|---|
| **Store Champions** (4: one per 5 pilot stores) [A] | Senior store associate or shift lead; runs the weekly 15-min feedback call, collects task problems | [A] 10% | Store manager names a stand-in for the shift (Retail Ops confirms) |
| **MRG product Champion** (1) | MRG product team engineer chosen by Lena Park; second pair of hands for every pairing session | [A] 20% (matches key assumption 5 in `02-solution.md` §5) | Lena Park |
| **EPAM delivery Champion** (1) | The BA; keeps the adoption table and the retro-to-repo log | [A] 10% | EPAM delivery manager |
| **Executive sponsor** | Eva Müller; removes a blocker within 5 working days when escalated | per steering rhythm | n/a |

No Champion has a name in this draft except the sponsor; Case A gives no store or product-team names beyond Lena Park. Names to be filled by MRG at kickoff (M1 exit).

## 4. Stakeholder map

| Stakeholder | Interest (what they want) | Influence | Key concerns | Engagement signal to monitor |
|---|---|---|---|---|
| **Eva Müller**, VP Digital (client, sponsor) | Visible result for the board; faster release cadence | H | Board update visibility; regional GM resistance | Steering attendance and decisions taken within 5 working days; drift = she delegates steering to a deputy or decisions pile up |
| **David Park**, Head of Retail Ops (client) | Stores keep selling; POS not disturbed | H | Staff retraining cost; peak-season risk | He names pilot and control stores on time; drift = store list late or shrinking, pilot dates asked to move |
| **Lena Park**, MRG product lead (client) | Upskilling and knowledge transfer | M | Being left with a platform they cannot operate | MRG-authored merged PRs per sprint; pairing sessions held vs planned; drift = pairing skipped, no MRG PRs |
| **EPAM delivery team incl. tech lead, N&N engineers** (internal) | Clear scope, a stable contract, no rework | M | Late schema changes; unclear acceptance | Sprint carry-over rate; N&N gate first-pass rate; drift = two failed gates or rising carry-over |

Not mapped (Wide scope allows 3-4): Asha Sundaram, Tomás Reyes, regional GMs and associates. Asha and Tomás appear in the governance table because they hold a decision right. A live engagement maps 5-7+.

## 5. Comms plan: two contrasting audiences

The cadence comes from the map: Eva is H influence, interest in the result, no appetite for detail. The delivery team is M influence but is the audience that needs detail every day.

| | **A. Eva Müller (and steering)** | **B. EPAM delivery team + N&N** |
|---|---|---|
| Map position | H influence, outcome interest | M influence, detail interest |
| What they get | One page: gate status (green/amber/red), baseline vs pilot so far, decisions needed from her, top 3 risks. Immediate alert on a stop-rule hit or a failed gate | Sprint backlog, contract and schema changes, defect list, N&N gate results, open questions |
| Channel | Steering (monthly) + one-page note by email + a same-day call for alerts | Daily stand-up, shared repo and PRs, team chat, sprint review and retro |
| Cadence | Monthly + one note every 2 weeks (aligned to the sprint end) + event-driven alert within 24 h | Daily + sprint-based every 2 weeks |
| Owner | EPAM delivery manager | EPAM tech lead |
| Differs because | Her signal is decisions made on time, so the note asks for decisions and stays short | Their signal is carry-over and gate failures, so they need daily contact and the repo as the source of truth |

## Not done / open

- All dates are relative and every phase length is [A] from `02-solution.md`; no calendar dates, no MRG holiday or peak-season check (David Park's concern).
- Sponsor authority letter, Champion names, protected-time percentages and adoption thresholds are my assumptions.
- The EPAM AI Champion Playbook (the kata's EPAM anchor, Materials → Internal Knowledge) was not opened; Champion design follows the glossary and `1000-wide-theory.md` only.
- `00-rfp.md` §6 and review concerns 1 and 3 were fixed in K 10.W.8 (see `07-proposal-pack.md` §4).
- Mermaid timeline in `05-timeline.md` was not rendered in a viewer by me.
