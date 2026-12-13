# Milestone timeline: click & collect pickup-failure recovery pilot

Rendered from the milestone table in `05-plan.md` §1. Weeks are counted from kickoff (K). All dates are [A].

```mermaid
timeline
    title Meridian pickup-failure recovery pilot, 27 weeks from kickoff
    section P0 Discovery and baseline (W1-W4)
        W0 : M1 Kickoff, sponsor and leads named
        W4 : M2 Baseline signed, stop rule under 60 percent
           : M3 Fixed price for P1 and P2 agreed
    section P1 Build rules-first (W5-W10)
        W10 : M4 Staging done, tests and rollback passed, N&N accepted
            : M5 Go-live checklist signed, pilot starts
    section P2 Pilot, 90 days (W11-W23)
        W17 : M6 Midpoint check at pilot day 45
        W23 : M7 Day-90 review, go or no-go signed by VP Digital
    section P3 Handover (W24-W27)
        W27 : M8 Handover accepted, MRG ships one rule change unaided
```

Dependency chain: M2 (baseline, stop rule) → M3 (price) → M4 (build and gates) → M5 (go-live) → M7 (day-90) → M8 (handover). If M2 shows under 60% stock-driven cancellations, the chain stops and MRG and EPAM re-scope.
