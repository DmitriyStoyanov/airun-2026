### 1.1 — Wide Theory (~45 min)

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI Run — GenAI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is useful optional pre-work. It gives practical GenAI katas for non-technical specialists, a short view of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code.

---

#### Why this matters for you

Your team will ship features that AI helped design.

You may need to:

- brief a designer;
- read a design handoff;
- estimate the build;
- stand in when a designer is absent.

On an AI-native team, the designer owns the experience surface:

- the user journey;
- the screens;
- the words on those screens;
- the machine-readable context an AI coding agent builds from.

The mental model for this module is one line:

> **The designer architects intent; the AI executes it.**

What ships depends on the context handed in. The tool is secondary.

That matters for your own work. You need to:

- hand a designer a brief they can act on;
- read the handoff pack well enough to estimate the build;
- spot AI-generated design that needs another review;
- cover a small design gap when a specialist is absent.

#### Goal

After this Wide Theory, you can recognize what a designer does at each delivery phase.

You can also see where AI accelerates the work in 2026, and which signals mean something is wrong.

Use this to:

- write better design requests;
- read handoffs fluently;
- estimate AI-augmented design effort;
- escalate when design judgment must stay with a specialist.

#### Time

~45 min reading.

#### Audience

All non-designers on an AI-native project team.

#### Prerequisites

Complete these first:

- Onboarding;
- AI-Native SDLC Fundamentals;
- Consulting & SME;
- Product Management & BA.

Bring the framed product and requirements artefacts from Product Management & BA. Design craft is optional for this Wide path.

---

#### Must cover

> **The designer architects intent; the AI executes it — so the quality of what ships is set by the context you hand in.**

The concepts below let a non-specialist cover a small design gap with AI.

First, you learn the user job and journey. Then you evaluate, prototype, validate, and package the handoff. Finally, you learn which calls require a real designer.

- **Jobs-To-Be-Done (JTBD)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) — the real job a user hires the product to do.
- **Journey map** — the user's steps, each tagged with an emotion, to find the worst moment.
- **Heuristic evaluation** — a structured UI check against Nielsen's 10 usability heuristics.
- **Lo-fi prototyping** — a rough clickable flow that proves the change.
- **Task-based validation** — testing by asking users to do tasks.
- **Tone of voice** — the rules for how the product speaks.
- **States** — empty, loading, error, and content-specific states beyond the happy path.
- **AI feasibility check** — two separate decisions: AI in the product and AI in the process.
- **Agent-ready handoff** — machine-readable context an AI coding agent can build from.
- **When to escalate** — design calls that stay human-owned.

The boundary in practice has three lanes.

| Lane | What AI or humans do | Examples |
|---|---|---|
| **AI Executes** | AI drafts or generates the artefact. A human audits it before it lands. | JTBD draft from the brief; journey-map first pass; heuristic-evaluation scorecard; How-Might-We questions; UI concepts from Figma Make or Lovable; handoff pack from the spec; synthetic-persona run. |
| **AI Recommends** | AI informs judgment. A human decides what survives. | Concept options; revision paths; usability, accessibility, and code-alignment findings; brand and compliance risk flags; validation results. |
| **Human Decides** | Humans own experience judgment. | Brand voice; visual language; accessibility from lived experience; ethical trade-offs; show/hide calls; feasibility go / no-go; whether AI belongs in the product; sensitive medical or financial copy; final design sign-off. |

Everything under **AI Executes** still passes a human gate.

Full autonomy without human review belongs only to AI that ships inside the product. That is recognize-and-escalate territory for this Wide path.

![Three-column AI-human decision boundary: AI executes drafts and generated artefacts with human audit, AI recommends options and risk signals without replacing judgment, and humans decide brand, accessibility, ethics, feasibility, sensitive copy, and final sign-off](diagrams/ai-human-decision-boundary.svg)

---

#### Key messages

- Design is evidence-first. A journey map is a hypothesis; a heuristic review or synthetic-persona pass surfaces UX debt before user research.
- A workshop must close a decision. “Align on the approach” leaves too much open.
- A prototype tests the idea, rather than the implementation. Three rough screens beat one polished screen.
- The designer is an architect of intent. The primary output is machine-readable context: screen spec, design tokens, constraints, and live design-system context.
- AI accelerates the making. Judgment remains human-owned.
- The handoff is live. It is a queryable surface the AI agent reads while building.
- AI design needs an explicit audit step. Unaudited output becomes silent UX debt.
- Output quality equals context quality. A vague brief produces plausible wrong output quickly.
- AI changes where time goes. Research synthesis, heuristic eval, and synthetic-persona runs pay off early. Agent-driven Day 2 design pays off after context, specs, rules, and hooks are in place. The payoff compounds with reuse.

---

#### Structure

Each block turns one design concept into a review question a non-designer can ask.

---

##### Block 1 — Jobs-To-Be-Done (JTBD)

The thread: a design starts with the job the user is trying to finish. A feature list without that job sends the team toward the wrong outcome.

Users hire a product for an outcome.

Use this job-story shape:

> When [condition/context], as a [type of user], I want [goal/action], so that [benefit/outcome].

A good JTBD names a real-world result. It avoids making the UI property the outcome.

| Weak input | Why it fails | Stronger review question |
|---|---|---|
| “I want a fast app.” | It names a solution property. | What real-world delay or missed outcome should improve? |
| “Add an AI assistant.” | It names a feature before the job. | Which user, in which moment, needs which outcome? |

![Jobs-To-Be-Done job-story anatomy: When names the condition or context, as a names the user type, I want names the goal or action, and so that names the real-world benefit; the outcome must name real-world value rather than a UI property](diagrams/jtbd-job-story.svg)

**The point:** A JTBD keeps the design anchored to a user outcome, rather than a feature request.

---

##### Block 2 — Journey map

The thread: the JTBD names the job. The journey map shows where that job breaks, and which moment deserves redesign first.

A journey map is a visual story of the user's steps through a service.

Classic rows:

- phases in time order;
- actions;
- touchpoints;
- thoughts and emotions;
- pain points and opportunities.

Write the pain-points row as **How-Might-We** questions. That makes the map hand off to ideation without translation.

The redesign target is usually the worst-emotion step. It may differ from the busiest step.

Tie each emotion to a specific trigger. A bare adjective gives the team too little to act on.

Worked example: a lunch-delivery order in the US.

This example uses a different case from the retail-availability feature used in the katas, so the technique gets practiced on fresh context.

| Row ↓ / Phase → | 1. Browse | 2. Order & Pay | 3. Wait & Track | 4. Handoff | 5. Aftermath |
|---|---|---|---|---|---|
| **Actions** | Sorts by price; picks a $13.50 bowl over a $16 one; ETA “18 min”. | Adds a drink; at checkout sees delivery + service + small-order fees + tip; pays. | Re-opens the app 6× in 25 min; watches the ETA + map. | Gets a “Delivered” push; goes to the door. | Eats at 1:05, break gone; weighs reordering. |
| **Touchpoints** | Home feed, price sort. | Cart, checkout, fee breakdown. | Tracking screen, live map, push. | “Delivered” push + photo, door. | Order history, rating prompt. |
| **Thoughts & emotions** | 🙂 “$13.50 and 18 min — cheaper and fast.” | 😠 “$13.50 became $25.70 once fees + tip stacked — and I only see it on the last screen.” | 😟→😠 “ETA slid 18→45 min and the map dot has stayed still for 8 min — stuck, or forgotten?” | 😮‍💨 “Finally here.” | 😔 “Overpaid by $12 and ate at 1:05 — probably won't reorder.” |
| **Pain points & opportunities (HMW)** | HMW make the true all-in price honest from the first screen? | **HMW show the full price, food + fees + tip, at browse time, instead of a number that nearly doubles at checkout?** | **HMW keep the user confident the order is progressing when the ETA slips — showing why, beyond only a bigger number?** | HMW make “Delivered” verifiable, with right door and complete order? | HMW make value + timing visible before ordering? |

The audit is a short checklist:

- every emotion ties to a specific trigger;
- the redesign target is one of the worst-emotion steps;
- each HMW leaves room for solutions;
- AI can draft the rows from a free-form story;
- the human checks that the emotion layer matches lived experience.

**The point:** A journey map turns a user story into a decision about where to redesign.

---

##### Block 3 — Heuristic evaluation

The thread: before the team spends on user research, run a cheap structured check. It catches obvious UX debt and prepares better research questions.

A heuristic evaluation checks a UI against **Nielsen's 10 usability heuristics** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nielsens-10-heuristics`).

The ten checks are:

1. system-status visibility;
2. match to the real world;
3. user control and freedom;
4. consistency and standards;
5. error prevention;
6. recognition over recall;
7. flexibility and efficiency;
8. minimalist design;
9. error recovery;
10. help and documentation.

A vision-capable AI can run a first pass on screenshots in minutes.

Use a hard evidence rule:

> Name the heuristic and quote the screen element.

Discard findings that miss either part. AI can produce plausible false positives.

**The point:** Heuristic review is a filter before deeper validation, rather than a substitute for user evidence.

---

##### Block 4 — Lo-fi prototyping

The thread: after the map names the broken moment, the prototype tests one change. It should prove the idea before visual polish.

A lo-fi prototype is a rough, clickable version of one redesigned flow.

In this module, any of these can work:

- v0;
- Lovable;
- Claude Artifacts;
- pen and paper.

A good prompt asks for a three-screen flow from a one-paragraph brief.

Add this constraint:

> rough, unbranded

Vibe-coding tools polish by default. Polish shifts attention from whether it works to how it looks.

**The point:** A prototype tests the decision. Keep it rough enough that people critique the flow.

---

##### Block 5 — Task-based validation

The thread: prototypes need behaviour evidence. Ask users to do the task, because opinions reveal politeness more often than usability.

Use task prompts such as:

> Show me how you'd check whether this item is in stock near you.

Avoid opinion prompts such as:

> Do you like it?

Rule of thumb:

> Use 5 task questions per test. Phrase each as “show me how you'd…”

A good test records what the user tries, where they pause, and what they misunderstand.

**The point:** Task-based validation shows whether the design works under use. Opinion prompts mostly show politeness.

---

##### Block 6 — Tone of voice: the words

The thread: half of an experience is the words. Labels, buttons, empty states, and error copy guide the user through the flow.

A **tone of voice** is a short, reusable description of how the product speaks.

Example:

> calm, plain, always names the next step

AI can draft copy quickly in a voice you set. The human checks the rules.

Good tone rules are concrete:

- use sentence case;
- use plain language;
- name the next action;
- avoid alarming copy;
- avoid over-promising.

“Make it friendly” is too vague. Name the rules the writer or model can apply.

**The point:** Tone of voice is a spec for product words. It works as a rule set.

---

##### Block 7 — States: a screen is more than the happy path

The thread: a screen ships as a set of states. AI generates the success state first, so the reviewer must ask for the rest.

Every screen has several states:

- empty;
- loading;
- error or failure;
- content-specific edge cases;
- success.

Examples:

| Screen | Required states |
|---|---|
| Transactions list | empty / loading / error / populated |
| Charge screen | unknown / pending review / resolved / normal |

A screen with only the success state is a demo. The handoff `SPEC.md` must list every state.

“Looks done” often means only the success state exists.

![Screen state model showing that the happy path is only one state: empty, loading, error or failure, and content-specific edge cases must also be designed, and the handoff SPEC must list every state before build](diagrams/screen-states-model.svg)

**The point:** State coverage is part of readiness. Missing states become build and QA rework.

---

##### Block 8 — AI feasibility check

The thread: decide AI eligibility before the team designs the feature. Split the delivery-process question from the user-facing product question.

At project start, decide two separate things.

| Branch | Question | Checks |
|---|---|---|
| **AI in the product** | Should AI appear in this user-facing feature? | data readiness; regulatory constraints; worst case if the model is wrong. |
| **AI in the process** | May the team use AI tools while doing the work? | approved tools; sensitive-data handling; contractual permission. |

Each branch needs its own verdict:

> Yes / Conditional / No

Treating “the client wants AI” as the answer is a failure mode. It bypasses the constraints that decide whether the feature can survive launch.

![AI feasibility gate with two separate branches: AI in the process checks delivery permission, sensitive data handling, and approved tools; AI in the product checks data readiness, regulatory frame, and worst-case harm; each branch receives a Yes / Conditional / No verdict](diagrams/feasibility-gate.svg)

**The point:** AI in the product and AI in the process are separate decisions with separate constraints.

---

##### Block 9 — Agent-ready handoff

The thread: at L3, the handoff is machine-readable. A coding agent needs context, states, components, tokens, and acceptance criteria, rather than a visual reference alone.

At L3, or AI-native delivery, the workflow itself is built around agents.

The design handoff has two core files.

| File | What it captures |
|---|---|
| **`CONTEXT.md`** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contextmd`) | Feature in one sentence, audience, technical environment, hard constraints, and out-of-scope. |
| **`SPEC.md`** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#specmd`) | Components, states, design tokens, and acceptance criteria. |

An approved coding agent such as CodeMie, Cursor, or Claude Code should read both files without follow-up questions.

Your part is to supply the inputs:

- business goal;
- regulatory constraints;
- brand boundaries;
- data availability.

Then read the outputs well enough to estimate the build.

![Agent-ready handoff anatomy showing CONTEXT.md with feature, audience, environment, hard constraints, and out-of-scope, plus SPEC.md with exact components, states, design tokens, acceptance criteria, and negative AC; Figma is reference, not the deliverable](diagrams/handoff-pack-anatomy.svg)

**The point:** Figma is reference. `CONTEXT.md` and `SPEC.md` are the build contract.

---

##### Block 10 — When to escalate to a designer

The thread: AI and non-specialist coverage can handle thin design work. Escalate when the call needs brand, access, ethics, strategy, or production handoff judgment.

Pull in a designer before shipping when the work touches:

- brand judgment;
- accessibility from lived experience;
- ethical trade-offs;
- controversial UX patterns;
- strategic information architecture;
- sensitive copy;
- refusing an AI feature;
- visual language;
- design-system governance;
- production SPEC.md file.

**The point:** Escalation protects the product from polished design that lacks design judgment.

---

##### Classic concept → how we do it with AI

The thread: old design craft still matters. AI changes which parts are drafted, accelerated, or kept human-owned.

This crosswalk separates three cases:

- classic design concepts that become an AI move;
- classic craft that gets an AI-assisted first pass;
- decisions that stay human-owned.

![Classic-to-AI crosswalk showing which design concepts become AI moves, which get an AI-assisted first pass, and which remain human-owned craft across JTBD, journey maps, heuristic evaluation, lo-fi prototyping, validation, feasibility, and handoff](diagrams/classic-to-ai-crosswalk.svg)

---

##### What the designer does per phase — and where AI accelerates it

The thread: the phase map connects the ten blocks above to the delivery lifecycle. Wide learners need to spot the work and read its outputs.

Four boundaries matter before the phase tables.

| Boundary | What it means |
|---|---|
| **L3 here means AI accelerates the design process.** | It speeds design work. AI may still stay outside the user-facing product. |
| **AI moves augment craft.** | Research, interaction, visual, content, service design, accessibility, and design systems remain the foundation. |
| **The eight phases have two bands.** | Frame → Prioritise & Plan defines strategic direction. Design → Operate & Optimise delivers at speed and scale. |
| **Phases 1–6 are taught at L3.** | Phases 7–8 are recognition-only. You should spot the work, rather than perform it. |

Maturity shift:

- **L1** = before bootcamp.
- **L2** = AI drafts and the human polishes.
- **L3** = AI proposes and the human approves. An agent opens the artefact as a pull request with automated checks; the designer reviews the reasoning and merges.

The Wide kata series walks the discovery→handoff arc on one Meridian feature: the cross-channel availability / click-&-collect assistant.

| Kata | Arc step |
|---|---|
| **K 3.W.1** | frame the job and gate the AI |
| **K 3.W.2** | walk and map the journey with evidence |
| **K 3.W.3** | prepare and run a generative workshop |
| **K 3.W.4** | synthesize and decide the change |
| **K 3.W.5** | write AI-aware acceptance criteria |
| **K 3.W.6** | build the lo-fi prototype |
| **K 3.W.7** | package the agent-ready handoff |
| **K 3.W.8** | draft the validation plan and narrative |

The journey-map example used a lunch-delivery order. The katas use Meridian retail availability, so you practice the technique on two contexts.

Each phase carries an AI-role verb.

| Phase | AI-role verb |
|---|---|
| FRAME | **SCAN** |
| INVESTIGATE | **ASSESS** |
| DEFINE & VALIDATE | **SOLVE** |
| PRIORITISE & PLAN | **MODEL** |
| DESIGN | **CREATE** |
| DEVELOP | **TEST** |
| LAUNCH & SCALE | **ADAPT** |
| OPERATE & OPTIMISE | **BOOST** |

![Eight EPAM delivery phases split into strategic direction and delivery at speed, with AI-role verbs from SCAN to BOOST and an AI layer showing what the designer adds on top of core craft; phases 1 through 6 are taught at L3 and phases 7 through 8 are recognition only](diagrams/lifecycle-phases-ai-roles.svg)

###### The twelve AI moves

The moves below are the AI-specific layer a designer adds on top of core craft.

They are defined once here. The phase tables show what changes from L1 to L3.

| # | AI move | What it is | Active in |
|---|---|---|---|
| 1 | **AI Prompt Engineering** | Write structured, reusable prompts with fixed slots for role, context, style, constraints, and scope. | All phases |
| 2 | **Prompt Library Governance** | Keep proven prompts in one versioned library so new joiners start from what works. | All phases |
| 3 | **AI Feasibility Assessment** | Run the two-branch check: can the team use AI, and should AI be in the product. Record a Yes / Conditional / No verdict. | FRAME |
| 4 | **Synthetic Persona Testing** | Prompt AI to role-play a user segment and walk your prototype. It catches obvious friction before real-user testing. It is a filter before real users; humans still recruit real users. | INVESTIGATE; reused in DEFINE & VALIDATE |
| 5 | **AI Service Blueprinting** | Draft a four-lane blueprint: user actions / frontstage / backstage / support. The human audits the links. | INVESTIGATE; reused in DEFINE & VALIDATE |
| 6 | **AI Research Synthesis** | Cluster interview notes and desk research into themes in minutes. Then verify every theme against the source because AI can invent plausible or hallucinated patterns. | INVESTIGATE; reused in DEFINE & VALIDATE and PRIORITISE & PLAN |
| 7 | **AI-Generated Assets** | Generate icons, illustrations, mood boards, and placeholder copy. Audit for brand fit, accessibility, and IP risk before use. | DEFINE & VALIDATE; reused at LAUNCH |
| 8 | **AI-Generated UI Design** | Generate whole screens or flows in Figma Make or Lovable for Day 1 greenfield work. Then audit against the real design system. | DEFINE & VALIDATE; reused in DESIGN / DEVELOP |
| 9 | **AI UX Evaluation Methods** | Run AI-assisted heuristic reviews and synthetic-user passes before recruiting. Then audit the findings. | PRIORITISE & PLAN; reused in OPERATE |
| 10 | **AI User Stories & Acceptance Criteria** | Add the six AI-specific AC clauses: confidence, refusal/fallback, latency, disclosure, feedback, and negative. Each must be testable. | PRIORITISE & PLAN; reused in DESIGN |
| 11 | **Agent-Ready Handoff** | Hand off machine-readable `CONTEXT.md`, `SPEC.md`, and tokens an agent builds from without follow-up. | DESIGN |
| 12 | **Agent-Driven Design** | Direct an agent against your Figma library and Storybook to produce production-connected code. This is Day 2 work. | DEVELOP |

The biggest shift across the arc is **Day 1 → Day 2**.

- **Day 1** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-1-design`) is fast greenfield generation with Figma Make, Lovable, or v0.
- **Day 2** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#day-2-design`) is the production-connected loop where an agent composes from the real design system.
- Phases 7–8 mostly reuse earlier moves.

![Timeline matrix of twelve AI design moves across the eight EPAM delivery phases, marking each move's primary phase and later reuse, with launch and operate phases shown as recognition only](diagrams/twelve-ai-moves-timeline.svg)

**Directional speed-up by phase** comes from the EPAM AI Design Skill Matrix.

Use it as a planning heuristic with uncertainty.

| Phase | Directional speed-up on generation |
|---|---:|
| FRAME | ≈ 50% |
| INVESTIGATE | ≈ 60% |
| DEFINE & VALIDATE | ≈ 70% |
| PRIORITISE & PLAN | ≈ 50% |
| DESIGN | ≈ 60% |
| DEVELOP | ≈ 60% |
| LAUNCH & SCALE | ≈ 40% |
| OPERATE & OPTIMISE | ≈ 60% |

The highest generation gain is DEFINE & VALIDATE. Day-1 output still needs a slower audit.

Upfront context work and mandatory audit offset much of the first-pass gain. The net payoff compounds with reuse.

![Bar chart of directional AI speed-up by delivery phase: Frame 50 percent, Investigate 60 percent, Define and Validate 70 percent, Prioritise and Plan 50 percent, Design 60 percent, Develop 60 percent, Launch and Scale 40 percent, and Operate and Optimise 60 percent, with phases 7 and 8 marked recognition only](diagrams/phase-speedup-panel.svg)

###### Cross-cutting: all phases

| AI move | L1 — before | L3 — after |
|---|---|---|
| **AI Prompt Engineering** | Ad-hoc prompts; unpredictable results. | Structured prompt frames: role / context / style / scope / constraints. Results are more reproducible and feed the team library. |
| **Prompt Library Governance** | Prompts kept locally or missing. | A versioned project prompt library, handed off to new joiners. Org-wide governance is out of L3 scope. |

###### Phase 1 — FRAME: kickoff & setup — **AI role: SCAN**

The phase goal is to align the team and client on goals, then set the project up around the user.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| Kickoff and goals/KPI workshops; problem framing with How-Might-We; existing-info review; as-is journey mapping; documentation review; initial mood boards; baseline research. | **AI Feasibility Assessment** | “Let's add AI” proceeds without a systematic check. | A short kickoff check asks two questions: does the product need AI, and are AI tools allowed in the work? Each question gets a clear verdict. |

###### Phase 2 — INVESTIGATE: research — **AI role: ASSESS**

The phase goal is discovery: analyze the as-is, scan trends and best practice, and prioritize opportunities by impact.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| User research; industry, user, and e-commerce trend scan; persona profiles; JTBD definition; hypotheses log; design-system audit; experience opportunities; test planning. | **Synthetic Persona Testing** | Proto-personas come from the designer's hypotheses and age quickly. | Richer personas are drafted from source material and used to catch obvious friction before real users are recruited. |
| Service blueprinting; frontstage/backstage mapping; support-process review; functionality-change updates. | **AI Service Blueprinting** | Blueprint is manual or missing. | Prompt drafts a four-lane blueprint and refreshes it as functionality changes. The human audits connections and consequences. |
| Research synthesis; theme clustering; evidence review; findings playback. | **AI Research Synthesis** | Notes and desk research are synthesized by hand over days. | AI clusters notes into themes in minutes. Every theme is source-traced to evidence. The new craft is catching fabricated patterns. |

###### Phase 3 — DEFINE & VALIDATE: concept and validation — **AI role: SOLVE**

The phase goal is to envision the future experience, support the strategy, and validate it through prototypes, testing, and iteration.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| Envision workshop; playback and prioritization of needs; co-creation or ideation workshop; wireframes for key journeys; clickable prototypes; UX / usability testing. | **AI-Generated Assets** | Assets are generated ad hoc, and the first acceptable output may ship. | Assets are generated and audited for brand fit, accessibility, and IP risk before production. |
| Wireframes for key journeys; clickable prototypes; generated screen variants; system-compliance review. | **AI-Generated UI Design** | UI generation is unused, or ad hoc and unsystematic. | Full screens are generated in Figma Make, Builder.io, or Lovable for Day 1 greenfield work, then checked against the real system. |

Carryover from Phase 2:

- Synthetic Persona Testing pre-validates generated variants without a recruitment cycle.
- AI Service Blueprinting expands into a full, kept-current blueprint.
- AI Research Synthesis re-clusters fresh test findings.

###### Phase 4 — PRIORITISE & PLAN: synthesis and planning — **AI role: MODEL**

The phase goal is to crystallize the target vision, prioritize by impact, build the case for change, and deliver the final report.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| Further design iterations from testing insights; prioritization with impact × effort; AC review with BA and QA; packaged wrap-up with journey, findings, and plan. | **AI UX Evaluation Methods** | Manual heuristic eval means every new screen waits for review or recruiting. | AI-assisted heuristic scoring and synthetic-user passes create a first pass before recruiting. The human audit decides what survives. |
| AC review with BA and QA; component-state checks; token and visual-gate annotation. | **AI User Stories & Acceptance Criteria** | Designer passes requirements verbally or through Figma. | Designer adds design-specific AC: component names, states, token references, and visual gates in a format Cursor or Claude Code can interpret and validate. |

###### Phase 5 — DESIGN: detailed design — **AI role: CREATE**

The phase goal is to turn the validated concept into detailed, buildable design and the agent-ready spec.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| Detailed and micro-interaction design; component variants and design-system extension; accessibility audit; NFR negotiation with Architecture; handoff annotation. | **Agent-Ready Handoff** | Figma file plus verbal explanation; engineering interprets intent by hand. | `SPEC.md` + `CONTEXT.md` + tokens; the agent consumes them without follow-up. |

###### Phase 6 — DEVELOP: build and handoff — **AI role: TEST**

The phase goal is to turn the spec into a working product through build support, functional elements, and testing.

| Designer does | AI move | L1 — before | L3 — after |
|---|---|---|---|
| Design QA; built-vs-spec review; accessibility QA; build support. | **Agent-Driven Design** | Designs live only in Figma, disconnected from the codebase. | An approved coding agent connects to the Figma library through **MCP** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`) and Storybook, then iterates through the CLI or IDE in the Day-2 loop. |

Phases 5 and 6 run as a band at project scale.

Detailed design and the build loop overlap on a real engagement. The phases stay named so the TEST role remains visible: AI-driven QA, design-quality CI checkpoints, and SPEC-vs-built drift review.

Carryover:

- Day-1 greenfield UI from Phase 3 bridges into the Day-2 loop.
- Only the parts that match the production design system and tokens carry forward.
- Other parts are rebuilt against real components.
- User stories and AC from Phase 4 travel into `SPEC.md`.

###### Phase 7 — LAUNCH & SCALE: go-to-market — **AI role: ADAPT** — *recognition only*

The phase goal is market introduction, user acquisition, and scaling to a wider audience.

Designer work includes:

- launch-readiness review;
- onboarding finalization;
- marketing and sales coordination;
- scaling decisions.

In scope for recognition:

- AI-Generated Assets for launch variants and localization;
- AI Prompt Engineering for copy.

Deeper A/B variant generation and launch-comms automation are out of L3 scope.

###### Phase 8 — OPERATE & OPTIMISE: post-launch — **AI role: BOOST** — *recognition only*

The phase goal is smooth operation and continuous improvement from feedback and performance data.

Designer work includes:

- operations management;
- feedback collection;
- performance optimization;
- design-system governance;
- mentoring;
- strategic direction.

In scope for recognition:

- AI UX Evaluation Methods for continuous heuristic eval;
- regression detection.

AI feedback-loop design and AI UX-debt measurement are out of L3 scope.

> **Recognition only — beyond this Wide path.** When AI ships in the product, it needs a trust surface.
>
> Required signals: confidence cues, sources, refusal / “I'm not sure” states, human-in-the-loop, error states, and conversational sad-path copy.
>
> Wide learners should spot missing confidence cues or dead-end errors. Designing the full trust surface belongs to a separate in-product track.

Also awareness-only here:

- service blueprinting where AI is a decision-making participant, Scenario B;
- AI-driven information architecture;
- design-system automation;
- AI-augmented CI/CD for design;
- Practitioner / Expert trust surfaces;
- AI feedback-loop design;
- user-AI interaction research.

---

##### Working with the designer — your side

The thread: the designer owns the design work, but your inputs shape the result. Bring a strong brief before design starts, then read the handoff as a build contract.

###### Before design starts — the one-page Day-1 brief

Bring one page with:

- business goal and success metric — a number, rather than “improve the experience”;
- AI footprint — whether AI appears in the product, and whether it is generative or predictive;
- data sensitivity and regulatory frame, such as PII, PHI, financial data, GDPR, or EU AI Act risk class;
- what happens when AI is unsure: fallback, human review, and worst case if it is wrong;
- brand boundaries;
- approved-tool list.

A thin or contradictory brief produces a confident, plausible, wrong design quickly. Name what is missing and send it back before the designer guesses.

###### At handoff — what to read back

A complete handoff is:

- `CONTEXT.md`;
- `SPEC.md`;
- design tokens an agent can build from without follow-up.

A Figma link is supporting reference.

The handoff is incomplete when these are missing:

- loading state;
- empty state;
- low-confidence state;
- error state;
- negative AC, such as “must NOT…”;
- exact component and token references.

Missing any of these becomes your build rework.

###### When to pull in a specialist

Use Block 10.

Brand, lived-experience accessibility, ethics, controversial patterns, strategic IA, sensitive copy, and refusing an AI feature stay human-owned.

---

#### Anti-patterns

Use these patterns as review prompts.

A weak design handoff leaves a visible trace. Match the trace to the broken principle, then ask the precise question.

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Adding AI because the client asked** | The team skips the two-branch feasibility check. “The client wants AI” becomes the decision. Data readiness, regulation, and approved toolset stay unchecked. | The feature ships, then breaks three months later through stale data, a flagged consent flow, or a model that was never wired to live inventory. The fix costs more than the build. | Run the two-branch check as a named charter activity. Record Branch 1 AI in process and Branch 2 AI in product with a Yes / Conditional / No verdict, one-line rationale, and approved-tools list. Re-run it when scope changes. |
| **Workshop with missing decision** | A three-hour session is booked to “align” or “explore options.” The decision is unnamed before the room meets. | The team leaves with Post-its and a missing commitment. The real decision happens later in Microsoft Teams, often with a missing record. | The invite names the decision and owner. In the last 10 minutes, the owner writes the decision in one sentence, reads it aloud, and the facilitator records it. Decision missing → extend or reschedule. |
| **Handoff as a Figma file drop** | A Figma link appears in Microsoft Teams and the story is marked ready. `CONTEXT.md`, `SPEC.md`, and machine-readable tokens are missing. | Engineering interprets intent by hand. The AI coding agent needs more than a Figma link as the build contract. Ambiguity returns as build rework. | The handoff passes the Definition-of-Handoff-Done checklist. `CONTEXT.md` has feature, audience, environment, constraints, and out-of-scope. `SPEC.md` has exact design-system IDs, all states, token references, and negative AC. |
| **AI-generated UI shipped without a component-system audit** | Figma Make or Lovable screens look correct and get handed off before component names are checked against the real system. | The generated UI uses invented names such as `CardSurface` and `ActionChip`. The team rebuilds or reconciles screens that looked ready. | Run a component-name parity check before any generated screen enters a file. List every component, verify each exact name in the system, then rename or rebuild mismatches. |
| **Trust surface added as an afterthought** | The AI feature has a polished happy path and missing error, confidence, or fallback states. | Low confidence shows a blank state. Timeout spins forever. Refusal shows nothing. These states decide whether users trust the feature. | Design the trust surface alongside the happy path. Include five surfaces: happy path, low-confidence, refusal/fallback, three latency/loading states, and at least one error state per failure mode. |
| **Feature-first designer brief** | “Add an AI assistant here” arrives without problem, data sensitivity, regulatory frame, confidence/fallback expectation, or worst case. | The designer stalls or guesses. The feasibility check runs on assumptions. The wrong job gets solved faster and surfaces later in build or regulatory review. | Bring the one-page Day-1 brief: goal + metric, AI footprint and type, data sensitivity + regulatory frame, uncertainty/fallback expectation, and worst case. Log unknowns as week-one questions. |

![Six design anti-patterns table showing the failure mode, cost, and fix for adding AI because the client asked, running a workshop with a missing decision, dropping only a Figma handoff, skipping component-system audit, adding trust surface late, and briefing with a feature rather than a problem](diagrams/anti-patterns-card.svg)

---

#### Outcomes

After this section, you can:

- name the eight delivery phases and their AI-role verbs: SCAN · ASSESS · SOLVE · MODEL · CREATE · TEST · ADAPT · BOOST;
- say which phases are in scope for this Wide path, and which are recognition-only;
- identify which designer activities AI accelerates;
- identify which designer calls stay manual or human-owned;
- spot at least three design anti-patterns from your seat;
- brief a designer with a business goal, metric, regulatory frame, brand boundaries, and data availability;
- read a handoff pack, `CONTEXT.md` + `SPEC.md` + tokens, well enough to judge completeness;
- estimate the build to first order from that handoff.

![Wide Theory recap card with the mental model that the designer architects intent and AI executes it, followed by the nine key messages on evidence-first design, decision-closing workshops, rough prototypes, machine-readable context, human judgment, live handoff, explicit audit, context quality, and where time goes](diagrams/key-messages-recap.svg)
