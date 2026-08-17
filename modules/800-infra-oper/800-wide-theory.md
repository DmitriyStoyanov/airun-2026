## 1 — Theory

### 1.1 — Wide Theory

#### Why This Matters for You

Two teams ship the same application to the cloud in the same week — a customer-facing web service, a few containers behind a load balancer, a database, and one AI call for a "summarise this for me" button. Same code, same cloud account, same demo that made the room clap. What happens next is decided not by the code but by whether anyone *operates and supports* it after launch.

Thirty days later they are in very different rooms.

Team A treated "it deploys" as done. With no on-call rotation, the first production incident surfaced on Twitter, from a customer, not an alert. With no runbook, the one engineer who knew the deploy steps spent a Saturday rebuilding them from memory. With no rollback path, a bad release stayed live for three hours while someone hot-fixed forward. And with no cap on the AI call, a loop in a new feature quietly ran the model bill to **$18,000** before the monthly invoice revealed it. Every dashboard stayed green the whole time — they were answering "is the server up?", and it was.

Team B treated launch as the *start* of the work. They shipped through a pipeline that could roll back in one click. They put the service on-call with a runbook for the top five failures, and a support flow that took a customer ticket from a first-line agent to an engineer only when it actually needed code. They routed the AI call through the company gateway with a hard cost cap, so spend was a number they chose, not one they discovered. When a dependency slowed down on day two, the alert fired before the customer did — an AI agent had already drafted the incident note and ranked the likely causes — the first-line agent followed the playbook, and the issue closed without paging anyone at 2 a.m.

The difference was not the cloud provider or the framework. It was whether anyone **ran and supported** the application after it shipped.

That is the job of Infrastructure & Operations: get the app onto the cloud floor, keep it running and cheap, and support it — diagnose, fix, and improve — after the applause stops. You are almost certainly not going to *become* that person. This 50 minutes gives you the vocabulary and the questions to do meaningful operations thinking on an application your team runs: read where it lives, judge what it costs and how it is supported, task an agent to draft the routine ops work and check what it produced, and place your team on the maturity ladder. You do all of that **without taking a specialist's word for any of it**.

#### Goal

After this Wide Theory you can read the cloud platform an application runs on, describe how it gets deployed and rolled back, estimate what it costs to operate (cloud plus any AI calls), name how it is supported after release across the T1–T3 tiers, and score your team against the EPAM AI SDLC Maturity ladder.

#### Time

~50 min.

#### Audience

Everyone. No infrastructure background assumed.

#### Prerequisites

The Onboarding and Fundamentals modules. Helpful but not required: any module where you have seen software specified, built, or released — the PM/BA, Architecture, or Engineering modules.

#### Must Cover

> **An application isn't finished when it ships — that's when its cost, its risk, and its support burden begin.** Operations is the discipline of getting it onto the cloud, keeping it cheap and recoverable, and supporting it after launch.

The one question to keep after you forget everything else, asked of any application your team runs:

> *Where does it run, what does it cost, what stops it when it breaks, and who supports it after release?*

This section covers:
- **What Infrastructure & Operations owns** — the cloud substrate an app runs on, and the after-release support that keeps it alive.
- **Getting a released app onto the floor** — containers, the deployment manifest, the CI/CD pipeline, and the one-click rollback.
- **What it costs to run** — cloud rent plus metered AI calls, an agent that drafts and attributes the estimate, and the cap that turns cost into a signal.
- **What stops it when it fails** — the seven runtime guardrails, the agent that tells you which of them your service actually has, and the observability that catches a failure before a customer does.
- **Supporting it after release** — incident and request management across the T1–T3 tiers, hypercare, and the operational-improvement loop.
- **Where your team stands** — the EPAM AI SDLC Maturity ladder through the operations lens, scored from artefacts rather than opinions, with the weakest dimension naming the agent you build next.

##### Terms used in this section

A non-specialist meets these words the moment they talk to a platform or support team. One line each — enough to read the rest, not to operate.

| Term | In one line |
|---|---|
| **Container** | A sealed box holding an app plus everything it needs to run, so it behaves the same on any machine. The optional "see it run" appendix builds one with **Podman** (open-source). |
| **Image / registry** | The image is the saved container template; the registry is the library you push it to and pull it from. |
| **Cluster / Kubernetes** | Many machines pooled into one, with software (Kubernetes) that places containers, restarts crashed ones, and adds copies under load. *Orchestration* = this automatic placing-and-healing. |
| **Pipeline (CI/CD)** | The automated assembly line a code change rides from commit to running: build → test → scan → deploy. |
| **Rollback** | Putting the previous known-good version back in production, fast, when a release goes wrong. |
| **AI gateway** | One front door every AI model call passes through, where you attribute cost, set limits, and keep an audit trail. A category, not a product — LiteLLM, Portkey, and the cloud providers all sell one. At EPAM it is **DIAL**, so that is the name this module uses. |
| **Observability** | Being able to tell what a running system is doing from the signals it emits — logs, metrics, traces. |
| **SLO / error budget** | The target for "good" requests (*"99.5% under 500 ms"*); the error budget is the small slice of failure you are allowed before you stop shipping and stabilise. |
| **Incident / runbook** | An incident is an unplanned interruption; a runbook is the written, step-by-step procedure for handling a known one. |
| **Support tiers (T1–T3)** | The escalation ladder for post-release support: first-line (T1), enriched first-line (T1.5), application investigation (T2), engineering (T3). Written L1–L3 in most service-desk tooling; this course writes T so it never collides with the maturity ladder's L1–L3. |
| **Kill-switch** | A single toggle that disables a feature in seconds — no code change, no deploy. |

#### Key Messages / Ideas

- An application isn't finished when it ships — shipping is where its cost, its risk, and its support burden begin. Operations gets it onto the cloud, keeps it cheap and recoverable, and supports it after launch.
- "It works on my machine" and "it is deployed, monitored, and rollback-able" are different claims; the pipeline and the rollback path are what make a release safe and reversible.
- Cloud cost is rent plus an AI meter; you task an agent to estimate and attribute it, and a gateway cap turns the meter from a per-invoice surprise into a signal you watch — including on the ops agents you run.
- A running service — and any agent you run against it — needs bounded, automatic guardrails — a time budget, a retry cap, a circuit breaker, a kill-switch — so a failure stops itself instead of hammering a dependency or running up the bill. You do not hunt for them by hand: you task an agent, in a fresh session, to report which exist and which are missing.
- A green "is it up?" dashboard misses cost runaway and silent wrongness; the gateway adds the per-request cost and response signals the classical three lack.
- Post-release support runs in tiers (T1–T3); the cheap teams catch problems early, feed the operational-improvement loop, and let agents handle the known cases.
- The maturity ladder rewards governed cost tracking, agentic ops and support, and codified runbooks — not the ability to deploy a container. Score it from the artefacts you can point at, and let the weakest dimension name the agent you build next.

#### Structure (Per-topic context blocks)

The six topics below build the read in order — what the role owns, how an app gets deployed, what it costs, what stops it failing, how it is supported after release, and where the team stands on the maturity ladder.

##### Block 1 — What Infrastructure & Operations owns

**Mental model: the cloud floor, and who keeps it open.** Every other role in this course produces something — a spec, a design, code, a dataset. Operations owns the *floor* it all runs on: the cloud machines, the assembly line that ships changes, the front door for AI calls, the instruments on the wall — and the support desk that answers when the running app misbehaves. When a BA's user story becomes running software a customer touches, it is running on this floor, and someone is on call for it.

Across the SDLC the role sits at deploy-and-after: it receives built artefacts from Engineering and owns everything after — running them, paying for them, and answering the phone when they break. The recurring work sits on three surfaces. You **provision** the floor (cloud compute, the cluster, the gateway); you **ship** changes onto it through the pipeline; and you **operate** what is now running — capacity and scaling, on-call and support across the tiers, the cost you attribute and cap, and the instruments you keep honest so a failure is seen before a customer sees it. Provision, ship, operate: that is the whole job.

![The cloud floor Operations owns — artefacts from other roles (spec, design, code, dataset) land on a floor holding five components (cloud machines, CI/CD pipeline, the AI gateway, observability instruments, the support desk), with the six recurring ops duties beneath; what the app is for stays with Product](diagrams/cloud-floor-ownership.svg)

**What changes at L3.** None of the floor is new; what's new is who does the work on it. At L3 an agent drafts the artefacts — the manifest, the pipeline, the cost estimate, the runbook — while a human governs the decision that cannot be undone and the platform executes and logs every step. The same loop runs under every block below: the agent drafts and plans inside a boundary you set, and you own the irreversible call. Reading the floor well is how a non-specialist holds that boundary.

**Why you care.** When you promise a stakeholder an app "ships next sprint," the floor is what decides whether that promise survives contact with production — and the running cost, the failure surface, and the support load that promise creates are owned here, not in your spec.

**Where you still own the call.** What the app is *for*, and whether its behaviour is acceptable, stays with you and Product. Operations keeps it alive and supported; it does not decide it was worth building.

**The thing to learn is the gateway, not the product.** The front door for AI calls is a category, not a brand: one proxy every model call routes through, so cost attribution, per-team limits, and the prompt-and-response audit trail live on one governed surface instead of scattered across direct API keys. It turns "what did this feature cost?" from a month-end surprise into a live number, and "who is allowed to call which model?" from an honour system into policy. Your project may run LiteLLM, Portkey, or a cloud provider's own gateway. Everything this module teaches about caps, attribution, and the audit trail carries across all of them — so read every "DIAL" below as "whichever gateway your project runs".

> 🏛 **EPAM perspective.** At EPAM that gateway is **DIAL** — EPAM's own open-source, vendor-agnostic implementation. This module names it for two reasons: it is the surface most readers can actually open today, and it is what the reference cases assume. One thing to keep straight, because the same name covers two things: DIAL is the **gateway** your app's model calls route through, and it also ships a **chat interface** you can use as your own AI tool. The katas use the chat; the theory means the gateway. EPAM staff reach both at [chat.lab.epam.com](https://chat.lab.epam.com/).

> 🔍 **Check your thinking.** For an app your team ships, name one thing on the floor you depend on but do not own. (If you can't, that is the gap to close this week.)

##### Block 2 — Getting a released app onto the floor

**Mental model: an assembly line, not a hand-carry.** At L0 someone copies files onto a server and restarts it by hand. Every step that an operations team adds turns that hand-carry into a repeatable assembly line — so the same change ships the same way every time, and an unsafe one is caught before it reaches a customer.

Four things turn code into a running, recoverable service:

- **A container** packages the app with everything it needs, so it runs the same on a laptop, in CI, and in production. No more "works on my machine."
- **A deployment manifest** (a Kubernetes/Helm file or a Terraform module) declares *what* should be running — how many copies, how much memory, which secrets, which health check — as code in version control, not clicks in a console.
- **A CI/CD pipeline** carries each commit through build → test → security scan → deploy, with gates that fail the change rather than the customer. The supply-chain controls (signed images, pinned dependencies, provenance) live here.
- **A rollback path** puts the last known-good version back in one step. A team without one fixes forward under pressure at the worst possible time.

![A release assembly line — commit to build to test to scan to deploy to run — with a one-click rollback arrow back to the previous version](diagrams/deploy-pipeline.svg)

A non-specialist does not hand-author the manifest or the pipeline. At L3 you do something else: you have an agent generate the draft, then audit it in a *fresh session* — a second agent with no memory of writing it — to catch the production controls a first pass always omits (resource limits, health probes, secrets, a rollback path). That generate-then-audit-in-a-fresh-session loop is the muscle the Wide katas build. You need to recognise that "it works on my machine" and "it is deployed, monitored, and rollback-able" are different claims — and to ask which one is true before you promise a date.

**Where you still own the call.** *When* to release — the go/no-go against business risk — is a Product and Delivery decision. Operations builds the line that makes the release safe and reversible; it does not decide the calendar.

> 🔍 **Check your thinking.** For the last thing your team shipped: could it be rolled back in one step, or would a bad release have to be fixed forward? (If you don't know, that is the readiness question to ask.)

##### Block 3 — What it costs to run

**Mental model: rent plus a taxi meter.** Cloud cost has two shapes. Most of it is **rent** — compute, storage, and network you pay for by the hour whether busy or idle, roughly flat. The AI part is a **meter** — you pay per **token** in and per token out, on every single call, so it scales with usage. A non-specialist who can separate these two reads a cost surprise correctly: a flat overspend is usually rightsizing; a spiking one is usually the meter.

At L3 you don't do this arithmetic by hand — you task an agent to draft the estimate: it reads the resource list and the provider's published pricing, produces the breakdown, and attributes it per team and feature. Your job is to check the numbers and read the shape it comes back with:

- **Cloud rent** — the count and size of always-on resources (compute instances or pods, the database, storage, the load balancer) times their hourly price. This is the steady-state floor.
- **AI calls per month** — driven by traffic and how often the feature fires — times the **tokens per call** (system prompt + user input + anything retrieved + the answer) times the **price per million tokens** from the provider's published list. Retrieval is the sneaky multiplier: four documents stuffed into a prompt can dwarf the user's actual question.
- **Multipliers** — retries, autoscaling headroom, and traffic spikes.

The estimate shows what intuition misses: a small cluster might run ~$1,500/month in predictable rent, while a summarise-button firing a few million times a month adds ~**$9,000** in AI alone — the meter, not the rent, dominates the bill. Each call costs a fraction of a cent; the traffic is what makes it real.

**A cap turns that meter from a surprise into a signal.** Route the calls through one gateway (at EPAM, DIAL) and spend is attributed to a team and a feature *as it happens*; a cap can refuse a call that would breach the budget instead of letting the meter run, so the $18,000 month-end surprise becomes a daily line you watch and a limit you set. The same cap belongs on the ops agents you run — an agent loop with no budget is its own cost incident.

![Cloud cost has two shapes — flat cloud rent (~$1,500/month, compute/storage/network by the hour) versus the AI meter (~1,200 tokens/call × 3,000,000 calls/month × $2.50/million ≈ $9,000, scaling with usage); routing every call through the gateway turns an $18,000 month-end surprise into a daily, capped line](diagrams/cost-rent-vs-meter.svg)

**Where you still own the call.** Whether the feature is *worth* its monthly cost — the value side of the trade — is yours. Operations gives you the cost number and the cap; it does not decide the feature earns it.

> 🔍 **Check your thinking.** If your app's traffic doubled tomorrow, which part of the bill would double and which would stay roughly flat? (Cloud rent is sticky; the AI meter tracks usage — and retries make a struggling feature *more* than double.)

##### Block 4 — What stops it when it fails

**Mental model: a circuit breaker in your house.** You do not prevent every electrical fault; you install a breaker that trips before a fault burns the house down. A running service — and any agent you run against it — needs the same bounded, automatic safety, because an unbounded agent, or an unbounded retry against a slow dependency, will hammer it forever and spend real money doing it.

The seven guardrails a platform team puts around a service — or around an agent you run. You do not configure these yourself — you check they exist:

| Guardrail | What it stops |
|---|---|
| **Time budget** | A request that hangs forever — caps how long one run may take. |
| **Cost cap** | Runaway spend — caps the dollars one run, agent, or tenant may burn (for an agent or AI call, enforced at the gateway). |
| **Retry cap** | The retry storm — limits attempts (2–4 for transient errors, 0 for a clear client error). |
| **Checkpointing** | Lost work — saves progress so a failure resumes instead of restarting. |
| **Fallback path** | A dead end — returns a safe partial answer ("we couldn't summarise that — here's the full text") when a step fails. |
| **Circuit breaker** | Hammering a broken dependency — stops calling it after N failures, waits, retries. |
| **Kill-switch** | Everything-at-once — one toggle disables the feature in seconds, no deploy. |

The kill-switch is the one every non-specialist should ask about by name. "Someone manually kills the pod" is a runbook step, not a kill-switch.

![The seven runtime guardrails around a runaway request; for a slow-dependency incident, the time budget, retry cap, and circuit breaker are the three that stop it](diagrams/seven-guardrails.svg)

**What the agent does here.** Checking seven guardrails against a real service sounds like specialist work. It isn't, because you already hold the two files that answer most of it. At L3 you hand the deployment manifest and the pipeline from the last two blocks to an agent and ask one question: *which of these seven exist, which are missing, and which are named somewhere but never tested?* It comes back with a row per guardrail and the line of config that proves each one — or a blank you can take to the platform team. Two rules make that answer worth trusting. Run it in a **fresh session**, so the agent that drafted the manifest is not the one grading it. And read every "yes" with no config line behind it as a no: a guardrail an agent cannot point at is a guardrail nobody has tested.

**The green dashboard misses what matters.** A platform watches three classical signals: **metrics** (numbers over time), **logs** (what happened), **traces** (the path of one request). All three can be green while the thing customers care about is broken — the server is up, but the feature returns nonsense, or the bill is tripling, or a 3%-of-sessions defect is hurting people who never file a ticket. Two failures hide behind a healthy uptime number especially well: **cost runaway** (nothing is "down" except the budget) and **silent wrongness** (the answer arrives, fast and confidently, and is wrong). When an app — or an ops agent you run — calls a model, the gateway adds the signal the classical three lack — **per-request cost and the model's actual responses** — so "is it right?" and "what does it cost?" become answerable for the agents you run, not guessed.

![The green dashboard's blind spots — metrics, logs, and traces all read green, while two failures hide (cost runaway, silent wrongness); the gateway (DIAL) adds the per-request cost and the model's actual responses, making "what does it cost?" and "is it right?" answerable, not guessed.](diagrams/observability-gap.svg)

**Where you still own the call.** The agent finds the missing retry cap; it cannot tell you whether 2 or 4 is the right number, or what threshold should trip the kill-switch, or what the fallback *says* to the user. Those come from what the feature costs you when it fails — a business number, not a config one. Operations builds the switch; you decide when it should fire.

> 🔍 **Check your thinking.** Of the seven guardrails, which one ends a "retrying a slow dependency forever" incident fastest? (The circuit breaker stops the hammering; the retry cap and time budget bound a single run.)

##### Block 5 — Supporting it after release

**Mental model: a triage desk, not a fire brigade.** A released app generates a steady stream of incidents (something broke) and requests (someone needs something). Handling each one by paging an engineer does not scale and burns out the team. Post-release support is the discipline of catching that stream at the right tier and only escalating what genuinely needs code.

The support tiers, from cheapest to most expensive to involve:

- **T1 — first line.** Takes the ticket, follows the playbook, resolves the known cases (password resets, known errors with known fixes). Most volume ends here.
- **T1.5 — enriched first line.** Runs deeper diagnostic scripts and checks before escalating, so T2 only sees what truly needs investigation.
- **T2 — application support.** Reads logs, reproduces the issue, applies a documented fix or configuration change. Owns the known-error database.
- **T3 — engineering.** The people who change the code or the platform when no playbook covers the problem. The most expensive tier — you want as little reaching it as possible.

![The T1 to T1.5 to T2 to T3 support escalation ladder, with an operational-improvement loop feeding fixes and new playbooks back down the tiers](diagrams/support-tiers.svg)

Two practices make support more than a complaints queue:

- **Hypercare** — a short, intense window of heightened support right after a launch or major release, when the team watches closely, responds fast, and feeds what they learn straight into runbooks. It is how a risky launch lands without a 2 a.m. surprise.
- **The operational-improvement loop** — every recurring incident becomes a backlog item (a fix, an automation, a new playbook, a better alert) so the same problem does not pay full price twice. A team that closes tickets but never feeds this loop will answer the same question forever.

This is exactly where AI agents earn their place at L3: an agent drafts the support note from the ticket and the logs, proposes the T1 playbook entry, and ranks the likely causes — so the human spends their time on the genuinely new problem, not the fortieth instance of a known one. The same versioned-asset shift the maturity ladder calls **Codified** applies here: when runbooks, playbooks, and known-error entries live in version control instead of one senior engineer's head, anyone — and any agent — can read and reuse them.

**Where you still own the call.** What counts as an acceptable customer experience, and which incidents are severe enough to halt a release, are Product and Delivery calls. Operations runs the desk; it does not set the business's tolerance.

> 🔍 **Check your thinking.** For your app's most common support ticket, which tier should resolve it — and which tier resolves it today? (The gap between those two is your support-cost problem.)

##### Block 6 — Where your team stands: the maturity ladder

**Mental model: a report card for how the team works, not for what it built.** You can ship a clean cluster, a green pipeline, and a rolled-back release without moving a single square on this ladder — it grades how the team gets work done, not what the work produced.

The EPAM AI SDLC Maturity framework scores a team on five dimensions, each from L1 to L3. Operations is the role that makes the top of two of them real:

| Dimension | L1 → L2 → L3 | The operations connection |
|---|---|---|
| **AI Capabilities** | Assisted → Augmented → **Agentic** | Ops and support agents (cost-guardian, incident-and-support commander) *are* the "agents handling sub-tasks" of L3 — and the guardrails that make them safe. |
| **Reusability** | Siloed → Shared → **Codified** | Runbooks, support playbooks, and agent specs kept in version control, improved continuously — the floor they live on is the operations substrate. |
| **AI Champions** | Sporadic → Designated → **Embedded** | A team-organisation dimension, not ops-owned — but at L3 every core role, platform and support included, needs a champion driving adoption. |
| **Performance Tracking** | Partial → Tracked → **Governed** | L3 *is* cost tracking plus reviews that optimise output-per-cost — the cloud-cost and gateway discipline operations owns. |
| **Daily Active Users** | Low → Majority → **Prevalent** | A team criterion (>80% daily AI use at L3), not an ops artefact — but it is one of the five you score. |

![EPAM AI SDLC Maturity — five dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, Daily Active Users) scored L1 to L3; operations owns the AI Capabilities and Performance Tracking rows](diagrams/maturity-matrix.svg)

A real cloud deploy moves a team on **none** of these — the framework measures AI *adoption*, not whether you can click a console or stand up a cluster. What moves the needle is the cost tracking, the agentic ops and support, and the codified runbooks. That is why, for a non-specialist, the useful skill is not deploying infrastructure; it is reading an app's cost, risk, and support posture and placing the team honestly on this ladder.

**Score it from evidence, and let an agent do the drafting.** A score somebody asserts in a workshop is worth nothing; a score with an artefact behind it is a plan. So you do not fill this table from memory. You give an agent the five artefacts you built in this module — the stack map, the audited manifest and pipeline, the runbook, the cost estimate — and ask it to place the team on each dimension *and name the file that proves each score*. Then you check it, and you delete every row it could not evidence. An agent scoring its own team drifts optimistic, which is the same failure as the workshop: the honest row is the one that reads L1 with a file behind it, not the one that reads L2 with a story.

**The gap names the next agent.** Scoring is not the deliverable — the next move is. Take the weakest dimension and name the one agent you would spec to move it, because at L3 that is what closing the gap looks like:

| Weakest dimension | The agent that moves it |
|---|---|
| **AI Capabilities** | An incident-and-support commander that triages the first three minutes and drafts the note, so the routine ticket stops reaching an engineer. |
| **Performance Tracking** | A cost-guardian on the gateway that attributes spend per team and feature and pages the owner before the invoice, not after. |
| **Reusability** | Nothing new to build — move the runbooks and playbooks out of one senior engineer's head and into version control, where the other agents can read them. |
| **AI Champions** · **Daily Active Users** | Not an agent at all: these are people-and-habit dimensions. Naming an agent here is how teams fool themselves into thinking they've closed the gap. |

**The reader sees themselves.** Whatever your role, you take one question to the platform or support team:

| Your role | The question you take to operations |
|---|---|
| **BA** | "What's the running cost, and what does support do when a customer hits this?" |
| **QA** | "How would we *know* this broke in production — what's checked, how often?" |
| **Design** | "What does the user see when the service is slow, down, or the AI refuses?" |
| **Product** | "What's the kill-switch and the rollback, and who's on call for this?" |
| **Delivery / PM** | "Where are we on the maturity ladder for running this, and what's the one gap?" |

> 🔍 **Check your thinking.** Pick your role's question above. Could anyone on your team answer it today for an app you run? The honest answer is your starting maturity score.

#### Anti-Patterns

- **Deploy-done** — *Wrongdoing:* treating "it deploys" as shipped. *Cost:* no on-call, no runbook, no rollback — the first incident is found by a customer. *Done right:* answer the readiness questions — how it deploys and rolls back, who's on call, what's monitored, who supports it — before launch.
- **Green-dashboard trust** — *Wrongdoing:* reading `200 OK` and uptime as "the app is healthy." *Cost:* the bill triples or the feature returns nonsense and no alert fires. *Done right:* ask for the cost and response signals — through the gateway for AI calls — on top of the classical three.
- **Cost-by-invoice** — *Wrongdoing:* discovering an app's AI cost when the bill arrives. *Cost:* a month of unbounded spend and no one accountable. *Done right:* estimate before launch; route model calls through the gateway so cost is a live, capped, attributed signal.
- **Page-the-engineer-for-everything** — *Wrongdoing:* sending every ticket straight to T3. *Cost:* burnout, slow resolution, and the same question answered forever. *Done right:* tier the support, write the T1 playbook, and feed each recurring incident into the operational-improvement loop.
- **Deploy-equals-mature** — *Wrongdoing:* believing standing up cloud infra raises the team's maturity score. *Cost:* effort spent on the wrong dimension. *Done right:* invest in cost tracking, agentic ops and support, and codified runbooks — what the ladder actually measures.
- **The asserted scorecard** — *Wrongdoing:* scoring the team's maturity from opinion in a workshop, or accepting an agent's draft score unchecked. *Cost:* an all-L2 profile that hides the weak dimension, so the adoption effort goes to the wrong place. *Done right:* name the artefact behind every score and delete the rows you can't evidence — an honest L1 with a file behind it beats an L2 with a story.

#### Outcomes

After this Wide Theory you can:

- Read the cloud platform an application runs on and name which parts the operations team owns.
- Describe how a release reaches production and gets rolled back, and tell "works on my machine" from "deployed, monitored, recoverable."
- Task an agent to estimate and attribute an app's monthly running cost — cloud rent plus metered AI calls — and set the gateway cap that bounds it.
- Task an agent, in a fresh session, to report which of the seven runtime guardrails a service has and which are missing, and read an unevidenced "yes" as a no.
- Name how an app is supported after release across the T1–T3 tiers, and what the operational-improvement loop is for.
- Score a team against the five dimensions of the EPAM AI SDLC Maturity framework from artefacts you can name, and say which agent would move the weakest dimension.

![Recap — the one operations question (where does it run, what does it cost, what stops it when it breaks, who supports it) over the six key messages of the module](diagrams/wide-recap-card.svg)
