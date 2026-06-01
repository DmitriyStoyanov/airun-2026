# Human-Agent Teaming Strategy

**Parent skill:** [AI Business Strategy & Service Design](../skills/9-ai-business-strategy.md)
**Entry level:** Applied

## Description

Redefining employee roles and responsibilities when AI takes over parts of a process. Human-Agent Teaming Strategy covers how to redesign job functions, decision rights, and team structures when AI agents handle tasks that were previously fully human — making sure human expertise is directed at what AI cannot do and that accountability structures stay intact.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what an AI agent is in this context: a software system that perceives inputs, makes decisions, and takes actions in a workflow with minimal or no human initiation per action
- ability to distinguish between AI as a tool (human uses AI to complete their task) and AI as an agent (AI completes the task and the human supervises or reviews)
- ability to identify three ways AI agents change human roles: eliminating tasks, changing the nature of tasks (from execution to supervision), and creating new tasks (e.g. agent oversight, quality review, exception handling)
- knowledge of why redesigning human roles alongside AI introduction is necessary — what happens to service quality and employee performance when roles are not redesigned

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Choose one job role in a domain you work in (e.g. a copywriter, a customer service agent, a data analyst). List their five main current tasks. For each task, assess: will an AI agent fully replace this task, partially replace it, change how it is done, or leave it unchanged? Explain your reasoning for each | On-the-job activity | Very Low |
| Find one published case study of AI agent deployment in a business context (e.g. AI in customer support, AI in legal research, AI in financial analysis). Describe: what tasks the AI took over, what the human's role became after deployment, and what problems arose from the role transition that were not anticipated | On-the-job activity | Very Low |

### Questions for self-check

- What is the difference between a human using an AI tool and a human supervising an AI agent? — When using an AI tool, the human remains the actor: they initiate each action, provide the input, and decide whether to use the output. When supervising an AI agent, the AI is the actor: it initiates, decides, and acts — the human monitors the agent's behavior, reviews its outputs, and intervenes only when the agent fails or encounters an exception. The cognitive demands, skills, and accountability of these two modes are fundamentally different.
- Why can role redesign be more difficult than technical AI implementation for an organization? — Technical implementation has clear requirements, milestones, and deliverables. Role redesign involves people: their skills, identity, fears, and relationships with colleagues and customers. Employees whose tasks are automated may resist, disengage, or leave if the new role is not meaningful or adequately supported. Without deliberate role redesign, organizations get the cost of AI implementation without the quality improvement — humans perform a degraded version of their old role alongside an AI system they do not trust or understand.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to produce a task redistribution map for a defined team: a table showing each original task, what the AI agent does, what the human does, and the new accountability
- ability to identify the new skills required by employees whose roles shift from execution to supervision — and flag the training gap
- ability to design the human-facing interface for agent supervision: the oversight dashboard or review queue that gives humans visibility into what the AI agent is doing
- knowledge of how to communicate role changes to affected employees in a way that is honest about what is changing and respectful of their expertise

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Produce a task redistribution map for a three-person content operations team whose main tasks will be partially taken over by an AI writing agent. For each original task: describe the new AI contribution, describe the human's new role (reviewing, directing, exception-handling, or eliminated), and identify one skill the human needs to learn to perform the new role effectively | On-the-job activity | Medium |
| Design the agent supervision interface for a human reviewer who monitors an AI email drafting agent. The interface must show: the emails the agent drafted in the last 24 hours, the ones that were sent automatically, the ones queued for review, and the ones the agent flagged as uncertain. Wireframe the screen in Figma and annotate the key information hierarchy decisions | On-the-job activity | Low |

### Questions for self-check

- What is an exception handler role and why does it emerge when AI agents are deployed? — An exception handler is the human responsible for reviewing and resolving cases the AI agent cannot handle — ambiguous inputs, edge cases outside the agent's training, policy exceptions, and high-stakes decisions. This role emerges because AI agents perform well on frequent, well-defined tasks but fail on infrequent, novel, or complex cases. The exception handler role requires higher expertise than the original role because it handles only the hardest cases — this must be recognized in compensation and career design.
- How do you identify the training gap for employees whose roles shift from execution to supervision? — Compare the skills required for supervision (understanding AI output quality, identifying agent errors, formulating exception decisions, providing feedback that improves the agent) against the skills the employee currently has. The gap is usually: technical literacy to understand what the AI is doing, critical evaluation skills to assess AI output quality, and decision-making under uncertainty when the AI is wrong. Design training before deployment, not after complaints.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to lead a human-agent teaming design process: facilitate role redesign workshops with team managers and employees, produce a role architecture for the new human-AI team, and document the accountability framework
- ability to design the full operational experience for an agent-supervised human role: the oversight tools, escalation paths, feedback mechanisms, and performance metrics that define what success looks like in the new role
- ability to identify organizational risks in a proposed teaming strategy: skill atrophy in humans who no longer perform hands-on tasks, concentration of exception workload, and accountability gaps
- ability to write a role design specification that HR, legal, and management can use to update job descriptions and performance frameworks

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Lead a two-hour role redesign workshop for a team of six customer service agents transitioning to an AI-supervised model. Prepare the workshop agenda, facilitation guide, and output template. Produce a draft role architecture document: the new role name, the responsibilities retained, the AI agent's responsibilities, the new skills required, and the performance metrics that replace old volume-based KPIs | On-the-job activity | High |
| Design the operational experience for an AI agent supervisor role in a claims processing team. Define: the daily oversight tools (supervision dashboard, exception queue), the escalation protocol (when to escalate from AI-handled to human-handled), the feedback mechanism for improving the agent, and the monthly audit process the supervisor conducts. Produce a role reference card the supervisor can use | On-the-job activity | Medium |

### Questions for self-check

- How do you design performance metrics for a human role that shifts from execution to AI supervision? — Replace volume-based metrics (number of tasks completed) with quality and governance metrics: exception resolution accuracy, AI error detection rate, agent feedback quality score, and escalation calibration (were the escalations the human triggered appropriate?). Also include a strategic contribution metric: did the human improve the agent's performance over time through feedback? Purely volume-based metrics in a supervisory role incentivize approving AI decisions quickly rather than reviewing them carefully.
- What is skill atrophy and why is it a teaming risk that designers and strategists must plan for? — Skill atrophy occurs when humans stop performing hands-on tasks because the AI handles them, and gradually lose the ability to perform those tasks manually. This becomes a risk when the AI agent fails, is unavailable, or produces an incorrect output the human is no longer skilled enough to recognize or correct. Design mitigation: define which hands-on skills must be maintained and build regular practice into the team's workflow — even when the AI could handle the task — to keep human expertise operational.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define the human-agent teaming strategy standard for an organization: the framework for classifying AI agent deployment types, the required role redesign process, and the governance gates before a team transitions to agent-supervised operation
- ability to evaluate a proposed teaming strategy for an organization and identify systemic risks: skill atrophy, accountability voids, over-concentration of exception handling in one role, and inadequate training pipelines
- ability to coordinate the human-agent teaming design with HR, legal, and operations leadership — ensuring role changes are reflected in compensation, contracts, and labor relations
- ability to coach product and service design teams on human-agent teaming methodology and evaluate their teaming designs for organizational adequacy

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a human-agent teaming strategy standard for a service organization deploying AI agents across three departments. Define: the agent deployment classification (advisory / supervised automation / full automation), the required role redesign process and stakeholders for each class, the minimum training program for supervision roles, the accountability framework for agent decisions, and the de-automation protocol when a teaming design fails | On-the-job activity | Very High |
| Present a human-agent teaming strategy to HR leadership and department managers for a planned AI deployment that will change 40 roles across the organization. Prepare the presentation covering: what changes for each role type, the transition timeline, the training program, the new performance framework, and the safeguards against skill atrophy. Facilitate a Q&A and capture objections as open design items | On-the-job activity | High |

### Questions for self-check

- What is the difference between a human-agent teaming strategy and an automation strategy? — An automation strategy is primarily about what the AI replaces and the efficiency it produces. A human-agent teaming strategy is about what humans and AI accomplish together that neither could accomplish alone — it is additive, not just substitutive. A well-designed team uses AI for scale, consistency, and speed, and uses humans for judgment, exception handling, accountability, and relationship quality. The strategy defines the combination, not just the automation.
- How do you evaluate whether a human-agent teaming design has failed after deployment? — Monitor four indicators: the exception handling workload (if it is unsustainably high, the AI's scope is too broad), the human override rate (if it is very high, the AI is performing below what the team needs), employee confidence in the AI (if employees do not trust the agent, they will work around it), and service quality metrics for the customers served by the hybrid team. A failing teaming design usually shows multiple signals simultaneously — not just one KPI.
