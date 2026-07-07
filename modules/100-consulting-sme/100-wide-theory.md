### 1.1 — Wide Theory

#### Why this matters for you

Two teams ship the same AI feature.

One team spends a week up front. They turn "customers want smarter search" into a one-page brief. The brief has a value hypothesis, a kill-risk, and a baseline without AI.

The other team starts building straight away. The team says, "we already know what to build."

Six months later, the first team is improving a product that moves a business number. The second team shipped fluent output that people ignore.

That week up front is Consulting/SME work.

It is discovery at the front of the SDLC. It frames what is worth building before a backlog exists.

Most teams lack a full-time consultant or subject-matter expert. Someone still has to produce the artefacts this role produces. AI now puts a thin version within reach of every role.

Use this section even if your job title is different:

- If your team lacks a consultant, you can run an AI-assisted discovery pass yourself.
- You can create an opportunity brief, a thin industry context pack, and a value hypothesis with risk gates.
- You can read a brief as a thing to test, extend, or rewrite.
- You can push back upstream with specific words: risk gates, value hypothesis, commodity versus novel, baseline without AI.

If your team has a consultant or SME, this section still helps. You learn what a good brief looks like. You also learn which decisions stay human-owned, regardless of who runs the prompt.

As of 2026, AI adoption is broad, while production value still lags. Stanford's *AI Index 2026* reports that 88% of organisations use AI. It also reports agent deployment in the single digits. Deloitte's *State of AI in the Enterprise* from January 2026 finds that only 25% have moved 40% or more of their AI pilots into production.

The bottleneck is problem framing and execution. The model is rarely the only issue.

![AI adoption is broad while production value lags — 88% of organisations use AI and agent deployment sits in the single digits (Stanford AI Index 2026), yet only 25% have moved 40% or more of their AI pilots into production (Deloitte, State of AI in the Enterprise, January 2026); the bottleneck is problem framing and execution, not the model](diagrams/ai-adoption-production-gap-stats.svg)

> **Optional on-ramp for managers:** [The EPAM AI RUN — Gen AI Introduction for AMs & BDMs course](https://kb.epam.com/pages/viewpage.action?pageId=2812808369&spaceKey=EPMGPT&title=Curriculum%2BAI%2BRUN%2BGen%2BAI%2BIntroduction%2Bfor%2BAMs%2BBDMs) is useful extra study for managerial roles with beginner-level AI experience. It covers practical GenAI katas for non-technical specialists, EPAM GenAI services, and vibe coding with Lovable and Claude Code.

#### Goal

Equip every learner to:

- name what Consulting/SME contributes to L3 AI delivery;
- tell strong discovery from weak discovery on a real brief;
- work with consultants and SMEs when their output feeds your work.

#### Time

~50 min.

#### Audience

Everyone outside Consulting/SME specialization:

- engineers;
- QAs;
- designers;
- PMs and BAs;
- architects;
- data roles;
- infrastructure and operations roles;
- security roles;
- management roles.

#### Prerequisites

Complete these first:

- **Onboarding**;
- **AI-Native SDLC Fundamentals**.

#### Must cover

> **Discovery is the gateway to the SDLC. A problem that enters badly here damages every downstream stage. Later AI excellence cannot buy back skipped framing.**

This section must cover:

- **Where Consulting/SME creates value** — discovery is the SDLC gateway. Keep it always-on and grounded in the right expertise.
- **Strategy lenses** — name the opportunity with both a business lens and a technology lens.
- **The collaboration model** — turn inputs into repo artefacts that downstream stages consume.
- **Delivery boundaries and Responsible AI** — name the constraints and human-owned decisions at discovery time.
- **Ways of working** — run the six-step discovery procedure and right-size it to the engagement.
- **Anti-patterns** — spot weak briefs and ask the specific push-back question.

#### The big picture

Consulting and SME work is the front door of the SDLC.

It turns vague business intent into a decision:

- what is worth building;
- who it helps;
- which evidence supports the bet;
- which risk could kill the bet.

The deliverable is an **opportunity brief**.

An opportunity brief is a one-page, version-controlled artefact. It carries:

- a value hypothesis;
- an ROI hypothesis;
- a risk read;
- the context that Product/BA, Design, and Architecture need.

At L3, that brief becomes an asset. The context behind it and the decisions that shaped it also become assets. They compound across engagements instead of decaying in slide decks.

The hard part is judgment.

AI can produce fluent discovery text cheaply. Fluent text can still be wrong. The surviving skill is knowing which judgments stay human, which risk matters, and how to keep AI breadth passes honest.

The six blocks below follow that run order.

#### Key messages

- Discovery is where work enters the SDLC.
- Bad entry framing damages every downstream stage.
- AI explores problems. Humans choose which problem to pursue.
- The L3 Consulting/SME superpower is shared reusable context.
- Continuous Discovery keeps the opportunity backlog alive with production signal.
- The four Wide risk gates are value, usability, feasibility, and viability.
- Consensus becomes useful when it becomes a Decision Memory entry.
- A framed opportunity matters when it becomes a repo artefact that a named downstream stage consumes.
- Eval-shaped metrics measure value. Adoption-shaped metrics measure usage.
- Vertical and horizontal SMEs see different failure modes.
- Responsible AI starts in discovery.
- A real opportunity uses two lenses: business and technology.
- Commodity versus novel decides what to build, buy, or consume.
- A weak brief has visible tells. Match the tell to the broken principle and ask the push-back question.

---

#### Structure

Each block starts with the mental model, then gives the working rule.

##### Block 1 — Role context and where Consulting/SME creates value in L3

The thread: discovery is the gateway, so the team keeps it alive. It then grounds the work in the right SMEs, triages scarce SME time, codifies context, and lets AI run breadth while humans keep the call.

Discovery is the gateway.

That means the first decision matters more than it looks. A team can build well and still build the wrong thing. A team can pass technical checks and still miss the business outcome.

The Consulting/SME role protects that gateway.

###### 1. Discovery turns ambiguity into commitments

Discovery is the first stage where ambiguity becomes a commitment.

It answers:

- What problem is worth solving?
- For whom?
- On what value hypothesis?
- Against which risks?

A team can have strong architecture and still ship the wrong product. A team can have a strong eval suite and still move the wrong metric. This happens when discovery failed to test the value hypothesis or ROI hypothesis.

The rule is simple:

> Enter badly here, and every downstream stage inherits the damage.

###### 2. Continuous Discovery is the L3 marker

A bad frame spreads. So the team checks the gateway more than once.

That is where maturity changes.

| Level | Discovery pattern | Common failure |
|---|---|---|
| **L1 — Ad hoc** | Research happens occasionally. | It validates a decision already made. |
| **L2 — Project-based** | A dedicated research phase starts each initiative. | Outputs go stale once the build starts. |
| **L3 — Continuous** | Weekly user contact and production signal feed the backlog. | Weak triage turns live signal into constant churn. |

At L3, the opportunity backlog is alive. It changes when customers behave differently, tickets shift, evals drift, or agent traces show a new problem.

![Discovery maturity progression from L1 ad-hoc research, to L2 project-based phases whose outputs go stale, to L3 continuous always-on discovery refreshed by production signal](diagrams/discovery-maturity-levels.svg)

###### 3. Vertical and horizontal SMEs see different risks

Always-on discovery needs the right expertise.

That expertise comes in two forms.

| SME type | What they know | What they catch |
|---|---|---|
| **Vertical SME** | One industry: banking, pharma, retail, telco, insurance. | Regulatory context, operating reality, industry value drivers. |
| **Horizontal SME** | One discipline across industries: HR, legal, finance, supply chain. | Reusable patterns, common process failures, cross-industry constraints. |

A banking SME may catch the edge case hidden inside a good metric. The model may show 97% accuracy, but the missed 3% are the cases a regulator audits. The first production miss can turn a metric win into a compliance incident.

A finance SME may catch a reusable control pattern that appears across industries.

A strong brief usually consults both. A vertical-only brief may be domain-accurate but technically unsafe. A horizontal-only brief may be technically clean and aimed at the wrong problem.

When the brief names one type, the missing type becomes a known blind spot.

![Vertical SMEs know an industry such as banking or pharma; horizontal SMEs know a cross-industry discipline such as HR or finance; consulting only one type leaves a known blind spot](diagrams/sme-vertical-horizontal.svg)

###### 4. SME time needs triage

The ideal is both SME types. Delivery reality is tighter.

The deepest people are busy. Calendars are limited. The L3 move is to triage SME time on purpose.

| Risk level | SME coverage | Required record |
|---|---|---|
| High-risk brief: regulated domain, novel tech, high-value unfamiliar segment | Use both SME types. | Record the SME coverage and core concerns. |
| Lower-risk brief | One SME type may be enough. | Name the missing type as a blind spot. |
| Unclear risk | Start with one type, then escalate if a gate stays weak. | Capture the escalation rule in Decision Memory. |

The triage call itself belongs in Decision Memory.

###### 5. The SME becomes a platform

The role is shifting.

The old SME was often "the person who knows." The L3 SME becomes the source of reusable context that agents and teams can use.

Useful SME knowledge now appears as:

- an industry context pack;
- annotated examples that calibrate model output;
- decision rules for recurring edge cases;
- a role-agent spec that runs the discovery loop in the SME's style.

The SME keeps authority. The knowledge also works when the SME is away.

###### 6. Forward Deployed Engineering closes the gap

The same pressure also narrows the gap between business knowledge and delivery.

A **Forward Deployed Engineer (FDE)** is an engineer embedded close to the customer. The FDE builds, deploys, and iterates with the customer. The pattern started at Palantir and is now common in enterprise AI work, including Anthropic, OpenAI, and major consulting firms.

The useful lesson for this module:

> Business framing and technical delivery now meet earlier.

The brief should help that meeting happen.

###### 7. Where AI helps in discovery

AI earns its place when the work is broad.

It helps with aggregation, clustering, lookup, and first-pass synthesis. The human then calibrates what matters.

On EPAM engagements, those breadth passes run through **DIAL**, EPAM's governed AI gateway. That keeps prompts and source material inside the approved perimeter while humans keep the judgment call.

| Activity | What AI can do | What the human calibrates |
|---|---|---|
| **User insights analysis** | Cluster interviews, support tickets, NPS verbatims, product signals, and usage patterns. | Which patterns reflect real user needs and which are noise. |
| **Competitor analysis** | Scan features, positioning, pricing, and visible strengths or weaknesses. | Which threats are credible for this opportunity. |
| **Reference analysis** | Review analogous solutions, industry examples, and known patterns. | Which precedents transfer to this context. |

These activities connect to the Wide katas:

- User insights and competitor analysis appear in Kata K 1.W.3.
- Reference analysis appears in the market scan in Kata K 1.W.2.
- The industry context pack keeps the reference analysis as a named field.

The same pattern covers supporting work:

- multi-source aggregation;
- research synthesis;
- opportunity mapping;
- prior-art lookup;
- framing assistance;
- ROI-hypothesis drafting;
- stakeholder pre-read drafting.

###### 8. Where humans keep the call

AI can explore options. It should stay out of final accountability.

Humans keep these decisions:

- problem selection;
- ambiguous go / pause / stop decisions;
- ethical boundaries;
- stakeholder commitments;
- trust-building;
- the call on whether fluent output is accurate output.

![Where AI adds value in discovery — breadth passes such as user-insight clustering, competitor scan, aggregation, and synthesis — versus the human-owned decisions: problem selection, ambiguous gate decisions, ethics, stakeholder trust, and telling fluent output from accurate](diagrams/discovery-ai-human-split.svg)

**The point:** Discovery is the gate the rest of the SDLC inherits. Keep it alive, ground it in both SME types when risk demands it, and let AI run breadth passes while humans keep problem selection and gate decisions.

---

##### Block 2 — Strategy lenses

The thread: first choose where the business win sits. Then check whether the technology can reach that win this year, at the right cost.

A good discovery brief uses two lenses.

The **business lens** asks where the win is. The **technology lens** asks whether the win is reachable this year and at what cost.

A one-lens brief is shallow. It either says what the business wants without checking feasibility, or it says what technology can do without proving business value.

###### 1. Business-strategy frames

Choose the frame that fits the problem. Avoid defaulting to the framework already sitting in the deck library.

| Frame | Use it when | What it forces |
|---|---|---|
| **Jobs to be Done (JTBD) / Outcome-Driven Innovation** | You need to understand what users are trying to accomplish. | Segment by the decision AI replaces, who owns it today, and the cost of errors. |
| **Working Backwards / PR-FAQ** | The opportunity needs sharper customer value. | Write the press release and FAQ before any build. |
| **Playing to Win** | The strategy needs explicit choices. | Answer aspiration, where to play, how to win, capabilities, and management systems. |
| **Blue Ocean Strategy** | AI changes the cost of an attribute and reshapes competition. | Look for shifts in what customers value and what can be removed, reduced, raised, or created. |

For AI work, JTBD has a special edge.

Segment by the decision the AI changes:

- standardised logic;
- contested logic;
- exploratory synthesis.

Each category needs different oversight.

###### 2. Technology-strategy frames

The technology lens checks reach and cost.

Use four frames.

| Frame | Question |
|---|---|
| **Technology range** | Can the problem be solved with a baseline without AI, classical ML, predictive ML, generative AI, agentic AI, or multi-agent work? |
| **Build vs buy vs consume** | Which parts differentiate, which parts are productised, and which parts are commodity? |
| **Wardley Mapping** | Where does each component sit: Genesis, Custom-Built, Product, or Commodity? |
| **Cost trajectory** | Has the cost changed enough to change the decision? |

Wardley Mapping is the spine for the technology lens.

Plot each component by:

- visibility: user-facing to infrastructure;
- evolution: Genesis → Custom-Built → Product → Commodity.

The 2026 pattern:

- Frontier LLM APIs are moving toward commodity.
- Context engineering and evals sit between Custom-Built and Product.
- Agent orchestration is moving from Genesis into Custom-Built.

The rule:

> Build novel parts. Buy or configure productised parts. Consume commodity parts.

Cost changes matter too. Frontier-model inference cost per token has fallen sharply since 2023, tracking major provider API price cuts. A build-vs-buy decision based on last year's prices may already be stale.

###### 3. Choose both lenses deliberately

Vertical SMEs often lean toward the business lens. Horizontal SMEs often lean toward the technology lens.

A strong L3 brief uses both before it names the opportunity.

If only one lens was used, the brief should say which lens is missing and what risk that creates.

![The two discovery lenses side by side — a business lens (JTBD, Working Backwards, Playing to Win, Blue Ocean) for where to play and how to win, and a technology lens (technology range, build/buy/consume, Wardley mapping, cost trajectory) for whether the win is reachable this year and at what cost; a strong brief uses both and names the missing one](diagrams/strategy-lenses-business-tech.svg)

**The point:** Name a real opportunity with two lenses: business value and technical reach. One lens alone is a shallow brief.

---

##### Block 3 — Collaboration model

The thread: discovery takes in signals, turns them into repo artefacts, then hands each artefact to a named downstream stage with a known failure mode.

A framed opportunity matters when it moves.

The collaboration model is the movement chain:

1. take in inputs;
2. turn them into repo artefacts;
3. hand each artefact to a named downstream stage;
4. know the failure when the handoff is thin.

###### 1. Inputs Consulting/SME expects

The role starts with signals from several places:

- client and business context;
- business goals;
- market signals;
- prior delivery learnings;
- production signal from live systems;
- telemetry;
- eval results;
- support volume;
- NPS;
- churn cohorts;
- agent traces.

Production signal is the L3 input many L2 teams miss.

Discovery without production signal describes an idealised customer. Real customers behave in production.

###### 2. Outputs Consulting/SME produces

Those inputs become repo artefacts.

| Artefact | What it contains | Why it matters |
|---|---|---|
| **Opportunity brief** | Problem, segment, value hypothesis, ROI hypothesis, four-gate risk evaluation, Responsible-AI section, commodity-versus-novel position. | This is the canonical downstream input. |
| **Problem framing** | What is being solved, in customer language, plus explicit scope boundaries. | It prevents solutions to vague problems. |
| **Value hypothesis** | A falsifiable claim. | It tells the team what would prove the bet wrong. |
| **ROI hypothesis** | Financial expression of the value hypothesis: magnitude, horizon, and sensitivity assumptions. | It connects the idea to business outcomes. |
| **Decision Memory** | Significant decisions with context, alternatives, decision, rationale, confidence, downstream consumers, and supersession links. | It keeps consensus durable. |
| **Industry Context Pack** | Regulatory map, workflows, KPIs, terminology, integration map, failure modes, and recent customer research. | It gives agents and teammates reusable domain context. |
| **Role-agent** | A native-format Skill or sub-agent that runs the discovery loop. | It turns the SME approach into a runnable asset. |

Use this value-hypothesis shape:

> For [segment], we believe that [solution] will move [outcome] by [amount] within [horizon] because [mechanism]. We will know we are wrong if [signal].

The final clause matters. It makes the claim testable.

For Decision Memory, use one `decision-NNN.md` file per significant call. The template lives at `./modules/100-consulting-sme/decision-NNN-template.md`.

When AI drafts a Decision Memory entry, the draft must include:

- the rationale;
- the rejected alternative;
- the named downstream consumers.

A decision-only record is too thin.

###### 3. Keep knowledge in artefacts

The test is simple:

> A teammate can recover the context from the repo.

Strong version:

- `opportunity-brief.md` exists;
- the context pack exists;
- Decision Memory entries exist;
- downstream roles can link to them.

Weak version:

- the team ran a workshop;
- people remember the context;
- the deck is the only source;
- a teammate needs a meeting to recover the reasoning.

The deck can be a view. The repo artefacts are the source of truth.

###### 4. Connect discovery to downstream stages

Each downstream stage consumes a specific slice.

A **binding gate** is the risk gate that can kill the bet if it fails. A binding-gate verdict names that gate and the evidence still needed to clear it.

| Downstream stage | Consumes | Failure when thin |
|---|---|---|
| **Product / BA** | Value hypothesis and ROI hypothesis. | The team ships the spec instead of the outcome. |
| **Design** | Target segment and binding-gate verdict. | Usability assumptions surface late in testing. |
| **Architecture** | Commodity-versus-novel framing and baseline without AI. | Options cannot answer why the AI path is better. |
| **Delivery & Management** | Decision Memory and opportunity backlog. | Portfolio decisions follow the loudest voice instead of recorded rationale. |

The common failure is a slide deck thrown over the wall. Product/BA then has to rediscover the opportunity from scratch.

The L3 fix is artefact-first handoff.

![How the opportunity brief feeds four downstream stages — PROD/BA, Design, Architecture, and Delivery — each consuming a specific slice with a named failure when that slice is thin](diagrams/downstream-consumers.svg)

**The point:** A framed opportunity counts when it becomes a repo artefact a named downstream stage consumes. If context recovery needs a meeting, the artefact is still missing.

---

##### Block 4 — Delivery boundaries and Responsible AI

The thread: name the external limits first. Then name the Responsible-AI risks, the risks introduced by AI-assisted discovery, and the decisions that stay human-owned.

The brief carries the limits the opportunity must live inside.

Those limits belong in discovery because discovery choices create many downstream risks.

###### 1. Name the external constraints

Every opportunity inherits a constraint envelope.

For EU and AI-related projects, name at least:

| Constraint | What the brief should answer |
|---|---|
| **Client confidentiality and IP boundaries** | Which training data, prompts, outputs, and traces can leave which environments? |
| **Regulatory context** | Which rules apply: GDPR, EU AI Act, sectoral rules, or client policy? |
| **EU AI Act risk tier** | Is the use prohibited, high-risk, limited-risk, or minimal-risk? |

A brief that skips the risk tier is missing a load-bearing constraint.

###### 2. Responsible AI starts in discovery

External constraints come from policy and regulation. Responsible AI is the constraint discovery places on the opportunity itself.

By deployment review, the major design choices may already be expensive to unwind. So the brief names the Responsible-AI risks early.

For this opportunity, name risks in these areas:

- bias amplification;
- contestability;
- traceability of training data;
- environmental cost;
- displacement risk.

A generic compliance paragraph fails this section. The brief needs opportunity-specific risks and named mitigations.

![The Responsible AI frames discovery must name early: bias, contestability, traceability, environmental cost, and displacement, plus the decision boundaries that stay human-owned](diagrams/discovery-responsible-ai-risks.svg)

###### 3. AI also changes the discovery process risk

AI can make discovery faster. It can also make weak discovery look polished.

| Process risk | What happens | Mitigation |
|---|---|---|
| **Confirmation bias** | Fluent synthesis confirms what the team wanted to hear. | Run a "what would contradict this finding?" pass. |
| **Shallow framing** | AI fills a thin problem statement with plausible content. | Frame the problem before AI assistance. |
| **Anchoring on the first surfaced option** | The first plausible opportunity becomes the reference. | Generate three alternatives before evaluating any. |
| **Provenance collapse** | Each summary strips away more source detail. | Attach a verbatim source quote to every claim. |

![The four risks of running discovery with AI in the loop — confirmation bias, shallow framing, anchoring on the first opportunity, and provenance collapse — each paired with its mitigation](diagrams/discovery-process-risks.svg)

###### 4. Keep final decision boundaries human-owned

All these process risks point to the same floor.

Some decisions need human accountability:

- problem selection;
- ethical go / pause / stop calls;
- scope;
- stakeholder commitments.

These decisions need context, trust, and accountability. They stay with people.

**The point:** The brief carries opportunity limits and process limits. Responsible-AI risks are discovery concerns. Problem selection, ethics, scope, and stakeholder commitments stay human-owned.

---

##### Block 5 — Ways of working

The thread: capture the idea, gather evidence, synthesise it, frame the opportunity, measure the claim, gate the risk, position the bet, record the decision, and advise through delivery.

Discovery is a six-step procedure.

Run it in order. Each step gives the next step something solid to stand on.

![The six-step discovery procedure run in order — capture and gather evidence, synthesise and frame, measure and gate, position and right-size, tell and record the decision, advise through delivery](diagrams/discovery-six-steps.svg)

###### Step 1 — Capture the idea and gather evidence

The opportunity backlog is only as good as its intake.

Use three moves.

| Move | What to do | Why it matters |
|---|---|---|
| **Capture** | Give every idea source a named owner and one structured intake path. Attach provenance: who said it, when, and in what context. | Ideas arrive as traceable signals instead of floating bullets. |
| **Deduplicate** | Run an AI-led duplicate check against the existing backlog. Consolidate near-duplicates and flag partial overlaps for SME review. | The same opportunity stops burning calendar under three names. |
| **Triage** | Split ideas into evaluate now, queue with trigger, or drop with rationale. | The next surge of the same idea finds the prior reasoning. |

An idea that survives triage needs evidence.

Keep evidence streams separate at intake:

- customer conversations;
- industry analyst material;
- regulatory updates;
- product-usage signal.

Separate streams preserve disagreement. Disagreement often contains the strategic insight.

###### Step 2 — Synthesise and frame

Synthesis turns raw evidence into findings.

Run four passes:

1. Aggregate raw sources into one accessible repository with provenance preserved.
2. Run three-pass synthesis: themes with quotes, tensions and contradictions, then missing or unrepresented voices.
3. Create source-anchored output where every claim links to a source quote.
4. Ask a domain expert to review the synthesis. Their disagreement is signal.

Findings are still short of an opportunity.

Frame in this order:

1. problem framing;
2. value hypothesis;
3. ROI hypothesis.

The order matters.

Skip problem framing and you get solutions to unclear problems. Skip the value hypothesis and ROI has numbers without mechanism. Skip the ROI hypothesis and the brief becomes a wish list.

###### Step 3 — Measure and gate

A value claim needs a measurement design.

There are two metric types.

| Metric type | Measures | Use it for |
|---|---|---|
| **Eval-shaped metrics** | Whether the system makes the right decisions and moves the named business outcome. | Investment justification. |
| **Adoption-shaped metrics** | Whether people use the tool: tokens, queries, daily active users, satisfaction. | Usage sanity check. |

Eval-shaped metrics use:

- versioned ground truth;
- treatment-and-control comparison;
- sampled human review.

Adoption metrics are useful, but they are weak value claims in AI contexts.

Usage can rise because a feature is ambient. Token use can rise because output is verbose. Satisfaction can rise because the feature is novel.

Both metric types may rise. Eval-shaped metrics justify investment.

![Eval-shaped metrics (versioned ground truth, treatment-and-control, sampled human review) measure whether the system makes the right decisions and moves the business outcome — value; adoption-shaped metrics (tokens, queries, daily active users, satisfaction) measure usage and are systematically biased upward in AI contexts; both rise, only the eval-shaped side justifies investment](diagrams/eval-vs-adoption-metrics.svg)

After measurement design, pressure-test the opportunity at four risk gates.

| Gate | Question | L3 discipline |
|---|---|---|
| **Value risk** | Will the target segment want, use, and pay? Will it move the named outcome? | Name validated evidence, assumptions, unconsulted groups, blind spots, and invalidation signals. |
| **Usability risk** | Can users use it, calibrate trust, and recover from errors? | Include change management: training, funded adoption owner, and behaviour change. |
| **Feasibility risk** | Can engineering build it with available time, skills, technology, and data? | Grade at the operational tier, using real data, access, users, and integrations. |
| **Viability risk** | Can legal, finance, sales, marketing, brand, partner contracts, and unit economics support it? | Include legal review, contracting, procurement, budget approval, and timeline dependencies. |

For AI-native opportunities, Deep Theory extends the four gates to six. It adds:

- **Model Risk** — whether the model behaves reliably under real conditions, including drift, hallucination, brittle prompts, weak evals, and unsafe confidence.
- **Data / Ethical Risk** — whether the data use and human impact are acceptable, including consent, provenance, privacy, bias, contestability, and harm.

Wide-level discipline is to know the four gates and grade them with operational detail. Specialists run all six.

![The four Wide-level risk gates — value, usability, feasibility, viability — extended to six for AI-native opportunities by adding model risk and data/ethical risk](diagrams/risk-gates-four-to-six.svg)

For each opportunity, name the dominant unresolved risk.

This is the **binding gate** from Block 3: the risk gate that kills the bet if it fails.

Then design the cheapest test that resolves it in one to two weeks. Define the pass/fail threshold before the test starts.

Examples:

- Value risk needs user interviews.
- Feasibility risk needs a technical spike.
- Viability risk needs a finance or legal conversation.

###### Step 4 — Position and right-size

A gated opportunity still needs a strategic position.

Use commodity-versus-novel framing.

| Wardley stage | 2026 examples | Move |
|---|---|---|
| **Novel / Genesis** | Fully autonomous multi-agent operations, AI-native operating models. | Build and accept risk. |
| **Custom Built** | Domain-specific RAG, outcome-tied eval infrastructure, agent orchestration for novel workflows. | Build where differentiation matters. |
| **Product** | Agent frameworks, vector databases, eval platforms. | Buy or configure. |
| **Commodity** | Frontier LLM inference, embeddings, basic transcription. | Consume. |

The L2 move is naming the category.

The L3 move is acting on it:

- avoid custom builds for commodity parts;
- avoid commodity consumption for differentiating parts;
- re-evaluate quarterly.

![The four Wardley evolution stages for commodity-vs-novel positioning — Novel/Genesis (build, accept risk), Custom Built (build where differentiating), Product (buy or configure), Commodity (consume, don't build) — each with its 2026 examples; the L3 move is acting on the category, re-evaluating quarterly](diagrams/commodity-novel-stages.svg)

Then right-size discovery to the engagement.

The floor stays firm. The ceiling scales with project size, risk, and resources.

| Tier | Typical duration | Mandatory floor | What scales up |
|---|---|---|---|
| **Short fixed-scope** | ≤ 6 weeks | One-page brief: problem, value hypothesis with blind spots, four-gate scan with binding gate, Responsible-AI one-liner, baseline without AI. | Industry context pack, full Decision Memory ceremony, continuous-discovery loop. |
| **Medium** | 1–3 months | Short-scope floor plus Decision Memory for binding decisions and a discovery checkpoint every ~2 weeks. | Lightweight context pack. |
| **Long-term** | 3+ months | Medium floor plus full six-gate evaluation, named refresh cadence, and industry context pack with named owner. | Forward-deployed prototype if budget allows. |
| **Product / platform partnership** | Ongoing | Long-term floor plus telemetry-driven continuous discovery and cross-engagement Decision Memory retrieval. | Full L3 stack. |

![The four engagement tiers for right-sizing discovery — short fixed-scope, medium, long-term, and product/platform partnership — each tier's mandatory floor builds on the previous tier's floor, while what scales up grows separately with risk and engagement size](diagrams/discovery-engagement-tiers.svg)

When you lighten discovery, write down what changed in Decision Memory.

###### Step 5 — Tell the story and record the decision

A right-sized opportunity still has to land with sponsors.

AI can make the story polished. Polish can be mistaken for substance.

Minimum communication payload:

- one-line vision;
- one value hypothesis;
- one before/after narrative.

By 2026, storytelling is a leadership skill because AI has commoditised many surrounding artefacts. Conviction, clarity, and human judgment still differentiate.

Story landing is different from agreement.

Consensus becomes durable when it becomes a Decision Memory entry.

On a contested opportunity:

1. Frame the disagreement against the four gates.
2. Surface the binding constraint.
3. Name what evidence would change the answer.
4. Capture who agreed, what was deferred, what reopens the call, and who consumes the decision downstream.

###### Step 6 — Advise through delivery

The handoff to Product/BA is the start of a delivery loop, especially on long programmes.

At L3, Consulting/SME stays named, scheduled, and lightweight through delivery.

Three duties remain.

| Duty | What the consultant does |
|---|---|
| **Production-signal monitoring** | Watches eval drift, hallucination rate, support-volume spikes, and agent-trace anomalies. Frames whether the brief needs a refresh. |
| **Scope-drift detection** | Updates the brief when delivery learns that ROI sensitivity, the binding gate, or the target segment changed. Writes the superseding Decision Memory entry. |
| **Stage-gate advisory** | At funding, promotion, or decommission decisions, re-reads the brief against current evidence and recommends pursue, pivot, or drop in writing. |

**The point:** Discovery is a six-step procedure. Run it in order. Right-size the weight to the engagement, and record every deliberate lightening.

---

##### Block 6 — Anti-patterns visible to other roles

The thread: a weak brief leaves visible traces. Match the trace to the broken principle, then ask the precise question that exposes the gap.

A weak brief has tells.

Use this checklist when a brief lands in your inbox. Match the pattern, trace it to the principle above, and ask the push-back question.

| Anti-pattern | What it breaks | Push-back question |
|---|---|---|
| **"AI told us this is a great opportunity"** | Risk gates and source triangulation. | Which gate is strongest, which is weakest, and what is the cheapest test for the weakest one? |
| **Discovery as deliverable theatre** | Artefact-first handoff. | Where is the queryable artefact behind this slide? |
| **SMEs hoarding context in their heads** | Reusable context. | If the SME is away, can the team still answer this? |
| **Building because the team already knows the answer** | Falsifiable framing. | What value hypothesis could prove us wrong? |
| **AI chooses the problem** | Human problem selection. | Who decided this is worth solving, and what alternatives were considered? |
| **ROI grades activity** | Eval-shaped value measurement. | What is the eval-shaped version of this number? |
| **One SME type consulted** | Two-lens risk coverage. | Which SME type is missing from this brief? |
| **Token consumption or adoption rate cited as success** | Value versus usage. | If usage doubled tomorrow, what business outcome moves? |
| **Baseline without AI missing** | Build-vs-buy discipline. | What is the non-AI version, and why is this path better? |
| **Generic Responsible-AI paragraph** | Opportunity-specific risk naming. | What about this opportunity creates bias, contestability, or traceability risk? |
| **One-size-fits-all discovery** | Right-sized discovery. | Is the discovery weight matched to engagement size, and what was deliberately lightened? |
| **Demo feasibility treated as operational feasibility** | Feasibility tiering. | Which tier was graded: demo, POC, or operational? What conditions were used? |
| **Change management left outside the brief** | Usability and adoption ownership. | Who owns adoption after delivery, what training is planned, and is that role funded? |

**The point:** Ask the specific push-back question. A vague "this feels off" is weaker than naming the broken principle.

---

#### Anti-patterns for authors

When you produce a brief, avoid these patterns.

| Author-side pattern | Better move |
|---|---|
| A single AI synthesis pass becomes "the research." | Run contradiction, source, and missing-voice passes. |
| Opportunity brief lacks an explicit value hypothesis. | Write the falsifiable claim and the signal that proves it wrong. |
| Responsible-AI section is missing or generic. | Name opportunity-specific risks and mitigations. |
| Activity counts stand in for insight. | Pick the opportunity worth pursuing and justify it. |
| AI fit is assumed. | Decide where AI belongs and where it should stay out. |
| Stakeholder agreement lives only in a quiet meeting. | Write the Decision Memory entry. |
| Strategy framework is chosen by habit. | Choose the frame that fits the problem. |

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- explain why discovery is an always-on L3 stage;
- distinguish a vertical SME from a horizontal SME;
- name where AI runs breadth passes and where humans own the call;
- name an opportunity with both a business lens and a technology lens;
- choose between JTBD, Working Backwards, Playing to Win, Blue Ocean, and Wardley by fit;
- reproduce a thin opportunity brief with AI support on a team that lacks a consultant;
- write a value hypothesis and an ROI hypothesis tied to a business outcome;
- name which downstream stage consumes each discovery artefact;
- identify Responsible-AI risks a brief must name;
- push back when a brief lacks a value hypothesis, source trail, Responsible-AI section, or baseline without AI;
- pressure-test an opportunity through the four Wide risk gates;
- name the dominant unresolved risk;
- tell eval-shaped metrics from adoption-shaped metrics;
- grade feasibility at demo, POC, or operational tier;
- position an opportunity as commodity or novel;
- choose the build, buy, or consume move;
- right-size discovery to the engagement;
- move a contested call into Decision Memory;
- recognize weak-brief anti-patterns and ask the specific push-back question.

![Recap of the Consulting/SME Wide Theory — the mental model: discovery is the gateway of the SDLC; frame it as a reusable asset of brief, context pack, and Decision Memory instead of slide-deck decay; plus the module's key messages](diagrams/wide-theory-recap.svg)

---
