---
type: kata-series
series_id: 3.D
module_id: 300
title: Deep kata series — design the AI trust / HITL surface and an AI risk register
created: 2026-05-27
last_reviewed: 2026-06-17
status: review
persona: role-specialist
reference_case: A
superpower_moment: "I designed how an AI feature earns trust when it's unsure — confidence, sources, refusal, a human-in-the-loop checkpoint, and an honest error state for every way it fails — and I logged who owns each risk."
end_to_end_artefact_folder: artefacts/300-deep/
tool_surface: [1, 6, 7]
mechanic_surface: [markdown, prototype, diagram, spreadsheet]
input_surface: [text, image, table]
output_surface: [markdown, image, spreadsheet, diagram]
katas: [3.D.1, 3.D.2, 3.D.3, 3.D.4, 3.D.5, 3.D.6]
---

### 3.2 — Deep kata series (role specialists only)

> *Specialist outcome:* a clickable prototype + risk register for the AI feature, with **trust, transparency, and human-in-the-loop designed into the surface** — mental-model audit → trust artifacts → HITL flow → error states → stitched prototype → AI risk register, plus a production SPEC.md slice for one trust component.
>
> *Goal:* design the trust / transparency / human-in-the-loop surface of an AI feature and produce a 1-page AI risk register — a clickable trust/HITL prototype plus a production SPEC.md slice, all on one Meridian feature.
>
> *Persona:* role-specialist — UX / Visual / Service / Content designers on AI-native delivery teams.
>
> *Superpower moment:* "I designed how an AI feature earns trust when it's unsure — confidence, sources, refusal, a human-in-the-loop checkpoint, and an honest error state for every way it fails — and I logged who owns each risk."
>
> *Reference case:* Case A — Meridian (the cross-channel availability / click-&-collect assistant). Hold it constant across all six katas.
>
> *Artefact folder (curriculum repo):* `./modules/300-design/artefacts/300-deep/`. This is **your working folder** — each kata's **Goal** names a file (starting `00-mental-model.md`) that *you create here as you go*; nothing is pre-supplied to download. The `_fallbacks/` subfolder holds a short worked sample of each kata's output — read one *after* you've drafted your own to check it against "good," or drop it in as a ready-made input if you join the series mid-way.
>
> *Audience: designers (UX / Visual / Service / Content).* This is the Skill 6 (AI Trust UX) spine now in scope at the L3 designer floor (see [1.2 Deep Theory](300-deep-theory.md)). Each kata is hard-capped at ~30 minutes. Two katas (K 3.D.3 HITL, K 3.D.4 error states) **emit testable AI-AC clauses** so the trust surface connects to the Quality module's tests; K 3.D.5 produces a production SPEC.md slice.
>
> *Subject.* Continue on the same feature as the Wide series — the **Meridian availability / click-&-collect assistant** — or your own AI feature. The Wide artefacts (`04-ai-ac.md`, `05-mockup.html`) are useful input but not required; each kata names a fallback.

##### Kata K 3.D.1 — Audit the user's mental model

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** naming five concrete gaps between what the user *assumes* the AI can do and what it *actually* does.

**Tools, cost, and access.**
- Primary tool: any text editor + the AI feature under design. Free.
- Optional: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — to surface assumptions you've gone blind to.

**Challenge.** Trust fails at the gap between assumed and actual capability. For the availability assistant the dangerous gap is "it said *in stock* so I assumed it was held for me." Naming these gaps in the user's own words is what tells you which trust artifact to build first.

**Input.** The feature + its JTBD/AI-AC from the Wide series. **Fallback:** the availability assistant brief in [K 3.W.1](300-wide-katas.md).

**Goal.** `00-mental-model.md` — five gaps, each written as a sentence the user would actually say that reveals the false assumption, ranked by user-disappointment impact.

**Superpower moment.** You can name, in the user's own words, exactly where they'll wrongly trust the AI — before it burns them.

**Steps.**
1. List what the user *thinks* the AI can do (from positioning, prior apps, the word "AI").
2. List what the AI *actually* does (stale-by-15–30-min estimate, no hold, no real-time shelf scan).
3. Name 5 gaps — each as a sentence the user would say.
4. Rank by user-disappointment impact; mark the top 2 the trust surface must close.

> **L2 method of work:** Team keeps a shared mental-model audit template (gap-as-user-sentence format, ranked by disappointment impact) in the prompt library. All AI feature audits use the same structure; findings are logged to the shared research repo and linked from the trust surface spec.
>
> **L3 method of work:** A mental-model audit agent reads the feature spec and AC, generates five candidate gaps as user sentences, and opens a PR. Your job: validate each sentence sounds like a real user, reorder by disappointment impact, tag with the trust pattern that closes it. The audit becomes the input to the trust-artifact design agent.

**Tips:**
- "Users will be confused" — not a gap; write the sentence the user would say.
- Listing capabilities, not assumptions — the gap is the *delta*, not the feature list.
- Ranking by frequency instead of disappointment — a rare confident-false-promise outranks a common minor confusion.

**Outcome.** A ranked gap list that drives the trust artifacts in K 3.D.2.

##### Kata K 3.D.2 — Design trust artifacts

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** sketching three *strategy*-distinct variations each of confidence indicators / sources / refusal states.

**Tools, cost, and access.**
- Primary tool: EPAM-approved **Figma AI (Make)** / Figma (free); v0 or Excalidraw work for sketch-fidelity.

**Challenge.** The trap is three variations that differ only in colour. A confidence cue that's always-on is a different *strategy* from one that appears only when confidence is low — and they teach the user different things. Strategy variation is what makes the choice a design decision, not a styling one.

**Input.** The ranked gaps from K 3.D.1.
```yaml
kata_id: 3.D.2
consumes_from: 3.D.1
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.1.sample.md
```
**Fallback:** close the top gap "assumed it was held for me" — design confidence + refusal for it.

**Goal.** `01-trust-artifacts.fig` (or equivalent) — for each of confidence, source/citation, and refusal, three variations that differ in **strategy** (placement, prominence, copy approach), each annotated with when it's best.

**Superpower moment.** You can show three genuinely different ways to earn a user's trust, not three shades of the same one.

**Steps.**
1. Pick the pattern (start with the one closing the top gap from K 3.D.1).
2. Sketch 3 variations differing in placement, prominence, and copy strategy.
3. Annotate when each variation is best (e.g., always-on confidence for high-stakes; on-tap for low-clutter).
4. Repeat for the second pattern; note your default pick + why.

> **L2 method of work:** Team maintains shared trust-artifact Promptframes (one per pattern: confidence indicator, source/citation, refusal state) in the prompt library. All three variations must differ in strategy (placement / prominence / copy approach) — the template enforces this as a generation constraint. Variations that differ only in colour are flagged in the team's PR checklist.
>
> **L3 method of work:** A trust-artifact generation agent reads the ranked gap list and generates three strategy-distinct variations per pattern as a Figma-ready spec. CI validates that the three variations have distinct strategy annotations (not only colour changes). Your job: review the strategies, pick the best fit per gap, annotate with the rationale.

**Tips:**
- Three variations that differ only in styling — vary the strategy.
- Confidence shown as a number the user can't interpret (0.62) instead of a calibrated phrase ("Likely").
- A "source" with no recency — stale provenance is worse than none.

**Outcome.** A trust-artifact set ready to stitch into the prototype (K 3.D.5).

##### Kata K 3.D.3 — Map the human-in-the-loop flow

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** classifying when the system asks for confirmation vs. acts, what's reversible, and what's logged — and emitting AI-AC from it.

**Tools, cost, and access.**
- Primary tool: EPAM-approved **Figma AI (Make)** / Figma (free) + Markdown for the diagram + classification table.

**Challenge.** Classifying *everything* as confirm-then-act defeats the AI — it's back to manual with extra clicks. The craft is reserving confirmation for costly or irreversible actions (placing a hold that commits store stock) and compensating agent-led actions (showing an estimate) with logging.

**Input.** The feature's action list + AI-AC from the Wide series.
```yaml
kata_id: 3.D.3
consumes_from: 3.D.2
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.2.sample.md
```
**Fallback:** actions — estimate availability, place a hold, override a "no stock" signal, notify on restock.

**Goal.** `02-hitl-flow.md` + a diagram — every AI action classified **agent-led / confirm-then-act / human-only**, with reversibility + logging per action, and a confirmation surface designed for each confirm-then-act case. **Plus: one AI-AC clause emitted per HITL checkpoint.**

**Superpower moment.** You can say which AI actions need a human's hand on the wheel and which don't — and why.

**Steps.**
1. List the AI actions.
2. Classify each: agent-led / confirm-then-act / human-only.
3. For each confirm-then-act, design the confirmation surface; name reversibility + what's logged.
4. **Emit one AI-AC clause per checkpoint** in the testable `WHEN…THEN…` form (the Quality module tests these).

> **L2 method of work:** Team maintains a shared HITL classification template (agent-led / confirm-then-act / human-only with reversibility + logging fields) in the repo. Every AI action in a new feature is classified before the design begins — not retrofitted after prototyping. The HITL table is committed alongside the AC set.
>
> **L3 method of work:** A HITL classification agent reads the feature's action list and AI-AC, classifies each action, and opens a PR with the classification table plus one emitted AI-AC per checkpoint. CI validates that at least one action is classified agent-led (not everything confirm-then-act) and that every confirm-then-act has an emitted AC clause. Your job: review the reasoning, adjust classifications where the cost/reversibility calculus is wrong.

**Tips:**
- Everything "confirm-then-act" — at least one action must be agent-led with logging compensating for the missing confirmation.
- Reversibility left implicit — name it per action.
- A confirmation surface with no information to decide on — confirmation without context is only friction.

**Outcome.** A HITL flow + emitted AI-AC. Feeds the prototype.

##### Kata K 3.D.4 — Design the error states

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** designing states for model-wrong / model-slow / model-refusing / model-gibberish, each with a next-step affordance — and emitting AI-AC from them.

**Tools, cost, and access.**
- Primary tool: EPAM-approved **Figma AI (Make)** / Figma (free), or Excalidraw.

**Challenge.** "Something went wrong" is a dead end. For the availability assistant, each failure mode needs its own honest copy and a path: model-wrong (it said available, it wasn't), model-slow (sync lag), model-refusing (can't confirm), model-gibberish (bad data). Naming the issue *and* offering the path is the difference between a recoverable moment and a churned customer.

**Input.** The HITL flow (K 3.D.3) + AI-AC (Wide).
```yaml
kata_id: 3.D.4
consumes_from: 3.D.3
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.3.sample.md
```
**Fallback:** the four modes above on the availability assistant.

**Goal.** `03-error-states.fig` — the four failure-mode states, each with copy that names the issue (no jargon) and offers a path, a next-step affordance, and a trigger annotation. **Plus: one AI-AC clause emitted per error state.**

**Superpower moment.** You can turn every way the AI fails into a screen that gives the user a way forward, not a dead end.

**Steps.**
1. Sketch each of the 4 error states.
2. Write copy for each — name the issue, offer a path ("We can't confirm stock here right now — call the store, or reserve where we can confirm").
3. Place a next-step affordance on each.
4. Annotate the trigger; **emit one AI-AC clause per state** in the testable `WHEN…THEN…` form (the Quality module tests these).

> **L2 method of work:** Team maintains shared error-state copy templates (one per failure mode: model-wrong / model-slow / model-refusing / model-gibberish) in the prompt library. Each template enforces the "name the issue + offer a path" pattern — "something went wrong" copy fails the team's PR checklist. All four error states are designed in every AI feature, not only the most likely one.
>
> **L3 method of work:** An error-state generation agent reads the feature spec and HITL classification, generates copy + layout for all four failure modes, and opens a PR. Each generated state includes a trigger annotation and an emitted AI-AC clause. CI validates that no error state copy contains "something went wrong" or "try again later" without a next-step affordance. Your job: review the copy for plain language and appropriate path, approve.

**Tips:**
- "Something went wrong" copy — name the issue and the action.
- A dead-end error with no affordance — every failure state needs a path forward.
- Designing only the slow state — model-wrong is the one that churns customers.

**Outcome.** Four designed error states + emitted AI-AC. Feeds the prototype.

##### Kata K 3.D.5 — Build the trust prototype

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** stitching trust artifacts + HITL flow + error states into one clickable prototype, and writing a production SPEC.md slice for one trust component.

**Tools, cost, and access.**
- Primary tool: EPAM-approved **Figma (Make)** prototype mode / **CodeMie Claude**; industry alternatives v0 or Lovable. Free tiers fine.

**Challenge.** A prototype that omits the error states is half the value — it demos the dream, not the product. Stitching the trust surface into one click-path is what lets a stakeholder *feel* the difference between a confident-false-promise UX and a calibrated one. The SPEC slice is the production depth the Wide handoff deliberately left to you.

**Input.** K 3.D.2 trust artifacts + K 3.D.3 HITL flow + K 3.D.4 error states.
```yaml
kata_id: 3.D.5
consumes_from: 3.D.2, 3.D.3, 3.D.4
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.4.sample.md
```
**Fallback:** the answer keys / fallbacks from those katas.

**Goal.** `04-prototype.fig` (or URL) — a clickable flow with the happy path + the chosen trust artifact (K 3.D.2) + one HITL checkpoint (K 3.D.3) + two error states (K 3.D.4), plus `04-spec-slice.md` — a production-grade SPEC.md slice for one trust component (all states + tokens + props + the emitted AI-AC).

**Superpower moment.** You can let a stakeholder click through and feel the difference between a confident-wrong UX and a calibrated one.

**Steps.**
1. Lay out the happy path (product page → reserve → pickup).
2. Wire in the chosen trust artifact (confidence + source).
3. Wire in one HITL checkpoint and two error states.
4. Test the click path; then write `04-spec-slice.md` for one trust component (states · tokens · props · linked AI-AC, negative AC carried verbatim).

> **L2 method of work:** Team maintains a shared production SPEC.md slice template (all required fields: states / tokens / props / linked AC / negative AC verbatim) in the repo. Every trust component has a SPEC slice committed alongside its Figma frame — not left as an annotation in the file. The Definition-of-Handoff-Done checklist includes a SPEC slice review gate.
>
> **L3 method of work:** A SPEC generation agent reads the trust artifact and HITL flow, generates the production SPEC.md slice for each trust component, and opens a PR. CI validates that the negative AC is carried verbatim and that all states referenced in the prototype have a corresponding SPEC entry. Your job: review the component prop coverage and token references, approve.

**Tips:**
- Prototype omits error states — every interactive AI demo must show at least one failure mode.
- The SPEC slice drops the negative AC — carry it verbatim.
- Polishing the happy path while the trust states stay sketchy — invert it.

**Outcome.** The AI Trust/HITL prototype + a production SPEC slice (carry-forward §4.3).

##### Kata K 3.D.6 — Produce the AI risk register

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** designers
**Micro-skill:** producing a 1-page AI risk register (ethical / usability / accessibility) with mitigations and a single owner per risk.

**Tools, cost, and access.**
- Primary tool: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — or Claude / ChatGPT — + Sheets or Markdown. Free.

**Challenge.** A risk owned by "the team" is owned by no one. The availability assistant carries real risks — a confident false promise (ethical/commercial), a confusing confidence cue (usability), a screen-reader-hostile state (accessibility). The register turns these from hand-waving into tracked, owned, mitigated items.

**Input.** The mental-model gaps (K 3.D.1), trust/HITL/error work (K 3.D.2–4).
```yaml
kata_id: 3.D.6
consumes_from: 3.D.1, 3.D.2, 3.D.3, 3.D.4
dependency_fallback: artefacts/300-deep/_fallbacks/3.D.4.sample.md
```
**Fallback:** the availability assistant + its AI-AC.

**Goal.** `05-risk-register.xlsx` — risks across ethical / usability / accessibility, each scored likelihood × impact (1–5), with a mitigation and a **single owner role**, and the top 3 flagged to escalate to product / legal.

**Superpower moment.** You can hand the team a one-page list of what could go wrong, who owns each fix, and which three to escalate.

**Steps.**
1. List risks across the 3 categories.
2. Score likelihood × impact (1–5 each).
3. Write a mitigation + a single owner *role* per risk (not "the team").
4. Flag the top 3 to escalate to product / legal.

> **L2 method of work:** Team maintains a shared AI risk register template (three categories: ethical / usability / accessibility; scoring matrix; single-owner field enforced). Every new AI feature produces a completed risk register before the design is handed off. The top-3 escalation column is reviewed by the delivery lead in the sprint review.
>
> **L3 method of work:** A risk register agent reads the mental-model audit, trust surface spec, and AC set, generates the risk register with initial likelihood × impact scores and suggested owners, and opens a PR. CI validates that every row has a single named owner role (not "the team") and that the top-3 flag is set for risks scoring ≥ 15. Your job: validate the scores, assign real owner names, approve escalation flags.

**Tips:**
- Every risk owned by "the team" — force a single owner role per risk.
- Only usability risks — the confident-false-promise is an ethical/commercial risk, not a UI one.
- No accessibility row — the confidence cue and error states must work for screen-reader and low-vision users.

**Outcome.** The AI Risk Register (carry-forward §4.3) — prospective input to the Security and Delivery & Project Management modules.

---

> **Series total: ~180 min** across six 30-min katas. You leave with a **clickable trust/HITL prototype**, a **production SPEC.md slice**, emitted **AI-AC** for the HITL and error surfaces, and a **1-page AI risk register** — the specialist depth behind the Wide handoff (§4.3).
