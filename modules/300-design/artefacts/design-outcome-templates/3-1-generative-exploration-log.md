# Generative Exploration Log

> **Serves V6 skill:** [3-1 Generative AI Design](../../ai-skills-for-levelup/sub-skills/3-1-generative-ai-design.md).
>
> **Purpose:** record one generative design run — what was asked, what the tool returned, what the designer kept or cut, and why. The log keeps human taste in the loop: it forces an explicit narrowing step so the team can see that a person made the call, not the model's safe average.
>
> **Format:** one log per run (one prompt, one tool, one batch of options). Markdown with tables. The log is stored next to the exported assets so the rationale travels with the work.
>
> **How to use:** copy this file into the project's exploration folder as `gen-log-<run-name>.md`; fill out every section as the run happens; link each shipped asset to its review note. Sections marked **REQUIRED** must not be empty. Sections marked **Optional** can be marked `N/A — <reason>`.

<img src="../diagrams/generative-design-output.svg" alt="The generative design output handoff: screen directions narrowed from five to two, brand-fit assets, and a localised microcopy set." width="100%">

---

## 1. Run identity *(REQUIRED)*

| Field | Value |
|---|---|
| **Run name** | Onboarding hero — direction sweep |
| **Run ID** | GEN-2026-014 |
| **Designer** | A. Designer |
| **Date** | 2026-06-25 |
| **Goal of the run** | Generate 4–6 distinct visual directions for the onboarding hero screen to react to in the next crit |
| **Tool** | Figma Make |
| **Model / mode** | Default image generation mode (tool-managed model) |
| **Inputs / references** | Brand colour tokens, 2 mood-board frames, product one-liner |

> If the tool does not name its model, write "tool-managed model" rather than guessing a version. Use only approved tools by name (Figma Make, DIAL, GitHub Copilot, Cursor, Claude Code, Dovetail, Miro); for anything else write a generic description such as "a text-to-image tool".

---

## 2. Prompt *(REQUIRED)*

Record the prompt verbatim — including any reference images, style notes, and constraints — so the run is reproducible.

> Generate 6 onboarding hero directions for a personal-finance app. Calm, trustworthy, not corporate. Use the brand palette (deep teal, warm sand, off-white). One clear focal subject per direction. Avoid stock-photo realism; favour illustration or soft 3D. 3:2 aspect.

**Constraints stated to the tool:**
- Brand palette only
- No human faces (avatar usage still under legal review)
- Leave clear top-left space for the logo lockup

---

## 3. Options generated *(REQUIRED)*

List every option the run produced — kept and cut alike. A short, honest description is enough.

| # | Thumbnail / file | One-line description |
|---|---|---|
| O1 | `o1-soft3d-coin.png` | Soft 3D coin stack, teal gradient ground |
| O2 | `o2-line-illustration.png` | Flat line illustration, single sprouting plant |
| O3 | `o3-abstract-flow.png` | Abstract flowing ribbons, sand-on-teal |
| O4 | `o4-isometric-room.png` | Isometric desk scene, busy |
| O5 | `o5-gradient-mesh.png` | Pure gradient mesh, no subject |
| O6 | `o6-paper-collage.png` | Paper-collage plant, textured |

---

## 4. Narrowing step *(REQUIRED — this is the point of the log)*

For each option, state the decision (**Keep** / **Cut** / **Iterate**) and the **human rationale**. Name a design or product reason, not "looks nice" — taste is a judgement a designer can defend, and it should beat the model's safe average.

| # | Decision | Human rationale |
|---|---|---|
| O1 | Keep | Reads as savings without a literal piggy-bank cliché; the focal subject is clear; the logo space holds |
| O2 | Iterate | Right register, but the plant metaphor is overused in fintech — ask for a less expected subject |
| O3 | Cut | Pretty but says nothing about the product; the model's "safe abstract" default |
| O4 | Cut | Too busy for a hero; competes with the headline |
| O5 | Cut | No subject — fails the "one clear focal point" brief |
| O6 | Keep | Texture gives warmth the brand lacks elsewhere; differentiates from competitors |

**Narrowing summary:** Two directions kept (O1, O6), one queued for a second prompt (O2). The cut set was dominated by the tool's safe, generic defaults (O3, O5); the kept set was chosen for product meaning and brand differentiation, not polish.

---

## 5. Review per shipped asset *(REQUIRED for anything that leaves this run)*

Every asset that ships from this run gets one review row. Keep the deep check in the review note; this is the at-a-glance gate. See [1-2-ai-output-review-note.md](1-2-ai-output-review-note.md).

| Asset | Brand fit | WCAG (contrast / legibility in context) | Copyright-clear | Review note |
|---|---|---|---|---|
| `o1-soft3d-coin.png` | Pass | Pass — headline overlay ≥ 4.5:1 on the chosen crop | Pass — generated, no traced source | [review-o1.md](1-2-ai-output-review-note.md) |
| `o6-paper-collage.png` | Pass | Review — the text band needs a scrim, logged | Pass — generated, no traced source | [review-o6.md](1-2-ai-output-review-note.md) |

> "Copyright-clear" means the asset is not a recognisable likeness of an existing work, brand, or person, and the tool's terms permit commercial use for this project. If unsure, route to legal before shipping — do not mark Pass.

---

## 6. Iterations spawned *(Optional)*

If the narrowing step queued a re-prompt (an "Iterate" decision), link the follow-up run so the chain stays traceable.

| From option | New run ID | What changed in the prompt |
|---|---|---|
| O2 | GEN-2026-015 | Replaced "plant" with an "open door / threshold" subject |

---

## 7. Outcome *(REQUIRED)*

One short paragraph: what shipped, what was parked, and the headline judgement the human made.

> Two directions (O1, O6) went into the crit deck; O6 won on warmth and differentiation and moved to high-fidelity. The run confirmed that the brief's "one clear focal point" rule did most of the filtering work — most cuts were the model's subject-less or cliché defaults. Net: the tool widened the option space fast; the designer's narrowing is what produced a defensible choice.

---

## How to fill this out (template guidance)

**Order of work:**
1. Fill § 1 Run identity and § 2 Prompt before generating — this makes the run reproducible.
2. Capture § 3 Options as the batch lands; do not curate yet.
3. Do § 4 Narrowing as a deliberate, separate pass — this is where taste is recorded.
4. Run § 5 Review only on what is intended to ship.
5. Close with § 6 Iterations and § 7 Outcome.

**Quality bar:**
- The prompt is recorded verbatim, not paraphrased.
- Every generated option appears in § 3 — including the cut ones.
- Every § 4 rationale names a design or product reason a peer could challenge.
- Every shipped asset has a review row with all three checks resolved (Pass or Review-with-a-link, never blank).

**Common mistakes to avoid:**
- Logging only the winners — the cut options and their reasons are the evidence that a human chose.
- Rationale that just restates the decision ("cut because it's bad").
- Treating polish as the selection criterion instead of fit-to-brief and product meaning.
- Marking copyright-clear by default — that is a legal judgement, not a design one.
- Shipping straight from the generator without a review row.
