---
product: Meridian retail site + app (Case A)
feature: AI availability assistant on the product page
date: 2026-12-12
status: DRAFT, one page. Blocked on SA-1 (priority) and SA-3 (target) before sign-off. This is not a decision.
---

# PRD: AI availability assistant on the product page

**Problem.** Click-and-collect shoppers reserve an item that the product page shows as in stock, then find it missing at the store. The brief puts the symptom at about 7% of C&C orders cancelled at pickup (`sourced`, case input). The cause is that a flat count gives false certainty (H1, `signalled`). The cost lands on the shopper as a wasted trip (`02-personas-journey.md`, Persona 1; Q3 is `signalled`, outside Meridian's categories).

**Who.** Click-and-collect shoppers who reserve online to avoid a wasted trip. Not browsers, not home-delivery shoppers (`00-feature.md`). Persona 2 (order-and-wait) is only partly served. See Flags in `06-traceability.md`.

**Goal and success.** O1: share of C&C orders cancelled at pickup because of phantom stock.
- Baseline: 7% all-cause (case fact, brief §1). This is an upper bound, because the stock-driven share is unknown (D-7).
- Target: 4% (`ASSUMPTION`, provisional placeholder in `00-feature.md`). The brief's pilot proposes a cut of 2 points from 7% (about 5%). Two targets conflict. Human sets it (SA-3).
- Window: 8 weeks, one store cluster against a control cluster (brief pilot, proposed, `ASSUMPTION` until accepted).
- Source: OMS cancel reasons (`ASSUMPTION`: the inputs do not name the system).

**In scope.** Stories US-01 to US-08 in `04-stories-acs.md`. Each shows one of three states per store before reserve (likely on the shelf / not sure / unlikely), shows "not sure" with no firm claim when signals are missing or disagree, and keeps the reserve control unchanged.

**Out of scope.** Changes to the reservation flow (reserve-and-hold, payment); home-delivery stock promises; store-associate tools (`00-feature.md`). Parked, with reasons in 04: P-01 proactive cancellation and refund message; P-02 reroute or ship-from-store; P-03 hold units at order time; P-04 order-time cancellation-risk flag; P-05 associate script.

**AI behaviour.** Summarised in the Eval Card (04). Confidence derivation, thresholds and the quality-gate pass mark are not set. Each is a human or technical decision (DM-5).

**Non-functional.** Text readable without colour; latency added to render (`ASSUMPTION`: 200 ms); logging of state, store, SKU and count time with no customer identifier (SA-4); kill switch to the flat count.

**Dependencies.** D-1 to D-8 in 04. The critical ones are D-1 (count refresh frequency), D-2 (signal rule), D-4 (pickup outcome logging) and D-6 (GDPR basis).

**Decision Memory.** This records options only. Every row is decided by a human.

| ID | Question | Options | Status |
|---|---|---|---|
| DM-1 | Which problem comes first? | (a) AI state on P1, as framed; (b) rules-first fix for P2 (brief recommendation); (c) sequence both | Open. Human. |
| DM-2 | O1 target? | 4% (feature frame) or about 5% (brief pilot) | Open. Human. |
| DM-3 | Does "unlikely" block the reserve control? | No (US-08 as written); yes; warn only | Open. Human. |
| DM-4 | Is next-best store (US-05) in this feature? | In this feature (display only); separate feature | Open. Human. |
| DM-5 | State boundaries and count-age limit | Not set. Needs D-1 and D-2. | Open. Human and tech. |
| DM-6 | Is the cancellation message (Need 3, P-01) a separate feature or a named dependency? | Separate feature; named dependency | Open. Human. The persona file raises the same question. |
| DM-7 | Pilot design | 8 weeks, one cluster against control (brief, proposed) | Not accepted. Human. |

**Stop-and-ask before sign-off.** SA-1 (priority conflict between feature frame and brief); SA-2 (count refresh and signal rules unknown); SA-3 (target conflict); SA-4 (GDPR basis unverified).

**What I could not check.**
- No web search was run. No competitor or commodity claim is used.
- Q1 and Q2 are snippets. Their wording is unconfirmed (D-8).
- No Meridian volumes, margins, stock-sync data or interviews were provided. Nothing here is a Meridian fact beyond the 7% case input.
- The stock-driven share of cancellations is unknown, so O1's baseline is an upper bound.
- The state mechanism, thresholds and latency ceiling are not in any input.
- No owner or date is assigned. The brief asks Meridian to name the owner.

<!--
ASSUMPTIONS used in this PRD (confirm or edit):
- 4% target: provisional placeholder in 00-feature.md, not from the brief.
- 8-week pilot window and 2-point cut: proposed in the brief, not accepted.
- 200 ms render latency: no source; placeholder.
- OMS cancel reasons as O1 source: not named in the inputs.
- Working state labels: from 02-personas-journey.md; Design owns the copy.
-->
