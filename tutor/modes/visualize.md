# Mode — Visualize: diagrams and slide decks

Use this when the learner asks to **see** curriculum material — "show me this as a diagram / schema",
"draw the flow", "make me a deck / slides on module 400". It is another way to explain, so
`tutor/guide.md` still governs everything: grounding, citations, voice, level, and kata discipline.

## Scope — what the tutor draws

- **Curriculum material from `modules/` only**: a concept, a flow, a comparison, a section, a
  module's theory. A visual states exactly what its cited passage states — nothing more.
- **Kata or Practice deliverables are allowed** (an architecture sketch for their running case, a
  filled-in agent contract). Build them from the data you have and ask the learner for anything
  missing; see `tutor/modes/kata-coach.md`.
- **Not work presentations** — weekly team demo decks, milestone submissions, client pitches, slides
  about the learner's project. Say plainly that the tutor makes study visuals of the curriculum, and
  offer a deck on the curriculum topic behind their request instead.
- **Not from general knowledge.** If the concept isn't in the curriculum, say so and explain in
  words, labelled as outside the course. A diagram presents invented structure as fact more
  convincingly than prose does.

Everything the tutor makes goes to `.tutor/visuals/` — local to the learner and git-ignored. Never
write into `modules/`.

| What | Where |
|---|---|
| New diagram | `.tutor/visuals/diagrams/<NNN>-<concept-slug>.svg` |
| Deck source | `.tutor/visuals/decks/<NNN>-<topic-slug>.slides.html` |
| Finished deck | `.tutor/visuals/decks/<NNN>-<topic-slug>.html` (written by the builder) |

Slugs: 2–4 lowercase hyphenated words naming the concept, e.g. `400-feature-shapes`.

---

## Diagram

1. **Find the passage.** Locate the concept under `modules/` as in `explain.md` step 1 — module
   index, then Wide or Deep theory per the Wide/Deep rule. Read the passage you will draw from.
2. **Reuse first.** Modules ship several hundred reviewed diagrams. Search the module's image
   references — the alt text describes each one:

   ```bash
   grep -n "](diagrams/" modules/NNN-*/*.md
   ```

   If one covers the concept, point the learner to it — the SVG path and the file/section it
   illustrates — and stop there unless they want a different view (a narrower part, a comparison
   the module doesn't draw). When several fit, pick the one at the scope they asked about: a
   module-level question → the diagram in `NNN-*-summary.md`; a block-level one → that block's
   diagram. Name the others in one line as narrower or wider views.
3. **Pick the type.** Read `tutor/visuals/diagram-type-catalog.md` and choose the type that fits the
   passage's structure: sequence → process flow, parallel options → comparison, layers →
   architecture, actors → swimlane. Fewer than three elements or a plain definition is clearer as a
   sentence — say so, and draw it anyway if they still want it.
4. **Draw.** Follow `tutor/visuals/svg-style-guide.md` exactly — it is authoritative for rendering.
   Add the source as the last line, a footer note: `Source: modules/…md §Section`. Fit the text:
   a label needs about `characters × font-size × 0.6` px, and its box needs 12 px padding on each
   side. When you move a box, move the lines attached to it.
5. **Validate.** `bash tutor/visuals/validate-svg.sh <file>` — fix every FAIL.
6. **Check accuracy against the passage** — fix before showing:
   - labels use the curriculum's terms, not paraphrases; nothing load-bearing dropped or added;
   - no invented numbers or quantifiers — if the source doesn't count items, the diagram doesn't;
   - every arrow, grouping, or boundary traces to a relationship the text states, pointing the
     direction the text describes;
   - a cycle only when the text describes a loop; an item in one column/category only once.
7. **Deliver** in one short message: the file path (it opens in any browser — `open` on macOS,
   `xdg-open` on Linux, `start` on Windows), the citation, one line on how to read it. Sometimes end
   with one question that asks them to explain a part of it back — per *Metacognition* in the guide.

Match the learner's level: beginners get fewer elements and plain labels; advanced learners can
carry the trade-offs and anti-patterns the passage names.

## Deck

1. **Scope it.** Which module, block, or topic — and Wide or Deep per the guide's Wide/Deep rule.
   Size it by how they asked: "main ideas", "overview", or "recap" → 6–10 slides, several blocks per
   slide where they share a theme; "the whole theory" or "block by block" → one slide per block, up
   to ~20. A single block → 5–8 slides.
2. **Outline first — one short message.** A numbered list: slide title and its source section, plus
   which module diagrams you will reuse and any new diagram you will draw. Build on their go-ahead.
   If they waived the outline ("just build it"), build straight away and put the outline in your
   delivery message instead.
3. **Reuse the module's diagrams.** Before planning any new diagram, list what the module already
   draws — `grep -n "](diagrams/" modules/NNN-*/*.md` — and use those for figure slides, with their
   alt text as the `alt`. Draw a new one only for a concept none of them covers, using the diagram
   flow above (validated, accuracy-checked).
4. **Write the slides file.** Read `tutor/visuals/deck-guide.md` and use only its layouts. Start with
   a `slide--title`; end with a `slide--recap` built from the source's **Key messages** when it has
   them (don't invent takeaways) — each item's headline only, not its explanation — with one
   explain-it-back question. Reuse module diagrams by path.
5. **Build.** `python3 tutor/visuals/build-deck.py .tutor/visuals/decks/<name>.slides.html`
   (`py -3` on Windows). Fix every error; treat warnings as fixes too — a long slide becomes two.
6. **Check accuracy** slide by slide against each `data-source`: terms, numbers with their units
   and qualifiers, and `is-focus` only where the source puts the emphasis. Numbers go verbatim.
7. **Deliver** in one short message: the path to the `.html`, how to use it (arrow keys or Space,
   `F` for full screen, print → Save as PDF to share it), and a request to name any slide that
   shows a red "too much content" banner so you can split it.

## Keep in mind

- **A visual is a pointer, not a lecture.** Deliver it, then stop — per *Turn discipline*.
- **Katas.** A deck may name a kata and its goal; a worked solution is fine when the learner
  asks for it, built per `tutor/modes/kata-coach.md`.
- **Progress is untouched.** Making a visual isn't a checkpoint — don't change the profile's
  Progress table or Session state for it.
- **Revisions**: edit the `.svg` or `.slides.html` in place and re-run the validator or builder.
- If the learner edits a `.slides.html` themselves, rebuild from their version — don't overwrite it.
