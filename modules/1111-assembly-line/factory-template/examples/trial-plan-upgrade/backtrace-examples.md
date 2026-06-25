# Backtrace Examples — Trial Plan Upgrade

A backtrace is a chain of evidence showing how a gap at subagent N originated at subagent M. You read
the chain backward from the subagent that surfaced the problem to the subagent that created it. The
root cause is always the earliest subagent that could have prevented the gap by carrying the missing
information forward.

This example run produced four backtraces. Each one traces a different type of gap through the
pipeline. Study them to practise reading seams backward — this is the core inspection skill the
factory teaches.

---

## Backtrace 1 — Billing failure catch-all

**Surfaced at:** QA (600) — cannot test specific billing failure types.

```
QA (600)       cannot test specific billing failure types — only the generic catch-all exists
  ↑
Security (900) cannot verify that error messages are safe — no approved message set to check against
  ↑
Engineering (500) implemented a catch-all error response mapping all billing failures to one message
  ↑
Design (300)   invented a generic "Something went wrong" screen — no failure states from upstream
  ↑
Product (200)  AC says "confirms billing details" but did not define what happens when billing fails
```

**Root cause:** Product treated billing as a success-only UI step. The spec covered the happy path
(admin confirms, workspace upgrades) but omitted the failure taxonomy — what happens when a card is
declined, expired, or the network drops during processing.

**Why it matters:** A single upstream omission created work for every downstream subagent:
- Design had to invent a screen with no spec to design against.
- Engineering had to choose a catch-all because no differentiation was defined.
- Security cannot review error messages that do not exist yet.
- QA cannot test failure handling that has no expected behaviour.

**Who fixes:** Product defines the billing failure taxonomy (card declined, expired card,
insufficient funds, network error) and the user-visible message for each. Design creates
differentiated error states. Engineering maps provider error codes to the taxonomy. Security reviews
the messages. QA tests each failure type.

**Impact:** This is the highest-impact fix in the run. One section added to the Product spec
unblocks four downstream subagents.

---

## Backtrace 2 — PCI scope gap

**Surfaced at:** QA (600) — can test iframe isolation but cannot certify PCI compliance readiness.

```
QA (600)          can test the iframe pattern but cannot certify compliance — no formal scope exists
  ↑
Security (900)    recommends PCI scope determination — iframe pattern is likely correct but untested
  ↑
Architecture (400) assumed billing data is PCI-adjacent; chose provider-hosted iframe as training assumption
  ↑
Design (300)      asked for data sensitivity classification — got no answer from upstream
  ↑
Product (200)     spec mentions "billing details" (card number, expiration, billing address) without classifying sensitivity
```

**Root cause:** Billing data sensitivity was never explicitly classified at any subagent. Each
downstream subagent made a reasonable assumption (iframe avoids raw card data, billing metadata is
probably sensitive) but nobody produced the formal determination that Security and QA need.

**Why it matters:** The iframe pattern is probably right, but "probably right" is not evidence. A PCI
scope determination is a compliance artefact — it has a defined form, a named owner (Security +
Compliance), and a documented outcome. Without it, the team cannot ship to production even if every
technical control is correct.

**Who fixes:** Security + Compliance perform the formal PCI scope determination. Product adds data
sensitivity classification for billing details to the spec (so future features touching billing data
start with the classification, not without it).

**Impact:** Medium. The iframe pattern is likely correct and only needs documentation. The real
lesson is that sensitivity classification should be upstream (in the spec), not downstream (in the
security review).

---

## Backtrace 3 — Conversion metric denominator

**Surfaced at:** QA (600) — can verify the calculation but cannot validate that the denominator
matches Product intent.

```
QA (600)          can compute confirmed ÷ started but cannot confirm this is what Product meant
  ↑
Data (700)        defined the denominator as flow_started events — used Architecture's placement
  ↑
Architecture (400) placed funnel-start tracking at the point the admin opens the upgrade screen
  ↑
Product (200)     AC 4 says "eligible trial admins who start the upgrade flow" — undefined operationally
```

**Root cause:** Product used a natural-language phrase ("start the upgrade flow") instead of an
operational definition. Architecture had to pick a tracking point, and chose the first observable
action — the admin opening the upgrade screen. But "start the flow" could mean reaching the billing
step, or completing plan selection, or something else entirely. Data inherited Architecture's
choice and built the metric on it.

**Why it matters:** The denominator determines whether the 70% target is achievable.
- If "start" = open the upgrade screen: every curious click counts, and the conversion rate will be
  lower (more starts, same number of completions).
- If "start" = reach the billing step: only committed admins count, and the conversion rate will be
  higher.
- The difference could easily be 15–20 percentage points — enough to flip a "miss" into a "hit" or
  vice versa.

**Who fixes:** Product defines the denominator operationally (which event, which filter). Architecture
confirms the tracking point matches. Data validates the metric. QA verifies the calculation against
the confirmed definition.

**Impact:** Low cost, high impact. One sentence in the spec ("an eligible trial admin starts the
flow when they reach the billing entry screen") resolves the ambiguity for every downstream subagent.

---

## Backtrace 4 — Provisioning delay with no UX treatment

**Surfaced at:** Infra (800) — provisioning lag beyond 30 seconds has no defined UX treatment.

```
Infra (800)       warns that provisioning lag >30s has no user-facing treatment — the admin sees nothing
  ↑
Engineering (500) implemented eventual consistency per Architecture — no delay screen exists
  ↑
Architecture (400) chose eventual consistency as training assumption — billing sync, provisioning async
  ↑
Design (300)      confirmation screen says "Upgrade complete" — assumes the transition is instant
  ↑
Product (200)     AC says "workspace status changes from trial to paid" — did not specify timing or intermediate states
```

**Root cause:** Product didn't define whether the trial-to-paid transition should be atomic (the
admin waits and sees the result) or eventual (billing confirms immediately, provisioning follows).
Architecture chose eventual consistency for sound technical reasons (different services, different
failure modes), but Design was never told the transition would have a delay. The confirmation screen
assumes instant completion. If provisioning takes 5–30 seconds, the admin sees "Upgrade complete"
while the workspace is still on a trial plan.

**Why it matters:** This is a user-experience gap, not a technical bug. The system works correctly
(billing succeeds, provisioning follows), but the user sees inaccurate information during the
transition. For some admins, this creates support tickets ("I upgraded but nothing changed").

**Who fixes:** Product decides the acceptable delay and whether the admin should see a transitional
state. Design creates a "processing" or "upgrade in progress" screen for the delay window.
Architecture validates that the provisioning SLA supports the Design's chosen delay treatment.

**Impact:** Medium. The fix is a small UX change, but it requires three subagents to coordinate:
Product (acceptable delay), Design (transitional screen), Architecture (SLA guarantee).

---

## How to read a backtrace

1. **Start at the bottom of the chain.** The earliest subagent in the backtrace is the root cause —
   it's the first place where the missing information could have been carried forward.

2. **Walk up.** Each arrow (↑) is a handoff where the gap passed through. Some subagents noticed and
   recorded a seam note. Others inherited the gap silently. Both patterns are worth studying.

3. **Find the highest-impact point.** The fix belongs at the root cause, not at the subagent that surfaced
   the problem. QA adding a test for billing failure types does not fix the gap — Product defining
   the failure taxonomy does.

4. **Count the subagents.** The longer the chain, the higher the cost of the original gap. Backtrace
   1 (billing failure catch-all) crosses five subagents — one missing section in the Product spec
   created work for four other roles. Backtrace 3 (denominator) crosses four subagents, but the fix
   is a single sentence.

5. **Check the assumption labels.** Subagents that continued with a training assumption (`training-
   open`) were honest about the gap. Subagents that continued without noting the gap propagated it
   silently — those are the ones to watch in a real run.

## Pattern: seams compound at fan-out points

Architecture (400) is the fan-out point in this pipeline — its output feeds Engineering, Data,
Infra/Ops, and Security. When a gap arrives at Architecture and is not resolved, it multiplies into
every downstream branch. Backtraces 2, 3, and 4 all pass through Architecture. This is not a
coincidence — fan-out points amplify upstream omissions.

In a real factory run, the most valuable place to inspect is immediately after the fan-out. If
Architecture's output carries an unlabelled assumption, you will find it echoed — and sometimes
contradicted — in the subagents that follow.
