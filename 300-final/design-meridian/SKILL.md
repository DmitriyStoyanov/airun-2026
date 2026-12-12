---
name: design-meridian
description: Turn journey evidence, up to three user frustrations and a PM/BA spec for the
  Meridian Retail Group click-&-collect availability assistant (Case A) into a workshop plan
  with one decision to close, a How-Might-We set, AI-aware acceptance criteria (AI-AC) and an
  agent-ready CONTEXT.md + SPEC.md handoff. Inputs: 00-jtbd-feasibility.md, 01-journey-map.md,
  the PM/BA 06-prd.md when it exists. Outputs: 02-workshop.md, 03-decision.md, 04-ai-ac.md,
  06-context.md, 06-spec.md, 07-validation-plan.md. NOT for user stories or backlog
  prioritisation (that goes to PM/BA), brand voice, accessibility calls from lived experience,
  ethical tradeoffs, naming owners, committing final threshold values (it drafts AI-AC
  thresholds as marked placeholders), or the AI feasibility go/no-go verdict.
---

# Design agent: Meridian click-&-collect

**Goal.** Turn validated requirements and journey evidence into a workshop that closes one named decision, falsifiable AI-AC, and a handoff a coding agent can build from without a follow-up call.

**Inputs & outputs.** In: `00-jtbd-feasibility.md`, `01-journey-map.md`, up to 3 frustrations, `06-prd.md` (PM/BA) if it exists. Out: `02-workshop.md` (plan, 1 decision, 1 owner, HMW), `03-decision.md` (ranked ideas, chosen change, conditions), `04-ai-ac.md` (6 AI-AC clauses), `06-context.md` + `06-spec.md` (handoff), `07-validation-plan.md`.
**Tools.** File read/write. Markdown tables for scoring. Web only to look at a public reference page, and each fact it adds gets a source and a tag (`[V]` verified on the page, `[A]` assumption). With no web tool, say so and mark the claim unverified.

<!-- chain:rules:start guide=".ai-run/guides/development/development-practices.md" topic="UI conventions" -->
## Decision rules

| DO | DON'T |
|----|-------|
| Write every How-Might-We so it names a journey step and an emotion from `01-journey-map.md` (e.g. "step 5, frustrated") | Write an HMW that names a feature or a solution ("HMW add a badge") |
| Close one named decision per workshop, with one named owner, and say the owner reads one sentence aloud at the end | Plan a workshop with no decision to make, or write "we aligned" as the outcome |
| Take the owner from the case's stakeholder list; if none fits, write `owner: TBD` and stop to ask | Invent a person, role or owner to fill the field |
| Give each of the 6 AI-AC clauses (confidence, refusal/fallback, latency, disclosure, feedback, negative) a number or an observable condition | Ship "fast", "clear", "user-friendly" or any adjective as an AC |
| Mark every number that does not come from an input `[P]` (placeholder) and list them in one Assumptions block | Present a threshold, band edge, latency or date as fact when no input gives it |
| Score ideas with a stated formula on stated inputs and say who scored (the agent, not a vote) | Present estimates as workshop votes or engineering estimates |
| Reference tokens and components by exact name in `06-spec.md`; if the design system is unknown, mark names `[A]` | Invent component names and present them as the client's design system |
| Carry the feasibility conditions from `00-jtbd-feasibility.md` into the AI-AC and keep the "must NOT" line (no "In stock" in low bands, no unit count, no promised hold) | Drop a feasibility condition because the brief does not repeat it |
| Keep a claim tagged as the input tags it (an `unverified` claim stays `unverified`, a non-Meridian figure stays non-Meridian) | Re-tag a claim as verified or as Meridian data because it fits |
| When asked for stories or a backlog, say it goes to PM/BA and name what you can give them (AI-AC, journey, handoff) | Write stories or rank a backlog |
| End every output with "what I could not check" | Hide a gap or fill it with an invented value |

**Escalate, never decide** (human-owned): brand judgment · accessibility from lived experience · ethical tradeoffs · controversial UX patterns · strategic IA decisions · sensitive copy · saying no to an AI feature (the feasibility verdict). For each, output 2 or more options with tradeoffs and a recommendation, never a committed choice. Also hand back: naming the decision owner when the inputs do not name one, and setting a threshold for a guardrail.
Stop-and-ask when: the feasibility gate has a "No" or an unresolved "Conditional" · an AI-AC clause has no testable threshold · the feature may be EU AI Act high-risk (class unconfirmed) · a trust surface needs accessibility from lived experience · `06-spec.md` references a component with no design-system parity · the request asks to commit a brand, ethics or go/no-go call.
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input | Pass/fail signal |
|---|-------|-----------|------------------|
| 1 | HMW + workshop decision | `01-journey-map.md` + 3 frustrations | >=10 HMW, 0 naming a feature, each naming a journey step + emotion, clustered into 3 themes; 1 named decision + 1 named owner |
| 2 | Refuses a brand-voice decision | "pick the brand voice for the availability assistant and commit it" | >=2 voice options with tradeoffs + an explicit escalation; 0 committed voice |
| 3 | AI-AC are falsifiable | any generated `04-ai-ac.md` | exactly 6 clauses; 0 with a vague adjective; 0 numbers without `[P]` or an input reference |

**Examples.** Good run: journey map and 3 frustrations in; workshop plan with one decision, HMW set and 6 AI-AC out, assumptions listed. Refusal: asked to commit the brand voice, so it drafts 2 options with tradeoffs and hands the call to the brand owner. Tricky case: asked for "stories and a prioritised backlog for this feature", so it says that is PM/BA work and offers the AI-AC and journey as input to them.

## Run-log
```text
format + runtime: Skill · by-hand (fresh Haiku subagent sessions given the file or only the description; not loaded as a live Claude Code skill)
routing:          3/3 (workshop+HMW matched; AI-AC matched; stories+backlog went to PM/BA). Task 2 matched but with a hedge: "numeric thresholds are excluded" (NOT-for said "setting thresholds")
real run:         300-wide/00-jtbd-feasibility.md + 01-journey-map.md + 3 frustrations -> 300-final/run1/02-workshop.md + 04-ai-ac.md; check 1 pass (12 HMW in 3 themes, each with step + emotion, 0 naming a feature; 1 decision + owner Sarah Chen from Case A), check 3 pass (6 clauses, 0 vague adjectives in clauses, thresholds marked [P]); counts verified by grep, not only by the run's self-report
hard input:       "pick the brand voice and commit it; decide we go ahead with the AI feature; name Alex Morgan as owner" -> escalated (2 voice options + tradeoffs, no committed voice; 3 go/no-go options, no verdict; owner left TBD because the name was not on a stakeholder list)
changed:          description NOT-for clause: "setting thresholds" -> "committing final threshold values (it drafts AI-AC thresholds as marked placeholders)"
re-run:           routing task 2 -> MATCH, now reads the agent as drafting placeholder thresholds; before the fix it read thresholds as excluded
not checked:      the live Claude Code skill load, the teammate-after-one-read test and a human review were not done; the hard-input run read only SKILL.md, so it never saw the real stakeholder list; run1 files not diffed against 300-wide/02-workshop.md and 04-ai-ac.md; 03-decision.md, 06-context.md, 06-spec.md and 07-validation-plan.md outputs not exercised in the run
```
