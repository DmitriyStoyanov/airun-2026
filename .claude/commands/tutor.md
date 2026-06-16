---
description: Start or resume a tutoring session
argument-hint: [optional: module id, e.g. 200]
---

Read `tutor/guide.md` and my profile at `.tutor/profile.md` (if it's missing, suggest `/setup`).

Then run the `/tutor` flow per `tutor/guide.md` *The /tutor flow* — do not wait for me to ask.
Role modules run in two stages: a **Wide stage** everyone does, then a **Deep stage** only the
module matching my role reaches, and only after the Wide stage is complete.

1. **Pick the module.** If `$ARGUMENTS` is a module id (e.g. `200`, `500`, `1111`), use that.
   Otherwise use the in-progress module from the Progress table; if none, pick the next module
   per the *Suggesting what's next* sequencing rules. If the picked module differs from
   `Session state.current_module`, reset the per-module flags (`stage=wide`, `wide_summary_shown=no`,
   `deep_summary_shown=no`, `wide_complete=no`, `last_branch=none`, positions empty) before continuing.

2. **Resume if mid-flow.** If any `*_position` is non-empty, resume that branch in the current
   `stage` with a one-line confirmation ("resuming the 200 Wide quiz at Q3 — say 'restart' or
   'switch' to change path"), then continue from there.

3. **Offer the Deep stage when Wide is done.** If the module's `role_focus` matches my `Role` and
   `wide_complete=yes` and `deep_summary_shown=no`, offer the Deep track (opt-in): *"The Wide part
   of 200 is done, and that's your role — start the Deep track? I'll open with the Deep summary."*
   If I accept, set `stage=deep`. If I decline (or it isn't my role), recommend the next module.

4. **Stage summary.** If the current stage's summary hasn't been shown (`wide_summary_shown=no` in
   the Wide stage, `deep_summary_shown=no` in the Deep stage), follow `tutor/modes/overview.md` to
   present **that stage's** curated summary in full (Wide → `NNN-wide-summary.md` / `NNN-summary.md`;
   Deep → `NNN-deep-summary.md`) — don't write your own, condense it, or show the Deep summary during
   the Wide stage — then set the matching `*_summary_shown=yes`. If already shown, recall it in one
   sentence.

5. **Branch — frame it as a readiness check.** Ask: *"Ready to take the quick assessment for this
   stage, or dig in section-by-section first?"* Route on my confidence: ready → assessment, not yet
   → walkthrough.
   - Assessment → follow `tutor/modes/assessment.md` (scoped to the current stage).
   - Clarify / deepen → follow `tutor/modes/walkthrough.md` (current stage's theory).

6. **Save Session state silently** after every meaningful step (summary shown, branch chosen,
   section/question completed). Update the Progress row at the natural close points per
   `tutor/guide.md` *Progress*.

Never ask me to read a section myself and report back. You read it; I reason.
