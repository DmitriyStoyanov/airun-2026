---
type: kata-series
series_id: 6.W
module_id: 600
title: Wide kata series — risk-based test strategy and a shippable test report
created: 2026-05-27
last_reviewed: 2026-07-12
status: review
persona: non-role-learner
reference_case: A
superpower_moment: You can hand a non-QA leader a one-page test report that says whether to roll a cross-channel feature to the next markets — backed by a plan, cases, data, a defect log, and a root-cause fix built in an afternoon.
end_to_end_artefact_folder: artefacts/600-wide/
tool_surface: [1, 4, 12]
mechanic_surface: [runbook, eval-table, markdown, code-snippet]
input_surface: [text, table, code]
output_surface: [markdown, json, code]
katas: [6.W.1, 6.W.2, 6.W.3, 6.W.4, 6.W.5, 6.W.6]
---

### 3.1 — Wide kata series (all learners)

> *Goal:* Build a risk-based test strategy and ship a test report + improvement backlog for Meridian Retail Group's **Click & Collect cross-channel flow** — the web-to-store pickup journey that Phase 1 of the omnichannel commerce platform replaces.
>
> *Persona:* non-role-learner. A reader with no QA in the seat — they have shipped software and used an AI tool, but have never owned a test plan, a defect log, or a release-readiness call.
>
> *Superpower moment:* By the end of the six katas you have an artefact chain — test plan → test cases → test data → defect log → root-cause + guard test → test report — that reads outside QA. You can hand the report to Eva Müller (VP Digital) and David Park (Head of Retail Ops) and they can decide whether to roll Click & Collect to the next two countries.
>
> *Reference case:* A — Meridian Retail Group. You stay on Click & Collect for all six katas; switching breaks the artefact chain.
>
> *Artefact folder (curriculum repo):* `./modules/600-qa/artefacts/600-wide/` — you can find output examples there.
>
> 📎 *EPAM anchor:* run the AI-chat steps on **EPAM DIAL** (the EPAM-provisioned multi-model gateway — Claude, GPT, and Gemini behind one approved endpoint) or **CodeMie** (`codemie-claude`) where your engagement provides them; the tooling boundary and the test-data handling rules in this series follow the EPAM GenAI policy.
>
> *How to read every kata in this block.* Each kata title starts with a verb — read it as a command. Each kata is hard-capped at 15 minutes; the cap is real, not aspirational. Every kata produces a single saved file. Every kata after the first consumes the prior kata's artefact and names a fallback if you skipped it. The tooling boundary for the whole series: a text editor, an approved AI chat (EPAM DIAL / CodeMie, or Claude/ChatGPT/GitHub Copilot/Cursor), and an AI browser agent (Claude Desktop or Cursor with the Playwright MCP server) for the execution kata. No QA-specific frameworks that require writing code from scratch — those belong in Deep.
>
> *Setup, one-time.* If you don't already have an AI browser agent running, do the 10-minute install in the [**Setup, one-time (before Kata 6.W.4)**](#setup-one-time-before-kata-6w4) section directly below. The other five katas need only a text editor and any approved AI chat.

**About the feature under test.** Every kata in this series tests **Click & Collect on Meridian's new omnichannel platform** (Case A — Meridian Retail Group). The user moment is: customer reserves an item on `meridian.com`, picks it up from a Meridian store within 48 hours, scans a QR code at the POS, and walks out with the item and loyalty points credited.

- **In-scope surfaces:** the web cart and reservation step, the identity stitch (the customer's existing in-store loyalty account merging with the web account), the SAP-sourced inventory check at pickup time, the cross-region loyalty-points credit, and the POS pickup confirmation.
- **Out of scope:** SAP ECC inventory ground-truth correctness (owned by Finance, covered by their own controls); the legacy Shopify storefronts being strangled away in Phase 1.
- **Documented pain point** (from Case A's *Current pain points*): roughly **7%** of click-and-collect orders are cancelled at pickup today due to phantom stock, and store staff are retyping emails into the POS to look up loyalty manually.
- **Regulatory backdrop:** GDPR (EU markets), PSD2 SCA on EU payment authentication, PCI-DSS Level 1 across all regions, and local payment-method rules (Postepay/Satispay in Italy, PayPay in Japan, Klarna across Nordics).
- **Rollout stakeholders for the report:** Eva Müller (VP Digital — sponsor), David Park (Head of Retail Ops — store-side risk), Sarah Chen (Head of CX — customer-side risk), Marco Rossi (Regional GM, Italy — pilot market).

You stay on Click & Collect for all six katas. Switching breaks the artefact chain.

---

#### Setup, one-time (before Kata 6.W.4)

*One-time setup. Run it once; the agent is reused for every kata in this series that needs browser execution, and across any other module that drives a browser (e.g., Design's prototype-walkthrough kata).*

**What you'll have at the end.** A chat client that can drive a real browser. You will paste plain-English instructions — *"open meridian.com, sign in with these test credentials, add the kettle to cart, complete reservation, capture the order number"* — and the client will operate the browser through the Playwright MCP server, returning a step trace you can paste into your defect log.

Pick **one** of Path A, B, or C. Paths A and B install MCP locally; Path C is the no-install fallback.

**Path A — Claude Desktop + Playwright MCP** *(~10 min on a clean machine).*

*Prerequisites:* macOS 12+ or Windows 10+; admin rights to install Node.js and Claude Desktop.

1. **Install Node.js (LTS).** Download from [nodejs.org](https://nodejs.org). Pick the LTS build for your OS. Verify in a terminal: `node --version` should print `v20.x.x` or higher.
2. **Install Claude Desktop.** Download from [claude.com/download](https://claude.com/download). Sign in with your account. Open the app once so it creates its config file.
3. **Locate the Claude Desktop config file.**
   - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

   If the file does not exist, create it.
4. **Add the Playwright MCP server entry.** Edit the config file so it contains:

   ```json
   {
     "mcpServers": {
       "playwright": {
         "command": "npx",
         "args": ["-y", "@playwright/mcp@latest"]
       }
     }
   }
   ```

   If the file already had an `mcpServers` block, add the `playwright` entry alongside the existing ones; do not overwrite.
5. **Restart Claude Desktop.** Fully quit the application (closing the window is not enough — use Cmd-Q on macOS or right-click the system-tray icon → Quit on Windows) and reopen. On first run, the MCP server downloads the Playwright browser binaries — this takes 30–90 seconds and only happens once.
6. **Verify.** In a new chat, type: *"Use Playwright to open `https://example.com` and tell me the page title."* The reply should include "Example Domain." If you get a tool-not-found error, jump to **Troubleshooting** below.

**Path B — Cursor + Playwright MCP** *(~10 min on a clean machine).*

*Prerequisites:* Cursor installed ([cursor.com](https://cursor.com)); Node.js as in Path A step 1.

1. **Install Cursor and sign in.**
2. **Open Cursor settings.** Cmd/Ctrl-Shift-P → "Cursor Settings."
3. **Navigate to MCP servers** (in Cursor's settings → "MCP" or "Tools").
4. **Add a new MCP server entry.** Same shape as Path A step 4:

   ```json
   {
     "playwright": {
       "command": "npx",
       "args": ["-y", "@playwright/mcp@latest"]
     }
   }
   ```

5. **Restart Cursor.** First run downloads the browser binaries.
6. **Verify** with the same `example.com` prompt as Path A step 6.

**Path C — No-install fallback (manual browser, observed defect logging).** Use this when you cannot install MCP — locked-down machine, corporate restrictions, or you are doing the kata on a tablet. The kata still produces a valid `03-defects.md`.

1. Open the running Click & Collect feature in any browser.
2. Run each test case from `01-test-cases.md` by hand. Click through the flow yourself; observe what happens.
3. For each defect, capture: the test case ID, the steps you actually took, the expected result, the observed result, a screenshot if useful. Use the six-field defect template per Wide Theory Block 6.
4. Skip the *"AI agent's step trace"* field. Note in `03-defects.md` that defects were captured manually.

This gives up the speed advantage of agent execution. It does not give up the discipline — the defect log is as reproducible.

**Troubleshooting.**

- **`node: command not found`.** Node.js did not install correctly, or the terminal session predates the install. Open a new terminal and re-run `node --version`. If still missing, reinstall from [nodejs.org](https://nodejs.org).
- **Config file path is wrong on Windows.** `%APPDATA%` resolves to `C:\Users\<your-user>\AppData\Roaming` — `claude_desktop_config.json` is inside the `Claude` subfolder. The folder may be hidden; show hidden folders in File Explorer.
- **`MCP server playwright failed to start`.** Check the JSON syntax in the config file. The most common error is a missing comma or unbalanced bracket. Paste the config into [jsonlint.com](https://jsonlint.com) to validate. After fixing, fully restart the client.
- **Playwright opens a browser but cannot click anything.** The MCP server needs the Playwright browser binaries. On first run they download automatically; if the download was interrupted, run `npx -y @playwright/mcp@latest install` manually from a terminal.
- **The agent claims it cannot use the tool.** Some Claude Desktop / Cursor releases require explicit tool-use permission per session. When the agent asks to use the `playwright` tool, click Allow. If you do not see the prompt, check the client's tool-permissions settings.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 6.W.1 — Write the one-page test plan

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** writing a 1-page test plan with in-scope, out-of-scope, top-3 risks, and entry/exit criteria.

**Tools, cost, and access:**
- Text editor (free)
- An approved AI chat — EPAM DIAL / CodeMie (`codemie-claude`), or Claude / ChatGPT (free tier sufficient)

**Challenge.** A test plan that lists "everything will be tested" is not a plan. It is a wish. Fifteen minutes spent narrowing scope is the highest-return move you make all module — every artefact downstream consumes this one.

**Input.** The Meridian Click & Collect feature card in the series preamble (above). Have the Case A snapshot (**Reference Cases** in the Learn portal or curriculum repo: `./modules/001-reference-cases.md`) open in a second window for stakeholder names and constraints.

**Goal.** A one-page `00-test-plan.md` with five sections: in-scope features (3–5 bullets), out-of-scope (≥1 explicit item with rationale), top-3 risks if the in-scope work fails, entry criteria, exit criteria.

**Superpower moment.** A VP can read your one-page plan in two minutes and challenge what you chose to test — and what you chose to skip — before a single line of test code exists.

**Steps.**
1. Create `00-test-plan.md`. Add a frontmatter block: `case: Meridian Retail Group — Click & Collect`, `feature`, `date`, `author`.
2. Write the **In scope** section by hand — the 3–5 surfaces you will exercise. Be specific (*"the SAP inventory check at pickup confirmation"*, not *"inventory"*). The feature card above lists the five in-scope surfaces; pick all of them or a tight subset.
3. Write the **Out of scope** section. Force at least one explicit exclusion with the rationale — *"SAP ECC inventory ground-truth correctness — owned by Finance, covered by their own controls."* If you cannot name one, your scope is too broad.
4. Ask the AI for the top three risks: *"For Meridian's Click & Collect cross-channel flow with these in-scope surfaces `<paste>` and this pain-point baseline `<paste 7% phantom-stock cancellation rate>`, name the top three risks that would matter most if the feature ships with an undetected defect. For each risk: one sentence on the failure, one sentence on the user impact, one sentence on the business impact."* Edit the output to remove generic risks (*"the system might fail"*) and keep concrete ones. Expected examples: phantom-stock cancellations at pickup (direct revenue loss + David Park's worst-case); identity collision merging two customers' loyalty histories (GDPR exposure + Asha Sundaram's escalation path); PSD2 SCA failure on EU pickup confirmation (drop-off + Marco Rossi's pilot at risk).
5. Write the **Entry criteria** by hand — two or three concrete conditions that must hold before testing starts (Phase 1 build deployed to the QA region, SAP sandbox seeded with realistic inventory deltas, identity-provider stub configured for the merged accounts).
6. Write the **Exit criteria** by hand — two or three measurable conditions that must hold before testing ends (pass rate ≥ 95% on critical-path, zero phantom-stock cancellations on the priority-1 test cases, named sign-off from David Park and Sarah Chen).
7. Save. If the file is more than one page when rendered, trim — every line must support the four scope questions.

**Tips:**
- *"In scope: the whole omnichannel platform"* — push back on yourself. Phase 1 is identity + cart + checkout; Click & Collect is one journey across that. Name the surfaces, not the platform.
- AI lists risks that are restatements of the feature description (*"the system might lose orders"*). Force the risk to name the user impact and the business impact in one sentence.
- Entry and exit criteria that are aspirational (*"high quality"*, *"good coverage"*). Replace with a number and a condition.

**Outcome.** You have a 1-page plan a PM or a Head of Retail Ops can read in two minutes and challenge. The next kata's test cases will exercise everything in **In scope** and nothing in **Out of scope**.

**Links.**
- [ISTQB Test Planning](https://glossary.istqb.org/en_SR/term/test-plan-2)
- Wide Theory Block 1 — *"Risk-based test strategy in one page"*.

---

##### Kata K 6.W.2 — Expand five seed test cases into a risk-driven suite

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** writing 15–20 test cases — happy path, edge case, negative — seeded by hand and expanded by AI under review.

**Tools, cost, and access:**
- Text editor (free)
- An approved AI chat — EPAM DIAL / CodeMie, or Claude / ChatGPT (free tier sufficient)

**Challenge.** AI loves writing happy-path tests. Left alone it gives you twenty variations of "user reserves an item, picks it up, everything works." A useful suite needs at least five explicit negatives. Force the count, do not hope for it.

**Input.** `00-test-plan.md` from Kata 6.W.1. **Fallback if you skipped it:** write a 3-line scope block at the top of this kata's artefact naming Click & Collect's three highest-risk surfaces (web reservation, SAP inventory check at pickup, loyalty-points credit) and the top risk (phantom-stock cancellation at pickup).
```yaml
kata_id: 6.W.2
consumes_from: 6.W.1
dependency_fallback: artefacts/600-wide/_fallbacks/6.W.1.sample.md
```

**Goal.** A `01-test-cases.md` with 15–20 test cases, each tagged with: category (smoke / regression / critical-path / edge), priority (1–4), and the in-scope item from `00-test-plan.md` it exercises.

**Superpower moment.** You turned five obvious cases into a suite that deliberately hunts the failures that lose money at pickup — not the happy path the feature was demoed on.

**Steps.**
1. Create `01-test-cases.md`. Paste the **In scope** list from `00-test-plan.md` at the top as a reference column.
2. Write **5 seeds by hand — one sentence each**, one per in-scope surface. This is the recipe from Wide Theory Block 3: five *one-sentence* seeds, not five fully-specified cases — the detail (variations, edge, negative) comes from the AI expansion in step 3, and that split is what keeps this kata inside 15 minutes. Examples to anchor on: a happy reservation+pickup in Milano; a cross-region reservation (Italian customer, German pickup store); identity stitch on first in-store pickup after web sign-up; loyalty-points credit for a partial pickup; SAP inventory freshness check at pickup confirmation.
3. **Expand all five seeds in one prompt, and have the AI tag each row.** Ask the AI: *"Expand each of these five Click & Collect test cases into 3 variations: (a) a happy-path version with a different input shape (e.g., Italian customer instead of British), (b) an edge-case version (boundary value — pickup at 47h59 of the 48h window; partial pickup; multi-item order with one item out of stock at pickup), (c) a negative version where the system should reject (PSD2 SCA failed; SAP inventory shows zero between reservation and pickup; merged identity conflict). Output one table; for each row also propose a category (smoke / regression / critical-path / edge), a priority (1–4), and the in-scope item it exercises."* One batched prompt beats five separate ones, and the proposed tags turn steps 6–7 into a quick review pass instead of authoring twenty tags from scratch.
4. Paste the 15 expansions into the file under each seed. **Force the negative count:** if fewer than 5 of the 15 are explicit negatives, ask the AI for two more pure negatives — *"Give me two more cases where the system must reject or escalate: e.g., a Klarna split-pay being cancelled mid-reservation, a customer attempting pickup with a different government ID than the reservation name, a loyalty number that resolves to two merged accounts with conflicting tiers."*
5. Deduplicate by hand. AI often produces near-identical variations; merge them and keep the strongest phrasing.
6. **Re-tag — review the AI's category proposals rather than assigning from scratch:** smoke / regression / critical-path / edge. Smoke is "does Click & Collect load." Critical-path is "must work for the business" (reservation + SAP check + pickup confirmation + loyalty credit). Edge is "uncommon but consequential" (cross-region, multi-item partial, identity merge collision). The AI over-marks cases as critical-path — correct the ones it got wrong.
7. **Adjust the AI's proposed priority** (1–4) against the risk score from `00-test-plan.md` — correct its proposals, don't number all twenty from a blank slate. Priority 1 = blocks the Italy pilot ship; priority 4 = nice to have.

**Tips:**
- All 20 cases pass when the feature has a real bug — the test asserts the response shape, not the user outcome. Check: does at least half the suite name a user-visible outcome (customer leaves with the item; loyalty points appear in the app within 30s; SCA challenge surfaces correctly to the EU customer)?
- The negatives are all "what if a field is null" — vary the negative space too. *"What if the customer arrives in a country where Click & Collect isn't live yet?"*, *"What if SAP times out at pickup confirmation?"*, *"What if two Meridian regions both claim the customer record?"*.
- Cases that paraphrase the AC instead of exercising it — *"verify the customer can pick up the order."* Rewrite to a specific input (Milano store, Italian customer, Postepay reservation, 23h47 into the 48h window) and a specific expected behaviour (POS scans QR, SAP confirms inventory <30s stale, points credit, exit).

**Outcome.** You have a 15–20 case suite that exercises every in-scope surface, includes ≥5 explicit negatives, and is categorised by risk. The next kata generates the data those cases will run against.

**Links.**
- [ISTQB Test Case Design Techniques](https://glossary.istqb.org/en_SR/term/test-design-technique)
- Wide Theory Block 3 — *"Test cases from seed list to AI-expanded suite"*.

---

##### Kata K 6.W.3 — Generate realistic, varied, PII-safe test data

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** generating test data that is realistic, varied across multiple dimensions, and obfuscated against PII leakage; documenting the generation method.

**Tools, cost, and access:**
- An approved AI chat with solid generation capability — EPAM DIAL / CodeMie, or Claude, GitHub Copilot, or Cursor (free tier sufficient)
- Text editor

**Challenge.** Test data is realistic in one dimension and uniform in every other. Ten believable customer names, but every order has one item, every store is Milano, every payment method is the same Visa card. The tests pass because the system was never asked to handle anything else.

**Input.** `01-test-cases.md` from Kata 6.W.2 — specifically the input fields each case needs. **Fallback if you skipped it:** for Click & Collect use these 5 fields — `customer_id`, `order_id`, `store_id`, `payment_method`, `loyalty_number`.
```yaml
kata_id: 6.W.3
consumes_from: 6.W.2
dependency_fallback: artefacts/600-wide/_fallbacks/6.W.2.sample.md
```

**Goal.** Two files. `02-test-data.json` — 5 realistic records + 10 edge-case records, all PII-safe. `02-data-method.md` — a 10-line note on how the data was generated, which fields were obfuscated, and what variety dimensions were exercised.

**Superpower moment.** Your test data looks like real customers in every dimension that matters — so the system gets exercised on the shapes that break it, not ten copies of the same safe order.

**Steps.**
1. List the 5 input fields your test cases consume (the five above are the Click & Collect default). For each field: realistic distribution (what 80% of Meridian Click & Collect records look like across the 22 countries), boundary values, special characters or multilingual content, and PII sensitivity.
2. **Five realistic records.** Ask the AI: *"Generate 5 realistic Click & Collect test records as a JSON array for Meridian Retail Group's 22-country footprint. Fields: `customer_id`, `order_id`, `store_id`, `payment_method`, `loyalty_number`. At least one record per market band (Italy, Germany, Japan, UK, US). Vary at least 3 fields per record — not only different IDs. Use fully fictional names, emails, and payment tokens — no real PII."* Review the output: does each record look like a real Meridian customer? Adjust the prompt if the AI defaults to generic placeholders (`user@example.com`, `store-001`). Save to `02-test-data.json`.
3. **Ten edge-case records.** Ask the AI: *"Generate 10 edge-case Click & Collect test records for fields `<list>` across Meridian's 22-country footprint. Include: boundary values (empty, max-length customer name, multi-item order at maximum), special characters (Italian accents, German ß, Japanese kana, Arabic script), multilingual content (at least three scripts), cross-region scenarios (Italian customer with German pickup store), PSD2-flagged payment methods (Postepay/Satispay/Klarna split-pay), merged-identity records (loyalty number resolving to two customer IDs), and intentionally malformed inputs (impossible store ID, expired loyalty card)."*
4. **Obfuscate PII.** For any field that contains names, emails, phone numbers, addresses, or payment details: ask the AI to replace each value with a plausible but fully fictional equivalent — an Italian-sounding name for an Italian customer record, a German IBAN format for a German payment record, and so on. The shape must be preserved; the value must not match production. Note the GDPR Article 30 expectation: Asha Sundaram's office requires a documented record of obfuscation for any non-production data set derived from production.
5. **Write `02-data-method.md`.** 10 lines max. Cover: tool used, fields obfuscated, variety dimensions exercised (country, payment method, identity-merge state, language), what is intentionally missing (e.g., *"no records from regions not yet onboarded to Phase 1 — out of scope per `00-test-plan.md`"*).

**Tips:**
- All 10 edge cases have empty fields and nothing else. Force three other categories: very long strings, multilingual content, semantic violations (the cross-region order is the high-value one for Meridian).
- The "realistic" data is 10 records with the same shape and only the ID changing. Vary at least 3 fields per record — country, payment method, loyalty tier, order size, identity-merge state.
- PII obfuscation that drops a field rather than replacing it. The shape must be preserved or the test data does not exercise the system end-to-end. Replace, do not drop.
- Method note that says *"asked the AI"* and nothing else. Document the prompts you used and what variety dimensions you exercised (country band, payment method, identity-merge state) and what you skipped. The next person re-running the kata needs the recipe to reproduce.

**Outcome.** You have 15 records (5 realistic + 10 edge) that exercise the input space your test cases need, with the obfuscation method written down. The next kata runs the test cases against the records.

**Links.**
- Wide Theory Block 4 — *"Test data essentials"*.

---

##### Kata K 6.W.4 — Execute the suite with an AI browser agent and log the defects

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** driving an AI browser agent (Playwright MCP via Claude Desktop or Cursor) through your test cases and logging each defect with a minimal reproducible step sequence, severity, and priority.

**Tools, cost, and access:**
- The running Click & Collect feature in Meridian's QA environment, a stub harness, or any comparable web application you have access to — note the target in the report
- **AI browser agent** — Claude Desktop with the Playwright MCP server, or Cursor with the Playwright MCP server. Setup: **[Setup, one-time (before Kata 6.W.4)](#setup-one-time-before-kata-6w4)** in the series preamble above (10 min, one-time; reusable across modules). Fallback (no MCP): drive the browser by hand and capture defects from observation — see Path C in the setup section.
- An approved AI chat as the reasoning layer — EPAM DIAL / CodeMie, or Claude, GitHub Copilot, or Cursor

**Challenge.** A defect nobody else can reproduce is not a defect. It is a story. The reproduction step is what turns the observation into something a teammate can act on. The AI browser agent gives you that reproduction log automatically — your job is to verify the AI's account of what happened and sharpen the defect title.

**Input.** `01-test-cases.md` (the suite) and `02-test-data.json` (the data) from the prior katas. **Fallback if you skipped either:** pick 3 critical-path Click & Collect cases (web reservation, SAP inventory check at pickup, loyalty-points credit) and 3 negative cases (PSD2 SCA failure, identity-merge collision, SAP timeout) plus 5 realistic input records before continuing.
```yaml
kata_id: 6.W.4
consumes_from: 6.W.2, 6.W.3
dependency_fallback: artefacts/600-wide/_fallbacks/6.W.3.sample.md
```

**Goal.** `03-defects.md` listing every observed defect with: title (names the user impact, not the symptom), minimal reproducible steps, expected, actual, severity (1–4), priority (1–4). For any AI-assisted surface touched (e.g., a recommendation tile inside the cart, or the customer-service assistant the Deep series tests), also capture: the prompt used, the input record, and the model version.

**Superpower moment.** Every defect you log comes with a reproduction a teammate can follow start to finish without asking you a single question.

**Steps.**
1. Pick the **4 highest-priority cases** from `01-test-cases.md` — the top three critical-path cases plus the single highest-priority negative. (You will not run the whole suite in 15 minutes; four agent-driven runs is the realistic budget, and the priority ranking is what makes four enough.)
2. For each case, describe the scenario to the AI browser agent in plain language: *"Open `<url>`, sign in as `<customer from 02-test-data.json>`, navigate to the Click & Collect reservation for item `<order_id>` at store `<store_id>`, and complete the pickup flow. Report what happened at each step and whether it matched this expected outcome: `<paste expected from 01-test-cases.md>`."* The Playwright MCP agent navigates the browser, captures screenshots, and reports back. You observe and confirm whether the result matches the expected.
3. For each failure, write a defect entry immediately — do not batch. The defect entry has these fields:
   - **Title** — names the user impact. *"POS terminal accepts pickup confirmation for an order whose inventory was cancelled 3 minutes earlier — customer leaves empty-handed."* Not *"weird behaviour."*
   - **Steps to reproduce** — numbered, minimal. Copy from the AI agent's step trace; trim to the essential sequence that triggers the failure.
   - **Expected** and **Actual** — one sentence each.
   - **Severity** — 1 (blocker) to 4 (cosmetic). What is the impact when it hits?
   - **Priority** — 1 (now) to 4 (whenever). How soon do we fix?
   - For any AI-assisted surface: **prompt**, **input record**, **model version**.
4. After the four cases run, sort the defect list by priority. Top of the file = priority 1.
5. If you observe behaviour that is wrong but you cannot reproduce, do **not** file it as a defect. Add a "Stories" section at the bottom and note it there. Stories are leads for the next test session, not defects.

**Tips:**
- Defect titles that name the symptom (*"POS error 500"*) instead of the user impact (*"Italian customer cannot collect a Postepay-reserved order at the Milano store — leaves with no item and no refund initiated"*). Rewrite the title.
- Severity 1 on every defect because *"it could be bad."* Severity is what the impact is *when it hits*. Most defects are 2 or 3. Reserve 1 for true blockers (data loss, identity-merge cross-customer leak, payment captured without item delivered).
- Reproduction that says *"sometimes it fails."* Find the condition that makes it fail every time (e.g., *"SAP read returns stale stock when the order is older than 120 seconds and the store is in a region with multi-tenant inventory namespace"*), or downgrade to a Story.
- Trusting the AI agent's summary without reading the step-by-step output. The summary says "passed"; the step output shows the page returned a redirect and the agent stopped. Read the steps.
- Defects on AI-assisted surfaces without the prompt and model version — when the model is swapped next sprint, the defect becomes unreproducible.

**Outcome.** You have a prioritised defect log with reproducible entries, each backed by the AI agent's step trace. The next kata picks the most painful defect and traces it to root cause.

**Links.**
- Wide Theory Block 6 — *"Defects you can reproduce"*.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)

---

##### Kata K 6.W.5 — Root-cause the most painful defect and write a guard test

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** tracing a defect to the *condition* that triggered it (not the symptom) and writing a guard test that would have caught it.

**Tools, cost, and access:**
- An approved AI chat — EPAM DIAL / CodeMie, or Claude / ChatGPT (free tier)
- The running Click & Collect feature
- Text editor

**Challenge.** *"Root cause: a bug"* and *"SAP returned the wrong number"* are not root causes. They are restatements of the symptom. The root cause is the **condition** — the state of the world that made the bug possible. The guard test is the case that would have caught the bug had it run before release.

**Input.** `03-defects.md` from Kata 6.W.4. Pick the **most painful defect** — the one Eva Müller or David Park would care about most (high severity, customer-visible at pickup, hard to detect once shipped). **Fallback if you have no defects:** use this worked example — *"SAP inventory sync lag of >120s between reservation time and pickup-confirmation time makes the POS show stock that the web layer has already reserved, and the Click & Collect order is cancelled at pickup. Phantom-stock cancellation rate climbs from the documented 7% baseline."*
```yaml
kata_id: 6.W.5
consumes_from: 6.W.4
dependency_fallback: artefacts/600-wide/_fallbacks/6.W.4.sample.md
```

**Goal.** `04-rca.md` with three sections: (1) the defect summary, (2) the root cause as a single sentence naming the condition, (3) the guard test as a new test case in the format from Kata 6.W.2.

**Superpower moment.** You named the condition behind the worst defect and wrote the test that would have caught it — so the bug cannot quietly come back through a neighbouring input.

**Steps.**
1. Copy the defect entry from `03-defects.md` into `04-rca.md` as section 1.
2. **Trace the cause.** Walk backward from the failure: what was the system state at the moment of failure? What was the input that triggered the wrong path? What constraint was missing that would have prevented the wrong path? Ask the AI: *"Given this Click & Collect defect `<paste>` against Meridian's Phase 1 platform (commercetools + Apollo GraphQL + SAP ECC read-only sync), walk me through 3–5 possible root-cause hypotheses. For each hypothesis: the condition, one piece of evidence I could check to confirm, one piece of evidence I could check to rule out."*
3. **Pick the hypothesis with the strongest evidence.** Write the root cause as a single sentence in the format: *"The condition that made this bug possible was X."* The sentence names a state of the world, not a person and not a feature. Example: *"The condition that made this bug possible was that the SAP inventory read at pickup confirmation accepted a result older than 30 seconds, with no held-stock token written at reservation time to compensate."*
4. **Write the guard test.** Same format as Kata 6.W.2 test cases: title, preconditions, steps (≤4), expected. The guard test uses the *condition* — not the original input. If the condition was *"SAP read accepted >30s stale data with no held-stock token,"* the guard test exercises three other inputs that should trigger the same wrong behaviour if the condition is true (a different region, a different SKU class, a different payment method).
5. **Recommend a fix.** One sentence. The fix removes the condition or makes the condition observable. Example: *"Write a held-stock token to the cart when the customer reserves, expire it at the 48h window close, and enforce a 30s-max staleness on the SAP read at pickup confirmation."*
6. Save.

**Tips:**
- Root cause: *"SAP is slow."* That is the medium, not the cause. Push deeper: what specific freshness budget was missing, what compensating state was absent, what specific moment of the customer journey allowed the race?
- Guard test that only re-runs the exact failing input. The bug returns through a neighbouring input next sprint. The guard test exercises the *condition*, not the instance.
- AI suggesting *"add more tests"* as the recommendation. The recommendation names a specific change to the code, the data flow, or the policy. *"Add a held-stock token at reservation and a 30s SAP freshness ceiling at pickup"* is a recommendation; *"add more tests"* is a confession.
- Hypothesis without evidence — the AI confidently asserts a root cause it cannot prove. Force the *"one piece of evidence I could check to confirm"* clause.

**Outcome.** You have one defect traced to a condition, one guard test that exercises the condition, and one specific fix recommendation. The next kata rolls up everything you have done into a report.

**Links.**
- Wide Theory Block 7 — *"Root cause vs symptom; guard tests"*.

---

##### Kata K 6.W.6 — Write the test report and a 5-item improvement backlog

**Time:** ~15 min | **Difficulty:** Beginner | **Audience:** all learners
**Micro-skill:** rolling up coverage, pass rate, defect density, problematic areas, an improvement backlog, residual risk, and a release recommendation into a one-page report that supports a rollout decision.

**Tools, cost, and access:**
- An approved AI chat — EPAM DIAL / CodeMie, or Claude / ChatGPT (free tier)
- Text editor

**Challenge.** The point of a test report is not to inform. It is to support a release decision. A report that lists *"more testing"* as an improvement is a confession that nobody has thought about which testing matters.

**Input.** All five prior artefacts: `00-test-plan.md`, `01-test-cases.md`, `02-test-data.json`, `03-defects.md`, `04-rca.md`. **Fallback if you skipped any:** use placeholder numbers for the missing inputs and flag them as `[ESTIMATED]` in the report — but only do this once; if you skipped more than one kata, restart the chain.
```yaml
kata_id: 6.W.6
consumes_from: 6.W.1, 6.W.2, 6.W.3, 6.W.4, 6.W.5
dependency_fallback: artefacts/600-wide/_fallbacks/6.W.5.sample.md
```

**Goal.** `05-report.md` with six sections: (1) Coverage, (2) Pass rate and defect density, (3) Top 2 problematic areas, (4) 5-item improvement backlog ranked by impact, (5) Residual risk, and (6) Release recommendation.

**Superpower moment.** You hand a one-page report a non-QA leader can act on — they decide whether Click & Collect ships to the next two countries from your page alone.

**Steps.**
1. **Coverage section.** One paragraph. Name what was tested and what was not, explicitly — *"we tested the Click & Collect reservation, the identity stitch on first in-store pickup, the SAP inventory check at pickup confirmation, and the loyalty-points credit, across 10 critical-path inputs; we did not test the cross-region multi-currency settlement or the Phase 2 cross-channel inventory reservation patterns."* Pull the in-scope and out-of-scope lists from `00-test-plan.md`.
2. **Pass rate and defect density section.** Numbers plus the breakdown. *"10/10 critical-path, 4/8 edge case, 2/3 negative."* Calculate from `03-defects.md`. Break by surface if the data is rich enough: reservation, identity stitch, SAP check, loyalty credit, POS confirmation. Add one defect-density line — defects per surface (or per 10 cases run) — so the reader sees where failures concentrate, not only the aggregate count: *"SAP inventory check: 3 defects / 6 cases; loyalty credit: 2 / 4; everything else: 0."*
3. **Top 2 problematic areas.** Where did the defects cluster? Pull from `03-defects.md`. Name the area concretely — *"phantom-stock detection failed in 3 of the 6 cross-region runs; loyalty-points sync to the in-store POS failed in 2 of the 3 multi-account customers."*
4. **Draft the decision layer.** Ask the approved AI chat to draft three sections from the report evidence: the 5-item improvement backlog, residual risk, and release recommendation. Each backlog item uses *"`<item>` — `<why it matters>` — `<who owns it>` — `<priority 1–4>`."* Examples:
   - *"Add a held-stock token at Click & Collect order placement so SAP staleness cannot phantom-cancel the order — prevents the inventory-race class of defects — Engineering (Tomás Reyes' team) — P1."*
   - *"Enforce a 30s freshness ceiling on the SAP inventory read at pickup confirmation, with a deterministic fallback to the reservation snapshot — closes the residual race window — Engineering (Tomás Reyes' team) — P1."*
   - *"Surface a single deterministic identity-merge resolution rule (oldest loyalty account wins) instead of the current first-write-wins behaviour — closes the cross-customer leak risk Asha Sundaram raised — Engineering + Privacy — P1."*
   - *"Add a PSD2 SCA failure recovery flow that holds the reservation for 10 minutes instead of cancelling immediately — reduces drop-off in EU markets — Engineering + CX (Sarah Chen) — P2."*
   - *"Wire a daily report of cross-region pickup attempts to the rollout dashboard — gives David Park the operational signal he needs before approving Phase 1 expansion to country #3 — Data + Retail Ops — P3."*
   Rank the backlog by impact, top first. Then name what can still fail, who may be affected, and why the risk remains; cite the skipped scope, failed cases, or missing evidence behind each residual risk. End with `Ship`, `Hold`, or `Ship with conditions`, naming each condition and its accountable owner. Keep the recommendation marked `Draft` until Eva Müller or the accountable release owner signs it.
5. **Sanity check.** Read the report and ask yourself: would Eva Müller and David Park be able to decide whether to roll Click & Collect to the next two countries based on this report alone? If no, the report is too thin — add the missing evidence. If yes, save.

**Tips:**
- Backlog item *"more testing"* — push back on yourself. Which test, against which input, would have caught the specific defect from `03-defects.md`? Name it.
- Pass rate without the breakdown by surface. 14/20 sounds healthy until you find out the 6 failures are all on the SAP-inventory-check critical path.
- Problematic areas described as *"various issues"* — name the area concretely so the next sprint knows where to focus.
- AI rewrites the report into a marketing summary. Strip the adjectives — every claim is a number, a defect ID, or a specific change.

**Outcome.** You have a 1-page test report with coverage, pass rate, problematic areas, a ranked improvement backlog, residual risk, and a draft release recommendation. Eva Müller and David Park can read it in two minutes and decide whether Click & Collect rolls to the next two countries. This is the **Wide carry-forward artefact** — the test report + improvement backlog.

> **End of Wide series.** You can stop here, or continue into Deep (3.2) if you are an FQA or TAE.

**Links.**
- Wide Theory Block 8 — *"Test report and improvement backlog"*.
- Wide Theory Block 10 — *"Testing AI features: the Deep path"* — where AI-feature testing lives, which the Deep series covers.
