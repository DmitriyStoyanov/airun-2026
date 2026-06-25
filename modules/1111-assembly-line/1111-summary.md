---
type: module-summary
module: 1111-assembly-line
track: foundation
prerequisites: [010, 020, 030, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
time_minutes: 150
page_budget: 1.5-2-a4
last_reviewed: 2026-06-25
---

# Module 1111 — Final Assembly Line · Summary

## In a nutshell

You arrive at the final module with one role-agent spec from each role module — a Skill or sub-agent per role, grounded to your running case. Ten faster specialists don't move team velocity; a running line does.

Here you wire those specs into one factory, drop in a single feature, and run the whole SDLC end to end. The anchor for the module is **the line is the product**: specs become a delivery system only when one feature travels through all of them in order. The value of the run is the broken handoffs it exposes, not the artefacts it produces. This final module is for everyone who completed the role modules — no role split.

## Where this sits

- **What it covers.** You assemble ten role-agent specs into one hand-wired AI Factory, run a feature down the line, and read where the handoffs break. You also spot the decisions a person must still make, then write a run record and next-run improvement suggestions your project team can review.
- **Who it's for.** All ten delivery roles together — this is the final, integration module, with no Wide/Deep split.
- **Where it sits in the program.** The last module, after the three foundation modules (010/020/030) and all ten role modules (100–1000). It consumes the role-agent spec each of those modules produced; it carries nothing forward inside the course — its output goes to your project team.
- **The shift it sets up.** From ten role-agents that each work on their own (L2-style point tools) to one governed delivery line you can run, inspect, and harden as a team (L3).

## Why this matters for you

This is the module where the ten specs stop being separate exercises and start being one delivery system. Running the line is the only way to see where it actually breaks — and it rarely breaks inside a subagent; it breaks at the handoff between two of them. The honest run that stalls on a missing acceptance criterion tells your team exactly which seam to fix first. A clean demo, where you quietly hand each subagent what the previous one should have carried, hides exactly the handoff gaps you need to find.

![Why the run that stalls beats the clean demo: a staged demo hand-feeds context and reports every handoff clean, learning nothing; an honest run uses saved files only, stalls where context is missing, and names the seam to harden first.](diagrams/summary-honest-vs-staged.svg)

## Topic recap

The Theory runs in five short blocks, then a hands-on build — here's each in brief.

- **The line is the product (Block 1).** You finished the role modules with one role-agent per role, each working on its own. None of them is a delivery system. The system appears when one feature travels through all of them in order — consulting hands a brief to product, product a spec to design, on down to delivery. That chain is the line, and the line is what this final module builds.
- **A System of Agency has seven visible parts (Block 2).** Turning role prompts into a governed workflow takes seven inspectable parts. Each is tied to a file you can open: the subagent registry, handoff graph, context substrate, run protocol, human gates, verification layer, and telemetry/run record. The handoff files are the learning object. You make the work inspectable enough to see what needs hardening next; you are not building an autonomous robot.
- **Seams and the honest run (Block 3).** A seam is a file moving from one subagent to the next — and that's where the line breaks. You read each handoff by following the artefact and asking whether the next subagent got what it needed or improvised. Mark each one: clean, under-supply, over-supply, missing, or routing. The run you don't stage is the one worth doing; a stall is a finding, not a failure.
- **Human gates (Block 4).** An AI-native line is not an autonomous one. A human gate is a point where the line pauses and a person decides — cut scope, accept a risk, clarify an ambiguous requirement before the spec hardens around a guess. Each role module named the decisions its role keeps; the line inherits all of them. A gate that should have fired and didn't is as much a finding as a broken seam.
- **Self-improving pipelines and Human-in-the-Loop (HITL) handoffs (Block 5).** The run does not disappear after the recommendation. Delivery frames the run with `factory-run-brief.md`, including human-owned decisions and expected HITL handoffs. It closes the run with the release plan (`runs/<feature-slug>/1000-release-plan.md`) and `improvement-suggestions.md`. The loop is governed: Run → Evidence → Improvement proposal → Human decision → Factory patch → Next run. A human handoff is designed at the line level: trigger, owner, evidence packet, decision options, return path, and audit trail.
- **The build: three destinations and the Factory Run Pack for this course.** Your learning route has three destinations. You inspect the worked golden-reference run, build and run your own hand-wired factory, then reuse a ready-made EPAM factory such as sdlc-factory from the marketplace. Run one work item, one pass per subagent, in low-cost mode. The output is a version-controlled Factory Run Pack with the Delivery frame, wiring files, feature, transcript, subagent outputs, evidence files, recommendation, improvement suggestions, and run record.

![One feature down the line: the ten subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — each arrow a handoff seam you read and mark.](diagrams/summary-the-line.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| **AI Factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) | The delivery line itself — one work item (feature, task, deliverable, …) flowing through every role end to end, not a toolbox of separate agents. |
| System of Agency | The layer that turns role-specific agent specs into a governed delivery workflow; here it has seven inspectable parts. |
| seam | A file handed from one subagent to the next — the point where a line usually breaks. |
| human gate / **Human-in-the-Loop (HITL)** handoff (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#human-in-the-loop-hitl`) | A point where the line pauses for a person to decide (cut scope, accept risk, clarify a requirement) and then records how that decision returns to the line. |
| **subagent** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#subagent`) | One role's agent running inside the factory line, reading the upstream file and writing its own output. |
| **skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#skill`) | A reusable instruction pack a role-agent spec can be packaged as. |
| **running case** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#running-case`) | The single scenario carried across every module; the feature you run through the line comes from it. |
| **sdlc-factory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#sdlc-factory`) | A ready-made EPAM factory you reuse and compare against your hand-wired run at the required Destination 2. |

## Key takeaways

1. Wire all ten subagent slots, even for roles you didn't complete — drop in a fallback spec so every slot exists and the feature can travel the whole line.
2. Run one feature, one pass per subagent, in low-cost mode — record the seam instead of rerunning a subagent until it looks clean.
3. Don't steer the line past its own seams; when a subagent asks for context it should have received, log the gap and which upstream subagent should have carried it.
4. A finding is concrete — it names the two subagents and the file the break happened on; "better cross-role communication" is not a finding.
5. Produce at least 3 seam findings, at least 2 human-gate / HITL observations, and one improvement suggestion with next-run validation. Then commit the Factory Run Pack — the honest run, stalls and all, is the deliverable.
