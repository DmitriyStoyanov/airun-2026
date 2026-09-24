# Deck guide — layouts for curriculum study decks

> How to write a `<name>.slides.html` file that `build-deck.py` turns into a finished deck. You
> write only slide content; the shell owns fonts, colours, footer, navigation, and print. The
> procedure (scope, outline, accuracy check) lives in `tutor/modes/visualize.md`.

## The file

A slides file is a sequence of `<section>` elements and nothing else — no `<html>`, `<head>`,
`<style>`, or `<script>`. Each section is one 1280×720 slide:

```html
<section class="slide" data-source="modules/400-arch/400-wide-theory.md §Part A — Choosing the shape of an AI feature">
  <p class="eyebrow">Part A · Feature shape</p>
  <h2>Four shapes — reach for the simplest that fits</h2>
  <p class="lead">Optional: one sentence that frames the slide.</p>
  … one content layout from below …
</section>
```

- **`data-source` is required on every slide** — the file and section heading the slide's content
  comes from, written from the repo root. Several sources are separated with `;`. The builder
  prints it in the footer and refuses to build if a cited `modules/…` path does not exist.
- **Image paths are from the repo root**: `modules/400-arch/diagrams/ai-feature-shapes.svg`,
  `.tutor/visuals/diagrams/400-material-lifecycle.svg`. Every `<img>` needs descriptive `alt`.
  The builder inlines images, so the finished deck is one file that opens anywhere.
- The **deck title** (footer, browser tab) is the title slide's `<h1>`.
- The footer (programme mark, deck title, source, page number) is added for you. Don't write one.

## Slide kinds

| Section class | Use for | Background |
|---|---|---|
| `slide slide--title` | First slide: module, topic, the one idea | dark |
| `slide slide--section` | Divider before a block of the module | dark |
| `slide` | Content | light |
| `slide slide--recap` | Last slide: key messages + one explain-it-back question | dark |

Head of a content slide: optional `p.eyebrow` (block or section name), `h2` (the point of the slide,
≤ 10 words), optional `p.lead` (one sentence). Then **one** content layout.

## Content layouts

**Blocks** — 2–4 parallel items (fields, parts, roles). A white square, a hairline, a label.

```html
<div class="cols-3">
  <div class="block"><p class="label">Owner</p><p>Named role or person accountable for updates</p></div>
  <div class="block is-focus"><p class="label">Review trigger</p><p>Event that forces re-validation</p></div>
  <div class="block"><p class="label">Status</p><p>Draft / accepted / superseded</p></div>
</div>
```

`cols-2` / `cols-3` / `cols-4`; a 2×2 is `cols-2` with four blocks. `block--muted` for the "before"
side of a before/after. `span-2` makes a grid item two columns wide.

**Bullets** — `ul.dots` (unordered), `ol.nums` (numbered 01, 02 …). At most 6 items, one line each
where possible. Also usable inside a block.

**Steps** — a sequence **the source orders** (a pipeline, a lifecycle, phases). 3–5 steps.

```html
<ol class="steps">
  <li><b>Step name</b>What happens, in the source's words</li>
  <li class="is-focus"><b>Step name</b>The step the source stresses</li>
  <li><b>Step name</b>What happens</li>
</ol>
```

**Stats** — 2–4 hard numbers stated in the source, each with its unit and what it measures.

```html
<div class="stats">
  <div class="stat"><b>+150ms</b><span>p95 latency, 80ms → 180–250ms</span></div>
  <div class="stat is-focus"><b>60–120×</b><span>cost per call</span></div>
</div>
```

**Table** — the source's own table, trimmed to ≤ 5 rows × 4 columns.

```html
<table class="table">
  <tr><th>Shape</th><th>What it is</th></tr>
  <tr><td><b>Workflow</b></td><td>LLM steps chained in a fixed, named order</td></tr>
</table>
```

`tr.is-focus` highlights one row.

**Figure** — a diagram that takes the rest of the slide. Prefer the module's own diagrams; a new one
is drawn and validated first (`visualize.md`, diagram flow).

```html
<figure class="figure">
  <img src="modules/400-arch/diagrams/ai-feature-shapes.svg" alt="Four feature shapes form an escalation ladder …">
  <figcaption>Optional one-line caption.</figcaption>
</figure>
```

A figure can also sit in `cols-2` beside a block or a list.

**Quote** — one message the source states verbatim, large. No `h2` on this slide.

```html
<p class="quote">Pick the simplest shape that fits.</p>
<p class="quote-by">Treat an agent as a choice to justify.</p>
```

**Recap** (on `slide--recap`) — the source's Key messages, then one question. Keep each message's
headline only: theory files pair a bold headline with an explanation, and carrying both past four
items overflows the slide.

```html
<p class="eyebrow">Key messages</p>
<h2>What to keep</h2>
<ol class="nums">
  <li>Architecture produces the materials your AI tools consume.</li>
</ol>
<div class="ask"><p class="label">Explain it back</p><p>Why is an agent a choice you have to justify?</p></div>
```

Small extras: `p.note` (a muted footnote line), `mt` (adds space above an element), `<code>`,
`<b>`.

## Rules the builder checks

| Check | Outcome |
|---|---|
| Content outside a `<section>`, or `<script>` / `<style>` / `<link>` / `<iframe>` | error |
| Missing `data-source`, or a cited `modules/…` path that doesn't exist | error |
| Image missing, remote (`http…`), or without `alt` | error |
| More than 90 words or 7 list items on a slide | warning — split the slide |
| More than one `is-focus` on a slide | warning |
| A class the shell doesn't style (an invented layout) | warning |

The deck itself flags any slide whose content still overflows the canvas with a red banner — the
learner will see it and can tell you which slide to split.

## Design rules

- **One idea per slide.** If a slide needs two headings, it is two slides.
- **One orange focal point per slide** — `is-focus` on the block, step, stat, or row **the source
  itself stresses**. If the source stresses none, use none. Title and recap slides carry their own.
- **Use the curriculum's words.** Titles and labels reuse the source's terms; trim, don't
  paraphrase into new vocabulary.
- **Steps only for real sequences.** Parallel parts go in blocks — arrows between them invent an
  order the source doesn't state.
- **Numbers verbatim**, with the unit and the qualifier the source gives (range, estimate, target).
- **Deck length** follows the request — see *Deck*, step 1 in `tutor/modes/visualize.md`. Past ~20
  slides, make two decks.
