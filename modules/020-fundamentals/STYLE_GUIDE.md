# Style Guide for AI-Native SDLC Curriculum Modules

> Reference module: `ai-native-sdlc-foundation/` (Section 0.2 — AI-Native SDLC Fundamentals).
> Audience for this document: SMEs and AI agents drafting content for **other modules** in the same bootcamp.
> Goal: replicate the *delivery* — tone, structure, rhythm, formatting — without copying the content.

This guide describes **how** the reference module is written, not **what** it says. The content of every other module is independent. The form is shared.

---

## 1. Voice and tone

### 1.1 Default voice

Write in **second person**. The reader is always *you*; the reader's team is always *your team*. Avoid third-person generalities ("engineers should…", "a developer might…"). The reader is being addressed directly, not described.

Write in **declarative sentences**. Strip hedges: "perhaps", "in some cases", "it could be argued". If a claim needs a qualifier, name the qualifier ("at L2 specifically", "on client projects with PII", "in 2026"). Vague hedging signals uncertainty about the idea; named qualifiers signal precision.

Use **plain words**. "Use" not "utilize". "Help" not "facilitate". "About" not "regarding". The course is technical, but the prose is not bureaucratic.

### 1.2 Tone

The tone is **confident, slightly provocative, never preachy**. Three calibration points:

- **Confidence without arrogance** — state things plainly. "Most teams that 'use AI' are AI-Assisted. A few teams are AI-Native." No softening, no flourish.
- **Provocation as engagement** — open sections with claims that confront a comfortable assumption. "Most maturity models give you one number. One number hides the real problem." This is the signature move of the reference module: name the comfortable belief, then dismantle it in the next paragraph.
- **No moralizing** — never tell the reader they *should* care, or that AI is *important*. Show why through example. The reader decides.

### 1.3 Stance toward the reader

The reader is **a working practitioner**, not a student. Assume they:

- Have shipped software before
- Have used at least one AI tool in their work
- Are busy and skeptical
- Will skim before they read

Write for that reader. Do not over-explain basics. Do not under-explain jargon — define it once, then use it. The reference module's Block 6 (shared vocabulary) is the canonical example: every term gets a *Definition*, a *In plain language* restatement, a *In your project* concrete grounding, and a *Contrast with* anti-definition.

### 1.4 Signature rhetorical moves

These appear repeatedly in the reference module. Use them.

| Move | Pattern | Example from reference |
|---|---|---|
| **Contrastive definition** | "X is not Y. X is Z." | "L3 is an operating model — not a toolset." |
| **The "let us be precise" pivot** | Used to dismantle a fuzzy term | "The word 'model' in 'operating model' is doing a lot of work. Let us be precise." |
| **Triadic enumeration** | Three properties, three rules, three shifts | "Three properties define it: Reusable. Stage-aware. Artifact-driven." |
| **Year-by-year framing** | Anchors change in time | "In 2023… In 2024… In 2026…" |
| **Before/after vignette** | Same task, two operating models | The "Same tool. Completely different operating model." paragraph in Block 1. |
| **Confronting question** | Forces self-assessment | "If your AI Champion left the team tomorrow — would the team's AI usage change significantly?" |
| **Quotable one-liner** | Used sparingly, as a callout | *"The hottest new programming language is English."* |
| **"Two things to notice"** | Highlights pattern after a table or list | After every L1/L2/L3 table the reference module flags 1–2 non-obvious takeaways. |
| **Concrete > abstract** | Every concept is grounded in a specific role on a specific project | A BA does X. A developer does Y. Not "users do…". |

### 1.5 What to avoid

- **Filler sentences** that summarise what was just said. The reader is going to read the next paragraph; they do not need a recap of the last one.
- **"In this section we will…"** preambles. The block heading and time stamp already do that.
- **AI-vendor marketing language**: "transformative", "revolutionary", "game-changing", "unlock", "supercharge", "10x". The reference module never reaches for these.
- **Apologies and disclaimers**: "Of course, this is just one perspective…", "Reasonable people disagree…". State the position. If the reader disagrees, that is their prerogative.
- **Emoji as decoration**. Emoji in this curriculum are *semantic markers* (see §3.4). Do not sprinkle them.

### 1.6 Company voice (EPAM) — when and where

The default narrator is the **second-person practitioner voice** defined in §1.1. The reader is *you*; their team is *your team*. EPAM appears in the material, but **not as the narrator of the running prose**.

This matters for two reasons. First, the moment the narrator becomes "we at EPAM…", the reader is moved from subject to audience and the practitioner contract that §1.1 sets up collapses. Second, vendor-style first-person plural ("Our approach is…", "We believe…") pulls the tone toward the marketing register §1.5 forbids.

**Allowed zones for company voice / institutional register:**

| # | Zone | What is allowed |
|---|------|------------------|
| 1 | **Cover sheet** (`theory-wide-section-X.Y-<slug>.md`) | A short preface (≤5 sentences) signed *"From the EPAM AI Run program team"* — sets the program frame before the second-person contract starts |
| 2 | **Callouts** (`🎓`, `📎`, `⚠️`, `🏛`) | Institutional attribution, policy mandates, framework references, "EPAM perspective" notes — see §3.4 |
| 3 | **Wrap-up block** (final theory block) | One short signing-off callout permitted at the close — links the module to the program, not to the next concept |

**Forbidden zones (running prose only — practitioner contract is load-bearing here):**

- Numbered sub-sections (`<N.1>`, `<N.2>`…) inside theory blocks
- L1/L2/L3 maturity tables
- Anti-pattern blocks (`AP-N`)
- Kata `Task`, `Output Template`, `Review Criteria`, and `Bridge` sections
- 🔍 Check your thinking questions

**Allowed forms (use these freely where appropriate):**

- Third-person attribution: *"EPAM's AI Run framework defines L3 as…"*, *"In EPAM's AI Maturity Program, this dimension is measured by…"*
- 📎 framework reference callouts: *"📎 EPAM AI Maturity Program Framework: …"*
- 🎓 EPAM Learn pointers to internal courses
- ⚠️ mandatory policy callouts
- 🏛 EPAM perspective callouts — used sparingly (at most one per block) to surface the institutional view on a point the reader has just absorbed

**Forbidden forms anywhere in body prose:**

- First-person plural company voice: *"We at EPAM believe…"*, *"Our approach is…"*, *"EPAM teaches you to…"*
- Promotional framing: *"EPAM's industry-leading…"*, *"EPAM unlocks…"*, *"EPAM transforms…"* (§1.5 vendor-marketing rule applies double here)

If a sentence reads naturally with "EPAM" as a third-person subject of attribution, it belongs in the prose. If it requires "we" or "our" to make sense, it belongs in a callout — or in the cover-sheet preface.

---

## 2. Module structure

### 2.1 Module shape (mandatory)

A module = **Theory blocks** + **Kata exercises**, with a small set of meta files.

Required files for every module:

| File | Purpose | Notes |
|---|---|---|
| `theory-wide-section-X.Y-<slug>.md` | Cover sheet: total time, audience, "how to use this course", learning outcomes for the module | Short — under 20 lines. The reference module's version is 15 lines. |
| `learning-outcomes.md` | Outcomes for Theory (W1, W2…), Kata (WK1, WK2…), Assessment questions | Knowledge-check + self-reflection questions, each tagged back to a W-code |
| `block-0-<slug>.md` | The "Why this matters right now" cold-open | Always Block 0. Always opens with the year, the shift, and the problem. |
| `block-1-<slug>.md` … `block-N-<slug>.md` | Theory blocks | 5–9 blocks total; see §4 for sizing |
| `block-N+1-wrap-up-and-bridge-to-kata.md` | Close the loop on Block 0's questions; bridge to katas | Always the final theory block, always ≤5 min |
| `kata-1-<slug>.md` … `kata-M-<slug>.md` | Practical exercises (2–3 katas) | Each produces a committed artifact; see §5 |
| `section-X.Y-materials-and-links.md` | All external + internal references, organized by block | Tagged 📌 Required / 📖 Pre-reading / 🔎 Go deeper |
| `assets/` | Images, diagrams referenced by blocks | PNG/SVG; referenced with relative paths |

### 2.2 Block anatomy

Every theory block follows the same skeleton:

```
# Block <N> — <Title in Title Case>

⏱ <minutes> minutes | Learning Outcome: **W<n>**

---

## <N.1> <Section title>

<Body>

## <N.2> <Section title>

<Body>

...

---

## 🔍 Check your thinking — Block <N>

<3 numbered questions that force the reader to apply the block to their own project>
```

Notes:

- **Block number** appears in the H1, in the filename, and in any cross-references.
- **Time stamp** uses the ⏱ emoji and reads `⏱ 15 minutes` (not "15 min", not "15 minutes reading"). Block 0 omits the Learning Outcome tag — it is motivational, not assessed.
- **Subsection numbers** use the form `<block>.<sub>` — `1.1`, `1.2`, `3.4`. These are visible numbers, not just heading levels.
- **Triple-dash separators** (`---`) divide major sections inside a block. They are not decoration — they are reading rest points.
- **"Check your thinking"** closes every theory block. Always exactly 3 questions, always tied to the reader's own project, never multiple-choice. They are not graded.

### 2.3 Kata anatomy

Every kata follows this skeleton (see `kata-1-*.md` for the canonical version):

```
# Kata <N> — <Name>

| # | Field | Value |
|---|-------|-------|
| 1 | **Kata** | <N> of <M> |
| 2 | **Name** | <Name> |
| 3 | **Time** | <minutes> |
| 4 | **Learning Outcome** | WK<n> — <restated outcome> |
| 5 | **Audience** | Cross-functional (any role) |
| 6 | **Format** | Solo / Pair / Solo → Pair |
| 7 | **Output artifact** | `<filename>.md` — committed to <location> |

---

## Context
<2–4 sentences: why this Kata exists, what failure mode it counters>

## Task
<Numbered steps. Every step is an instruction, not a description. Embedded ⏱ time checks.>

## Output Template
<A fenced markdown code block the reader copies verbatim. Every field is named. Placeholder syntax is consistent.>

## Review Criteria
<Numbered table. Pass threshold X of X. Name non-negotiable items explicitly.>

## Anti-Pattern Connection
<Primary AP / Secondary AP — name them, state what this Kata counters>

## Bridge
<One paragraph: how this Kata's artifact feeds the next Kata or section>
```

The Kata is the load-bearing pedagogical unit. The Theory blocks exist to make the Kata possible. Treat Kata design with the most rigor — see §5.

### 2.4 File naming

- Lowercase, kebab-case
- Numbered prefix (`block-3-`, `kata-2-`) so files sort naturally in any file browser
- Slug after the prefix is a compressed restatement of the title — keep it readable
- No dates, no author initials, no version numbers in filenames

### 2.5 Cross-references between blocks

The reference module links forward and backward constantly. Examples:

- "You will assess this in **Kata 3 — Maturity Gap Analysis**."
- "This is the most important conceptual shift… see Block 2."
- "Return to the three questions you answered before Block 0."

These cross-references are **part of the pedagogy**. They turn a sequence of files into a single arc. Every new module should:

- Reference Block 0's setup questions in the wrap-up block
- Reference Theory blocks from Katas by name and outcome
- Reference earlier modules' artifacts where the new module builds on them ("the prompt template you committed in Section 0.2, Kata 2…")

---

## 3. Visual patterns and formatting

### 3.1 Numbered tables

Tables in the reference module almost always have a leading `#` column. This is not decoration — it gives every row a stable handle for discussion ("look at row 4 of the comparison table").

```markdown
| # | Property | AI-Assisted | AI-Native |
|---|----------|-------------|-----------|
| 1 | **Unit of work** | Individual task | Team pipeline |
| 2 | **AI output** | Suggestions, completions | Reviewed, committed artifacts |
```

When the table is a maturity grid, the leading column is empty (header is blank) and rows are L1/L2/L3:

```markdown
| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | Assisted | <description> |
| 2 | L2 | Augmented | <description> |
| 3 | L3 | Agentic | <description> |
```

Bold the dimension name in the first descriptive column. Keep cells one sentence or one fragment — no paragraphs inside tables.

### 3.2 Quote callouts

The `>` blockquote is overloaded with several semantic uses. Distinguish them by the *first character* of the quote:

| First char | Meaning | Example |
|---|---|---|
| (text) | An emphasized statement or principle | `> Without context engineering, AI tools produce generic output.` |
| `*"…"*` | A direct quotation, attributed | `> *"The hottest new programming language is English."* — Andrej Karpathy` |
| `📎` | A reference to an internal/external resource | `> 📎 EPAM AI Maturity Program Framework: https://...` |
| `📖` | "Go deeper" optional reading | `> 📖 Want to go deeper? Hugging Face blog: …` |
| `📺` | Video to watch before/after the block | `> 📺 Watch before reading (5 min)` |
| `⚠️` | Mandatory policy / warning | `> ⚠️ Before you use any AI tool on a client project — read this` |
| `⏱` | Time check inside a Kata | `> ⏱ **Time check:** Steps 1–2 = 3 min.` |
| `🔍` | "Check your thinking" prompt block (used as section header, not callout) | — |

The reference module uses callouts heavily but **never decoratively**. Every callout has a semantic role.

### 3.3 Bold and italic

- **Bold** for: term introduction (first time only), key-claim sentences inside a paragraph, table column emphasis, field names in callouts.
- *Italic* for: direct quotations, "in plain language" restatements of jargon, occasional emphasis when bold would be too loud.
- Never bold an entire paragraph. Never italicize for "tone" — only for the semantic uses above.

### 3.4 Emoji legend (semantic, not decorative)

| Emoji | Meaning | Where it appears |
|---|---|---|
| ⏱ | Time stamp | Block header, kata time checks |
| 🔍 | Check your thinking | Closing reflection in every block |
| 📌 | Required reading | Materials & links file |
| 📖 | Pre-reading / go deeper | Materials & links file, inline callouts |
| 🔎 | Go deeper (optional) | Materials & links file |
| 📎 | External or institutional resource reference | Inline callouts, attribution of EPAM frameworks |
| 🎓 | EPAM Learn course pointer | Inline callouts linking the block to an internal EPAM course |
| 🏛 | EPAM perspective (institutional view) | Inline callouts — at most one per block; see §1.6 |
| 📺 | Video resource | Block 3 opener (canonical example) |
| ⚠️ | Mandatory / compliance warning | Block 2 opener (EPAM AI policy) |
| 🌐 | Web / browser-related concept | Block 6 (Agentic Browser sub-term) |
| 🎙 | Voice / audio concept | Block 6 (Voice Mode sub-term) |

If you need a new emoji, treat it as adding a vocabulary term — assign one meaning, document it here, use it consistently.

### 3.5 The L1/L2/L3 maturity table pattern

When a block describes progression across maturity levels, use this exact column structure:

```markdown
| | Level | Label | What it looks like |
|---|-------|-------|-------------------|
| 1 | L1 | <Label, one word> | <2–4 sentences of observable signals> |
| 2 | L2 | <Label, one word> | <2–4 sentences of observable signals> |
| 3 | L3 | <Label, one word> | <2–4 sentences of observable signals> |
```

Each row's "What it looks like" must describe **observable** behavior, not aspirations. "Prompts are versioned" is observable. "Team is mature" is not.

### 3.6 Anti-pattern blocks (template)

Anti-patterns are a recurring artifact type. Every anti-pattern in the curriculum should be written using this template:

```markdown
## AP-<N> — <Name>

> *"<A one-line quote from a real team member that captures the pattern>"*

**What it looks like:** <2–4 sentences. Observable signals only.>

**Why it happens:** <2–3 sentences. Root cause — not blame.>

**What it blocks:**

- <Maturity dimension affected>
- <Specific transition prevented>
- <Downstream consequence>
- <When the pattern goes uncorrected>

**The fix:** <2–4 sentences. Specific, actionable, no platitudes. Where possible, frame as a process decision, not a tooling decision.>
```

Always end the block of all anti-patterns with a summary table:

```markdown
| # | Anti-pattern | Primary dimension blocked | Maturity transition prevented |
|---|-------------|--------------------------|-------------------------------|
```

### 3.7 Code blocks and templates

- **Fenced markdown code blocks** are used for *artifact templates the reader copies* (Kata Output Templates). They are not used for "decorative" code.
- **Inline code** (backticks) is used for: filenames, paths, placeholders (`{{placeholder}}`), tool names when referring to the executable (`Claude Code`, `Cursor`), and `agents.md`-style configuration files.
- **No code blocks for emphasis.** If you would not run it, do not fence it.

### 3.8 Diagrams and assets

When a diagram appears, it appears with a caption directly below:

```markdown
![<Alt text — descriptive, not "image">](assets/<filename>.png)
*Source: <Attribution>*
```

The two reference module diagrams (`l3-practitioner-profile-venn.png`, `enterprise-ai-pdlc-scaling-matrix.png`) follow this pattern. The caption is italicized and credits the source. Never embed a diagram without a textual explanation in the paragraph above it — the reader who skims images alone should still get the point.

---

## 4. Sizing, rhythm, and timing

### 4.1 Module-level sizing

The reference module is built around a **~270-minute total budget**:

| Component | Time | Share |
|---|---|---|
| Theory blocks (9 total) | ~155 min | 57% |
| Wide Kata (3 exercises) | ~115 min | 43% |
| **Module total** | **~270 min** | **100%** |

When designing a new module, target a **comparable theory-to-practice ratio**. The Kata block (practice) should be substantial relative to Theory — Theory is the scaffolding, Kata is where learning lands. The reference module's theory share is inflated by a 30-minute LEAP pre-read inside Block 3; net interactive Theory is closer to the Kata share.

### 4.2 Block-level sizing

Reference module block budget:

| Block | Topic role | Time |
|---|---|---|
| 0 | Cold-open / motivation | 12 min |
| 1 | Core paradigm / framing | 18 min |
| 2 | Operational model | 15 min |
| 3 | Diagnostic / matrix (the central deliverable block, incl. ~30 min pre-read) | 60 min |
| 4 | Implication / consequence | 10 min |
| 5 | Anti-patterns | 10 min |
| 6 | Shared vocabulary | 10 min |
| 7 | Framework deep-dive | 15 min |
| 8 | Wrap-up + bridge | 5 min |

The **diagnostic block** (the one that produces the framework the Kata applies) is always the longest. Everything else is calibrated around it. A deep-dive block immediately before wrap-up is optional but useful when a framework introduced earlier benefits from a wider-lens treatment after the diagnostic and vocabulary have landed.

### 4.3 Word counts (approximate)

- **Block 0 (motivation)**: 400–700 words. Short and pointed.
- **Standard theory block**: 1,000–1,800 words.
- **Diagnostic/framework block**: 2,000–3,000 words. This is the only block that earns the right to run long.
- **Wrap-up block**: 300–500 words. Recap-and-bridge only.
- **Kata**: 1,000–2,500 words including the Output Template fenced block.

If a block exceeds 3,000 words, split it. Long blocks lose the reader.

### 4.4 Pacing inside a block

A standard theory block contains **3–5 numbered subsections** (e.g. `1.1`, `1.2`, `1.3`). Each subsection is one of:

- A definition or framework
- A comparison (often a table)
- A concrete example or vignette
- A "why this matters for your team" connector

Rhythm: **definition → comparison → example → consequence**. The reference module's Block 1 is the clean illustration of this.

A good pacing check: a reader should be able to stop at any `---` separator, walk away for an hour, and resume without re-reading the previous section. Sections are self-contained units of thought.

### 4.5 Information density

The reference module is **information-dense**. There is no padding. A rough density target:

- Every paragraph either introduces a concept, illustrates one, contrasts two, or moves to the next.
- A paragraph that does none of these four things should be deleted.
- Tables and lists carry information that would otherwise need a paragraph. Use them when the structure is parallel; use prose when it is not.

### 4.6 Reader checkpoints

Every block ends with a **🔍 Check your thinking** section: exactly 3 numbered questions, each asking the reader to apply the block to their own project.

Question patterns that work:

1. **The "name one" question** — forces a concrete instance ("Name one Commodity AI capability your team uses today.")
2. **The "what would happen if X" question** — forces a counterfactual ("If your AI Champion left tomorrow…")
3. **The "score yourself" question** — forces a self-assessment against the framework just introduced.

Avoid:

- Multiple choice
- Questions the reader can answer without engaging the framework
- Questions that are really "Did you read this?" comprehension checks

### 4.7 Time stamps as a discipline

The ⏱ time stamps are not estimates — they are **commitments to the reader**. Two consequences:

1. If you cannot deliver a block's content in the stated time, either cut the content or raise the time stamp. Do not let them drift apart.
2. Kata steps include ⏱ time checks at sub-step granularity ("Steps 1–2 = 3 min. Step 3 = 5 min."). This rhythm tells the reader when to stop polishing and move on.

---

## 5. Kata design

Katas are the deliverable. Everything else exists to make them possible. Design them to a higher standard than the Theory.

### 5.1 Kata anatomy (recap)

Use the skeleton from §2.3. Every kata in the curriculum must have:

- A 7-row metadata table at the top
- A short Context section (2–4 sentences) that names the failure mode the Kata counters
- Numbered Task steps with embedded ⏱ time checks
- An Output Template the reader copies verbatim
- A Review Criteria checklist with an explicit pass threshold ("X of X", with non-negotiable items called out)
- An Anti-Pattern Connection naming which AP this Kata directly counters
- A Bridge sentence linking the Kata's artifact to the next Kata or module

### 5.2 The artifact rule

Every Kata produces **one committed artifact**, in markdown, with a fixed filename pattern. This is non-negotiable. The reference module's three artifacts:

- `model-selection-note.md`
- `prompt-template-[task-name].md`
- `maturity-gap-analysis.md`

The artifact is the **proof** the Kata happened. A Kata that does not produce a committed artifact is a discussion, not a Kata.

### 5.3 Output Template discipline

The Output Template is a fenced markdown block the reader **copies exactly**. Rules:

- Every section header is present, even if empty
- Placeholders use square brackets: `[Name — Role]`, `[One sentence — the specific recurring task]`
- Variable placeholders inside prompts use double curly braces: `{{user_story}}`
- A `Revision History` table at the bottom of every artifact, with v1.0 (initial) and v1.1 (post-review) rows
- Dates use `YYYY-MM-DD`

Do not let the template drift. If a Kata's Output Template lacks a Revision History or a committed-location field, the curriculum has lost its artifact-driven discipline.

### 5.4 Review Criteria

Every Kata ends with a numbered Review Criteria checklist:

- 8–12 items typically
- Each item is observable from the artifact alone — no "the reviewer judges intent"
- Pass threshold is stated as "X of X" (the reference module uses 9/9, 11/11, 12/12)
- Non-negotiable items are called out by number ("Items 3, 6, and 9 are non-negotiable")

The non-negotiable list is the **definition of done**. Everything else is quality; these are existence.

### 5.5 Time pressure as a design element

Katas have aggressive time budgets. The reference module's are 15, 25, and 75 minutes. The pressure is deliberate:

- It forces the reader to ship a real artifact, not a perfect one
- It exposes the gap between intention and execution
- It makes the artifact transferable across teams ("I built this in 15 minutes, you can review it in 15 minutes")

Embedded ⏱ time checks at the sub-step level enforce this. They are not suggestions.

### 5.6 The Anti-Pattern Connection

Every Kata names the anti-pattern it counters. The reference module's three:

- Kata 1 (Model Selection Note) → AP-5 (Chat as Delivery), AP-2 (Tool Cargo Cult)
- Kata 2 (Shared Prompt or Skill Template) → AP-1 (Artifact Hoarding), AP-5 (Chat as Delivery)
- Kata 3 (Maturity Gap Analysis) → AP-4 (Anecdote as Metric), AP-3 (Individual Hero), AP-5 (Chat as Delivery)

This connection makes the Kata's purpose explicit. It is not a "useful exercise" — it is a **counter-measure** to a named failure mode.

### 5.7 The Bridge

The closing Bridge paragraph links the Kata's artifact to the next thing the reader will do. The pattern:

> The model you selected here is the tool you will use to build your reusable prompt template in Kata 2 — the two artifacts are connected by design.

The Bridge does two things at once: it tells the reader the work was not isolated, and it sets the expectation for the next Kata. Always include it.

---

## 6. Materials and links

### 6.1 The materials file

Every module has a `section-X.Y-materials-and-links.md` file. It is **not optional**.

Required structure:

1. A short legend block at the top (📌 Required / 📖 Pre-reading / 🔎 Go deeper)
2. An "Internal Resources" section (numbered table — `#`, Resource, URL, Used in, Type)
3. "External Resources — by Block" sections, with each resource getting its own subsection containing:
   - A title with a stable ID (E-1, E-2…)
   - The author / source
   - A 2–3 sentence summary of what it covers and why it is referenced
   - The reading/watching time
   - The link
4. A summary table at the bottom listing **all** materials in one place — IDs, titles, source, block, type, free/paid, time

### 6.2 Linking discipline

When the body of a block cites a source, use a `📎` callout immediately after the relevant paragraph:

```markdown
> 📎 Source: Anthropic, *"Building Effective Agents"*, December 2024
> https://www.anthropic.com/engineering/building-effective-agents
```

The same source appears with full annotation in `section-X.Y-materials-and-links.md`. The inline callout is the pointer; the materials file is the catalogue.

"Go deeper" links use 📖 and are framed as optional:

```markdown
> 📖 Want to go deeper? Hugging Face blog: *"What's Software 3.0?"*
> https://huggingface.co/blog/fdaudens/karpathy-software-3
```

### 6.3 Cite primary sources

The reference module cites Karpathy's actual YC talk, Anthropic's actual engineering blog, the Wikipedia entry, AWS's documentation. It does **not** cite secondary "explainer" articles when the primary source is available. New modules should do the same: link to the primary work, not to a blogger's summary of it.

### 6.4 EPAM anchor in every block

**Rule:** every theory block and every kata must contain at least one EPAM anchor. The cover sheet must contain a program-team preface (see §1.6, zone 1).

An anchor is any one of:

- A `🎓 EPAM Learn` pointer to an internal course
- A `📎` reference to an internal EPAM framework, document, or platform (e.g. AI Maturity Program Framework, AI Run framework, MCP Hub)
- A named EPAM tool, platform, or framework inline in the prose — **DIAL**, **CodeMie**, **ELITEA**, **MCP Hub**, **AI Run**, **AI Factory**, **AI Maturity Matrix**. The names are recognizable on their own; do not force an "EPAM" prefix on every occurrence unless the surrounding context is genuinely ambiguous (for example, when the same paragraph compares EPAM platforms against external tools and the affiliation would otherwise be unclear)
- A `⚠️` mandatory-policy callout that cites an EPAM policy
- A `🏛 EPAM perspective:` callout (used sparingly per §1.6)

**Why this rule exists:** the curriculum is internal-first. If a single file is read outside its intended audience — shared with a client, archived, leaked — the institutional origin should be unambiguous from the file alone, without context from the surrounding module. One anchor per block is enough; multiple anchors are common but not required.

**Verifiability — non-negotiable.** Every institutional claim in an anchor must be sourceable from an existing internal reference: an EPAM Learn course, a public EPAM framework page, the materials file (`section-X.Y-materials-and-links.md`), or another block in this module. Do not write attributions that *sound* plausible but cannot be sourced (e.g. "drawn from EPAM delivery reviews across 2024–2026", "the operating model EPAM teams are converging on"). The course will leak. An unsourced institutional claim, once external, is a worse failure mode than no anchor at all — and it directly violates the AP-4 (Anecdote as Metric) discipline the curriculum teaches.

**What does not count:**

- Vague phrases like *"the company"* or *"our organization"* without naming EPAM
- A mention buried only in `section-X.Y-materials-and-links.md` (the materials file is the catalogue, not a substitute for an in-block anchor)
- Generic references to tools that EPAM uses but does not own (Copilot, Cursor, Claude Code) — those do not anchor the file to EPAM

---

## 7. Pedagogical principles baked into the form

These are the load-bearing ideas the structure exists to deliver. If a new module's content cannot fit this form, the form is probably right and the content needs reshaping.

### 7.1 Artifacts, not chats

Every Kata produces a committed artifact. This is not a stylistic choice — it is the operating model the curriculum teaches. The reference module's own form is the demonstration: a course about artifact-driven AI delivery is itself delivered as artifacts.

A new module's content can be anything. Its **output** must be an artifact.

### 7.2 Diagnose before prescribing

The reference module spends Block 3 (the longest block) on a diagnostic framework before it spends Block 5 on anti-patterns and Block 7 on a framework deep-dive. The reader is never told what to do until they have a way to know where they stand.

Apply the same sequence to any module:

1. Frame the shift (Block 0–1)
2. Define the operating model (Block 2)
3. Give the diagnostic (Block 3)
4. Show consequences and failure modes (Blocks 4–5)
5. Provide shared vocabulary (Block 6)
6. Deepen the framework once vocabulary has landed (Block 7) — optional
7. Bridge to practice (Block 8 / final block)
8. Practice (Katas)

### 7.3 The team is the unit

The reference module repeatedly de-centers the individual: "A team where one person is at L3 and four people are at L1 is an L1 team." New modules should preserve this stance. Individual heroics are interesting; team capability is the deliverable.

### 7.4 Show the failure mode, then the fix

Every concept in the reference module is introduced via the failure it counters. AI-Native is introduced via AI-Assisted's limits. Artifacts are introduced via the failure of chats. The Champion role is introduced via the AP-3 anti-pattern. Always show the failure first, then the fix.

### 7.5 Concrete > abstract, always

When in doubt, name the role, name the tool, name the artifact. The reference module's "A BA uses Claude to generate user stories…" is the rhythm. Abstract claims that cannot be illustrated should probably be cut.

---

## 8. Quick checklist for a new module

Before submitting a module for review, verify:

### Structure

- [ ] Cover sheet file (`theory-wide-section-X.Y-<slug>.md`) under 20 lines, with audience and "how to use this course"
- [ ] `learning-outcomes.md` with W-codes, WK-codes, and assessment questions tagged to outcomes
- [ ] Block 0 exists, opens with the year/shift framing, ends with 3 reader-setup questions
- [ ] 5–9 theory blocks, each with `⏱ X minutes | Learning Outcome: **W<n>**`
- [ ] Final block is wrap-up + bridge, ≤5 minutes
- [ ] 2–3 Katas, each with metadata table, Output Template, Review Criteria with explicit pass threshold, Anti-Pattern Connection, Bridge
- [ ] Materials file with internal/external split and summary table

### Tone

- [ ] Second person throughout the running prose of theory and kata sections
- [ ] No first-person plural company voice in body prose (`we at EPAM…`, `our approach…`); company voice confined to allowed zones per §1.6
- [ ] No hedging without named qualifiers
- [ ] No vendor-marketing vocabulary
- [ ] Concrete role/tool/artifact in every example
- [ ] Every block ends with 🔍 Check your thinking (exactly 3 questions, all reader-applied)

### Institutional anchoring (EPAM)

- [ ] Cover sheet contains a short program-team preface (§1.6, zone 1)
- [ ] Every theory block contains at least one EPAM anchor (§6.4): a 🎓/📎/🏛 callout, a ⚠️ policy reference, or a named EPAM tool/platform/framework in the prose
- [ ] Every kata contains at least one EPAM anchor — typically a 🎓 EPAM Learn pointer or a named EPAM platform in the `Context` section
- [ ] At most one 🏛 EPAM perspective callout per block

### Form

- [ ] All tables have a leading `#` column where rows need stable handles
- [ ] L1/L2/L3 progressions use the canonical column structure
- [ ] Emoji are used semantically (per legend in §3.4)
- [ ] Diagrams have alt text and italicized source captions
- [ ] All filenames are lowercase kebab-case with numeric prefixes
- [ ] All Output Templates have a Revision History table with v1.0 and v1.1 rows

### Sizing

- [ ] Total module budget ~200–280 minutes (the reference is at ~270 after adding a LEAP pre-read inside Block 3)
- [ ] Theory : Kata share comparable (pre-reads inside Theory blocks can inflate the Theory share — keep the interactive Theory ≤ Kata)
- [ ] Diagnostic block is the longest in the module (20–60 minutes including any pre-read)
- [ ] No block exceeds 3,000 words
- [ ] Block 0 is short and pointed (<700 words)

### Pedagogy

- [ ] Every Kata produces a committed artifact with a fixed filename
- [ ] Every Kata names the anti-pattern it counters
- [ ] Every Kata has a Bridge to the next artifact in the curriculum
- [ ] Cross-references between blocks and katas are explicit ("you will return to this in Kata 3")
- [ ] Primary sources cited, not secondary explainers

---

## 9. What to keep when adapting for a new topic

When a new module covers a topic the reference module does not — say, "AI in Quality Engineering" or "Context Engineering for BAs" — almost every section of *content* will differ. Almost every aspect of *form* should stay the same.

Keep, without negotiation:

- The block + kata structure
- The artifact-driven kata design
- The L1/L2/L3 maturity framing where progression is involved
- The anti-pattern format
- The "Check your thinking" closer
- The materials file structure
- Emoji semantics
- Tone (second-person, declarative, slightly provocative)
- Time-stamped, time-budgeted reading

Negotiate, with care:

- Number of blocks (5–9 is the range; do not exceed 9)
- Number of katas (2–4 is the range; 3 is the default)
- Whether the module introduces new vocabulary (Block 6 of the reference module is genre-typical, but a follow-on module may not need a vocabulary block if it inherits one)
- Length of the diagnostic block (scale with the complexity of the framework)

Do not negotiate:

- The artifact-as-deliverable principle
- The committed-to-shared-location rule
- The peer review step in at least one kata per module
- The Anti-Pattern Connection in every kata

---

## 10. One-page summary

If you remember nothing else from this document:

> **A module is a sequence of time-stamped theory blocks ending in 2–3 artifact-producing katas. Every block opens with a confronting framing, defines or compares something, grounds it in a role-specific example, and ends with three reader-applied questions. Every kata produces a committed markdown artifact with a fixed filename, a review checklist with an explicit pass threshold, and a named anti-pattern it counters. The voice is second-person, declarative, and unhedged. The reader is a busy practitioner. The artifact is the proof the module happened.**

Everything else in this guide is calibration around that paragraph.
