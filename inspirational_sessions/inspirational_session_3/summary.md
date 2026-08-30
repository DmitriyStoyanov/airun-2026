# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #03 — Summary

**Date:** 24 June 2026 · **Session:** Inspirational Session #03 (Week 3 of AI/Run Mission 2026) · **Duration:** ~45 min (8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, organizer) · Kiryl Domnitch (organizer, Q&A) · Mikalai Huryn & Artem Horbunov (Agentic AI Open Metadata Platform) · Anton Antanovich (System Cortex AI) · Anastasiia Zhukova & Ahmed Azhazh (AI-Assisted EKS Migration)
**Sources:** slide deck (PDF) + meeting transcript (VTT)

## TL;DR
Three Gold-Award teams from AI/Run Mission 2025 told their stories so this year's participants can form teams with realistic expectations. The recurring lesson: pick one real, painful client problem, show working slices early and often ("demo-driven development"), and treat the people on the team as the deciding factor — the technology changes, the team is what gets you to the finish line. Team registration is open now and closes 8 July; the teamwork phase starts 1 July.

## Context
This was the third weekly inspirational session of AI/Run Mission 2026, a six-month EPAM program whose goal is to build end-to-end, AI-native, self-improving delivery — orchestrated by humans — running in production by the end of 2026. Week 3 sits at the end of the self-study/groundwork phase: the WIDE self-study track is open, the Assembly Line track opens 25 June, and the teamwork phase begins 1 July. Host Maksim Ramanau opened with program status and a live demo of team registration, then handed off to three returning 2025 Gold teams to share honest retrospectives. Kiryl Domnitch and Maksim ran an extended audience Q&A to close. The next session is the following Wednesday, 1 July 2026.

## Core message
Winning teams don't win on technology — they win by solving a real client problem in small, demonstrable increments and by being a committed, trusted team. Every speaker converged on the same two points: start from a painful business problem (if it can be solved without AI, it isn't the right use case), and prioritize the people you build with over the stack you build on.

## Key points
- **Program goal:** build E2E AI-native self-improving delivery, orchestrated by humans, in production in 2026.
- **Scale so far:** 13,112 bootcamp participants; 7,132 have started self-study.
- **WIDE self-study progress:** 951 participants in progress (7.25%); 77 have completed it (0.58%).
- **Assembly Line track** of self-study opens 25 June 2026.
- **Team registration** is open on leap.epam.com and closes 8 July 2026; the teamwork phase begins 1 July 2026.
- **AI Coaches** are assigned to teams of 4+ members; the team's self-study completion ratio is a priority factor for coach allocation.
- **Demo-driven development** (Team 1's framing): focus on what matters → build a working slice → demo to the client → get feedback and adjust → repeat each increment. Increments are real and production-bound, not throwaway PoCs.
- **Three things that drove a Top-5 finish** (Team 1): proven before/after impact with data; no overengineering (a usable solution beats a "perfect platform"); continuous visibility via demos and client syncs across all six months.
- **The hard part is adoption, not building** — proving AI value, earning trust, and shifting user mindsets is harder than the engineering.
- **Use a real, production-intended project for the teamwork phase.** Self-study can use course examples or an adjusted version of your project; the second phase must build something real for production use, not for learning.
- **Cost model (per learning materials):** building cost is on EPAM's side, running cost is on the customer's side — build the factory on EPAM resources, then transfer it to the project to run. Spend EPAM tokens on designing reusable components that bring value, not on doing the project's own work.

## Decisions & deadlines
| Date | What it gates |
|---|---|
| 24 June 2026 | This session ("we are here"); Week 3 of the program |
| 25 June 2026 | Assembly Line self-study track opens |
| 1 July 2026 | Teamwork phase begins; next inspirational session |
| 8 July 2026 | Team registration closes |
| July – 15 Sept 2026 | Milestone 1 (teamwork): teams design delivery workflows on L3 principles; coaching, inspirational & demo sessions |
| 15 September 2026 | Mid-checkpoint / interim report |
| 16 Sept – November 2026 | Milestone 2 (teamwork & scaling): teams scale and advance solutions; submit for Grand Final |
| December 2026 | Grand Final and winners award |

## Action items
- **All participants —** complete the WIDE self-study part and progress your DEEP track individually (now, ahead of the teamwork phase).
- **All participants —** register your team on leap.epam.com by 8 July; you can register before finishing self-study and even as a one-person team, then add members later.
- **Teams —** before registering, gather and discuss: how to improve E2E delivery with AI and what preconditions you need; which AI tools you'd need; how to reuse self-study knowledge; how you'll measure success; what skills/roles you need; whether you can reuse AI Factory assets from the LEAP marketplace.
- **All participants —** sync with your Delivery Manager (DM): inform them of your team registration, confirm which AI tools the client has already approved, and share which additional AI tools your team might need.
- **In the registration form —** list client-approved AI tools (the list is editable later) and write a clear team description; both are searchable on LEAP to help similar teams and coaches find you.
- **Caution —** the team description field is publicly visible; respect NDA constraints (a private field for sharing with coaches/organizers is coming).

## Notable details
- **Team 1 — Agentic AI Open Metadata Platform for Data Lineage Management (client: Boden).** A stable five-engineer team (Mikalai Huryn, Artem Horbunov, Maksym Shtyka, Oleksandr Sereda, Anatolii Kochan) who had worked together 2–3 years and deliberately covered every delivery role themselves — no separate PM/BA/architect. They extended the open-source Open Metadata platform with AI agentic workflows to automate data-lineage tracking, cutting time-to-insight from days to seconds. Results: **$170,000** annual savings on potential COTS license costs; **0** production incidents across the past 10 releases since go-live; **40+** users engaged (architects, BAs, support, business users); **60%** lineage-visualization coverage (targeting 100%). Quote: *"First time got visibility of data element from end-to-end (even at the attribute level)."* — Kris Rakshit, Head of Solution Architecture, Boden. The solution is now part of an internal EPAM accelerator demoed to several clients, drives new AI requests, and is used daily. ([case page](https://epa.ms/ai-om-lineage))
  - **Tech:** GitHub Copilot to generate data-source connections; metadata documented as infrastructure-as-code; Open Metadata's built-in MCP server lets users chat with their data and run impact analysis ("if I add this attribute, what's the impact?"). Used in production, including by business analysts.
  - **Team 1's advice:** start with a real, painful problem (not a cool idea); keep scope small but finish something; show progress early; work like a product team; stay consistent; love what you do. Biggest mistake: waiting too long before showing results.
- **Team 2 — System Cortex AI (Anton Antanovich; one of EPAM's largest accounts — transcribed as "Walter's Kober," likely Wolters Kluwer).** A self-service AI co-pilot that navigates API docs, analyzes infrastructure, and models behavioral system requirements via a Behavioral Knowledge Graph, Infrastructure Impact Assessment, and Queryable Manifests — built to retain knowledge that leaves when people change projects or the company. The challenge: complex systems consumed 50–70% of BA time in knowledge gathering. Built on a knowledge graph with Graph RAG, Agentic RAG, and MCP on the client's GenAI enablement platform; tracks Apollo manifest-based configs, deployment states, and feature-flag hierarchies. **Tech stack:** AWS, Terraform, Kubernetes. Results: **1,500+** engineering hours saved; **$80K+** budget saved annually; **+30%** active users of AI capabilities; **−50%** analysis time/effort; query time down to **10 s** from 5 min; **+80%** volume coverage for knowledge gathering; early **NPS of 80**; onboarding cut from six months to one. Quote: *"…strongly recommend we extend the solution to other projects."* — DXG Content Technology Expert. The team was assembled across multiple EPAM streams (mixing AI-experienced and AI-new members) and later presented at a 3-day business-unit intensive.
- **Team 3 — AI-Assisted EKS Migration (client: a leading US property & casualty insurer).** Team 124 (Anastasiia Zhukova — PM, Ahmed Azhazh — Senior System Engineer, plus Andrii Kozak, Zhanna Zamsha, Oleg Bondarenko). Migrating 200+ diverse applications to Amazon EKS with AI-driven accelerators. Results: **1,400+** engineering hours saved; **$141K+** budget saved in 6 months; **7+ hours** saved per E2E run; onboarding cut from **14 days to 1**; **200+** software engineers supported by **11** people. The team went on to win the 2025 *Best Team on Account* award and helped their account win a new project that has tripled in size.
  - **Live demo (Ahmed):** a single "start the migration" prompt against a workload file orchestrates four MCP servers wired to AWS Lambdas — (1) migrate the repo GitLab→GitHub, (2) analyze the existing CI/CD pipeline and generate a new account-standard config and register it, (3) convert existing OpenShift (OCP) deployment manifests into a Helm chart (chart YAML, README, values file with ingresses, secrets, container resources). One prompt migrates an application in ~5–7 minutes. Also used HELM Transform, TEP Enabler, Secrets Migrator, AWS Bedrock, GitHub Actions, and Jira AI tags.
  - **Team 3's advice:** prioritize the people — choose teammates you trust and who'll have your back when the workload gets tough; technologies change, but the team is what gets you to the finish line. They credited internal team support and their coach, Raman Patel, for keeping motivation up and for help packaging technical work into compelling presentations.
- **Live registration demo:** Maksim walked through registering on leap.epam.com → AI Bootcamps → Mission 2026: select your primary project, name the team, set contact points (editable later), write a (publicly visible) description, list your AI tools and team members, and confirm NDA/DM/team-awareness checkboxes.

## Open questions / Q&A
- **Not enough teammates — can I create a team?** Yes. You can register a one-person team and add members later; joining an existing team is encouraged. Forthcoming LEAP functionality will let you find teams to join.
- **How do I register without knowing who's joined the program?** Functionality is rolling out (within the coming week) to see participants from your account so you can reach out before registering.
- **Can I register before finishing self-study by end of June?** Yes — register and continue self-study in parallel.
- **Will there be more AI-implementation-specific (vs. non-technical) demos, and real production examples?** (Oleg, Sergey) — Yes; the team plans to invite people who design and run AI factories to future sessions.
- **Open Metadata and alternatives?** (answered by Artem) — Open Metadata was chosen for being open source (single Docker command to stand up), zero license cost, and the best UI. Alternatives: **Collibra** (enterprise, paid; EPAM has a dedicated team and demo sites) and **Collate** (managed Open Metadata from the same developers). The **Open Lineage** standard format is compatible across these platforms, so AI-generated connections can be fed to most lineage tools.
- **When will transcripts be available?** The organizers will summarize every session and post written summaries on the program page (transcribed as "Kyiv page"); follow program updates.
- **Are the registration-form AI tools mandatory / client-approved only / updatable?** (Maria) — List tools approved by the customer; the list is editable later and is searchable on LEAP to find teams with a similar stack.
- **Can I form a team across projects? Is there a max team size?** Best to join with your own project, but gathering people from your account works too. No team-size limit — more people, bigger impact.
- **What does "production-ready" require, and how is it measured?** (Andrii) — By November / year-end, build E2E agentic pipelines in the customer's production environment and prove production usage. Last year teams had two months to deploy something into customer AI-SDLC pipelines; many secured client approvals within a couple of months. This year allows more time. Even if your project can't reach production, complete the self-study — and teams that unlock AI usage with a client will be weighted in winner selection.
- **Is the primary project tied to the team or the person?** To the team — specify the project around which you'll build your AI factory.
- **Can a client employee join our team?** (Aida) — No. The program is internal to EPAM; customers, customer employees, and other vendors' employees cannot be team members. Guidance on how to explain the program to clients is coming; clients can be kept updated and may attend inspirational sessions.
- **Specific topics, or anything AI? Internal or public?** Focus on what's most helpful to a client and on the program goal — building AI factories in production.
- **Can I use a different case in training than the one I'll implement?** (Volodymyr) — For self-study, yes (adjust to your project or use course examples). The second phase must build something real, intended for production, not learning.
- **Who bears the cost and ownership of the factory?** (Mate) — Building cost is on EPAM, running cost on the customer; build on EPAM resources and transfer to the project. Personal subscriptions are fine for self-study (no customer or sensitive data — EPAM know-how only). Spend EPAM-paid tokens on value-bringing components, not on the project's own delivery work.
- **I've rolled off to the bench — can I participate?** Yes — complete self-study, find a project, then ask whether they participate and join a team from that project.

## Glossary
- **AI/Run Mission 2026:** EPAM's six-month internal program to build end-to-end, AI-native, human-orchestrated delivery in production by end of 2026; runs June–December 2026.
- **AI Factory:** the production-grade, AI-native delivery setup a team builds and runs on a real project — the program's central deliverable.
- **WIDE / DEEP self-study:** the two tracks of the role-based self-study course — WIDE is the broad foundation; DEEP is the role-specialist track.
- **Assembly Line:** a self-study track that opens 25 June 2026.
- **L3 (AI-native):** the maturity target — delivery workflows designed around AI agents with humans orchestrating, vs. AI merely assisting.
- **MCP (Model Context Protocol):** a standard interface that lets AI assistants call tools and query systems (e.g., chat with your data, invoke a migration Lambda).
- **Graph RAG / Agentic RAG:** retrieval-augmented generation over a knowledge graph (Graph RAG) and agent-driven retrieval that plans multi-step lookups (Agentic RAG).
- **Open Metadata:** the open-source metadata/lineage platform Team 1 extended; **Collibra** and **Collate** are alternatives; **Open Lineage** is the interchange format standard.
- **EKS / OCP / Helm:** Amazon Elastic Kubernetes Service; OpenShift Container Platform; Helm is the Kubernetes package/chart manager — the migration moved apps OCP→EKS.
- **DM (Delivery Manager):** the EPAM role participants sync with on team registration and client-approved tooling.
- **Tokens (EPAM tokens):** EPAM-funded LLM usage budget; the program asks teams to spend it on designing reusable factory components, not on routine project work.
- **LEAP / leap.epam.com:** the EPAM platform hosting bootcamp registration and the AI Factory assets marketplace.

## Where to follow up
- Program information and registration:
  https://epa.ms/ai-run-2026
- Team registration (open until 8 July 2026):
  https://epa.ms/ai-run-26-team-registration
- AI Factory assets in the LEAP marketplace:
  https://epa.ms/air-run-26-assets-factories
- Team 1 case study — Agentic AI Open Metadata lineage:
  https://epa.ms/ai-om-lineage
- Registration platform: leap.epam.com → AI Bootcamps → Mission 2026
- Next session: Wednesday 1 July 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST
- Session summaries will be posted on the program page (follow program announcements).
