# ATX activity map (sample fallback)

> Sample input for K 2.D.11. A PROD/BA on the billing-assistant feature maps their recurring requirements activities to ATX delegation archetypes. Each activity is scored H/M/L on the eight Cognitive Load Map dimensions (only the four most decision-relevant are shown here); the **archetype** and the **human-owned gate** are the load-bearing columns.

| Activity | Decision determinism | Exception freq | Compliance/risk | Input structure | Archetype | Human-owned gate |
|---|---|---|---|---|---|---|
| Draft acceptance criteria from a user story | M | M | L | M | Agent-led + Human Oversight | Final AC acceptance |
| Draft a requirements spec / PRD section | M | M | M | L | Agent-led + Human Oversight | Final spec acceptance |
| Maintain the traceability matrix | H | L | L | H | Fully Agentic | Notify on an orphaned requirement |
| Backlog refinement / de-dupe | M | M | L | M | Human-led + Agent Support | The priority call |
| Stakeholder elicitation prep | M | M | M | L | Human-led + Agent Support | Stakeholder selection (politics) |
| Defect triage (severity × reach) | M | H | M | M | Human-led + Agent Support | The release-block call |
| Release-comms draft | M | L | M | M | Agent-led + Human Oversight | Sign-off on the outbound message |
| Scope / exclusion decisions | L | H | H | L | Human Only | The whole decision |

**Top agent-led candidate (volume × value):** *Draft acceptance criteria from a user story* — high volume, repeatable, and the judgment lives in the review, not the generation. Carry this row into K 2.D.11.
