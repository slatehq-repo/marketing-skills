---
name: brand-facts-page
description: "Builds one canonical, quotable facts page for a company (what it is and isn't, products, pricing with an as-of date, integrations, security, founding, team, customers, common misconceptions, contacts) written so AI engines and journalists can lift any sentence without losing its meaning, with matching structured data and an upkeep plan. Use when someone asks for a facts page, a brand fact sheet, a press or company facts page, a page AI assistants can quote, or wants ChatGPT and other assistants to stop getting pricing, founding or product facts wrong."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read the current site and check what AI engines say; the facts themselves come from the company."
metadata:
  title: "Brand facts page"
  category: "AI visibility (AEO/GEO)"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, publish_wordpress_post, publish_webflow_item, publish_sanity_document (Slate MCP); Brand Kit, Live AI search and Publishing in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-facts-page"
  author: "Slate"
  version: "1.0.0"
---

# Brand facts page

Produces one page that states the company's facts plainly: what it is and what it isn't, who it's for, what it sells and costs (with the date the price was true), how it connects, how it handles security, when and where it started, and the misconceptions it keeps hearing. Every sentence names the company and stands on its own, so an AI answer or a journalist can quote one line without the paragraph around it. The page carries matching structured data, a visible "last updated" date and an owner for each fact, so it stays the most reliable source about the company instead of becoming one more stale one. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Create a facts page", "brand fact sheet", "press facts page", "a page AI can quote", "ChatGPT keeps getting our pricing wrong", "AI says we were founded in the wrong year".
- After a pricing change, a rebrand, a funding round or a new product line, when old facts are spreading.
- Not for checking every fact AI engines state across many prompts: use `ai-answer-accuracy-audit` first, then this skill.
- Not for fixing the facts on LinkedIn, Wikidata and directories: use `entity-consistency-audit`.
- Not for the pricing page itself: use `pricing-page-copy`.

## What you need

Required:
- **The brand and website.**
- **A fact owner** who can confirm founding, team, customers and security details. Never publish a number nobody has confirmed.

Ask for, or find and state:
- **Pricing**: plans, starting price, billing, free plan or trial. Taken from the live pricing page and confirmed.
- **Security and compliance**: certifications with dates, data residency. Default: link to the security page and state nothing you can't source.
- **Customers**: a count with an as-of date, and names the company has permission to publish. Default: leave both out.
- **Wrong facts in circulation**: what AI assistants, reviewers or the press get wrong. If unknown, find them in step 1.
- **Where it will live**: CMS and URL (`/facts`, `/company/facts` or `/press`). Default: `/facts`.

## Data and tools

- **In Slate:** Brand Kit gives the description, audience, products, competitors and CTAs; Live AI search shows what ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini say about the company now; Web research reads your pricing, About and security pages; Publishing sends a draft to WordPress, Webflow or Sanity (Strapi in the app).
- **With the Slate MCP server:** `get_brand_context` for the brand facts; `web_research` with `action: "scrape"` for your own pages and `action: "llm_search"` (`query`, `platforms`) to ask the engines brand questions; `publish_wordpress_post`, `publish_webflow_item` or `publish_sanity_document` to create a draft, only after the user approves the text.
- **Without Slate:** the facts from the company, your site read with the agent's web fetch, and the brand questions asked in each assistant by hand.

## Procedure

1. **Find what's wrong today.** Ask each AI engine 5–10 brand questions: what is it, who is it for, how much does it cost, who founded it and when, where is it based, does it integrate with X, is it secure, what are the alternatives. Write down every wrong, outdated or missing fact and the source cited. Each one becomes a line on the page, and the misconceptions section starts from this list.
2. **Collect the facts with sources.** Build a facts register: fact, value, source, owner, date checked, what triggers a review. Sources are primary: billing system or pricing page for prices, the certificate for security, the founder for founding. When two of your own pages disagree, the owner decides, and the other page goes on the fix list.
3. **Decide what's public.** Leave out anything confidential, unconfirmed or likely to change weekly. Customer names only with permission. Prefer "as of <month year>" with an exact figure over vague words like "thousands".
4. **Write the page.** Use the template in `references/page-template.md`. Rules:
   - one fact per sentence, and each sentence names the company instead of "we" or "it";
   - the category word in the first sentence, the same one used everywhere else;
   - numbers with units, currency and an as-of date;
   - a "what it is not" line and a misconceptions section answering the errors from step 1;
   - plain HTML text, not an image or a PDF;
   - no superlatives you can't prove ("leading", "best").
5. **Add structured data.** Organization (with `sameAs`), AboutPage with `dateModified`, and SoftwareApplication or Product with `offers` for public plans. Every value must match the visible text.
6. **Connect it.** Link from the footer, the About page, the press page and llms.txt; include it in the sitemap; check it's indexable and not blocked for AI bots. Point other pages that state facts (About, pricing) to it rather than repeating numbers that drift.
7. **Publish as a draft for review.** The fact owner signs off every line. Publish only with their OK.
8. **Set the upkeep.** A visible "Last updated" date, an owner per section, and review triggers: pricing change, new certification, funding, rebrand, new product. Otherwise review quarterly. Re-ask the step 1 questions 4–8 weeks after publishing and note which errors are gone.

## Output

1. **The page**, in Markdown or the CMS's format, following the template.
2. **The JSON-LD block.**
3. **The facts register** (internal, not published).
4. **A short note:**

```markdown
### Facts page: <brand>, <date>
URL: <url>. Owner: <name>. Next review: <date or trigger>.
Errors it answers: <list from step 1, with the engine that made each>.
Left out on purpose: <facts, and why>.
Pages to update for consistency: <About, pricing, profiles…>.
Re-check AI answers on: <date>.
```

## Quality checks

- Every fact on the page is in the register with a source, an owner and a date.
- Every sentence makes sense when quoted on its own.
- Prices and counts carry an as-of date; nothing says "currently" without one.
- Structured data matches the visible text value for value.
- The page is linked from the footer and llms.txt, in the sitemap and indexable.
- Nothing confidential, unconfirmed or published without permission.

## Common mistakes

- **Marketing copy instead of facts.** "The leading platform trusted by teams worldwide" can't be quoted as a fact. Write "Example Co is invoicing software for freelancers."
- **Pronouns.** "It integrates with Xero" loses its subject once quoted. Name the company.
- **Undated numbers.** A price or customer count without a date becomes wrong silently and keeps being quoted.
- **A PDF or image fact sheet.** Engines and agents read text; put the facts in HTML.
- **One more inconsistent source.** If the About page says 2018 and the facts page says 2019, you've made it worse. Fix the conflicts as part of the job.
- **No owner.** Pages without an owner go stale within a quarter.

## Related skills

- `ai-answer-accuracy-audit`: find every wrong fact AI engines state before you write.
- `entity-consistency-audit`: fix the same facts on Wikidata, LinkedIn, Crunchbase and directories.
- `llms-txt-builder`: link the facts page from llms.txt.
- `schema-markup-generator`: structured data for the rest of the site.
- `aeo-page-optimizer`: make other key pages answer questions as clearly.
