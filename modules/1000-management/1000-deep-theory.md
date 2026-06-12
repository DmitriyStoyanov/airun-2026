### 1.2 — Deep Theory

#### Why This Matters for You

You signed the proposal's AI-native delivery section in the Wide path — target maturity per phase, adoption metrics with denominators, [AI costs](../000-glossary.md#ai-costs) named as a delivery metric. That section is a commitment a buyer can grade in six months. This is where you make it real. The gap between an L1 team that "uses AI" and an L3 team that runs as an [AI Factory](../000-glossary.md#ai-factory) is not tools. It is *how* adoption is run. Either it runs as a measured workstream — with owners, gates, and evidence — or as a slide everyone agrees with and no one is accountable for.

This is the difference between a maturity claim you can defend to a programme lead and one that collapses the moment they ask for the artefact behind the score. The Wide path taught you to *recognise* a well-run delivery system; Deep is for the person who *runs* the adoption programme behind it.

And you don't need to be technical to run this. You already manage owners, cadences (how often things run), risks, and commitments — this is that same craft, applied to how your team uses AI. The judgement stays yours: the agent drafts, you decide and sign. Your job is to specify and govern the work, not to be replaced by it.

**Monday, start here.** If your team is early — L1, no telemetry yet — don't wait for tooling. Sit with the team for 30 minutes and honestly score one of the six SDLC phases, even with zero evidence. That honest gap is your first target, and everything below builds out from it.

#### Goal

Run an AI-native adoption programme end to end. By the end you can:

- baseline a team's maturity with evidence;
- design the operating model and asset governance that hold each gain;
- define quality and risk gates with real enforcement;
- instrument adoption and outcome telemetry (the usage and outcome data your tools record) with denominators;
- build a [Champion](../000-glossary.md#ai-champion) network with budgeted time;
- ship a 90-day adoption plan whose every target carries a falsifiable evidence statement (one a reviewer could check and prove wrong).

#### Time

The mandatory core is ~40 min (Intermediate); budget ~105 min only if you run all three layers. These budgets include the work of applying each layer to your own team (scoring the baseline, drafting the model, cross-referencing the rubric), not reading alone. **Intermediate (~40 min) is the mandatory core.** **Advanced (~45 min)** and **Expert (~20 min)** are selective — complete the layer(s) matching how far your team's adoption programme already runs. Copy-paste skeletons for every Deep artefact are in [§2 Materials → Deep Prompt Library](1000-materials-links.md#deep-prompt-library-specialists), and the canonical rubric and metric definitions are reached via the LEAP links in [§2 Materials → Internal Knowledge](1000-materials-links.md#internal-knowledge-epam-specific), so this theory stays concept-dense.

#### Audience

Delivery Manager / Project Manager specialists — the role-holder accountable for one or more teams' delivery commitment, budget, and adoption of working practices. (Wide was for everyone on the team; Deep is for the person who owns the programme.)

#### Prerequisites

Wide Theory completed — the three levers (Direction / Economics / Conditions), the five maturity dimensions, the three change roles. You also need the Wide proposal pack, or at least its AI-native delivery section, in hand: Deep operationalises what that section committed to.

#### Must Cover

> **An adoption programme is a delivery workstream, not a campaign — at L3 you run it the way you run the project: a measured baseline, a named owner per gate, evidence per target, and a maturity number that moves only when a version-controlled artefact proves it.**

Deep Theory is one workstream taught at three depths. The pinned principle above is the backbone the seven katas follow — baseline (measured) → operating model (named owner per checkpoint) → governance and telemetry (evidence) → champions and the 90-day plan (the workstream made durable). Read the principle first, then read each layer as the part of the workstream it builds.

![The Deep adoption programme as one workstream spine — katas K 10.D.1 through K 10.D.7 in sequence: baseline (measured), operating model (one owner per checkpoint), the evidence layer of asset governance, gates and telemetry, then champions and the 90-day plan that make the gains durable](diagrams/adoption-workstream-spine.svg)

The Big Picture, before any detail:

The adoption-programme work is not a training rollout. It is the standing system that takes a team from where it sits on the L1–L3 ladder to where the proposal committed it to be, phase by phase, with the evidence to prove each step. The deliverable is concrete: a 90-day adoption plan plus the operating model, asset governance, telemetry, and Champion network underneath it — the thing a delivery lead acts on, not "an adoption strategy deck." You do not assert the maturity number. The artefacts come first, and the number follows from them.

Four things make it hard:

- maturity is a profile across five dimensions scored at team level, not one number;
- every gain decays without an owner and a gate;
- "adoption %" with no denominator is a vanity metric (a number that looks impressive but proves nothing);
- a Champion network with no budgeted time quietly dies.

The hardest part is keeping the programme honest under delivery pressure, when the slide is easier to produce than the artefact behind it.

This section covers eight things:

1. A maturity baseline is only as honest as its weakest phase — force at least one evidenced L1 (At Risk), or the baseline is optimism, not measurement.
2. Every SDLC phase needs one named accountable owner per AI checkpoint — "the team owns it" means no one does.
3. Reusable assets pay off only with a review cadence *and* a deprecation policy — without a kill-switch, old prompts become clutter the next agent treats as truth.
4. A quality or risk gate is only real if it names its enforcement mechanism — CI, review, or signoff — a gate as a wishlist stops nothing.
5. An adoption metric without a denominator — without naming what the percentage is *of* (sessions, PRs, or stories) — is unscorable. Define that base before you report it.
6. A Champion network without budgeted time is a volunteer roster that falls apart on the first busy sprint — fund the percentage.
7. Every 90-day target carries a falsifiable evidence statement — an ambitious target with no evidence is a slogan a programme lead will reject.
8. A maturity gain survives team change only if two things hold: a tool rollout runs pilot → expand → standardise with an exit gate at each stage, and every new joiner is onboarded onto the operating model, the assets, and the gates. Adoption that lives only in current heads is lost the moment the team changes.

If you own a team's delivery commitment, this is the depth that lets you *run* the adoption programme — not only recognise the maturity model the Wide proposal named.

#### Key Messages / Ideas

- The adoption programme is a delivery workstream with a baseline, owners, gates, evidence, and a cadence — run it like the project, not like a comms push.
- Maturity is measured, never asserted: a level moves only when a version-controlled artefact backs it. The [AI-SDLC Maturity Framework](https://leap.epam.com/sp/ai-maturity-program/framework) scores honestly only when the artefacts behind each dimension exist.
- The operating model is the spine — per phase: ritual + cadence + AI checkpoint + one accountable owner — and every governance, telemetry, and Champion decision depends on it.
- Reusable assets are infrastructure: ownership + review cadence + a deprecation policy, or they go stale. Most teams ship the first two and skip the third.
- Telemetry separates real adoption from licence count: an adoption metric needs a denominator and a collection method, an outcome metric needs a baseline, and both need a reviewer and a cadence.
- Champions are an investment line, not a title: budgeted time, a regular cadence to demo and collect their work, and recognition — or the network exists in name only.
- The 90-day plan is the contract: target maturity per phase, evidence required per target, a biweekly review with 30/60/90 milestones, and an exec readout the **Executive Sponsor** acts on.

#### Structure (Intermediate → Advanced → Expert)

##### Intermediate — AI-native adoption execution (~40 min, mandatory)

Wide named the maturity model and the three levers from the outside; Intermediate is where you *operate* them. You measure the baseline with evidence, then build the operating model that turns "we use AI" into "this phase runs this way, owned by this person." This layer is the mandatory core — without an honest baseline and an operating model with named owners, everything in Advanced and Expert rests on nothing solid.

This layer covers:

- **Maturity baselining as measurement** — scoring L1–L3 across the six SDLC phases with a concrete evidence statement per score, and naming the two weakest phases.
- **The operating model** — per phase: ritual, cadence, AI checkpoint, and a single accountable owner, rendered as a visual.
- **The L1→L3 ladder per dimension, made concrete** — the rubric the baseline scores against and the 90-day plan sets targets on.

**Maturity baselining as measurement, not wishful scoring (→ K 10.D.1).** Score the team L1–L3 across all six SDLC phases — intake, plan, build, validate, handoff, learn (a phase not yet using AI is L0). For each phase, the score requires a *concrete evidence statement*: the artefact, telemetry line, or repo path that justifies it, scored against the five dimensions from Wide ([AI Capabilities](../000-glossary.md#ai-sdlc-maturity-framework) / Reusability / AI Champions / Performance Tracking / [Daily Active Usage](../000-glossary.md#ai-sdlc-maturity-framework)). Maturity is a *profile*, not one number — a team can be augmented on build and assisted on handoff in the same week. The discipline is to identify the **two weakest phases** as the programme's first targets. The mistake this layer prevents is the all-"L2" baseline: force at least one honest L1 (or L0) with evidence behind it, because a baseline with no low score was never measured — it was assumed.

![Anatomy of an evidenced maturity baseline — the six SDLC phases scored L1 to L3 (L0 if a phase uses no AI), each score requiring a concrete evidence statement, at least one honest L1 forced, and the two weakest phases named as the programme's first targets](diagrams/maturity-baseline-anatomy.svg)

**The operating model: making each phase run a known way (→ K 10.D.2).** A maturity gain that isn't wired into how a phase actually runs decays by the next sprint. The operating model is what makes "build is L2" durable. Per SDLC phase, name four things:

- the **ritual** — the recurring event (refinement, planning, review, retro);
- the **cadence** — how often it runs;
- the **AI checkpoint** — the named point where an agent or AI step participates, and the gate it must pass;
- the **single accountable owner** — one named role, not "the team."

Name the inputs and outputs per phase so handoffs are explicit, then render the model as a visual the team reads at a glance. The trap is "the team owns it" — diffuse accountability. Force one named accountable role per checkpoint, because a checkpoint everyone owns is a checkpoint no one runs, and the gate silently lapses under pressure.

![Operating-model grid: rows are the six SDLC phases (Intake, Plan, Build, Validate, Handoff, Learn), columns are Ritual, Cadence, AI checkpoint, and Accountable owner; the Build row is worked through (sprint, biweekly, AI-assisted PR review passing the rule-file lint, tech lead) and the other five phase rows are an empty template for the learner to fill](diagrams/operating-model-grid.svg)

*Source: EPAM AI Run program team*

**The L1→L3 ladder per dimension, made concrete.** Bridge from Wide's high-level bands to evidence the specialist can point at — one ladder per dimension:

- **Reusability:** L1 = prompts in private chat history (siloed); L2 = a shared folder, with prompts, rules, and context reused (shared); L3 = assets kept in version control (a system that records every change and who reviewed it), reviewed, and deprecated on a policy (codified).
- **AI Champions:** L1 = sporadic enthusiasts acting without a mandate; L2 = at least one designated champion per team; L3 = all core roles represented in a champions network.
- **Daily Active Usage:** L1 = low, occasional use; L2 = a supermajority (>70% DAU); L3 is not >80% alone — it is >80% *and* cross-checked against artefact-creation and cross-team-consumption rates, so the number can't be gamed by counting logins.
- **AI Capabilities:** assisted (AI drafts, human types) → augmented (AI handles named sub-tasks with a human gate, >50% of core-role deliverables) → agentic (agents run sub-tasks end to end with documented gates).
- **Performance Tracking:** partial, anecdotal evidence → defined metrics measured consistently → governed, with AI cost tracked and metrics read in combination.

![Maturity-ladder rubric: five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, Daily Active Usage) scored across three levels — L1 (At Risk), L2 (Baseline), L3 (Frontier) — with the concept label per cell, e.g. AI Capabilities runs assisted to augmented to agentic, and Daily Active Usage runs low to majority over 70% to prevalent over 80%](diagrams/maturity-ladder-dimensions.svg)

*Source: EPAM AI Run program team*

This is the rubric K 10.D.1 scores against and K 10.D.7 sets targets on. (At L3 the framework adds two more dimensions — Novel Tools and AI Costs.)

> 🏛 **EPAM perspective.** In an [AI Factory](../000-glossary.md#ai-factory) the baseline and the operating model are not personal artefacts — they live in the shared engagement repo, scored against the **AI-SDLC Maturity Framework** rubric and run against the **Delivery Manager Playbook**, so the programme a delivery lead runs on one engagement sets up the next, instead of being rebuilt from memory each time.

##### Advanced — Governance, telemetry & rollout (~45 min, selective)

Intermediate got the team running a known way; Advanced makes the gains *durable and visible* — and able to survive a new tool and a new hire. This is the asset governance that stops reusable work going stale, the quality and risk gates that stop bad AI work reaching production, the telemetry that proves adoption is real rather than asserted, and the rollout and onboarding that keep the gain from fading the moment the team changes.

This layer covers:

- **Asset governance** — ownership, review cadence, and a deprecation kill-switch for Skills, prompts, rule files, and playbooks.
- **Quality & risk gates with enforcement** — required checks, numeric thresholds, an enforcement mechanism, an escalation path, and IP/data-leakage rules per phase.
- **Telemetry with denominators** — adoption and outcome metrics, each with a collection method, a reviewer, and a cadence.
- **Tool rollout & new-joiner onboarding** — sequencing a tool from pilot to standard with an exit gate per stage, and the onboarding path plus maintained artefact that hand a new joiner the operating model, the asset library, and the gate set before they reset the team's maturity.

**Asset governance — ownership, review, deprecation (→ K 10.D.3).** Reusable assets are how Reusability climbs from L2 (shared folder) to L3 (codified, reviewed). The asset classes are Skills, prompts, rule files, and playbooks. Each needs a named **owner**, a **review cadence**, and — the part everyone skips — a **deprecation policy**. The deprecation policy sets the kill-switch rule: when an asset is retired, who decides, and where the retirement record lives (a short note saying what was retired and why). The cost of skipping this is concrete: old prompts and stale rule files pile up into clutter the next agent treats as current truth, and the Reusability dimension stalls at L2 forever. This is the Conditions lever made operational — the assets live in version control, not a shared drive, because a shared drive is L2 by definition.

![The reusable-asset lifecycle with its deprecation kill-switch — created, then in use under a named owner and review cadence, until a trigger (unused 60 days, superseded, or failed review) lets a named decider retire it with a tombstone record; skipping the kill-switch leaves stale clutter the next agent treats as truth](diagrams/asset-deprecation-lifecycle.svg)

**Quality & risk gates with enforcement (→ K 10.D.4).** A gate written as "we'll check quality" stops nothing — bad AI work ships because no system actually blocked it. An *eval* is an automated quality test for AI output. You do not write evals yourself — they come from the PROD/BA eval pack and the QA harness — but you gate the release on them. Per SDLC phase, name four things:

- the **required checks**;
- the **eval gates with numeric thresholds**;
- the **escalation path**;
- the **IP / data-leakage rules** — which tool tier handles which data class, against the EPAM GenAI policy and the Data Classification Matrix.

The discipline that makes a gate real is naming its **enforcement mechanism**: a CI check (an automated gate in the build pipeline that blocks the change if it fails), a human review, or a signoff. The trap is gates as a wishlist with no mechanism — a gate no system enforces is a hope, not a gate.

![Anatomy of a real quality or risk gate — its five named parts (required check, numeric threshold, enforcement mechanism of CI, review or signoff, escalation path, and the IP/data-leakage rule), contrasted with the wishlist gate that names no mechanism and stops nothing](diagrams/quality-gate-anatomy.svg)

**Telemetry — adoption and outcome, with denominators (→ K 10.D.5).** Maturity is measured, not asserted, and "adoption is high" with no denominator is the vanity metric anyone can fake. Two metric families per phase:

- **Adoption metrics** — is the team using AI? Sessions, AI-assisted PRs, stories with AI-drafted acceptance criteria. Each names what the percentage is *of*.
- **Outcome metrics** — is it paying off? Cycle time, defect-escape rate, cost per feature. Each names a baseline, or you can't show movement.

Each metric names a **collection method** (tool telemetry vs manual), a **reviewer**, and a **cadence**. [AI costs](../000-glossary.md#ai-costs) read off the **Module 800 gateway logs** at team/feature/model granularity — the Economics lever made a live metric, per the **AI Tools Cost Tracking** playbook page. The trap: "adoption %" with no denominator. Define what the percentage is computed against before it is reported, or it can be gamed and the maturity claim is undefendable.

![Two telemetry families compared side by side: adoption metrics (answers "is the team using AI?" — sessions, AI-assisted PRs, stories with AI-drafted acceptance criteria; required attribute a denominator) versus outcome metrics (answers "is it paying off?" — cycle time, defect-escape rate, cost per feature; required attribute a baseline), with a shared footer noting that every metric also names a collection method, a reviewer, and a cadence](diagrams/telemetry-adoption-vs-outcome.svg)

*Source: EPAM AI Run program team*

> 🏛 **EPAM perspective.** The telemetry vocabulary is not invented here — the **AI Adoption Measurement** and **AI Tools Cost Tracking** pages of the **Delivery Manager Playbook** define the adoption and cost metrics, and the Module 800 gateway logs are the canonical AI-costs source the whole course uses for per-feature attribution.

**Tool rollout & new-joiner onboarding — adoption that survives team change** (no standalone kata — folded into K 10.D.2 and K 10.D.7). Telemetry proves the team is using AI today; it says nothing about tomorrow's team. Two forces quietly erode a maturity gain nobody is maintaining: a tool rolled out to a pilot but never made standard, and a new joiner who lands on a team running an operating model nobody handed them. Both are governance work, not HR work, and both are the DM/PM's to own. EPAM's getting-started guidance for this sits in the **Delivery Manager Playbook**'s **AI Adoption Journey (Phase 0 / Essential Learning)**.

*A rollout is a sequence, not an announcement.* A tool reaches the whole team in three named stages, each with an exit gate. **Pilot:** one group — usually the Champions — runs the tool against real work for a fixed window, with a usage floor and a "kill it" criterion agreed *before* any wider commitment. **Expand:** the pilot's reusable assets and rules ship to the rest of the team, together with the troubleshooting path and the named operational owner who answers "it broke / it's blocked." **Standardise:** the tool moves from "allowed" to "the way this phase runs," wired into the operating model's AI checkpoint and the gate that enforces it. The trap is the announce-and-hope rollout: a licence bought, an email sent, no pilot, no exit gate, no owner for the support load. Three months later it shows up as a paid-for tool stuck at 12% usage, with no one accountable for the gap.

![Tool-rollout flow in three stages with an exit gate at each boundary: Pilot (one group or the Champions, a usage floor and a kill-it criterion before wider commitment) to Expand (assets and rules ship to the team, a troubleshooting path, a named operational owner) to Standardise (wired into the operating model's AI checkpoint and the gate that enforces it)](diagrams/rollout-pilot-expand-standardise.svg)

*Source: EPAM AI Run program team*

*Onboarding a joiner means onboarding them onto the system, not the codebase.* When someone joins an L2 or L3 team, the maturity lives in the operating model, the asset library, and the gate set. A new person does not pick any of that up automatically. So the onboarding path hands them three things on a stated timeline: the operating model (which phase runs how, and who owns it), the asset library (the Skills, prompts, and rule files they are expected to use, plus the deprecation policy that says which are live), and the gate set (what blocks their work from shipping, and why).

The deliverable is a **maintained onboarding artefact** — version-controlled, owned, and reviewed on the same cadence as the assets it points at, not a wiki page that went stale two hires ago. The test that it works is itself a telemetry line: a new joiner reaches the team's [Daily Active Usage](../000-glossary.md#ai-sdlc-maturity-framework) floor and clears a first gated artefact inside a stated window — say, 10 working days. Skip this, and every new hire resets the team toward the newcomer's level. The gain was never in the tools. It was in the people — and now those people are outnumbered by new hires no one onboarded. This is where the 90-day plan meets reality. A target maturity per phase is durable under two conditions: the rollout that reaches it has an exit gate, and the team can absorb a new member without dropping a level. So the rollout sequence and the onboarding artefact are inputs the plan names, not afterthoughts it assumes.

![Onboarding a joiner onto the system, not the codebase — a maintained, version-controlled artefact hands the new joiner the operating model, the asset library, and the gate set, tested by a durability check: they reach the team's DAU floor and clear a first gated artefact within ten working days](diagrams/joiner-onboarding-system.svg)

##### Expert — Scaling adoption & the 90-day programme (~20 min, selective)

Advanced made one team's adoption durable and measured; Expert scales it. This is the Champion network that spreads good practice past the person who found it, the 90-day plan that makes the whole programme a falsifiable commitment, and the portfolio-scale governance that keeps maturity comparable across teams.

This layer covers:

- **The Champion network** — identification criteria, an enablement plan, a demo-and-collect cadence, recognition, and budgeted protected time.
- **The 90-day adoption plan** — target maturity per phase with a falsifiable evidence statement per target, a review cadence, and an exec readout.
- **Portfolio-scale governance** — a comparable rubric, shared asset libraries, and cost attribution across teams.

**The Champion network — funded, not voluntary (→ K 10.D.6).** Good practice that lives in one person's head never spreads — the Enthusiast lever from Wide, missing in fact even when present on the org chart. A Champion network spreads it: identification criteria (who — high Daily Active Usage, builds reusable assets, and teaches), an enablement plan, a **demo-and-collect cadence** (champions find and share reusable assets; the programme collects them into the shared repo per the asset-governance policy), and recognition. The non-negotiable is **budgeted protected time** as a percentage — a champion with no time stops contributing on the first busy sprint, and good practice never spreads past the person who found it. The L3 bar is every core role covered by a funded champion with budgeted protected time — so no role's good practice depends on a single person who might leave the project.

![The champion network as a hub with one funded champion per core role — Engineering, QA, Data, Security, Design, and PROD/BA — feeding a shared asset repo on a demo-and-collect cadence, with identification criteria and budgeted protected time as the non-negotiable](diagrams/champion-network-hub.svg)

**The 90-day adoption plan — the contract (→ K 10.D.7).** This is the final deliverable the whole workstream builds toward — the plan a delivery lead runs and a programme lead grades. It carries four things:

- target maturity per phase by day-90;
- the **evidence required per target** — the falsifiable statement;
- a review cadence (biweekly working reviews + **30/60/90 milestones**);
- an **exec readout** the **Executive Sponsor** acts on.

An evidence statement looks like this: *"the build phase reaches L3 when ≥X% of PRs carry an AI-assisted review, and the rule file is version-controlled and reviewed in the last 30 days."* The trap is ambitious targets with no evidence — every target gets a falsifiable evidence statement, or it is a slogan that the first review will reject.

![The 90-day adoption plan on a timeline — from the day-0 baseline through biweekly reviews and 30/60/90 milestone checkpoints to day-90 targets, each carrying a falsifiable evidence statement, an owner, and the gate and telemetry that prove it, plus a one-page exec readout for the Executive Sponsor](diagrams/ninety-day-plan-timeline.svg)

**Portfolio-scale governance.** Above one team, the same workstream needs three things that only matter across teams — each with a handle that keeps it from collapsing into a vanity slide:

- a **comparable maturity rubric** — every team scored against the identical AI-SDLC Maturity Framework rubric with the same evidence bar, so a programme lead reads the portfolio in one view and "L3 on build" means the same thing everywhere. The moment two teams score on private interpretations, the portfolio number is noise.
- **shared asset libraries** that compound across engagements rather than being re-derived per team — measured the way Reusability is on one team: by cross-team-consumption rate (what fraction of teams pull from the shared library versus keep a private fork), not by library size.
- **AI-cost attribution with a denominator** — portfolio AI spend read as cost per delivered feature or per active engineer-month, never as a raw total. A raw total grows with headcount and proves nothing; the per-unit figure is what puts a 5-team and a 50-team portfolio on the same axis.

The **Executive Sponsor** is the final written authority when a policy or budget gate blocks more than one team — the one escalation a single DM/PM cannot clear alone. This is where the three change roles — Enthusiast / Manager / Executive Sponsor — operate at portfolio scale rather than on one team, per the **AI Champion Playbook** and the **Delivery Manager Playbook**.

![Scaling adoption from one team to a portfolio — the one-team workstream plus three portfolio mechanisms (a comparable maturity rubric, shared asset libraries measured by cross-team-consumption, and AI-cost attribution per delivered feature), with the Executive Sponsor as the final cross-team authority](diagrams/portfolio-scale-governance.svg)

#### Anti-Patterns at Depth

- **The all-L2 baseline.** Every phase scored L2 with no evidence → the baseline is wishful scoring, the two real weak phases go unfixed, and the first programme-lead review exposes it. *Done right:* force at least one honest L1 (At Risk) with evidence; every score names the artefact behind it.
- **"The team owns it."** An AI checkpoint with diffuse accountability → no one runs it, the gate silently lapses, and the phase drifts back down a level. *Done right:* one named accountable role per checkpoint.
- **Assets with no deprecation policy.** Reusable prompts and rule files accumulate with no kill-switch → old assets pile up into clutter the next agent treats as truth, and Reusability stalls at L2. *Done right:* owner + review cadence + a deprecation rule with a named decider and a stated place for the retirement record.
- **Gates as a wishlist.** A quality gate with a threshold but no enforcement mechanism → bad AI work ships because nothing actually blocked it. *Done right:* every gate names CI, review, or signoff as its mechanism.
- **Adoption % with no denominator.** A headline adoption number nobody can reproduce → the metric can be gamed and the maturity claim is undefendable. *Done right:* define the denominator (sessions / PRs / stories) and the collection method per metric.
- **Champions as a title.** A named Champion network with no budgeted time → the network is decorative, good practice never spreads, and the Enthusiast lever is missing in fact if not on the org chart. *Done right:* a budgeted protected-time percentage and a demo-and-collect cadence per champion.
- **The announce-and-hope rollout.** A tool bought and emailed out with no pilot, no exit gate, and no owner for the support load → three months later it's a paid-for licence limping along at 12% usage, and no one is accountable for the gap. *Done right:* pilot → expand → standardise, each with an exit gate and a named operational owner, and the tool wired into the operating model's checkpoint before it counts as standard.
- **The un-onboarded joiner.** A new hire lands on an L2/L3 team with no path onto the operating model, asset library, or gate set → they default to private chat-history prompts, skip gates they never saw, and the team's maturity quietly resets toward the newcomer's level. *Done right:* a maintained, version-controlled onboarding artefact and a "reaches the DAU floor and clears a first gated artefact within N days" measure.

#### Human-Owned Decisions (non-negotiable)

- **The honest baseline score and which two phases are weakest** — AI drafts the rubric fill from telemetry; the DM/PM owns the call on what the evidence actually proves and where the team really sits.
- **Who is accountable for each AI checkpoint** — naming the owner per phase is an accountability assignment, not a generation task; AI cannot assign accountability to a person.
- **What gets deprecated and when the kill-switch fires** — retiring a shared asset is a judgement about what is still current versus leftover clutter — the owner makes that call, not the model.
- **Whether a gate blocks a release** — the eval informs; the DM/PM owns the go/no-go and signs it. *"The agent recommended it"* is not a defence that survives a review.
- **Champion selection and the protected-time budget** — naming who gets funded time is a resourcing and people call, owned by the manager (the Wide human-owned column: AI Champion designation).
- **The 90-day targets the team commits to** — a stretch target the team can hit vs a fantasy target it will fail is the manager's call against real capacity; AI drafts candidates, the human commits.
- **The pilot group and the call to standardise** — who runs a tool's pilot, and the judgement that it has cleared its exit gate and is ready to become "the way this phase runs," is a delivery-risk call the manager owns; AI can report the usage floor, but committing the whole team to a tool is an accountability the human signs.

#### Real Delivery Examples to Reference

The four below are **illustrative** — worked examples of what a good artefact looks like, not specific client engagements. For real, scored projects and live AI-adoption engagements (EPAM-internal), see the **LEAP Maturity Dashboard** (teams scored against the framework) and the LEAP **Project Charters** (tool rollouts and Champion communities of practice).

- **An evidenced maturity baseline (worked on the module's ERP-modernisation scenario)** — a 14-person blended team scored across the six SDLC phases, build at L2 with the rule-file repo as evidence, handoff at L1 with "decisions still live in chat" as the honest gap, scored against the **AI-SDLC Maturity Framework** rubric.
- **An operating model where one phase has a named owner and an AI checkpoint** — the build phase: ritual = sprint, cadence = biweekly, AI checkpoint = an AI-assisted PR review that passes the rule-file lint (an automated check that the team's coding rules were followed), owner = the named tech lead — aligned with the **Delivery Manager Playbook**.
- **An AI-cost telemetry line read off the gateway logs** — cost per feature attributed at team/feature/model granularity from the **Module 800 gateway logs**, the canonical AI-costs source, reviewed weekly per the **AI Tools Cost Tracking** playbook page — the Economics lever as a live metric.
- **A funded Champion network with a demo-and-collect cadence** — one champion per core role with a budgeted protected-time percentage and a biweekly demo-and-collect into the shared repo, per the **AI Champion Playbook**.

#### Key Messages / Ideas

- Run adoption as a delivery workstream: baseline, owners, gates, evidence, cadence.
- A maturity level moves only when a version-controlled artefact backs it — measured, never asserted.
- The operating model is the spine; one named accountable owner per AI checkpoint.
- Assets are infrastructure: owner + review cadence + deprecation policy, or they go stale.
- A metric without a denominator is a vanity number; a gate without an enforcement mechanism is a hope.
- A 90-day target with no falsifiable evidence statement is a slogan.

#### Outcomes

By the end of Deep Theory, the DM/PM specialist can:

- Score a team L1–L3 across the six SDLC phases with a concrete evidence statement per score, and name the two weakest phases. *(backs K 10.D.1)*
- Design a per-phase operating model naming the ritual, cadence, AI checkpoint, and single accountable owner, rendered as a visual. *(backs K 10.D.2)*
- Write an asset-governance policy with ownership, a review cadence, and a deprecation kill-switch rule for Skills / prompts / rule files / playbooks. *(backs K 10.D.3)*
- Define quality and risk gates per phase, each naming a numeric threshold and an enforcement mechanism, with an escalation path and IP/data-leakage rules. *(backs K 10.D.4)*
- Specify an adoption- and outcome-telemetry set per phase, each metric with a denominator, a collection method, a reviewer, and a cadence. *(backs K 10.D.5)*
- Build a Champion network with identification criteria, budgeted protected time, and a demo-and-collect cadence. *(backs K 10.D.6)*
- Sequence a tool rollout (pilot → expand → standardise) with an exit gate per stage, and define a new-joiner onboarding path onto the operating model, asset library, and gate set with a maintained onboarding artefact and a time-bound "reaches the DAU floor" measure. *(feeds K 10.D.2 and K 10.D.7)*
- Assemble a 90-day adoption plan with target maturity per phase, a falsifiable evidence statement per target, a review cadence with 30/60/90 milestones, and an exec readout. *(backs K 10.D.7)*

![Deep Theory recap card — the mental model that an adoption programme is a delivery workstream, not a campaign, above the six key messages: run it as a workstream; maturity moves only with a version-controlled artefact; the operating model is the spine; assets are governed infrastructure; metrics need denominators and gates need enforcement; a 90-day target needs a falsifiable evidence statement](diagrams/deep-theory-recap.svg)
