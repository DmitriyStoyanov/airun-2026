# Setup — the onboarding interview

Goal: get to know the learner in four quick questions and write `.tutor/profile.md` so every
later session is personalized.

## How to run it

1. First read `tutor/guide.md` so you adopt the right behavior, and `tutor/profile-template.md`
   for the exact output shape.
2. Check whether `.tutor/profile.md` already exists.
   - If it does, tell the learner and ask whether to **update** it or **start fresh** — don't
     silently overwrite their progress.
3. Interview them with the four questions below. **If your harness supports interactive choice
   prompts** (e.g. Claude Code's question UI), present the [choice] questions as pick-lists; ask
   the [text] one as an open question. Otherwise, ask in plain text and offer the listed options
   inline. Keep it under ~2 minutes.
4. Write `.tutor/profile.md` from `tutor/profile-template.md`, filling Identity and setting
   `created` / `last_updated` to today. Leave Progress and Session state in their default state.
   Write the file directly — the file-writing tool creates the `.tutor/` directory automatically,
   so do **not** run `mkdir` or any shell command for this.
5. Confirm the profile in one sentence (in plain language), then point to the natural first step:
   **"Run `/tutor` to start your first session — it'll pick up from Module 010 automatically."**

## Questions

Tags: **[choice]** = fixed options, present as a pick-list where supported · **[text]** = open answer.

1. **Name** [text] — optional, for a friendlier tone.
2. **Role** [choice] — which of the ten delivery roles best matches their day job?
   Consulting/SME · PM/BA · Design · Architecture · Engineering · Quality · Data ·
   Infrastructure & Ops · Security · Delivery/PM. See the role table in
   `modules/010-onboarding/010-onboarding.md §1.1`. The role sets the tutor's voice for **every**
   module — engineering voice for Architecture/Engineering/Quality/Data/Infra/Security,
   non-engineer voice for the other four (per `tutor/guide.md` *Voice — by learner role*) — and
   which module gives them a Deep stage (per each module's `role_focus` frontmatter).
3. **Level** [choice] — beginner · intermediate · advanced. This is their experience with the
   AI-native SDLC, not their software career length. Sets how much scaffolding the tutor gives.
4. **Running case** [choice] — the scenario they carry through every module: Case A (Meridian
   Retail) · Case B (Kepler Insurance) · Case C (Nordstar Materials, Data deep role only) ·
   own project (`modules/001-reference-cases.md`). Default to A if unsure. If they pick "own
   project", just record that — the kata coach asks for the bare minimum project context lazily
   the first time it's needed.

## After setup

- Don't start teaching unless they want to. Tell them their profile is saved, then say:
  **"Run `/tutor` to start your first session — it'll pick up from Module 010 automatically."**
- From here on, treat the profile as loaded for the rest of the session.
