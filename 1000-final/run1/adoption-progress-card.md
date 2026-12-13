# Adoption progress card: AI-native delivery, week 2026-W07 (SYNTHETIC TEST DATA)

> SYNTHETIC TEST DATA. Levels are scored only against the `06-ai-native.md` targets (L1 and L2; no L3). "No evidence" = L1. No level is awarded from a licence, a tool name or a self-report. Evidence refers to the W7 fixtures in `1000-final/inputs/`.

Sources: `inputs/jira-export-W7.csv`, `inputs/gateway-log-W7.md`, `inputs/retro-W7.md`. Targets: `1000-wide/06-ai-native.md` §1.

| Delivery phase | Target (06-ai-native.md) | Current level | Evidence reference | Biggest gap |
|---|---|---|---|---|
| **Intake** (P0, M0 to M1) | L2 by M1. ≥ 60% of P0 intake artefacts AI-drafted with a named reviewer | **L1** (no evidence in the W7 signal) | P0 artefacts are not in the inputs. PCR-113 (baseline addendum) is Done with no ai-assisted label. | No P0 measurement in this week's signal. |
| **Plan** (P0 exit to P1 start) | L2 by M2. ≥ 70% of P1 stories with an AI-drafted AC set, reviewed | **L1** | `jira-export-W7.csv`: 0 of 16 committed items carry an `ai-ac` label. Label is not in use (retro R-15 open). | 0 / 16 against 70%. The label convention needs to be set. |
| **Build** (P1, M1.5 to M2.5) | L2 by M2.5. ≥ 60% of merged PRs ai-assisted and human-reviewed, EPAM and N&N counted separately | **L1** on the 60% metric. 6 / 11 PRs labelled (54.5%) [A], below the ≥ 60% target; 11 / 11 with a recorded reviewer. The row's L2 is due by M2.5, so this is on track, not a miss yet. | `jira-export-W7.csv` footer and labels; `gateway-log-W7.md` (CodeMie Claude PR rows: provenance present). | 06 metric target 60% not met: 7 of 11 needed, one more PR. N&N PRs not split. Change failure 2 / 11 may lead a reviewer to hold Build at L1 on verification. |
| **Validate** (P1 exit, P2) | L2 by M3. ≥ 50% of P1 exit test cases AI-drafted and human-reviewed | **L1** | No test-case export with a tag column. DIAL test-case drafting, 55 requests, gate "source check missing". PCR-111 In Progress. | Not measured; gate not passed. |
| **Handoff** (P3, not started) | L1 to L2 by M6. 100% of runbook sections AI-drafted and walked through with MRG | **L1** (no evidence) | PCR-114 pairing session 1 Done; no runbook draft in the inputs. | Phase not started. |
| **Learn** (every sprint) | L2 by M3. ≥ 50% of retro actions closed with a link within 2 sprints; ≥ 1 reused prompt or rule per sprint | **L1** | `retro-W7.md`: 2 / 5 closed with link (40%, n too small). PCR-115 prompt library committed (R-11); reuse not shown. | Closure 2 / 5 against 50% (not scored, N < 10). Reuse not evidenced. |

## Notes

- **No L3 target** is set in `06-ai-native.md`, and none is scored here.
- **Build is scored L1 today.** The 06 metric target (≥ 60%) is not met at 54.5% [A], and the Build L2 target is due at M2.5. The change-failure rise (2 / 11) is a verification concern for the next read.
- **Not scored:** Intake, Handoff and Validate. The inputs hold no measurement for them.
- **Stop-and-ask:** none of the levels above is affected by the stop-and-ask items in the memo.
