# NFR budgets: live availability (O3, proposed)

Status: `proposed`. Every number is a proposal, not a commitment. Setting NFR targets as commitments is human-owned. Numbers marked `ASSUMPTION` are not in any input; the IDs refer to the list at the end of `01-options.md`.

Basis column: "Sourced" means the number or fact comes from the brief or discovery context. "Pain baseline" means the sourced figure is a starting point, not a target.

| ID | NFR | Number | Window | Test approach | Basis |
|---|---|---|---|---|---|
| NFR-1 | Replica freshness: a stock change at central is visible at the store replica | p95 at or below **5 min** from delta receipt at central to visibility at the store replica (A3, A1) | Rolling 7 days, per store; reported weekly | Canary: inject a known stock delta at central for a pilot store, timestamp it, and measure arrival at the replica. In staging, replay one SAP batch file and measure the same. | Pain baseline: about 7% of click & collect orders cancelled at pickup (phantom stock). No target in brief. |
| NFR-2 | Sale continuity: no sale is blocked by a central or SAP outage; local read is fast | **0 sales blocked** when central or SAP is unreachable. Local replica read p95 at or below **300 ms** (A4). | Each month, and each drill | Chaos drill: cut the store-to-central link for **40 min** (A5) on one pilot store. Run 100 test sales. Count blocked sales, and confirm stale answers show the stock-age flag. | Sourced: "stores must keep selling throughout". 40 min drill length anchored on the sourced Black Friday 2024 EU outage. |
| NFR-3 | Online availability check: the Availability API answers successfully | **99.9%** monthly success (A6) | Calendar month; SLO burn reported weekly | Synthetic probes every 1 min from at least two networks. Monthly SLO report. Load test before each stage gate. | Pain baseline: 40 min Black Friday 2024 EU mobile outage. The 99.9% figure itself is assumed. |
| NFR-4 | Peak containment: one upstream feed failure does not take availability down | **0 min** Availability API unavailability caused by a single failure of the SAP sync or one event publisher, at **2x** peak load (A7) | Each peak event (for example Black Friday) and each quarterly stage gate | In staging at 2x load: kill the SAP sync consumer, then one publisher. Hold for 40 min. Measure API error rate and p99 latency. | Pain baseline: 40 min Black Friday 2024 EU outage. Peak volume is not in the brief, so the 2x multiplier is assumed. |

## Row check

- Rows lacking a number, a window or a test approach: **0 of 4.**
- Rows whose numbers are all `ASSUMPTION` (none of the numbers come from inputs): NFR-1, NFR-2 (latency and the 40 min drill), NFR-3, NFR-4 (2x multiplier). Each NFR has at least one number tagged `ASSUMPTION`.
- Words such as "fast", "scalable" or "highly available" appear nowhere as requirements.

## Not covered by these rows

- Identity, consent and deletion propagation across regions (discovery §5, assumption 2). Separate NFR needed.
- Regional stacks' own budgets. They are outside this availability path.
- Cross-store stock lookup from POS (A14).
