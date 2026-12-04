---
name: product-marketing-context
description: "Creates and maintains one durable product marketing context file that every other marketing task reads first: product and pricing, ideal customer and personas, problems and alternatives, positioning, messages, a proof library, competitors, objections, voice and words, approved claims and a change log, each fact with its source and status. Use when someone starts marketing work with an AI agent, says the agent keeps asking the same questions or gets the product wrong, asks for a positioning doc, messaging source of truth, marketing context or brand brief, or needs the context updated after a launch, pricing change or repositioning."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read the company's own site; the rest comes from the team's documents, call notes and answers. The result is a Markdown file any agent can load."
metadata:
  title: "Product marketing context"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, update_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Knowledge Base and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/product-marketing-context"
  author: "Slate"
  version: "1.0.0"
---

# Product marketing context

Every marketing task an agent does (a landing page, a launch email, a comparison page, an ad) needs the same facts: what the product does, who buys it, what they compare it with, why you win, what proves it and how you sound. Without one place for those facts, each task starts with the same questions, and the answers drift. This skill builds that place: one Markdown file, every statement labelled with its source and whether it's confirmed, inferred or assumed, short enough to load at the start of every task, with rules for keeping it current. Other skills in this library read it first. In [Slate](https://slatehq.com) the Brand Kit plays this role, and this file can fill it.

## When to use

- "Set up our marketing context", "the agent keeps asking what we do", "it gets our pricing wrong", "write our positioning doc", "messaging source of truth", "brand brief for the agency", "update the context after the launch".
- Before the first marketing task in a new project, repository or AI workspace; after a launch, pricing change, new segment, new competitor or repositioning.
- Not for working out the positioning itself: use `positioning-statement`, then record the result here.
- Not for building the ICP and personas from evidence: use `icp-and-personas`.
- Not for a full message house: use `messaging-framework`.
- Not for defining the voice in depth: use `brand-voice`.
- Not for filling Slate's Brand Kit field by field: use `brand-kit-setup`.

## What you need

Required:
- **The company's site** (domain), or the product description if there is no site yet.
- **One person who can confirm facts**: a founder, PMM or product lead.

Ask for, or find and confirm:
- **Existing documents**: positioning or messaging docs, the sales deck, one-pagers, pricing sheet, brand or voice guide, an older context file.
- **Customer evidence**: call notes or transcripts, win/loss notes, reviews, survey answers. Exact customer words are worth more than polished summaries.
- **Competitors** met in deals.
- **What not to say**: claims legal or leadership have ruled out, retired product names, customers who can't be named.

## Data and tools

- **In Slate:** the Brand Kit is the workspace's version of this file: brand profile, ideal customer profile, products, audiences, competitors, voice and CTAs, which every Slate task reads. Knowledge Base holds uploaded decks and positioning documents; Calls holds recorded customer conversations to quote from. Web research reads the company's pages.
- **With the Slate MCP server:** `get_brand_context` returns the current brand, ICP, domains, competitors and writing style, with a preview of products and audiences: read it first and build on it. `web_research` with `action: "sitemap"` lists the site's pages and `action: "scrape"` reads them. `create_artifact` with `title` and `content_text` keeps the file in Slate. `update_brand_context` writes the approved facts into the Brand Kit: `brand` (`name`, `urls`, `description`, `idealCustomerProfile`), `competitors`, `writingStyle` (`authorPersona`, `ctaText`, `ctaDestinationUrl`), `products`, `audiences`, `geography` and `brandCustomVariables` (`key`, `value`). Any list you send replaces the stored list, so send complete lists, and save only after the user approves; `brand-kit-setup` covers the field-by-field save. Knowledge Base and Calls aren't available through MCP; use the Slate app or paste the documents.
- **Without Slate:** the agent's web fetch for the site; documents and call notes pasted or attached. Save the file where every agent and teammate will find it: the repository root or an `.agents/` folder for coding agents, the project knowledge of a chat assistant, or a shared drive.

## Procedure

1. **Look for what exists.** An earlier context file, the Brand Kit, positioning and messaging docs. Update the existing source of truth; never start a second one beside it. If two documents disagree, keep both versions in the gap list.
2. **Read the sources, within limits.** The site's home, product or features, pricing, About, two case studies, one solutions or industry page and the docs introduction (6–10 pages); then the deck and positioning docs; then 3–5 call notes or reviews for customer language. A blank page, cookie wall or "enable JavaScript" shell is a failed read: say so and ask for the text.
3. **Draft every section** of `references/context-template.md`. Label each statement *confirmed* (the team said so), *observed* (stated on the site or in a document, with the URL or file), *customer words* (quoted, with the source) or *inferred* (your reading; must be confirmed). Pricing and other facts that change get a "checked on" date.
4. **Keep it short enough to load.** Aim for 1,500–3,500 words. One line per fact; tables for competitors, proof and objections; link to longer documents instead of pasting them.
5. **List the gaps and conflicts** as questions with a recommended answer: the site and the deck describe different buyers, pricing isn't public, a proof point has no source, a competitor's name is uncertain.
6. **Ask once.** Show the draft and all the questions in one message. Never fill a gap with a plausible guess; leave it marked "open" until answered.
7. **Finalise version 1:** the approved answers in, inferred lines either confirmed or removed, the owner and date in the header, and the "How to use this file" rules at the top (read it before any task; don't ask for what it answers; use only the approved claims; report anything that looks out of date).
8. **Save it and connect it.** Save the file where the team's agents load it. In Slate, write the approved facts into the Brand Kit after the user confirms the exact values, using the mapping table at the end of the template.
9. **Set the refresh rules:** update on a pricing change, a launch, a new competitor in deals, a new segment or a positioning change, and review it every quarter. Each update adds a dated line to the change log. Campaign results that teach something durable ("buyers respond to the audit angle, not the savings angle") go in the learnings section with their source.

## Output

The file itself (template in `references/context-template.md`), plus a short summary in chat:

```markdown
## Product marketing context: <company>, v<n>, <date>
Owner: <name>. Saved at: <path or location>. Brand Kit synced: <yes, fields / no / not in Slate>.

Sections complete: <list>. Open questions: <n>, listed below.
Sources read: <pages and documents, with dates>. Failed reads: <list or none>.

### Open questions
- <question> (recommendation: <…>)
```

## Quality checks

- Every line has a label; nothing inferred is presented as confirmed.
- Every proof point has a source and, for numbers, a date; customers named in the proof library are marked as approved for public use or not.
- Prices carry the date they were checked.
- The file loads in one read: under about 3,500 words, no pasted documents.
- The approved-claims and avoid lists exist, even if short.
- There is exactly one context file; any older ones are retired or point to it.

## Common mistakes

- **Copying the homepage.** Marketing superlatives become "facts" every later task repeats. Describe what the product does; keep claims in the claims list with their proof.
- **Writing it once.** A context file that misses the last pricing change spreads the old price into every page. Add the refresh triggers and the change log.
- **Polished language over customer language.** Agents write better copy from "I spend Fridays fixing the export" than from "streamlines reporting workflows".
- **A 15,000-word file.** Agents skim or truncate it. Keep facts, link documents.
- **Guessing the gaps.** A wrong ICP or competitor list does more damage than an empty field. Leave it open and ask.
- **Two sources of truth.** A context file and a Brand Kit that disagree will both be used. Keep them in sync, or keep one.

## Related skills

- `brand-kit-setup`: write these facts into Slate's Brand Kit field by field.
- `positioning-statement`: settle the positioning before recording it here.
- `icp-and-personas`: build the ICP and personas from customer evidence.
- `messaging-framework`: the full message house behind the messages section.
- `brand-voice`: the voice guide this file summarises.
- `competitive-positioning`: how you win against each competitor listed here.
