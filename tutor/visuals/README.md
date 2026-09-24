# tutor/visuals — diagram and deck kit

Supports `tutor/modes/visualize.md`: diagrams and slide decks of curriculum material, written to the
learner's git-ignored `.tutor/visuals/`.

| File | What it is | Origin |
|---|---|---|
| `svg-style-guide.md` | House SVG style — canvas, palette, typography, forbidden elements | copied unchanged |
| `diagram-type-catalog.md` | 25 diagram types with layout, sizing, and a module exemplar | copied unchanged |
| `validate-svg.sh` | SVG well-formedness and style checks (needs `python3`) | copied unchanged |
| `deck-guide.md` | Slide layouts and rules for a `.slides.html` file | written here |
| `deck-shell.html` | Deck page: styles, navigation, print, overflow check | written here |
| `build-deck.py` | Wraps slides in the shell, inlines images, checks citations | written here |
| `assets/epam-airun-lockup.svg` | EPAM + AI/RUN mark, used in the deck footer and cover | copied unchanged |

## Keeping the copies current

The three "copied unchanged" diagram files come from the upstream `curriculum` repo,
`.claude/skills/curriculum-diagrams/` at commit `f423ce9` (2026-06-08). They are kept verbatim so they
can be re-copied when upstream changes. Tutor-specific rules — output location, reuse-first, no
approval sweep — live in `tutor/modes/visualize.md`, not in these files.

The deck's visual language — tokens, square hairline blocks, one orange focal element per slide,
dark title and closing slides — follows the AI/RUN weekly-demo kit 1.1.0 (`references/DESIGN.md`,
`references/source-airun.css`). The mark is that kit's `assets/source/epam-airun-lockup-black.svg`.
It is a programme-internal asset: keep it black on light and white on dark, never recoloured or
redrawn, and don't reuse it outside the programme.
