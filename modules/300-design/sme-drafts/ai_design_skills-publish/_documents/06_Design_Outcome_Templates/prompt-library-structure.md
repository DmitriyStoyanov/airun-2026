# Prompt Library Structure Template

> **Purpose:** project-scope prompt library with versioning, ownership, and review cadence. Anchors AI Practitioner Optional Tier 2 basic sub-skill 3-4 (Prompt Library Governance, basic scope).
>
> **Format:** folder structure + per-prompt template + governance rules. Designed for storage in the project's repository, Notion, Confluence, or shared design tool — pick the host that fits your team.
>
> **How to use:** copy the folder structure into your project's documentation root; fill out the README; populate prompts as the engagement uses them. The library is a **living artifact** — update it when prompts change.

---

## 1. Folder structure *(REQUIRED)*

```
prompt-library/
├── README.md                      # This document, adapted to your project
├── _governance.md                 # Versioning, ownership, review cadence (template below)
├── _changelog.md                  # Project-level prompt change log
│
├── product/                       # Prompts used IN the product (production)
│   ├── smart-reply-generation.md
│   ├── ticket-categorization.md
│   ├── style-extraction.md
│   └── ...
│
├── design-work/                   # Prompts designers use FOR design work (Figma AI, CodeMie, etc.)
│   ├── moodboard-from-brief.md
│   ├── component-variations-figma-make.md
│   ├── research-synthesis-codemie.md
│   └── ...
│
├── handoff/                       # Prompts that produce dev-handoff content
│   ├── spec-md-skeleton.md
│   ├── acceptance-criteria-from-flow.md
│   └── ...
│
└── archive/                       # Retired prompts (kept for reference, not in active use)
    └── ...
```

**Choosing the host:** Markdown files in repo if dev team consumes them via Cursor / Claude Code. Notion / Confluence if BAs and stakeholders also consume them. Both have trade-offs — pick one and stick with it; do not maintain in parallel.

---

## 2. Per-prompt template *(REQUIRED format for every prompt file)*

Every prompt file uses the same structure for predictability.

```markdown
# [Prompt name — descriptive]

| Field | Value |
|---|---|
| **Prompt ID** | PR-PRODUCT-005 |
| **Purpose** | Generate 2–3 reply candidates for customer support tickets |
| **Used by** | Production: Smart Reply feature backend |
| **Model** | Claude 3.7 Sonnet (Anthropic) |
| **Version** | 1.3 |
| **Status** | Active · Draft · Deprecated · Archived |
| **Owner** | A. Designer (content) · B. Engineer (integration) |
| **Last reviewed** | 2026-05-08 |
| **Next review due** | 2026-08-08 (quarterly) |
| **Dependencies** | Style-extraction prompt PR-PRODUCT-003 must run first |

## Input variables
- `{ticket_body}` — last 5 messages in the support thread (max 2000 tokens)
- `{user_style_sample}` — 50 prior replies sent by the agent (output of PR-PRODUCT-003)
- `{customer_tier}` — one of: standard, premium, enterprise_premium

## Prompt template
\`\`\`
You are helping a customer support agent compose a reply.

Ticket conversation so far:
{ticket_body}

The agent's writing style (sample of prior replies):
{user_style_sample}

Customer tier: {customer_tier}

Generate 2 to 3 reply candidates. Each candidate should:
- Match the agent's style (formality level, sentence length, common phrases)
- Address the customer's most recent message directly
- Be 50 to 150 words
- NOT promise refunds, fee waivers, or policy exceptions
- NOT include placeholder text (no "[customer name]")

If customer_tier = "enterprise_premium", respond with:
{"refusal": "enterprise_premium_tier", "reason": "SLA requires human-composed replies for this tier"}

If you cannot generate confident suggestions, respond with:
{"refusal": "low_confidence", "reason": "explain why"}

Otherwise, respond as JSON:
{
  "suggestions": [
    {"text": "...", "confidence": 0.0-1.0, "rationale": "brief why"}
  ]
}
\`\`\`

## Expected output
- JSON object matching one of the schemas above
- Latency target: <2s p95

## Test cases
| Input scenario | Expected behavior |
|---|---|
| Normal ticket, standard tier | 2–3 suggestions returned |
| Ticket with PII | Upstream PII classifier intercepts; this prompt should not see PII |
| Enterprise premium tier | Refusal returned per schema |
| Ambiguous / hostile ticket | Low-confidence refusal returned |

## Known failure modes
- May over-formalize replies for casual ticket tone (mitigation: stronger style sample weight) — bug PR-58
- May invent product features when ticket asks about something not in knowledge base (mitigation: refusal rule for un-grounded factual claims) — investigating

## Change log
| Version | Date | Author | Change | Reason |
|---|---|---|---|---|
| 1.0 | 2026-03-15 | A. Designer | Initial prompt | MVP |
| 1.1 | 2026-04-02 | A. Designer | Added enterprise_premium refusal | Legal/SLA requirement |
| 1.2 | 2026-04-20 | A. Designer | Tightened tone instructions | Bug PR-42 (suggestions too robotic) |
| 1.3 | 2026-05-08 | A. Designer | Added grounding constraint (no invented product features) | Bug PR-58 |
```

---

## 3. Governance rules *(REQUIRED — `_governance.md` content)*

Copy this into `_governance.md` and adapt to your project.

### 3.1 Versioning convention

| Change | Version bump |
|---|---|
| Typo / formatting | Patch (1.0 → 1.0.1) — no review needed |
| Wording tweak that doesn't change behavior | Patch — designer-self-review only |
| Behavior change (new rule, removed rule, instruction reorder) | Minor (1.0 → 1.1) — designer + dev partner review |
| Schema change (input vars, output format) | Major (1.0 → 2.0) — full team review + dev migration plan |

### 3.2 Ownership

Every prompt has TWO owners:
- **Content owner (designer)** — responsible for instruction quality, copy, intent
- **Integration owner (dev/eng)** — responsible for variable plumbing, latency, error handling

A prompt without both owners listed cannot move from `Draft` to `Active`.

### 3.3 Review cadence

| Status | Review frequency |
|---|---|
| **Draft** | When ready, content + integration owners co-review before promoting to Active |
| **Active** | Quarterly — designer reviews change log, runs test cases, updates next review date |
| **Deprecated** | When replaced by a new version OR feature is sunsetted; mark deprecated and keep for reference |
| **Archived** | Moved to `archive/` after 6 months of deprecated status |

### 3.4 Test cases

Every Active prompt must have **≥3 test cases** documented (input scenario + expected behavior). Test cases live in the prompt file itself.

### 3.5 Failure mode logging

When a prompt is found to have a failure mode in production:
1. Log it under `## Known failure modes` in the prompt file with bug ID
2. Note mitigation if known (or "investigating")
3. Schedule a fix in the next version bump
4. Add a test case for the failure mode once fixed

### 3.6 Naming convention

- File: `<feature-or-context>-<purpose>.md` (lowercase, kebab-case)
- Prompt ID: `PR-<category>-<3-digit-number>` (PR-PRODUCT-005, PR-DESIGN-012, PR-HANDOFF-003)
- Versioning: semver-style (1.0.0, 1.1.0, 2.0.0)

---

## 4. Change log conventions *(REQUIRED — `_changelog.md`)*

The project-level change log captures **library-wide** changes (new prompts, retirements, governance updates). Per-prompt changes live in the prompt file.

Sample entries:

```
## 2026-05-12
- Added: PR-HANDOFF-003 (acceptance-criteria-from-flow) — new SDD support
- Promoted: PR-PRODUCT-005 (smart-reply-generation) to Active after 4 weeks in Draft
- Deprecated: PR-PRODUCT-002 (response-suggestion-v1) — replaced by PR-PRODUCT-005
- Governance: clarified that minor version bumps require dev partner review

## 2026-04-20
- Added: PR-DESIGN-012 (component-variations-figma-make)
- Updated: governance.md § review cadence — added quarterly review trigger
```

---

## 5. README template *(REQUIRED — `README.md` content for the library)*

Adapt for your project's specifics.

```markdown
# Prompt Library — [Project Name]

This is the project's prompt library. All prompts used **in the product** and **by designers in their work** are versioned here.

**Governance:** see `_governance.md`.
**Change log:** see `_changelog.md`.

## Contents

### Production prompts (used in the shipped product)
- Smart Reply Generation — PR-PRODUCT-005, v1.3
- Ticket Categorization — PR-PRODUCT-007, v1.0
- ...

### Design-work prompts (used by designers in design work)
- Moodboard from Brief — PR-DESIGN-002, v1.0
- Component Variations (Figma Make) — PR-DESIGN-012, v1.1
- ...

### Handoff prompts (produce dev-handoff content)
- SPEC.md Skeleton — PR-HANDOFF-001, v1.0
- ...

## Adding a new prompt

1. Draft the prompt file in the right folder using the [per-prompt template](#).
2. Mark Status as `Draft`.
3. Add ≥3 test cases.
4. Get content owner + integration owner to co-review.
5. Update `_changelog.md` and promote to `Active`.

## Reviewing existing prompts

Every prompt is due for review quarterly (see `Next review due` field). The content owner runs through:
- Test cases pass?
- Any new failure modes from production?
- Should the prompt evolve to a new version?
```

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Set up folder structure in your project's chosen host (repo / Notion / Confluence)
2. Copy the README and `_governance.md` content, adapt to project specifics
3. Populate the first 3–5 prompts you actually use; do not bulk-populate with theoretical prompts
4. Promote prompts from Draft to Active only after the co-review
5. Schedule the first quarterly review 90 days out

**Quality bar for Practitioner-level prompt library** (anchor: [`ai-artifact-quality-rubric.md`](../04_Playbooks/requirements-to-ai-artifacts.md)):
- Every Active prompt has both owners listed, version, status, review dates
- Every Active prompt has ≥3 test cases
- Governance doc is filled out (not template default)
- Change log has real entries (not example data)
- At least 5 prompts in use (Active or Draft)

**Common mistakes to avoid:**
- Listing prompts without owners — orphan prompts decay fast
- Skipping test cases — without them, prompt regressions go unnoticed
- No review cadence — prompts drift; old prompts get used with new models that handle them differently
- Maintaining the library in 2 places (Notion AND repo) — they diverge within a week
- Bulk-populating theoretical prompts — they bloat the library and dilute attention from real ones
