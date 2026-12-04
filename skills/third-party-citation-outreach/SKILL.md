---
name: third-party-citation-outreach
description: "Plans how to get included on the third-party pages AI engines cite for your prompts: listicles, comparison articles, review sites, directories, community threads and videos. Researches each page's owner, inclusion route and what it values, picks the right play per page, drafts the outreach for a person to send, and sets up tracking and a re-check of whether the engines now cite you. Use when someone asks how to get into the listicles ChatGPT cites, get mentioned on sites AI trusts, AI citation outreach, digital PR for AI search, or off-page GEO. Requires Slate (slatehq.com): AI Tracker citation data."
license: MIT
compatibility: "Requires AI Tracker citation data from Slate (app or MCP server) to find and re-check the cited pages; web fetch reads each page. Outreach drafts are written for a person to send from their own email; nothing is sent automatically."
metadata:
  title: "Third-party citation outreach"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_citations, web_research, get_brand_context, import_csv_to_sheet, save_task (Slate MCP); AI Tracker citations, Web research, Sheets and Tasks in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/third-party-citation-outreach"
  author: "Slate"
  version: "1.0.0"
---

# Third-party citation outreach

AI assistants build shortlists from pages other people publish: "best X for Y" lists, review-site categories, comparison articles, community threads, videos. Getting onto the ones the engines already cite for your prompts is often faster than out-ranking them. This skill takes those pages, works out who owns each one and how brands get included, chooses the right play (pitch, list, earn reviews, join the conversation, brief a creator), drafts the outreach for a person to send, and checks a month or two later whether the engines' answers changed.

> **Requires Slate.** This skill runs on AI Tracker citation data (the third-party pages AI answers cite for your prompts, and whether each one mentions you) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "How do we get into the listicles ChatGPT cites", "get mentioned on the sites AI trusts", "AI citation outreach", "digital PR for AI search", "off-page GEO plan".
- With a target list from `ai-citation-gap-finder`, or when a report shows competitors winning through third-party pages.
- Not for finding and ranking the gaps: use `ai-citation-gap-finder` first.
- Not for classic backlink building: use `offpage-authority`.
- Not for writing a journalist pitch around news: use `journalist-pitch`.

## What you need

Required:
- **Target pages**: a verified list (URL, type, citations, competitors named, "names us: no"). If none exists, build a short one in step 1.
- **What you can offer**: proof (customer results, data, ratings), product access for testers, a spokesperson, a fair one-line description of who you're best for.

Ask for, or assume and state:
- **Who sends**: the person whose name goes on the outreach, and their role.
- **Relationships**: partners, customers, publications you already know. Warm routes go first.
- **Limits**: budget for paid listings or sponsorships (always disclosed), review-request rules, regions.

## Data and tools

- **In Slate:** AI Tracker's citation views list the pages cited for your prompts, their citation counts and platforms, and whether each mentions you; each URL opens to the answers that cited it. Web research reads each page. In the app, Reddit search reads community threads. Sheets and Tasks hold the tracker of who was contacted and when.
- **With the Slate MCP server:** `query_citations` with `view: "urls"`, `category: "NOT_MENTIONED"` (and `"SOCIAL"`) for targets, `view: "responses"` with a `urlHash` for the prompts and brands in the citing answers, and later `search` with the page's address to re-check its category; `web_research` with `action: "scrape"` and `extract_mode: "json"` to read each page (brands listed in order, how each is described, last updated, author, contact route, submission or review process, sponsored or affiliate disclosure); `get_brand_context` for the positioning and proof; `import_csv_to_sheet` for the tracker; `save_task` for follow-ups.
- **Without Slate:** no list of the pages engines cite for your prompts, and no way to see if they cite you afterwards. Outreach to pages picked by guesswork is ordinary PR.

## Procedure

1. **Load or build the target list.** Use the gap finder's list. If there isn't one, pull the top not-mentioned and social URLs for Consideration and Purchase prompts, keep those cited 3 or more times, and read each to confirm you're absent.
2. **Research each page.** Owner and author or editor; last updated; how brands are included (editorial testing, reader submissions, reviews, paid placement, affiliate links); the public contact route (author page, editorial contact, contributor or listing form); what it rewards (free plan, price transparency, a use case, integrations, ratings); which competitors are listed and how they're described.
3. **Choose one play per page** from `references/outreach-plays.md`: pitch inclusion, claim or create a listing, earn reviews, join the conversation, brief a creator, pitch a story, or no outreach (competitor-owned pages, closed threads, pages that only sell placement you won't buy undisclosed).
4. **Prioritise.** Order by citations and stage of the prompts the page serves, then by how attainable the route is, then by effort. Warm relationships jump the queue.
5. **Draft the outreach.** One message per page, 3 to 6 sentences: the exact page and section, a one-line fit for its readers ("for agencies under 20 people that bill hourly"), one piece of proof with a link, one useful offer (test account, data, a quote), no flattery. Vary the structure across the batch; editors and spam filters notice templates.
6. **Prepare the assets each play needs**: a 50-word fair description, pricing as of today, three proof points with links, logo and screenshots, a review-request message for customers that follows each review site's rules.
7. **Set up the tracker**: URL, play, contact route, owner, status, date sent, one follow-up date 7 to 10 days later, outcome.
8. **Hand over.** The user sends every message from their own account. Nothing is sent, posted or submitted by the agent.
9. **Re-check** 30 to 60 days after a page adds you: is the page now cited as mentioning you, and are you named in the answers to the prompts that cite it?

## Decision rules

- Community threads: participate only as a disclosed employee, answer the question fully, mention the product only when it fits, follow each community's rules. Never use fake accounts or paid posters.
- Reviews: ask real customers; never offer incentives a review site's rules forbid; never write or edit reviews yourself.
- Paid placements and affiliate listings are allowed only when the page discloses them.
- Wikipedia: never edit an article about your own company; suggest sourced changes on its talk page, and only with independent sources.
- Contact people only through routes they publish. Don't guess or buy personal email addresses.
- Fair criticism stays. Ask for corrections only of facts, with proof.

## Output

A plan with drafts, and a tracker (sheet or CSV).

```markdown
## Citation outreach plan: <brand>, <date>
Targets: <n> pages (from <gap list date / built today>). Sender: <name, role>.

### Plan
| Priority | URL | Type | Cited for (stage) | Competitors listed | Play | Route | Offer | Effort |

### Drafts (not sent)
**<URL>** to <role> via <route>
<3–6 sentence message>

### Assets to prepare
<description, proof points, screenshots, review-request message>

### No outreach (and why)
### Tracker columns
URL, play, contact route, owner, status, sent, follow-up, outcome, re-check date
```

## Quality checks

- Every target was read, with its date, and confirmed not to mention you.
- Every play matches the page's real inclusion route; no pitch goes to a page that only takes submissions through a form.
- Every draft names the exact page and section and contains one verifiable proof link.
- No draft makes claims about competitors; each states your own facts.
- Nothing was sent, posted or submitted; disclosure rules are written into the plan.

## Common mistakes

- **One template for every page.** A listicle editor, a review site and a Reddit thread need different moves.
- **Pitching without proof.** "We're a great fit" gets ignored; a customer result or test account gets read.
- **Chasing every cited page.** Pages cited for Discovery prompts or once in 90 days can wait.
- **Astroturfing communities.** It gets removed, banned and remembered, and engines read the backlash too.
- **Never checking back.** Inclusion only counts if the engines start citing the updated page.

## Related skills

- `ai-citation-gap-finder`: the verified target list this plan works from.
- `reddit-aeo-playbook`: community threads in depth.
- `review-generation-program`: when the play is earning reviews.
- `directory-submissions`: when the play is getting listed.
- `journalist-pitch`: when the play is a story for a publication.
- `affiliate-program-design`: when cited pages run on affiliate listings.
