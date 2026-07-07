# Block 3 — Client Infrastructure and Mixed Teams

⏱ 12 minutes | Learning Outcome: **W4**

---

## 3.1 The client mostly owns the environment

Most client-facing AI Factory setups will not run in an ideal EPAM-owned environment. The client may require work to happen inside their repositories, CI/CD, identity provider, data platforms, cloud accounts, observability stack, and approved AI tools.

That does not weaken the Factory model. It changes the setup task.

The Factory must become portable:

- prompts and role packets survive tool substitution;
- artefact formats survive repository and platform differences;
- gates survive approval workflow differences;
- evidence survives audit requirements;
- orchestration survives when direct integration is blocked.

![A portable Factory setup under client constraints: prompts and role packets, artefact formats, gates, evidence, and orchestration each survive a different kind of substitution or boundary](diagrams/portable-factory-setup.svg)

You are not deploying a favorite tool. You are reconstructing an operating model under client constraints.

---

## 3.2 The client may own the role

Mixed teams are normal. EPAM may own a role, the client may own it, or both sides may share it.

Clients often do this because they want delivery outcomes and competence retention at the same time. They want EPAM acceleration. They also do not want the knowledge of how the work is done to disappear into a supplier black box.

| # | Ownership mode | What the Factory must make explicit |
|---|----------------|-------------------------------------|
| 1 | **EPAM-owned** | EPAM owns execution, review pattern, and evidence |
| 2 | **Client-owned** | Client owns authority; EPAM defines integration and support points |
| 3 | **Joint** | EPAM and client split framing, execution, review, and approval |
| 4 | **Advisory** | EPAM provides method, templates, prompts, coaching, and review |
| 5 | **Capability-building** | Client participates to retain competence; practices must be visible |

The question is not "who is on the team?" The question is "who owns each artefact and decision?"

![Five ownership modes for a mixed EPAM/client Factory — EPAM-owned, Advisory, Joint, Capability-building, and Client-owned — grouped from EPAM-led through shared to client-led](diagrams/ownership-modes.svg)

---

## 3.3 Capability transfer is part of the outcome

If the Factory hides too much, the client may resist it. Not because the result is poor, but because the client sees competence leaving the organization.

An AI Factory network should make capability transfer explicit:

- which client roles must be able to run or review the Factory;
- which prompts, templates, and gates are visible to them;
- which decisions remain human-owned on the client side;
- which artefacts become part of the client's operating model;
- which parts EPAM keeps as reusable accelerators.

![Capability transfer map showing the visible Factory practices clients need: runnable or reviewable roles, visible prompts and gates, client-owned decisions, client operating-model artefacts, and EPAM reusable accelerators](diagrams/capability-transfer-map.svg)

The best Factory setup gives the client confidence in the outcome and confidence that they are not losing the ability to govern it.

---

## 🔍 Check your thinking — Block 3

1. Which part of your current delivery flow would the client insist on keeping inside their infrastructure?
2. Which role would the client most likely keep or co-own to retain competence?
3. What would you make visible to the client so they trust the Factory instead of treating it as a black box?
