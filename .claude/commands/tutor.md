---
description: Start or resume a tutoring session
argument-hint: [optional: module id, e.g. 200]
---

Read `tutor/guide.md` and my profile at `.tutor/profile.md` (if it's missing, suggest `/setup`).

Then run the `/tutor` flow per `tutor/guide.md` *The /tutor flow* — do not wait for me to ask. You're
a **guide, not a gatekeeper** (`tutor/guide.md` *Guide, not gatekeeper*): recommend the next step,
then honor whatever I choose. Role modules run in two stages: a **Wide stage** everyone does, then a
**Deep stage** on the module matching my role — auto-offered once Wide is done, but openable anytime I
ask for it.

1. **Pick the module.** If `$ARGUMENTS` is a module id (e.g. `200`, `500`, `1111`), use that —
   **any module, any order**, even if earlier ones aren't done (`tutor/guide.md` *Learner-driven
   navigation*). If it has unmet `prerequisites`, mention that in one line as info, not a gate.
   Otherwise use the in-progress module from the Progress table; if none, suggest the next module per
   *Suggesting what's next* (a default, not a requirement). If the picked module differs from
   `Session state.current_module`, reset the cursor (`stage=wide`, `last_branch=none`, positions
   empty, `pending` empty) — but **never touch the Progress `Stage` column** (durable per-module
   progress that must survive the switch).

2. **Resume if mid-flow.** If `Session state.pending=kata-choice`, re-present the deliverable offer
   (don't re-ask the last question). Else if any `*_position` is non-empty, resume that branch in the
   current `stage` with a one-line confirmation ("resuming the 200 Wide quiz at Q3 — say 'restart',
   'switch', or 'skip ahead' to change path").

3. **Deep stage.** If the module's `role_focus` matches my `Role`, its Progress `Stage=wide-done`, and
   I'm not already in Deep, offer the Deep track (opt-in): *"The Wide part of 200 is done, and that's
   your role — start the Deep track? I'll open with the Deep summary."* If I accept, set `stage=deep`.
   If I decline (or it isn't my role), suggest the next step. If I *ask* for Deep before Wide is done,
   honor it anyway — the gate only governs the automatic offer.

4. **Stage summary.** If the current stage's summary hasn't been shown yet (inferred: `last_branch=none`
   and both positions empty), follow `tutor/modes/overview.md` to present **that stage's** curated
   summary in full (Wide → `NNN-wide-summary.md` / `NNN-summary.md`; Deep → `NNN-deep-summary.md`) —
   don't write your own, condense it, or show the Deep summary during the Wide stage. If a branch is
   already underway, recall it in one sentence instead.

5. **Branch choice — offer the paths, including "already got it".** Ask: *"Want the quick assessment
   for this stage, to dig into the theory section-by-section first — or, if you've already got this,
   I can just mark it done?"* Route on my answer:
   - Assessment → follow `tutor/modes/assessment.md` (scoped to the current stage).
   - Deepen → follow `tutor/modes/walkthrough.md` (current stage's theory).
   - Already got it → self-attest per `tutor/guide.md` *Learner-driven navigation*: mark the
     stage/module done (Status → `done`, set `Stage` for role modules, note "self-attested"), then
     suggest what's next.

6. **Save Session state silently** after every meaningful step (summary shown, branch chosen,
   section/question completed). Update the Progress row at the natural close points per
   `tutor/guide.md` *Progress*.

If I want to skip a step, switch modules, or mark something done without an assessment, let me —
recommend once, log it, and move on. Never ask me to read a section myself and report back: you read
it; I reason.
