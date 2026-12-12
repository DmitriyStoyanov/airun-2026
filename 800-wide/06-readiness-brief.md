# 06 — Readiness-and-support brief: `cart-api` (Cloud Operations & Support Pack)

**Kata:** K 8.W.6 — Assemble the readiness-and-support brief (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Built from:** `01`–`05` in this folder (no fallback sample used)
**Status:** DRAFT (write mode). Compiled by the tutor from your files; nothing was run against a cluster. `UNKNOWN` means the pack does not contain the answer; it is not a guess.

## Verdict (read this first)

**Not ready to operate and support.** The deploy path, the failure runbook and the cost number exist on paper, but nobody is named to be paged, no alert or kill-switch is confirmed to exist, and the rollback is not proven. **One blocker: no named on-call owner, so a 2 a.m. OOM has nobody to receive it.**

## Headlines from the pack

| Area | Headline | File |
|---|---|---|
| Where it runs | 8 components; floor (LB, cluster, Postgres, Redis, DIAL, model hosting, observability) is `[ops]`; app behaviour and the "good summary" bar are `[mine/Product]` | `01` |
| Deploy | 3 replicas, 512Mi limit, shared `/healthz` for both probes, image `:latest`; first draft already had limit, probes, `secretKeyRef`. Real gaps: no CPU, no PDB, no securityContext, secret rotation | `02` |
| Pipeline | GitHub Actions to ECR to EKS (my assumptions). OIDC and token scope present; tag pinning, scanning, rollback partial; image signing missing; silent `sed` failure | `03` |
| Top failure | OOMKilled after the summarise-step release. H1 limit too low, H2 leak, H3 slow gateway piles up requests. Memory graph decides H1 vs H2 | `04` |
| Cost | $1,500 rent + $15,000 AI meter = **$16,500/month**; 91% of it is the meter | `05` |

## Deploy and rollback path

CI builds, tests, scans (Trivy) and pushes a `${GITHUB_SHA}` tag to ECR, then applies the manifest and waits on `rollout status` (`03` §2). Rollback is **manual**: `kubectl rollout undo`, valid only if the previous revision is a SHA tag (`04` §5 row 4). Two open holes: the CI has no `if: failure()` undo or smoke test (`03` §3 #6), and `02` still shows `:latest`, so anything applied from the raw manifest may not roll back to the intended build.

## Top failure and its runbook

`cart-api` pods OOMKilled / CrashLoopBackOff after a release: 5-row runbook in `04` §5 (detection, diagnosis, fix, rollback, owning tier). Mitigate by rollback first, then right-size memory from measured p95. Alert names, thresholds and the on-call rotation in it are placeholders.

## Monthly cost and cap

**$16,500/month** (`05` §2). Proposed on the DIAL `cart-summarise` key: alert at $16,500 (110%), hard cap $18,000 (120%), daily alert above $750 (`05` §6). Ship threshold $20,000 is my placeholder. The cap bounds the AI meter only; rent is not billed through DIAL.

## The six readiness questions

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | How does it deploy and roll back? | Push to `main` → build, scan, push SHA tag, apply, wait. Rollback by hand with `rollout undo`; no automatic revert. **Partly proven only:** not run, and `:latest` in `02` conflicts with the SHA tag in `03`. | `02` §2, `03` §3, `04` §5 |
| 2 | Who gets paged? | `UNKNOWN — owner needed`. Case A names no on-call rotation or checkout product owner. | `04` §5 note, `05` §4 |
| 3 | What is monitored? | `UNKNOWN — owner needed` whether any of it exists. Signals I proposed: pod restarts > 3 in 10 min, memory working set > 80% of limit, error rate and p95 latency after a deploy, DIAL p95 and errors. The memory alert is marked "to be created". | `04` §5 row 1, `04` §7 |
| 4 | Cost per month and the cap? | $16,500/month. Alert $16,500, hard cap $18,000 on the AI meter. **Proposed, not configured;** budget owner is a role (checkout product team), no name. | `05` §2, §4, §6 |
| 5 | What is the kill-switch? | `UNKNOWN — owner needed`. No feature flag for the summarise step is known. The only lever in the pack is the DIAL hard cap, and whether `cart-api` falls back to a cart without a summary when the gateway refuses is unconfirmed. | `04` §7.3, `05` §6 |
| 6 | Which tier owns the top two ticket types? | See handover below. | `04` §5 row 5, `05` |

## T1–T3 support handover (top two ticket types)

| Ticket type | Resolves at | Follows |
|---|---|---|
| 1. `cart-api` pods OOMKilled / CrashLoopBackOff after a release | **T1** takes the alert and runs diagnosis steps 1–2; **T2** runs the rollback and the pre-approved memory bump; **T3** only for a leak or the summarise-step code | Runbook `04` §5 |
| 2. Cart summary missing or degraded, or AI spend alert / cap hit | **T2**: checks the DIAL key and spend against the cap and decides raise vs let it stop; **T3** only if the fallback path is broken. **No playbook exists yet** | None: this row is my inference from `05`, the pack has no ticket data. Write the playbook next. |

Ticket type 2 is not from real tickets. Replace it with the real second-most-common ticket once you have one.

## Maturity row

| | |
|---|---|
| **Weakest evidenced dimension** | **AI Capabilities: L1 (Assisted)** |
| **File behind the score** | `02`, `03`, `04`: AI was used to draft and audit (manifest, workflow, audit tables), but no agent works inside the ops or support flow. Rollback, triage and the support note are all manual. |
| **Agent to spec** | An **incident-and-support commander**: triages the first three minutes of an OOM alert (describe pod, memory graph, last deploy), drafts the support note, and hands T2 a ranked cause list. Per Block 6 of `modules/800-infra-oper/800-wide-theory.md`. |
| Other dimensions | **Performance Tracking: L1, close second.** `05` is an estimate and a proposed cap; nothing shows live spend tracking, so L2 cannot be evidenced from `01`–`05`. **Reusability, AI Champions, Daily Active Users: `UNKNOWN`.** The pack has a runbook as a file, but no evidence it lives in version control, and nothing about people or habits. |

Cross-check, outside this pack: your 020 Kata 3 scored the 1599-BURB-SUP team Capabilities L1 as well. That is a different subject (your real stream, not `cart-api`), so I did not use it as evidence here.

## Open items

1. Name the on-call owner and the spend owner (Q2, Q4): the blocker.
2. Confirm whether a summarise feature flag and a no-summary fallback exist (Q5).
3. Confirm which alerts exist today, and create the memory > 80% alert (Q3).
4. Fix `:latest` in `02` and the silent `sed` step in `03`, then prove one `rollout undo` in staging (Q1).
5. Verify token prices in `05` against the current list.

## Assumptions in this brief

- All numbers, thresholds and owners are carried over from `01`–`05`, where most are my placeholders (see each file's assumptions section). None is an MRG fact.
- Ticket type 2 and the maturity scoring are my drafts for you to confirm or overrule; the score was assigned by me, not checked by an independent run.
- This is the carry-forward into the Security module (900) and Delivery & Project Management (1000): the open items above are their first questions.

## Sources

- `modules/800-infra-oper/800-wide-katas.md`, Kata K 8.W.6
- `modules/800-infra-oper/800-wide-theory.md`, Block 5 (support tiers), Block 6 (maturity ladder, agent per dimension)
- `800-wide/01-stack-map.md` … `800-wide/05-cost-estimate.md`
