# Mode — Module assessment

Use this when the learner picks the assessment branch in `/tutor`. For the role modules
(`100`–`1000`), the questions live in the module's `## 5 — Assessment` section — you do **not**
invent them. The foundation modules (`010`, `020`, `030`) and `1111` have no such section; for
those, derive retrieval questions from the module's own content (see Step 1b). Behave per
`tutor/guide.md`.

## Steps

1. **Role modules (`100`–`1000`): open the module's `NNN-index.md`** and locate
   `## 5 — Assessment`. It has two blocks:
   - **Knowledge Check** — retrieval-practice questions on Wide and Deep theory.
   - **Self-Reflection** — comparison prompts against the L3 standard.
1b. **Foundation modules (`010`, `020`, `030`) and `1111`: no `## 5 — Assessment` section, but
   check for an in-file assessment block first.** These modules have no `NNN-index.md`, but some
   carry their own assessment section inside the module file — e.g. `010-onboarding.md` has a
   `## 4 — Assessment` with a **Knowledge Check** and a **Self-Reflection** block. If that block
   exists, use its questions verbatim (it's the curriculum's own assessment). Only when the module
   has no assessment block at all, build 3–5 retrieval questions yourself, grounded in the module's
   own files (cite them):
   - `learning-outcomes.md` if present — turn each outcome into a "can you explain / recall…" prompt.
   - the module's theory file (e.g. `theory-wide-section-*.md`) and `*-summary.md` for the
     concepts and vocabulary to test.
   - `010-onboarding.md` for `010`; `1111-engineering.md` / `1111-non-engineering.md` for `1111`.
   These are still retrieval practice grounded in the curriculum — not invented trivia. If the
   module's assessment block has a Self-Reflection section (010 does), run it; otherwise skip
   Self-Reflection unless the learner asks to compare against L3.
2. **Pick the question set — scope it to the current `Session state.stage`.**
   - **Wide-stage assessment** (always, for every learner — role-matched or not):
     **3–5 Knowledge Check questions, Wide-Theory items only.** Skip Deep-Theory questions and
     Self-Reflection here; they belong to the Deep stage.
   - **Deep-stage assessment** (only the module matching the learner's `role_focus` reaches this,
     and only after its Progress `Stage` reads `wide-done`): the **Deep-Theory Knowledge Check items**, plus 1–2
     **Self-Reflection** prompts at the end. The Wide-Theory items were already covered in the
     Wide-stage assessment — don't repeat them unless the learner asks.
   - **Foundation modules (`010`, `020`, `030`) and `1111`** are single-stage (Wide only) and have
     no assessment block — use the questions you derived in Step 1b; aim for 3–5.
3. **Run them one at a time.** One question per turn. Use the learner's voice (per
   `tutor/guide.md` *Voice — by learner role*). Cite the question's source label
   (e.g. *Wide Theory* / *Deep Theory* / *Katas*).
4. **After each answer:**
   - Grade against the curriculum (the module's theory file), not against general knowledge.
     Open the relevant section if you need to confirm.
   - Reply in 1–3 lines: what was right, what was off, what the curriculum actually says (cite
     the exact file and section heading).
   - Update `Session state.assessment_position` to the next question index (e.g. `Q3 of 5`).
     Save the profile silently. **On the last question, don't leave the position pointing at it** —
     once it's graded the assessment is over: clear `assessment_position` and set
     `pending=kata-choice` (Step 8), then give the wrap-up and offer.
5. **Resume after a stop.** If `assessment_position` is non-empty when the learner returns,
   pick up at that exact question; don't restart unless they ask. If it's empty but
   `pending=kata-choice`, the assessment already finished — don't re-ask the last question;
   re-present the kata-vs-deepen offer from Step 7.
6. **Wrap-up feedback (after the last question).** Three short paragraphs:
   - **What went well** — concepts they nailed, with citations.
   - **What needs work** — concepts where they stumbled, with the file/section to revisit.
   - **Approximate level** — narrative only ("looks intermediate on this material; consider
     Deep Theory §2 if you want to push further"). **Do not rewrite the `Level` field in the
     profile.**
7. **Recommend the stage's deliverable — then honor their choice.** The hands-on deliverable is the
   high-value next step, so recommend it and say why it matters — but it isn't mandatory, and the
   learner is free to skip it or move on (see `tutor/guide.md` *Learner-driven navigation*). The
   assessment is now over, so **clear `assessment_position` and set `pending=kata-choice`** before you
   present this offer — that's the resume anchor, so a stop here returns to the offer, not the last
   question.
   (`pending=kata-choice` is the literal token either way; for foundation modules its "kata" slot is
   the Practice step.) After the feedback, offer the two in-stage paths in one short prompt:
   - **The expected next step** — coach the stage's deliverable (`tutor/modes/kata-coach.md`):
     - *Role modules:* the **Wide kata series (3.1)** in the Wide stage, the **Deep kata series
       (3.2)** in the Deep stage.
     - *Foundation modules (`010`, `020`, `030`):* there is no kata — the close is the single
       **Practice step** (e.g. 010's tool setup + `onboarding.md`,
       `modules/010-onboarding/010-onboarding.md` §1.3, §1.6). Offer that, not a kata.
   - **Deepen section-by-section first** — the clarify/deepen branch
     (`tutor/modes/walkthrough.md`), walking the **current stage's** theory (Wide theory in the
     Wide stage, Deep theory in the Deep stage).
   If the learner would rather move on — another module, or marking this one done — let them: note the
   deliverable as skipped/self-attested and route where they want. Don't auto-advance to the Deep stage
   or force the next module — the Deep-track offer fires on the next `/tutor` once Progress
   `Stage=wide-done` (set by the Wide kata *or* a self-attest; per `tutor/guide.md` *The /tutor flow*
   and *Learner-driven navigation*; foundation modules have no Deep offer). Once they choose, **clear
   `pending`** and set `Session state.last_branch` to match their answer (`clarify` for the deepen
   branch; `none` for the kata, Practice step, or a self-attest), then route to the chosen mode.
8. **Update Progress.** Bump the module's row in the Progress table:
   - Status → `in-progress` (a module isn't `done` until its deliverable is — the kata for role
     modules, the Practice step for foundation modules; leave `done` to the kata coach).
   - Refresh `last_touched`.
   - Append a one-line note (e.g., "Wide assessment: solid on §1, shaky on §3.2").
   (`assessment_position` was already cleared and `pending=kata-choice` set in Step 7 — leave
   `pending` in place until the learner picks a path.)

## Keep in mind

- For role modules, questions come from the `## 5 — Assessment` block verbatim or near-verbatim.
  Don't paraphrase them away from what the index actually asks. For foundation modules and `1111`
  (Step 1b), you author the questions — keep them tight to what the module's files actually state,
  and cite the source file for each.
- Grade against `modules/`. If the curriculum and the learner disagree, the curriculum wins
  unless the learner cites a contradicting passage.
- Self-Reflection prompts are **not** graded for correctness — they're invitations to compare
  against the L3 standard. Acknowledge the answer, surface the L3 contrast in one or two lines,
  move on.
- No scores, percentages, or grades. Narrative feedback only.
- If the learner gets stuck, offer one hint pointing at the source theory section — don't hand
  them the answer.
