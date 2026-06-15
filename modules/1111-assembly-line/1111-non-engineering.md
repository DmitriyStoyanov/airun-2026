---
type: assembly-module
module_id: 1111
title: Final Assembly Line — Non-Engineering Path
audience: non-engineering
last_reviewed: 2026-06-11
status: review
total_minutes: 85
tags: [assembly-line, ai-factory, capstone, non-engineering, subagents]
---

# Final Assembly Line — Non-Engineering Path

> For **Consulting, Product, Design, and Delivery** roles (levels 100 / 200 / 300 / 1000). You own
> the front of the line — the brief, the spec, the design, the rollout. You don't write code, and
> you don't need to in order to run a factory. Engineers take the [Engineering Path](1111-engineering.md).

⏱ ~85 minutes. By the end you can **read a factory run and explain it to a stakeholder**, and you'll
have **launched one task from your own spec**.

---

## What an AI factory is

An **AI factory** is an assembly line for knowledge work. One piece of work — a feature, a proposal,
a plan — travels from role to role, and each role is handled by a **subagent**: a small AI worker
with one job, one input, and one output. Consulting hands a brief to Product, Product hands a spec
to Design, on down to Delivery.

The point isn't that any one subagent is clever. It's that the **line** carries a piece of work all
the way through — the same way a real team does. A single fast specialist is not a delivery system;
the line is.

![An AI factory: your request enters, travels role by role with each role handled by a subagent, and a finished result comes out the other end; the value is the line, not any single agent.](diagrams/what-is-a-factory.svg)

## Why a factory beats winging it

The fast way to use AI is to type at it until something looks right — *vibe coding*. That's fine for
a throwaway sketch. It's the wrong way to deliver, because it leaves nothing behind: no record of
what was decided, no trail anyone can check, nothing to hand off.

A factory leaves a trail. Every step writes a file — brief, spec, design, plan — so a teammate can
pick it up, a reviewer can check it, and you can run it again and get the same shape. The factory
also stops and asks a person at the decisions that shouldn't be automated.

![Vibe coding versus an AI factory across handoffs, evidence, decisions, repeatability, reviewability, and scope: vibe coding keeps everything implicit with no trail, while the factory makes each explicit and inspectable.](diagrams/factory-vs-vibe-coding.svg)

## Seams and human gates — two things to watch

Two ideas are all you need to read a run:

- A **seam** is a handoff — the moment one role's output becomes the next role's input. A line rarely
  breaks *inside* a role; it breaks at the seam, when the next role didn't get what it needed and had
  to guess. (Example: the spec reaches Design with no failure-state described, so Design invents one.)
- A **human gate** is a decision the line must pause for instead of deciding on its own — cut this
  from scope, accept this risk, clarify an ambiguous requirement. The line carries the work and
  surfaces the decision; **you** make the call.

![What the line does versus what the human decides: the line carries work, runs each subagent, and surfaces decisions, while the human cuts scope, accepts risk, and clarifies ambiguity at the gates.](diagrams/human-gates-split.svg)

---

## Step 1 — Walk a finished run (~20 min)

Open the complete worked run at
[`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/).
It runs one small retail feature — letting a store associate look up a customer's online cart at the
till — all the way down the line. Read `README.md`, then the outputs in order:

![The ten subagents in run order — Consulting, Product, Design, Architecture, Engineering, Data, Infra/Ops, Security, QA, Delivery — each handing its output to the next.](diagrams/assembly-line-subagents.svg)

1. **`100-opportunity-brief.md`** — the Consulting/SME subagent researched the business case: who
   needs this, the pain, the one measurable outcome.
2. **`200-spec.md`** — Product turned the brief into scope and acceptance criteria (what "done" means).
3. **`300-design.md`** — Design described the screens and what happens when the lookup fails.
4. **`400`–`900`, `600`** — the engineering subagents turned the spec into a buildable, tested,
   secured shape. You don't need the technical detail — notice only that each one *reads the file
   above it* and *writes one file for the one below*.
5. **`1000-release-plan.md`** — Delivery packaged it into a plan and a recommendation: adopt, pilot,
   or defer.

Then read the evidence the run leaves behind — `seam-ledger.md` (the thin handoffs it found and which
role should have carried the missing piece) and `human-gates.md` (the decisions it paused for). The
run is deliberately **honest**: it shows where the line was under-supplied, because that is what tells
a team which handoff to fix first.

**Knowledge check.** Answer these from the worked run before you go on:

1. Pick any two roles next to each other. What file does the first hand to the second?
2. Find one seam in `seam-ledger.md` marked *under-supply*. What did the downstream role need that it
   didn't get?
3. Name one decision in `human-gates.md` that a person made rather than the line. Why shouldn't the
   line decide it alone?

## Step 2 — Launch one task from your own spec (~20 min)

Now run one subagent yourself, on your own work. You don't need a developer setup — the manual path
works in any approved chat.

1. Pick **one thing you produced** in your role module — your opportunity brief, your spec, your
   design, or your release plan.
2. Open [`factory-template/QUICKSTART.md`](factory-template/QUICKSTART.md) and the matching subagent's
   prompt in [`factory-template/MANUAL_RUN_PROMPTS.md`](factory-template/MANUAL_RUN_PROMPTS.md) — for
   example, paste your opportunity brief into the **Product / BA** subagent to produce a spec.
3. Paste the subagent's instruction and your file into an approved chat such as
   [EPAM DIAL](https://chat.lab.epam.com/). Ask for the one named output. If the subagent asks for
   something your file didn't carry, **don't** feed it new facts — that gap *is* the finding.
4. Save the output and write two short notes: **one seam** (what did the next role need that your
   file didn't carry?) and **one human gate** (what decision should pause for a person?).

> ⚠️ Keep client-confidential material out of every prompt and file. Use a representative example if
> your real case carries restricted data.

### What "done" looks like

| # | Check | ✅ |
|---|-------|----|
| 1 | Walked the worked run and answered the three knowledge-check questions | |
| 2 | Launched one subagent from your own spec, output saved | |
| 3 | Wrote one seam (names the two roles and the missing piece) | |
| 4 | Wrote one human gate (the decision a person makes there) | |

## A word on cost

Every subagent call sends its context to an AI model and costs money per word in and out. Keep a run
cheap: run one feature, one pass per subagent, use the default (cheaper) model, start a fresh session
(`/clear`) between unrelated runs, and turn off any tools or skills the run doesn't need. The
engineers' [Tokenomics section](1111-engineering.md#tokenomics)
has the full version.

---

## Materials

- [`factory-template/QUICKSTART.md`](factory-template/QUICKSTART.md) — the short, non-developer launch guide.
- [`factory-template/examples/meridian-cart-lookup/`](factory-template/examples/meridian-cart-lookup/) — the complete worked run.
- [EPAM DIAL](https://chat.lab.epam.com/) — multi-model chat for running a subagent by hand.
- **EPAM AI Factories Marketplace** — ready-made factories for engineering *and* non-engineering work: [EPAM AI Factories Marketplace](PLACEHOLDER-MARKETPLACE-URL) *(URL to be added)*; background in the [Hyperfactory overview](hyperfactory_overview.md).
