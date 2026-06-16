### 1.1 — Wide Theory

#### Why This Matters for You

Two teams ship the same AI feature. One spent a week up front turning a vague "customers want smarter search" into a one-page brief — a value hypothesis they could prove wrong, the risk that would kill the bet, a no-AI baseline to beat. The other went straight to building: "we already know what to build." Six months on, the first is iterating on a product that moves a number; the second shipped something fluent nobody adopted, and no downstream excellence buys back the framing it skipped. **That week up front is Consulting/SME work — the discovery at the front of the SDLC that frames what's worth building before there's a backlog.** Most teams have no consultant or subject-matter expert (SME) doing it for a whole project, yet **someone still has to produce what the role produces**, and AI agents now put that within reach of any role. So this block pays off even if you never hold the title:

- On a team with **no consultant** — delivery manager, BA, engineer, designer, architect, QA, data, infra, or security — you can run an AI-assisted discovery pass yourself: an opportunity brief, a thin industry context pack, a value hypothesis with its risk gates spelled out. These outputs were once the consultant's private currency; now they are shared context the whole team can read and challenge.
- Doing it once **changes how you read the work that lands in your inbox**. The brief stops being a fixed input and becomes something you can pressure-test, extend, or rewrite when it's wrong.
- It also lets you **push back upstream**. When a brief is thin, you have the words for the gap — four risk gates, commodity vs novel, value hypothesis, falsifiability — so you object to the specific hole instead of only saying it feels off.

If your team *does* have a consultant or SME, the same 50 minutes still pays. You learn what a *good* brief looks like on the way in, you recognise an *"AI told us this is a great opportunity"* pitch for what it is, and you know which decisions stay human-owned no matter who runs the prompt.

**Why this sits at the front of the SDLC:** as of 2026, adoption is near-universal but value lags. Stanford's *AI Index 2026* reports 88% of organisations now use AI while agent deployment stays in the single digits, and Deloitte's *State of AI in the Enterprise* (Jan 2026) finds only 25% have moved 40%+ of their AI pilots into production. The bottleneck is problem framing and execution, not the model.

> 🎓 **Before you start — managerial on-ramp.** In a managerial role with beginner-level AI experience? [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is the recommended on-ramp: practical GenAI katas for non-technical specialists, a short overview of EPAM GenAI services, and an introduction to vibe coding with Lovable and Claude Code. You could take this learn course as additional study.

#### Goal

Equip every learner, whatever their role, to **name** what Consulting/SME contributes to L3 AI delivery, **tell** good discovery from bad on a real brief, and **work with** consultants and SMEs when their output feeds yours.

#### Time

~50 min.

#### Audience

Anyone *not* specialising in Consulting/SME — engineers, QAs, designers, PMs, architects, data, infra, security, management.

#### Prerequisites

The **Onboarding** and **AI-Native SDLC Fundamentals** modules completed.

#### Must Cover

> **Discovery is the gateway to the SDLC. A problem that enters badly here corrupts every stage downstream — and no amount of AI excellence further down the line makes up for it.**

**The Big Picture**

Consulting and SME work is the front door of the SDLC: it turns vague business intent into a decision — what's worth building, for whom, on what evidence — before a backlog exists. Every downstream stage inherits that decision, or inherits the gap where it should have been.

The deliverable is not a slide deck. It is an **opportunity brief** — a one-page, version-controlled artefact carrying a value hypothesis, an ROI (return-on-investment) hypothesis, and a risk read that PROD/BA (the Product Management and Business Analysis roles), Design, and Architecture act on without re-running discovery. At L3 that brief, the industry context behind it, and the decisions that shaped it compound across engagements rather than decay with each deck.

What makes it non-trivial: AI now produces fluent discovery output cheaply, and fluent is not accurate. The skill that survives is knowing which judgments stay human, which risk actually kills the bet, and how to keep the breadth pass AI runs honest.

This section covers six topics, in the order you run them:

- **Where Consulting/SME creates value** — discovery is the SDLC gateway; keep it always-on, ground it in a vertical *and* a horizontal SME, and let AI run the breadth passes while humans keep problem selection.
- **Strategy lenses** — a real opportunity is named with two lenses (business: where to play; technology: reachable this year, and at what cost); one lens alone is the most common shallow brief.
- **The collaboration model** — what discovery takes in, the repo artefacts it produces, and the downstream stage that consumes each slice — with the named failure when that slice is thin.
- **Delivery boundaries & Responsible AI** — the external constraints the opportunity inherits, plus the Responsible-AI limits decided *here* at discovery, not patched at the security stage.
- **Ways of working** — discovery as a six-step procedure, run in order, then right-sized to the engagement.
- **Anti-patterns other roles can spot** — the tells of a weak brief, each paired with the push-back question that names the gap.

#### Key Messages / Ideas

- **Discovery is where work enters the SDLC. If it enters badly, no downstream AI excellence saves the project.**
- **AI doesn't choose problems. Humans choose problems; AI helps explore them.**
- **A Consultant and SME's L3 superpower is codifying domain knowledge into reusable context, not gatekeeping it.**
- **Continuous Discovery means the opportunity backlog is alive — refreshed by production signal, not frozen at kickoff.**
- **The four risk gates (value / usability / feasibility / viability) are how you tell a real opportunity from an AI-generated mirage.**
- **Consensus is a Decision Memory entry, not a meeting summary.**
- **A framed opportunity counts for nothing until it's a repo artefact a named downstream stage consumes. If recovering the context means booking time with you, the artefact doesn't exist yet.**
- **Eval-shaped metrics measure value; adoption-shaped metrics measure usage. Both go up; only the first justifies investment.**
- **Vertical and horizontal SMEs see different failure modes. A brief with only one consulted has a known blind spot.**
- **Responsible AI is a discovery-stage concern, not a security-stage cleanup.**
- **A real opportunity is named with two lenses — business (where to play) and technology (reachable this year, and at what cost). One lens alone is the most common shallow brief.**
- **Commodity vs novel is the strategic positioning question of 2026. Build what's novel, consume what's commodity, re-evaluate quarterly.**
- **A weak brief has tells any role can spot. Match the pattern, trace it to the principle it breaks, and ask the specific push-back question — not a vague "this doesn't feel right."**

#### Structure (Per-topic context blocks)

Each block elaborates one topic from the list above — mental model first, then the precise definition.

##### Block 1 — Role context and where Consulting/SME creates value in L3
*The thread — discovery is the gateway → so it must be always-on → which works only if grounded in the right expertise (vertical + horizontal) → which is scarce, forcing triage → so the role shifts from knower to platform → and converges with engineering (the Forward Deployed Engineer).*

This block is one argument, not a list of facts. Discovery is the gateway to the SDLC, and everything after follows from protecting it — keeping it always-on, grounding it in the right expertise, working around how scarce that expertise is, and drawing the line between what AI can carry and what it can't.

*1. The discovery stage as the gateway to the SDLC.* Discovery is the first stage where ambiguity turns into commitments — what problem is worth solving, for whom, on what value hypothesis, against what risks. A team can nail the architecture and still ship the wrong product, because discovery never pressure-tested the value hypothesis. It can have a solid eval suite and still move no business outcome, because the ROI hypothesis was a wish, not a claim you could prove wrong. **Enter badly here and every downstream stage inherits the damage.**

*2. → Continuous Discovery as an L3 marker.* Because a bad frame spreads, you can't check the gateway once at kickoff and move on. The system never stops changing, so discovery can't either. That is what separates the maturity levels:

- **L1 — Ad hoc.** Research happens occasionally, usually to validate a decision someone already made.
- **L2 — Project-based.** A dedicated research phase at the start of each initiative. Outputs go stale the moment the project starts building.
- **L3 — Continuous.** Weekly contact with users and production signal, embedded in the team's rhythm. The opportunity backlog is alive — refreshed by what customers do, what tickets surface, what evals drift to.

![Discovery maturity progression from L1 ad-hoc research, to L2 project-based phases whose outputs go stale, to L3 continuous always-on discovery refreshed by production signal](diagrams/discovery-maturity-levels.svg)

*3. → Vertical vs horizontal SMEs.* Always-on discovery only stays accurate if it sits on the right expertise — and that expertise comes in two forms that don't substitute for each other, so a strong brief usually consults both:

- **Vertical SMEs** know an industry — banking, pharma, retail, telco. They ground the opportunity in industry value drivers, regulatory context, and operating reality. They are the people who tell you the model's 97% accuracy is meaningless: the 3% it misses aren't random — they're the edge cases a regulator audits, and the first one in production turns a metrics win into a compliance incident.
- **Horizontal SMEs** know a discipline that recurs across industries — HR, legal, finance, supply chain. They ground the opportunity in patterns that repeat across verticals.

Consult only vertical SMEs and you ship solutions that are domain-accurate but technically unsafe. Consult only horizontal SMEs and you ship technically clean solutions to the wrong problem. **When a brief names only one type consulted, that is the missing input.**

![Vertical SMEs know an industry such as banking or pharma; horizontal SMEs know a cross-industry discipline such as HR or finance; consulting only one type leaves a known blind spot](diagrams/sme-vertical-horizontal.svg)

*4. → SME availability and triage.* Consulting both is the ideal; delivery reality gets in the way. The two types are rarely available at the same depth — calendars are tight and the deepest people are over-booked. So the L3 move is to **triage SME time on purpose**, not pretend the constraint isn't there:

- Highest-risk briefs (regulated domains, novel tech, high-value unfamiliar segments) get *both* SME types — non-negotiable.
- Lower-risk briefs may proceed with *one* type — but the brief names which is missing and treats the absence as a known blind spot on the corresponding gate.
- The triage call is itself captured in Decision Memory.

*5. → The SME's evolving role.* That scarcity reshapes the role. The 2026 shift is from *"the person who knows things"* to *"the person whose knowledge feeds the agents"* — a bottleneck you can only clear in person doesn't scale, and written-down knowledge does. The L1–L2 SME is a bottleneck. The L3 SME has written the load-bearing knowledge down: an industry context pack the team and its agents can query, annotated examples that calibrate model output, decision rules for recurring edge cases, and a role-agent spec that runs the discovery loop in their style. The SME keeps the same authority; what changes is that the knowledge now works without them in the room.

*6. → Forward Deployed Engineering (FDE).* The same pressure that turns the SME into a context-provider also closes the gap between knowing the business and shipping against it. The pattern started at Palantir and has gone mainstream — Anthropic, OpenAI, and the big consulting firms have all adopted it for enterprise work. A **Forward Deployed Engineer (FDE)** is an engineer embedded at the client site who builds, deploys, and iterates on software right alongside the customer — blurring the line between product, consulting, and engineering.

*7. → Where AI adds value in discovery.* Put those shifts together and the split of work gets concrete. AI earns its place wherever breadth, aggregation, and first-pass synthesis dominate. The pattern across all three insight activities below is the same: **AI runs the breadth pass; the SME calibrates what matters.** On EPAM engagements those breadth passes run through DIAL, EPAM's governed AI gateway, so prompts and source material stay inside the client perimeter while the SME keeps the calibration call.

- **User Insights Analysis** — clustering and synthesis of qualitative and quantitative user data (interviews, support tickets, Net Promoter Score (NPS) verbatims, product-usage signal) to surface needs, behaviours, pain points, and opportunities. AI accelerates the clustering; the SME calibrates relevance. *(Practised in Kata K 1.W.3.)*
- **Competitor Analysis** — evaluation of competing products and solutions (features, positioning, pricing, strengths and weaknesses relative to the target opportunity). AI runs the breadth pass; the SME calibrates which threats are credible. *(Practised in Kata K 1.W.3.)*
- **Reference Analysis** — structured review of analogous solutions, industry examples, and best-practice patterns to learn from *before* committing — what worked, what failed, what was learned. AI accelerates the lookup; the SME calibrates which precedents actually transfer. *(Practised within the market scan in Kata K 1.W.2, and maintained as a named field in the industry context pack — see the Deep Theory's Discovery-as-asset block (**100-CONSULTING-SME:Deep:Theory**, curriculum repo: `./modules/100-consulting-sme/100-deep-theory.md`).)*

The same breadth-then-calibrate split covers the supporting moves: multi-source aggregation, research synthesis, opportunity mapping, prior-art lookup, framing assistance, ROI-hypothesis drafting, and stakeholder pre-read drafting.

*8. → Where AI does NOT add value in discovery.* The boundary is the other half of the same call. The judgments that decide what the discovery is *for* stay human: problem selection; go/no-go at ambiguous stage gates; ethical boundaries; building stakeholder trust; telling fluent output from accurate output.

![Where AI adds value in discovery — breadth passes such as user-insight clustering, competitor scan, aggregation, and synthesis — versus the human-owned decisions: problem selection, ambiguous go/no-go, ethics, stakeholder trust, and telling fluent output from accurate](diagrams/discovery-ai-human-split.svg)

**The point:** Discovery is the gate the rest of the SDLC inherits. Keep it always-on, ground it in both a vertical and a horizontal SME, and let AI run the breadth passes while the human keeps problem selection and the go/no-go.

##### Block 2 — Strategy lenses
*The thread — pick the business lens (where to play, how to win) → pair it with the technology lens (is the win reachable this year, and at what cost) → choose both deliberately and flag the one that's missing.*

Knowing where AI helps doesn't tell you what to point it at. Choosing what's worth pursuing is a framing decision, and two lenses sit at the front of any serious discovery: a *business* lens (where to play, how to win) and a *technology* lens (what can we do this year that we couldn't last year). A good brief uses both. A brief that uses only one is the most common shallow-discovery pattern.

*1. Business-strategy frames — pick deliberately rather than defaulting to whatever framework is in the deck library:*

- **Jobs to be Done (JTBD) / Outcome-Driven Innovation (Ulwick).** Reframes *"users want X"* into *"users are trying to get a job done, and they'll fire whatever solution doesn't do it."* For AI specifically, segment by **the decision the AI replaces, who currently owns it, and the cost of errors** — three categories with different oversight implications (standardised logic / contested logic / exploratory synthesis).
- **Working Backwards / PR-FAQ (Amazon).** Write the press release and customer FAQ *before* any build, then work backward — a forcing function for value-hypothesis clarity and the antidote to *"AI told us this is a great opportunity"*.
- **Playing to Win (Lafley & Martin).** Five-question cascade: aspiration / where to play / how to win / capabilities / management systems. Run the cascade against the use case, not the technology.
- **Blue Ocean Strategy (Kim & Mauborgne).** Useful when AI changes the cost of an attribute and reshuffles the competitive landscape — translation, summarisation, and generation have all collapsed in unit cost.

*2. → Technology-strategy frames.* The business lens decides where the win is; the technology lens decides whether it's reachable this year and at what cost:

- **Technology range** — no-AI baseline → classical ML → predictive ML → generative AI → agentic AI → multi-agent. A brief that proposes the most advanced option without naming the no-AI baseline is dodging the comparison.
- **Build vs buy vs consume** — build only what's differentiating, consume what's commodity, buy what's productised in between.
- **Wardley Mapping** is the spine for this lens. Plot solution components by visibility (top: user-facing → bottom: infrastructure) and evolution (left: Genesis → Custom-Built → Product → Commodity). **Build novel components, consume commodities, watch for evolution-driven disruption.** In 2026: frontier LLM APIs are approaching full commodity; context engineering and evals sit in the Custom-Built/Product transition; agent orchestration is moving from Genesis into Custom-Built.
- **Cost trajectory** — frontier-model inference cost per token has fallen on the order of 10× a year since 2023, tracking the major providers' published API price cuts; build-vs-buy math that assumed last year's prices is already wrong.

*3. → Choosing the lens.* This is why the two SME types matter again: vertical SMEs lean toward the business lens, horizontal SMEs toward the technology lens. A strong L3 brief consults both before naming the opportunity, and says out loud which is missing when only one is available. A named, two-lens opportunity is the first thing other roles can act on — which makes *what comes in and what goes out* the next question.

![The two discovery lenses side by side — a business lens (JTBD, Working Backwards, Playing to Win, Blue Ocean) for where to play and how to win, and a technology lens (technology range, build/buy/consume, Wardley mapping, cost trajectory) for whether the win is reachable this year and at what cost; a strong brief uses both and names the missing one](diagrams/strategy-lenses-business-tech.svg)

**The point:** A real opportunity is named with two lenses — where the win is (business) and whether it's reachable this year and at what cost (technology). One lens alone is the most common shallow brief, so name which one is missing.

##### Block 3 — Collaboration model
*The thread — take in the inputs → process them into a fixed set of output artefacts → kept in the repo, not in heads → each consumed by a specific downstream stage, with a named failure when the slice is thin.*

A framed opportunity is worth nothing until it moves. The collaboration model is the chain that moves it: what you take in, what you turn that into, and who downstream consumes the result — with a named failure at each interface.

*1. Inputs Consulting/SME expects.* Client/business context · business goals · market signals · prior delivery learnings · production signal from live systems (telemetry, eval results, support volume, NPS, churn cohorts, agent traces). The last is the L3 input most often missing in L2 teams: discovery without production signal is discovery against an idealised customer who doesn't exist.

*2. → Outputs Consulting/SME produces.* Those inputs turn into a fixed set of outputs — each a project artefact in the repo, not a slide in a deck:

- **Opportunity brief** — one page; problem, segment, value hypothesis, ROI hypothesis with named business outcome, four-gate risk evaluation, Responsible-AI section, commodity-vs-novel positioning. The canonical artefact.
- **Problem framing** — what's being solved, in customer language, with what's explicitly out of scope.
- **Value hypothesis** — a claim you can prove wrong. Format: *"For [segment], we believe that [solution] will move [outcome] by [amount] within [horizon] because [mechanism]. We will know we are wrong if [signal]."* The *"we will know we are wrong"* clause is the L3 cut.
- **ROI hypothesis with named business outcomes** — the value hypothesis in financial terms, with magnitude, horizon, and sensitivity assumptions.
- **Decision Memory** — an append-only log of significant decisions: context, alternatives, decision, rationale, confidence level, named downstream consumers, supersession links. The easiest way to keep one is a `decision-NNN.md` file per call; the `decision-NNN-template.md` (curriculum repo: `./modules/100-consulting-sme/decision-NNN-template.md`) carries the field shape and a worked example. When AI drafts the entry, the draft must carry the rationale and the rejected alternative, not only the decision.
- **Industry Context Pack** — a bundled, queryable reference for a vertical or horizontal: regulatory map, canonical workflows and KPIs, terminology, integration map, known failure modes, recent customer research.
- **Role-agent** — a native-format Skill or sub-agent that runs the discovery loop. It encodes the SME's approach: what to ask, what sources to consult, how to weigh conflicting signals, what red lines never to cross.

*3. → Knowledge and content as project artefacts, not in heads.* The one-sentence test: *"we have a context pack and a Decision Memory in the repo,"* not *"we ran a workshop and people remember it."* If a teammate has to book time with you to recover the context, the artefact does not exist.

*4. → How discovery connects to downstream stages.* Artefacts in the repo matter only because specific stages consume them — and each consumes a specific slice of the brief, with a specific failure when that slice is thin:

1. **PROD/BA** — consumes the value hypothesis and ROI hypothesis to seed acceptance criteria and eval criteria. Breaks when the value hypothesis can't be proved wrong: PROD/BA falls back to *"does what the brief says,"* and the team ships the spec, not the outcome.
2. **Design** — consumes the target segment and the binding-gate verdict (the gate the brief named dominant — the one that, if it fails, kills the bet). Breaks when the usability gate was graded green by reflex: Design inherits an unexamined assumption and finds the gap in usability testing, too late and too expensive.
3. **Architecture** — consumes the commodity-vs-novel framing and the no-AI baseline. Breaks when the brief skips the no-AI baseline: Architecture can't defend its options against *"why not do this without AI."*
4. **Delivery & Management** — consumes Decision Memory and the opportunity backlog. Breaks when Decision Memory is a meeting summary, not an artefact: portfolio decisions get made on the loudest voice rather than the recorded rationale.

The handoff that breaks most often: someone says *"we did discovery,"* throws a slide deck over the wall, and the PM has to rediscover everything from scratch. The L3 fix: the deck is a *view* on the underlying artefacts, and the artefacts are what PROD/BA actually consumes.

![How the opportunity brief feeds four downstream stages — PROD/BA, Design, Architecture, and Delivery — each consuming a specific slice with a named failure when that slice is thin](diagrams/downstream-consumers.svg)

**The point:** A framed opportunity counts for nothing until it's a repo artefact some named downstream stage consumes. If recovering the context means booking time with you, the artefact doesn't exist yet.

##### Block 4 — Delivery boundaries and Responsible AI
*The thread — name the external constraints the opportunity inherits → add the Responsible-AI limits discovery imposes on itself → then the risks of running discovery with AI in the loop → which bottom out at the decisions that never move to the model.*

The brief that moves downstream carries more than an opportunity — it carries the limits the opportunity has to live inside. Naming those limits is part of discovery, not a later compliance step, because the choices that create the risks are made here.

*1. Constraints to name in the brief.* Every opportunity inherits a constraint envelope. For EU and AI-related projects, for example, it includes:

- **Client confidentiality and IP boundaries** — what training data, prompts, outputs, and traces can leave which environments.
- **Regulatory context** — GDPR, EU AI Act, sectoral overlays, and the like.
- **Risk-tier classification under the EU AI Act** — unacceptable (prohibited) / high-risk / limited-risk / minimal-risk. A brief that doesn't name the risk tier is missing a load-bearing constraint.

*2. → Responsible AI in discovery — not a security-stage cleanup.* Those constraints are imposed from outside; Responsible AI is the constraint discovery puts on itself. In 2026, the load-bearing Responsible-AI decisions happen at discovery, not at deployment. By the time security reviews the system, the design choices that produced the risks are already made and expensive to unwind. The Responsible-AI section names, for *this* opportunity: bias amplification · contestability · traceability of training data · environmental cost · displacement risk. **A generic compliance paragraph does not pass the section; opportunity-specific named risks with named mitigations do.**

*3. → Risks of the discovery process itself, amplified by AI.* The constraints and the Responsible-AI section are about the opportunity; the next set of risks is about the act of running discovery with AI in the loop — fluency that outpaces evidence:

- **Confirmation bias** — AI synthesis is fluent and confident, which is exactly what makes it dangerous: teams accept it because it reads well, not because it's been pressure-tested. Mitigation: run a *"what would contradict this finding"* pass on every AI-assisted synthesis.
- **Shallow framing** — AI fills in plausible content around a thin problem statement, hiding the thinness. Mitigation: do the problem framing *before* AI assistance.
- **Anchoring on the first opportunity AI surfaces** — the first plausible option becomes the reference everything else is judged against, so a worse early frame quietly wins. Mitigation: generate three alternatives before evaluating any.
- **Provenance collapse** — each AI re-summarisation strips a layer of sourcing, so by the third pass a confident claim has no traceable origin. Mitigation: structured extraction with a verbatim source quote attached to every claim.

![The four risks of running discovery with AI in the loop — confirmation bias, shallow framing, anchoring on the first opportunity, and provenance collapse — each paired with its mitigation](diagrams/discovery-process-risks.svg)

*4. → Decision boundaries (human-owned).* Those process risks all point at the same floor: some decisions never move to the model. Problem selection · ethical go/no-go · scope · stakeholder commitments. These are negotiated by humans because they take contextual judgment that doesn't exist in any training corpus. With the gateway, the lenses, the collaboration model, and the boundaries established, the last block is the procedure itself — how you actually run a discovery from intake to handoff.

**The point:** The brief carries the limits the opportunity has to live inside. Responsible-AI risks are decided here at discovery, not patched at the security stage — and problem selection, ethics, scope, and stakeholder commitments never move to the model.

##### Block 5 — Ways of working
*The thread — six stages, each feeding the next: (1) capture the idea → gather its evidence · (2) synthesise → frame the opportunity · (3) measure → gate · (4) position → right-size · (5) tell → agree · (6) advise through delivery.*

This block is the discovery procedure itself, written in the order you run it. An idea enters; it gets researched, then synthesised into findings; the findings are framed and quantified into a hypothesis; the hypothesis is measured for rigour, gated against risk, and positioned strategically; the whole thing is right-sized to the engagement, told as a story, locked into a decision, and advised through delivery. Each step hands its output to the next — skip one and the next has nothing solid to stand on.

![The six-step discovery procedure run in order — capture and gather evidence, synthesise and frame, measure and gate, position and right-size, tell and record the decision, advise through delivery](diagrams/discovery-six-steps.svg)

*1. Capture the idea — then gather the evidence it needs to survive.* The pipeline starts here, because the opportunity backlog is only as good as what enters it. The L3 discipline:

- **Capture** — every idea source (internal sales conversations, support tickets, production signal, market feeds, executive prompts, retro outputs) has a named owner and a single structured intake path. Ideas land with provenance attached (who said it, when, in what context) — never as a one-line bullet floating in a backlog.
- **Deduplicate** — every new idea is checked against the existing backlog with an AI-led dedup pass. Near-duplicates are consolidated with a link to the surviving entry; partial overlaps are flagged for the SME, not auto-merged. **The dedup pass is a discrete activity, not an afterthought** — the failure mode is the same opportunity surfacing three times under different names, getting evaluated three times, and burning calendar.
- **Triage** — at the end of each intake cycle, ideas split into *evaluate now* / *queue with trigger* / *drop with rationale*. Drops are recorded in Decision Memory, not deleted — the next surge of the same idea finds the prior reasoning instead of re-litigating it.

**Gathering the evidence — separate streams, not blended.** An idea that survives triage needs evidence before it can be framed, and that evidence arrives in distinct streams: customer conversations · industry analyst material · regulatory updates · product-usage signal. Blend them and you lose the disagreement between sources, which is where the strategic insight usually lives. **Ingest separately, surface conflicts explicitly, and require the synthesis to resolve or name each conflict.**

*2. → Synthesise the evidence into findings — then frame it into an opportunity.* Never trust one source: separate streams are raw material; synthesis turns them into findings. The 2026 pattern runs four steps in order:

- **Aggregate** raw sources into one accessible repository with provenance preserved.
- **Three-pass synthesis** — themes with verbatim quotes / tensions and contradictions / what is missing or unrepresented.
- **Source-anchored output** where every claim links to a specific source quote.
- **Human validation** — a domain expert reviews the synthesis, not the raw inputs; their disagreement is the signal.

**Framing the opportunity — problem framing → value hypothesis → ROI, in that order.** Findings are not yet an opportunity; framing turns them into one, and the sequence is load-bearing. Skip to ROI without a value hypothesis and you get numbers without mechanism. Skip to a value hypothesis without problem framing and you get solutions to undefined problems. Without an ROI hypothesis tied to a named business outcome, **the brief is a wish list**.

*3. → Measure the claim credibly — then pressure-test it at the gates.* Eval-shaped vs adoption-shaped metrics is the L3 cut on ROI rigour: the ROI claim that framing produces is only as good as how you measure it.

- **Eval-shaped metrics:** versioned ground truth · treatment-and-control comparison · sampled human review. These measure whether the system is making the *right* decisions, and whether those decisions move the business outcome named in the ROI hypothesis. They answer the CFO's question: *"what does this number actually mean for the business?"*
- **Adoption-shaped metrics:** tokens consumed · queries answered · daily active users · satisfaction surveys. These measure whether the team uses the tool. Useful as a sanity check; dangerous as a value claim.

Three adoption metrics are now *systematically biased toward the wrong answer* in AI contexts: adoption goes up because the feature is ambient (not because it works); token consumption rises because the system is verbose (not because it creates value); satisfaction surveys rise because the AI is novel (not because outputs are better). **Both adoption-shaped and eval-shaped metrics go up; only the eval-shaped one is value.** Define the eval-shaped metric at discovery, not at launch.

![Eval-shaped metrics (versioned ground truth, treatment-and-control, sampled human review) measure whether the system makes the right decisions and moves the business outcome — value; adoption-shaped metrics (tokens, queries, daily active users, satisfaction) measure usage and are systematically biased upward in AI contexts; both rise, only the eval-shaped side justifies investment](diagrams/eval-vs-adoption-metrics.svg)

**Pressure-testing it — the four risk gates, concrete dimensions, not binary verdicts.** A measured opportunity still has to survive pressure-testing. The Cagan / Silicon Valley Product Group (SVPG) taxonomy gives four gates, each carrying operational depth:

1. **Value risk** — will the target segment want, use, and pay, and will it move the named outcome? **L3 discipline:** name what was validated, what was assumed, which user groups went unconsulted, what blind spots remain, and what evidence would later invalidate the opportunity. Most discovery can't fully validate adoption, so a green value verdict that hides its own blind spots overstates confidence.
2. **Usability risk** — can the user figure out how to use it, and for AI specifically, can they calibrate trust and recover from errors? **Usability is more than interface design:** the gate carries a **change-management dimension** — who must change behaviour, what training is required, whether change management is funded, who owns adoption after delivery. *Usable* is not the same as *adopted*.
3. **Feasibility risk** — can engineering build this with the available time, skills, technology, and data? For AI specifically, distinguish three tiers: **demo feasible** (controlled example) · **proof-of-concept (POC) feasible** (limited sample data) · **operationally feasible** (real data, real access, real users, real integrations). **The L3 cut: the gate is graded at the operational tier or it isn't graded at all.**
4. **Viability risk** — does this work for legal, finance, sales, marketing, brand, partner contracts, and unit economics? **Viability also carries operational timeline dependencies** — legal review, contracting, data-sharing approvals, procurement constraints, the budget-approval path, and whether the fixed delivery date is realistic. The common failure: legal or procurement delays eat project time, but the delivery end date doesn't move.

For AI-native opportunities, Deep Theory extends this taxonomy to **six gates** by adding **Model Risk** and **Data / Ethical Risk**. The Wide-level discipline is to know the four and grade with operational dimensions; the L3 specialist runs all six.

![The four Wide-level risk gates — value, usability, feasibility, viability — extended to six for AI-native opportunities by adding model risk and data/ethical risk](diagrams/risk-gates-four-to-six.svg)

For each opportunity, name the *dominant unresolved risk* — the one that, if it fails, kills the bet — and design the cheapest test that resolves it within 1–2 weeks. Define the pass/fail threshold *before* running the test. **Value risk demands user interviews. Feasibility risk demands a technical spike. Viability risk demands a finance / legal conversation.** The tag tells you which discovery activity actually de-risks the bet.

*4. → Position the opportunity — then right-size the discovery to the engagement.* An opportunity that clears the gates next needs a strategic position — commodity vs novel: build it, buy it, or consume it. Using Wardley evolution stages:

- **Novel (Genesis)** — uncertain, expensive, high failure rate, breakthrough potential. Move: build, accept risk. 2026 examples: fully autonomous multi-agent operations, AI-native operating models.
- **Custom Built** — emerging understanding, some successful implementations, customisation required. Move: build where differentiation is critical. 2026: domain-specific retrieval-augmented generation (RAG), eval infrastructure tied to specific outcomes, agent orchestration for novel workflows.
- **Product** — standardisation, multiple vendors, market competition. Move: buy or configure; compete on fit. 2026: agent frameworks, vector databases, eval platforms.
- **Commodity** — fully standardised, interchangeable, price-driven. Move: consume; don't build. 2026: frontier LLM inference, embeddings, basic transcription.

The L2 cut is recognising the categories; the L3 cut is **acting on them** — refusing to fund a custom build for a commodity component, refusing to consume a vendor offering for a differentiating component, re-evaluating quarterly.

![The four Wardley evolution stages for commodity-vs-novel positioning — Novel/Genesis (build, accept risk), Custom Built (build where differentiating), Product (buy or configure), Commodity (consume, don't build) — each with its 2026 examples; the L3 move is acting on the category, re-evaluating quarterly](diagrams/commodity-novel-stages.svg)

**Right-sizing it — the floor scales differently from the ceiling.** Not every engagement can carry the full shape, so you right-size on purpose. The full L3 shape is right for strategic, high-risk, AI-heavy, regulated, or long-running engagements. **It is too heavy for short fixed-scope projects unless deliberately lightened.** *The floor is non-negotiable; the ceiling scales with project size, risk, and resources.*

| Tier | Typical duration | Mandatory floor | What scales up |
|---|---|---|---|
| **Short fixed-scope** | ≤ 6 weeks | One-page brief: problem, value hypothesis with blind spots, four-gate scan with binding gate, Responsible-AI one-liner, no-AI baseline | Skip industry context pack; skip full Decision Memory ceremony; defer continuous-discovery loop |
| **Medium** | 1–3 months | Above + Decision Memory for binding decisions + a periodic discovery checkpoint (every ~2 weeks) | Lightweight context pack |
| **Long-term** | 3+ months | Above + full six-gate evaluation + named refresh cadence + industry context pack with named owner | Full forward-deployed prototype if budget allows |
| **Product / platform partnership** | Ongoing | Above + telemetry-driven continuous discovery + cross-engagement Decision-Memory retrieval | The full L3 stack |

What you lighten gets **named in a Decision Memory entry** — never silently skipped, never silently re-introduced.

*5. → Tell the story — then turn the room into a recorded decision.* A right-sized, gated, positioned opportunity still has to *land* with sponsors before anyone commits to it. AI fluency makes this both easier and more dangerous — polish gets mistaken for substance. Minimum communication payload: one-line vision · single value hypothesis · one before/after narrative. By 2026, storytelling is a top leadership skill precisely because AI has commoditised the surrounding artefacts; conviction, clarity, and the human voice are what's left to differentiate on.

**Recording the decision.** The story landing is not the same as the room agreeing. **Consensus is a Decision Memory entry, not a feeling** — the room going quiet is not agreement. The L3 move on a contested opportunity: frame the disagreement against the four risk gates (most disagreements collapse once the question becomes *"are we disagreeing about value, usability, feasibility, or viability?"*) → surface the binding constraint (what evidence would change the answer?) → capture the agreement (a Decision Memory entry naming who agreed, what was deferred, what triggers reopening, named downstream consumers).

*6. → Advise through delivery — the consultant's role after handoff.* A locked decision and the handoff to PROD/BA are not the end of the Consulting/SME engagement on long programmes. The L3 cut is that Consulting/SME stays *named, scheduled, and lightweight* through delivery, with three recurring duties:

- **Production-signal monitoring** — eval drift, hallucination rate, support-volume spikes, and agent-trace anomalies surface candidate re-opens of the brief; the consultant frames whether the signal warrants a refresh or a no-op.
- **Scope-drift detection** — when delivery learns that one part of the brief is wrong (the ROI sensitivity doesn't hold; the binding gate moved), the consultant updates the brief and writes the superseding Decision Memory entry — not the delivery lead, not the PM.
- **Stage-gate advisory** — at funding / promotion / decommission decisions, the consultant re-reads the brief against current evidence and recommends pursue / pivot / drop in writing. The recommendation is itself a Decision Memory entry.

**The point:** Discovery is a six-step procedure you run in order, and each step hands the next something to stand on — skip one and the next has nothing solid under it. Right-size the weight to the engagement, and write down whatever you chose to lighten.

##### Block 6 — Anti-patterns visible to other roles
*Not a sequence — a checklist. Each item below is a skim-and-match: spot it in a brief, trace it to the principle it violates above, and use the push-back question.*

These are patterns to call out constructively when you see them. Each maps to a specific failure of the principles above.

- **The *"AI told us this is a great opportunity"* pitch** — no risk gates evaluated, no source triangulation, no risk section. Push back with: *"which of the four gates is this strongest on, which is weakest, and what's the cheapest test for the weakest one?"*
- **Discovery as deliverable theatre** — a polished deck that would be hard to reuse and keep updated, no underlying artefacts, no Decision Memory. Push back with: *"where's the queryable artefact behind this slide?"*
- **SMEs hoarding context in their heads** — *"go talk to Tim"* is not a context pack. Push back with: *"if Tim's on holiday, can we still answer this?"*
- **Skipping discovery entirely because *"we already know what to build."*** Push back with: *"what's the value hypothesis we'd be wrong about, and what would tell us we're wrong?"*
- **Letting AI choose the problem** — problem selection is a human call; AI can rank the options, not own the decision to pursue one. Push back with: *"who decided this is worth solving, and what alternatives were considered?"*
- **ROI bullets that grade *activity* (queries answered) instead of *business outcome* (cost saved, revenue moved, risk lowered).** Push back with: *"what's the eval-shaped version of this number?"*
- **Vertical-only or horizontal-only SME staffing.** Push back with: *"which type of SME is missing from this brief?"*
- **Token consumption or adoption rate cited as success.** Push back with: *"if usage doubled tomorrow, what business outcome moves?"*
- **No no-AI baseline named.** Push back with: *"what's the no-AI version, and why is it worse?"*
- **The Responsible-AI section is a paragraph of generalities, not opportunity-specific risks.** Push back with: *"what specifically about this opportunity creates bias / contestability / traceability risk?"*
- **One-size-fits-all discovery.** Push back with: *"is the discovery weight matched to the engagement size, and what was deliberately lightened?"*
- **Demo feasible mistaken for operationally feasible.** Push back with: *"which tier — demo, POC, or operationally feasible — was the feasibility verdict made on, and what were the conditions?"*
- **Change management out of scope, adoption assumed.** Push back with: *"who owns adoption after delivery, what's the training plan, and is that role funded?"*

**The point:** These are the tells of a weak brief. Match the pattern, trace it to the principle it breaks, and use the specific push-back question — not a vague "this doesn't feel right."

#### Anti-Patterns

*Author-side patterns — what to avoid when you produce a brief. For patterns to call out in **others'** briefs (with push-back questions), see Block 6 above.*

- Trusting a single AI synthesis pass as *"the research"* → fluent output ships unchallenged, and the wrong frame spreads to every stage downstream.
- Producing opportunity briefs without an explicit value hypothesis → there's no claim to prove wrong, so the team ships the spec instead of the outcome.
- Shipping an opportunity brief with no Responsible-AI section → bias, contestability, and traceability surface at the security stage, where they're expensive to unwind.
- Mistaking activity (many opportunities surfaced) for insight (one opportunity worth pursuing) → calendar burns on triage with no bet actually placed.
- Skipping the *"where AI should NOT be applied"* call during discovery → the costly misfit is discovered in build, not in framing.
- Treating stakeholder agreement as captured because the meeting ended quietly → no Decision Memory entry, and the "consensus" evaporates the moment the question resurfaces.
- Picking a strategy framework by default (whatever's in the deck library) rather than by fit → the frame fits the deck, not the problem in front of you.

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- Explain why discovery is an explicit, **always-on** stage in an L3 SDLC, distinguish a **vertical** from a **horizontal SME**, and name where AI runs the breadth pass versus where the human owns the call.
- Name an opportunity with both a business and a technology lens, choosing between named strategy frames (JTBD, Working Backwards, Playing to Win, Blue Ocean, Wardley) by fit to the problem.
- Reproduce a thin version of the role's outputs — opportunity brief, value hypothesis, ROI hypothesis tied to a business outcome — with AI on a team that has no consultant, and name the downstream stages that consume each.
- Identify the Responsible-AI risks a brief must name, and push back specifically when one lacks a value hypothesis, source trail, Responsible-AI section, or no-AI baseline.
- Pressure-test an opportunity through the four risk gates — naming the load-bearing one — tell eval-shaped from adoption-shaped metrics, and grade feasibility at the *demo / POC / operational* tier rather than the wrong one.
- Position an opportunity commodity-versus-novel with the right build / buy / consume move, right-size the discovery weight to the engagement, and move a contested call to a Decision Memory entry using the gates as shared vocabulary.
- Recognise the weak-brief anti-patterns in a real team and call them out with the specific push-back question.

![Recap of the Consulting/SME Wide Theory — the mental model (discovery is the gateway of the SDLC; frame it as a reusable asset of brief, context pack, and Decision Memory, not a slide deck) plus the module's key messages](diagrams/wide-theory-recap.svg)

---
