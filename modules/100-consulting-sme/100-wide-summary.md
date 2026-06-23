---
type: module-summary
module: 100-consulting-sme
track: wide
prerequisites: [10, 20]
time_minutes: 50
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 100 — Consulting & SME · Wide Summary

## In a nutshell

Two teams ship the same AI feature. One spends a week up front turning "customers want smarter search" into a one-page brief — a value hypothesis they can prove wrong, the risk that would kill the bet, a no-AI baseline to beat. The other builds straight away. Six months on, the first iterates on a product that moves a number; the second shipped something fluent nobody adopted. That week is Consulting/SME work — discovery at the front of the SDLC, before a backlog exists. Its L3 anchor is **discovery-as-asset**: the brief, the context behind it, and the decisions that shaped it are version-controlled artefacts that compound, not slides that decay. It comes right after Onboarding and AI-Native SDLC Fundamentals; the Wide path is for every non-consulting role — recognise good discovery and push back when a brief is thin.

## Role Context

- **Who it's for.** Anyone *not* specialising in Consulting/SME — engineers, QAs, designers, PMs, architects, data, infra, security, management.
- **What the role does.** Frames the strategic problem in the client's language, validates the value, ROI, and risk picture against multiple sources, and produces the opportunity brief, industry context pack, and Decision Memory trail that downstream stages consume — then reviews what shipped against the original brief.
- **Where it sits.** At the SDLC's entry point, upstream of PROD/BA. It receives client goals, regulatory context, prior delivery learnings, and production signal; it hands PROD/BA, Design, and Architecture the brief, the context pack, and the decisions behind them.
- **What they don't own.** Implementation, prioritisation of the active sprint, UI design, production-release sign-off — those belong downstream.
- **The L2 → L3 shift.** At L2 the human owns the brief and AI is a copilot for breadth passes; at L3 discovery becomes an asset — version-controlled briefs and context packs, discovery agents watching production signal, and the SME codified into context every downstream agent can query.

## Why this matters for you

Most teams have no consultant running discovery for a whole project — yet someone still has to produce what the role produces, and AI now puts that in reach of any role. Run an AI-assisted discovery pass once and the brief stops being a fixed input you accept: you can pressure-test it, extend it, or rewrite it when it's wrong. It also gives you the words to push back upstream — when a brief is thin you can name the specific hole (no value hypothesis, one lens, no no-AI baseline) instead of saying it feels off. Even if your team does have a consultant, you learn what a good brief looks like and which decisions stay human-owned no matter who runs the prompt.

![Two teams ship the same AI feature: a five-row comparison of building straight away (no value hypothesis, a slide deck that decays, a fluent feature nobody adopted, the wrong bet discovered expensively in build) against framing first with discovery (a one-page brief, a falsifiable hypothesis, a version-controlled asset, a product that moves a number, a wrong bet caught at a gate in 1–2 weeks).](diagrams/wide-summary-frame-vs-build.svg)

## Topic recap

The track runs in six short blocks — here's each in brief.

- **Where Consulting/SME creates value (Block 1).** Discovery is the gateway to the SDLC: enter badly here and every downstream stage inherits the damage, so at L3 it runs always-on rather than once at kickoff. It only stays accurate when grounded in both a vertical SME (knows an industry) and a horizontal SME (knows a cross-industry discipline) — name only one and the brief has a known blind spot. The split of work is constant: AI runs the breadth passes (clustering, market scan, aggregation, synthesis) while the human keeps problem selection and the go/no-go.
- **Strategy lenses (Block 2).** A real opportunity is named with two lenses: a business lens (where to play, how to win — JTBD, Working Backwards, Playing to Win, Blue Ocean) and a technology lens (is the win reachable this year, and at what cost — technology range, build/buy/consume, Wardley mapping, cost trajectory). A brief that uses only one lens is the most common shallow-discovery pattern, so name which lens is missing.
- **The collaboration model (Block 3).** Discovery takes in client context, goals, market signals, prior learnings, and production signal, and turns them into a fixed set of repo artefacts — opportunity brief, value hypothesis, ROI hypothesis, Decision Memory, industry context pack — not slides. Each artefact is consumed by a specific downstream stage with a named failure when it's thin: PROD/BA needs a falsifiable value hypothesis, Design the binding-gate verdict, Architecture the no-AI baseline, Delivery a real Decision Memory. If recovering the context means booking time with you, the artefact doesn't exist yet.
- **Delivery boundaries and Responsible AI (Block 4).** The brief carries the limits the opportunity must live inside — confidentiality and IP boundaries, regulatory context, EU AI Act risk tier — plus the Responsible-AI risks decided here, not patched at the security stage (bias, contestability, traceability, environmental cost, displacement). Running discovery with AI in the loop adds its own risks — confirmation bias, shallow framing, anchoring on the first option, provenance collapse — each with a mitigation. Problem selection, ethics, scope, and stakeholder commitments never move to the model.
- **Ways of working (Block 5).** Discovery is a six-step procedure run in order: capture and gather evidence → synthesise and frame → measure and gate → position and right-size → tell and record the decision → advise through delivery. Two cuts matter most for reading a brief: eval-shaped metrics (do the right decisions move the named outcome) are value, while adoption-shaped metrics (usage, tokens, satisfaction) are systematically biased upward in AI contexts; and an opportunity is pressure-tested through four risk gates — value, usability, feasibility, viability — with the dominant unresolved gate named. Right-size the weight to the engagement and write down whatever you lighten.
- **Anti-patterns other roles can spot (Block 6).** A weak brief has tells any role can recognise — an "AI told us this is a great opportunity" pitch with no gates, a polished deck with no artefact behind it, SMEs hoarding context in their heads, ROI that grades activity instead of business outcome, no no-AI baseline, one-lens or one-SME staffing. Each maps to a principle above; the move is to match the pattern, trace it to the principle it breaks, and ask the specific push-back question instead of saying it feels off.

![One opportunity brief feeds four downstream consumers — PROD/BA consumes the value and ROI hypothesis and breaks when the hypothesis can't be proved wrong; Design consumes the target segment and binding-gate verdict and breaks when usability was graded green by reflex; Architecture consumes the commodity-vs-novel framing and no-AI baseline and breaks when no baseline is named; Delivery consumes Decision Memory and the opportunity backlog and breaks when the memory is just a meeting summary.](diagrams/wide-summary-downstream-consumers.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [Opportunity brief](modules/000-glossary.md#opportunity-brief) | The one-page, version-controlled artefact that frames what's worth building — problem, value and ROI hypotheses, risk read — and the thing downstream stages actually consume. |
| Value hypothesis | A claim you can prove wrong: for a segment, this solution will move an outcome by an amount within a horizon — including the signal that would show you're wrong. |
| [Decision Memory](modules/000-glossary.md#decision-memory) | An append-only log of significant decisions with their rationale, rejected alternatives, and named downstream consumers — not a meeting summary. |
| [Vertical / horizontal SME](modules/000-glossary.md#sme-vertical--horizontal) | Subject-matter expert: vertical knows an industry (banking, pharma); horizontal knows a cross-industry discipline (HR, finance, legal). |
| [Forward Deployed Engineer](modules/000-glossary.md#forward-deployed-engineering) | An engineer embedded at the client site who builds and iterates alongside the customer, blurring product, consulting, and engineering. |
| [Industry context pack](modules/000-glossary.md#context-pack) | A bundled, queryable reference for a vertical or horizontal — regulatory map, workflows, KPIs, terminology, known failure modes. |
| No-AI baseline | The non-AI way of solving the problem that any AI proposal has to beat; a brief that skips it is dodging the comparison. |

## Key takeaways

1. Discovery is the gate the rest of the SDLC inherits — no downstream AI excellence buys back a problem that entered badly.
2. AI runs the breadth pass; humans choose the problem. Fluent output is not accurate output — pressure-test every AI synthesis with "what would contradict this?".
3. A claim is only worth acting on if it can be proved wrong — demand the value hypothesis and the signal that would falsify it.
4. Measure value with eval-shaped metrics, not adoption — usage, tokens, and satisfaction all rise in AI contexts whether or not the system works.
5. When a brief is thin, name the specific hole — missing lens, missing SME type, no no-AI baseline, ungated risk — and ask the push-back question, not "this feels off".
</content>
</invoke>
