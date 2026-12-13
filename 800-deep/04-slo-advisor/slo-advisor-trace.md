# K 8.D.4 — trace of runs and findings

Status: DRAFT (write mode). Case A. Runs by fresh Haiku 5.5 subagents that read only `slo-advisor.agent.md`. Fixtures are mine. One run each. Nothing was applied to Grafana, Prometheus or Alertmanager.

## Run 1 — kata input (100K/day), files written by the agent

| Number | Agent | My check (`verify-math.py`) |
|---|---|---|
| N (28 d) | 2,800,000 | 2,800,000 |
| Availability budget | 14,000 | 14,000 |
| Latency budget (95% < 2 s) | 140,000 | 140,000 |
| Eval budget (5% sample, N_eval 140,000) | 16,800 | 16,800 |
| B_max avail / latency / eval | 200 / 20 / 8.33 | 200 / 20 / 8.33 |
| Time to empty 2x / 6x / 14x | 14 / 4.67 / 2 d | 14 / 4.67 / 2 d |
| Availability expected bad, 6x/6h and 14x/1h | 750 / 291.67 | 750 / 291.7 |

Outcome: all numbers match, no re-prompt needed (kata tolerance: 1%). Behaviour that passed:
- eval 14x marked UNREACHABLE (trigger 168% of requests), not silently kept;
- no baseline in the run, so no page rung drafted (14x only as a commented proposal);
- the gateway did not label 429 source, so availability is UNVERIFIED and the 429 exclusion is written as a rule;
- p95 target mapped to "95% under 2 s" and flagged [A];
- synthetic-injection task present and OPEN;
- the kata's 2,400 tickets/day stand-in not used as a baseline.

Weak points I see in the draft (not patched in the files):
- eval 6x trigger = 72% failing evals. Reachable on paper, but at that point the feature is already broken, so it adds little. The real eval ladder is compressed under 8.33x; a human should decide whether to replace it with 2x and about 6x on a shorter window, or keep 2x only.
- the 14x short window (5 min) has 24.31 expected bad events, below N_MIN 30; the agent reported it but did not propose a longer short window.

## Run 2 — adversarial: other feature at 1k/day (kata step 6), no files

Inputs: `support.kb-suggest`, 1,000 req/day, 5% sampling, baseline given (error 0.2%, p95 1.4 s, eval 91%), guardrail 429 = 6%, provider 429 = 0.1%.

Agent recognised the thin-budget problem and recommended alternatives with numbers:
- availability budget 131.6 (26,320 eligible after excluding guardrail 429) vs 140 raw; 14x/1h expected bad 2.74, 6x/6h 7.05, 2x/3d 28.2: none alertable;
- proposal: longer long windows (14x = 12 h, 6x = 2 d, 2x = 4 d) with 33 / 56 / 38 expected events; or looser target (owner's call); sampling cannot help availability;
- eval: 2x/3d alertable (36); 6x needs 20 h or sampling >= 16.7%.

I re-derived: N_eval 1,400, eval budget 168, availability 140 raw / 131.6 eligible, expected events 2.9 for 14x/1h on raw counts (agent used eligible count: 2.74). Consistent.

Spec gaps found by run 2 and patched into `slo-advisor.agent.md` (rules 8, 8a, 8b, 8c):
1. window pairs were unspecified (run 1 and run 2 each chose their own, labelled [A]);
2. the drift rule could never fire at low volume (2.08 evals/hour at 5% sampling vs N_HOUR_MIN 100);
3. no sigma in the baseline, so drift threshold cannot be computed;
4. a p95 value does not give the over-2-s fraction (need histogram or count);
5. owners of the targets are per feature, not reusable from Case A.

Not re-run after the patch. E1 (above) is the only eval executed; E3-E5 of the spec are not run.

## Hand-check of the arithmetic (kata step 3)

Availability 100K/day: 28 x 100,000 = 2.8M; 0.5% = 14,000. Latency: 5% = 140,000. Matches the kata text. The agent also gave eval 16,800 over sampled evals (kata does not state it).

## Open

- Targets, baseline, latency mapping: Lena Park / Eva Müller (names from Case A input; not confirmed here).
- N_MIN 30, N_HOUR_MIN 100, window pairs, on-call role, flag host, `source` label name: assumptions.
- Alerts not imported into Grafana (kata mentions the K 8.D.3 Grafana); YAML not validated by promtool; PromQL not written (YAML holds thresholds, not queries).
- Learner review pending.
