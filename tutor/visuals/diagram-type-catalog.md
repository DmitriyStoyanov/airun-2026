# Diagram Type Catalog

> Reference catalog of supported diagram types. Each entry specifies when to use it, the
> structural layout, recommended sizing, and an existing exemplar to emulate.

## 1. Comparison / Split

**When to use:** Two (or occasionally three) alternatives contrasted side by side — AI vs Human,
Wide vs Deep, L2 vs L3, before vs after.

**Layout:** Two columns separated by a vertical dashed divider. Column header rect at top, items
listed below as bulleted `<text>` elements.

**Sizing:** viewBox `680×280–350`  
**Colors:** Left column = blue palette, right column = orange palette  
**Exemplar:** `modules/300-design/diagrams/design-ai-human-split.svg`

---

## 2. Linear Process Flow

**When to use:** A sequence of 3–7 steps where ordering matters and each step feeds the next.
Pipeline stages, workflow steps, phase progressions.

**Layout:** Horizontal boxes connected by arrows left-to-right. Each box is a rounded rect
with centered label text. Arrow markers between them.

**Sizing:** viewBox `720–900×140–200`  
**Colors:** All boxes = blue fill, arrows = gray (#999)  
**Exemplar:** `modules/700-data/diagrams/data-factory-analogy.svg`

---

## 3. DAG Flow (Non-linear)

**When to use:** Dependencies that are not strictly linear — fan-out, fan-in, parallel branches,
or conditional paths. Data pipelines, build graphs, multi-step orchestrations.

**Layout:** Boxes arranged in rows/columns with arrows showing dependencies. Allow vertical
stacking for parallel branches.

**Sizing:** viewBox `720–800×220–340`  
**Colors:** Boxes = blue fill, critical path = orange stroke, arrows = gray  
**Exemplar:** `modules/700-data/diagrams/dag-orchestration.svg`

---

## 4. Architecture / Layered

**When to use:** Stacked or connected system components — platform layers, integration
architecture, data flow through systems, infrastructure diagrams.

**Layout:** Horizontal layers stacked vertically, with arrows between layers showing data/control
flow. Each layer is a full-width rounded rect with contained sub-boxes.

**Sizing:** viewBox `800–960×200–400`  
**Colors:** Different semantic color per layer (e.g. purple=orchestration, blue=processing, green=storage)  
**Exemplar:** `modules/700-data/diagrams/pipeline-overview.svg`

---

## 5. Matrix / Grid

**When to use:** 2D classification with rows and columns — capability matrices, maturity levels,
responsibility assignments (RACI), feature comparisons across categories.

**Layout:** Table structure with dark header row, alternating row backgrounds. Column headers in
the first row, row labels in the first column.

**Sizing:** viewBox `800–960×350–540`  
**Colors:** Header = dark (#1a1a2e or #2c3e50, white text), rows alternating #fafafa / #f0f0f0  
**Exemplar:** `modules/900-security/diagrams/security-maturity-levels.svg`

---

## 6. Timeline / Phases

**When to use:** Temporal progression with 3–6 labeled stages — project phases, maturity journey,
adoption stages, lifecycle events.

**Layout:** Horizontal connected boxes (or a horizontal arrow with labeled markers). Phase labels
above, descriptions below. Optionally highlight the "current" or "target" phase.

**Sizing:** viewBox `760–900×160–220`  
**Colors:** Active/target phase = accent color, others = gray or muted blue  
**Exemplar:** `modules/700-data/diagrams/adlc-data-phases.svg`

---

## 7. Hierarchy / Tree

**When to use:** Nested categories, organizational structures, taxonomies, decompositions where
parent-child relationships matter.

**Layout:** Top-down tree with root at top, branches below. Each node is a rounded rect. Lines
(no arrows) connect parent to children.

**Sizing:** viewBox `680–800×280–400`  
**Colors:** Root = dark or purple, levels alternate blue/green/orange down the tree  
**Exemplar:** `modules/700-data/diagrams/deep-skill-map.svg`

---

## 8. Cycle

**When to use:** Iterative processes with feedback loops — PDCA, continuous improvement,
sprint ceremonies, monitoring-alerting-response loops.

**Layout:** Circular or rounded-rectangle arrangement of 3–6 phases with curved arrows showing
the cycle direction. One entry point arrow from outside.

**Sizing:** viewBox `680–720×280–360`  
**Colors:** One phase highlighted (the focus of this module), others muted  
**Exemplar:** `modules/700-data/diagrams/adlc-data-phases.svg` (with feedback arc)

---

## 9. Classification Grid (2×3, 3×2)

**When to use:** A small set (4–9) of categories that are conceptually grouped into a 2D layout
without being a formal table — quality dimensions, capability areas, concern quadrants.

**Layout:** Evenly spaced rounded-rect boxes in a grid (2 cols × 3 rows, or 3 × 2, or 2 × 2).
Each box has a bold label and 1–2 lines of description text.

**Sizing:** viewBox `720×200–300`  
**Colors:** Each box uses a different semantic color or all use one color with varying saturation  
**Exemplar:** `modules/700-data/diagrams/dq-six-dimensions.svg`

---

## 10. Tabular Reference

**When to use:** A structured reference list with 3+ columns and 5+ rows — framework components
(OWASP Top 10, STRIDE, NIST controls), tool comparison tables, capability registers.

**Layout:** Full table with header row and data rows. Column widths proportional to content.
Row numbers or category indicators in first column.

**Sizing:** viewBox `800–960×400–540`  
**Colors:** Dark header, alternating rows, optional accent for severity/priority columns  
**Exemplar:** `modules/900-security/diagrams/owasp-llm-top10.svg`

---

## 11. Hub and Spoke

**When to use:** A central concept/system with 3–8 peripheral elements that connect to it —
platform ecosystems, integration points, role responsibilities radiating from a central activity.

**Layout:** Central large box/circle with smaller boxes arranged around it. Lines (with or without
arrows) connect peripherals to the center.

**Sizing:** viewBox `720×300–380`  
**Colors:** Center = strong accent (blue or purple), spokes = lighter fills or varied semantics  
**Exemplar:** `modules/700-data/diagrams/collaboration-model.svg`

---

## 12. Decision Tree / Branching

**When to use:** A sequence of yes/no or multi-option decisions leading to different outcomes —
feasibility gates, classification logic, incident response routing.

**Layout:** Top-down flow with diamond or rounded-rect decision nodes and rectangular outcome
nodes. Edges labeled with decision criteria (yes/no, condition text).

**Sizing:** viewBox `680–800×300–420`  
**Colors:** Decision nodes = orange or purple, outcome nodes = green (success) or red (failure)  
**Exemplar:** `modules/300-design/diagrams/feasibility-gate.svg`

---

# Extended types

> Types 1–12 are the structural core. Types 13–25 extend the catalog into three purposes —
> **summary/synthesis** (13–15), **clarification** (16–19), and **flow/state** (20–22) — plus
> **structural extras** (23–25). They exist to carry *more* visual information per module:
> summaries consolidate, clarification diagrams unpack a single artifact, flow/state types show
> who-does-what and how-things-move. New types have no in-repo exemplar yet; the first instances
> land in the Module 500 pilot and become the exemplars thereafter.

## Summary / synthesis family

These have a distinct purpose from the structural types: they **consolidate** content the reader
just absorbed, rather than explaining one new concept. See `diagram-heuristics.md` →
"Summary & synthesis visuals" for when to generate them (they use their own triggers, not the
≥2 rule).

## 13. Recap / takeaways card

**When to use:** Consolidate a theory file's key messages and its one mental model into a single
at-a-glance panel. One per theory file (wide and deep) when the file carries ≥4 Key-Message
bullets or ≥3 load-bearing concepts. Illustrates existing Key Messages — does not author new ones.

**Layout:** Title banner; a pinned strip stating the module's one mental model; below it, 4–7
numbered takeaway chips (rounded rects, one line each) carrying the existing Key Messages.

**Sizing:** viewBox `720–820×280–440`  
**Colors:** Mental-model strip = purple (meta); takeaway chips = blue with accent-filled number badges  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 14. Stat / key-numbers panel

**When to use:** A passage states **≥2 hard numbers** within ~150 words — outcomes, deltas,
budgets, benchmarks. Renders the curriculum's "numbers not adjectives" rule as visual anchors.

**Layout:** A row of 2–4 big-number cards. Each card: the figure at 28–32px, a short label
beneath, and an optional ▲/▼ delta indicator.

**Sizing:** viewBox `720–900×150–230`  
**Colors:** Positive deltas green, cost/negative red or orange, neutral blue; figure in the card's accent  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 15. Section recap strip

**When to use:** A multi-part section (3+ sub-ideas, ~600+ words) whose throughline is easy to
lose. At most one per major section.

**Layout:** A horizontal band of 3–5 connected mini-labels sitting under a single throughline
arrow, with the section's pivot idea highlighted.

**Sizing:** viewBox `760–900×120–170`  
**Colors:** Muted blue band, accent on the pivot label, arrow gray  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## Clarification family

## 16. Annotated anatomy (callout labels)

**When to use:** A single artifact whose internal parts need naming — a prompt, an ADR, a data
contract, a kata spec, a commit message, a `CLAUDE.md`. Pure clarification of "what each part is."

**Layout:** The artifact rendered as a central panel (its lines as `<text>`), with callout
leader-lines running from labels in the margin to the part each names.

**Sizing:** viewBox `760–960×300–460`  
**Colors:** Artifact panel neutral (#f0f0f0); each label in the accent matching its part's role; leader lines thin gray (#999)  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 17. Before / after transformation

**When to use:** An L2→L3, manual→AI-native, or before→after contrast — the course's core arc.

**Layout:** Two panels (side-by-side or stacked) with a bold transformation arrow between them;
the "before" panel muted, the "after" panel in accent. Optional delta callouts on the arrow.

**Sizing:** viewBox `760–900×240–360`  
**Colors:** Before = gray / muted blue; after = green or accent blue; transformation arrow strong  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 18. Concept map

**When to use:** 4–8 interlinked concepts with **labeled relationships** that don't form a strict
parent-child hierarchy (use Hierarchy/Tree for that).

**Layout:** Nodes placed for clarity, connected by edges that carry a short verb label ("feeds",
"gates", "depends on"). Cluster related nodes by color.

**Sizing:** viewBox `760–900×320–460`  
**Colors:** Nodes color-coded by cluster (≤3 semantic colors); edges gray with small labels  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 19. 2×2 quadrant / positioning

**When to use:** Items positioned on two **continuous** axes — effort vs impact, risk vs value,
build vs buy. Distinct from Matrix/Grid, which uses discrete categorical rows × columns.

**Layout:** Two axes with labeled poles, four tinted quadrant backgrounds, items plotted as
labeled dots.

**Sizing:** viewBox `600–720×400–460`  
**Colors:** Quadrants lightly tinted (e.g. top-right green = best); axis lines gray; item dots accent  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## Flow / state family

## 20. Swimlane flow

**When to use:** A process split across actors — human / AI / tool, or SDLC role handoffs —
where *who does what, when* is the point. A strong fit for this curriculum's collaboration models.

**Layout:** 2–4 horizontal lanes labeled at the left; each step sits in its owning lane; arrows
crossing lanes mark handoffs.

**Sizing:** viewBox `800–960×240–360`  
**Colors:** Lane bands alternate subtle tints; human lane blue, AI lane purple, tool lane orange; handoff arrows gray  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 21. Sequence diagram

**When to use:** An ordered message exchange between 2–4 participants over time — an agent ↔ tool
↔ human loop, a request/response handshake.

**Layout:** Participant headers across the top with vertical dashed lifelines; horizontal arrows
are messages; top-to-bottom is time; self-calls shown as small return loops.

**Sizing:** viewBox `720–900×280–420`  
**Colors:** Lifelines gray dashed; request arrows blue, response arrows green; participant headers per-role  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 22. State machine

**When to use:** An entity moving through discrete states via labeled transitions — a ticket
lifecycle, an agent's loop states, a PR's review states.

**Layout:** State nodes (rounded rects) joined by labeled directed arrows; an entry dot, and an
optional terminal state.

**Sizing:** viewBox `720–860×280–420`  
**Colors:** States blue; active/target state accent; terminal state green or red; transition labels on the arrows  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## Structural extras

## 23. Pyramid / layered priority

**When to use:** A stacked priority or volume hierarchy — the test pyramid, a priority stack,
a foundation-to-peak progression.

**Layout:** Stacked trapezoids, widest at the bottom; each tier labeled with its name and role.

**Sizing:** viewBox `600–720×280–360`  
**Colors:** Tiers graded one hue, light at the base to dark at the apex (or one semantic color per tier)  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 24. Funnel

**When to use:** Narrowing stages where volume drops at each step — candidate → filter → select,
or lead → qualified → won.

**Layout:** Stacked narrowing bars, top to bottom; each labeled with the stage name and an
optional count.

**Sizing:** viewBox `600–720×260–340`  
**Colors:** Single hue darkening downward; counts in accent  
**Exemplar:** — (new; first instance in the Module 500 pilot)

---

## 25. Venn / overlap

**When to use:** 2–3 sets with a meaningful intersection — shared responsibilities, overlapping
concerns, where-two-roles-meet.

**Layout:** 2–3 overlapping circles using `fill-opacity` (≈0.35) so the intersection reads as a
blend; a label in each exclusive region and in the overlap.

**Sizing:** viewBox `600–720×300–380`  
**Colors:** Circle A blue, B orange, (C green); region labels in dark text  
**Note:** `fill-opacity` is permitted for the overlap — it is not a gradient.  
**Exemplar:** — (new; first instance in the Module 500 pilot)
