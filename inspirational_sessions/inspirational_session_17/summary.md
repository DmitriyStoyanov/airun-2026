# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #17 — Summary

**Date:** 30 September 2026 · **Session:** Inspirational Session #17: Team Demo (Week 17 of AI/Run Mission 2026) · **Duration:** ~45 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Illia Hrybko (Lead AI Coach) · Andras Puskely (Senior Software Engineer) — Global Blues Team, 0056-GBL-NMNA · Andriy Hromyak (Lead Software Engineer) and Roman Nebir (Senior Software Engineer) — ABCR-Team, 0477-ABCR-WEB3 · Oleksandr Burkovskyi (Solution Architect I) — PHUS-PODS team, 0289-PHUS-PODS
**Sources:** slide deck (PDF) + session recording transcript (EPAM VideoPortal). The recording labels speakers only as "Speaker 1–6"; the names above come from the deck and from who was introduced and who handed over to whom. Roman Nebir ran the ABCR demo after his colleague handed over to "Roman"; the ABCR speaker before and after the demo is taken to be Andriy Hromyak, the other ABCR presenter on the deck.

## TL;DR
Three team demos of AI factories that take a Jira ticket to a pull request, with a human approving every merge. **Global Blues Team** fixes bugs on Global Blue's PDF invoicing system in **about 2 hours for about $2.50 per ticket, down from 2–5 days**; the team says the limit now is human review capacity, not AI cost. **ABCR-Team** runs every ticket on a car-rental monorepo through **seven agent stages, each approved by a developer**, plus an automated PR reviewer that has run **841 times on 418 PRs in 90 days**. **PHUS-PODS** cut the time to ship a monitoring watchdog **from 3 days to under 1 day** on one measured ticket. On the program side, **30 September 2026 was the deadline for both the Milestone 1 check-in and team registration**, and Illia Hrybko presented the new **AI/Run Mission 2026 Quick Start Guide**.

## Context
This was the seventeenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide program in which teams build AI-native delivery systems. It ran on 30 September 2026, two weeks into **Milestone 2** (teamwork and scaling, 16 September to November 2026), and on the last day of the Milestone 1 mid-checkpoint window (15–30 September 2026). The Grand Final and winners' award follow in December 2026.

The session had five parts:
1. Maksim Ramanau on program status, the Milestone 1 deadline and the team-registration deadline.
2. Illia Hrybko, Lead AI Coach, on the new Quick Start Guide.
3. The first team demo: Andras Puskely on a bug-fixing AI factory for the PDF invoicing team at Global Blue.
4. The second team demo: Andriy Hromyak and Roman Nebir on a seven-stage "agentic pipeline" for the ABG global car-rental platform.
5. The third team demo: Oleksandr Burkovskyi on a watchdog pipeline for on-premises radiology software on the Philips account.

This was the first session of the schedule announced in Session 16: weekly sessions until 2 December 2026, each with three team demo slots. It continues the run of team demos that started in Session 14. No questions were taken from the audience for the presenters.

## Core message
All three teams built the same basic shape — a Jira ticket goes in, agents do the routine work, and a reviewed pull request comes out — and all three kept the merge decision with a human. Agents draft, check and open the change; a person approves it.

The teams were also open about what they cannot prove yet. Global Blues Team has measured cycle time and cost, and now finds that human review is the bottleneck. ABCR-Team has telemetry only for its automated reviewer and no cycle-time baseline. PHUS-PODS has one measured run on one ticket type. Next steps for all three are about measuring more and extending the flow (to testing, QA work, or a new owning team).

## Key points

**Program status (Maksim Ramanau; deck figures dated 30 September 2026)**
- **1,438 teams (+79 since last week)**, with **8,573 people on a team (+550)** and an **average team size of 6.6**. The average is 9,543 team memberships divided by 1,438 teams; 493 people belong to more than one team.
- **10,275 registered participants are not on a team (−175).**
- **Team size breakdown:** 128 teams with one person (8.9%), 100 with two (7.0%), 126 with three (8.8%), and **1,084 teams (75.4%, −0.2 pp) with four or more members** — the size that qualifies a team for AI coach support.
- **AI coach coverage:** 1,084 qualifying teams (+57), **152 coaches**, **804 teams with a coach assigned** and **280 teams waiting for a coach**.
- **12 more AI coaches were onboarded this week**, supporting more than 50 additional teams (host). The org team is still working to onboard more coaches.
- **Registrations from India have grown fast:** more than 100 teams that qualify for an AI coach registered there recently (host).
- **Self-study: 18,951 total participants.** 12,133 have started the course (64%); 4,335 have completed onboarding (22.8%); 1,407 have completed the WIDE part (7.4%); **1,332 have completed the full course (7%)** — **196 more than last week**.
- **To be eligible to win, at least one member of the team must finish the self-study course.**

**Milestone 1 and team registration (Maksim Ramanau)**
- **570 Milestone 1 submissions have arrived so far**, after last week's request to submit early. The host called this good progress "but there is still a long way to go".
- **The Milestone 1 deadline was the end of day on 30 September 2026**, on LEAP. Use the check-in template, and set aside up to an hour with your team to complete it together.
- **The quickest path:** hold a team call, take the call transcript, upload it to the program's assistant, and it generates the check-in for you.
- **You do not need a working AI factory to submit.** Many teams joined recently or are still choosing what to work on. The org team wants an honest picture of where each team stands today.
- **Team registration also closed on 30 September 2026.** Anyone who wanted to start a new team had to do it that day.

**The AI/Run Mission 2026 Quick Start Guide (Illia Hrybko)**
- **Why it exists:** many participants and teams joined recently and asked where to start and what to do first. The guide brings together information, links, instructions, checklists, and the program's view of what an AI factory is and how to build it.
- **The guide states the goal plainly** (deck screenshot): "Together with your team, build an AI Factory for your real project work and use it by the end of November."
- **Three main areas: Program, Your role, and Roadmap.**
- **Program:** the main information about the program. Here you choose your role and open its instructions. The roles shown on the deck are *I am a team member* (14 actions), *I do not have a team yet* (8 actions) and *I am the team contact person* (22 actions).
- **Role checklists:** for example, the team-member checklist covers how to get connected, what to review and how to contribute to the team's work. You can tick off actions, add notes and see your progress. **Download your own copy first and work in that local copy.**
- **Roadmap — "the heart of the guide":**
  - *Team alignment:* join and confirm your team, set up regular meetings, talk to your client about the program, and review your current AI maturity. Illia Hrybko suggested going through this checklist together on a team call so everyone agrees on the starting point and the next steps.
  - *Building your AI factory:* five phases, from choosing a process and measuring it, to setting up the agent and making the factory usable by the whole team. Each phase lists actions, expected results and useful links, with a checklist and space for notes. Use it in team meetings to discuss what is done, what is missing and what comes next.
  - *Milestone 1:* how to prepare, discuss and submit.
  - *Winning criteria:* what a strong final result looks like. Use it as a self-review checklist to find gaps before the final submission.
  - *The next milestone section* is still being written; detailed instructions and templates are in progress.
- **Appendix:** a set of questions that gives a first view of where your project stands. **It is not an official assessment** — it shows what you already have and what is missing. It also maps how AI is used across each stage of your software delivery process, so the team can review the gaps together. Plus useful links, learning updates and the program's communication channels.
- **Share button:** copies a ready-to-use invitation that you can paste into a chat to share the guide with colleagues.
- **How to use it:** choose your role, follow your checklist, and work through the roadmap with your team regularly. Send feedback on what is helpful and what is missing.

**Global Blues Team — the project and the problem (Andras Puskely; deck)**
- **The setting is a team-augmentation project at Global Blue.** EPAM engineers work in several client teams alongside client employees and engineers from competing vendors. Andras Puskely said the EPAM engineers were the ones who brought everyday, Level 3 use of AI into these teams.
- **The AI factory is in production in one team, PDF Invoicing.** The Master Data Management team also takes part and uses it for shared skills.
- **The work is complex multi-country e-invoicing** — France, Monaco, Belgium, Japan and others.
- **Before AI, each bug took 2–5 days:** read the issue, search the codebase, form a hypothesis, implement, test, open a PR.
- **With the factory: ticket brief → report → reviewed PR in about 2 hours, at about $2.50.** The deck states that "review capacity — not AI cost — is now the constraint", and that one engineer is driving 60% of all 2026 code.
- **About 23–25 bugs fixed by the factory so far** (the talk said about 23 since the beginning of September; the deck says ~25, with results from May–September 2026).

**Global Blues Team — how it works (Andras Puskely; deck)**
- **Runs locally in GitHub Copilot or Claude Code,** connected to Jira and Bitbucket.
- **One command plus the ticket number** takes a bug from the start to a **draft pull request**. The command is called *resolve-bug* in the talk and on the architecture diagram; the slide text and demo route call the skill *deliver-ticket* and say it runs **PM, Design, Engineering, QA and Security agents in sequence**.
- **Data sources:** Jira, the codebase, an XSLT repository and the autotest suite.
- **Boundary (deck): agents draft; they cannot merge.** The lead engineer reviews each report and approves or rejects every PR; the merge goes to the release branch in Bitbucket.
- **Guardrails escalate to a human** when specific sensitive topics are touched or the ticket looks more complex than a simple fix.
- **Models:** the run uses a Sonnet-class model and asks a stronger model (Opus 5.5, as named in the talk) for advice. The plan is to use Haiku for very simple tasks to save tokens.
- **Lesson learned (deck):** "Shipping feedback-loop rules (memory files) is more durable than any single fix. Rules compound; fixes are one-off."

**Global Blues Team — outcomes (deck; May–September 2026, marked ACTUAL)**

| Measure | Before | Now | Evidence |
|---|---|---|---|
| Bugfix cycle time | 2–5 days | **~2 hours** | Jira created→merged timestamps, September 2026 |
| Cost per ticket | Developer cost for one or more days | **~$2.50** (many runs under $1, per the talk) | API metering across 10 tickets, September 2026 |
| Output vs. peers | ~15,000 lines of code / month / developer | **4.7× net code lines (11× including AI-written docs)** | git log 2026 year to date, against a baseline of 3 full-year peers |

- **Slide headline:** "~25 bugs fully resolved. $44 for engineering days."
- **What is still planned (deck):** "Dark Factory" — unattended runs — is planned, not deployed.

**Global Blues Team — next steps (deck and Andras Puskely)**
1. **Complete the Japan release by 1 November 2026.** Done when the release gates in CI pass and the smoke-test suite is green on every PR.
2. **Automate testing and bring AI into the full SDLC** (Andras Puskely and the QA team, Q4 2026). Done when the full regression suite runs unattended and humans review results, not scripts.
- **In the talk:** the smoke-test suite will run after every change the factory makes. By the end of 2026, the suite that manual testers run today should be automated by AI and run in every iteration. The team then wants to bring in every SDLC role, from business analysis to QA, with spec-driven development in mind. The target is to cover the whole SDLC in this team by the end of November 2026.
- **Wider rollout is under discussion.** On the day of the session Andras Puskely presented the factory to the client's C-level leadership. They are discussing a rollout to a second team to test onboarding, and a company-wide rollout — "no promise".

**ABCR-Team — the project and the problem (Andriy Hromyak; deck)**
- **The team delivers features for Avis Budget Group (ABG)** on a global car-rental platform with many brands, regions and country variants, held in one large monorepo.
- **The problem was not only bugs:** many developers, and each sub-team had its own way to structure code and build components. Taking a ticket from understanding to a PR was slow and uneven, because every developer ran the same steps by hand with no shared standard.
- **Why it matters (deck):** delivery is slower than it could be, code review is inconsistent, and regressions keep reaching a multi-brand app. The evidence is team-reported delivery pain.

**ABCR-Team — how it works (Andriy Hromyak, Roman Nebir; deck)**
- **One standard flow for every ticket.** A developer gives a ticket ID to an orchestrator agent, *agentic-pipeline*, which runs **seven stage agents** from intake to PR. The team works in **Kiro**.
- **Shared skills and MCP tools** give each stage what it needs: Jira, Confluence, codegraph, review and git, and Bitbucket.
- **Each stage produces one reviewable artifact. The pipeline moves forward only when the developer approves it.** "Judgment still stays with the engineer."
- **The seven stages** (shown in the demo):
  1. *Intake* — reads the ticket; looks for similar tickets, linked Confluence pages and related docs in the repo; checks whether the ticket is actionable.
  2. *Investigation* — reads the codebase; finds the root cause for a bug or the integration points for a feature; assesses the blast radius, the complexity and which repositories are affected (frontend, BFF and CMS); gives implementation hints.
  3. *Specification* — skipped for small, simple changes.
  4. *Implementation* — creates the feature branch and applies the changes using test-driven development; writes an implementation log of changes, commits and notes.
  5. *Quality gate* — runs the affected tests and a type check, and can verify a bug fix in the local environment through a Playwright integration. If a gate fails, the flow goes back to stage 4.
  6. *Code review* — a separate code-review skill with a checklist looks for issues and unmet acceptance criteria before the PR is opened. Findings go back to implementation.
  7. *PR creation* — commits the session summary and updated documentation with the code, pushes the branch and opens the PR in Bitbucket.
- **A session summary file after every stage** records the agent's main points and decisions, and is committed with the code so the reviewer can see them.
- **A second, separate agentic code reviewer runs in the PR pipeline** after the PR is opened.

**ABCR-Team — outcomes (deck and Andriy Hromyak)**

| Measure | Before | Now | Evidence |
|---|---|---|---|
| Tickets through the standard flow | None | **~20 in 2 weeks** | Observed; manual count; cycle time not tracked |
| Automated review findings (90 days) | Uneven manual review | **306 findings (12 blocker, 6 critical)** | Observed; Claude Code telemetry |
| PR review runs | — | **841 runs over 418 PRs in 90 days** | Observed; Claude Code telemetry |

- **In the talk:** about 60% of PRs came back clean from the automated reviewer, at about $0.80 per run.
- **What they learned (deck):** one standard flow plus automated review raises consistency and catches issues; human gates stay essential because specs and code still need judgment.
- **What this does not prove (deck):** the speed-up is not measured. There is no cycle-time or hours-saved baseline; only the automated review is instrumented. Andriy Hromyak called measurement "our weak point for now".

**ABCR-Team — next steps (deck)**
1. **Build a lightweight recurring report** from signals available today, such as Jira cycle time (next 2 weeks, so by about 14 October 2026). Done when one report shows tickets processed and cycle time per stage.
2. **Add QA-specific agents and skills, plus end-to-end test support** (next 4 weeks, so by about 28 October 2026). Done when one QA ticket runs end-to-end test authoring through its own stage.
- **What the team needs:** find out which pipeline signals current tools already provide, and which QA stages have the most routine work to automate.

**PHUS-PODS — the project and the problem (Oleksandr Burkovskyi; deck)**
- **The team works on the Philips account, in healthcare:** on-premises software for radiologists. Monitoring the status of on-premises systems is hard, so the project uses **watchdogs** — services that track system metrics and act when a threshold is crossed.
- **The system has more than 15 watchdogs written in different languages.** They measure the same metrics in different ways. The deck counts about 15 legacy stand-alone monitoring scripts that still run outside the shared framework, each waiting for the same hand-built migration.
- **Each new or ported Windows-service watchdog was built by hand:** file a ticket, write a YAML config (sometimes a new plugin), get it reviewed, merge it — one at a time. **One windowed IIS queue-depth watchdog took 3 days end to end.**

**PHUS-PODS — how it works (Oleksandr Burkovskyi; deck)**
- **A Jira ticket starts the pipeline.** It states which metric to measure, the threshold, and what the watchdog must do. A human creates it.
- **The AI reads the ticket and checks whether it has enough information** to build the watchdog. Every assessment is posted as a comment on the Jira ticket, so the history is kept there.
- **It checks the plugin registry** — "the heart" of the watchdog system. If existing plugins cover the need, it writes only a config. If a plugin is missing, it writes the plugin code first, through a linked gap ticket.
- **Dedicated skills describe the plugins** — which metrics and parts of the system each one covers, and how to measure them.
- **A code-review skill checks every change before a human sees it.**
- **The pipeline opens every merge request (MR) itself; only a human merges** — "no MR merges without review". The deck shows three human checkpoints: approve the gap ticket, review, merge.

**PHUS-PODS — outcomes (deck; one ticket and its gap ticket, marked OBSERVED)**

| Measure | Before | Now | Evidence |
|---|---|---|---|
| Ticket-to-merge time | 3 days | **<1 day** | EPMCDMETST-61286 + linked gap ticket EPMCDMETST-61709 |
| Merge requests | n/a (hand-built) | **2 merged (!45 plugin, !46 config)** | Both self-reviewed before a human merged them |
| Human checkpoints | Every step, manual | **6: an interview, 1 approval, 2 MR opens, 2 merges** | Same review bar as before — nothing skipped |

- **What they learned (deck):** "Faster by ≥67% — human oversight is close to 7% of the time it saved."
- **What this does not prove (deck):** one measured run on one ticket type — not yet a validated average across all watchdog requests.

**PHUS-PODS — next steps (deck and Oleksandr Burkovskyi)**
1. **Measure cost against effort on more tickets** (owner not set yet, by the next review). Done when a running ROI figure exists beyond the single "~$1 vs 3 days" spot check. Oleksandr Burkovskyi wants to know how much the model spent to complete the work.
2. **Hand the pipeline to its long-term owners** (owner not set yet, before a wider rollout). Done when the runbook — JIRA and GitLab access, agent configs, and the manual MR-link step — is handed to the new team.
- **What the team needs:** feedback from whoever inherits the pipeline — does it work for them, on more examples and more cases?

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **30 September 2026, end of day** | Milestone 1 check-in deadline. Submit on LEAP. |
| **30 September 2026** | Team registration closes. The last day to start a new team. |
| **15–30 September 2026** | Milestone 1 mid-checkpoint window (closed with this session). |
| **16 September – November 2026** | Milestone 2 (teamwork and scaling). Teams scale their solutions and submit them for the Grand Final. The Quick Start Guide asks teams to build an AI factory for real project work and use it by the end of November. |
| **7 October – 2 December 2026** | The remaining nine weekly sessions, with **27 demo slots** in total. Book a slot through your AI coach. |
| **~14 October 2026** | ABCR-Team: recurring report with tickets processed and cycle time per stage (deck: "next 2 weeks"). |
| **~28 October 2026** | ABCR-Team: QA-specific agents and end-to-end test support (deck: "next 4 weeks"). |
| **1 November 2026** | Global Blues Team: Japan release complete. |
| **End of November 2026** | Global Blues Team: AI factory across the full SDLC in the PDF Invoicing team (talk). |
| **Q4 2026 / end of 2026** | Global Blues Team: test suite automated by AI and run in every iteration. |
| **December 2026** | Grand Final and winners' award. |
| **Wednesday 7 October 2026** | Next inspirational session, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST. |

- **PHUS-PODS:** no owner or calendar date is set yet for either next step.
- **Eligibility:** at least one team member must finish the self-study course for the team to be eligible to win. No date was restated this week (Session 16 gave the end of the program in December 2026).

## Action items
- **All teams** — submit the [Milestone 1 check-in](https://epa.ms/milestone-1-guide) on LEAP **by the end of day on 30 September 2026**. Set aside up to an hour and do it together. The quickest way: record a team call, take its transcript, and give it to the program's assistant to generate the check-in.
- **All teams** — report where you honestly stand. You do not need a working AI factory to submit.
- **Teams that joined late** — submit one artifact as it is, even without a working factory.
- **Anyone who wants to start a team** — register it by 30 September 2026; registration closes that day.
- **Participants without a team** — open LEAP, go to *Teams*, find teams from your account or project and offer to help; or use [the team finder](https://epa.ms/ai-run-26-teams).
- **Team members** — check the participant list for colleagues who have no team yet and invite them to join.
- **All teams** — make sure **at least one member finishes the self-study course**, or the team cannot win.
- **Everyone, especially new participants** — open the [Quick Start Guide](https://epa.ms/internal/ai-run-2026-101-guide), download your own copy, choose your role and follow its checklist. Work through the roadmap together on regular team calls.
- **Everyone** — share the guide with colleagues using its *Share* button, and send the org team feedback on what is helpful and what is missing.
- **Teams that want to demo** — coordinate with your AI coach to book one of the 27 remaining slots. If you have no coach, contact the org team directly.
- **Anyone with questions for Global Blues Team** — post them in the session Q&A; Andras Puskely offered to answer there.

## Notable details
- **The Global Blues Team live demo showed a guardrail, not a fix.** All real tickets were already resolved, so Andras Puskely ran the command on a ticket that had already been fixed on another branch:
  - It logged the start time, read the ticket from Jira, and noticed the ticket was already developed and had comments. It did not stop; it kept exploring.
  - It found four commits for the ticket on a different branch, and checked whether they could be cherry-picked onto the current branch, which had a different base.
  - It produced a root-cause analysis and managed the branches by itself.
  - The only Jira change it makes is moving the ticket to *In development*, so people can see it is being worked on. Otherwise it does not change Jira.
  - It then **stopped and escalated to a human** after reaching three blockers. Those named were a schema change, which the agent may not make by itself, and a scope larger than a simple fix that would touch several areas.
  - By default it works on the branch that is checked out; a different branch can be passed as a parameter.
- **The Global Blues Team fix report,** shown from an earlier run (the most expensive one, according to Andras Puskely), lists the model used, run time, tokens and estimated cost; a summary of the ticket; the root cause; the fix; the tests added; and what is still needed but out of scope. It stays small on purpose: "It's a bug fixing skill", not a general developer tool.
- **The Global Blues Team demo slide names ticket PDFINV-1276** ("Do not send Monaco DS email when template content is missing"), created and merged the same day, 17 September 2026.
- **The ABCR-Team demo ran in Kiro.** The developer picked the agent from a dropdown and passed a Jira ticket. After each stage the developer reviewed the artifact and approved the next stage. The specification stage was skipped because the change was small. At the end, the chat showed a summary of all stages and a link to the new PR in Bitbucket.
- **The ABCR-Team pipeline handles three kinds of repository** — frontend, BFF and CMS — from the same flow.
- **The PHUS-PODS demo route** (deck) follows ticket EPMCDMETST-61286: the pipeline flags a real plugin gap; gap ticket EPMCDMETST-61709 leads to plugin MR !45; a re-run matches the new plugin and opens config MR !46; and `curl` calls to `/health` and `/registry` show the watchdog running. In the session, Oleksandr Burkovskyi played a recording, sped up because time was short: the command read the ticket, posted its assessment to Jira, waited for his approval, wrote the config, ran the code-review skill and opened the pull request. He then showed the real ticket's Jira history — quality gates, plugin assessment, pull request — through to closure.
- **Each demo slot was 10 minutes** (11 for PHUS-PODS on the deck). The host thanked the teams for preparing and doing dry runs.

## Open questions / Q&A
- **One audience question was answered: can people without a team still join?** Yes. Go to LEAP, open *Teams*, see which teams from your account or project take part, and offer to help.
- **No questions were taken for the presenters.** Andras Puskely asked people to post questions in the session Q&A.
- **Global Blues Team's own open question (deck), not answered in the session:** "If Dark Factory runs unattended — what is the right human gate before a PR merges?"
- **Global Blues Team figures do not line up exactly.** The talk said about 23 bugs since the beginning of September; the deck says ~25, with results from May to September 2026. The ~$2.50 cost per ticket is metered across 10 tickets. The headline "$44 for engineering days" was not broken down or explained.
- **Global Blues Team names differ across sources.** The skill is *resolve-bug* in the talk and on the architecture diagram, and *deliver-ticket* in the slide text and demo route. The demo slide names ticket PDFINV-1276, the demo route names PDFINV-1221, and the live demo used an already-resolved ticket whose number was not read out.
- **Global Blues Team output comparison:** it was not explained whether the "~15,000 lines of code / month / developer" baseline is the peer average or something else, or whose output the 4.7× figure measures.
- **ABCR-Team counts:** the deck reports 841 review runs over 418 PRs; the talk said "over 800 PRs". The 60% clean rate and the ~$0.80 per run were said in the talk but are not on the deck. There is no cycle-time baseline yet.
- **PHUS-PODS figures come from one run on one ticket type.** The "7%" is phrased differently: the deck says human oversight is close to 7% of the time saved; the talk said it is about 7% of the human time spent before. The cost is a single "~$1 vs 3 days" spot check.
- **PHUS-PODS tooling and ownership:** which AI coding tool runs the watchdog pipeline was not clearly stated in the recording. Who will own the pipeline long term, and when, is not decided yet.
- **AI coach numbers:** the host said 12 coaches joined this week; the deck shows 152 coaches, against 142 in the Session 16 deck (+10). No explanation was given.
- **Quick Start Guide gaps:** the roadmap has five phases for building the factory, but only four steps were named in the talk. The milestone section after *Winning criteria* is still being written; its content and release date were not given.
- **What Milestone 2 requires** was not described in this session.

## Glossary
- **AI/Run Mission 2026** — EPAM's company-wide program in which teams build AI-native delivery systems ("AI factories"), running June to December 2026.
- **AI Factory** — the AI-native delivery system a team builds: agents, pipelines and human gates that produce working software.
- **Dark Factory** — an AI factory that runs unattended, with no person watching the run; Global Blues Team lists it as planned, not deployed.
- **Milestone 1** — the mid-program check-in; teams submitted a check-in on LEAP between 15 and 30 September 2026.
- **Milestone 2** — the teamwork-and-scaling stage, 16 September to November 2026, ending in Grand Final submissions.
- **Quick Start Guide (101 guide)** — the program's guide with role checklists, the AI factory roadmap, milestone guidance and links.
- **Roadmap** — the section of the Quick Start Guide that lists the steps a team works through: team alignment, five phases of building the factory, milestones and winning criteria.
- **Winning criteria** — the requirements a strong final submission must meet; the guide offers them as a self-review checklist.
- **LEAP** — the internal portal hosting the program: team pages, the team list and milestone submissions.
- **AI coach** — an assigned mentor supporting a team of four or more members.
- **Dry run** — a rehearsal of a team's demo with the org team before the live session.
- **WIDE / DEEP** — the two parts of the self-study course: WIDE covers every role at breadth, DEEP goes into the learner's own role.
- **AI maturity Level 3 (L3, AI-native)** — the level the program trains toward, where agents carry out delivery work under human governance.
- **SDLC** — software development life cycle: the stages from requirements to release and support.
- **Pull request (PR) / merge request (MR)** — a proposed code change submitted for review before it is merged; Bitbucket and GitHub say PR, GitLab says MR.
- **Draft PR** — a pull request marked as not yet ready to merge.
- **Orchestrator agent** — an agent that starts other agents in order and passes work between them.
- **Stage agent** — an agent responsible for one step of a pipeline, such as intake or implementation.
- **Artifact** — a file a pipeline step produces for the next step or for human review.
- **Guardrail / escalation** — a rule that stops an agent and hands the task to a person when a condition is met.
- **Root-cause analysis** — finding the underlying reason for a bug, not only its symptom.
- **Cherry-pick** — copying specific commits from one branch onto another.
- **Blast radius** — how much of the system a change could affect.
- **Test-driven development (TDD)** — writing a failing test first, then the code that makes it pass.
- **Quality gate** — an automatic check (tests, type check) a change must pass before it moves on.
- **Smoke-test suite** — a short set of tests that checks the main functions still work after a change.
- **Regression suite** — the full set of tests that checks old features still work after a change.
- **Spec-driven development** — writing a specification first and generating or checking code against it.
- **Feedback-loop rules (memory files)** — rule files an agent reads on every run, updated from past mistakes so the same error does not repeat.
- **Monorepo** — one repository that holds the code for many projects or apps.
- **BFF (backend for frontend)** — a backend service built for one specific frontend.
- **CMS** — content management system.
- **MCP (Model Context Protocol)** — a standard way for AI agents to call tools such as Jira or git.
- **Codegraph** — a searchable map of how the code in a repository is connected.
- **Playwright** — a browser-automation tool, used here to check a bug fix in the local app.
- **Session summary file** — ABCR-Team's per-stage note of the agent's main decisions, committed with the code.
- **Watchdog** — a monitoring service that tracks a system metric and acts when a threshold is crossed.
- **Plugin registry** — the catalog of existing watchdog plugins that the PHUS-PODS pipeline checks before writing new code.
- **Gap ticket** — a linked Jira ticket raised when a needed plugin does not exist yet.
- **IIS** — Microsoft Internet Information Services, a Windows web server; its queue depth is one of the metrics a watchdog tracks.
- **On-premises (on-prem)** — software that runs on the customer's own servers, not in the cloud.
- **YAML** — a plain-text format for configuration files.
- **GitHub Copilot / Claude Code / Kiro** — AI coding assistants used by the demo teams.
- **Opus / Sonnet / Haiku** — Anthropic's Claude model tiers, from most capable (and most costly) to fastest and cheapest.
- **Jira / Confluence / Bitbucket / GitLab** — issue tracker, wiki, and code-hosting tools used by the demo teams.
- **ROI** — return on investment.

## Where to follow up
- **Global Blues Team** — Andras Puskely, Global Blue account (0056-GBL-NMNA). Questions go to the session Q&A. No repository or public link was given.
- **ABCR-Team** — Andriy Hromyak and Roman Nebir, ABG account (0477-ABCR-WEB3). No repository or public link was given.
- **PHUS-PODS** — Oleksandr Burkovskyi, Philips account (0289-PHUS-PODS). The team asks for feedback from whoever inherits the pipeline. No repository or public link was given.
- **Demo slots** — ask your AI coach; if you have no coach, contact the org team.
- Session recording (EPAM VideoPortal):
  https://videoportal.epam.com/video/mYR3PWAJ
- AI/Run Mission 2026 Quick Start Guide:
  https://epa.ms/internal/ai-run-2026-101-guide
- Milestone 1 check-in template and guide:
  https://epa.ms/milestone-1-guide
- Find a team or teammates:
  https://epa.ms/ai-run-26-teams
- Program AI assistant:
  https://epa.ms/ai-run-mission-assistant
- Program information and registration:
  https://epa.ms/ai-run-2026
- Org team email: OrgAIDeliveryProgram@epam.com
- Next session: Wednesday 7 October 2026, 8:30–9:15 AM ET / 13:30–14:15 BST / 14:30–15:15 CEST / 18:00–18:45 IST.
