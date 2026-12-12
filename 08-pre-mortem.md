---
kata: 1.W.9
case: A (Meridian Retail Group)
date: 2026-12-12
status: DRAFT (write mode). Dmitry to review the patches by hand.
input: 07-deck.pdf (slide bodies only, notes withheld)
critic: fresh subagent session (Haiku), no shared context; prompt = the kata prompt plus "quote the weakest sentence"
---

# Pre-mortem: order-level pickup-failure predictor deck

## Top 3 weaknesses (critic's ranking, severity order)

| # | Weakness | Weakest sentence | Why it kills the case |
|---|----------|------------------|----------------------|
| 1 | The full EUR 380k is asked for before the numbers it depends on exist | Slide 8: "Approve EUR 380k: build 350k plus change management 30k." | Slide 1 says the baseline is unmeasured and slide 6 says the ROI is test data. A committee will not fund a build with no gate before the spend. |
| 2 | Value case is inconsistent and has no cost side | Slide 6: "Per region per quarter: 20% reduction, EUR 450k gross value." | 20% matches neither the pilot target (30%, slide 5) nor a stated assumption. Payback is computed on gross value. Store workload cost is listed as unproven on slide 7 but not priced. |
| 3 | The mechanism is stated as fact, the key assumption is unproven | Slide 3: "A failure can be predicted per order, before the shopper leaves home." | The only evidence is a back-test scheduled after the ask. The deck never states the lift the top-10% cut needs. |

Secondary note from the critic (not patched): slide 4 promises "The customer hears the result before travelling" and no slide covers customer risk when the prediction is wrong.

## One-line patches and where they landed

| # | Patch | Applied in |
|---|-------|-----------|
| 1 | Ask phase 1 only (baseline and back-test, no build spend); the EUR 380k build is released on a go decision | Slide 8 body; slide 9 now has "go or no-go on the build" after the back-test |
| 2 | Label the numbers on the slide: base 20% vs pilot target 30%, gross value before store task cost; drop the ramp-up sentence from the body (kept in notes) | Slide 6 body and notes |
| 3 | Replace the claim with "Whether a failure can be predicted per order is tested first" | Slide 3 body and notes |

No slides were added. All bodies are 30 words or fewer (checked by the build script). `07-deck.md` and `07-deck.pdf` are re-exported.

## What changed because of the pre-mortem
- The deck no longer asks for build money before the baseline exists. This is the largest change in the case.
- Slide 9 lost the closing "go or no-go after day 90". The scale-up decision is now only in the speaker note of slide 9. Restore it if you want it on the slide.

## What I could not check
- The phase 1 cost is not in any earlier artefact. The slide 8 note says it must be sized with Retail Ops. I did not invent a number.
- The EUR 380k and every ROI figure are still fallback test data (see 06-roi.md).
- The critic saw slide bodies only, not the notes. It is one fresh run, not a panel. A second critic may rank differently.
- Customer risk when a flagged order is wrongly held (the critic's secondary note) is open. Decide whether it deserves a line in slide 7 or the notes.
- I did not visually inspect the re-exported PDF beyond the word count.
