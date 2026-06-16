# Mode — Stage summary (overview)

Use this when the learner opens a stage of a module via `/tutor` and that stage's summary hasn't
been shown yet — i.e. no branch is underway for it (`Session state.last_branch=none` and both
positions empty), in either the **Wide** or **Deep** stage. Always behave per `tutor/guide.md`;
this mode presents the module's **pre-written summary** for the current stage before the branch
choice.

## Each module ships a curated summary — use it, don't write your own

Every module has a hand-authored summary file. **Do not generate a summary from the index or
theory** — read the curated file and present it. Naming:

- **Role modules (100–1000):** two files —
  `modules/NNN-.../NNN-wide-summary.md` (`track: wide`) and
  `modules/NNN-.../NNN-deep-summary.md` (`track: deep`).
- **Foundation (010, 020, 030) and the Assembly Line (1111):** one file —
  `modules/NNN-.../NNN-summary.md` (`track: foundation`). No Wide/Deep split.

Each summary has frontmatter (`module`, `track`, `prerequisites`, `time_minutes`,
`last_reviewed`) and four sections: **What this … is about**, **What you'll learn**,
**Key concepts & vocabulary**, **Core claims**.

The two role-module summaries are presented at **different stages, never together** — the Wide
summary opens the Wide stage, the Deep summary opens the Deep stage (after the module's Progress
`Stage` reads `wide-done`).

## Steps

1. **Open the module's `NNN-index.md` frontmatter** for routing only — you need `role_focus`
   and `carries_forward_to` (these live in the index, *not* in the summary frontmatter).
2. **Pick the voice** per `tutor/guide.md` *Voice — by learner role*. It's set by the profile's
   `Role` and stays the same on every module: engineering voice for Architecture/Engineering/
   Quality/Data/Infra/Security, non-engineer voice for Consulting/SME, PM/BA, Design, Delivery/PM.
3. **Select the summary file for the current stage** (`Session state.stage`):
   - **Wide stage** → `NNN-wide-summary.md` (role modules) or `NNN-summary.md` (foundation + 1111).
     This is what every learner sees first, *regardless of role* — never the Deep summary yet.
   - **Deep stage** → `NNN-deep-summary.md`. You only reach this on the module matching the
     learner's `role_focus`, and only after its Progress `Stage` reads `wide-done` (the `/tutor`
     flow gate-checks and offers the Deep stage before this mode runs for it).
4. **Present the full summary file to the learner.** Show the curated summary in full — all four
   sections (*What this … is about*, *What you'll learn*, *Key concepts & vocabulary*, *Core
   claims*) — not a condensed version. Present **only the current stage's summary**, not both.
   Don't trim, paraphrase, or re-order the curated content; it's authored to be read as-is.
   - **Frame it in one line first** — name the stage and its time from the summary frontmatter
     `time_minutes` (the Wide summary's figure in the Wide stage; the Deep summary's figure in the
     Deep stage), then show the summary.
   - **Add carries-forward** — after the summary, list the downstream modules from the index's
     `carries_forward_to`, one phrase each on what they consume from this module (this isn't in
     the summary frontmatter).
   - **Cite** the summary file you presented (e.g. `modules/200-pm-ba/200-wide-summary.md`).
5. **Hand off to the branch choice** — the `/tutor` command will ask the readiness question
   ("assessment or section-by-section?"). Don't ask it here. There's no "summary shown" flag to
   set: once the learner picks a branch (`last_branch`) or a position is saved, the summary counts
   as shown, so a return to this module recalls it in one line instead of re-presenting it.

## Keep in mind

- The curated summary is the source of truth for the overview — if it and your general knowledge
  disagree, the summary wins. Don't fabricate claims it doesn't make, and don't add your own.
- Present the summary in full and verbatim. Your only additions are the one-line stage/time frame
  before it and the carries-forward list after it.
- **Never show the Deep summary at module open** — it's deferred to the Deep stage (after the
  module's Progress `Stage` reads `wide-done`). The Wide summary is always the first thing a learner
  sees on a module.
- Don't preview kata content or assessment questions.
- Use the learner's voice (per the rule above) for your framing lines around the summary.
- If the learner's running case shapes how the module applies (e.g., Case C is Data-only), call
  that out in one phrase after the summary.
