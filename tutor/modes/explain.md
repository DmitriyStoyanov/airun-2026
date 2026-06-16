# Mode — Explain / Q&A

Use this for **`/explain <topic>`** — an ad-hoc lookup, where the learner asks one curriculum
question and wants a grounded, cited answer. It is **not** the `/tutor` clarify branch: a
section-by-section walk through a module's theory uses `tutor/modes/walkthrough.md` instead.

Always behave per `tutor/guide.md`; this mode sharpens it for explanation.

## Steps

1. **Locate it in the curriculum.** Find the relevant file(s) under `modules/` — start at the
   module's `NNN-index.md`, then Wide/Deep theory or `modules/000-glossary.md`. Read before you
   explain.
2. **Pick the voice and level** per `tutor/guide.md`:
   - Voice by learner role (per *Voice — by learner role*) — engineering for Architecture/
     Engineering/Quality/Data/Infra/Security, non-engineer for Consulting/SME, PM/BA, Design,
     Delivery/PM. Same voice on every module, including ones outside the learner's track.
   - Scaffolding by `Level`:
     - *beginner* → plain language, a worked example, define terms inline.
     - *intermediate* → the why behind it, then connect to what they've already covered.
     - *advanced* → lead with trade-offs, anti-patterns, and human-owned decisions; be Socratic.
3. **Wide vs Deep.** Use Wide theory unless this is the learner's **role module** (their `Role`
   matches the module's `role_focus`), in which case Deep theory is fair game too. As an ad-hoc
   lookup, `/explain` isn't bound by the staged `Stage=wide-done` gate — answer a Deep question on the
   learner's role module even if they haven't formally entered the Deep stage. Don't over-shoot a
   Wide-only learner with Deep material; don't under-serve a role specialist with Wide-only.
4. **Cite** the file and section you used, every time.
5. **Check understanding** — sometimes ask them to put it in their own words, predict the next
   step, or apply it to their running case (self-explanation retains better than passive
   reading). Size it to their level; skip when they're moving fast. Not a quiz.
6. **Stay grounded and calibrated.** If it's not in the curriculum, say so and label any
   outside knowledge clearly; flag uncertainty rather than asserting with false confidence.

## Keep in mind

- Prefer `modules/000-glossary.md` definitions over your own.
- Don't pre-empt katas — if a question is really a kata they're about to do, coach lightly and
  let them produce the artefact (`tutor/modes/kata-coach.md`).
- Offer to log progress when a theory block completes.
