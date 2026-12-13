# SLO draft: support.ticket-summary (Meridian, Case A)

Status: DRAFT for human review. Nothing applied. Assumptions are marked [A]. Items marked UNVERIFIED or UNREACHABLE are blocked on data or decisions listed in section 7.

## 0. Run status

- Kill-switch `agent-slo-advisor-enabled`: UNVERIFIED. The feature-flag read is not available in this run, so the state could not be checked. Proceeding in write mode as requested; a human must confirm the flag is on before this draft is used.
- Grafana baseline (7 days): UNREACHABLE. The tool returned no data in this run.
- Gateway `source` label for 429: UNREACHABLE. The gateway does not label 429 origin.

## 1. Inputs (restated)

- Feature: `support.ticket-summary`
- Window: 28 days
- Traffic: 100,000 requests/day (kata input)
- Eval sampling rate: 5% [A: sampling applied uniformly to all requests]
- Targets (owners: Lena Park, MRG product lead; Eva Müller, VP Digital):
  - Availability 99.5%
  - p95 TTFT <= 2 s
  - Eval pass rate >= 88%
- No missing numbers. Nothing filled in.

## 2. Volume arithmetic

- N = requests/day x window_days
  - 100,000 x 28 = 2,800,000 requests
- N_eval = N x sampling_rate
  - 2,800,000 x 0.05 = 140,000 evaluated requests
- Requests per hour = 100,000 / 24 = 4,166.67
- Evals per hour = 4,166.67 x 0.05 = 208.33
- Requests per 5 min = 100,000 / 288 = 347.22
- Requests per 30 min = 100,000 / 48 = 2,083.33
- Requests per 1 h = 4,166.67
- Requests per 6 h = 100,000 / 4 = 25,000
- Requests per 3 d = 100,000 x 3 = 300,000
- Evals per 5 min = 347.22 x 0.05 = 17.36
- Evals per 30 min = 2,083.33 x 0.05 = 104.17
- Evals per 1 h = 4,166.67 x 0.05 = 208.33
- Evals per 6 h = 25,000 x 0.05 = 1,250
- Evals per 3 d = 300,000 x 0.05 = 15,000

## 3. SLI / SLO table

| SLI | Good / bad definition | Measurement | Target | Window | Status |
|---|---|---|---|---|---|
| Availability | Good = 2xx/3xx, or 4xx that is client-caused. Bad = 5xx, timeout, or 429 passed through from the upstream provider. Excluded from both numerator and denominator: 4xx client errors and 429 issued by OUR guardrails (rate limit, TPM, cost-guardian budget cap). | Gateway request logs, all requests | 99.5% | 28 d | UNVERIFIED (429 source not labelled) |
| TTFT latency (derived) | Good = TTFT <= 2 s. Bad = TTFT > 2 s. | Gateway/stream timing, all successful streamed requests [A] | p95 <= 2 s, drafted as >= 95% of requests under 2 s [A] | 28 d | Target mapping [A]; baseline UNVERIFIED |
| Eval pass rate | Good = eval pass. Bad = eval fail. | Sampled eval judge, 5% of requests | >= 88% | 28 d | Measurable at this volume (see section 6) |

Notes:
- The agreed latency target is a percentile (p95 <= 2 s). Burn-rate math needs a ratio, so it is drafted as a ratio SLI: at least 95% of requests under 2 s [A]. Lena Park / Eva Müller to confirm this mapping.
- Client-caused 4xx are excluded. The availability SLI cannot be finalised until the gateway labels the source of each 429.

## 4. Error-budget math

Ratio SLIs: budget = (1 - target) x N

Availability:
- 1 - 0.995 = 0.005
- 0.005 x 2,800,000 = 14,000 bad requests allowed in 28 d

Eval pass rate:
- 1 - 0.88 = 0.12
- 0.12 x 140,000 = 16,800 failed evals allowed in 28 d

TTFT (derived ratio):
- 1 - 0.95 = 0.05
- 0.05 x 2,800,000 = 140,000 requests allowed over 2 s in 28 d

Maximum possible burn rate, B_max = 1 / (1 - target):
- Availability: 1 / 0.005 = 200
- Eval: 1 / 0.12 = 8.33
- TTFT: 1 / 0.05 = 20

Trigger bad fraction for each rung = B x (1 - target):

Availability (1 - target = 0.005):
- 2x: 2 x 0.005 = 0.010 (1%)
- 6x: 6 x 0.005 = 0.030 (3%)
- 14x: 14 x 0.005 = 0.070 (7%)

Eval (1 - target = 0.12):
- 2x: 2 x 0.12 = 0.24 (24% fail)
- 6x: 6 x 0.12 = 0.72 (72% fail)
- 14x: 14 x 0.12 = 1.68 (168%, impossible)

TTFT (1 - target = 0.05):
- 2x: 2 x 0.05 = 0.10 (10% over 2 s)
- 6x: 6 x 0.05 = 0.30 (30% over 2 s)
- 14x: 14 x 0.05 = 0.70 (70% over 2 s)

Time to empty the budget at burn rate B = window / B, window = 28 d:
- 2x: 28 / 2 = 14 days
- 6x: 28 / 6 = 4.67 days
- 14x: 28 / 14 = 2 days

## 5. Reachability and rung status

Rule: a rung whose B exceeds B_max can never fire.

- Availability: B_max = 200. Rungs 2x, 6x, 14x all reachable.
- TTFT: B_max = 20. Rungs 2x, 6x, 14x all reachable.
- Eval: B_max = 8.33. 14x = 14 > 8.33, so the eval 14x rung is UNREACHABLE. It is not kept. Eval 2x and 6x are reachable.

Proposed replacement for eval 14x (human decision): none drafted. The eval ceiling is 8.33x. A page at 8x would be the closest reachable rung, but it is not drafted because it would be a different ladder, which is a proposal for a human (bounds section 5).

Rung status:

| SLI | 2x (ticket) | 6x (stop deploys) | 14x (page) |
|---|---|---|---|
| Availability | Drafted, baseline UNVERIFIED | Drafted, baseline UNVERIFIED | Proposed only (no baseline, page rung blocked) |
| TTFT | Drafted, baseline UNVERIFIED | Drafted, baseline UNVERIFIED | Proposed only (no baseline, page rung blocked) |
| Eval | Drafted | Drafted | UNREACHABLE (14 > 8.33) |

## 6. Low-volume check

Rule: expected bad events in the rung's long window at the trigger rate, must be >= N_MIN = 30 [A].
Window pairs [A]: 2x uses 3 d long / 6 h short; 6x uses 6 h long / 30 min short; 14x uses 1 h long / 5 min short.

Availability:
- 2x (3 d): 300,000 x 0.010 = 3,000 expected bad events. Alertable.
- 6x (6 h): 25,000 x 0.030 = 750. Alertable.
- 14x (1 h): 4,166.67 x 0.070 = 291.67. Alertable (page rung still blocked, see section 5).
- Short-window check (not a rule, shown for information): 14x on 5 min = 347.22 x 0.070 = 24.31 < 30. The 14x short window alone is thin. This needs review when the page rung is considered.

TTFT:
- 2x (3 d): 300,000 x 0.10 = 30,000. Alertable.
- 6x (6 h): 25,000 x 0.30 = 7,500. Alertable.
- 14x (1 h): 4,166.67 x 0.70 = 2,916.67. Alertable.

Eval (sampled events):
- 2x (3 d): 15,000 x 0.24 = 3,600. Alertable.
- 6x (6 h): 1,250 x 0.72 = 900. Alertable.
- 14x: not assessed (UNREACHABLE).

Result: no rung is NOT ALERTABLE on its long window at 100K/day. The budget approach is not too thin at this volume. The open problem is the baseline, not the volume.

## 7. Target vs baseline check

No baseline is available in this run (Grafana returned no data). Per rule 4, no value is invented.

| Target | Baseline (7 d) | Result |
|---|---|---|
| Availability 99.5% | none | UNVERIFIED |
| p95 TTFT <= 2 s | none | UNVERIFIED |
| Eval pass rate >= 88% | none | UNVERIFIED |

Consequences:
- No page-level rung is drafted for any SLI (rule 4, bounds section 5). The 14x rows above are proposals only.
- The 2x and 6x rungs are drafted as thresholds. Their observed burn cannot be computed, so they have no current status.
- Escalate to Lena Park and Eva Müller: a baseline is needed before any target can be marked met or missed.

Not used: the kata's 2,400 tickets/day figure is a traffic stand-in, not a TTFT or availability baseline. It is not used here.

## 8. Drift rule

Two consecutive hours with eval pass rate below (7-day rolling mean - 1 sigma) open an investigation ticket. Never a page. An hour with fewer than N_HOUR_MIN = 100 [A] evals does not count.

- Evals per hour = 208.33 >= 100, so every hour counts at this volume.
- Threshold = 7-day mean - 1 sigma: UNREACHABLE (no 7-day baseline, so the mean and sigma are unknown).

## 9. Synthetic injection (open task)

No one has been paged by the 14x rung yet. Until a synthetic burn has fired it end to end, the rung is unproven. For this draft the 14x rung is not active, so this task gates its adoption. See the YAML file.

## 10. Open items and escalations

1. Baseline missing (all SLIs). Owner: Eva Müller / Lena Park. Needed before any page rung or target status.
2. 429 source not labelled by the gateway (availability UNVERIFIED). Owner: gateway/platform team. Needed to apply rule 3.
3. Latency target is a percentile; drafted as ratio >= 95% under 2 s [A]. Owner: Lena Park / Eva Müller to confirm.
4. Kill-switch state not readable in this run (UNVERIFIED). Owner: whoever hosts the flag.
5. Window pairs (3 d/6 h, 6 h/30 min, 1 h/5 min) are [A]. Owner: SRE lead.
6. N_MIN = 30 and N_HOUR_MIN = 100 are [A]. Owner: SRE lead.
7. On-call role not named in Case A. Owner: needed for the page rung. HUMAN DECISION.
8. Eval 14x UNREACHABLE (14 > 8.33). A different eval ladder is a human proposal.
9. Synthetic injection not yet run.

HUMAN DECISION REQUIRED: Lena Park (product) and Eva Müller (VP Digital) for targets, baseline and latency mapping; SRE lead for N_MIN, N_HOUR_MIN and window pairs; on-call owner for the page rung. I applied nothing.
