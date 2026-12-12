Knowledge Check

1. The four Wide gates are value, usability, feasibility and viability, and Deep adds Model Risk (checklist item: is there an eval set and drift monitoring showing the model behaves reliably, e.g. hallucination rate within threshold?) and Data/Ethical Risk (checklist item: are consent, provenance, privacy and bias of the data confirmed, with a way for users to contest decisions?).
2. Example: signal "30% of claims tickets are repeat status requests" → Decision Memory entry "pursue claims-status agent, no-AI FAQ baseline rejected, dated and owned" → actions "build eval set from 200 tickets" and "get legal sign-off on data use" → backlog item "Claims-status agent spike", which links to the memory entry ID, which links to the action IDs and the source ticket export, so an auditor can chain backlog → entry → actions → signal.
3. The Final-Kata agent must be grounded in a specific project, which a generic agent.md isn't, and three project-grounded sections are:
   - Description/Inputs & outputs: it names real file paths such as 01-context-brief.md and 05-canvas.md.
   - Decision rules: they carry project numbers, e.g. a ROI range with a named benchmark for Meridian.
   - Escalate/Examples: they list the human-owned decisions (problem selection, ethical go/no-go) and a real Meridian good run, refusal and tricky case.

Self-Reflection (these ask for your own practice, so these are suggested answers to adapt)

1. The opportunity briefs, context packs and Decision Memory entries that live version-controlled in the repo would survive past the engagement, while decks, meeting notes and unwritten SME judgment would decay.
2. Typical gaps are the no-AI baseline, the binding-gate verdict, the Responsible-AI section and the "we will know we are wrong if" clause, and they show up as spec ambiguity in PROD/BA, build-vs-buy without a baseline in Architecture, and late surprises in Compliance.
3. It would run on a teammate's machine only if all its inputs are repo paths, its rules have numeric tests and its examples are filled in, so if they'd have to ask me for context, it isn't ready yet.