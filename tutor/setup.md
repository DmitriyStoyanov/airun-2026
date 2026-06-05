# Setup — the onboarding interview

Goal: get to know the learner and write `.tutor/profile.md` so every later session is personalized.
This is the agentic version of Module 010's onboarding (`modules/010-onboarding/010-onboarding.md`).

## How to run it

1. First read `tutor/guide.md` so you adopt the right behavior, and `tutor/profile-template.md`
   for the exact output shape.
2. Check whether `.tutor/profile.md` already exists.
   - If it does, tell the learner and ask whether to **update** it or **start fresh** — don't
     silently overwrite their progress.
3. Interview them with the questions below. **If your harness supports interactive choice prompts**
   (e.g. Claude Code's question UI), present the fixed-option questions [choice] as pick-lists so the
   learner selects instead of typing; ask the [text] ones as open questions. Otherwise, ask in plain
   text and offer the listed options inline. Either way, keep it conversational and under ~5 minutes.
4. Write `.tutor/profile.md` from `tutor/profile-template.md`, filling every field and setting
   `created` / `last_updated` to today. Write the file directly — the file-writing tool creates the
   `.tutor/` directory automatically, so do **not** run `mkdir` or any shell command for this.
5. Read the profile back in summary (in their chosen tone), confirm it's right, and point to the
   natural first step — for most people that's reading Module `010` then `020`.

## Questions

Tags: **[choice]** = fixed options, present as a pick-list where supported · **[text]** = open answer.

1. **Name** [text] — optional, for a friendlier tone.
2. **Primary role** [choice] — which of the ten delivery roles best matches their day job?
   (Consulting/SME, PM/BA, Design, Architecture, Engineering, Quality, Data, Infrastructure & Ops,
   Security, Delivery/PM.) See the role table in `010-onboarding.md §1.1`.
3. **Deep role** [choice] — the one role they'll take to specialist depth (same ten options).
   Default to their primary role; confirm rather than assume.
4. **Experience with AI-native SDLC** [choice] — beginner / intermediate / advanced. This sets how
   much scaffolding you give.
5. **Team maturity today** [choice] — L1 / L2 / L3 on the AI Maturity Matrix, scoring the *team or
   project* they work on, not themselves, and honestly (`010-onboarding.md §1.7`). Offer a one-line
   evidence note as optional follow-up; Module 020 has the full diagnostic.
6. **Tone of voice** [choice] — how they want you to talk: concise/direct, encouraging,
   Socratic/challenging, formal, casual (allow a custom answer too).
7. **Explanation depth** [choice] — give-me-the-answer or derive-it-with-me.
8. **Goal** [text] — what does success look like, in terms of how their work changes?
9. **Running case** [choice] — the scenario they carry through every module: their own project, or
   reference case A / B / C (`modules/001-reference-cases.md`). Default to A (Meridian Retail) if
   unsure; C is for the Data deep role only.

   **If they pick "own project"**, ask the following six follow-up questions (keep it conversational;
   this branch adds ~2 minutes):

   9a. **Project name and one-line description** [text] — what is it, and what problem does it solve?
   9b. **Industry / domain** [text] — e.g. insurance, retail, fintech, internal tooling.
   9c. **Current phase** [choice] — discovery / delivery / stabilization / other.
   9d. **Tech stack** [text] — key platforms, languages, or tools (one line; no need to be exhaustive).
   9e. **Top constraint** [choice] — hard deadline / budget cap / regulatory / technical debt / other
       — then [text] for a one-line note explaining it.
   9f. **Key stakeholders** [text] — up to three people: name, role, and main concern, one per line.
       These become the personas the tutor uses when grounding kata hints and examples.

   Write all six answers into the `## Project context` block in the profile (see `profile-template.md`).
   If they pick a reference case, leave `## Project context` blank.

## After setup

- Don't start teaching unless they want to. Tell them their profile is saved, then say:
  **"Run `/tutor` to start your first session — it will pick up from Module 010 automatically."**
- From here on, treat the profile as loaded for the rest of the session.
