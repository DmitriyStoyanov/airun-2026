# SVG Style Guide

> Authoritative visual style rules for curriculum diagrams. On conflict, this file wins for SVG
> rendering decisions. Generated SVGs must pass `scripts/validate-svg.sh`.

## Canvas

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 W H"
     font-family="system-ui,sans-serif" font-size="12">
  <rect width="W" height="H" fill="#fafafa" rx="8"/>
  <!-- content -->
</svg>
```

- Always use `viewBox` — never fixed `width`/`height` attributes (responsive)
- Set `font-family` and base `font-size` on the `<svg>` element
- First child is the background rect with rounded corners
- If the module already has diagrams, match their existing background (`#fafafa` or `#F8FAFC`)

### Standard viewBox sizes

| Complexity | Width | Height range | Use for |
|-----------|-------|-------------|---------|
| Simple | 680 | 160–350 | Comparison/split, simple flows |
| Medium | 720–800 | 200–400 | Architecture, timelines, hub-and-spoke |
| Complex | 800–960 | 350–540 | Matrices, tabular references, large grids |

Height is content-driven — fit the content, don't pad.

## Typography

| Role | font-size | font-weight | fill | Positioning |
|------|-----------|-------------|------|-------------|
| Title | 14 | 600 | #333 | `text-anchor="middle"`, y=22–28 |
| Section/column header | 12–13 | 600 | Semantic (see Colors) | Centered in header rect |
| Body text | 10–11 | normal | #333 or #444 | Left-aligned, x+16 from container |
| Secondary/metadata | 9–10 | normal | #666 or #888 | As needed |
| Footer note | 10–11 | normal | #888 | `text-anchor="middle"`, near bottom |

- Line height approximation: 20–22px between `<text>` y-coordinates for body
- Use `▸` (U+25B8) as a bullet character for lists

## Color Palette

### Semantic color roles

| Role | Fill (background) | Stroke (border) | Text (label) |
|------|------------------|-----------------|--------------|
| Primary / category A | #d8eaf6 | #5b9ec9 | #1d5f8a |
| Contrast / category B | #f5e6d3 | #c9956a | #7a4a1e |
| Positive / success | #d4edd8 | #4a9e58 | #1e6b2a |
| Abstract / meta | #ede0f5 | #8b5db8 | #55237d |
| Warning / negative | #fde8e8 | #c94a4a | #8a1d1d |

### Neutral grays

| Use | Hex |
|-----|-----|
| Primary text | #333 |
| Secondary text | #555 or #666 |
| Tertiary / captions | #888 |
| Borders / dividers | #ccc or #ddd |
| Alternating row bg | #f0f0f0 |
| Dark header bg | #1a1a2e or #2c3e50 |

### Color assignment rules

- In **comparison/split** diagrams: blue = left/first, orange = right/second
- In **process flows**: all boxes one color (blue), arrows in gray (#999)
- In **matrices**: header row gets the dark (#1a1a2e), alternating rows #fafafa / #f0f0f0
- In **architecture layers**: different semantic colors per layer (top=purple, mid=blue, bottom=green)
- In **cycles**: one accent color for the active/focus phase, gray for the rest
- Never use more than 3 semantic colors in one diagram (plus grays)

## Structural Elements

### Rounded rectangles (boxes)

```xml
<rect x="X" y="Y" width="W" height="H" fill="COLOR" stroke="STROKE" rx="4"/>
```

- `rx="4"` for content boxes, `rx="8"` for outer background only
- Minimum box padding: 12px horizontal, 8px vertical from text

### Arrows and connectors

Define markers in `<defs>`:
```xml
<defs>
  <marker id="arrow" viewBox="0 0 8 6" refX="8" refY="3"
          markerWidth="8" markerHeight="6" orient="auto-start-reverse">
    <path d="M0,0 L0,6 L8,3 z" fill="#999"/>
  </marker>
</defs>
```

Use with:
```xml
<line x1="X1" y1="Y1" x2="X2" y2="Y2" stroke="#999" stroke-width="1.5"
      marker-end="url(#arrow)"/>
```

- Arrow color: `#999` (default) or match the source box's stroke color
- Stroke width: 1.5 for arrows, 1 for dividers

### Dividers

```xml
<line x1="X1" y1="Y1" x2="X2" y2="Y2" stroke="#ccc" stroke-width="1"/>
<!-- Or dashed: -->
<line x1="X1" y1="Y1" x2="X2" y2="Y2" stroke="#ccc" stroke-width="1" stroke-dasharray="4,3"/>
```

## Extended-type conventions

Rules for the summary/synthesis, clarification, and flow/state families (catalog types 13–25).
All of these still obey the palette, typography, and **Forbidden** rules below — they add layout
conventions, not new primitives.

### Stat / numbers panel (type 14)

- The figure is the hero: `font-size="30"` (range 28–32), `font-weight="700"`, in the card's
  accent text color, `text-anchor="middle"`.
- Label sits below the figure: `font-size="10–11"`, `#555`, centered.
- Delta indicator: prefix the figure or add a small line with `▲` (green #1e6b2a) / `▼`
  (red #8a1d1d). Use the sign the source uses — never invent a direction.
- Cards are equal-width rounded rects (`rx="4"`), evenly spaced, one semantic tint each.

### Recap / takeaways card (type 13)

- Mental-model strip: a full-width purple (meta) band near the top holding the module's one
  mental model in `font-size="12–13"`, `font-weight="600"`.
- Takeaway chips: rounded rects, one Key Message per chip, with a small accent-filled circle
  carrying the number (`font-size="10"`, white text). Chips stack vertically, ~28–32px apart.

### Section recap strip (type 15)

- A single muted-blue band; 3–5 short labels separated by `›` or joined under one left-to-right
  arrow. Highlight the pivot label with the accent stroke.

### Annotated anatomy — callout leader lines (type 16)

- Artifact panel: neutral `#f0f0f0` rounded rect; its lines as left-aligned `<text>` at
  `font-size="10–11"`.
- Leader line: a thin gray (`#999`, `stroke-width="1"`) polyline from the label to the part,
  ending in a small 2px filled dot (not an arrowhead) at the target.
- Label text in the accent color matching the part's semantic role.

### Before / after (type 17) and 2×2 quadrant (type 19)

- Before/after: left/top panel muted (gray or `#d8eaf6`), right/bottom in accent (green #d4edd8
  or strong blue); one bold transformation arrow between, `stroke-width="2"`.
- Quadrant: two axis lines in `#999` with pole labels at the ends; four quadrant backgrounds at
  low-saturation tints; plotted items as accent dots (r=4–5) with adjacent labels.

### Swimlane (type 20), sequence (type 21), state machine (type 22)

- Swimlane: lane bands are full-width rects in alternating subtle tints; lane label left-aligned
  in the band's accent. Human = blue, AI = purple, tool/system = orange. Handoff arrows cross
  lanes in gray (#999).
- Sequence: participant headers across the top; lifelines are vertical dashed `#ccc` lines;
  request arrows blue, response arrows green; time flows top→bottom.
- State machine: states are blue rounded rects, the entry marker a small filled dot, transitions
  labeled directed arrows; terminal state green (success) or red (failure).

### Venn / overlap (type 25)

- Use `fill-opacity="0.35"` on overlapping `<circle>` elements so the intersection reads as a
  blend. `fill-opacity` is **permitted** — it is a flat opacity, not a gradient.

## Forbidden

- Gradients (`<linearGradient>`, `<radialGradient>`)
- Drop shadows (`<filter>`, `feDropShadow`)
- Animations (`<animate>`, `<animateTransform>`, CSS animations)
- External resources (`<image>`, external `href`, `<use>` with external URLs)
- Linked fonts (`@font-face`, Google Fonts URLs)
- JavaScript (`<script>`)
- Text rendered as paths (`<path>` used for letter shapes)
- IDs without namespacing (use `diagram-name--element` pattern if IDs are needed)

## Accessibility

- Every diagram must contain at least one `<text>` element
- The title is always rendered as a visible `<text>` element (not `<title>` metadata)
- Text must be semantic `<text>` elements, never path-traced glyphs
- Choose fill colors with sufficient contrast against their background (WCAG AA: 4.5:1 for text)

## File Structure

The SVG must be self-contained: open it in any browser and it renders correctly with no
network requests. No external dependencies of any kind.
