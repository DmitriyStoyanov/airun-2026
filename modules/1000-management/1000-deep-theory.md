### 1.2 — Deep Theory

#### Why This Matters for You

You signed the proposal's AI-native delivery section in the Wide path — target maturity per phase, adoption metrics with denominators, [AI costs](../000-glossary.md#ai-costs) named as a delivery metric. That section is a commitment a buyer can grade in six months. This is where you make it real. The gap between an L1 team that "uses AI" and an L3 team that runs as an [AI Factory](../000-glossary.md#ai-factory) is not tools — it is whether adoption is run as a measured workstream with owners, gates, and evidence, or as a slide everyone nods at and no one is accountable for.

Three hours here is the difference between a maturity claim you can defend to a programme lead and one that collapses the moment they ask for the artefact behind the score. The Wide path taught you to *recognise* a well-run delivery system; Deep is for the seat that *runs* the adoption programme behind it.

#### Goal

Run an AI-native adoption programme end to end: baseline a team's maturity with evidence, design the operating model and asset governance that hold each gain, define quality and risk gates with real enforcement, instrument adoption and outcome telemetry with denominators, build a [Champion](../000-glossary.md#ai-champion) network with budgeted time, and ship a 90-day adoption plan whose every target carries a falsifiable evidence statement.

#### Time

~180 min. **Intermediate (~90 min) is the mandatory core.** **Advanced (~60 min)** and **Expert (~30 min)** are selective — complete the layer(s) matching how far your team's adoption programme already runs. Rubrics, policy skeletons, and metric specs referenced throughout live in [§2 Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific) so this theory stays concept-dense.

#### Audience

Delivery Manager / Project Manager specialists — the role-holder accountable for one or more teams' delivery commitment, budget, and adoption of working practices. (Wide was for everyone on the team; Deep is for the seat that owns the programme.)

#### Prerequisites

Wide Theory completed — the three levers (Direction / Economics / Conditions), the four maturity dimensions, the three change roles. You also need the Wide proposal pack, or at least its AI-native delivery section, in hand: Deep operationalises what that section committed to.

#### Must Cover

> **An adoption programme is a delivery workstream, not a campaign — at L3 you run it the way you run the project: a measured baseline, a named owner per gate, evidence per target, and a maturity number that moves only when an artefact in version control says it did.**

Deep Theory is one workstream taught at three depths. The pinned principle above is the spine the seven katas execute — baseline (measured) → operating model (named owner per checkpoint) → governance and telemetry (evidence) → champions and the 90-day plan (the workstream made durable). Read the principle first, then read each layer as the part of the workstream it builds.

The Big Picture, before any detail:

The adoption-programme work is not a training rollout. It is the standing system that takes a team from where it sits on the L0–L3 ladder to where the proposal committed it to be, phase by phase, with the evidence to prove each step. The deliverable is concrete: a 90-day adoption plan plus the operating model, asset governance, telemetry, and Champion network underneath it — the thing a delivery lead acts on, not "an adoption strategy deck." The maturity number is an *output* of artefacts that exist, never an input you assert.

What makes it non-trivial is that maturity is a profile across four dimensions scored at team level, not one number; every gain decays without an owner and a gate; "adoption %" with no denominator is a vanity metric; and a Champion network with no budgeted time quietly dies. The hard part is keeping the programme honest under delivery pressure, when the slide is easier to ship than the artefact behind it.

This section covers seven things:

1. A maturity baseline is only as honest as its weakest phase — force at least one evidenced L0/L1, or the baseline is optimism, not measurement.
2. Every SDLC phase needs one named accountable owner per AI checkpoint — "the team owns it" means no one does.
3. Reusable assets compound only with a review cadence *and* a deprecation policy — without a kill-switch, old prompts become noise the next agent cites as truth.
4. A quality or risk gate is only real if it names its enforcement mechanism — CI, review, or signoff — a gate as a wishlist stops nothing.
5. An adoption metric without a denominator is unscorable — define it in sessions, PRs, or stories before you report it.
6. A Champion network without budgeted time is a volunteer rota that dies on the first busy sprint — fund the percentage.
7. Every 90-day target carries a falsifiable evidence statement — an ambitious target with no evidence is a slogan a programme lead will gut.

If you own a team's delivery commitment, this is the depth that lets you *run* the adoption programme — not only recognise the maturity model the Wide proposal named.

#### Key Messages / Ideas

- The adoption programme is a delivery workstream with a baseline, owners, gates, evidence, and a cadence — run it like the project, not like a comms push.
- Maturity is measured, never asserted: a level moves only when a version-controlled artefact backs it. The [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) scores honestly only when the artefacts behind each dimension exist.
- The operating model is the spine — per phase: ritual + cadence + AI checkpoint + one accountable owner — and every governance, telemetry, and Champion decision hangs off it.
- Reusable assets are infrastructure: ownership + review cadence + a deprecation policy, or they rot. Most teams ship the first two and skip the third.
- Telemetry separates real adoption from licence count: an adoption metric needs a denominator and a collection method, an outcome metric needs a baseline, and both need a reviewer and a cadence.
- Champions are an investment line, not a title: budgeted time, a harvest cadence, and recognition — or the network is decorative.
- The 90-day plan is the contract: target maturity per phase, evidence required per target, a biweekly review with 30/60/90 milestones, and an exec readout the **Executive Sponsor** acts on.

#### Structure (Intermediate → Advanced → Expert)

##### Intermediate — AI-native adoption execution (~90 min, mandatory)

Wide named the maturity model and the three levers from the outside; Intermediate is where you *operate* them. You measure the baseline with evidence, then build the operating model that turns "we use AI" into "this phase runs this way, owned by this person." This layer is the mandatory core — without an honest baseline and an operating model with named owners, everything in Advanced and Expert is built on sand.

This layer covers:

- **Maturity baselining as measurement** — scoring L0–L3 across the six SDLC phases with a concrete evidence statement per score, and naming the two weakest phases.
- **The operating model** — per phase: ritual, cadence, AI checkpoint, and a single accountable owner, rendered as a visual.
- **The L0→L3 ladder per dimension, made concrete** — the rubric the baseline scores against and the 90-day plan sets targets on.

**Maturity baselining as measurement, not self-flattery (→ K 10.D.1).** Score the team L0–L3 across all six SDLC phases — intake, plan, build, validate, handoff, learn. For each phase, the score requires a *concrete evidence statement*: the artefact, telemetry line, or repo path that justifies it, scored against the four dimensions from Wide ([AI Capabilities](../000-glossary.md#ai-sdlc-maturity-framework) / Reusability / Performance Tracking / [Daily Active Usage](../000-glossary.md#ai-sdlc-maturity-framework)). Maturity is a *profile*, not one number — a team can be augmented on build and assisted on handoff in the same week. The discipline is to identify the **two weakest phases** as the programme's first targets. The trap this layer kills is the all-"L2" baseline: force at least one honest L0/L1 with evidence behind it, because a baseline with no low score was never measured — it was assumed.

**The operating model: making each phase run a known way (→ K 10.D.2).** A maturity gain that isn't wired into how a phase actually runs decays by the next sprint. The operating model is what makes "build is L2" durable. Per SDLC phase, name four things:

- the **ritual** — the recurring event (refinement, planning, review, retro);
- the **cadence** — how often it runs;
- the **AI checkpoint** — the named point where an agent or AI step participates, and the gate it must pass;
- the **single accountable owner** — one named role, not "the team."

Name the inputs and outputs per phase so handoffs are explicit, then render the model as a visual the team reads at a glance. The trap is "the team owns it" — diffuse accountability. Force one named accountable role per checkpoint, because a checkpoint everyone owns is a checkpoint no one runs, and the gate silently lapses under pressure.

**The L0→L3 ladder per dimension, made concrete.** Bridge from Wide's high-level bands to evidence the specialist can point at. **Reusability:** L1 = prompts in private chat history; L2 = a shared folder; L3 = version-controlled, reviewed, and deprecated assets. **Daily Active Usage:** L3 is not >80% alone — it is >80% *and* cross-checked against artefact-creation and cross-team-consumption rates, so the number can't be gamed by counting logins. **AI Capabilities:** assisted (AI drafts, human types) → augmented (AI handles named sub-tasks with a human gate) → agentic (agents run sub-tasks end to end with documented gates). **Performance Tracking:** none → defined metrics → metrics read in combination. This is the rubric K 10.D.1 scores against and K 10.D.7 sets targets on.

> 🏛 **EPAM perspective.** In an [AI Factory](../000-glossary.md#ai-factory) the baseline and the operating model are not personal artefacts — they live in the shared engagement repo, scored against the **AI-SDLC Maturity Framework** rubric and run against the **Delivery Manager Playbook**, so the programme a delivery lead runs on one engagement seeds the next instead of being re-derived from memory.

##### Advanced — Governance & telemetry (~60 min, selective)

Intermediate got the team running a known way; Advanced makes the gains *durable and visible*. This is the asset governance that stops reusable work rotting, the quality and risk gates that stop bad AI work reaching production, and the telemetry that proves adoption is real rather than asserted.

This layer covers:

- **Asset governance** — ownership, review cadence, and a deprecation kill-switch for Skills, prompts, rule files, and playbooks.
- **Quality & risk gates with enforcement** — required checks, numeric thresholds, an enforcement mechanism, an escalation path, and IP/data-leakage rules per phase.
- **Telemetry with denominators** — adoption and outcome metrics, each with a collection method, a reviewer, and a cadence.

**Asset governance — ownership, review, deprecation (→ K 10.D.3).** Reusable assets are how Reusability climbs from L2 (shared folder) to L3 (codified, reviewed). The asset classes are Skills, prompts, rule files, and playbooks. Each needs a named **owner**, a **review cadence**, and — the part everyone skips — a **deprecation policy** with a kill-switch rule: when an asset is retired, who decides, and where the tombstone lives. The cost of skipping deprecation is concrete: old prompts and stale rule files compound into noise the next agent cites as current truth, and the Reusability dimension stalls at L2 forever. This is the Conditions lever made operational — version control is the location, not a shared drive, because a shared drive is L2 by definition.

**Quality & risk gates with enforcement (→ K 10.D.4).** A gate written as "we'll check quality" stops nothing — bad AI work ships because no system actually blocked it. Per SDLC phase, name the **required checks**, the **eval gates with numeric thresholds** (the DM/PM does not author evals — those come from the PROD/BA eval pack and the QA harness — but gates the release on them), the **escalation path**, and the **IP / data-leakage rules** (which tool tier handles which data class, against the EPAM GenAI policy and the Data Classification Matrix). The discipline that makes a gate real is naming its **enforcement mechanism**: a CI check, a human review, or a signoff. The trap is gates as a wishlist with no mechanism — a gate no system enforces is a hope, not a gate.

**Telemetry — adoption and outcome, with denominators (→ K 10.D.5).** Maturity is measured, not asserted, and "adoption is high" with no denominator is the vanity metric that games itself. Two metric families per phase:

- **Adoption metrics** — is the team using AI? Sessions, AI-assisted PRs, stories with AI-drafted acceptance criteria. Each names what the percentage is *of*.
- **Outcome metrics** — is it paying off? Cycle time, defect-escape rate, cost per feature. Each names a baseline, or you can't show movement.

Each metric names a **collection method** (tool telemetry vs manual), a **reviewer**, and a **cadence**. [AI costs](../000-glossary.md#ai-costs) read off the **Module 800 gateway logs** at team/feature/model granularity — the Economics lever made a live metric, per the **AI Tools Cost Tracking** playbook page. The trap: "adoption %" with no denominator. Define what the percentage is computed against before it is reported, or it games itself and the maturity claim is undefendable.

> 🏛 **EPAM perspective.** The telemetry vocabulary is not invented here — the **AI Adoption Measurement** and **AI Tools Cost Tracking** pages of the **Delivery Manager Playbook** define the adoption and cost metrics, and the Module 800 gateway logs are the canonical AI-costs source the whole course uses for per-feature attribution.

##### Expert — Scaling adoption & the 90-day programme (~30 min, selective)

Advanced made one team's adoption durable and measured; Expert scales it. This is the Champion network that spreads good practice past the person who found it, the 90-day plan that makes the whole programme a falsifiable commitment, and the portfolio-scale governance that keeps maturity comparable across teams.

This layer covers:

- **The Champion network** — identification criteria, an enablement plan, a demo/harvest cadence, recognition, and budgeted protected time.
- **The 90-day adoption plan** — target maturity per phase with a falsifiable evidence statement per target, a review cadence, and an exec readout.
- **Portfolio-scale governance** — a comparable rubric, shared asset libraries, and cost attribution across teams.

**The Champion network — funded, not voluntary (→ K 10.D.6).** Good practice that lives in one person's head never spreads — the Enthusiast lever from Wide, missing in fact even when present on the org chart. A Champion network spreads it: identification criteria (who — high Daily Active Usage + builds reusable assets + teaches), an enablement plan, a **demo/harvest cadence** (champions surface reusable assets; the programme harvests them into the shared repo per the asset-governance policy), and recognition. The non-negotiable is **budgeted protected time** as a percentage — a champion with no time dies on the first busy sprint, and good practice never spreads past the person who found it. One champion per core role at L3.

**The 90-day adoption plan — the contract (→ K 10.D.7).** This is the payload the whole workstream builds toward — the plan a delivery lead runs and a programme lead grades. It carries target maturity per phase by day-90, the **evidence required per target** (the falsifiable statement: *"the build phase reaches L3 when ≥X% of PRs carry an AI-assisted review and the rule file is version-controlled and reviewed in the last 30 days"*), a review cadence (biweekly working reviews + **30/60/90 milestones**), and an **exec readout** the **Executive Sponsor** acts on. The trap is ambitious targets with no evidence — every target gets a falsifiable evidence statement, or it is a slogan that the first review will gut.

**Portfolio-scale governance.** Above one team, the programme needs a comparable maturity rubric across teams so a programme lead can read the portfolio in one view; shared asset libraries that compound across engagements; AI-cost attribution rolled up at portfolio level; and the **Executive Sponsor** as the written-authority backstop when a policy or budget gate blocks more than one team. This is where the three change roles — Enthusiast / Manager / Executive Sponsor — operate at scale rather than on one team, per the **AI Champion Playbook** and the **Delivery Manager Playbook**.

#### Anti-Patterns at Depth

- **The all-L2 baseline.** Every phase scored L2 with no evidence → the baseline is self-flattery, the two real weak phases go unfixed, and the first programme-lead review exposes it. *Done right:* force ≥1 evidenced L0/L1; every score names the artefact behind it.
- **"The team owns it."** An AI checkpoint with diffuse accountability → no one runs it, the gate silently lapses, and the phase drifts back down a level. *Done right:* one named accountable role per checkpoint.
- **Assets with no deprecation policy.** Reusable prompts and rule files accumulate with no kill-switch → old assets compound into noise the next agent cites as truth, and Reusability stalls at L2. *Done right:* owner + review cadence + a deprecation rule with a named decider and a tombstone location.
- **Gates as a wishlist.** A quality gate with a threshold but no enforcement mechanism → bad AI work ships because nothing actually blocked it. *Done right:* every gate names CI, review, or signoff as its mechanism.
- **Adoption % with no denominator.** A headline adoption number nobody can reproduce → the metric games itself and the maturity claim is undefendable. *Done right:* define the denominator (sessions / PRs / stories) and the collection method per metric.
- **Champions as a title.** A named Champion network with no budgeted time → the network is decorative, good practice never spreads, and the Enthusiast lever is missing in fact if not on the org chart. *Done right:* a budgeted protected-time percentage and a harvest cadence per champion.

#### Human-Owned Decisions (non-negotiable)

- **The honest baseline score and which two phases are weakest** — AI drafts the rubric fill from telemetry; the DM/PM owns the call on what the evidence actually proves and where the team really sits.
- **Who is accountable for each AI checkpoint** — naming the owner per phase is an accountability assignment, not a generation task; AI cannot assign accountability to a person.
- **What gets deprecated and when the kill-switch fires** — retiring a shared asset is a judgement about live truth vs accidental cruft that the owner makes, not the model.
- **Whether a gate blocks a release** — the eval informs; the DM/PM owns the go/no-go and signs it. *"The agent recommended it"* is not a defence that survives a review.
- **Champion selection and the protected-time budget** — naming who gets funded time is a resourcing and people call, owned by the manager (the Wide human-owned column: AI Champion designation).
- **The 90-day targets the team commits to** — a stretch target the team can hit vs a fantasy target it will fail is the manager's call against real capacity; AI drafts candidates, the human commits.

#### Real Delivery Examples to Reference

- **An evidenced maturity baseline on the ERP-modernisation engagement** — a 14-person blended team scored across the six SDLC phases, build at L2 with the rule-file repo as evidence, handoff at L1 with "decisions still live in chat" as the honest gap, scored against the **AI-SDLC Maturity Framework** rubric. (Sourceable: AI-SDLC Maturity Framework; fallback case in `artefacts/1000-deep/_fallbacks/`.)
- **An operating model where one phase has a named owner and an AI checkpoint** — the build phase: ritual = sprint, cadence = biweekly, AI checkpoint = an AI-assisted PR review that passes the rule-file lint, owner = the named tech lead — drawn from the **Delivery Manager Playbook** operating-model guidance.
- **An AI-cost telemetry line read off the gateway logs** — cost per feature attributed at team/feature/model granularity from the **Module 800 gateway logs**, the canonical AI-costs source, reviewed weekly per the **AI Tools Cost Tracking** playbook page — the Economics lever as a live metric.
- **A funded Champion network with a harvest cadence** — one champion per core role with a budgeted protected-time percentage and a biweekly demo/harvest into the shared repo, per the **AI Champion Playbook**.

#### Key Messages / Ideas

- Run adoption as a delivery workstream: baseline, owners, gates, evidence, cadence.
- A maturity level moves only when a version-controlled artefact backs it — measured, never asserted.
- The operating model is the spine; one named accountable owner per AI checkpoint.
- Assets are infrastructure: owner + review cadence + deprecation policy, or they rot.
- A metric without a denominator is a vanity number; a gate without an enforcement mechanism is a hope.
- A 90-day target with no falsifiable evidence statement is a slogan.

#### Outcomes

By the end of Deep Theory, the DM/PM specialist can:

- Score a team L0–L3 across the six SDLC phases with a concrete evidence statement per score, and name the two weakest phases. *(backs K 10.D.1)*
- Design a per-phase operating model naming the ritual, cadence, AI checkpoint, and single accountable owner, rendered as a visual. *(backs K 10.D.2)*
- Write an asset-governance policy with ownership, a review cadence, and a deprecation kill-switch rule for Skills / prompts / rule files / playbooks. *(backs K 10.D.3)*
- Define quality and risk gates per phase, each naming a numeric threshold and an enforcement mechanism, with an escalation path and IP/data-leakage rules. *(backs K 10.D.4)*
- Specify an adoption- and outcome-telemetry set per phase, each metric with a denominator, a collection method, a reviewer, and a cadence. *(backs K 10.D.5)*
- Build a Champion network with identification criteria, budgeted protected time, and a harvest cadence. *(backs K 10.D.6)*
- Assemble a 90-day adoption plan with target maturity per phase, a falsifiable evidence statement per target, a review cadence with 30/60/90 milestones, and an exec readout. *(backs K 10.D.7)*
