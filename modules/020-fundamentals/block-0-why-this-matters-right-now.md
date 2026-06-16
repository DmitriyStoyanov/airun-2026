# Block 0 — Why This Matters Right Now

⏱ 12 minutes

---

AI now writes more code than people ever did, and is taking on work that used to require humans end-to-end. The number of software systems in the world keeps growing exponentially — the demand for building, integrating, and operating them is not shrinking. It is shifting.

In 2026, the question for delivery teams is not whether to use AI — it is how to do the same work differently. Smaller teams. Faster cycles. More business context per person. Shared responsibility with clients from strategy through operations.

Throughout this course, hold one mental model: every system starts from a signal — a market need, a business problem, an organizational shift. From signal to running system, through every SDLC stage from strategy to decommission, there are roles, decisions, and artefacts. Your work as an AI-native practitioner is to understand how that flow runs today — and how it changes when AI agents take part in it.

---

In 2023, the question was: *"Should we use AI in our projects?"*

In 2024, the question became: *"Which tools should we use?"*

In 2026, the question is different: **"Why is our team not getting the results everyone else is talking about?"**

If you have used GitHub Copilot, Cursor, CodeMie, DIAL, or Claude Code in your work — you have already crossed the first threshold. You know AI can help. You have seen it save time on a specific task.

But here is what most teams discover after 3–6 months of "using AI":

- Individual developers are faster. The team velocity has not changed.
- Prompts that work for one person do not transfer to anyone else.
- Metrics are missing. Leadership asks for ROI, and it is hard to give a data-backed answer.
- One person on the team is the "AI person." Everyone else watches.

This is not a tooling problem. **This is an operating model problem.**

This section — 0.2 AI-Native SDLC Fundamentals — exists to give you the mental model, the shared vocabulary, and the diagnostic tools to move from "we use AI" to "we deliver with AI."

It will make you a productive participant in an AI-Native delivery team — regardless of your role. The goal is fluency in the operating model, not deep AI expertise.

---

## What you will cover

| # | Block | Topic | Time |
|---|-------|-------|------|
| 1 | 0 | Why this matters right now | 12 min |
| 2 | 1 | AI-Native vs AI-Assisted. Software 3.0. L3 as an operating model | 15 min |
| 3 | 2 | AI Factory. Key SDLC stages. Artefacts as the unit of delivery | 20 min |
| 4 | 3 | AI Maturity Matrix: 5 dimensions, L1 → L2 → L3 (incl. 30 min LEAP pre-read) | 60 min |
| 5 | 4 | Individual vs Team vs Org AI Gains | 10 min |
| 6 | 5 | Anti-patterns that block progression | 13 min |
| 7 | 6 | Shared vocabulary: 10 terms | 12 min |
| 8 | 7 | The AI Factory in depth: four pillars, the 3 × 3 matrix, the 8-week ramp | 15 min |
| 9 | 8 | Wrap-up and bridge to Kata | 5 min |
| 10 | | **Theory: Wide total** | **~162 min** |
| 11 | | **Wide Kata (3 exercises)** | **~115 min** |
| 12 | | **Total Section 0.2 (Wide)** | **~277 min** |

This document covers the Theory portion (~162 min, including ~30 min of LEAP pre-reading inside Block 3). The Wide Kata follows separately and takes an additional ~115 minutes.

---

## The 10 delivery roles this course is built for

This course is **T-shaped by design**:

- the **Wide foundation** — shared AI-Native SDLC fluency for everyone, role-neutral but technical (this section, and everything in `ai-native-sdlc-foundation/`);
- **10 Deep tracks** — specialized application of the same ideas for your primary role, each track delivered as its own module alongside this foundation.

You are reading the Wide foundation now. After completing it (and its Kata), you move on to **one** Deep track — the one matching your primary role. The course covers **10 role tracks**:

| # | Role track | Scope | Typical contributions in AI-Native SDLC |
|---|------------|-------|-----------------------------------------|
| 1 | **Consulting / SME** | Business/industry strategy, use cases, ROI, domain context, advisory across delivery. | Frames the AI opportunity for the client, owns discovery quality, translates business signals into delivery scope |
| 2 | **Product Management / BA** | Vision, scope, requirements, specs, acceptance criteria, traceability. | Turns the opportunity into an executable spec — stories and acceptance criteria with embedded eval criteria — and owns the traceability chain across handoffs |
| 3 | **Design & Experience** | UX, journeys, prototypes, validation. | Owns reusable, spec-driven design assets (Promptframes, CONTEXT/SPEC) and validates flows with synthetic personas |
| 4 | **Architecture** | Solution structure, integration, NFRs, ADRs, standards. | Designs the system around AI capabilities and limits, owns ADRs, defines integration patterns and guardrails |
| 5 | **Engineering** | Implementation, code quality, unit tests, repo practices. | Builds with AI in the loop — code, tests, reviews — owns the implementation and the context files agents read |
| 6 | **Quality** | Test strategy, automation, defects, release confidence. | Generates and curates test cases with AI, owns evaluator definitions, validates AI output against quality gates |
| 7 | **Data** | Data lifecycle: discovery, modeling, contracts, pipelines, quality, governance. | Owns the data lifecycle end-to-end — contracts, pipelines, transformations — and gates data quality, lineage, and governance |
| 8 | **Infrastructure & Operations** | Environments, CI/CD, reliability, observability, cost, incidents. | Operates the platforms agents run on, owns AI cost, telemetry, and reliability of the agentic stack |
| 9 | **Security** | Security, compliance, privacy, access, risk, audit, threat modeling, incident response. | Owns the security/compliance/privacy boundary around AI usage — threat-models agent designs, gates permissions, validates outputs for risk |
| 10 | **Delivery & Project Management** | Governance, planning, staffing, risks, reporting, coordination, presales support, rollout, continuous improvement, and AI-assisted delivery practices. | Owns delivery governance, planning, staffing, and risk; sets the AI operating model and reports delivery metrics including AI ROI and adoption |

As you read the Wide foundation below, keep your own role in mind — at the end of each block, ask yourself: *"What artefact does this idea produce for someone in my role?"* That mental rehearsal makes your Deep track much faster to absorb.

---

## 📌 Recap & next

**What you set up in this block:** the framing for the rest of the section — why 2026 is an operating-model conversation, not a tooling one; the 10-role landscape the course is built for; and the three baseline questions you will answer with data by Block 3.

**Next — Block 1:** the three software paradigms (Software 1.0 → 2.0 → 3.0), the precise difference between AI-Assisted and AI-Native, and what it means for L3 to be an *operating model* rather than a toolset.

---

## 🔍 Check your thinking — before you start

Take 60 seconds. Answer honestly:

1. On your current project — what percentage of your team uses AI tools daily?
2. Can you name one AI-produced artefact that was reviewed and committed to your project repository in the last sprint?
3. If your AI Champion left the team tomorrow — would the team's AI usage change significantly?

Keep your answers in mind. You will revisit them in Block 3.
