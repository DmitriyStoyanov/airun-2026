---
case: A (Meridian Retail Group)
kata: 1.W.2
date: 2026-12-12
research_tool: Playwright MCP (DuckDuckGo HTML search + page reads), no Deep Research mode
---

## Playground (from 00-playground.md)

1. Multi-category omnichannel retail (home goods, electronics, fashion), click & collect and online-to-store journeys.
2. European Union (MRG's EU stores and e-commerce sites within the 22-country footprint).
3. $8.2B group revenue, of which 31% is digital (~$2.5B).
4. GDPR (customer identity and consent across borders) and PSD2 SCA (EU payment authentication).
5. About 7% of click & collect orders are cancelled at pickup because online inventory does not match store stock.

## Market trends

- **Omnichannel is the baseline expectation.** NRF Europe 2025 (Paris) reports Salesforce research that 73% of consumers expect consistency between digital and physical channels. Stores are described as "experience hubs, logistics nodes". [S1]
- **Retailers that unify data grow faster.** The same report claims data-driven retailers grow 2.5x faster than peers without unified intelligence, with real-time centralisation of customer, transaction and supply-chain flows. [S1] *(vendor-sourced claim, see Weak spots)*
- **AI moves from pilot to scale in demand forecasting and overstock reduction.** The report cites first adopters at +20% conversion and -15% overstock. [S1] *(secondary claim, original study not opened)*

## Competitive moves

- **Decathlon UK, FY to 31 Dec 2025:** turnover £285.5m (+9.6%), online sales +28.3% to £85m, operating loss narrowed from £16.7m to £4.2m. It upgraded delivery and click-and-collect and closed six underperforming stores to redirect investment into omnichannel. [S2]
- **Decathlon UK, first five months of 2026:** omnichannel turnover +12%, online and marketplace sales +25%, like-for-like store sales +3.83%. [S2]
- Read for Meridian: a direct competitor-type retailer is funding click & collect and online growth while shrinking weak stores. The article does **not** mention stock accuracy or pickup cancellations.

## Regulatory shifts

- **PSD3 and the Payment Services Regulation (PSR)** replace the PSD2 framework. Commission proposal 28 Jun 2023; Parliament and Council agreed the final rules, texts published 23 Apr 2026. Parliament ECON vote was scheduled for 5 May 2026, Official Journal publication expected Jun/Jul 2026 (may slip to Sep). New rules generally apply **21 months after publication**, so roughly Q2 2028 at the earliest. [S3]
- Relevance: the playground names PSD2 SCA. PSD2 stays in force until then, so SCA flows in checkout and click & collect payment confirmation need a migration view, not an immediate rebuild. The source page I could read does not detail the SCA changes. [S3]
- **GDPR:** no source opened in this session. The Digital Omnibus proposal (19 Nov 2025) appeared in search results only, so it stays out of this brief as a fact. See hypothesis H3.

## Three strategic pain points

1. **Stock truth gap between online and store.** Omnichannel consistency is table stakes [S1], yet ~7% of Meridian click & collect orders are cancelled at pickup (playground, line 5). Source for the 7%: the case input, not external research.
2. **Click & collect is where competitors invest, so a failed pickup costs more than it used to.** Decathlon UK is putting money into click & collect and omnichannel while online grows 25-28% [S2].
3. **Cross-border identity, consent and payment rules limit how fast Meridian can fix 1 and 2 with AI or shared data.** PSD3/PSR is coming with a roughly 21-month runway [S3]. GDPR constraints are from the playground only (hypothesis H3).

## Hypotheses (no source yet, do not carry forward as facts)

- H1: Binary "in stock" labels create false certainty at the store level. Needs a source in K 1.W.3 (quote or teardown).
- H2: Store associates absorb refund and apology work after a failed pickup. Needs a verbatim.
- H3: GDPR limits what customer identity and order data can enter AI prompts. Needs a primary source (EDPB or EUR-Lex), not opened here.

## Weak spots (for K 1.W.4 audit)

- **Single-source risk on pain points 1 and 3.** Pain 1 leans on S1 plus the case input. Pain 3 leans on S3 plus the case input.
- **S1 is a vendor consultancy blog with no visible publication date.** The page names the event (NRF Europe 2025) but not the post date. Its statistics (73%, 2.5x, +20%, -15%) are relayed from Salesforce and others and were not traced to the originals.
- **S2 is UK, not EU.** Decathlon UK is a useful signal, not an EU data point. It is also sports retail, outside Meridian's three categories.
- **S3 had its list items stripped by my text extraction.** Only the summary paragraphs were captured, so the SCA-specific changes are unread. Another search result (Legance) gave a different timeline (Council first-reading position 29 Oct 2026). I did not open it, so the timeline above rests on S3 alone and needs a second source.
- **The research used manual search, not a planned Deep Research run.** The kata requires one Deep Research query with citations. This brief does not meet that bar and will likely draw cuts in K 1.W.4.
- **Weakest claim kept:** "PSD3/PSR applies ~21 months after publication, roughly Q2 2028". It depends on a publication date that was only expected. *Confirm before exec review.*

## Sources

| ID | Type | Publication | Date | URL |
|---|---|---|---|---|
| S1 | market | Bay Bridge Digital, "NRF Europe 2025 Report: Retail Innovation, AI, and Omnichannel Trends" | 2025 (event year; post date not shown) | https://www.baybridgedigital.com/resources/nrf-europe-2025-report-retail-innovation-ai-and-omnichannel-trends |
| S2 | competitive | Retail Gazette, "Good news for Decathlon as sales jump and online growth drives recovery" | 26 Jun 2026 | https://www.retailgazette.co.uk/blog/2026/06/good-news-for-decathlon-as-sales-jump-and-online-growth-drives-recovery/ |
| S3 | regulatory | Freshfields, "PSD3/PSR: What the EU's new payments rules mean for your business" | texts published 23 Apr 2026 (post date not shown, written before the 5 May 2026 ECON vote) | https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/psd3-psr-what-the-eus-new-payments-rules-mean-for-your-business-102mrom |
