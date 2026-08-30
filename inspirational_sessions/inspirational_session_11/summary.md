# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #11 — Summary

**Date:** 19 August 2026 · **Session:** Inspirational Session #11 (Week 11 of AI/Run Mission 2026) · **Duration:** ~39 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Roman Kugot (Lead Software Engineer) · Pavel Agurov (Director, Delivery Management)
**Sources:** slide deck (PDF) + Teams meeting transcript + meeting chat

## TL;DR
Pavel Agurov walked the AI SDLC end to end — backlog, prompt and rules, tools and MCP, context window, model selection, output, hooks — and named where tokens are burned at each stage and what to do about it. His framing: the target is **cost**, not token count, and the largest single win is to stop asking the model to produce the output and ask it once to produce the *script* that produces the output — repeatable, testable, and zero tokens on every re-run. In the hands-on block, Roman Kugot solved the Module 600 QA kata **K 6.W.4** live, driving a browser agent through a checkout test case with Playwright MCP and Claude Code, then having the course AI tutor refuse a thin defect record until the title, severity, and priority were right.

## Context
This was the eleventh weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide bootcamp to build end-to-end, AI-native delivery systems orchestrated by humans and running in production in 2026. Week 11 sits inside Milestone 1 (teamwork), with **less than four weeks** to the 15 September 2026 mid-checkpoint and interim report. Milestone 2 (teamwork and scaling) runs 16 September to November 2026; the Grand Final winners are awarded in December 2026. The session ran in the usual three blocks: program status and the week's focus, a hands-on kata demo, then the main talk and Q&A.

## Core message
Token economics is a cost problem, not a token-count problem. Fewer tokens and lower cost are not the same thing — a cheap model that loops burns more money than an expensive model that answers once, and cached input tokens can be discounted by up to 90%, so *where* a token sits matters as much as whether it exists. The practical consequence: push work out of the model wherever the work is deterministic. Generate a script once instead of generating the output every time; put stable instructions in a cacheable prefix; strip tools, skills, and terminal noise that ride along in the context window uninvited.

## Key points

**Program status**
- **16,091 bootcamp participants** are registered; **10,336 have started self-study (64.2%)**; **625 have completed the WIDE part (3.8%)**; **529 have completed the full self-study course (3.3%)** — the figures on the Week 11 deck. *(Maksim Ramanau spoke a different pair of numbers — 554 WIDE and 470 full-course — which are the figures from the previous week's deck. The deck numbers above are the fresher set.)*
- **1,005 teams are registered** — the program crossed 1,000 this week. **Almost 5,900 participants are on a team**, which leaves **more than 10,000 registered participants still without one.** Maksim Ramanau: crossing 1,000 teams is a milestone, but the same numbers show many registered participants have not moved into active teamwork.
- **127 AI coaches are supporting 676 teams**, and onboarding of new coaches continues.
- **AI coaches are allocated to teams of 4+ members**, with the team's self-study completion ratio a stated factor in allocation priority.
- **The window to join a team is closing.** "There is still time, but the window is getting smaller."
- **The revised self-study course is on LEARN.**

**Week #11 focus — turn your work into a working AI factory**
- Build the core workflow end to end.
- Test it with representative inputs.
- Move it closer to production.
- Identify and resolve the gaps blocking deployment.
- Show your coach what works, and bring concrete questions.
- Maintain a consistent build–test–improve rhythm.
- Maksim Ramanau's framing: the factory does not need to be complete or perfect for Milestone 1, but the team should be able to show **what already works, what is still missing, and what it intends to improve next**.

**Tokenomics — the frame (Pavel Agurov)**
- **Two directions exist; this talk covered one.** Token economics applies to *SDLC* (using generative AI to speed up delivery work) and to *solutioning* (building AI solutions for clients). The session covered SDLC only; the solutioning material exists separately on request.
- **Why it matters now:** tokens are expensive and clients want a defensible cost. Pavel Agurov put the trade-off bluntly — if AI-assisted delivery is too expensive, "maybe better to have 10 juniors instead of 1 engineer with unlimited tokens."
- **It belongs in proposals.** Teams should manage their own spend and be able to state a reasonable token budget when proposing new work.
- **Optimize cost, not token count** — stated explicitly as the difference the rest of the talk hangs on. An expensive model can produce fewer tokens; a cheap model can loop and spend more. Which is cheaper is an experiment, not an assumption.
- **Three token classes, three prices:** input, output, and **cached input tokens, which can carry up to a 90% discount.**

**Backlog and planning stage**
- **Don't invoke an LLM when you don't need one.** He has repeatedly seen people type "commit my files" into a chat — that is a console command, and the tokens are spent for nothing.
- **For a recurring task, use a template or a script.** Ask the LLM once to generate a Python script for the task, then run the script as many times as you like.
- **Use plan mode** to split a task into plan and execute steps.
- **Use design mode instead of describing UI elements.** "Please move this label" makes the model cycle through the codebase to find what and where the label is — tons of tokens. Selecting the element puts it in the prompt as context directly.

**Prompt and rules**
- **The highest-impact change is *reference* over inlining.** A single huge instruction file is sent on every run. Split it into small files and have a short index/global context file reference them, so detail enters the context window only on demand.
- **Write prompts in English** — at minimum the prompt, and preferably the whole conversation.
- **Convert HTML, PDF, and DOCX in rules and prompts to Markdown.** HTML carries JavaScript and other markup the model does not need; it is pure noise.
- **Don't re-teach the model what it already knows** (his example: explaining WordPress). If the framing is genuinely needed, put it in a rule or skill file rather than repeating it in every prompt.
- **Remove unnecessary skills and agent instructions.** Even skills that load on demand can end up in the context window if the routing is wrong. If it is not needed, delete it.
- **Refer to standards instead of explaining formats.** Instead of describing a date format and whether you want a time zone, or enumerating currency codes, name the ISO standard — the model has been trained on millions of documents that use it. Saves input tokens on every call. *(He did not recall the standard number in the session.)*

**Tools and MCP**
- **MCP servers cost a lot of tokens, and they are not on-demand** — every connected server's definitions sit in the context window whether or not the run uses them. Disable what you do not need.
- **If you still need the capability, consider a console application instead of an MCP server**, wrapped in a proxy that compacts the terminal output.
- **Compact terminal output.** You rarely need the full output — usually only success/failure or the error text. Filter it with a proxy, a console wrapper, or a flag.

**Context window**
- **Compact long conversations deliberately** rather than waiting for auto-compaction — in Copilot, `#` then *compact*.
- **Close unused editor tabs.** In Copilot, open tabs are added to context automatically. (He noted this behaviour differs in Cursor.)
- **Keep sessions short and start new ones.**

**Model selection**
- **Auto mode is the default recommendation** — in Cursor it carried roughly a **10% discount** because the tool selects the model for you.
- **If you pick a model explicitly** (his example: GPT-5), manage reasoning effort and context window with it. **Medium reasoning is usually enough**; reserve high for genuinely complex tasks.
- **His recommended split: plan with high reasoning, then execute in Auto mode** and take the discount.
- **Use sub-agents, and say so explicitly for Copilot.** Claude does it automatically; in his experience Copilot needs to be told directly not to execute everything in the main context.
- **Match the model to the task.** There is no reason to run a simple converter on an expensive model.

**Output**
- **Ask the model to produce the code that produces the output, not the output itself.** Repeatable, and it cuts token count a lot.
- **Use tool flags to suppress noise.** A week before the session he found an agent running a PostgreSQL script where every INSERT was echoed into the output, burning tokens; adding the `-q` quiet flag removed it. "Easy, yes, but very effective."
- **Constrain the output format explicitly** — "produce JSON only, no explanation, code only." Model preambles ("here is your code, I want to continue…") are noise nobody reads.
- **Serialization format has a smaller effect than expected.** CSV and TOML are more compact; JSON costs more tokens, but the impact is limited compared with the other levers.
- **For prototypes, split large HTML into small files.** He generates his own HTML from a Tailwind/TypeScript application rather than having the model re-emit HTML every time.
- **At API level, use `max_tokens` and stop sequences.**

**Hooks**
- **Hooks catch a situation before or after the model executes something — the deterministic control in a non-deterministic system.** A model can decide it is done with your task when it is not; a hook can catch that, stop the run, and restart it on the right path.
- **They reduce tokens by avoiding an additional cycle.** Catching the wrong path preventively is cheaper than letting it complete and correcting it afterwards.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **15 September 2026** | Milestone 1 mid-checkpoint and interim report. Less than four weeks away as of this session. |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final; winners awarded; learnings promoted internally and externally. |
| **Next Wednesday, 26 August 2026** | Inspirational Session #12, same time (8:30–9:15 AM ET). |

No new deadlines were set in this session. Pavel Agurov committed to a further revision of his materials page (currently version 4) but gave no date.

## Action items
- **Participants not yet on a team — join or form one now.** Find participants from your project, or join an existing team ([team finder](https://epa.ms/ai-run-26-teams)). More than 10,000 registered participants are still unattached, and the window is closing.
- **Teams — build the core workflow end to end this week**, test it with representative inputs, and move it closer to production.
- **Teams — name the gaps blocking deployment** and resolve them one by one.
- **Teams — show your AI coach what works** and bring concrete questions and blockers.
- **Teams — keep a consistent build–test–improve rhythm.** Each cycle should move the factory closer to something demonstrable.
- **Teams — audit your MCP servers first.** Pavel Agurov's single highest-value change: remove MCP servers you do not need, and replace them with skills where you can.
- **Teams — replace LLM-generated output with LLM-generated scripts** wherever the step is deterministic. Ask once for a Python or PowerShell script, then run it for free.
- **Teams — look for one pipeline step that can run as a sub-agent**, so only the extracted result lands in the main context.
- **Teams — filter your tool output.** If a tool is yours, rewrite it to emit only what is needed; if it is not, wrap or combine it.
- **Participants still in self-study — keep going on LEARN** and set aside regular time for it.
- **Anyone wanting the tokenomics tips — download the materials page** and check back for new versions; contributions of further tips are welcome and credited by name.

## Notable details

**Hands-on: Kata K 6.W.4 — *Execute the suite with an AI browser agent and log the defects* (Roman Kugot)**
- He deliberately picked a kata **outside his own domain** — Module 600 (QA), WIDE part, kata #4 — after demonstrating an engineering kata in a previous session, and chose it because it allowed something **more interactive than pasting text between sessions**.
- **Setup: two parallel Claude Code sessions** — one running the browser agent with **Playwright MCP**, one running the **course AI tutor**.
- **The tutor remembered him** from his profile — his name and where he had finished last time — and gave a short summary of what kata #4 requires.
- **He tried to cheat first, on purpose.** He asked the tutor to simply produce the goal file of defects, and the tutor pushed back and required real work. "You will see that the AI tutor will push back and actually ask us to do some real work."
- **The target was a public site with known defects**, so the demo would produce a real failure; he noted that participants should use their own application.
- **The test case:** open the site, sign in, add an item, reach the checkout screen, fill in all required order information, and click Continue.
- **The planted defect:** the **first-name field is overwritten by the last name, and the last name is left empty** — the order cannot be completed. The agent navigated, reproduced it, and returned a step trace plus a verdict.
- **Pasting the agent's trace into the tutor was not enough.** The tutor accepted the trace as "a good solid trace" but flagged that the defect was **missing a proper title, a severity, and a priority** — the fields the kata requires.
- **The tutor negotiates rather than dictates.** It judged his first title "not good enough"; he pushed back that it was good enough, and the tutor accepted and moved on to the missing fields. "You can also push back if you see that the result is good enough for you."
- **He then supplied a deliberately wrong severity**, and the tutor challenged him to justify it — why 1 and not 2 — when the actual defect was **severity 2**.
- **His takeaway:** "The main advantage of the AI tutor is that it will not just produce an answer for you, but it will challenge you and guide you through the kata." He had never written a defect log before that day and found it straightforward — and, importantly, was made to derive the expected result himself instead of copy-pasting between windows.

**The tokenomics materials page (Pavel Agurov)**
- The talk was driven from **a single clickable schema of the AI SDLC** — click a card for the stage, click *tips* for the concrete tips at that stage.
- **He explicitly did not read the page aloud.** "It's not my goal to read everything here. You can read it by yourself. I just will randomly show you some tips." The talk was a tour, not a walkthrough.
- **Published on GitLab Pages, EPAM VPN only**, and downloadable as a **standalone HTML** file. **Currently version 4** — he asked people to re-check for newer versions.
- **He flagged a defect in his own page live:** the "write clear, short descriptions for agents and skills" tip is filed under *Hooks* and belongs under *Prompt*. "It's a hallucination, it should be in prompt." He committed to fixing it in the next version.
- **Contributions are open.** In the meeting chat he invited participants to send tips, which he will add with the contributor's name.

**The prompt-cache coffee-break trap**
- A long agent session still benefits from prompt caching — but **step away for five or ten minutes and the cache expires**. When you come back, the entire context is re-sent to the model at full price.
- **His mitigation:** before leaving, ask the agent to write a small memory or **handoff file**, then continue from that file instead of re-sending the whole conversation log.

**The client-facing angle**
- If a client raises token economics, Pavel Agurov's advice is to treat it as an opening: EPAM can state that it knows how to reduce token cost and offer to do so.

## Open questions / Q&A

Three questions were taken. Pavel Agurov could not read the audience questions himself — Teams reported a problem with the application on his side — so Maksim Ramanau relayed them.

- **Q: Which token-efficient data formats do you recommend?**
  **A:** He opened a tokenizer and demonstrated on a date. A 10-character ISO-style date costs **6 tokens**; replacing the dashes with single spaces still costs 6; adding *extra* spaces increases the count; writing the month as a word ("August") drops it to **4 tokens**, because the common word tokenizes as one token. His point was the multiplier — that difference times 100 items in a JSON output is real money. But he immediately reframed it: **the right answer is not to hand-optimize the output at all, it is to have the model write a script that generates the JSON.** The same logic applies to input — instead of a long explanation of your date format and time-zone handling, or an enumeration of currency codes that grows every time, name the ISO standard and stop.
- **Q: Where is the materials page published?**
  **A:** On GitLab Pages behind the EPAM VPN (link in *Where to follow up*), with a standalone HTML download for offline use. He posted the link in the meeting chat during the session.
- **Q (from Maksim Ramanau): If teams could make only one change tomorrow to improve their factory's token economics, what should it be?**
  **A:** In his stated order of impact —
  1. **Audit MCP.** Remove servers you are not using; replace them with skills where possible.
  2. **Generate scripts, not output.** Ask the LLM once for a Python or PowerShell script; it is repeatable, testable, coverable by unit and integration tests, and costs **zero tokens** to run again. He called this a huge improvement over having the model generate JSON directly.
  3. **Prompt caching is less relevant for a factory** than for a person at a keyboard — he explicitly de-prioritized it in this context.
  4. **Move a pipeline step into a sub-agent**, clean its output, and return only the extracted information to the main context, rather than accumulating everything in one context window.
  5. **Filter tool output.** Combine tools, or rewrite your own to cut everything unnecessary — reducing both input tokens and any output tokens the model produces about it. "Try to be conservative here. If it's not needed, if it's just for fun, cut it."

Threads the session left open:

- **The ISO standard numbers were not named** — he said he did not remember them and pointed to the materials page.
- **The materials page is VPN-only**, so it is not reachable from outside the EPAM network; the standalone HTML download is the workaround.
- **Version 4 contains the misfiled tip he flagged**; the corrected version had no date.
- **The solutioning half of token economics** (client-facing AI solutions, as opposed to SDLC) was not covered — available on request from the speaker.
- **The spoken self-study figures did not match the deck** (554/470 spoken vs 625/529 on the slide); the deck is the later snapshot.
- **The Milestone 1 submission template** was not mentioned in this session.

## Glossary
- **AI Factory** — a system that runs delivery work through an orchestrator and multiple agents with validation, cost control, and failure recovery, so it produces useful output without a human driving every step.
- **Tokenomics** — managing the total cost of AI-assisted work — model, tools, retries, and human review — against the value of the accepted output. Cost, not token count, is the target.
- **Input / output / cached tokens** — the three priced classes. Input is what you send, output is what the model returns, and cached input is a prefix the provider has already processed and can re-serve at a large discount (up to 90% in Pavel Agurov's figure).
- **Prompt caching** — the provider storing the processed prefix of your prompt so it is not recomputed on the next call. It requires a **stable prefix** — instruction files that do not change between runs — and it expires after a period of inactivity.
- **Handoff file** — a small memory file an agent writes before you step away, so the next session resumes from a summary rather than re-sending the entire conversation.
- **Plan mode** — an agent mode that produces a plan before executing it, splitting one expensive run into a cheap planning step and a targeted execution step.
- **Design mode** — selecting a UI element directly so it enters the prompt as context, instead of describing it and making the model search the codebase to find it.
- **Reference (over inlining)** — splitting a large instruction file into small files that a short index references, so detail loads into the context window only when needed.
- **MCP (Model Context Protocol)** — the standard for connecting agents to external tools and data. Every connected MCP server's tool definitions occupy the context window, whether or not the run uses them.
- **Sub-agent** — a nested agent that runs one step in its own context and returns only its result, keeping intermediate work out of the main context window.
- **Hook** — a deterministic rule that fires before or after a model action, letting you catch and stop a wrong path instead of paying for a full cycle and correcting afterwards.
- **Compact** — collapsing a long conversation into a summary so the context window does not carry the full history.
- **Auto mode** — letting the tool choose the model per request. In Cursor, Pavel Agurov cited roughly a 10% discount for it.
- **Reasoning effort** — a per-request setting (low / medium / high) controlling how much the model deliberates. Medium is usually sufficient; high costs more and is worth it for genuinely complex tasks.
- **ISO 8601 / ISO 4217** — the international standards for date-time representation and for currency codes. These are the standards behind the "refer to the standard instead of explaining the format" tip; Pavel Agurov did not name the numbers in the session.
- **Kata** — a short, self-contained practice exercise in the self-study course; the WIDE-path katas are capped at 15 minutes each.
- **K 6.W.4** — the fourth WIDE kata of Module 600 (QA): execute your test suite with an AI browser agent and log each defect with title, minimal reproducible steps, expected, actual, severity (1–4), and priority (1–4).
- **Playwright MCP** — an MCP server that lets an agent drive a real browser: navigate, fill forms, click, and report a step-by-step trace of what happened.
- **AI tutor** — the course assistant that guides a learner through a kata, tracks their progress, and refuses incomplete work rather than producing the answer.
- **Severity / priority** — severity is the impact when the defect hits (1 blocker to 4 cosmetic); priority is how soon it is fixed (1 now to 4 whenever). They are set independently.
- **AI coach** — an experienced practitioner assigned to a program team (4+ members) to unblock and accelerate its factory build.
- **Milestone 1 / Milestone 2** — the two teamwork phases: July–15 September 2026 (build) and 16 September–November 2026 (scale).

## Where to follow up
- **Program information and registration:**
  https://epa.ms/ai-run-2026
- **Find a team, or register your own:**
  https://epa.ms/ai-run-26-teams
- **Program AI assistant** — first stop for questions about the program:
  https://epa.ms/ai-run-mission-assistant
- **Org team** — if the assistant doesn't have the answer: OrgAIDeliveryProgram@epam.com
- **Pavel Agurov's tokenomics materials** — the clickable AI SDLC schema with per-stage tips, EPAM VPN only; also downloadable as a standalone HTML file (version 4 at the time of the session):
  https://pavel_agurov.git.pages.epam.com/materials
- **Contributing a tip** — Pavel Agurov invited participants to send him tips for the page; contributions are credited by name.
- **Self-study course** — the revised course is published on LEARN.
- **Session recording** — published to EPAM VideoPortal as usual; no link was stated in the sources for this session.
- **Next session:** Wednesday 26 August 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST.
