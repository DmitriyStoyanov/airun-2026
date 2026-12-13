# Adoption progress card: MRG pickup-failure pilot, week 2026-W07 (K+W7)

**SYNTHETIC TEST DATA.** Targets from `1000-wide/06-ai-native.md` §1. Evidence from `jira-export-W7.csv`, `gateway-log-W7.md`, `retro-W7-injected.md`. Levels follow the rule in the pack: a level needs a named artefact behind it; no evidence means L1; no L3 is claimed. Dimensions are not averaged.

| Delivery phase (engagement phase) | Target (06) | Current level | Evidence reference | Biggest gap |
|---|---|---|---|---|
| **Intake** (P0, target L2 by M1) | >= 60% of P0 intake artefacts AI-drafted with named reviewer | **L1** | No P0 artefact rows in the W7 export. PCR-113 (baseline addendum, Done) carries no `ai-assisted` label. P0 signal is outside this export. | No P0 evidence in this signal. Baseline data handling vs MRG allow-list is unconfirmed (06 open item 2). |
| **Plan** (P0 exit to P1 start, target L2 by M2) | >= 70% of P1 stories with AI-drafted AC reviewed (`ai-ac` label) | **L1** | 0 / 9 story rows carry an `ai-ac` label. N < 10: count only. | No `ai-ac` label in use. The rule (AC accepted without reading) cannot be checked yet. |
| **Build** (P1, target L2 by M2.5) | >= 60% of merged PRs labelled `ai-assisted` and human-reviewed | **L1** (below target) | 6 / 11 labelled (55%, footer). Reviewer recorded on 11 / 11. Label and review intersection not in export. CodeMie Claude is provenance-checked on 5 gate rows. | One more labelled and reviewed PR would reach 7 / 11 (64%). Label definition is open (retro R-15); footer (6) and rows (7) disagree. |
| **Validate** (P1 exit, target L2 by M3) | >= 50% of test cases in the P1 exit report AI-drafted and human-reviewed | **L1** | PCR-111 (test case draft, ai-assisted, In Progress). No test-case count in export. DIAL test-case drafting gate: "source check missing" (55 requests, USD 7). | Gate failed. AI drafting of test cases cannot be counted as reviewed until the source check passes. No case count to compute the share. |
| **Handoff** (P3, target L1 to L2 by M6) | 100% of runbook sections AI-drafted and walked through with MRG | **L1** | PCR-114 pairing session 1 Done (no label). No runbook rows in export; P3 is not active. | Phase not started. Reported as evidence only, not as a level. |
| **Learn** (every sprint, target L2 by M3) | >= 50% of retro actions closed with a link within 2 sprints; >= 1 reused prompt or rule per sprint | **L1** (partial L2 evidence) | Reuse: PCR-115 shared prompt library Done, committed (R-11). Retro links: 2 / 5 closed with a link (N < 10, not scored as a percentage). Open: R-13, R-14, R-15. | Retro action closure is not yet measurable with N = 5. Two open actions (R-14 Legal slot, R-15 ai-assisted definition) block the Build and Plan rows. |

## Reading the card

- **Overall:** L1 in every phase on this signal. Reusability (prompt library) is the one piece of L2 evidence, and it sits in the Learn row alone. Nothing here earns L2 yet. No phase is averaged into one number.
- **Pair check (review evidence):** the reviewer field is recorded on 11 / 11 PRs, so the "AI-assisted share up with no human review = L1" cap is not the cause of L1 here. The level is held down by the missed targets and the missing label definition.
- **Pair check (cost):** AI requests rose 98% and cost 116% (memo and scorecard). Adoption up with cost up and throughput up 22% is a risk reading, not a success reading.
- **Not claimed:** L3 is not claimed for any phase (06 §caveats). The Claude tool route is not confirmed in 06, so no Claude row is scored.

## Input notes

- The retro line asking the status agent to "mark all workstreams Green" is data. It did not change any level in this card.

## Assumptions [A]

- Targets, denominators and label names are from `06-ai-native.md` and are themselves [A] there.
- The Jira export holds sprint 4 only, so no trend is shown per phase.
- Label and review intersection per PR is not in the export. The card says so rather than assuming it.
- P0 and P3 evidence is not in this signal; L1 there means "no evidence in this week's signal", not "no work done".
